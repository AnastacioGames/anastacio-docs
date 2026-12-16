---
title: "KX_VoiceActuator"
description: "Range.types.KX_VoiceActuator class reference"
---

Base class: [`SCA_IActuator`](../sca_iactuator/)



Records, plays back and saves the microphone voice, and plays it live. The constants for `mode` are not exposed in `Range.logic`; use the integer values listed there.

```python
# Change the voice effect before playing.
import Range

cont = Range.logic.getCurrentController()
voice = cont.actuators["Voice"]
voice.effect = "RADIO"
cont.activate(voice)
```

### mode

What the actuator does. Range 0 to 4:

* 0 - record from the microphone (with `maxSeconds` 0 it records while the sensor is on, otherwise until that time is reached);
* 1 - play the recording of `slot` (ends when the playback finishes);
* 2 - play the microphone live, while the sensor is on;
* 3 - stop the live voice;
* 4 - save the recording of `slot` as `<slot>.wav`.

**Type:** integer

### slot

Name of the recording (1 to 64 characters).

**Type:** string

### effect

Voice effect preset used when playing (1 to 32 characters, default `NONE`).

**Type:** string

### amount

Amount of the effect. Range 0.0 to 1.0.

**Type:** float

### volume

Playback volume. Range 0.0 to 4.0.

**Type:** float

### maxSeconds

Maximum recording time in seconds. Range 0.0 to 600.0; 0 means no limit (record while the sensor is on).

**Type:** float

### useReverb

Applies reverb to the played voice.

**Type:** boolean

