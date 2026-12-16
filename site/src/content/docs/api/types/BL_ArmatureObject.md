---
title: "BL_ArmatureObject"
description: "Referência da classe Range.types.BL_ArmatureObject"
---

Classe base: [`KX_GameObject`](../kx_gameobject/)

:::tip[Veja também]
[`BL_ArmatureChannel`](../../types/bl_armaturechannel/), [`BL_ArmatureBone`](../../types/bl_armaturebone/), [`BL_ArmatureConstraint`](../../types/bl_armatureconstraint/), [`BL_ActionActuator`](../../types/bl_actionactuator/)
:::



Um objeto armature.

```python
# Soma uma rotação ao osso por cima da animação.
import Range

armature = Range.logic.getCurrentController().owner

armature.setBoneRotationOffset("Spine", (0.2, 0.0, 0.0))
```

```python
# Devolve o osso para a animação.
import Range

armature = Range.logic.getCurrentController().owner

armature.clearBoneRotationOffset("Spine")
```

```python
# Lista os canais.
import Range

armature = Range.logic.getCurrentController().owner

for channel in armature.channels:
    print(channel.name)
```

### constraints

A lista de constraints de armature definidas nesta armature. Os elementos podem ser acessados por índice ou por string. O formato da chave em string é '<bone_name>:<constraint_name>'.

**Tipo:** list of `BL_ArmatureConstraint`

### channels

A lista de canais da armature. Os elementos podem ser acessados por índice ou pelo nome do bone.

**Tipo:** list of `BL_ArmatureChannel`

### update()

Garante que a armature será atualizada no próximo frame gráfico.

Isto não é necessário se um KX_ArmatureActuator no modo run estiver ativo ou se uma action estiver tocando. Use esta função nos outros casos. Ela precisa ser chamada a cada frame para garantir que a armature seja atualizada continuamente.

### draw()

Desenha linhas que representam a armature, para vê-la em tempo real.

### setBoneRotationOffset(bone, rotation)

Rotação extra de um osso por cima das ações em execução, no espaço local do osso. Permanece até `clearBoneRotationOffset`.

- **`bone`**: nome do osso
  - tipo: string
- **`rotation`**: euler XYZ (3 floats, em radianos) ou quaternion (4 floats, w x y z)
  - tipo: sequence of floats

**Erro:** quando o osso não é encontrado ou a rotação tem outro tamanho

### clearBoneRotationOffset(bone=None)

Remove a rotação extra de um osso ou de todos os ossos.

- **`bone`**: nome do osso, None para todos os ossos
  - tipo: string or None

