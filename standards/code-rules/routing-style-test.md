# 화면 이동·스타일·공통 위젯·테스트

## 10. 화면 이동: go_router (path 기본, extra 최소)

- `Navigator.push`, `MaterialPageRoute`, `PageRouteBuilder`로 페이지를 열지 않아요.
  - 위에 쌓기: `context.push(AppRoutes.xxx(...))`
  - 기록을 바꿔 이동(스플래시 → 홈, 탈퇴 후 처음으로): `context.go(...)`
  - 돌아온 뒤 할 일: `context.push(...).then(...)`
  - 뒤로 가기·닫기: `context.pop()` 또는 `Navigator.pop(context)`
- 경로 문자열은 `lib/constants.dart`의 `kRouteXxx`에 둬요.
  - 라우트 정의는 `router/app_router.dart`의 `appRoutes`
  - 주소 만들기는 `router/app_routes.dart`의 `AppRoutes.xxx()`
- **주소(path·query)만으로 화면이 열려야 해요.** 딥링크·웹 새로고침으로 들어와도 같은 화면이 나와야 해서예요.
  - 화면을 구분하는 값은 path(`/item/:id/edit`), 부가 값은 query(`?lat=..&lng=..`)에 담아요.
  - `extra`는 이미 가진 데이터를 다시 읽지 않으려는 **캐시로만** 써요. 없으면 주소의 id로 다시 읽어요(로더 위젯 예: 물친자들 `PlaceRouteLoaderWidget`).
  - 화면 객체·콜백·컨트롤러를 `extra`로 넘기지 않아요.
- 새 페이지를 만들면 `appRoutes`에 경로를 추가하고, `test/app_routes_test.dart`에 주소 테스트를 더해요.
- 다이얼로그·바텀시트는 페이지가 아니라서 `showDialog`/`showModalBottomSheet`로 열어요.
- 소셜 로그인 콜백 주소가 라우터로 들어가지 않게 딥링크 라우팅을 꺼 둬요: 안드로이드 `flutter_deeplinking_enabled`, iOS `FlutterDeepLinkingEnabled`를 false로. 앱 딥링크를 만들 때 다시 켜요.

## 11. 스타일·공통 위젯

- 색은 테마 토큰으로만 가져와요(예: `AppColors.of(context)`의 `background`, `foreground`, `muted`, `border`, `subtle`). 화면에서 `Color(...)`·`Colors.xxx`를 직접 쓰지 않아요. 
- 글자·간격은 `lib/theme/`의 토큰을 써요.
- **디자인(색·글꼴·그림자·테두리·모양)은 공통 규칙이 아니에요.** 앱마다 정해 앱 레파짓(CLAUDE.md·`lib/theme/`)에 둬요. 여기는 "토큰으로만 쓴다"는 코드 방식만 정해요.
- 여러 곳에서 같은 `TextStyle`/`BoxDecoration`을 쓰면 `theme/common_styles.dart`에 한 번만 만들어 둬요. 색이 테마를 따라야 하면 `muted12Text(context)`처럼 context를 받는 함수로 둬요.
- `ListTile`처럼 눌림 효과가 있는 위젯을 색 있는 `Container`로 감싸면 효과가 가려져서 오류가 나요. 카드 모양이 필요하면 `Card`(모양은 테마에서)를 써요.
- 두 곳 이상에서 같은 모양의 위젯은 `lib/widgets/common/`으로 빼요(확인 팝업, 안내 팝업, 토스트, 카드, 지연 로딩 표시 등). 뺄 때는 화면이 1px도 안 바뀌게 기존 값을 그대로 옮겨요.
- 바텀시트나 하단에 붙는 화면은 아래 여백에 `bottomSystemInset(context)`(= `MediaQuery.viewPaddingOf(context).bottom`)를 더해요. 안드로이드 하단 버튼과 iOS 홈 표시줄에 가려지지 않게요. ([../features/bottom-safe-area.md](../features/bottom-safe-area.md))

### Dot shorthand (Dart 3.10+)

- 받는 쪽 타입이 정해져 있으면 타입 이름을 빼고 `.멤버`로 써요.
  - 이름 붙은 인자: `mainAxisAlignment: .center`, `fontWeight: .bold`, `padding: const .all(16)`, `borderRadius: .circular(12)`, `behavior: .floating`
  - 비교와 분기: `state.phase == .working`, `case .liked:`, 스위치 식 `.loading => ...`
- `const`는 지우지 말고 `const .all(16)`처럼 그대로 둬요.
- 받는 쪽 타입을 알 수 없는 곳(`var x = ...`, `dynamic`, 반환값 추론 등)과 색(`Colors.white`처럼 다른 클래스의 상수)은 원래대로 타입 이름을 써요.
- 바꾼 뒤 `flutter analyze`가 통과하면 값은 같아요.

## 12. 테스트

- 테스트 대상: 규칙 함수(`xxx_rules.dart`), 모델 `fromJson`(빈 값·잘못된 형식), 라우트 주소, 주요 위젯.
- 위젯 테스트는 실제 앱 테마(`appLightTheme()`, `appDarkTheme()` 둘 다)로 감싸서 돌려요(테마 때문에 나는 레이아웃 오류를 잡으려고).
- 저장소·오늘 날짜가 필요한 테스트는 `test/test_helpers.dart`에 `mockPrefs(...)`, `scoped(...)` 같은 도우미를 두고 써요. 실제 폰 크기가 필요하면 `tester.view.physicalSize`를 바꿔요(작은 기본 화면에서는 하단 탭에 가려 탭이 빗나가요).
- Supabase가 필요한 위젯 테스트는 `Supabase.initialize(url: 'http://localhost:1', publishableKey: 'x')`로 초기화해요.
