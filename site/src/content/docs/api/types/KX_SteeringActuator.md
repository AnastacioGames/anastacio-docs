---
title: "KX_SteeringActuator"
description: "Referência da classe Range.types.KX_SteeringActuator"
---

Classe base: [`SCA_IActuator`](../sca_iactuator/)

:::tip[Veja também]
[`KX_NavMeshObject`](../../types/kx_navmeshobject/)
:::



Atuador Steering para navegação.

```python
# Segue o jogador usando uma malha de navegação.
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

O comportamento de steering a usar.

**Tipo:** one of `these constants`

### velocity

Módulo da velocidade

**Tipo:** float

### acceleration

Aceleração máxima

**Tipo:** float

### turnspeed

Velocidade máxima de giro

**Tipo:** float

### distance

Distância de relaxamento

**Tipo:** float

### target

Objeto alvo

**Tipo:** `KX_GameObject`

### navmesh

Navigation mesh

**Tipo:** `KX_GameObject`

### selfterminated

Termina quando o alvo é alcançado

**Tipo:** boolean

### enableVisualization

Liga a visualização de depuração

**Tipo:** boolean

### pathUpdatePeriod

Período de atualização do caminho

**Tipo:** int

### path

Lista de pontos do caminho.

**Tipo:** list of `mathutils.Vector`

### facingMode

Como o atuador vira o objeto, limitado a 0 .. 6: 0 sem virar (o eixo Y do próprio objeto), 1 track X, 2 track Y, 3 track Z, 4 track -X, 5 track -Y, 6 track -Z (a opção Facing do atuador).

**Tipo:** int

### lockZVelocity

Mantém a velocidade Z inalterada.

**Tipo:** boolean

### steeringVec

O vetor de direção da última atualização (somente leitura).

**Tipo:** `mathutils.Vector` (read only)

