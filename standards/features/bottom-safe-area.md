# 안드로이드 하단 내비게이션 키에 화면이 가려지지 않게

Android 15(targetSdk 35)부터 edge-to-edge가 강제되어, 3버튼 내비게이션(뒤로·홈·최근) 기기에서 하단 버튼이 키 뒤로 숨는 문제가 생깁니다.

## 권장: 앱 전체를 한 번에 감싸기

화면마다 챙기면 새 화면에서 빠지기 쉽습니다(학급 추억 앱에서 실제로 대부분 화면이 가려졌음). `MaterialApp(.router)`의 `builder` 맨 바깥에서 하단만 `SafeArea`로 감싸면 **앞으로 만드는 화면·바텀시트·대화상자까지 자동으로** 키 위로 올라갑니다.

```dart
// lib/widgets/common/system_nav_inset_widget.dart
class SystemNavInsetWidget extends StatelessWidget {
  const SystemNavInsetWidget({super.key, required this.child});
  final Widget child;

  @override
  Widget build(BuildContext context) => ColoredBox(
    color: Theme.of(context).scaffoldBackgroundColor, // 키 뒤 띠 색(앱 배경과 맞춤)
    child: SafeArea(top: false, left: false, right: false, child: child),
  );
}

// app.dart
builder: (context, child) => SystemNavInsetWidget(child: child ?? const SizedBox.shrink()),
```

- `SafeArea`가 아래 화면의 하단 여백(`padding`·`viewPadding`)을 0으로 바꾸므로, 기존 `bottomSystemInset`·`SafeArea`가 있어도 두 번 올라가지 않습니다.
- 키보드가 열리면 하단 여백이 0이 되어 입력창이 키보드에 붙습니다.
- 이 방식을 쓰면 아래 "화면마다" 규칙은 지키지 않아도 됩니다. 시험: 하단 여백을 준 가짜 화면에서 본문이 키 위에서 끝나고 아래 화면의 `bottomSystemInset`이 0인지 확인.

## 화면마다 처리(앱 전체 감싸기를 안 쓸 때)

- 공통 함수 `bottomSystemInset(context)`(= `MediaQuery.viewPaddingOf(context).bottom`, `lib/widgets/common/`)를 둡니다. 물친자들·라이더 가계부가 쓰는 이름입니다.

- 화면 하단에 고정되는 것(저장 버튼, 커스텀 하단 바, 바텀시트 버튼)은 **반드시** 아래 여백에 `bottomSystemInset(context)`를 더하거나 `SafeArea(top: false, child: ...)`로 감쌉니다.
- `Scaffold.bottomNavigationBar`에 Material `NavigationBar`/`BottomNavigationBar`를 쓰면 자동 처리됩니다. 직접 만든 위젯이면 직접 처리합니다.
- 바텀시트: `showModalBottomSheet(useSafeArea: true, ...)` + 내부 버튼 영역 `SafeArea`.
- 목록 마지막 항목이 가려지지 않게 `ListView`의 `padding`에 하단 inset을 더합니다.
- 시스템 바 배경은 투명, 아이콘 색은 테마에 맞춥니다.

```dart
SystemChrome.setEnabledSystemUIMode(SystemUiMode.edgeToEdge);
SystemChrome.setSystemUIOverlayStyle(const SystemUiOverlayStyle(
  systemNavigationBarColor: Colors.transparent,
  statusBarColor: Colors.transparent,
));
```

```dart
// 하단 고정 버튼 예
bottomNavigationBar: SafeArea(
  top: false,
  minimum: const EdgeInsets.fromLTRB(16, 0, 16, 12),
  child: FilledButton(onPressed: save, child: const Text('저장')),
),
```

## 확인

출시 전 **3버튼 내비게이션**으로 설정한 안드로이드 기기(또는 에뮬레이터: 설정 → 시스템 → 제스처 → 시스템 탐색)와 제스처 내비게이션 둘 다에서 모든 화면 하단을 확인합니다.
