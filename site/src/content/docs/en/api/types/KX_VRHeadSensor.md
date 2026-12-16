---
title: "KX_VRHeadSensor"
description: "Range.types.KX_VRHeadSensor class reference"
---

Base class: [`SCA_ISensor`](../sca_isensor/)



Detects head gestures through the orientation of the active camera of the scene (the VR headset when one drives it). Angles are in radians.

```python
# Confirm with a nod of the head.
import Range

sensor = Range.logic.getCurrentController().sensors["VRHead"]

sensor.mode = 4
sensor.time = 1.0

if sensor.positive:
    print("Yes")
```

```python
# Read the current rotation of the head.
import Range

sensor = Range.logic.getCurrentController().sensors["VRHead"]

print(sensor.yaw, sensor.pitch, sensor.roll)
```

### mode

Gesture that makes the sensor positive. Range 0 to 5:

* 0 - looking up (pitch >= `angle`);
* 1 - looking down (pitch <= -`angle`);
* 2 - head tilted to the left (roll >= `angle`);
* 3 - head tilted to the right (roll <= -`angle`);
* 4 - nod: the pitch moves away from the rest value by `angle` and comes back, inside `time`;
* 5 - shake: the same with the yaw.

**Type:** integer

### angle

Angle of the gesture, in radians. Range 0.0 to 1.6.

**Type:** float

### time

Time allowed for the nod and shake gestures, in seconds. Range 0.05 to 10.0.

**Type:** float

### pitch

Current pitch of the head in radians; positive looking up (read-only).

**Type:** float

### yaw

Current yaw of the head in radians, unwrapped so it does not jump at +-180 degrees (read-only).

**Type:** float

### roll

Current roll of the head in radians; positive when tilted to the left (read-only).

**Type:** float

