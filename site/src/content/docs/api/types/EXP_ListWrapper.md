---
title: "EXP_ListWrapper"
description: "Referência da classe Range.types.EXP_ListWrapper"
---

Classe base: [`EXP_Value`](../exp_value/)



Uma lista somente leitura que envolve uma sequência pertencente a um objeto, por exemplo `KX_MeshBuilderSlot.vertices` ou `KX_AnimationEventManager.events`. Suporta as operações usuais de sequência (indexação, `len()`, iteração); os itens são criados quando lidos. Ler depois que o dono foi liberado gera `SystemError`.

### get(key, default=None)

Igual a `dict.get`: devolve o item cujo nome é `key`, ou `default` quando não há. Só funciona para listas cujos itens têm nome; senão gera `SystemError`.

- **`key`**: nome do item.
  - tipo: string

**Retorna:** o item ou `default`.

