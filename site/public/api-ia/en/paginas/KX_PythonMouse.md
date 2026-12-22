# KX_PythonMouse

Base class: [`EXP_PyObjectPlus`](EXP_PyObjectPlus.md)

> **See also:**
[`Range.events`](Range.events.md), [`SCA_InputEvent`](SCA_InputEvent.md), [`KX_PythonKeyboard`](KX_PythonKeyboard.md)

The current mouse.

> **Caution:**
Mouse normalization is using the maximum coordinate in width and height, whether `Range.render.getWindowWidth() - 1` or `Range.render.getWindowHeight() - 1`.

A script setting the mouse at center is similar to the following example:

```python

import Range

w, h = Range.render.getWindowWidth() - 1, Range.render.getWindowHeight() - 1
center_x, center_y = (w // 2) / w, (h // 2) / h

Range.logic.mouse.position = center_x, center_y
```

Note the usage of floor division to round an existing coordinate.

## inputs

A dictionary containing the input of each mouse event. (read-only).

**Type:** dictionary {`keycode`:`SCA_InputEvent`, ...}

### ~~events~~

a dictionary containing the status of each mouse event. (read-only).

> **Deprecated use :data:`inputs`:**

**Type:** dictionary {`keycode`:`status`, ...}

### activeInputs

A dictionary containing the input of only the active mouse events. (read-only).

**Type:** dictionary {`keycode`:`SCA_InputEvent`, ...}

### ~~active_events~~

a dictionary containing the status of only the active mouse events. (read-only).

> **Deprecated use :data:`activeInputs`:**

**Type:** dictionary {`keycode`:`status`, ...}

### position

The normalized x and y position of the mouse cursor.

**Type:** tuple (x, y)

### visible

The visibility of the mouse cursor.

**Type:** boolean

### deltaPosition

How much the cursor moved since the last frame, normalized like `position`. (read-only).

**Type:** tuple (x, y)

### reCenter()

Moves the cursor back to the center of the window and resets the reference of `deltaPosition` to that center.

**Returns:** None
