---
title: "KX_SteeringActuator"
description: "Range.types.KX_SteeringActuator class reference"
---

Base class: [`SCA_IActuator`](../sca_iactuator/)

:::tip[See also]
[`KX_NavMeshObject`](../../types/kx_navmeshobject/)
:::



Steering Actuator for navigation.

```python
# Follow the player using a navigation mesh.
import Range

cont = Range.logic.getCurrentController()
scene = Range.logic.getCurrentScene()
act = cont.actuators["Steering"]

act.behavior = Range.logic.KX_STEERING_PATHFOLLOWING
act.target = scene.objects["Player"]
act.navmesh = scene.objects["Navmesh"]
act.velocity = 3.0
act.distance = 1.0
cont.activate(act)
```

### behavior

The steering behavior to use.

**Type:** one of `these constants`

### velocity

Velocity magnitude

**Type:** float

### acceleration

Max acceleration

**Type:** float

### turnspeed

Max turn speed

**Type:** float

### distance

Relax distance

**Type:** float

### target

Target object

**Type:** `KX_GameObject`

### navmesh

Navigation mesh

**Type:** `KX_GameObject`

### selfterminated

Terminate when target is reached

**Type:** boolean

### enableVisualization

Enable debug visualization

**Type:** boolean

### pathUpdatePeriod

Path update period

**Type:** int

### path

Path point list.

**Type:** list of `mathutils.Vector`

### facingMode

How the actuator faces the object, clamped to 0 .. 6: 0 no facing (the object's own Y axis), 1 track X, 2 track Y, 3 track Z, 4 track -X, 5 track -Y, 6 track -Z (the Facing option of the actuator).

**Type:** int

### lockZVelocity

Keep the Z velocity unchanged.

**Type:** boolean

### steeringVec

The steering vector of the last update (read-only).

**Type:** `mathutils.Vector` (read only)

