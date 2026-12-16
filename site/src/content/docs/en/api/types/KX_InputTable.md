---
title: "KX_InputTable"
description: "Range.types.KX_InputTable class reference"
---

Base class: [`EXP_Value`](../exp_value/)

:::tip[See also]
[`KX_InputSystem`](../../types/kx_inputsystem/)
:::



An action of an input map (for example "Jump" or "Move"), with its bindings. Get it from `KX_InputSystem.inputMaps`. The state is the result of all the bindings of the table (keyboard, mouse and joystick). While the debug UI is blocking the input events, every attribute reads as "no input" (False, or zeros for `values`).

```python
# Use an action without knowing which key is connected to it.
import Range

maps = Range.logic.inputSystem.inputMaps
jump = maps["Player"]["Jump"]

if jump.activated:
    print("Jump")
```

```python
# Read an axis.
import Range

move = Range.logic.inputSystem.inputMaps["Player"]["Move"]

if move.active:
    print(move.values)
```

### activated

True on the frame when any binding became active (read-only).

**Type:** boolean

### active

True while any binding is active (read-only).

**Type:** boolean

### released

True on the frame when any binding was released (read-only).

**Type:** boolean

### values

Current value of the table (read-only), after the bindings and the processors (invert, scale, dead zone...) of the map. For a table of the value type it is a tuple with one number for each axis of the table (2 for a 2D control, 3 for a 3D control) or a single float for a 1D control. The mouse bindings give the movement of the mouse since the last frame times the sensitivity. For a table that is not of the value type it is False.

**Type:** tuple of float, float or False

