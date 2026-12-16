---
title: "KX_LightningActuator"
description: "Range.types.KX_LightningActuator class reference"
---

Base class: [`SCA_IActuator`](../sca_iactuator/)



Strikes a lightning at the owner object, through the scene. Negative events do nothing.

```python
# Fire a flash with a visible bolt.
import Range

cont = Range.logic.getCurrentController()
act = cont.actuators["Lightning"]

act.bolt = True
cont.activate(act)
```

### bolt

Passed to the scene when the lightning strikes (the `bolt` option of the actuator).

**Type:** boolean

