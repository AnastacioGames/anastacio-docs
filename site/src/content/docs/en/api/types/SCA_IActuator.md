---
title: "SCA_IActuator"
description: "Range.types.SCA_IActuator class reference"
---

Base class: [`SCA_ILogicBrick`](../sca_ilogicbrick/)



Base class for all actuator logic bricks. It has no Python attributes or methods of its own. In the running engine it is not a Python type: each actuator class derives directly from `SCA_ILogicBrick`, so `isinstance(x, SCA_IActuator)` is not available. It is kept here only to match the C++ class hierarchy. To test for an actuator, use the concrete class (for example `KX_SoundActuator`) or the object's `actuators` list.

```python
# All actuators are turned on and off by the controller.
import Range

cont = Range.logic.getCurrentController()

for act in cont.actuators:
    if cont.sensors[0].positive:
        cont.activate(act)
    else:
        cont.deactivate(act)
```



