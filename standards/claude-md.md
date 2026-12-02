# CLAUDE.md 구조 (짧은 요약본 + docs/claude 원문)

`CLAUDE.md`(+`@AGENTS.md`)는 매 세션 자동으로 읽혀 토큰을 씁니다. 그래서 모든 앱 레파짓은 **CLAUDE.md는 6KB 이하 요약본**으로 두고, 나머지는 `docs/claude/*.md`에 원문 그대로 두고 필요할 때만 읽습니다. 라이더 가계부·물친자들이 이미 이 구조입니다.

## 규칙

- **CLAUDE.md는 3~6KB.** 6KB를 넘기지 않습니다. 넘으려 하면 새 내용을 `docs/claude/`로 보내고 표에 한 줄만 더합니다.
- **작업 기록은 CLAUDE.md에 쌓지 않습니다.** `docs/claude/history-*.md` 중 가장 최신 파일 끝에 추가하고, 30KB를 넘으면 `history-YYYY-MM-a/b/c…` 새 파일을 만듭니다.
- `AGENTS.md`(Codex·Cursor·Copilot용 코드 규칙)가 있으면 그대로 유효하게 두고, CLAUDE.md 맨 위에서 `@AGENTS.md`로 불러옵니다.
- `docs/claude/` 파일마다 맨 위에 "원래 CLAUDE.md의 어느 절에서 왔는지" 한 줄.
- 비밀값(토큰, 키스토어, 비밀번호, .p8 키, service_role 키)은 어디에도 적지 않습니다.

## 새 CLAUDE.md 구성 순서

1. `@AGENTS.md` (있을 때만)
2. 프로젝트 한 줄 요약
3. 기술 스택
4. 주요 폴더 (경로 + 한 줄 설명)
5. 빌드·테스트 명령
6. 꼭 지킬 것: 흩어진 중요·금지·필수·⚠️ 규칙을 중복 없이 한 절로. **첫 줄은 공통 규칙(`aljjangkhj/policies`의 `standards/`)을 따른다는 문구**([app-snippet/CLAUDE.md](app-snippet/CLAUDE.md)).
7. 작업 기록 위치
8. 문서 안내 표: `| 파일 | 언제 읽나 | 원래 절 |` 로 `docs/claude`의 모든 파일

뼈대는 [app-snippet/CLAUDE.md](app-snippet/CLAUDE.md)를 복사해서 씁니다.

## 검증 스크립트

[tools/check_claude_md.py](tools/check_claude_md.py) — 원본의 비어 있지 않은 모든 줄이 새 CLAUDE.md나 `docs/claude/*.md`에 남았는지(빠진 줄 0개), CLAUDE.md가 6KB 이하인지, history 파일이 30KB 이하인지 확인합니다.

```bash
curl -fsSL https://raw.githubusercontent.com/aljjangkhj/policies/main/standards/tools/check_claude_md.py -o /tmp/check_claude_md.py
git show main:CLAUDE.md > /tmp/CLAUDE.orig.md && python3 /tmp/check_claude_md.py /tmp/CLAUDE.orig.md
```

## 재구성 프롬프트 (CLAUDE.md가 6KB를 넘었을 때 그대로 붙여 넣기)

```text
이 저장소의 CLAUDE.md를 "짧은 요약본 + docs/claude 원문 이관" 구조로 재구성해 줘.
목표는 매 세션 자동으로 읽히는 CLAUDE.md(+@AGENTS.md)를 작게 만들어 토큰을 아끼는 것이야.

[규칙]
- 내용은 요약·삭제하지 말고, CLAUDE.md에서 빠지는 부분은 전부 원문 그대로 docs/claude/*.md로 옮겨.
- 새 CLAUDE.md는 3~6KB를 목표로 해. 6KB를 넘기지 마.
- AGENTS.md가 있으면 Codex/Cursor용으로 유효하게 유지하고, 맨 위에서 @AGENTS.md로 불러와.
- 토큰, 키스토어, 비밀번호, .p8 키, service_role 키 같은 비밀값은 출력하거나 커밋하지 마.
- main/기본 브랜치에 직접 커밋하지 말고 새 브랜치(chore/slim-claude-md)에서 작업해.

[새 CLAUDE.md 구성 순서]
1. @AGENTS.md (있을 때만)
2. 프로젝트 한 줄 요약
3. 기술 스택
4. 주요 폴더 (경로 + 한 줄 설명)
5. 빌드·테스트 명령
6. 꼭 지킬 것: 기존 문서에 흩어진 중요·금지·필수·⚠️ 규칙을 모두 찾아 중복 없이 한 절로 모아
7. 작업 기록 위치: "새 작업 기록은 docs/claude/history-*.md 중 가장 최신 파일 끝에 추가. 30KB를 넘으면 history-YYYY-MM-a/b/c… 새 파일을 만든다."
8. 문서 안내 표: | 파일 | 언제 읽나 | 원래 절 | 형식으로 docs/claude의 모든 파일을 나열

[docs/claude 이관]
- 주제별로 나눠: overview.md(개요), requirements.md(요구사항), app-structure.md(구조), status.md(현재 상태·다음 할 일), pending-and-cautions.md(보류·주의) 등 저장소에 맞게 정해.
- 날짜별 작업 기록은 history-YYYY-MM-a.md부터 파일 하나가 30KB 이하가 되게 나눠.
- 각 파일 맨 위에 "원래 CLAUDE.md의 어느 절에서 왔는지" 한 줄을 적어.

[검증]
- 원본 CLAUDE.md의 비어 있지 않은 모든 줄이 새 CLAUDE.md 또는 docs/claude/*.md 어딘가에 그대로 남아 있는지 스크립트로 확인하고, 빠진 줄 수를 보고해 (0이어야 함).
- 끝나면 전후 크기(바이트), 만든 파일 목록, 검증 결과를 5줄 안으로 보고해.

[공통 규칙]
- 6번 "꼭 지킬 것"의 첫 줄에 aljjangkhj/policies의 standards/를 따른다는 문구를 넣어
  (https://raw.githubusercontent.com/aljjangkhj/policies/main/standards/app-snippet/CLAUDE.md 참고).
- 검증은 https://raw.githubusercontent.com/aljjangkhj/policies/main/standards/tools/check_claude_md.py 를 써도 돼.
```

맨 아래 `[공통 규칙]` 블록만 이 레파짓에서 덧붙였고, 그 위는 받은 프롬프트 원문 그대로입니다.
