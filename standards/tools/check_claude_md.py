#!/usr/bin/env python3
"""CLAUDE.md 재구성 검증.

원본 CLAUDE.md의 비어 있지 않은 모든 줄이 새 CLAUDE.md 또는 docs/claude/*.md 어딘가에
그대로(앞뒤 공백만 무시) 남아 있는지 확인하고, 크기를 알려 줘요.

사용 (앱 레파짓 루트에서):
  git show <원래 브랜치>:CLAUDE.md > /tmp/CLAUDE.orig.md
  python3 check_claude_md.py /tmp/CLAUDE.orig.md
빠진 줄이 0이 아니면 종료 코드 1.
"""
import pathlib
import sys

LIMIT = 6 * 1024


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    orig = pathlib.Path(sys.argv[1])
    new = pathlib.Path("CLAUDE.md")
    docs = sorted(pathlib.Path("docs/claude").glob("*.md"))
    corpus = set()
    for p in [new, *docs]:
        corpus.update(l.strip() for l in p.read_text(encoding="utf-8").splitlines())
    missing = [
        l for l in orig.read_text(encoding="utf-8").splitlines()
        if l.strip() and l.strip() not in corpus
    ]
    size = new.stat().st_size
    print(f"원본 {orig.stat().st_size}B → 새 CLAUDE.md {size}B (한도 {LIMIT}B{' 초과!' if size > LIMIT else ''})")
    for p in docs:
        kb = p.stat().st_size
        flag = " 30KB 초과!" if p.name.startswith("history-") and kb > 30 * 1024 else ""
        print(f"  {p} {kb}B{flag}")
    print(f"빠진 줄: {len(missing)}")
    for l in missing[:20]:
        print("  -", l[:120])
    return 1 if missing or size > LIMIT else 0


if __name__ == "__main__":
    sys.exit(main())
