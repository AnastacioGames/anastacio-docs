---
title: "KX_Speaker"
description: "Range.types.KX_Speaker class reference"
---

Base class: [`KX_GameObject`](../kx_gameobject/)

:::tip[See also]
[`KX_SoundActuator`](../../types/kx_soundactuator/), [`KX_Scene`](../../types/kx_scene/)
:::



A speaker object that plays a sound in the scene. It has all the attributes and methods of `KX_GameObject`.

```python
# Control a speaker of the scene.
import Range

scene = Range.logic.getCurrentScene()

for speaker in scene.speakers:
    speaker.volume = 0.5
    speaker.pitch = 1.0
    speaker.Play()
```

```python
# Pause, continue from the start or stop.
import Range

speaker = Range.logic.getCurrentScene().speakers[0]

speaker.Pause()
speaker.Restart()
speaker.Stop()
```

```python
# Sound that gets lower with distance.
import Range

speaker = Range.logic.getCurrentScene().speakers[0]

speaker.distance_reference = 2.0
speaker.distance_maximum = 40.0
speaker.attenuation = 1.0
```

### Play()

Starts the sound. If it is paused it resumes; if it is already playing nothing happens.

### Restart()

Goes back to the starting position when playing; resumes when paused; starts the sound otherwise.

### Pause()

Pauses the sound.

### Stop()

Stops the sound. A later `Play` starts it again.

### SetSound(sound, cache=False)

Changes the sound of the speaker and stops the one that was playing.

- **`sound`**: the new sound.
  - type: `aud.Sound`
- **`cache`**: when True the sound is cached in memory.
  - type: boolean

### SetEffect(effectType, filterType=0)

Applies a sound effect (and optionally a filter) to the playing sound. From then on the script owns the effect and reverb areas no longer change this speaker.

- **`effectType`**: effect type (the same numbers returned by `GetActiveEffect`).
  - type: integer
- **`filterType`**: filter type (the numbers returned by `GetActiveEffectFilter`).
  - type: integer

### RemoveEffect()

Removes the effect and the filter. Has no effect before the sound has started.

### GetActiveEffect()

Returns the type of the active effect.

**Returns:** the type of the active effect (0 when there is none).

**Return type:** integer

### GetActiveEffectFilter()

Returns the type of the active filter.

**Returns:** the type of the active filter (0 when there is none).

**Return type:** integer

### sound

The sound of the speaker, or None.

**Type:** `aud.Sound` or None

### playbackManager

The playback manager that plays this speaker, or None.

### catkey

Key of the playback category, or None when there is none.

**Type:** integer or None

### is3D

True when the speaker has 3D positioning (read-only).

**Type:** boolean

### mode

What happens when the sound ends. Range 1 to 3: 1 - play once, 2 - loop, 3 - loop back and forth.

**Type:** integer

### volume

Volume of the speaker.

**Type:** float

### pitch

Pitch of the speaker.

**Type:** float

### time

Playback position in seconds. 0.0 when the sound is not playing.

**Type:** float

### volume_maximum

Maximum volume (3D sound).

**Type:** float

### volume_minimum

Minimum volume (3D sound).

**Type:** float

### distance_reference

Distance at which the volume is the full volume (3D sound).

**Type:** float

### distance_maximum

Distance after which the volume no longer falls (3D sound).

**Type:** float

### attenuation

How fast the volume falls with the distance (3D sound).

**Type:** float

### cone_angle_inner

Inner angle of the sound cone (3D sound).

**Type:** float

### cone_angle_outer

Outer angle of the sound cone (3D sound).

**Type:** float

### cone_volume_outer

Volume outside the outer cone (3D sound).

**Type:** float

### use_reverb_area

When True the speaker takes the reverb of the reverb area it is in.

**Type:** boolean

### reverb_density

Parameter of the reverb effect of the speaker (the usual reverb parameter of the audio library).

**Type:** float

### reverb_diffusion

Parameter of the reverb effect of the speaker (the usual reverb parameter of the audio library).

**Type:** float

### reverb_gain

Parameter of the reverb effect of the speaker (the usual reverb parameter of the audio library).

**Type:** float

### reverb_gain_hf

Parameter of the reverb effect of the speaker (the usual reverb parameter of the audio library).

**Type:** float

### reverb_decay_time

Parameter of the reverb effect of the speaker (the usual reverb parameter of the audio library).

**Type:** float

### reverb_decay_hf_ratio

Parameter of the reverb effect of the speaker (the usual reverb parameter of the audio library).

**Type:** float

### reverb_reflections_gain

Parameter of the reverb effect of the speaker (the usual reverb parameter of the audio library).

**Type:** float

### reverb_reflections_delay

Parameter of the reverb effect of the speaker (the usual reverb parameter of the audio library).

**Type:** float

### reverb_late_reverb_gain

Parameter of the reverb effect of the speaker (the usual reverb parameter of the audio library).

**Type:** float

### reverb_late_reverb_delay

Parameter of the reverb effect of the speaker (the usual reverb parameter of the audio library).

**Type:** float

### reverb_air_absorption_gain_hf

Parameter of the reverb effect of the speaker (the usual reverb parameter of the audio library).

**Type:** float

### reverb_room_rolloff_factor

Parameter of the reverb effect of the speaker (the usual reverb parameter of the audio library).

**Type:** float

### reverb_decay_limit_hf

Parameter of the reverb effect of the speaker (the usual reverb parameter of the audio library).

**Type:** float

### filter_gain

Overall gain of the filter of the speaker.

**Type:** float

### filter_gainlf

Gain of the filter of the speaker for low frequencies.

**Type:** float

### filter_gainhf

Gain of the filter of the speaker for high frequencies.

**Type:** float

