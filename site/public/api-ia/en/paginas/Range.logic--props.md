# Range.logic - attributes

Part of [Range.logic](Range.logic.md).

## globalDict

A dictionary that is saved between loading blend files so you can use it to store inventory and other variables you want to store between scenes and blend files.
It can also be written to a file and loaded later on with the game load/save actuators.

> **Note:**
only python built in types such as int/string/bool/float/tuples/lists can be saved, GameObjects, Actuators etc will not work as expected.

```python

import Range

store = Range.logic.globalDict
store["score"] = store.get("score", 0) + 10  # survives scene and file changes
```

## keyboard

The current keyboard wrapped in an `KX_PythonKeyboard` object.

Run it from an Always sensor with true pulse, so keys are read every frame.

```python

import Range

inputs = Range.logic.keyboard.inputs
obj = Range.logic.getCurrentController().owner

# active: held down. activated: only on the frame the key goes down.
if inputs[Range.events.WKEY].active:
    obj.applyMovement((0.0, 0.1, 0.0), True)
if inputs[Range.events.SPACEKEY].activated:
    print("jump")
```

## mouse

The current mouse wrapped in an `KX_PythonMouse` object.

```python

import Range

mouse = Range.logic.mouse
mouse.visible = True

if mouse.inputs[Range.events.LEFTMOUSE].activated:
    x, y = mouse.position  # 0.0 to 1.0, from the top left corner
    print("click at", x, y)
```

## motion

Device motion sensors (gyroscope, accelerometer, tilt) wrapped in a `KX_PythonMotion` object.

## joysticks

A list of attached `KX_PythonJoystick`.
The list size is the maximum number of supported joysticks.
If no joystick is available for a given slot, the slot is set to None.

## inputSystem

The input maps of the game, a `KX_InputSystem`. They are loaded from the JSON files in the KeyMapping folder, next to the game file.
