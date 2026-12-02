# 인앱 업데이트 (선택 업데이트)

라이더 가계부 `lib/app_update/`, 물친자들 `lib/update/` 방식. 꼭 올려야 하는 버전은 [notice-popup.md](notice-popup.md)의 `min_version`으로 처리합니다.

- 메인이 처음 뜰 때(공지 다음, 사용법 안내 전) **이번 실행에 한 번** 확인합니다.
- 새 버전이 있으면 "새 버전이 나왔어요"(나중에 · 업데이트).
- **안드로이드**: Play 인앱 업데이트(`in_app_update`). Play로 설치한 앱만 됩니다. "업데이트" → Play 업데이트 화면, 안 되면 Play 스토어 페이지. 디버그·사이드로드 설치본에선 실패하니 조용히 무시합니다.
- **아이폰**: 애플엔 인앱 업데이트가 없어 App Store 조회(`https://itunes.apple.com/lookup?bundleId=<번들ID>&country=kr`)의 `version`과 지금 버전(`package_info_plus`)을 비교하고, "업데이트" → App Store 페이지. 출시 뒤 조회에 반영되기까지 몇 시간 걸릴 수 있습니다.
- "나중에"를 누른 같은 버전은 3일 뒤 다시 묻습니다(`kAppUpdateRemindAfter`, 기기 저장 `app_update.*`).
- 판단 함수: `isNewerVersion`, `shouldAskUpdate`, `appStoreVersionOf` (`app_update_rules.dart`, 테스트 필수).
