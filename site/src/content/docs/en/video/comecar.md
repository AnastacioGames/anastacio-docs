---
title: Video editor
description: Edit videos inside the engine, with the Video Properties editor, text and audio effects and AI control.
---

The engine edits videos in the **Video Sequencer**: cuts, text, transitions, effects, sound and MP4 export.

:::note
These features are newer than version 0.7.4: they ship in the next release and are in the repository code for now.
:::

## Getting started

1. Open the **Video Sequencer** and, next to it, the **Video Properties** editor (in the editor menu). It shows the settings of the selected clip.
2. On the timeline, use **+ Add** to bring video, image, sound, text or subtitles, or drag from the **Media** section.
3. Set the frame size and frame rate in the **Project** section.
4. Finish with **Export Video**.

## Export

**Export Video** opens the file browser with these options in its side panel:

- **Quality**: `Standard (8-bit)` plays in any player. `High (10-bit)` avoids banding in dark scenes; YouTube accepts it, the default Windows player does not open it (VLC and mpv do).
- **Film Grain** and **Grain Amount**: add grain in a second pass. It takes about twice as long.
- **Size %**: percentage of the resolution.

While exporting, the editor shows frame, percentage, fps and time left.

## Learn

The **?** button in the Video Properties column opens the **Starting a video** and **Cutting and joining** tutorials (Portuguese, English and Spanish).

## Pin a section

Video Properties switches section on its own with the selected clip: a text clip opens **Text**, a sound clip opens **Audio**. To keep the same section when you select another clip, click the **pin** (Pin Section) in the icon bar on the left. Click it again to go back to automatic. Handy for adjusting the same thing on several clips, such as the animation.

## Timeline

Floating buttons follow your work: with no clip selected there are add, undo, blade, close gap and fit all; over a clip there are cut, duplicate, delete, fade, transition, effects and speed.

**Speed** (0.25x to 4x on the buttons) changes the video duration and adjusts what comes later. The sound is a separate clip and **does not change speed**.

**Video editor overview**

![Video editor overview](/anastacio-docs/video/editor_geral.png)

**Floating buttons over an image clip**

![Floating buttons over an image clip](/anastacio-docs/video/botoes_flutuantes.png)

**Speed menu of a video clip (0.25x to 4x)**

![Speed menu of a video clip (0.25x to 4x)](/anastacio-docs/video/velocidade.png)
