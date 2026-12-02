# 인터넷 끊김 시 상단 경고 띠

인터넷이 안 되면 화면 **맨 위에 빨간(경고색) 띠**로 "인터넷 연결이 없어요. 일부 기능이 동작하지 않아요"를 보여줍니다. 다시 연결되면 띠가 사라집니다(잠깐 초록 "다시 연결됐어요" 후 사라져도 좋음).

## 구현

- 패키지: `connectivity_plus`(망 변화 감지) + `internet_connection_checker_plus`(실제 인터넷 확인). 와이파이에 붙어 있어도 인터넷이 안 되는 경우를 잡기 위해 둘 다 씁니다.
- 상태는 keepAlive provider 하나(`connectivityStatusProvider`, `Stream<bool>`)에서 관리합니다.
- 띠는 `MaterialApp.router`의 `builder`에서 모든 화면 위에 얹습니다. 화면마다 넣지 않습니다.

```dart
builder: (context, child) => Column(
  children: [
    const OfflineBanner(),           // 온라인이면 SizedBox.shrink()
    Expanded(child: child!),
  ],
),
```

- 띠는 상태바 아래에 오도록 `SafeArea(bottom: false)` 안에 그립니다. 띠가 보일 때는 아래 화면의 상단 inset을 0으로(`MediaQuery.removePadding(removeTop: true)`) 해 두 번 밀리지 않게 합니다.
- 띠 높이 변화는 `AnimatedSize`로 부드럽게.
- 오프라인일 때 네트워크가 필요한 버튼을 누르면 에러 대신 "인터넷 연결 후 다시 시도해 주세요" 스낵바.
- 앱 시작 시 오프라인이어도 앱은 열려야 합니다(캐시·로컬 데이터로).
