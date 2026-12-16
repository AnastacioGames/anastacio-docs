---
title: "KX_MeshBuilder"
description: "Range.types.KX_MeshBuilder class reference"
---

Base class: [`EXP_PyObjectPlus`](../exp_pyobjectplus/)

:::tip[See also]
[`KX_MeshBuilderSlot`](../../types/kx_meshbuilderslot/), [`KX_Mesh`](../../types/kx_mesh/), [`KX_GameObject`](../../types/kx_gameobject/)
:::



Builds a new mesh from Python, vertex by vertex. Create one, add a slot for each material, fill the slots, then call `finish` to get the `KX_Mesh`.

```python

from Range import logic, types
from mathutils import Vector

scene = logic.getCurrentScene()
builder = types.KX_MeshBuilder("triangle", scene)
slot = builder.addSlot(material)
for pos in (Vector((0, 0, 0)), Vector((1, 0, 0)), Vector((0, 1, 0))):
    slot.addVertex(pos)
slot.addIndex([0, 1, 2])
mesh = builder.finish()
```

```python
# Create a triangle by script and put it on the object.
import Range

scene = Range.logic.getCurrentScene()
own = Range.logic.getCurrentController().owner

builder = Range.types.KX_MeshBuilder("Triangle", scene, ["UVMap"], ["Col"])
slot = builder.addSlot(own.meshes[0].materials[0])

a = slot.addVertex((0.0, 0.0, 0.0))
b = slot.addVertex((1.0, 0.0, 0.0))
c = slot.addVertex((0.0, 1.0, 0.0))
slot.addIndex([a, b, c])
slot.recalculateNormals()

own.replaceMesh(builder.finish())
```

```python
# Copy an existing mesh to change it. Keep the builder in a variable while you use its slots.
import Range

own = Range.logic.getCurrentController().owner

builder = Range.types.KX_MeshBuilder.FromMesh("Copy", own.meshes[0])
print(len(builder.slots))
```

### __init__(name, scene, uvs=None, colors=None)

- **`name`**: name of the new mesh.
  - type: string
- **`scene`**: scene of the mesh.
  - type: `KX_Scene`
- **`uvs`**: names of the UV layers (at most the number of texture units). The mesh always has at least one.
  - type: list of string
- **`colors`**: names of the color layers. The mesh always has at least one.
  - type: list of string

Creates a builder that starts with the slots of an existing mesh.

- **`name`**: name of the new mesh.
  - type: string
- **`mesh`**: the mesh to copy.
  - type: `KX_Mesh`

**Return type:** `KX_MeshBuilder`

### addSlot(material, primitive=0)

Adds a slot for a material.

- **`material`**: the material of the slot.
  - type: `KX_BlenderMaterial`
- **`primitive`**: 0 - triangles, 1 - points, 2 - lines. Any other value raises `TypeError`.
  - type: integer

**Return type:** `KX_MeshBuilderSlot`

### finish()

Creates the mesh from the slots. Raises `TypeError` when there is no slot or when a slot has an invalid number of indices.

**Return type:** `KX_Mesh`

### slots

The slots of the builder (read-only).

**Type:** `EXP_ListValue` of `KX_MeshBuilderSlot`

## Not in the Range documentation

These items exist in the engine but were not in the Range documentation. The ones marked **new in Anastacio** were added by Anastacio Engine.

### FromMesh(name, mesh)

 <small>method</small>

Creates a builder from an existing mesh, to copy and edit it.

**Returns:** `KX_MeshBuilder`

