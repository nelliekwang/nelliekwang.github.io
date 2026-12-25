---
layout: post
title: "Introduction to Spatial Transcriptomics"
date: 2024-02-15 00:00:00 -0800
description: How imaging-based and sequencing-based methods differ, and how to choose between them
tags: spatial-transcriptomics bioinformatics
categories: tutorials
giscus_comments: true
---

In February 2024 I gave an introductory talk on spatial transcriptomics at GenPALS, a quarterly bioinformatics seminar at UC Irvine. I had been analyzing spatial data from our mouse models for a few months at that point, and I wanted to give the overview I would have liked when I started. You can [watch the recording on YouTube](https://youtu.be/StpOgru1Wus), or read the summary below.

## Some background

I started with why people focus on RNA in the first place. The genome is basically the same from cell to cell, so DNA alone won't tell you much about how cells differ. Proteins are what we really want to measure, but they're harder to quantify with current technology. RNA is a good intermediate.

The tools for measuring RNA have changed a lot over the last few decades. Microarrays came first in the 1990s, followed by bulk RNA sequencing in the 2000s and single-cell RNA sequencing in the 2010s. Spatial transcriptomics is the most recent, and it adds information about where cells are in relation to one another.

To explain the difference, I used a fruit platter, an analogy I adapted from another talk. Say you have a nicely arranged platter, with strawberries on one side, blueberries on the other, and melon, pineapple, and kiwi in between. Each piece of fruit is a cell and the platter is your tissue. If you put it all in a blender and make a smoothie, that's bulk RNA sequencing. If you dump the fruit into a bowl and mix it up, that's single-cell: you can taste each piece, but you don't know where it was on the platter. With spatial transcriptomics you get to keep the platter the way it was. You can still taste each piece of fruit, but you can also see where on the platter it was and what was next to it.

<figure class="post-illustration">
  <img
    src="{{ '/assets/img/blog/fruit-platter.png' | relative_url }}"
    width="2400"
    height="800"
    alt="Three drawings. A smoothie in a glass, a bowl of mixed fruit, and a large oval platter with rows of strawberries, melon, pineapple, kiwi and blueberries."
  >
  <figcaption>
    <span><strong>Bulk</strong> smoothie</span>
    <span><strong>Single-cell</strong> mixed bowl</span>
    <span><strong>Spatial</strong> fruit platter</span>
  </figcaption>
</figure>

## Imaging-based and sequencing-based methods

Most of the talk was about the two broad classes of spatial technologies.

Imaging-based methods are targeted, meaning you pick a panel of genes ahead of time. Probes bind to those transcripts in the tissue, and you take pictures over many rounds until you have a full barcode for each one. The resolution is very high, so you can see where individual transcripts are inside a cell. The downside is that you only see the genes on your panel. The MERFISH example I showed had 483 genes, which is a small fraction of the genome. CosMx, MERSCOPE, and Xenium are all in this group.

Sequencing-based methods are untargeted, so you can profile the whole transcriptome, but you usually lose single-cell resolution. With Visium, you lay your tissue on an array of barcoded spots that are 55 microns wide, and each spot can cover several cells. Making the spots smaller doesn't completely fix this, because one cell can still overlap two spots. GeoMx is also sequencing-based but works differently: you choose a region, release the probes from it with UV light, and sequence that region separately.

## Picking a platform

It mostly comes down to your experimental aim. If you're taking a discovery approach and don't have a specific question yet, I'd go with a sequencing-based method, since you get all the genes and can go from there. If you already have a hypothesis and genes you care about, imaging-based probably makes more sense.

The other things I'd think about are how many samples you have and how much area each platform can cover, whether you need to see individual cells or just broad neighborhoods, and capture efficiency. Sequencing-based methods tend to capture less of the RNA, so you might miss genes with low expression.

## Analysis

If you've analyzed single-cell data before, a lot of this will look familiar: QC and filtering, normalization, finding variable features, dimensionality reduction, clustering, and then figuring out what your cell types are.

The main difference is in the pre-processing, which the platform usually does for you. For imaging-based data, the important step is cell segmentation. You start with a bunch of transcripts scattered across an image, and until you draw the cell boundaries you have no idea which transcripts belong to which cell. It's a hard problem and still a big challenge for the field. For array-based data like Visium, you'll want to do deconvolution to account for having multiple cell types in one spot.

After that you can look at spatial neighborhoods, compare the same cell type across regions, study cell-cell interactions, or integrate your data with other omics.

I use [Seurat](https://satijalab.org/seurat/), which is in R. [Scanpy](https://scanpy.readthedocs.io/) is the Python equivalent. Both were made for single-cell data and later added spatial functions, and they have enough documentation to be pretty beginner friendly. When I first started there weren't many spatial tutorials, so I treated my data like a single-cell dataset and added the spatial parts on top. There are a lot more tutorials now.

## What's next

What everyone wants is single-cell resolution, the whole transcriptome, and high sensitivity in the same experiment. We weren't there yet when I gave this talk. These experiments also produce a huge amount of data, so I think the computational side is going to be one of the bottlenecks.

This field changes quickly. The platform details here are from February 2024.
