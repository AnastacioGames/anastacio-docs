---
title: Performance menu (report and optimization)
description: Measure your game in one click and get a visual report of what is heavy and what to do. Includes Scene Doctor, LODs, collision and export preparation.
---

The **Performance** button, in the top bar next to **Game**, gathers the tools to find what makes the game slow and fix it. It works for any game, nothing to install.

## Performance Report

1. Click **Performance > Measure**.
2. The game opens in `AnastacioRuntime` with recording on. Play through the parts you want to measure.
3. Close the game. The report (`report.html`) opens in your browser.

If the scene has unsaved changes, the engine runs a temporary copy and deletes it at the end. Your file is not touched.

**Last** reopens the latest report and **Folder** opens the folder with all of them.

### What the report shows

- **Verdict at the top**: runs smoothly, worth a look, or needs work.
- **Colored cards** (green, yellow, red) with the key numbers.
- **What to do**: automatic recommendations based on what was measured.
- **Comparison** with the previous report of the same game, to see whether a change helped.
- **Frame chart** with spikes marked, plus the scenes and sounds at each moment.
- **Where the time goes** in each frame: logic, physics, render and more.
- **Scripts**: time of each Python component (per class) and each Python controller (per script).
- **Spikes**: the heaviest script and what was loading at each hitch.
- **Memory** of the process every second.
- **Loads during play**, compiled **shaders** and **loading per scene**.
- **Loaded but never drawn**: what takes memory without showing up.
- **Sounds** started (Sound actuator, speaker, World Sound) and per-frame counters.

Start-up (up to 60 frames in a row without spikes) is shown separately at the top and does not count in the numbers.

The report has light and dark themes (follows the system, with a toggle in the corner) and uses the editor interface language.

:::tip
Measure, change one thing and measure again. The comparison section shows right away whether it got better or worse.
:::

## Scene Doctor

**Performance > Scene Doctor** analyzes the open scene without running the game and lists what costs load time, memory or frame time. Many items have a one-click fix, such as generating LODs for heavy meshes or replacing dense static collision with a proxy.

## Optimize the scene

- **Generate LODs**: creates levels of detail in batch, with distances computed from each object's size. The **X** next to it removes generated LODs.
- **Collision Proxies**: creates simplified collision for dense static scenery. The **X** removes them.

### Automatic Occluders

In the **Scene** tab, under **Game Settings > Physics**, **Culling** box, below **Occlusion Culling**, check **Automatic Occluders**. Large walls, floors and buildings start hiding what is behind them, and the engine stops drawing those objects.

- **Picked automatically at load:** still meshes (Static or No Collision physics), opaque, up to 2048 triangles and large (second largest side at least 1.5 m and largest face at least 6 m²). They **keep their collision**. The **Occluder** physics type in the Physics tab, on the other hand, removes the object's collision.
- **Turns itself on and off in the game:** every 30 frames the engine counts how many objects occlusion hides from the active camera. In open areas, where it hides little, it stays off and costs nothing; indoors it turns on.
- **When it helps:** interiors with many rooms and PCs with a weak GPU. In a 36-room building with a simulated weak GPU, frame time dropped from 5.1 to 3.75 ms. On a good PC the difference is small, because Auto Static Batch already merges the draw calls.
- It comes **off**. The **Scene Doctor** suggests it when the scene has 150 meshes or more and at least 8 walls or buildings that would qualify.
- Objects loaded by `LibLoad` are not part of the automatic choice.

:::tip[Measuring without an FPS cap]
The game always follows the scene's logic FPS (**Scene > Game Settings > Physics > Steps & Timing > FPS**, 60 by default). Unchecking **Use Frame Rate** (Render tab, **System**) does not uncap it: that option only chooses how physics steps. To compare two versions by frame time, raise the logic FPS in a copy of the test scene (for example, 1000) and read the work time in the Performance Report.
:::

## Depth Pre-Pass

In the **Scene** tab, under **Game Settings**, in the **Level of Detail** box, **Depth Pre-Pass** draws only the depth of solid objects first, so the GPU does not light what would be hidden. It is **off** by default: it helps scenes with lots of overlap (grass, foliage, interiors) and may not help others, so measure. On a grass scene opaque drawing dropped about 25%. Alpha Clip and Alpha to Coverage materials are left out.

## Draw Call Debugger

In the HUD (**FPS Counter / Profile**), the **Draw Call Debugger** box opens an in-game window with a **Draw up to** slider, the last draw and the 5 most expensive on the GPU, with object, material, type and triangles. Use it to find the heavy object. From Python: `Range.logic.setDrawDebugger(True)` and `Range.logic.getDrawCalls()`. It measures only the main pass and shows no timings on the Web.

## Simple material profile

In **Material > Options > Simple Profile**, the material skips the most expensive effects (PCSS and cascaded sun on Principled, per-pixel Probe Volume and legacy SSS). Use it on secondary objects and weak PCs, and compare the look.

## Faster scripts

Measured in RolimaRacer with 20 drivers. Every API call costs 0.2 to 0.6 µs just to go from Python to C++, and a per-object loop multiplies that by the number of objects every frame.

- **Compute once, read many times.** If each car needs a value from the others (lane, distance along the track), the owner computes it in its own `update()` and stores it; the others only read it. In RolimaRacer this cut the AI cost in half.
- **Shared input.** Debug keys or shortcuts read by every object: read the keyboard once per frame (keyed by `Range.logic.getFrameTime()`) and skip the rest when nothing is pressed.
- **Use what is already native.** Repeated math over large lists (following a track line, finding the closest point) is much faster in C++. For racing AI there is [`TrackLine`](../../api/types/trackline/): locating a car on the line drops from ~128 µs to ~3 µs.
- **Prefer `obj.get("x", default)`** to read properties, and keep in a local variable what you use several times in the same `update()`.
- **Do not repeat every frame what does not change.** Hiding objects, reading settings and searching for children can run in `start()` or every few frames.

To find the heavy script, use the **Performance Report** above: it lists the time of each component.

## Prepare for export

- **Textures (DDS)**: prepares textures as DDS BC1/BC3 for the exported desktop game. The arrow reverts.
- **Audio (OGG)**: prepares sounds as OGG for the exported package.

Originals stay untouched; prepared versions are only used on export.

## Web and Android

Phone GPUs are much weaker than desktop ones, and full-screen effects cost far more there. The **Performance** menu has a **Web / Android** section with these tips.

### Sky Quality

The **Atmospheric** sky computes the atmosphere for every pixel. In the **World**, **Sky Quality** picks its cost:

| Option | Use | Measured on an Android phone |
|---|---|---|
| **Auto** (default) | Low on Web and Android, High on desktop | ~11 ms per frame |
| **High** | full sky | 41 ms (~24 FPS) |
| **Low** | phones and integrated GPUs | ~11 ms |
| **Very Low** | weak phones or effect-heavy scenes | 3 ms |

### Measuring on the phone

1. Export to Web and run the package's `serve.py` on the PC.
2. On the phone (same Wi-Fi), open `http://<PC IP>:8080/?report=1`. With a USB cable: `adb reverse tcp:8080 tcp:8080` and open `http://localhost:8080/?report=1`.
3. Play. Every 10 seconds and on exit, the phone sends the data to the PC, which writes `reports/<date>/report.html` in the package folder.

:::tip
On the Web, time shown as **Overhead** is the browser waiting for the GPU. If it dominates, the bottleneck is pixels and effects, not scripts.
:::
