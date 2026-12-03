---
title: "Color Grading"
description: "Set the mood of the game image: temperature, saturation, contrast and shadow and highlight tints."
---

:::note
This feature was added after version 0.7.2 and arrives in the next published release.
:::

In the **Render** tab, in the **Post Processing Shaders** panel, the **Color Grading** box (formerly Tonemap) changes the mood of the image. The result shows in the viewport and in the game.

## How to use it

1. Turn on the **Color Grading** box.
2. Pick the tonemap curve type. To change only the colors, with no curve, choose **None**.
3. Adjust the controls. With neutral values the image stays the same.

| Control | What it does |
|---|---|
| **Exposure** and **Gamma** | brightness before grading |
| **Saturation** | color intensity (0 turns it gray) |
| **Vibrance** | saturates weak colors more than strong ones |
| **Temperature** | negative is cooler (blue), positive is warmer (orange) |
| **Contrast** | contrast around middle gray |
| **Gain** and **Grading Gamma** | overall brightness and midtones |
| **Lift** | color added to dark areas |
| **Shadow / Midtone / Highlight Tint** | tint of shadows, midtones and highlights; middle gray is neutral |
| **Tint Intensity** | strength of those three tints |

Older files get neutral values when opened, so they look the same.

## Ready-made presets in Compositing

If you build the image with nodes, the **Grade: Warm**, **Grade: Cool** and **Grade: Desaturated** presets are in the effects strip of the Compositing editor.
