# KX_AnimationEventManager

Base class: [`EXP_Value`](EXP_Value.md)

> **See also:**
[`KX_AnimationEvent`](KX_AnimationEvent.md), [`SCA_AnimationEventSensor`](SCA_AnimationEventSensor.md)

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

## events

The animation events of the object (read-only).

**Type:** `EXP_ListWrapper` of `KX_AnimationEvent`
