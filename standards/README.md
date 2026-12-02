# 앱 공통 규칙 (standards)

모든 앱 레파짓(Flutter)이 따르는 공통 규칙과 공통 기능 목록입니다.
앱 레파짓의 `CLAUDE.md`는 이 폴더를 가리키고, 작업 전에 여기를 먼저 읽습니다.

- 원본 주소: https://github.com/aljjangkhj/policies/tree/main/standards
- 원문(raw): `https://raw.githubusercontent.com/aljjangkhj/policies/main/standards/<파일>`
- 앱 레파짓에 붙일 `CLAUDE.md` 내용: [`app-snippet/CLAUDE.md`](app-snippet/CLAUDE.md)

## 우선순위

1. 앱 레파짓의 `CLAUDE.md`에 적힌 앱별 예외
2. 이 폴더(`standards/`)의 공통 규칙
3. 그 밖의 일반 관례

앱별 예외는 앱 레파짓 `CLAUDE.md`의 "공통 규칙 예외" 칸에 이유와 함께 적습니다. 여러 앱에 같은 예외가 생기면 이 폴더의 규칙을 고칩니다.

## 코드 규칙

- [code-rules/README.md](code-rules/README.md) — 작업 원칙과 핵심 규칙 요약(먼저 읽기)
  - 폴더 구조, Riverpod Notifier + freezed, SupabaseMixin, context mixin, 모델, 상수, go_router, 스타일, 테스트, 함정
  - 물친자들·라이더 가계부에서 쓰던 규칙을 모은 것

## 공통 기능 체크리스트

새 앱은 아래를 모두 갖추고 출시합니다. 기존 앱은 손볼 때마다 빠진 것을 채웁니다.

| # | 기능 | 문서 | 상태 |
|---|---|---|---|
| 1 | 인앱 업데이트 (Android) | [features/in-app-update.md](features/in-app-update.md) | 필수 |
| 2 | 인앱 리뷰 | [features/in-app-review.md](features/in-app-review.md) | 필수 |
| 3 | 텍스트필드 바깥 탭 시 키보드 내리기(unfocus) | [features/keyboard-unfocus.md](features/keyboard-unfocus.md) | 필수 |
| 4 | 안드로이드 하단 내비게이션 키에 화면 안 가리기 | [features/bottom-safe-area.md](features/bottom-safe-area.md) | 필수 |
| 5 | 앱 문의·건의 → 카카오 오픈채팅 | [features/inquiry.md](features/inquiry.md) | 필수 |
| 6 | 앱 소개(가이드) → 스포트라이트 | [features/spotlight-guide.md](features/spotlight-guide.md) | 필수 |
| 7 | 메인 공지 팝업 (강제 업데이트 포함) | [features/notice-popup.md](features/notice-popup.md) | 필수 |
| 8 | 카카오·구글·애플 로그인, "2.5초 로그인" 강조 | [features/social-login.md](features/social-login.md) | 로그인 있는 앱 필수 |
| 9 | 게스트로 구경하기 | [features/guest-mode.md](features/guest-mode.md) | **미정** |
| 10 | 스토어 스크린샷은 프로젝트 안에 | [features/store-assets.md](features/store-assets.md) | 필수 |
| 11 | 코드매직 빌드·배포 | [features/codemagic.md](features/codemagic.md) | 필수 |
| 12 | 인터넷 끊김 시 상단 경고 띠 | [features/connectivity-banner.md](features/connectivity-banner.md) | 필수 |
| 13 | 이용약관·개인정보처리방침은 이 레파짓에 | [features/legal-docs.md](features/legal-docs.md) | 필수 |

## 원격 설정 (공지·강제 업데이트·문의 주소)

공지 팝업, 강제 업데이트 기준 버전, 오픈채팅 주소는 앱에 박지 않고
이 레파짓의 `app-config/<slug>.json`에 둡니다. GitHub Pages로 공개되어 앱이 읽습니다.

- 주소: `https://aljjangkhj.github.io/policies/app-config/<slug>.json`
- 형식: [features/notice-popup.md](features/notice-popup.md#원격-설정-json)
- 고치고 푸시하면 1~2분 뒤 반영. 앱 업데이트 없이 공지·강제 업데이트를 걸 수 있습니다.

## 이 폴더를 고칠 때

- 규칙을 바꾸면 이 README의 표와 해당 문서를 같이 고칩니다.
- 이미 출시된 앱에 영향이 있는 변경(예: JSON 형식 변경)은 필드를 지우지 말고 추가만 합니다.
