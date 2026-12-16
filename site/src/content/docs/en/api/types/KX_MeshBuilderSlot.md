---
title: "KX_MeshBuilderSlot"
description: "Range.types.KX_MeshBuilderSlot class reference"
---

Base class: [`EXP_PyObjectPlus`](../exp_pyobjectplus/)

:::tip[See also]
[`KX_MeshBuilder`](../../types/kx_meshbuilder/), [`KX_Mesh`](../../types/kx_mesh/)
:::



One material slot of a `KX_MeshBuilder`: the vertices and indices that use one material. Get it from `KX_MeshBuilder.addSlot` or `KX_MeshBuilder.slots`.

```python
# Add a square made of two triangles.
points = [(0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0)]
ids = [slot.addVertex(point) for point in points]

slot.addIndex([ids[0], ids[1], ids[2]])
slot.addIndex([ids[0], ids[2], ids[3]])
slot.recalculateNormals()
```

```python
# See what the slot has.
print(len(slot.vertices), len(slot.indices))
print(slot.uvCount, slot.colorCount)
```

### addVertex(position, normal=None, tangent=None, uvs=None, colors=None)

Adds a vertex.

- **`position`**: position of the vertex.
  - type: `mathutils.Vector` (3 values)
- **`normal`**: normal of the vertex (default: the Z axis).
  - type: `mathutils.Vector` (3 values)
- **`tangent`**: tangent of the vertex (default: all ones).
  - type: `mathutils.Vector` (4 values)
- **`uvs`**: one UV coordinate per UV layer of the builder.
  - type: list of `mathutils.Vector` (2 values)
- **`colors`**: one color per color layer of the builder.
  - type: list of `mathutils.Vector` (4 values)

**Returns:** the index of the new vertex.

**Return type:** integer

### addIndex(indices)

Adds indices to the primitive list. For a triangle slot they are also added to the triangle list.

- **`indices`**: vertex indices (positive integers).
  - type: list of integer

### addPrimitiveIndex(indices)

Adds indices to the primitive list only.

- **`indices`**: vertex indices (positive integers).
  - type: list of integer

### addTriangleIndex(indices)

Adds indices to the triangle list only.

- **`indices`**: vertex indices (positive integers).
  - type: list of integer

### removeVertex(start, end=-1)

Removes the vertices from `start` up to (not including) `end`. With `end` -1 only the vertex `start` is removed. A range outside the vertex list raises `TypeError`.

  - type: integer
  - type: integer

### removePrimitiveIndex(start, end=-1)

Same as `removeVertex` for the primitive index list.

  - type: integer
  - type: integer

### removeTriangleIndex(start, end=-1)

Same as `removeVertex` for the triangle index list.

  - type: integer
  - type: integer

### recalculateNormals()

Recomputes the normals of all the vertices from the faces (smooth: the normals of the faces that share a vertex are added). Raises `TypeError` when the number of indices is not valid (not a multiple of 3 for triangles).

### vertices

The vertices of the slot (read-only).

**Type:** `EXP_ListWrapper` of `KX_VertexProxy`

### indices

The primitive indices of the slot (read-only).

**Type:** `EXP_ListWrapper` of integer

### triangleIndices

The triangle indices of the slot (read-only).

**Type:** `EXP_ListWrapper` of integer

### material

The material of the slot.

**Type:** `KX_BlenderMaterial`

### uvCount

Number of UV layers of each vertex (read-only).

**Type:** integer

### colorCount

Number of color layers of each vertex (read-only).

**Type:** integer

### primitive

Primitive type of the slot (read-only). The values given to `KX_MeshBuilder.addSlot` are 0 (triangles), 1 (points) and 2 (lines).

**Type:** integer

