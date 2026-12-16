---
title: "KX_InputSystem"
description: "Range.types.KX_InputSystem class reference"
---

Base class: [`EXP_PyObjectPlus`](../exp_pyobjectplus/)

:::tip[See also]
[`KX_InputTable`](../../types/kx_inputtable/), [`KX_PythonKeyboard`](../../types/kx_pythonkeyboard/), [`KX_PythonJoystick`](../../types/kx_pythonjoystick/)
:::



The input maps of the game, available as `Range.logic.inputSystem`. Each map is a JSON file of the `KeyMapping` folder, next to the game file, and holds input tables (actions) with their bindings.

```python

from Range import logic

jump = logic.inputSystem.inputMaps["Player"]["Jump"]
if jump.activated:
    print("jump")
```

```python
# List the maps and the actions that were loaded.
import Range

for mapName, tables in Range.logic.inputSystem.inputMaps.items():
    print(mapName, list(tables))
```

```python
# Save a new sensitivity chosen in the options menu. Arguments: map, action, binding, value.
import Range

system = Range.logic.inputSystem

if system.changeSensitivity("Player", "Jump", "keyboard", 0.5):
    system.reloadInputMaps()
```

```python
# Change the key of an action. The map is the file KeyMapping/Player.json, next to the game.
import Range

system = Range.logic.inputSystem

if system.changeKeyMap("Player", "Jump", "keyboard", "BUTTON", Range.events.SPACEKEY):
    system.reloadInputMaps()
```

### reloadInputMaps()

Loads the JSON files of the maps again, so the changes made with `changeKeyMap`, `changeSensitivity` and `changeJoystickIndex` take effect. It is slow (the engine logs a warning), so do not call it every frame.

### changeKeyMap(inputMap, inputTable, name, keyType, value)

Changes the key of a binding **in the JSON file** of the map (the file is rewritten). Logs an error and returns False when the map, the table, the binding or `keyType` is not found, or the file cannot be written.

- **`inputMap`**: name of the map (the file name without `.json`).
  - type: string
- **`inputTable`**: name of the input table.
  - type: string
- **`name`**: name of the binding.
  - type: string
- **`keyType`**: name of the field of the binding that holds the key.
  - type: string
- **`value`**: the new key code.
  - type: integer

**Returns:** True when the file was saved.

**Return type:** boolean

### changeSensitivity(inputMap, inputTable, name, value)

Changes the sensitivity of a binding in the JSON file of the map. Same errors and return value as `changeKeyMap`.

  - type: string
  - type: string
  - type: string
- **`value`**: the new sensitivity.
  - type: float

**Return type:** boolean

### changeJoystickIndex(inputMap, inputTable, name, value)

Changes the joystick index of a binding in the JSON file of the map. Same errors and return value as `changeKeyMap`.

  - type: string
  - type: string
  - type: string
- **`value`**: the new joystick index.
  - type: integer

**Return type:** boolean

### inputMaps

The loaded maps (read-only). A dictionary of `{map name: {table name: KX_InputTable}}`.

**Type:** dict

