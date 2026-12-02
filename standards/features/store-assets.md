# 스토어 스크린샷·문구는 프로젝트 안에

스토어에 올린 이미지와 문구를 각 앱 레파짓 안에 보관합니다. 다음 업데이트 때 다시 만들지 않고 고쳐 쓰기 위해서입니다.

## 위치

```
store/
  README.md                  # 마지막으로 올린 날짜·버전, 만드는 방법
  listing/
    ko.md                    # 앱 이름, 짧은 설명(80자), 자세한 설명, 키워드(iOS 100자)
  android/
    icon-512.png
    feature-graphic-1024x500.png
    screenshots/phone/01.png …
  ios/
    screenshots/6.9/01.png … # 1320×2868 (또는 1290×2796)
    screenshots/ipad-13/…    # iPad 지원 시 2064×2752
  source/                    # 원본(피그마 링크, 캡처 원본 등)
```

- 파일 이름은 노출 순서대로 `01.png`, `02.png` …
- 스크린샷 한 장에 메시지 하나. 위쪽에 큰 글씨 한 줄 + 실제 앱 화면.
- 크기 기준
  - Google Play 휴대전화: 9:16 권장(예 1080×1920), 2~8장, 피처 그래픽 1024×500 필수
  - App Store: 6.9인치(1320×2868 또는 1290×2796) 필수, 최대 10장
- 큰 원본(PSD 등)은 커밋하지 말고 `source/README.md`에 위치만 적습니다.
- `store/`는 앱 빌드에 들어가지 않습니다(`pubspec.yaml` assets에 넣지 않기).
