---
title: "KX_MeshBuilder"
description: "Referência da classe Range.types.KX_MeshBuilder"
---

Classe base: [`EXP_PyObjectPlus`](../exp_pyobjectplus/)

:::tip[Veja também]
[`KX_MeshBuilderSlot`](../../types/kx_meshbuilderslot/), [`KX_Mesh`](../../types/kx_mesh/), [`KX_GameObject`](../../types/kx_gameobject/)
:::



Cria uma nova malha pelo Python, vértice por vértice. Crie um, adicione um slot para cada material, preencha os slots e chame `finish` para obter o `KX_Mesh`.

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
# Cria um triângulo por script e coloca no objeto.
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
# Copia uma malha existente para alterar. Guarde o construtor em uma variável enquanto usa os slots.
import Range

own = Range.logic.getCurrentController().owner

builder = Range.types.KX_MeshBuilder.FromMesh("Copy", own.meshes[0])
print(len(builder.slots))
```

### __init__(name, scene, uvs=None, colors=None)

- **`name`**: nome da nova malha.
  - tipo: string
- **`scene`**: cena da malha.
  - tipo: `KX_Scene`
- **`uvs`**: nomes das camadas de UV (no máximo o número de unidades de textura). A malha sempre tem pelo menos uma.
  - tipo: list of string
- **`colors`**: nomes das camadas de cor. A malha sempre tem pelo menos uma.
  - tipo: list of string

Cria um construtor que começa com os slots de uma malha existente.

- **`name`**: nome da nova malha.
  - tipo: string
- **`mesh`**: a malha a copiar.
  - tipo: `KX_Mesh`

**Tipo do retorno:** `KX_MeshBuilder`

### addSlot(material, primitive=0)

Adiciona um slot para um material.

- **`material`**: o material do slot.
  - tipo: `KX_BlenderMaterial`
- **`primitive`**: 0 - triângulos, 1 - pontos, 2 - linhas. Qualquer outro valor gera `TypeError`.
  - tipo: integer

**Tipo do retorno:** `KX_MeshBuilderSlot`

### finish()

Cria a malha a partir dos slots. Gera `TypeError` quando não há slot ou quando um slot tem número inválido de índices.

**Tipo do retorno:** `KX_Mesh`

### slots

Os slots do construtor (somente leitura).

**Tipo:** `EXP_ListValue` of `KX_MeshBuilderSlot`

## Sem documentação da Range

Estes itens existem na engine mas não estavam na documentação da Range. Os marcados **novo na Anastacio** foram adicionados pela Anastacio Engine.

### FromMesh(name, mesh)

 <small>método</small>

Cria um construtor a partir de uma malha existente, para copiá-la e editá-la.

**Retorna:** `KX_MeshBuilder`

