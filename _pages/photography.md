---
layout: page
permalink: /photography/
title: photography
description:
published: false # delete this line once there are photos in assets/img/photography/
nav: true
nav_order: 4
images:
  lightbox2: true
_styles: >
  .photo-grid { columns: 3 240px; column-gap: 12px; }
  .photo-grid a { display: block; margin-bottom: 12px; break-inside: avoid; }
  .photo-grid img { display: block; width: 100%; height: auto; border-radius: 4px; }
---

<!-- Every .jpg, .jpeg or .png in assets/img/photography/ appears here automatically, in file-name order. -->

{% assign photos = site.static_files | where_exp: "f", "f.path contains '/assets/img/photography/'" | sort: "name" %}

<div class="photo-grid">
{% for photo in photos %}
{% assign ext = photo.extname | downcase %}
{% if ext == '.jpg' or ext == '.jpeg' or ext == '.png' %}
<a href="{{ photo.path | relative_url }}" data-lightbox="photography"><img src="{{ photo.path | relative_url }}" alt="{{ photo.basename | replace: '-', ' ' | replace: '_', ' ' }}" loading="lazy"></a>
{% endif %}
{% endfor %}
</div>
