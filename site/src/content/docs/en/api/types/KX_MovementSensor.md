---
title: "KX_MovementSensor"
description: "Range.types.KX_MovementSensor class reference"
---

Base class: [`SCA_ISensor`](../sca_isensor/)



Detects when the owner object moves more than a threshold between two evaluations, along one axis or any axis. Positive when the movement starts, negative when it stops.

```python
# Fire when the object moves on any axis.
import Range

sensor = Range.logic.getCurrentController().sensors["Movement"]

sensor.axis = 6
sensor.threshold = 0.05

if sensor.positive:
    print("Moving")
```

### threshold

Minimum position change between two evaluations that counts as movement. Range 0.001 to 10000.0.

**Type:** float

### axis

Axis that is checked. Range 0 to 6:

* 0, 1, 2 - movement toward +X, +Y or +Z;
* 3, 4, 5 - movement toward -X, -Y or -Z;
* 6 - movement in any direction on any axis.

**Type:** integer

