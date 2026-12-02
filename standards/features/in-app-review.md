# 인앱 리뷰

패키지 `in_app_review`.

## 언제 띄우나

사용자가 **목적을 이룬 직후**(기록 저장 완료, 검색 결과 확인 등)에만 요청합니다. 앱 시작 직후, 에러 직후에는 띄우지 않습니다.

기본 조건(앱별로 조정 가능, 조정하면 앱 `CLAUDE.md`에 적기):
- 설치 후 3일 이상 지남
- 핵심 행동 5회 이상
- 마지막 요청 후 90일 이상 지남

## 규칙

- `InAppReview.instance.requestReview()`만 씁니다. "별 5개 주세요" 같은 유도 문구, 별점 먼저 묻고 고득점만 스토어로 보내는 방식은 금지(스토어 정책 위반).
- OS가 실제로 창을 띄울지는 보장되지 않습니다(iOS는 1년 3회 제한). 결과에 의존하는 로직을 만들지 않습니다.
- 설정 화면의 "리뷰 남기기" 메뉴는 `openStoreListing(appStoreId: ...)`로 스토어를 직접 엽니다.

```dart
final review = InAppReview.instance;
if (await review.isAvailable()) await review.requestReview();
```
