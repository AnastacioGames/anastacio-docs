---
title: "KX_MeshBuilderSlot"
description: "Referência da classe Range.types.KX_MeshBuilderSlot"
---

Classe base: [`EXP_PyObjectPlus`](../exp_pyobjectplus/)

:::tip[Veja também]
[`KX_MeshBuilder`](../../types/kx_meshbuilder/), [`KX_Mesh`](../../types/kx_mesh/)
:::



Um slot de material de um `KX_MeshBuilder`: os vértices e índices que usam um material. Obtenha em `KX_MeshBuilder.addSlot` ou `KX_MeshBuilder.slots`.

```python
# Adiciona um quadrado feito de dois triângulos.
points = [(0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0)]
ids = [slot.addVertex(point) for point in points]

slot.addIndex([ids[0], ids[1], ids[2]])
slot.addIndex([ids[0], ids[2], ids[3]])
slot.recalculateNormals()
```

```python
# Mostra o que o slot tem.
print(len(slot.vertices), len(slot.indices))
print(slot.uvCount, slot.colorCount)
```

### addVertex(position, normal=None, tangent=None, uvs=None, colors=None)

Adiciona um vértice.

- **`position`**: posição do vértice.
  - tipo: `mathutils.Vector` (3 values)
- **`normal`**: normal do vértice (padrão: o eixo Z).
  - tipo: `mathutils.Vector` (3 values)
- **`tangent`**: tangente do vértice (padrão: tudo 1).
  - tipo: `mathutils.Vector` (4 values)
- **`uvs`**: uma coordenada UV por camada de UV do construtor.
  - tipo: list of `mathutils.Vector` (2 values)
- **`colors`**: uma cor por camada de cor do construtor.
  - tipo: list of `mathutils.Vector` (4 values)

**Retorna:** o índice do novo vértice.

**Tipo do retorno:** integer

### addIndex(indices)

Adiciona índices à lista de primitivas. Num slot de triângulos, eles também vão para a lista de triângulos.

- **`indices`**: índices de vértice (inteiros positivos).
  - tipo: list of integer

### addPrimitiveIndex(indices)

Adiciona índices só à lista de primitivas.

- **`indices`**: índices de vértice (inteiros positivos).
  - tipo: list of integer

### addTriangleIndex(indices)

Adiciona índices só à lista de triângulos.

- **`indices`**: índices de vértice (inteiros positivos).
  - tipo: list of integer

### removeVertex(start, end=-1)

Remove os vértices de `start` até `end` (exclusive). Com `end` -1, só o vértice `start` é removido. Uma faixa fora da lista de vértices gera `TypeError`.

  - tipo: integer
  - tipo: integer

### removePrimitiveIndex(start, end=-1)

Igual a `removeVertex` para a lista de índices de primitivas.

  - tipo: integer
  - tipo: integer

### removeTriangleIndex(start, end=-1)

Igual a `removeVertex` para a lista de índices de triângulos.

  - tipo: integer
  - tipo: integer

### recalculateNormals()

Recalcula as normais de todos os vértices a partir das faces (suave: as normais das faces que compartilham um vértice são somadas). Gera `TypeError` quando o número de índices não é válido (não é múltiplo de 3 para triângulos).

### vertices

Os vértices do slot (somente leitura).

**Tipo:** `EXP_ListWrapper` of `KX_VertexProxy`

### indices

Os índices de primitivas do slot (somente leitura).

**Tipo:** `EXP_ListWrapper` of integer

### triangleIndices

Os índices de triângulos do slot (somente leitura).

**Tipo:** `EXP_ListWrapper` of integer

### material

O material do slot.

**Tipo:** `KX_BlenderMaterial`

### uvCount

Número de camadas de UV de cada vértice (somente leitura).

**Tipo:** integer

### colorCount

Número de camadas de cor de cada vértice (somente leitura).

**Tipo:** integer

### primitive

Tipo de primitiva do slot (somente leitura). Os valores dados a `KX_MeshBuilder.addSlot` são 0 (triângulos), 1 (pontos) e 2 (linhas).

**Tipo:** integer

