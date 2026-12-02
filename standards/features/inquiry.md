# 앱 문의·건의 → 카카오 오픈채팅

- 설정 화면에 "문의·건의하기" 메뉴를 둡니다.
- 누르면 카카오 오픈채팅 주소를 **외부 앱**으로 엽니다(카카오톡이 있으면 카카오톡, 없으면 브라우저).
- 주소는 앱에 박지 않고 원격 설정 JSON의 `inquiryUrl`에서 읽습니다([notice-popup.md](notice-popup.md#원격-설정-json)). 읽기 실패 시를 위해 앱 안에 기본값 하나를 둡니다.

```dart
Future<void> openInquiry(String url) async {
  final ok = await launchUrl(Uri.parse(url), mode: LaunchMode.externalApplication);
  if (!ok) { /* 스낵바: "카카오톡 또는 브라우저를 열 수 없어요" */ }
}
```

- 패키지 `url_launcher`. iOS `Info.plist`의 `LSApplicationQueriesSchemes`에 `kakaotalk`, `kakaolink` 추가.
- 메뉴 아래 작은 글씨로 앱 버전을 표시합니다(문의할 때 버전을 알려주기 쉽게). 패키지 `package_info_plus`.
