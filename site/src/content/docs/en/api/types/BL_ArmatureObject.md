---
title: "BL_ArmatureObject"
description: "Range.types.BL_ArmatureObject class reference"
---

Base class: [`KX_GameObject`](../kx_gameobject/)

:::tip[See also]
[`BL_ArmatureChannel`](../../types/bl_armaturechannel/), [`BL_ArmatureBone`](../../types/bl_armaturebone/), [`BL_ArmatureConstraint`](../../types/bl_armatureconstraint/), [`BL_ActionActuator`](../../types/bl_actionactuator/)
:::



An armature object.

```python
# Offset a bone on top of the animation.
import Range

armature = Range.logic.getCurrentController().owner

armature.setBoneRotationOffset("Spine", (0.2, 0.0, 0.0))
```

```python
# Give the bone back to the animation.
import Range

armature = Range.logic.getCurrentController().owner

armature.clearBoneRotationOffset("Spine")
```

```python
# List the channels.
import Range

armature = Range.logic.getCurrentController().owner

for channel in armature.channels:
    print(channel.name)
```

### constraints

The list of armature constraint defined on this armature.
Elements of the list can be accessed by index or string.
The key format for string access is '<bone_name>:<constraint_name>'.

**Type:** list of `BL_ArmatureConstraint`

### channels

The list of armature channels.
Elements of the list can be accessed by index or name the bone.

**Type:** list of `BL_ArmatureChannel`

### update()

Ensures that the armature will be updated on next graphic frame.

This action is unecessary if a KX_ArmatureActuator with mode run is active
or if an action is playing. Use this function in other cases. It must be called
on each frame to ensure that the armature is updated continously.

### draw()

Draw lines that represent armature to view it in real time.

### setBoneRotationOffset(bone, rotation)

Extra rotation for a bone on top of the playing actions, in the bone's local space. It stays until `clearBoneRotationOffset`.

- **`bone`**: name of the bone
  - type: string
- **`rotation`**: euler XYZ (3 floats, radians) or quaternion (4 floats, w x y z)
  - type: sequence of floats

**Raises:** when the bone is not found or the rotation has another size

### clearBoneRotationOffset(bone=None)

Removes the extra rotation of one bone, or of all bones.

- **`bone`**: name of the bone, None for all bones
  - type: string or None

