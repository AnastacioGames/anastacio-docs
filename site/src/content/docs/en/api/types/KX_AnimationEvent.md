---
title: "KX_AnimationEvent"
description: "Range.types.KX_AnimationEvent class reference"
---

Base class: [`EXP_Value`](../exp_value/)



An animation event of an object: it fires at trigger frames of an action and can call a Python function (`module.function`). Get it from `KX_AnimationEventManager.events`.

```python
# See how many times each event of the animation fired.
import Range

own = Range.logic.getCurrentController().owner

for event in own.animationEventManager.events:
    print(event.triggers, event.getFireCount())
```

### getFireCount(index=-1)

Number of times a trigger fired.

- **`index`**: index of the trigger in `triggers`; -1 counts all the triggers together.
  - type: integer

**Return type:** integer

### triggers

The frame of each trigger of the event (read-only).

**Type:** list of integer

