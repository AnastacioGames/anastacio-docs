---
title: "Scene transitions"
description: "Change scenes with a screen effect, from a logic brick or Python."
---

:::note
This feature arrived after version 0.7.2 and ships in the next published version.
:::

A scene change can play an effect over the whole screen, HUD included.

## With logic bricks

1. In the **Scene** actuator, choose the **Set Scene** mode and the target scene.
2. Under **Transition**, pick the effect (**None** changes at once).
3. Set **Duration**, in seconds. **Color** applies to Fade and is also given to Custom effects.
4. Use **Preview** to see the effect over the 3D View with two sample images; Esc or a click stops it.

Built-in effects: `FADE`, `CROSSFADE`, `WIPE`, `SLIDE`, `CIRCLE`, `BLINDS`, `PIXELIZE`, `DISSOLVE`, `SWIRL`, `CLOCK`, `ZOOM`, `GLITCH`.

## With Python

Pass the effect name in `effect`. The function returns `False` if the scene or the effect does not exist.

```python
import Range

Range.logic.transitionScene("Fase2", effect="CIRCLE", duration=1.5)
```

## Your own effect (Custom)

Choose **Custom** and point to a Text of the file (the **+** button creates a template). The text defines `vec4 transition(vec2 uv)`, as in gl-transitions, with `progress` from 0 to 1, `ratio`, `transition_color`, `getFromColor(uv)` and `getToColor(uv)`. Write numbers with a point (`1.0`, not `1`), because the Web version requires it. In Python, pass the Text name in `effect`. Do not name the Text like a built-in effect (such as `FADE`): the built-in one wins.

```glsl
vec4 transition(vec2 uv)
{
	return mix(getFromColor(uv), getToColor(uv), progress);
}
```

## Limits

- It only applies to replacing the current scene.
- With stereo or a duration of 0, or if a Custom effect fails to compile, the scene changes without effect. The preview prints the error to the console.
- Tested on Windows and, for the twelve built-in effects, on the Web. Not tested on phones yet.
