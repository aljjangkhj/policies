# 카카오·구글·애플 로그인 ("2.5초 로그인" 강조)

## 버튼

- 순서: 카카오 → 구글 → 애플(iOS에서는 애플을 맨 위로 올려도 됨).
- **iOS에서 카카오·구글 로그인을 넣으면 애플 로그인도 반드시 넣습니다**(App Store 심사 가이드라인 4.8).
- 각 회사의 **공식 로고·색**을 씁니다. 직접 그린 아이콘, 단색 아이콘, 머티리얼 아이콘 대용 금지 → "더 현실적인" 아이콘.
  - 카카오: 노란 배경(#FEE500), 검은 말풍선 심볼, 문구 "카카오 로그인"(카카오 로그인 디자인 가이드)
  - 구글: 흰 배경 + 컬러 "G" 로고, "Google로 계속하기"(Google 브랜드 가이드)
  - 애플: 검정(또는 흰) 배경 + 사과 로고, "Apple로 계속하기". `sign_in_with_apple`의 `SignInWithAppleButton` 사용 권장
- 로고는 라이더 가계부처럼 공식 모양을 그대로 그린 `SocialLogoWidget`(`lib/auth/widgets/social_logo_widget.dart`, 벡터 경로)으로 그리거나 공식 SVG(`flutter_svg`)를 씁니다. 버튼은 `LoginButtonWidget`, 동의 문구는 `LoginAgreementWidget`.
- 버튼 높이·모서리·너비를 셋 다 같게. 높이 52 이상, 좌우 꽉 채움.

## "2.5초 로그인" 강조

- 버튼 묶음 바로 위에 말풍선/배지: **"⚡ 2.5초면 로그인 끝!"**
- 강조 색은 앱 주 색상, 살짝 통통 튀는 애니메이션 1회(반복 금지).
- 문구는 앱마다 같게 유지합니다. 바꾸려면 이 문서를 고칩니다.

## 구현

- 패키지: `kakao_flutter_sdk_user`, `google_sign_in`, `sign_in_with_apple`, `crypto`(애플 nonce).
- 카카오톡 앱이 있으면 카카오톡으로, 없거나 `NotSupportError`면 카카오계정(웹)으로 로그인. 애플 nonce, `detectSessionInUri: false` 등은 [../code-rules/pitfalls.md](../code-rules/pitfalls.md#로그인).
- 백엔드는 Supabase `signInWithIdToken`(SDK로 받은 id 토큰). 공통 코드는 `lib/auth/social_auth.dart`.
- 로그인 중에는 버튼을 막고 로딩 표시. 사용자가 취소하면 에러 메시지 없이 조용히 원래대로.
- 로그인 화면 하단에 "로그인하면 [이용약관](…)과 [개인정보처리방침](…)에 동의하게 됩니다" + 링크([legal-docs.md](legal-docs.md)).
- 로그인이 있는 앱은 **계정 삭제** 기능과 `account-deletion` 안내 페이지가 필수입니다(스토어 정책).
