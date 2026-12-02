# 인앱 업데이트

- Android: 패키지 `in_app_update` (Play Core). 새 버전이 있으면 **유연(flexible) 업데이트**로 받고, 다 받으면 스낵바로 "재시작해서 업데이트" 버튼을 보여줍니다.
- iOS: 앱 안에서 받는 방법이 없습니다. [notice-popup.md](notice-popup.md)의 `latestVersion`과 비교해 "업데이트" 버튼이 있는 팝업으로 App Store를 엽니다.
- 꼭 올려야 하는 버전(강제 업데이트)은 두 OS 모두 [notice-popup.md](notice-popup.md)의 `minVersion`으로 처리합니다. Play의 즉시(immediate) 업데이트는 쓰지 않습니다(테스트·제어가 어려움).

```dart
Future<void> checkAndroidUpdate() async {
  if (!Platform.isAndroid) return;
  try {
    final info = await InAppUpdate.checkForUpdate();
    if (info.updateAvailability == UpdateAvailability.updateAvailable &&
        info.flexibleUpdateAllowed) {
      await InAppUpdate.startFlexibleUpdate();
      // 다운로드 완료 후 스낵바 → InAppUpdate.completeFlexibleUpdate()
    }
  } catch (_) {
    // Play 스토어 설치본이 아니면(디버그·사이드로드) 실패함. 조용히 무시.
  }
}
```

- 하루 한 번만 확인합니다(마지막 확인 날짜를 기기에 저장).
- 테스트는 Play 내부 테스트 트랙에 버전 두 개를 올려서 합니다.
