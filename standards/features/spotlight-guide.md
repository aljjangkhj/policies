# 앱 소개(가이드) → 스포트라이트(코치마크)

물친자들에서 만들고 라이더 가계부가 옮겨 쓴 방식(물친자들 `lib/manual/`, 라이더 가계부 `lib/coach/`). 패키지 없이 직접 그립니다.

## 구성

| 파일 | 내용 |
|---|---|
| `coach_targets.dart` | 비출 자리 목록 `enum CoachTarget` + `coachKey(CoachTarget.xxx)`(GlobalKey) |
| `coach_steps.dart` | 단계 목록 `coachSteps(...)`(제목·본문 상수, 비출 자리, 옮길 `route`) |
| `provider/coach_tour_mixin.dart` | 시작·다음·건너뛰기 `CoachTourMixin` |
| `widgets/coach_tour_overlay_widget.dart` | 덮개 `CoachTourOverlayWidget`(화면을 덮고 비출 자리만 드러내며 설명 카드를 보여 줌, 모양은 앱 디자인대로) |

## 규칙

- 처음 메인에 왔을 때 한 번(알림 권한·공지·업데이트 다음). 본 것은 기기에 저장(`kCoachSeenPrefsKey`).
- 설정 "도움·정책" 맨 위 "사용법 다시 보기"로 다시 엽니다.
- 자리 표시는 `KeyedSubtree(key: coachKey(...))`. 같은 GlobalKey가 동시에 두 번 그려지면 오류 → 겹칠 수 있는 화면에는 필요할 때만 키를 붙입니다.
- 다른 화면의 칸을 비추려면 단계에 `route`를 주고 그 화면으로 옮깁니다. 끝나거나 건너뛰면 메인으로.
- 긴 목록 아래 칸을 비추면 미리 그려 두도록 `cacheExtent`를 키웁니다.
- 첫 단계는 환영 문구, 마지막 단계는 "사용법 다시 보기" 위치 안내. 모든 단계에 "건너뛰기".
- 단계가 바뀌면(기능 추가) 기존 사용자도 한 번 다시 보게 할지 정하고, 필요하면 저장 키를 바꿉니다.
- 테스트 도우미(`mockPrefs`)는 기본으로 "본 것"으로 둡니다(다른 위젯 테스트를 가리지 않게).
