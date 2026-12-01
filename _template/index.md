---
title: 앱이름 정책
permalink: /SLUG/
---

{% assign app = site.data.apps | where: "slug", "SLUG" | first %}
# {{ app.name }}
{% for d in app.docs %}
- [{{ site.data.doc_names[d] }}]({{ d }}/)
{%- endfor %}

[← 정책 모음](../)
