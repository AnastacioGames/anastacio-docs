---
title: "Game physics: force fields, cloth and CCD"
description: "Wind, vortex and turbulence in the game, pinned cloth, joints and continuous collision."
---

:::note
This feature was added after version 0.7.2 and arrives in the next published release.
:::

Everything here is in the **Physics** tab.

## Force fields

1. Select the object that will be the field (an Empty works).
2. In the **Force Field** panel, click **Add Force Field** and keep **Enabled in Game** checked.
3. Choose the type, **Strength**, shape and falloff.

Four types act in the game: **Force**, **Wind**, **Vortex** and **Turbulence**, on rigid and soft bodies. Fields are off in the game by default, so older files keep their behavior. Changing the field type of an object already in the scene during the game is not detected.

## Cloth

On a soft body, the **Cloth** preset applies cloth-like values (stiffness, bending, drag and lift for wind). To pin a hem, flag or cape, create a vertex group and pick it in **Pin Group**; **Pin Threshold** is the minimum weight for a vertex to stay fixed. Pins work only on triangle mesh soft bodies.

## Joints

The **Rigid Body Joints** panel connects two bodies (ball, hinge, cone twist, 6DoF): select the other body and add the joint on the active one.

## Continuous collision (CCD)

Small, fast bodies can pass through thin walls. On **Dynamic** or **Rigid Body** objects, the **Continuous Collision (CCD)** box fixes it:

- **Motion Threshold**: how far the body must move in one step for CCD to act. 0 = off.
- **Swept Sphere Radius**: radius of the swept sphere, usually a bit under half the body size.

In the test, a ball at 150 m/s passes through a 2 cm wall without CCD and bounces with it.
