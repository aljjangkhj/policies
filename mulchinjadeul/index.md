---
title: 물친자들 정책
permalink: /mulchinjadeul/
---

{% assign app = site.data.apps | where: "slug", "mulchinjadeul" | first %}
# {{ app.name }}
{% for d in app.docs %}
- [{{ site.data.doc_names[d] }}]({{ d }}/)
{%- endfor %}

[← 정책 모음](../)
