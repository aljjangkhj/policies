# 메인 공지 팝업 (강제 업데이트 포함)

라이더 가계부 방식(`lib/notice/`, `lib/app_update/`)을 기준으로 합니다. 앱 업데이트 없이 **Supabase 대시보드(Table Editor)** 에서만 켜고 끕니다.

## 서버: `<접두어>_app_flags` 테이블

앱 동작을 켜고 끄는 플래그 테이블 하나에 공지·최소 버전도 같이 둡니다(라이더 가계부 `ledger_app_flags`, 물친자들 `app_flags`).

```sql
create table public.<prefix>_app_flags (
  key text primary key check (char_length(key) between 1 and 50),
  enabled boolean not null default false,
  value text not null default '' check (char_length(value) <= 100),        -- min_version 값
  title text not null default '' check (char_length(title) <= 100),        -- 공지 제목
  message text not null default '' check (char_length(message) <= 2000),   -- 공지 본문(줄바꿈 그대로)
  link_url text not null default '' check (char_length(link_url) <= 500),  -- 있으면 "자세히 보기"
  blocking boolean not null default false,                                 -- 닫을 수 없는 공지
  updated_at timestamptz not null default now()
);
alter table public.<prefix>_app_flags enable row level security;
create policy "<prefix>_app_flags_read" on public.<prefix>_app_flags
  for select to anon, authenticated using (true);   -- 쓰기 정책 없음: 대시보드에서만 고침
-- updated_at을 고칠 때마다 바꾸는 트리거(before update)도 둡니다.
insert into public.<prefix>_app_flags (key) values ('app_notice'), ('min_version');
```

| key | 쓰는 칸 | 동작 |
|---|---|---|
| `app_notice` | `enabled`, `title`, `message`, `link_url`, `blocking` | 메인(첫 탭)을 열 때·앱으로 돌아올 때 팝업 |
| `min_version` | `enabled`, `value`(예 `1.2.0`) | 그보다 낮은 앱은 닫을 수 없는 "업데이트가 필요해요" 팝업만 |

## 앱

순서: **강제 업데이트 → 공지 → 선택 업데이트 → 스포트라이트 가이드**(한 번에 하나씩).

1. **강제 업데이트** (`updateRequired`, `ForceUpdateMixin`): `min_version`이 켜져 있고 지금 버전이 낮으면 닫을 수 없는 팝업. "업데이트" → 안드로이드 Play 인앱 업데이트, 아이폰 App Store 페이지.
2. **공지** (`noticeToShow`, `AppNotice`):
   - 꺼져 있거나 제목·본문이 모두 비면 안 띄움.
   - `blocking`이면 늘 띄우고 "다시 확인"만(끄면 "다시 확인"으로 닫힘). 서버 점검처럼 앱을 쓰면 안 될 때.
   - 그 외는 "확인"(이번 실행에 한 번)·"다시 보지 않기"(기기 저장). `link_url`이 있으면 "자세히 보기"(앱 안 브라우저).
   - 공지 버전은 `updated_at`. 내용을 고치면 "다시 보지 않기"를 눌렀던 사람에게도 다시 뜹니다.
3. **선택 업데이트**: [in-app-update.md](in-app-update.md).

## 규칙

- 서버를 못 읽으면 **막지 않습니다**(팝업 없이 넘어감).
- 버전 비교는 숫자 비교(`isNewerVersion`, "1.0.10" > "1.0.9", `+빌드번호`는 뺌). 판단 함수는 `xxx_rules.dart`에 두고 테스트합니다.
- 강제 업데이트는 **두 스토어에 그 버전이 다 올라간 뒤** 켭니다.
- 강제 업데이트 기능이 없는 옛 버전 앱이 있으면, 옛 앱이 읽는 공지 줄을 `blocking`으로 켜서 업데이트를 안내합니다.
- 공지가 끝나면 `enabled`를 끕니다.
