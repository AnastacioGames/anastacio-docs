---
title: "KX_MicrophoneSensor"
description: "Range.types.KX_MicrophoneSensor class reference"
---

Base class: [`SCA_ISensor`](../sca_isensor/)



Reacts to the level of the microphone. The first evaluation turns the microphone on; it is released when the sensor is deleted. Levels are in the range 0.0 to 1.0.

```python
# Open the mouth of the character while the player talks.
import Range

cont = Range.logic.getCurrentController()
sensor = cont.sensors["Microphone"]
cont.owner["mouth"] = sensor.level
```

### mode

What makes the sensor positive. Range 0 to 2:

* 0 - talking: the level is above `threshold` (and stays positive for `hold` seconds after it drops);
* 1 - peak: a single pulse when the peak passes `threshold` (a clap or a blow); it arms again when the peak falls under 70% of the threshold;
* 2 - silence: the level stayed under `threshold` for `hold` seconds.

**Type:** integer

### threshold

Level that separates sound from silence. Range 0.0 to 1.0.

**Type:** float

### hold

Time in seconds used by the talking and silence modes. Range 0.0 to 60.0.

**Type:** float

### propName

Name of a float property of the owner object that receives the current `level` every evaluation. Empty to disable (up to 64 characters).

**Type:** string

### level

Current microphone level, 0.0 to 1.0 (read-only).

**Type:** float

### peak

Current microphone peak, 0.0 to 1.0 (read-only).

**Type:** float

