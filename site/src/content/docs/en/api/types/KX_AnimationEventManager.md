---
title: "KX_AnimationEventManager"
description: "Range.types.KX_AnimationEventManager class reference"
---

Base class: [`EXP_Value`](../exp_value/)

:::tip[See also]
[`KX_AnimationEvent`](../../types/kx_animationevent/), [`SCA_AnimationEventSensor`](../../types/sca_animationeventsensor/)
:::



Holds the animation events of an object. Get it from `KX_GameObject.animationEventManager`.

```python
# Play a step sound on the frames marked in the animation.
import Range

cont = Range.logic.getCurrentController()
own = cont.owner

fired = sum(event.getFireCount() for event in own.animationEventManager.events)

if fired != own.get("steps", 0):
    own["steps"] = fired
    cont.activate("StepSound")
```

### events

The animation events of the object (read-only).

**Type:** `EXP_ListWrapper` of `KX_AnimationEvent`

