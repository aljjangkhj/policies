---
title: 학급 추억 앱 정책
permalink: /memories/
---

{% assign app = site.data.apps | where: "slug", "memories" | first %}
# {{ app.name }}
{% for d in app.docs %}
- [{{ site.data.doc_names[d] }}]({{ d }}/)
{%- endfor %}

[← 정책 모음](../)
