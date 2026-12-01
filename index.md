---
title: 정책 모음
---

# 정책 모음

앱별 개인정보처리방침과 이용약관입니다.

{% for app in site.data.apps %}
## {{ app.name }}
{% for d in app.docs %}
- [{{ site.data.doc_names[d] }}]({{ app.slug }}/{{ d }}/)
{%- endfor %}
{% endfor %}
