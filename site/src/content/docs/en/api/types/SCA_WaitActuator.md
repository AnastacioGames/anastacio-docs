---
title: "SCA_WaitActuator"
description: "Range.types.SCA_WaitActuator class reference"
---

Base class: [`SCA_IActuator`](../sca_iactuator/)



Waits for `duration` seconds after a positive event and then ends. Negative pulses neither start nor stop the wait.

```python
# Wait three seconds.
import Range

cont = Range.logic.getCurrentController()
act = cont.actuators["Wait"]

act.duration = 3.0
act.useRestart = False
cont.activate(act)
```

```python
# Show the remaining time.
import Range

act = Range.logic.getCurrentController().actuators["Wait"]

if act.waiting:
    print(act.duration - act.elapsed)
```

### duration

Time to wait, in seconds. Range 0.0 to 100000.0.

**Type:** float

### useRestart

When True, a new positive event while waiting restarts the count.

**Type:** boolean

### waiting

True while the wait is in progress (read-only).

**Type:** boolean

### elapsed

Seconds since the wait started; 0.0 when not waiting (read-only).

**Type:** float

