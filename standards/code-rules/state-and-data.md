# 상태 관리·Supabase·context mixin·위젯·모델·상수

## 4. 상태 관리: Riverpod Notifier + freezed state

```dart
part 'report_notifier.freezed.dart';

@freezed
abstract class ReportState with _$ReportState {
  const factory ReportState({
    String? reason,
    @Default(false) bool submitting,
  }) = _ReportState;
}

class ReportNotifier extends Notifier<ReportState> with SupabaseMixin {
  @override
  ReportState build() => const ReportState();

  void select(String reason) => state = state.copyWith(reason: reason);

  /// 성공하면 null, 실패하면 화면에 보여 줄 문장을 돌려줘요.
  Future<String?> submit(Object targetId) async {
    if (currentUser == null) return kMsgLoginRequired;
    state = state.copyWith(submitting: true);
    try {
      await supabase.from(kTableReports).insert({
        'target_id': targetId,
        'user_id': currentUserId,
        'reason': state.reason,
      });
      return null;
    } catch (error) {
      return kMsgSaveFailed;
    } finally {
      state = state.copyWith(submitting: false);
    }
  }
}

// Provider는 Notifier 파일 맨 아래에 둬요.
final reportProvider =
    NotifierProvider<ReportNotifier, ReportState>(ReportNotifier.new);
```

- 상태 관리는 Riverpod 3만 써요. 코드 생성(`@riverpod`)은 쓰지 않아요.
- 화면 로직과 데이터 로딩은 `Notifier` / `AsyncNotifier`에 둬요. 파일 이름은 `<기능>_notifier.dart`.
- state는 항상 `@freezed` 클래스예요(`abstract class XxxState with _$XxxState`). 기본값은 `@Default`로 줘요.
- Notifier는 `BuildContext`를 받지 않아요. 결과(null 또는 오류 문장, 성공 코드)를 돌려주고, 화면 표시는 mixin이 해요.
- 화면마다 따로 쓰는 상태는 `NotifierProvider.autoDispose.family<N, S, Arg>(N.new)`로 만들어요.
- `setState`는 애니메이션·컨트롤러처럼 위젯 안에서만 의미 있는 값에만 써요.

## 5. Supabase 접근: SupabaseMixin

`lib/services/supabase_mixin.dart`의 `SupabaseMixin`(`supabase`, `currentUser`, `currentUserId`)을 써요.
`Supabase.instance.client`를 직접 쓰지 않아요. Notifier, 화면 State, 위젯, 서비스 모두 `with SupabaseMixin`을 붙여요.
static 메서드·최상위 함수처럼 mixin을 붙일 수 없는 곳에서만 `supabaseClient`를 써요.

## 6. context mixin (BuildContext가 필요한 일)

```dart
mixin ReportMixin<T extends ConsumerStatefulWidget>
    on ConsumerState<T>, SupabaseMixin {
  Future<void> submitReport(Object targetId) async {
    final error = await ref.read(reportProvider.notifier).submit(targetId);
    if (!mounted) return; // await 뒤엔 항상 mounted 확인
    showPlainSnackBar(context, error ?? kMsgReportDone);
  }
}

class _DetailPageState extends ConsumerState<DetailPage>
    with SupabaseMixin, ReportMixin { ... } // SupabaseMixin을 먼저 붙여요
```

- 다이얼로그, 바텀시트, 스낵바·토스트, 화면 이동처럼 `BuildContext`가 필요한 동작은 mixin으로 분리해요.
- mixin 하나에 파일 하나예요(`xxx_mixin.dart`, 이름은 `XxxMixin`).
- mixin이 페이지의 컨트롤러를 써야 하면 mixin에 추상 게터를 두고(`TextEditingController get inputController;`), 페이지가 `@override`로 연결해요.

## 7. 위젯은 Provider에서 직접 읽기

- 하위 위젯은 `ConsumerWidget`으로 만들어요. `ref.watch(xxxProvider.select((s) => s.field))`로 필요한 값만 읽어요. `watch`는 여러 번 해도 괜찮아요.
- 매개변수는 id·index·콜백처럼 그 위젯을 구분하는 값만 받아요. 데이터를 길게 넘기지 않아요.
- 버튼 동작 같은 일회성 호출은 `ref.read(xxxProvider.notifier).method()`를 써요.

## 8. 응답 모델: Equatable + @CopyWith + @JsonSerializable

```dart
part 'weather_info.g.dart';

@CopyWith()
@JsonSerializable(explicitToJson: true)
class WeatherInfo extends Equatable {
  const WeatherInfo({this.temp, this.sky = '', this.updatedAt});

  final double? temp;
  @JsonKey(defaultValue: '')
  final String sky;
  @JsonKey(name: 'updated_at')
  final DateTime? updatedAt;

  factory WeatherInfo.fromJson(Map<String, dynamic> json) =>
      _$WeatherInfoFromJson(json);
  Map<String, dynamic> toJson() => _$WeatherInfoToJson(this);

  @override
  List<Object?> get props => [temp, sky, updatedAt];
}
```

- Supabase 조회 결과, Edge Function·외부 API 응답은 받자마자 모델로 바꿔요. `Map<String, dynamic>`을 화면까지 끌고 다니지 않아요.
- 모델은 `lib/models/`에 둬요(파일 하나에 응답 묶음 하나). 모델에는 freezed를 쓰지 않아요(freezed는 state 전용).
- `props`에 모든 필드를 넣어요.
- snake_case 키는 `@JsonKey(name: ...)`로 맞춰요.
- 서버 값이 비거나 형식이 달라도 앱이 죽지 않게 기본값을 둬요(enum은 `unknownEnumValue`).
- DB id는 숫자일 수도 있어서 `Object?`로 서버 값을 그대로 둬요.

## 9. 문자열·상수: lib/constants.dart

- 사용자에게 보이는 문자열은 전부 `const String kXxx = '...';`로 둬요. 위젯 안에 한글을 직접 쓰지 않아요.
- 값이 들어가는 문구는 함수로 둬요: `String kChatOnlineCount(int n) => '$n명 접속 중';`
- 이름은 `k` + 화면/기능 접두어 + 용도예요(예: `kDetailReviewTitle`). 화면별 주석 구획 아래에 모아요.
- 테이블·뷰·RPC·Edge Function 이름, 상태 코드(`APPROVED` 등), 라우트 경로, 시간 제한·크기 값도 상수로 둬요.
- `debugPrint` 로그 문구는 예외예요.
