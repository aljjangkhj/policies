<!--
각 앱 레파짓 루트의 CLAUDE.md 맨 위에 아래 내용을 그대로 붙여 넣고, <...> 칸만 채웁니다.
-->

# 공통 규칙 (먼저 읽기)

이 앱은 `aljjangkhj/policies` 레파짓의 `standards/` 공통 규칙을 따른다.
코드를 짜거나 기능을 추가하기 전에 아래를 먼저 읽는다. 이 파일과 공통 규칙이 다르면 이 파일의 "공통 규칙 예외"가 우선한다.

- 목록: https://raw.githubusercontent.com/aljjangkhj/policies/main/standards/README.md
- 코드 규칙(먼저 읽기): https://raw.githubusercontent.com/aljjangkhj/policies/main/standards/code-rules/README.md
  (자세히: `standards/code-rules/` 의 structure, state-and-data, routing-style-test, pitfalls, supabase, new-app `.md`)
- 기능별 문서: `https://raw.githubusercontent.com/aljjangkhj/policies/main/standards/features/<이름>.md`
  (in-app-update, in-app-review, keyboard-unfocus, bottom-safe-area, inquiry, spotlight-guide,
  notice-popup, social-login, guest-mode, store-assets, codemagic, connectivity-banner, legal-docs)

주소를 못 읽으면(네트워크 차단 등) `aljjangkhj/policies` 레파짓을 세션에 추가해서 `standards/`를 읽는다.
공통 규칙 문서를 고쳐야 하면 이 레파짓이 아니라 `aljjangkhj/policies`에서 고친다.

## 이 앱 정보

- slug: `<slug>`  (약관: https://aljjangkhj.github.io/policies/<slug>/privacy/ , 원격 설정: https://aljjangkhj.github.io/policies/app-config/<slug>.json)
- 로그인: <있음(카카오·구글·애플) / 없음>
- 백엔드: <Firebase / Supabase / 없음>

## 공통 규칙 예외

- <없으면 "없음". 있으면: 무엇을 / 왜>

## 공통 기능 적용 현황

- [ ] 인앱 업데이트  - [ ] 인앱 리뷰  - [ ] 키보드 unfocus  - [ ] 하단 SafeArea
- [ ] 오픈채팅 문의  - [ ] 스포트라이트 가이드  - [ ] 공지 팝업/강제 업데이트
- [ ] 소셜 로그인(2.5초 강조)  - [ ] 게스트 모드(미정)  - [ ] store/ 폴더
- [ ] codemagic.yaml  - [ ] 오프라인 띠  - [ ] 약관·처리방침 링크
