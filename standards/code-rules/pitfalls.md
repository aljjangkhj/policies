# 미리 알아 둘 함정 (Flutter·iOS·Android·로그인)

> 라이더 가계부·물친자들에서 실제로 겪은 것들이에요. Supabase 쪽은 [supabase.md](supabase.md).

## Flutter

- `String.fromEnvironment` 값은 `--dart-define`으로 실행할 때만 들어가요. IDE ▶ 버튼은 옵션을 안 넣어서 값이 비어요. 꼭 필요한 공개 설정은 앱 자산 파일(`config/app.json`)로 읽어요.
- 테마에서 `ElevatedButton`을 `minimumSize: Size.fromHeight(56)`(가로 무한)로 두면 `Row` 안에서 레이아웃 오류가 나요. 테마는 가로 0으로 두고, Row 안 버튼은 `minimumSize`를 따로 줘요.
- 같은 GlobalKey가 동시에 두 번 그려지면 오류가 나요. 겹칠 수 있는 화면에는 필요할 때만 키를 붙여요(스포트라이트 가이드 키 주의).
- 화면 글자에 ▶·☀·✔ 같은 기호를 그냥 쓰면 폰이 컬러 이모지로 그려요(▶ → 노란 ▶️). `Icon`을 쓰거나, 네이티브 위젯 글자는 기호 뒤에 U+FE0E를 붙여요. 테스트 화면에선 안 보여서 놓치기 쉬워요.
- `runApp` 전 초기화(FCM 등)에는 `.timeout()`을 걸어요. 기다릴 필요 없는 일(토큰 동기화 등)은 `unawaited`로 돌려요.
- 키보드 관련은 [../features/keyboard-unfocus.md](../features/keyboard-unfocus.md)(밖을 눌러 내리기, 팝업을 닫으면 키보드가 다시 올라오는 문제).

## iOS

- AppDelegate를 UIScene(`FlutterImplicitEngineDelegate`) 방식으로 두면 플러그인이 늦게 등록돼 firebase_messaging이 APNs 등록을 못 하고(토큰 없음) `getInitialMessage`가 끝나지 않아요. `flutter create` 기본 템플릿이 UIScene 방식이라 푸시를 붙일 때 바꿔요.
  - `didFinishLaunching`에서 `GeneratedPluginRegistrant.register(with: self)`를 불러요.
  - Info.plist의 scene 설정을 지워요.
  - ⚠️ 이 방식은 iOS 27 SDK(Xcode 27)로 빌드하면 iOS 27 기기에서 켜자마자 꺼져요(애플이 UIScene 필수화, 라이더 가계부 2.0.0(1075) 심사 거절). 그래서 `codemagic.yaml`의 Xcode를 26.6으로 고정해 뒀어요. 애플이 27 SDK를 필수로 하기 전(보통 4월)에 UIScene으로 옮기고(플러그인 등록 시점·`application(_:open:)` 처리를 scene 쪽으로) TestFlight로 확인한 뒤 고정을 풀어요.
  - firebase_messaging 17.2.0부터는 UIScene을 그대로 두고 쓰는 길이 있어요(패키지 README "iOS apps using UIScene"). `AppDelegate`의 `didFinishLaunching`에서 `super`를 부르기 전에 `FLTFirebaseMessagingPlugin.configureNotificationCenterDelegate()`를 불러요(`import firebase_messaging`). 이얼리가 이 방식이고, 실기기에서 꺼진 앱을 알림으로 여는 것은 아직 확인 전이에요(2026-12-27).
- `firebase_core`·`firebase_messaging`·`firebase_crashlytics`는 늘 같이 올려요. 패키지마다 찾는 Firebase 아이폰 SDK 버전이 달라지면 안드로이드는 되는데 아이폰 빌드만 패키지 받기에서 멈춰요.
- 알림 권한은 앱을 켜자마자 묻지 않아요. 로그인과 동의가 끝나고, 사용자가 알림을 켰을 때 물어요. 로컬 알림 초기화의 자동 권한 요청도 꺼요.
- 앱 아이콘은 투명 부분 없이 꽉 찬 사각형으로 만들어요(투명한 곳은 검게 칠해져요).
- Info.plist:
  - `ITSAppUsesNonExemptEncryption=false`를 넣어요.
  - geolocator를 쓰면 "항상 위치" 설명 문구 두 개(`NSLocationAlwaysAndWhenInUseUsageDescription`, `NSLocationAlwaysUsageDescription`)가 필요해요. 없으면 업로드 오류 90683.
