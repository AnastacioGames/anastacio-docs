---
title: "KX_ParticleSystem"
description: "Referência da classe Range.types.KX_ParticleSystem"
---

Classe base: [`EXP_PyObjectPlus`](../exp_pyobjectplus/)

:::tip[Veja também]
[`KX_GameObject`](../../types/kx_gameobject/), [`KX_Scene`](../../types/kx_scene/)
:::



Emissor de partículas de GPU de um objeto. Obtenha em `KX_GameObject.particles` (ou `KX_GameObject.particlesMix`). Ele segue o objeto: quando o objeto é liberado, ler ou escrever qualquer atributo gera `SystemError`.

```python
# Muda o fogo do objeto com o jogo rodando.
import Range

own = Range.logic.getCurrentController().owner
particles = own.particles

if particles is not None:
    particles.particleCount = 200
    particles.lifetime = 1.5
    particles.blendMode = "ADDITIVE"
```

```python
# Uma explosão só.
import Range

particles = Range.logic.getCurrentController().owner.particles

particles.emissionMode = "BURST"
particles.burst()
```

```python
# Para de emitir.
import Range

particles = Range.logic.getCurrentController().owner.particles
particles.enabled = False
```

### burst()

Faz nascer todo o conjunto de partículas de uma vez no próximo quadro. Só tem efeito em emissores no modo burst (`emissionMode` `'BURST'`).

### enabled

Liga ou desliga a simulação e o desenho, independente da visibilidade do objeto dono.

**Tipo:** boolean

### particleCount

Tamanho do conjunto de partículas. Deve ser um inteiro positivo; definir redimensiona o conjunto (`RuntimeError` se falhar).

**Tipo:** integer

### lifetime

Vida de cada partícula, em segundos.

**Tipo:** float

### gravity

Aceleração aplicada às partículas.

**Tipo:** `mathutils.Vector` (3 values)

### drag

Velocidade perdida por segundo (a velocidade é multiplicada por `exp(-drag * dt)`).

**Tipo:** float

### velocity

Velocidade base de uma nova partícula.

**Tipo:** `mathutils.Vector` (3 values)

### velocityRandomness

Variação aleatória em torno de `velocity`. Usada quando `emissionAngle` é 180 ou mais.

**Tipo:** float

### emitterPosition

Deslocamento do ponto de emissão em relação ao objeto dono, no espaço local (não escorrega quando o objeto se move).

**Tipo:** `mathutils.Vector` (3 values)

### emitterRadius

Raio da área de emissão.

**Tipo:** float

### emissionDirection

Eixo do cone de emissão.

**Tipo:** `mathutils.Vector` (3 values)

### emissionAngle

Meio-ângulo do cone de emissão, em graus. 180 ou mais (padrão) mantém a emissão simples em torno de `velocity`.

**Tipo:** float

### emissionMode

`'CONTINUOUS'` ou `'BURST'`. Mesma chave que `burstMode`.

**Tipo:** string

### burstMode

True para emissão em burst: o conjunto começa morto e nasce todo de uma vez depois de `burst`.

**Tipo:** boolean

### burstInterval

Segundos entre bursts automáticos. 0 ou menos significa que só `burst` faz um burst.

**Tipo:** float

### size

Tamanho dos billboards no nascimento.

**Tipo:** float

### endSize

Tamanho no fim da vida. Igual a `size` até um script mudar, então não há gradiente por padrão.

**Tipo:** float

### color

Cor (RGBA) no nascimento.

**Tipo:** `mathutils.Vector` (4 values)

### endColor

Cor no fim da vida. Igual a `color` até um script mudar.

**Tipo:** `mathutils.Vector` (4 values)

### texture

Caminho do arquivo da textura do sprite. String vazia limpa (máscara redonda procedural). Definir carrega a imagem (`ValueError` se não puder ser carregada).

**Tipo:** string

### flipbook

Sprite sheet como `(columns, rows, cycles, random_start)`. Definir aceita `(columns, rows)` ou a tupla completa. `(1, 1, ...)` é uma textura simples.

**Tipo:** tuple (int, int, float, bool)

### fragmentShaderPath

Caminho de um arquivo `.glsl` com o corpo do fragment shader, substituindo o visual padrão. String vazia restaura o padrão. O arquivo é recarregado quando muda no disco. Um arquivo que não compila gera `ValueError`.

**Tipo:** string

### blendMode

`'ALPHA'` ou `'ADDITIVE'`.

**Tipo:** string

### billboardMode

`'CAMERA_FACING'`, `'VERTICAL'` ou `'HORIZONTAL'`.

**Tipo:** string

### useBackfaceCulling

Esconde os quads vistos por trás (útil com billboards `'VERTICAL'` e `'HORIZONTAL'`).

**Tipo:** boolean

### useObjectRotation

Gravidade, velocidade, direção de emissão, deslocamento do emissor e o eixo do vórtice seguem a rotação do objeto dono.

**Tipo:** boolean

### collisionMode

0 - nenhuma, 1 - plano do chão, 2 - espaço de tela. Qualquer outro valor gera `ValueError`.

**Tipo:** integer

### collisionHeight

Altura do plano do chão usado por `collisionMode` 1.

**Tipo:** float

### collisionBounce

Quique das partículas quando colidem.

**Tipo:** float

### collisionFriction

Atrito das partículas quando colidem.

**Tipo:** float

### useVortex

Gira as partículas em torno do eixo Z do emissor, como um funil.

**Tipo:** boolean

### vortexHeight

Altura do funil do vórtice.

**Tipo:** float

### vortexRadiusTop

Raio do funil em `vortexHeight`.

**Tipo:** float

### vortexRotationSpeed

Voltas por segundo em torno do eixo.

**Tipo:** float

### useDebugUi

Mostra este emissor na janela de debug de partículas.

**Tipo:** boolean

### debugUI

Se "Live Debug UI" estava marcado no emissor quando a cena foi convertida (somente leitura).

**Tipo:** boolean

