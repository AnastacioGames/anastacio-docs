---
title: "KX_CharacterWrapper"
description: "Referência da classe Range.types.KX_CharacterWrapper"
---

Classe base: [`EXP_PyObjectPlus`](../exp_pyobjectplus/)

:::tip[Veja também]
[`KX_GameObject`](../../types/kx_gameobject/), [`Range.constraints`](../../modulos/constraints/)
:::



Um wrapper que expõe as opções de física de personagem.

:::note
Quando o objeto do personagem é removido, todo método e atributo do wrapper gera `ReferenceError`. Suspender a física mantém o personagem, então o wrapper continua funcionando.
:::

```python
# Anda e pula com um objeto Character.
import Range
from Range import constraints

own = Range.logic.getCurrentController().owner
character = constraints.getCharacter(own)
keys = Range.logic.keyboard.inputs

speed = 0.1 if keys[Range.events.WKEY].active else 0.0
character.walkDirection = (0.0, speed, 0.0)

if keys[Range.events.SPACEKEY].activated and character.onGround:
    character.jump()
```

```python
# Abaixa, e levanta quando houver espaço.
import Range
from Range import constraints

own = Range.logic.getCurrentController().owner
character = constraints.getCharacter(own)
crouch = Range.logic.keyboard.inputs[Range.events.LEFTCTRLKEY].active

if crouch:
    character.posture = "CROUCH"
elif character.canStand:
    character.posture = "STAND"
```

```python
# Permite pulo duplo.
import Range
from Range import constraints

character = constraints.getCharacter(Range.logic.getCurrentController().owner)

character.maxJumps = 2
character.jumpSpeed = 8.0
```

### onGround

Se o personagem está no chão ou não (somente leitura).

**Tipo:** boolean

### gravity

O valor de gravidade usado para o personagem.

**Tipo:** float

### fallSpeed

A velocidade de queda do personagem.

**Tipo:** float

### maxJumps

O número máximo de pulos que o personagem pode dar antes de tocar o chão. O padrão é 1. 2 permite pulo duplo, e assim por diante.

**Tipo:** int in [0, 255], default 1

### jumpCount

A contagem de pulos atual. Serve para ter lógicas diferentes para pulo simples e pulo duplo, por exemplo, uma animação diferente no segundo pulo.

**Tipo:** int

### jumpSpeed

A velocidade de pulo do personagem.

**Tipo:** float

### maxSlope

A inclinação máxima que o personagem consegue subir.

**Tipo:** float

### walkDirection

A velocidade e a direção em que o personagem anda, em coordenadas do mundo. Use isto em vez de applyMovement() para mover o personagem do jeito certo.

**Tipo:** Vector((x, y, z))

```python

import Range
from mathutils import Vector

obj = Range.logic.getCurrentController().owner  # tipo de física Character
character = Range.constraints.getCharacter(obj)
inputs = Range.logic.keyboard.inputs

# Uma distância por passo de física, não por segundo. Com 60 passos de lógica e 2 subpassos
# de física (o padrão de arquivos novos), 0.05 dá 6 unidades/s.
# O valor fica guardado; use zero para parar.
step = 0.05 if inputs[Range.events.WKEY].active else 0.0
character.walkDirection = obj.worldOrientation * Vector((0.0, step, 0.0))
```

### jump()

O personagem pula com base na sua velocidade de pulo.

```python

character = Range.constraints.getCharacter(obj)
if Range.logic.keyboard.inputs[Range.events.SPACEKEY].activated:
    character.jump()  # não faz nada depois que maxJumps se esgota
```

### jumpDirection

A direção em que o personagem pula.

**Tipo:** Vector((x, y, z))

### setVelocity(velocity, time, local=False)

Define a velocidade linear do personagem por um período.

Este método define a velocidade do personagem pelo centro de massa durante um período.

- **`velocity`**: Vetor de velocidade linear.
  - tipo: 3D Vector
- **`time`**: Período em que a velocidade linear é aplicada.
  - tipo: float
- **`local`**: * False: velocidade "global", ou seja, relativa à orientação do mundo. * True: velocidade "local", ou seja, relativa à orientação do objeto.
  - tipo: boolean

### smoothMovement

Suaviza o movimento causado pela direção de caminhada.

**Tipo:** float (0.0 to 1.0)

### posture

Postura atual (a forma de colisão em uso). Atribuir pede uma nova postura; ficar em pé espera até haver espaço acima do personagem (veja `canStand`).

**Tipo:** string, one of `'STAND'`, `'CROUCH'`, `'CRAWL'`, `'JUMP_TUCK'`

### canStand

True quando há espaço para ficar em pé a partir da postura atual.

**Tipo:** boolean (read-only)

### running

Modo corrida: enquanto True o personagem anda com o fator Run Speed do objeto.

**Tipo:** boolean

### reset()

Zera a velocidade e a direção de caminhada do personagem.

