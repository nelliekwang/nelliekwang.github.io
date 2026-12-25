---
layout: page
permalink: /publications/
title: publications
description: "* denotes equal contribution."
nav: true
nav_order: 1
---

{% include bib_search.liquid %}

<div class="publications">

{% bibliography --query !@inproceedings %}

</div>

<section class="abstracts">

<h2 class="abstracts-title">Published Abstracts</h2>

<div class="publications">

{% bibliography --query @inproceedings %}

</div>

</section>
