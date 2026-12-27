---
title: "Volumetric Lighting: light you can see in the air"
description: "Light cones on street lamps, halos on lanterns and sun shafts, as if the air had dust."
---

**Volumetric Lighting** makes the light of the lamps show in the air, like a stage with smoke or a street lamp on a damp night. It is a screen effect: turn it on once in the scene and it works for all the lamps.

![Three street lamps and a lantern: Volumetric Lighting on at the top, the same scene without it at the bottom](../../../../assets/guias/volumetric_ligado_desligado.png)

At the top, with the effect; at the bottom, the same scene without it. On the middle lamp, the board **cuts the light cone**.

:::note
This feature arrives in the next version, after 0.7.4.
:::

## How to turn it on

1. Open **Properties > Render** and the **Post Processing** panel.
2. Tick the box on the **Volumetric Lighting** row.
3. The camera icon on the same row shows or hides the effect in the 3D View. In the game it always shows.

## What each lamp does

| Lamp | Effect |
|---|---|
| **Point** | A halo around the lamp. Its size is fixed; the color and **Energy** change the strength. |
| **Spot** | The light cone. It follows the **Distance**, angle and edge softness of the lamp. |
| **Sun** | Brightness in the air and sun shafts between objects. Only the strongest Sun in the scene counts. |
| **Area** and **Hemi** | They do not have this effect. |

For an object to cut the Spot cone or make shafts with the Sun, turn on the lamp's **shadow**. On a Spot, the **Variance** shadow type does not cut the cone; use another one. The Point halo has no shadow.

## Settings

| Option | Default | What it does |
|---|---|---|
| **Volumetric Steps** | 16 | Samples per ray for the Spots and the Sun. More is smoother and costs more. |
| **Max Point Lights** | 8 | How many Point lamps glow at once (up to 16). |
| **Point Light Intensity** | 2 | Strength of the halo. |
| **Max Spot Lights** | 8 | How many Spot lamps glow at once (up to 8). |
| **Spot Light Intensity** | 2 | Strength of the cone. |
| **Sun Intensity** | 1 | Strength of the Sun. **0 turns off** the Sun only. |
| **Sun Distance** | 100 | How far from the camera the air is lit by the Sun. |

If there are more lamps than the maximum, the strongest and closest to the camera win.

:::tip
Does the cone look grainy? Raise **Volumetric Steps** above **32**: from there on the random noise is turned off and the cone is much smoother, at a higher cost. Faint bands may show inside the shadows; more steps reduce them.
:::

## Changing it during the game

The effect follows the lamp every frame: switching it off, changing its color or moving it changes the glow too.

```python
import Range

scene = Range.logic.getCurrentScene()
lamp = scene.objects["Spot"]

lamp.energy = 0.0   # light and cone off
lamp.energy = 2.5   # back on
```

The panel settings are chosen in the editor. They cannot be reached from Python in the game.

## Volumetric Lighting or Fog - Volumetric?

- **Volumetric Lighting** (Render > Post Processing): only the glow of the lamps. Good for street lamps, headlights and lanterns.
- **Fog - Volumetric** (World): real fog in the scene, which also hides what is far away. See [Weather](../clima/).

## Performance

- **Volumetric Steps** weighs the most, together with the number of Spots. Start at 16.
- Lower **Max Spot Lights** if the scene has many street lamps.
- The Point halo is the cheapest: it does not use the steps.

## Limits

- Tested on Windows and on the Web (Chrome). Not yet tested on Android.
- The glow is added over the finished image: it does not light the objects and does not darken the background like dense smoke.
