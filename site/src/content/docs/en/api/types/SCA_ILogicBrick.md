---
title: "SCA_ILogicBrick"
description: "Range.types.SCA_ILogicBrick class reference"
---

Base class: [`EXP_Value`](../exp_value/)



Base class for all logic bricks.

```python
# Sensors, controllers and actuators know their object.
import Range

cont = Range.logic.getCurrentController()
sensor = cont.sensors[0]

print(sensor.owner.name, sensor.name, sensor.executePriority)
```

### executePriority

This determines the order controllers are evaluated, and actuators are activated (lower priority is executed first).

**Type:** executePriority: int

### owner

The game object this logic brick is attached to (read-only).

**Type:** `KX_GameObject` or None in exceptional cases.

### name

The name of this logic brick (read-only).

**Type:** string

### fireCount

How many times this brick has fired (read-only).

**Type:** int (read only)

