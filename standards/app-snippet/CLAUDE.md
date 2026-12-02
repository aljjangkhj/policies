<!--
앱 레파짓 CLAUDE.md의 뼈대입니다. 구성 순서는 standards/claude-md.md 를 따르고 6KB를 넘기지 않습니다.
<...> 칸만 채우고, 이 주석은 지웁니다.
-->
@AGENTS.md

# <앱 이름> (<slug>)

<프로젝트 한 줄 요약>

## 기술 스택

Flutter(Android, iOS), Riverpod 3 Notifier + freezed, go_router, supabase_flutter. 빌드는 Codemagic(`codemagic.yaml`). <Firebase 등 앱별>

## 주요 폴더

- `lib/<기능>/` : 화면 `xxx_page.dart` + `provider/` + `widgets/`
- `lib/constants.dart` : 문자열·경로·테이블 이름 상수
- `supabase/migrations/` : DB 마이그레이션
- `store/`, `tools/store_listing.py`, `release_notes.json` : 스토어 그림·문구
- <앱별>

## 빌드·테스트

```bash
flutter analyze && flutter test
dart run build_runner build
```

## 꼭 지킬 것

- **공통 규칙**: 이 앱은 `aljjangkhj/policies`의 `standards/`를 따른다. 코드를 쓰기 전에 읽는다.
  - 목록: https://raw.githubusercontent.com/aljjangkhj/policies/main/standards/README.md
  - 코드 규칙: https://raw.githubusercontent.com/aljjangkhj/policies/main/standards/code-rules/README.md
  - 기능: `.../standards/features/<이름>.md` (in-app-update, in-app-review, keyboard-unfocus, bottom-safe-area, inquiry, spotlight-guide, notice-popup, social-login, guest-mode, store-assets, codemagic, connectivity-banner, legal-docs)
  - 주소를 못 읽으면 `aljjangkhj/policies`를 세션에 추가해서 읽는다. 공통 규칙은 그 레파짓에서 고친다. 이 파일과 다르면 이 파일이 우선한다.
- 약관·처리방침: https://aljjangkhj.github.io/policies/<slug>/privacy/ (원본은 `aljjangkhj/policies`의 `<slug>/`). 바꾸면 앱 안 사본·스토어 답변도 같이.
- CLAUDE.md는 6KB 이하. 새 내용은 `docs/claude/`로(`standards/claude-md.md`).
- <앱별 금지·필수·⚠️ 규칙>

## 작업 기록

새 작업 기록은 `docs/claude/history-*.md` 중 가장 최신 파일 끝에 추가. 30KB를 넘으면 `history-YYYY-MM-a/b/c…` 새 파일을 만든다.

## 문서 안내 (필요할 때만 읽기)

| 파일 | 언제 읽나 | 원래 절 |
| --- | --- | --- |
| `docs/claude/overview.md` | 프로젝트 배경·스토어 계정 | <절> |
| `docs/claude/status.md` | 남은 할 일 확인 | <절> |
| `docs/claude/history-YYYY-MM-a.md` | 과거 결정·버그 원인 찾기(`grep`, 통째로 읽지 않기) | <절> |
