---
title: 라이더 가계부 초대
permalink: /delivery-ledger/invite/
---

# 라이더 가계부에 초대받았어요

배달 수입·일한 시간·지출을 적으면 세금·보험을 뺀 실수령과 입금 예정을 보여 주는 라이더 전용 가계부예요.

<div id="invite-code-box" style="display:none;margin:20px 0;padding:16px;border:1px solid #d0d0d0;border-radius:12px;text-align:center">
  <div style="font-size:13px;color:#6e6e6e">초대 코드</div>
  <div id="invite-code" style="font-size:32px;font-weight:800;letter-spacing:6px;margin:6px 0"></div>
  <button id="invite-copy" type="button" style="padding:8px 16px;border:1px solid #111;border-radius:8px;background:#fff;font-size:14px">코드 복사</button>
</div>

1. 아래에서 앱을 설치하고 가입해요.
2. 가입한 지 7일 안에 **설정 → 내 프로필 → 친구 초대**에서 초대 코드를 넣어요.
3. 서로 다른 3일에 기록을 적으면 계급 점수를 받아요.

<p>
  <a id="store-ios" href="https://apps.apple.com/kr/app/id6832450314">App Store에서 받기 (아이폰)</a><br>
  <a id="store-android" href="https://play.google.com/store/apps/details?id=com.futureh.deliveryledger">Google Play에서 받기 (안드로이드)</a>
</p>

<script>
  (function () {
    var code = (new URLSearchParams(location.search).get('code') || '').toUpperCase().replace(/[^A-HJ-NP-Z2-9]/g, '').slice(0, 6);
    if (code.length !== 6) return;
    document.getElementById('invite-code').textContent = code;
    document.getElementById('invite-code-box').style.display = 'block';
    document.getElementById('invite-copy').addEventListener('click', function () {
      var button = this;
      navigator.clipboard.writeText(code).then(function () { button.textContent = '복사했어요'; });
    });
  })();
</script>
