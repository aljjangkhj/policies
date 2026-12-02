# 텍스트필드 바깥을 누르면 키보드 내리기

화면마다 하지 않고 `MaterialApp.router`의 `builder`에서 한 번에 처리합니다.

```dart
MaterialApp.router(
  routerConfig: router,
  builder: (context, child) => GestureDetector(
    behavior: HitTestBehavior.translucent,
    onTap: () => FocusManager.instance.primaryFocus?.unfocus(),
    child: child,
  ),
);
```

- 스크롤 목록은 끌 때도 내려가게: `keyboardDismissBehavior: ScrollViewKeyboardDismissBehavior.onDrag`.
- 입력 칸이 여러 개인 폼은 `textInputAction: TextInputAction.next`, 마지막 칸은 `done`으로 두고 `onSubmitted`에서 다음 칸/제출.
- 다이얼로그·바텀시트는 별도 route라 위 builder가 감싸지 않습니다. 그 안에 입력칸이 있으면 `TextField(onTapOutside: (_) => FocusManager.instance.primaryFocus?.unfocus())`를 씁니다.
