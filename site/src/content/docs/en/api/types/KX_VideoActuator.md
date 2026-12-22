---
title: "KX_VideoActuator"
description: "Range.types.KX_VideoActuator class reference"
---

Base class: [`SCA_IActuator`](../sca_iactuator/)



Controls the Video Player of an object (play, pause, stop, seek). The object needs a Video Player (Video Player panel of the Object tab); without it the actuator warns once and ends as failed.

The Play and Restart commands keep the actuator active until the video ends. With a Fade Out, the end comes after the fade out finishes: an Actuator sensor in Finished mode (for example to remove the scene with the video) fires only when the video has faded away.

```python
# Pause the video of another object.
import Range

cont = Range.logic.getCurrentController()
act = cont.actuators["Video"]

act.object = "Screen"
act.mode = 1
cont.activate(act)
```

```python
# Skip ten seconds ahead.
import Range

cont = Range.logic.getCurrentController()
act = cont.actuators["Video"]

act.mode = 5
act.seconds = 10.0
act.useRelative = True
cont.activate(act)
```

### mode

Command sent to the Video Player on a positive event. Range 0 to 5:

* 0 - play;
* 1 - pause;
* 2 - toggle (pause if playing, play otherwise);
* 3 - stop;
* 4 - restart (seek to 0 and play);
* 5 - seek to `seconds`.

**Type:** integer

### seconds

Time used by the seek mode, in seconds. Range -100000.0 to 100000.0.

**Type:** float

### useRelative

When True the seek moves from the current position instead of going to the absolute time.

**Type:** boolean

### object

Object whose Video Player is controlled. None means the object that owns the actuator.

**Type:** `KX_GameObject` or None

