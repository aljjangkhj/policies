# 코드매직(Codemagic) 빌드·배포

모든 앱은 레파짓 루트에 `codemagic.yaml`을 두고 코드매직으로 스토어 빌드를 만듭니다. 로컬에서 출시 빌드를 올리지 않습니다.

## 워크플로 (이름 고정)

| 이름 | 언제 | 하는 일 |
|---|---|---|
| `android-release` | `v*` 태그 푸시 | `flutter build appbundle` → Google Play **내부 테스트** 트랙 |
| `ios-release` | `v*` 태그 푸시 | `flutter build ipa` → **TestFlight** |

- 프로덕션 출시는 콘솔에서 사람이 승급합니다(자동 출시 금지).
- 빌드 번호는 코드매직이 올립니다: Android `latest_google_play_build_number + 1`, iOS `latest_testflight_build_number + 1`. `pubspec.yaml`의 `version`은 `x.y.z`만 사람이 고칩니다.
- 빌드 전에 `flutter analyze`, `flutter test` 실행. 실패하면 배포하지 않습니다.

## 비밀값

코드매직 **환경 변수 그룹**에 넣고 yaml에서는 그룹 이름만 참조합니다. 레파짓에 커밋 금지.

| 그룹 | 내용 |
|---|---|
| `google_play` | `GCLOUD_SERVICE_ACCOUNT_CREDENTIALS` |
| `keystore` | 업로드 키스토어(코드매직 Code signing identities에 등록, 참조 이름 `keystore_reference`) |
| `app_store_connect` | App Store Connect API 키(코드매직 Integrations에 등록) |
| `<slug>_env` | 앱별 `--dart-define` 값 |

## 뼈대

```yaml
workflows:
  android-release:
    name: Android release
    instance_type: mac_mini_m2
    environment:
      flutter: stable
      android_signing: [keystore_reference]
      groups: [google_play, <slug>_env]
    triggering:
      events: [tag]
      tag_patterns: [{ pattern: 'v*' }]
    scripts:
      - flutter pub get
      - flutter analyze
      - flutter test
      - |
        BUILD=$(($(google-play get-latest-build-number --package-name "$PACKAGE_NAME" --tracks internal) + 1))
        flutter build appbundle --release --build-number=$BUILD
    artifacts: [build/**/outputs/**/*.aab]
    publishing:
      google_play:
        credentials: $GCLOUD_SERVICE_ACCOUNT_CREDENTIALS
        track: internal

  ios-release:
    name: iOS release
    instance_type: mac_mini_m2
    integrations:
      app_store_connect: <등록한 API 키 이름>
    environment:
      flutter: stable
      ios_signing:
        distribution_type: app_store
        bundle_identifier: <번들 ID>
      groups: [<slug>_env]
    triggering:
      events: [tag]
      tag_patterns: [{ pattern: 'v*' }]
    scripts:
      - flutter pub get
      - xcode-project use-profiles
      - |
        BUILD=$(($(app-store-connect get-latest-testflight-build-number "$APP_STORE_APP_ID") + 1))
        flutter build ipa --release --build-number=$BUILD --export-options-plist=/Users/builder/export_options.plist
    artifacts: [build/ios/ipa/*.ipa]
    publishing:
      app_store_connect:
        auth: integration
        submit_to_testflight: true
```

## 출시 순서

1. `pubspec.yaml` 버전 올림 → 커밋
2. `git tag v1.2.0 && git push origin v1.2.0`
3. 내부 테스트/TestFlight에서 확인 → 콘솔에서 프로덕션 출시
4. 양쪽 출시 후 필요하면 [notice-popup.md](notice-popup.md)의 `latestVersion`/`minVersion` 갱신
