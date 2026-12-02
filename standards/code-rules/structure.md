# 스택·폴더 구조·무엇을 어디에 두나

## 1. 스택

| 영역 | 패키지 |
| --- | --- |
| 상태 관리 | `flutter_riverpod` 3 (Notifier / AsyncNotifier, 코드 생성 안 씀) |
| 상태 클래스 | `freezed` + `freezed_annotation` (Notifier state 전용) |
| 응답 모델 | `equatable` + `json_serializable` + `copy_with_extension(_gen)` |
| 화면 이동 | `go_router` |
| 서버 | `supabase_flutter` |
| 개발용 | `build_runner`, `freezed`, `json_serializable`, `copy_with_extension_gen`, `flutter_lints` |

- Dart 3.10 이상(dot shorthand)이에요. 생성기(analyzer)가 낡으면 dot shorthand를 못 읽으니 `flutter pub upgrade --major-versions`로 최신을 써요.
- `analysis_options.yaml`은 `include: package:flutter_lints/flutter.yaml`이고, `analyzer.exclude`에 아래를 넣어요.

```yaml
include: package:flutter_lints/flutter.yaml

analyzer:
  exclude:
    - build/**
    - android/**
    - ios/**
    # 생성 코드(copy_with 등)의 불필요한 캐스트 경고는 고칠 수 없어서 분석에서 빼요.
    - "**/*.g.dart"
    # 스토어 스크린샷 도구 등 앱에 안 들어가는 폴더
    - tools/**
```

## 2. 폴더 구조

```
lib/
  main.dart, constants.dart
  <기능>/                       예: home/, place/, community/, auth/
    xxx_page.dart               화면 (클래스 XxxPage)
    provider/                   xxx_notifier.dart, xxx_state.dart, xxx_mixin.dart, xxx_provider(s).dart + 생성 파일
    widgets/                    xxx_widget.dart (클래스 XxxWidget)
    xxx_rules.dart              입력 → 결과 순수 함수
    <하위기능>/provider/ ...     예: place/gallery/provider/
  models/                       응답 모델 (파일 하나에 응답 묶음 하나)
  services/                     API 호출, supabase_mixin.dart
  router/                       app_router.dart(appRoutes), app_routes.dart(AppRoutes.xxx())
  theme/                        테마 토큰, common_styles.dart
  widgets/common/               두 곳 이상에서 쓰는 위젯
config/app.json                 클라이언트 공개 설정(앱 자산)
test/
```

- 화면 파일은 `_page`(`XxxPage`), 떼어 낸 하위 위젯은 `widgets/`의 `_widget`(`XxxWidget`)으로 끝나요. `_screen`은 쓰지 않아요.
  - 예: `place_detail_page.dart` / `PlaceDetailPage`, `place/widgets/place_weather_section_widget.dart` / `PlaceWeatherSectionWidget`
- `provider/`에는 상태와 동작 파일을 모아요: Notifier, context mixin, freezed state, Provider 모음과 그 생성 파일.
- 화면 파일이 약 500줄을 넘으면 `widgets/`의 `_widget` 파일로 나눠요.

## 3. 무엇을 어디에 두나

| 하는 일 | 위치 |
| --- | --- |
| `build`, 생명주기(`initState`, `dispose`, `didChangeAppLifecycleState` 등), 화면에 묶인 컨트롤러(입력칸·스크롤·애니메이션) | `_page` / `_widget` 클래스 (이것만 둬요) |
| 조회·저장·업로드·상태 변경·구독 (context 필요 없음) | Notifier (`provider/xxx_notifier.dart`) |
| 팝업·바텀시트·토스트·화면 이동, "저장 → 결과 안내" 흐름 | context mixin (`provider/xxx_mixin.dart`) |
| 입력만 받아 결과를 내는 계산(평균·권한·포맷) | 최상위 함수 (`xxx_rules.dart`) |
| 위젯을 돌려주는 메서드 | `widgets/xxx_widget.dart` 클래스 |
| 사용자에게 보이는 문자열, 테이블·RPC·상태 코드·경로·시간 제한 값 | `lib/constants.dart` |

생명주기 함수 안에서는 mixin·notifier를 부르기만 해요.
