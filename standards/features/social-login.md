# 카카오·구글·애플 로그인 ("2.5초 로그인" 강조)

## 버튼

- 순서: 카카오 → 구글 → 애플(iOS에서는 애플을 맨 위로 올려도 됨).
- **iOS에서 카카오·구글 로그인을 넣으면 애플 로그인도 반드시 넣습니다**(App Store 심사 가이드라인 4.8).
- 로고는 각 회사의 **공식 로고**를 씁니다(카카오 로그인·Google·Apple 브랜드 가이드는 각 회사 정책이라 지켜야 함). 직접 그린 아이콘·단색 아이콘·머티리얼 아이콘 대용 금지.
- 공식 로고는 벡터로 그린 `SocialLogoWidget`(라이더 가계부 `lib/auth/widgets/social_logo_widget.dart`)이나 공식 SVG(`flutter_svg`)로 넣습니다. 버튼은 `LoginButtonWidget`, 동의 문구는 `LoginAgreementWidget`.
- 버튼 모양·크기·배치는 앱 디자인대로 정합니다.

## "2.5초 로그인" 강조

- 로그인 버튼 가까이에 **"2.5초면 로그인 끝"** 이라는 강조 문구를 둡니다(로그인이 빠르다는 걸 알리는 기능).
- 어떻게 보일지(배지·말풍선·색·움직임)는 앱 디자인대로 정합니다.

## 구현

- 패키지: `kakao_flutter_sdk_user`, `google_sign_in`, `sign_in_with_apple`, `crypto`(애플 nonce).
- 카카오톡 앱이 있으면 카카오톡으로, 없거나 `NotSupportError`면 카카오계정(웹)으로 로그인. 애플 nonce, `detectSessionInUri: false` 등은 [../code-rules/pitfalls.md](../code-rules/pitfalls.md#로그인).
- 백엔드는 Supabase `signInWithIdToken`(SDK로 받은 id 토큰). 공통 코드는 `lib/auth/social_auth.dart`.
- 로그인 중에는 버튼을 막고 로딩 표시. 사용자가 취소하면 에러 메시지 없이 조용히 원래대로.
- 로그인 화면 하단에 "로그인하면 [이용약관](…)과 [개인정보처리방침](…)에 동의하게 됩니다" + 링크([legal-docs.md](legal-docs.md)).
- 로그인이 있는 앱은 **계정 삭제** 기능과 `account-deletion` 안내 페이지가 필수입니다(스토어 정책).