- 위젯 확장의 `WidgetBundle` 안에서 `if #available`로 위젯을 고르지 않아요. 실행하면 확장이 바로 꺼져 위젯이 검게 비어요. 위젯 확장의 최소 버전을 올려 조건 없이 나열하고 TestFlight로 꼭 확인해요.
- 아이패드 지원(`TARGETED_DEVICE_FAMILY`)은 한 번 출시하면 빼기 어려워요. 아이폰 전용(`1`)으로 시작하고, 나중에 `"1,2"`로 넓혀요.

## Android

- `build.gradle.kts`의 `android { }` 안에서 `java.util.Properties()`처럼 쓰면 "Unresolved reference 'util'" 오류가 나요. 파일 맨 위에서 `import java.util.Properties`를 하고 블록 밖에서 읽어요.
- 홈 화면 위젯 레이아웃(RemoteViews)에는 정해진 뷰만 써요(`FrameLayout`·`LinearLayout`·`RelativeLayout`·`TextView`·`ImageView`·`ProgressBar`·`Button` 등). `<View>`를 넣으면 위젯이 검게 되고 갤럭시는 "위젯을 추가할 수 없습니다"(빌드·테스트로 안 잡혀요). 빈 칸은 `FrameLayout`.
- `allowBackup=false`로 둬요. 켜 두면 다시 설치한 앱에 예전 로그인이 살아나요.
- 광고를 안 쓰면 매니페스트에서 `com.google.android.gms.permission.AD_ID`를 `tools:node="remove"`로 빼요.
- `READ_EXTERNAL_STORAGE`는 `maxSdkVersion=32`까지만(13 이상은 시스템 사진 선택기).
- 업데이트마다 `pubspec.yaml`의 `+빌드번호`를 올려요(Codemagic은 스토어 최신 번호 + 1로 자동 지정).

## 로그인

- 소셜 로그인을 SDK + `signInWithIdToken`으로만 하면 `Supabase.initialize`에 `authOptions: FlutterAuthClientOptions(detectSessionInUri: false)`를 줘요. 안 주면 카카오 복귀 주소(`?code=`)를 Supabase가 읽어 "Code verifier could not be found" 오류가 나요.
- 카카오: 카카오톡이 깔려 있어도 계정 연결이 안 돼 있으면 `loginWithKakaoTalk`이 `NotSupportError`로 실패해요. 사용자가 닫은 경우(`CANCELED`)가 아니면 `loginWithKakaoAccount`로 다시 시도해요. Supabase에 id 토큰을 넘기려면 카카오 콘솔에서 OpenID Connect를 켜요. 앱(SDK)에서 받은 id 토큰의 대상(aud)은 **네이티브 앱 키**라서, Supabase Kakao 제공자의 Client ID에 `REST API 키,네이티브 앱 키`처럼 쉼표로 둘 다 넣어요(REST API 키가 앞). 안 넣으면 `Unacceptable audience in id_token`. 카카오 id 토큰의 이메일은 Supabase가 "인증 안 된 이메일"로 봐서 `provider_email_needs_verification`(Unverified email with kakao)이 나요. 소셜 로그인만 쓰는 앱은 Supabase Email 제공자의 **Confirm email**을 꺼요.
- 카카오 Flutter SDK 2.x: 로그인 복귀 Activity는 `com.kakao.sdk.flutter.auth.AuthCodeHandlerActivity`예요. 1.x 이름(`com.kakao.sdk.flutter.AuthCodeCustomTabsActivity`)이 매니페스트에 남아 있으면 카카오계정 로그인 후 돌아올 때 `ClassNotFoundException`으로 앱이 꺼져요. `KakaoSdk.init`은 Future라 `runApp` 전에 `await`해요.
- 애플: 애플에는 nonce의 SHA-256(`crypto` 패키지)을, Supabase `signInWithIdToken`에는 원래 nonce를 보내요. Supabase Apple Client IDs에 번들 ID를 넣어요.
- iOS 구글: Supabase Google 제공자에서 "Skip nonce checks"를 켜요.
- FCM 서비스 계정 키는 앱과 같은 Firebase 프로젝트 것이어야 해요. 다르면 `SENDER_ID_MISMATCH`.
