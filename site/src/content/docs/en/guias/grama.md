---
title: "Grass (Build Grass)"
description: "Scatter grass over a mesh in static cells, with wind and LOD."
---

:::note
This feature was added after version 0.7.2 and arrives in the next published release.
:::

The **Build Grass** button scatters grass over the faces of a mesh, without particles.

## How to use it

1. Select the ground mesh.
2. In the **Object** tab, open the **Grass** panel and click **Build Grass...**.
3. Adjust the values and confirm.

| Option | What it does |
|---|---|
| **Density** | blades per square meter |
| **Cell Size** | side of each cell in meters (default 16) |
| **Height** and **Width** | blade size |
| **Fade Distance** | beyond this distance from the camera the grass wind stops |
| **LOD Distance** | up to here a cell has all blades; then 1 in 3; beyond Fade Distance it is not drawn. 0 = no LOD |
| **Seed** | changes the random layout |
| **Max Blades** | safety limit |

Each cell becomes a single mesh (one draw call) with the foliage material in grass mode.

## Limits

- Uses the base mesh, without modifiers.
- Without **LOD Distance**, grass is still drawn beyond Fade Distance; only the wind stops.
- Dense grass overlaps a lot: try the [Depth Pre-Pass](../performance/#depth-pre-pass).
