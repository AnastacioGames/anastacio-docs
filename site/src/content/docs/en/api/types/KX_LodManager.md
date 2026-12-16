---
title: "KX_LodManager"
description: "Range.types.KX_LodManager class reference"
---

Base class: [`EXP_PyObjectPlus`](../exp_pyobjectplus/)



This class contains a list of all levels of detail used by a game object.

```python

# Graphics option: values above 1.0 switch to the simpler levels sooner.
import Range

obj = Range.logic.getCurrentController().owner

if obj.lodManager is not None:
    obj.lodManager.distanceFactor = 2.0
```

```python

# Use the same levels of detail in another object.
import Range

scene = Range.logic.getCurrentScene()
scene.objects["TreeB"].lodManager = scene.objects["TreeA"].lodManager
```

```python

# Also switch the physics mesh when the level changes.
import Range

obj = Range.logic.getCurrentController().owner

if obj.lodManager is not None:
    obj.lodManager.updatePhysics = True
```

### levels

Return the list of all levels of detail of the lod manager.

**Type:** list of `KX_LodLevel`

### distanceFactor

Method to multiply the distance to the camera.

**Type:** float

### updatePhysics

Also update the physics shape when the level of detail changes. Starts from the object's Update Physics LOD option.

**Type:** boolean

