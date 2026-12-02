# 스토어 스크린샷·문구는 프로젝트 안에

물친자들·라이더 가계부 방식. Codemagic의 `ios-metadata`/`android-metadata`가 이 파일들을 그대로 스토어에 올립니다([codemagic.md](codemagic.md)).

## 위치와 이름

```
store/
  icon_512.png
  feature_graphic_ko.png             # Play 그래픽 이미지 1024×500
  screenshot_ko_1_<내용>.png …        # Play 휴대전화 스크린샷(순서_내용)
  tablet_ko_1_<내용>.png …            # (태블릿 지원 시)
  ios/
    iphone_ko_01_<내용>.png …         # App Store 6.9인치(1320×2868 또는 1290×2796)
    ipad_ko_1_<내용>.png …            # 아이패드 지원 시 13인치
tools/
  store_listing.py                   # 스토어 문구 원본(제목·짧은/전체 설명·부제·키워드·프로모션), 실행하면 글자 수 검사
  fastlane_export.py                 # store/ → fastlane 폴더로 변환(파일 이름 규칙은 이 파일 맨 위)
  store_shots/                       # (물친자들) 스크린샷을 만드는 테스트 코드
release_notes.json                   # 새로운 기능 문구: ko = App Store What's New, ko-KR = Play 변경사항
```

- 문구를 고치면 `python3 tools/store_listing.py`로 글자 수를 확인합니다.
- 그림을 다시 만들면 `store/`에 **같은 이름으로 덮어씁니다**.
- `store/`, `tools/`는 앱 빌드에 넣지 않고(`pubspec.yaml` assets에 없음), `analysis_options.yaml`에서 `tools/**`를 뺍니다.
- 아이폰 전용 앱은 아이패드 스크린샷을 올리지 않습니다(`INCLUDE_IPAD = False`).
- App Store는 버전이 "심사 대기/심사 중"이면 정보를 못 바꿉니다. 승인 뒤나 새 버전을 만든 뒤 올립니다.
