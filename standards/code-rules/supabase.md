# Supabase 운영 DB·보안

## 운영 DB 변경 순서

1. 사용자 승인
2. 조회로 현재 상태 확인
3. 적용
4. 되돌리는 블록(트랜잭션 rollback 등)으로 시험
5. 남은 시험 행 0개 확인
6. 작업 기록(`docs/claude/history-*.md`)

- `supabase db push`는 쓰지 않아요. 마이그레이션 기록이 어긋나면 위험해요. MCP(`apply_migration`)나 SQL Editor로 적용하고, 같은 SQL을 `supabase/migrations/`에 파일로 커밋해요.
- Supabase MCP `apply_migration`에 `drop`·`revoke`·`delete` 같은 지우는 문장이 있으면 사용자 확인 창을 기다리다 60초 뒤 멈춰요(모바일에서는 창이 안 보여요). 새로 만드는 객체는 `drop ... if exists` 없이 만들고, 지우는 문장이 꼭 필요하면 사용자가 SQL Editor에서 실행하게 SQL 파일을 건네요.

## 보안·SQL

- 비밀 키는 코드·문서·PR에 넣지 않아요. 서버 키는 Supabase Secret에만.
- 함수 실행 권한은 `revoke ... from public`만으로 지워지지 않아요. `anon`, `authenticated`에서도 따로 회수해요.
- `SECURITY DEFINER` 함수 안에서는 `auth.uid()`로 권한을 직접 검사해요.
- plpgsql 변수 이름이 칼럼 이름과 같으면 "ambiguous" 오류가 나요. 변수에는 `v_` 접두어를 붙여요.
- 모든 테이블에 RLS를 켜고, 정책을 만든 뒤 `anon`/다른 사용자로 읽기·쓰기가 막히는지 조회로 확인해요.

## Storage·요금

- Storage 버킷에는 처음부터 용량·MIME 제한을 걸어요. 앱은 올리기 전에 사진을 줄여요(`flutter_image_compress`, 긴 변 1600px·품질 80 정도).
- 무료 요금제는 저장 1GB, 전송량 약 5GB이고, 1주일 동안 안 쓰면 프로젝트가 멈춰요. 영상은 직접 올리지 말고 유튜브 링크로 연결해요.
