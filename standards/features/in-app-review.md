# 인앱 리뷰

물친자들에서 만들고 라이더 가계부가 옮겨 쓴 방식(`lib/review/`, `in_app_review`).

## 조건 (기본값, 상수는 `constants.dart`)

| 조건 | 기본 | 상수 |
|---|---|---|
| 핵심 행동을 한 **서로 다른 날** 수(또는 행동 횟수) | 3 | `kAppReviewMinRecordDays` / `kAppReviewMinActionCount` |
| 첫 실행 뒤 지난 날 | 5일 | `kAppReviewMinDaysSinceFirstLaunch` |
| 지난 요청 뒤 | 30일 | `kAppReviewCooldown` |
| 최대 횟수 | 없음(OS 할당량에 맡김, iOS 1년 3번) | `kAppReviewMaxShowCount = null` |

- 판단은 `appReviewDecisionOf(...)`(순수 함수, `app_review_rules.dart`)에서 하고 테스트합니다. 상태는 기기 저장(`app_review.*`).
- **언제**: 사용자가 목적을 이룬 직후(예: 저장하고 메인으로 돌아온 0.8초 뒤, `kAppReviewPromptDelay`). 연속 입력 중·수정 중·앱 시작 직후·에러 직후에는 띄우지 않습니다.

## 금지

- 직접 만든 별점 창, "별 5개 주세요" 문구, 만족도로 나눠 고득점만 스토어로 보내기(스토어 정책 위반).
- OS가 창을 실제로 띄웠는지에 기대는 로직.

## 설정 메뉴

설정 "도움·정책"의 "앱 평가하기"(`kAppReviewSettingsLabel`)는 스토어 페이지를 직접 엽니다. iOS는 App Store ID(`kIosAppStoreId`)가 필요합니다.
