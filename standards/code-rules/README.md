# 코드 규칙 (Flutter + Supabase)

모든 앱 레파짓에서 코드를 쓰는 AI·개발자가 따르는 규칙이에요. 코드를 쓰기 전에 이 파일을 먼저 읽고, 자세한 내용·예시 코드는 아래 "문서 안내"에서 필요할 때만 읽어요.

> 출처: 물친자들(`aljjangkhj/mulchinjadeul`의 `AGENTS.md`)과 라이더 가계부(`aljjangkhj/delivery-ledger`의 `AGENTS.md`, `docs/code-rules/`)에서 같이 쓰던 규칙을 모았어요(2026-12-02). 앱별 내용(색 정책, 테이블 이름 등)은 빼고 공통인 것만 남겼어요.

## 0. 작업 원칙

- 답변·주석은 한국어로 간결하게 써요.
- **리팩터링은 UI·문구·동작·순서를 1px도 바꾸지 않아요.** 버그 수정만 예외예요.
- 변경할 때마다 `flutter analyze`(문제 0개)와 `flutter test`(전부 통과)를 확인해요.
- freezed·json_serializable·copy_with 코드를 바꾸면 `dart run build_runner build`로 생성 파일(`*.freezed.dart`, `*.g.dart`)을 다시 만들고 함께 커밋해요. (build_runner 최신 버전은 `--delete-conflicting-outputs`가 없어졌어요. 옛 버전이면 붙여요.)
- 작업 흐름: 기본 브랜치에서 새 브랜치 → 구현 → analyze/test → 커밋 → PR → 병합 → 작업 기록(`docs/claude/history-*.md` 중 최신 파일) 갱신.
- 운영 DB 변경은 사용자 승인 후에만 해요. 쓰기 전에 조회로 현재 상태부터 확인해요. 자세히는 [supabase.md](supabase.md).
- 비밀 키는 코드·문서·PR에 넣지 않아요. 서버 키는 Supabase Secret에만 둬요. 클라이언트 공개 값(Supabase URL·publishable 키, 카카오 네이티브 앱 키, 구글 클라이언트 ID)은 `config/app.json`에 두고 앱 자산으로 넣어 `main()`에서 읽어요(`AppConfig`, 실행 옵션 없이도 동작). `--dart-define`으로 주면 그 값이 먼저예요.
- 클라우드 컨테이너에 Flutter가 없으면 `git clone --depth 1 -b stable https://github.com/flutter/flutter.git /opt/flutter` 후 `export PATH=/opt/flutter/bin:$PATH`.

## 1. 꼭 지킬 코드 규칙 (요약)

- 스택: Riverpod 3 Notifier(**코드 생성 안 씀**) + freezed state, 응답 모델은 equatable + json_serializable + copy_with, go_router, supabase_flutter. Dart 3.10 이상(dot shorthand).
- 파일 이름: 화면 `xxx_page.dart`(`XxxPage`), 하위 위젯 `widgets/xxx_widget.dart`(`XxxWidget`). `_screen`은 안 써요. 화면 파일이 약 500줄을 넘으면 위젯으로 나눠요.
- 자리: 화면 클래스엔 `build`·생명주기·컨트롤러만. 조회·저장은 Notifier(`provider/`), 팝업·이동은 context mixin(`xxx_mixin.dart`), 순수 계산은 `xxx_rules.dart`.
- Notifier는 `BuildContext`를 받지 않고 결과(null 또는 오류 문장)를 돌려줘요. await 뒤엔 `mounted` 확인.
- Supabase는 `SupabaseMixin`으로만(`Supabase.instance.client` 직접 금지).
- 서버 응답은 바로 `lib/models/` 모델로 바꿔요(모델에 freezed 금지, 기본값 필수).
- 사용자에게 보이는 문자열·테이블·RPC·경로·상수는 전부 `lib/constants.dart`의 `kXxx`. 위젯에 한글 직접 금지.
- 화면 이동은 go_router(`context.push(AppRoutes.xxx())`). `Navigator.push`·`MaterialPageRoute` 금지. 주소만으로 화면이 열려야 해요. 새 페이지는 `appRoutes`와 `test/app_routes_test.dart`에 추가.
- 색·글자·간격은 테마 토큰으로만(`Color(...)`·`Colors.xxx` 직접 금지). 디자인(색·글꼴·모양)은 앱마다 달라 앱 레파짓에서 정해요. 공통 모양은 `lib/widgets/common/`.
- 테스트: 규칙 함수·모델 `fromJson`·라우트 주소·주요 위젯. 위젯 테스트는 밝은·다크 테마 둘 다.

## 2. 문서 안내 (필요할 때만 읽기)

| 파일 | 언제 읽나 |
| --- | --- |
| [structure.md](structure.md) | 패키지 추가, 새 기능 폴더·파일 만들 때 |
| [state-and-data.md](state-and-data.md) | Notifier·state·mixin·모델·상수 코드를 쓸 때(예시 코드 있음) |
| [routing-style-test.md](routing-style-test.md) | 라우트·스타일·공통 위젯·dot shorthand·테스트를 쓸 때 |
| [pitfalls.md](pitfalls.md) | 빌드 오류, iOS·Android 네이티브, 로그인, 푸시, 홈 위젯 작업 전 |
| [supabase.md](supabase.md) | 운영 DB·마이그레이션·RLS·함수·Storage 작업 전 |
| [new-app.md](new-app.md) | 이 규칙으로 새 앱을 시작할 때 |

## 3. 앱 레파짓에 두는 법

- 앱 레파짓의 `AGENTS.md`(Claude 말고 Cursor·Codex·Copilot도 읽음)에는 위 0·1절만 짧게 두거나 이 폴더를 가리키는 줄만 두고, `CLAUDE.md`에는 `@AGENTS.md`를 적어요.
- 앱마다 다른 것(디자인: 색·글꼴·모양·간격, 테이블 접두어, 출시 절차)은 앱 레파짓에만 적어요.
- 공통 규칙을 바꿀 일이 생기면 앱 레파짓이 아니라 여기(`aljjangkhj/policies`의 `standards/code-rules/`)를 고쳐요.
