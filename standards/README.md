# 앱 공통 규칙 (standards)

모든 앱 레파짓(Flutter)이 따르는 공통 규칙과 공통 기능 목록입니다.
앱 레파짓의 `CLAUDE.md`는 이 폴더를 가리키고, 작업 전에 여기를 먼저 읽습니다.

- 원본 주소: https://github.com/aljjangkhj/policies/tree/main/standards
- 원문(raw): `https://raw.githubusercontent.com/aljjangkhj/policies/main/standards/<파일>`
- 앱 레파짓 `CLAUDE.md` 뼈대: [`app-snippet/CLAUDE.md`](app-snippet/CLAUDE.md) (6KB 이하 규칙: [`claude-md.md`](claude-md.md))

## 공통으로 하는 것 / 안 하는 것

- **공통**: 기능(무엇을 하는지·언제·어떤 흐름), 코드 구조·규칙, 출시·운영 방식.
- **공통 아님**: 디자인(색·글꼴·모양·크기·애니메이션). 앱마다 다르니 각 앱 레파짓에서 정합니다. 이 폴더 문서에 디자인 값이 보이면 지웁니다.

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

## 원격 설정 (공지·강제 업데이트)

공지 팝업과 강제 업데이트 기준 버전은 앱마다 Supabase `<접두어>_app_flags` 테이블에서 켜고 끕니다(대시보드에서만, 앱 업데이트 없이). 형식: [features/notice-popup.md](features/notice-popup.md).

## CLAUDE.md 구조

- [claude-md.md](claude-md.md) — 앱 레파짓의 `CLAUDE.md`를 짧은 요약본(6KB 이하) + `docs/claude/` 원문으로 나누는 규칙과 재구성 프롬프트

## 이 폴더를 고칠 때

- 규칙을 바꾸면 이 README의 표와 해당 문서를 같이 고칩니다.
- 기능 문서는 실제 앱(물친자들·라이더 가계부) 구현을 기준으로 씁니다. 앱에서 더 나은 방식이 생기면 여기도 고칩니다.
