# 텍스트필드 바깥을 누르면 키보드 내리기

라이더 가계부 방식(`KeyboardDismissWidget`, `KeyboardDismissObserver`)을 기준으로 합니다.

## 1. 빈 곳을 누르면 내리기 — `KeyboardDismissWidget`

모바일 TextField는 밖을 눌러도 키보드가 안 내려갑니다. 화면마다 하지 않고 앱 전체를 한 번 감쌉니다(`lib/widgets/common/`).

```dart
class KeyboardDismissWidget extends StatelessWidget {
  const KeyboardDismissWidget({super.key, required this.child});
  final Widget child;

  @override
  Widget build(BuildContext context) => GestureDetector(
        behavior: .translucent,
        onTap: () => FocusManager.instance.primaryFocus?.unfocus(),
        child: child,
      );
}

// app.dart
MaterialApp.router(
  routerConfig: router,
  builder: (context, child) => KeyboardDismissWidget(child: child!),
);
```

- 입력이 많은 스크롤 화면은 `keyboardDismissBehavior: .onDrag`도 줍니다.
- 다이얼로그·바텀시트 안 입력칸은 `TextField(onTapOutside: (_) => FocusManager.instance.primaryFocus?.unfocus())`.

## 2. 화면·팝업을 닫으면 키보드가 다시 올라오는 문제 — `KeyboardDismissObserver`

팝업·화면을 닫으면 아래 화면이 예전 입력칸에 포커스를 되돌려 키보드가 다시 올라옵니다(아이폰에서 잘 보임).

- 라우터와 탭 내비게이터마다 `KeyboardDismissObserver`(`lib/router/`, `NavigatorObserver`에서 push/pop 때 unfocus)를 붙입니다.
- 탭을 바꿀 때도 포커스를 풉니다.
- 옵저버는 내비게이터마다 **새로 만듭니다**(하나를 여러 곳에 붙이면 오류).

## 3. 폼

- 입력칸이 여러 개면 `textInputAction: .next`, 마지막 칸은 `.done`, `onSubmitted`에서 다음 칸/제출.
