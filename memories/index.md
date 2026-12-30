---
title: 이얼리 정책
permalink: /memories/
---

{% assign app = site.data.apps | where: "slug", "memories" | first %}
# {{ app.name }}
{% for d in app.docs %}
- [{{ site.data.doc_names[d] }}]({{ d }}/)
{%- endfor %}

[English](en/)

## 운영자

이얼리는 **퓨쳐에이치**가 만들고 운영하는 앱이에요.

- 상호: 퓨쳐에이치
- 문의: [고객 지원](support/)

[← 정책 모음](../)
