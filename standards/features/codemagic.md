# 코드매직(Codemagic) 빌드·배포

물친자들에서 시작해 라이더 가계부가 같은 방식으로 쓰는 구성입니다. 자세한 설정 예: 라이더 가계부 `docs/codemagic-setup.md`, 물친자들 `docs/release_codemagic.md`.

## 태그로 출시

| 태그 | 워크플로 | 하는 일 |
|---|---|---|
| `v1.2.0` | `android-production` + `ios-production` | Play 내부 테스트 + App Store 심사 제출(승인되면 자동 출시) |
| `android-v1.2.0` | `android-production` | 안드로이드만 |
| `ios-v1.2.0` | `ios-production` | 아이폰만 |
| `testflight-v1.2.0` | `ios-release` | TestFlight만 |

버튼 전용: `release`(Play 내부 테스트 + TestFlight), `ios-metadata`(App Store 문구·스크린샷·What's New), `android-metadata`(Play 문구·아이콘·그래픽·스크린샷).

## 규칙

- 모든 워크플로는 `flutter analyze`·`flutter test`를 먼저 돌리고, 실패하면 올리지 않습니다.
- 빌드 번호는 `1000 + PROJECT_BUILD_NUMBER`로 자동. `pubspec.yaml`의 버전 이름(`1.2.0`)만 사람이 올립니다.
- Play 프로덕션 승격은 Play 콘솔에서 사람이 합니다. 첫 프로덕션 출시 전에는 `submit_as_draft: true`.
- Xcode는 26.6으로 고정(27 SDK는 UIScene 필수, [../code-rules/pitfalls.md](../code-rules/pitfalls.md)).
- 출시노트는 루트 `release_notes.json`. 버전마다 고칩니다.
- **빌드 분 아끼기**(월 500분): 안드로이드는 PC에서 직접 설치해 시험, 같은 빌드 다시 돌리기 피하기. `android-production`과 `android-metadata`는 차례로, iOS는 심사 제출 전에 `ios-metadata` 먼저.

## 계정 단위로 같이 쓰는 이름 (값은 Codemagic에만, 레파짓에 커밋 금지)

| 종류 | 이름 |
|---|---|
| App Store Connect 연동 | `zeronet_asc` |
| 변수 그룹 | `asc_api`(App Store Connect API 키), `google_play`(`GCLOUD_SERVICE_ACCOUNT_CREDENTIALS`) |
| iOS 인증서 | 같은 Apple Distribution 인증서, 앱마다 App Store 프로파일 |
| Android 키스토어 | 앱마다 `<앱>_upload` 참조 이름 |

- Supabase URL·publishable 키, 로그인 클라이언트 ID 같은 공개 값은 `config/app.json`(앱 자산)에서 읽으므로 Codemagic에 넣지 않습니다.
- 플레이 인증 JSON은 셸 인자로 넘기지 않고 임시 파일(`--json_key`)로 씁니다.
