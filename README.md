# policies

앱 이용약관·개인정보처리방침을 모아 GitHub Pages로 공개하는 저장소입니다.

- 사이트: https://aljjangkhj.github.io/policies/
- 앱 하나당 폴더 하나: `<slug>/index.md`, `privacy.md`, `terms.md`
- 앱 목록은 `_data/apps.yml` 한 곳에서 관리합니다. 첫 화면 목록은 여기서 자동으로 만들어집니다.
- 새 앱 추가 방법: `_template/README.md`
- **모든 앱 레파짓의 공통 코드 규칙·공통 기능: [`standards/`](standards/README.md)**

## 주소 규칙

`https://aljjangkhj.github.io/policies/<slug>/privacy/`, `https://aljjangkhj.github.io/policies/<slug>/terms/`

slug는 한 번 정하면 바꾸지 않습니다. 스토어와 앱에 등록된 주소가 깨집니다.

## 원본과 맞추기

| 앱 | 원본 위치 |
|---|---|
| 견종백과 | `aljjangkhj/dog-breed-encyclopedia` 의 `assets/legal/privacy.md`, `terms.md` |
| Zero-Net | 이 저장소(`zeronet/`)가 원본. 앱은 웹 주소만 연다 |
| 테계부 | `aljjangkhj/teledger` 의 `docs/legal/privacy.html` |
| 물친자들 | `aljjangkhj/mulchinjadeul` 의 `assets/legal/privacy.txt`(공개용 HTML `docs/legal/privacy.html`도 같은 내용) |
| 라이더 가계부 | `aljjangkhj/delivery-ledger` 의 `assets/legal/privacy.txt`(처리방침), `assets/legal/terms.txt`(이용약관), `docs/store/account-deletion.txt`(계정 삭제 안내) |
| 이얼리 (Yearly) | 이 저장소(`memories/`)가 원본. 앱은 웹 주소만 연다. 초대 페이지(`invite`·`start`·`role`·`team.html`)와 고객 지원(`support.md`)의 메뉴 이름·들어오는 순서는 `aljjangkhj/memories` 의 `lib/constants.dart` 를 따른다 |

앱 안의 문서를 고치면 이 저장소도 같이 고칩니다. 앱과 웹의 내용이 다르면 안 됩니다.
