# 새 앱 추가 방법

1. 앱의 slug(주소용 영문 이름)를 정한다. 예: `rider-ledger`
2. 루트에 `<slug>/` 폴더를 만들고 이 폴더의 `index.md`, `privacy.md`, `terms.md`를 복사한다.
3. 세 파일의 `SLUG`, `앱이름`을 바꾸고 본문을 채운다. 주체는 "<앱이름> 운영자"로 쓰고 개인 이름은 쓰지 않는다.
4. `_data/apps.yml`에 앱을 추가한다.
5. `_template/app-config.json`을 `app-config/<slug>.json`으로 복사해서 채운다(공지·강제 업데이트·문의 주소).
6. 앱 레파짓 `CLAUDE.md` 맨 위에 `standards/app-snippet/CLAUDE.md` 내용을 붙인다.
7. 푸시하면 1~2분 뒤 `https://aljjangkhj.github.io/policies/<slug>/privacy/` 로 열린다.

이 폴더(`_template`)는 밑줄로 시작해서 사이트에 올라가지 않는다.
