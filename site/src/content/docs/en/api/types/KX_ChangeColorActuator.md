---
title: "KX_ChangeColorActuator"
description: "Range.types.KX_ChangeColorActuator class reference"
---

Base class: [`SCA_IActuator`](../sca_iactuator/)



Changes the color of the object that owns the actuator. Negative events do nothing.

```python
# Fade the color of the object to red.
import Range

cont = Range.logic.getCurrentController()
act = cont.actuators["ChangeColor"]

act.color = [1.0, 0.0, 0.0, 1.0]
act.useLerp = True
act.lerp = 0.2
cont.activate(act)
```

### color

The color applied to the object (RGBA).

**Type:** `mathutils.Vector` (4 values)

### useLerp

When True the object color moves toward `color` by `lerp` each time the actuator runs, instead of jumping to it.

**Type:** boolean

### lerp

Interpolation factor used when `useLerp` is True. Range 0.1 to 1.0.

**Type:** float

