# 메인 공지 팝업 (강제 업데이트 포함)

앱이 홈 화면에 들어올 때 원격 설정 JSON을 읽고 아래 순서로 처리합니다.

1. **강제 업데이트**: 현재 버전 < `minVersion` → 닫을 수 없는 팝업. 버튼은 "업데이트" 하나(스토어 열기). 뒤로가기로도 안 닫힘(`PopScope(canPop: false)`).
2. **선택 업데이트**: 현재 버전 < `latestVersion` → "업데이트 / 나중에" 팝업(iOS). Android는 [in-app-update.md](in-app-update.md)로 처리.
3. **공지**: `notice`가 있고, 기간 안이고, 사용자가 "다시 보지 않기"를 누르지 않은 공지 → 팝업. 버튼 "닫기", "다시 보지 않기"(공지 `id`를 기기에 저장).

## 원격 설정 JSON

위치: 이 레파짓(`aljjangkhj/policies`)의 `app-config/<slug>.json`
주소: `https://aljjangkhj.github.io/policies/app-config/<slug>.json`

```json
{
  "minVersion": "1.0.0",
  "latestVersion": "1.2.0",
  "storeUrl": {
    "android": "https://play.google.com/store/apps/details?id=패키지명",
    "ios": "https://apps.apple.com/app/id앱ID"
  },
  "inquiryUrl": "https://open.kakao.com/o/XXXXXXX",
  "notice": {
    "id": "2026-12-01-maintenance",
    "title": "점검 안내",
    "body": "12월 3일 02:00~04:00 서버 점검이 있습니다.",
    "startAt": "2026-12-01T00:00:00+09:00",
    "endAt": "2026-12-03T04:00:00+09:00",
    "linkUrl": null,
    "platforms": ["android", "ios"]
  }
}
```

- 공지가 없으면 `"notice": null`.
- `id`를 바꾸면 "다시 보지 않기"를 눌렀던 사람에게도 다시 보입니다. 새 공지는 새 `id`.
- 필드는 지우지 않고 추가만 합니다(구버전 앱이 깨지지 않게).
- 버전 비교는 `major.minor.patch` 숫자 비교(문자열 비교 금지). 패키지 `pub_semver` 또는 직접 구현.

## 실패 처리

- 네트워크 실패·JSON 오류면 **아무 팝업도 띄우지 않고** 넘어갑니다. 설정 서버 때문에 앱을 못 쓰는 일이 없게.
- 타임아웃 3초.
- 응답은 기기에 캐시해 두고, 다음 실행 때 실패하면 캐시의 `minVersion`은 그대로 적용합니다.

## 강제 업데이트 거는 법

1. 새 버전이 양 스토어에 **모두 심사 통과·배포된 뒤**
2. `app-config/<slug>.json`의 `minVersion`을 올려 푸시
