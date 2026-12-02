# 앱 문의·건의 → 카카오 오픈채팅

라이더 가계부 방식(`lib/feedback/`).

- 설정의 "문의·의견 보내기"는 카카오톡 오픈채팅방 주소(`kFeedbackChatUrl`, `constants.dart`)를 **외부 앱**으로 엽니다(`url_launcher`, `LaunchMode.externalApplication`).
- 안 열리면 앱 안 문의 화면(`/feedback`)으로 갑니다. 문의는 Supabase `<접두어>_feedback` 테이블에 본인 이름으로 넣기만 하고, 읽기는 대시보드에서 합니다(RLS: insert만).
- iOS `Info.plist`의 `LSApplicationQueriesSchemes`에 `kakaotalk`, `kakaolink`.
- 설정 아래에 앱 버전을 작게 보여 줍니다(`package_info_plus`). 문의할 때 버전을 알려 주기 쉽게.
