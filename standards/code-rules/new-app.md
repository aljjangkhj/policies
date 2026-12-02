# 새 앱 시작 순서

1. 앱 레파짓을 만들고 `CLAUDE.md` 맨 위에 [`../app-snippet/CLAUDE.md`](../app-snippet/CLAUDE.md)를 붙여요. `AGENTS.md`에는 [README.md](README.md)의 0·1절(또는 이 폴더를 가리키는 줄)을 두고, `CLAUDE.md`에 `@AGENTS.md`를 적어요.
2. `pubspec.yaml`에 [structure.md](structure.md) 1번 표의 패키지를 넣고, `analysis_options.yaml`에서 `**/*.g.dart`를 빼요.
3. 뼈대를 먼저 만들어요: `services/supabase_mixin.dart`, `constants.dart`, `config/app.json` + `AppConfig`, `router/`, `theme/`, `widgets/common/`(`bottomSystemInset`, 토스트, 확인 팝업, `KeyboardDismissWidget`).
4. 공통 기능([../README.md](../README.md)의 체크리스트)을 넣어요.
5. 기능마다 `xxx_page.dart` + `provider/` + `widgets/` 구조로 추가하고, 매번 analyze/test를 돌려요.
6. 약관·처리방침은 `aljjangkhj/policies`에 `<slug>/` 폴더로 추가해요(`_template/README.md`).
