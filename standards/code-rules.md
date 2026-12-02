# 코드 규칙

Flutter + Riverpod + go_router 기준입니다.

## 폴더 구조 (기능 단위)

```
lib/
  main.dart                 # ProviderScope, runApp 만
  app.dart                  # MaterialApp.router, 테마, 공통 builder
  core/                     # 앱 전역: 라우터, 테마, 상수, 공통 위젯, 유틸
    router/
      app_router.dart       # GoRouter provider
      routes.dart           # 경로·이름 상수
    common/                 # 공통 기능(업데이트, 리뷰, 공지, 연결상태 등)
    widgets/
  features/
    <기능>/
      data/                 # API·DB 호출, DTO, repository 구현
      domain/               # 모델(불변), repository 인터페이스(필요할 때만)
      application/          # Riverpod provider / Notifier
      presentation/         # 화면, 위젯
```

- 기능 폴더끼리 서로의 `data/`를 직접 부르지 않습니다. 필요하면 provider를 통해 씁니다.
- 파일 이름은 `snake_case.dart`, 클래스는 `PascalCase`, 화면은 `XxxScreen`, 작은 단위는 `XxxView`/`XxxTile`.

## Riverpod

- 코드 생성(`riverpod_annotation` + `riverpod_generator`)으로 씁니다. `@riverpod` 함수/클래스.
- 상태 변경은 `Notifier` / `AsyncNotifier`. `StateProvider`, `StateNotifierProvider`, `ChangeNotifierProvider`는 새로 쓰지 않습니다.
- 위젯에서:
  - `build` 안에서는 `ref.watch`
  - 버튼 콜백 등 이벤트 안에서는 `ref.read(xxxProvider.notifier).메서드()`
  - 스낵바·이동 같은 부수효과는 `ref.listen`
- 비동기 값은 `AsyncValue.when(data:, loading:, error:)`로 세 가지를 모두 그립니다. 에러를 무시하지 않습니다.
- provider 안에서 `BuildContext`를 쓰지 않습니다. 화면 이동·다이얼로그는 위젯에서 합니다.
- 화면을 떠나면 필요 없는 상태는 기본(autoDispose)으로 둡니다. 앱 내내 유지할 것만 `@Riverpod(keepAlive: true)`.
- 외부 의존성(Dio, DB, SharedPreferences 등)은 provider로 감싸 주입합니다. 테스트에서 `overrides`로 바꿀 수 있게.
- 모델은 불변(`freezed` 또는 `final` 필드 + `copyWith`).

```dart
@riverpod
class TodoList extends _$TodoList {
  @override
  Future<List<Todo>> build() => ref.watch(todoRepositoryProvider).fetchAll();

  Future<void> add(String title) async {
    state = await AsyncValue.guard(() async {
      await ref.read(todoRepositoryProvider).add(title);
      return ref.read(todoRepositoryProvider).fetchAll();
    });
  }
}
```

## go_router

- `GoRouter`는 provider 하나(`appRouterProvider`, keepAlive)에서 만듭니다.
- 경로 문자열은 `core/router/routes.dart`의 상수만 씁니다. 화면 코드에 `'/detail'` 같은 문자열을 직접 쓰지 않습니다.

```dart
abstract final class Routes {
  static const home = '/';
  static const login = '/login';
  static const detail = '/detail/:id';
  static String detailOf(String id) => '/detail/$id';
}
```

- 이동 규칙
  - 탭 전환·로그인 후 홈처럼 스택을 바꿀 때: `context.go`
  - 상세 화면처럼 뒤로가기가 있어야 할 때: `context.push`
  - 결과를 받아야 할 때: `final r = await context.push<T>(...)` 후 `context.pop(result)`
- 하단 탭은 `StatefulShellRoute.indexedStack`으로 탭별 스택을 유지합니다.
- 로그인 여부에 따른 이동은 `redirect` 한 곳에서. 인증 상태 provider를 `refreshListenable`로 연결합니다. 화면마다 로그인 체크하지 않습니다.
- 경로 파라미터는 `state.pathParameters`, 큰 객체는 `extra` 대신 id를 넘기고 화면에서 provider로 다시 읽습니다(딥링크·복원 때문에).
- 없는 주소는 `errorBuilder`로 안내 화면을 보여줍니다.

## 공통 위젯·처리 위치

- `app.dart`의 `MaterialApp.router(builder: ...)`에서 감쌉니다:
  - 키보드 unfocus ([keyboard-unfocus.md](features/keyboard-unfocus.md))
  - 인터넷 끊김 띠 ([connectivity-banner.md](features/connectivity-banner.md))
- 홈 화면 진입 시 한 번: 공지 팝업 → (없으면) 인앱 업데이트 확인 → 스포트라이트 가이드(처음 한 번). 순서가 겹치지 않게 `core/common/startup_flow.dart`에서 순서대로 실행합니다.

## 그 밖에

- 문자열 상수, 색, 간격은 `core/`에 모읍니다. 화면마다 매직 넘버를 쓰지 않습니다.
- `print` 대신 `debugPrint` 또는 로거. 출시 빌드에 개인정보를 로그로 남기지 않습니다.
- `flutter analyze` 경고 0개로 커밋합니다. `analysis_options.yaml`은 `flutter_lints`(또는 `very_good_analysis`) 기반.
- 비밀값(API 키 등)은 레파짓에 커밋하지 않습니다. `--dart-define` 또는 코드매직 환경 변수로 넣습니다.
