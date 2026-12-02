# 이 레파짓

모든 앱이 함께 쓰는 공통 레파짓이다. GitHub Pages(https://aljjangkhj.github.io/policies/)로 공개된다.

- `<slug>/` : 앱별 이용약관·개인정보처리방침·계정 삭제 안내. 앱 목록은 `_data/apps.yml`. 새 앱은 `_template/README.md`.
- `app-config/<slug>.json` : 앱이 읽는 원격 설정(공지 팝업, 강제 업데이트 버전, 오픈채팅 주소). 형식은 `standards/features/notice-popup.md`.
- `standards/` : 모든 앱 레파짓이 따르는 코드 규칙과 공통 기능. 시작은 `standards/README.md`.

## 고칠 때

- slug와 공개 주소는 바꾸지 않는다(스토어·앱에 등록돼 있음).
- `app-config/*.json`은 필드를 지우거나 이름을 바꾸지 않는다. 추가만 한다. 출시된 앱이 읽고 있다.
- `standards/`를 바꾸면 `standards/README.md`의 표도 맞춘다. 앱 레파짓에 붙이는 문구는 `standards/app-snippet/CLAUDE.md`.
- 약관 문서를 고치면 루트 `README.md`의 "원본과 맞추기" 표에 있는 앱 쪽 원본도 같이 고쳐야 한다고 사용자에게 알린다.
