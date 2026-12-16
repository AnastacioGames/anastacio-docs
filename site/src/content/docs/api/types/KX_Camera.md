---
title: "KX_Camera"
description: "Referência da classe Range.types.KX_Camera"
---

Classe base: [`KX_GameObject`](../kx_gameobject/)

:::tip[Veja também]
[`KX_Scene`](../../types/kx_scene/), [`KX_2DFilterManager`](../../types/kx_2dfiltermanager/), [`KX_GameObject`](../../types/kx_gameobject/), [`Range.render`](../../modulos/render/)
:::



Um objeto de câmera.

```python

# Pega o objeto que está embaixo do mouse.
import Range

scene = Range.logic.getCurrentScene()
x, y = Range.logic.mouse.position

hit = scene.active_camera.getScreenRay(x, y, 100.0)

if hit is not None:
    print(hit.name)
```

```python

# Confere se um objeto está dentro da visão da câmera.
import Range

scene = Range.logic.getCurrentScene()
cam = scene.active_camera
enemy = scene.objects["Enemy"]

if cam.sphereInsideFrustum(enemy.worldPosition, 1.0) != cam.OUTSIDE:
    print("Enemy on screen")
```

```python

# Treme a câmera por meio segundo, como em uma explosão.
import Range

cam = Range.logic.getCurrentScene().active_camera
cam.shake(0.8, 0.5)
```

```python

# Aproxima a imagem fechando o campo de visão.
import Range

cam = Range.logic.getCurrentScene().active_camera
cam.fov = 30.0
```

```python

# Tela dividida: esta câmera fica com a metade esquerda da janela.
import Range

cam = Range.logic.getCurrentController().owner
width = Range.render.getWindowWidth()
height = Range.render.getWindowHeight()

cam.useViewport = True
cam.setViewport(0, 0, width // 2, height)
```

### INSIDE

Veja `sphereInsideFrustum` e `boxInsideFrustum`

### INTERSECT

Veja `sphereInsideFrustum` e `boxInsideFrustum`

### OUTSIDE

Veja `sphereInsideFrustum` e `boxInsideFrustum`

### lens

O valor da lente da câmera.

**Tipo:** float

### lodDistanceFactor

Fator que multiplica a distância até a câmera para ajustar os níveis de detalhe. Um valor < 1.0 faz a distância usada para calcular os níveis de detalhe diminuir.

**Tipo:** float

### focusMode

Onde a câmera foca: 0 Manual, 1 Object, 2 Property, 3 Auto (o objeto sob o ponto de mira, achado por um raio de física). Limitado a 0..3. Padrão 0.

**Tipo:** int

### focusObject

Alvo do modo de foco Object (o mesmo objeto do `dof_object` da câmera).

**Tipo:** `KX_GameObject` or None

### focusProperty

Nome da propriedade de jogo usada pelo modo de foco Property: o objeto mais próximo cuja propriedade é verdadeira (um bool true ou um número diferente de 0) é o alvo. No máximo 63 caracteres.

**Tipo:** string

### focusTarget

O objeto que está em foco neste quadro, ou None.

**Tipo:** `KX_GameObject` or None (read only)

### focusPosition

Posição no mundo do ponto de foco.

**Tipo:** `mathutils.Vector` (read only)

### focusDistance

Distância de foco suavizada em metros, medida ao longo do eixo da câmera.

**Tipo:** float (read only)

### focusScreenPosition

Ponto de foco na tela, 0..1 com Y a partir do topo (como `getScreenPosition`).

**Tipo:** `mathutils.Vector` (read only)

### focusValid

True quando há um alvo ou ponto de foco real, False quando a câmera volta para `focusManualDistance`.

**Tipo:** bool (read only)

### focusManualDistance

Distância de foco em metros usada pelo modo Manual e como reserva quando não há alvo. Mínimo 0. Começa com a Focus Distance da própria câmera.

**Tipo:** float

### focusRange

Profundidade em metros que fica nítida em volta do ponto de foco. Mínimo 0, padrão 2.

**Tipo:** float

### focusSmooth

Segundos que a distância de foco leva para chegar a um novo valor. Faixa 0..10, padrão 0.2.

**Tipo:** float

### trackMode

Rastreamento da câmera: 0 Off, 1 Look At (a câmera só gira em direção ao alvo, suavizado), 2 Drone (Look At mais flutuação e inclinação nas curvas). Precisa do modo de foco Object ou Property. Limitado a 0..2, padrão 0.

**Tipo:** int

### trackSpeed

Segundos (constante de tempo) que a rotação leva para seguir o alvo; a mesma velocidade em qualquer taxa de quadros. Faixa 0..10, padrão 0.25.

**Tipo:** float

### trackLimit

Ângulo máximo em radianos a partir da orientação própria da câmera. 0 significa sem limite. Faixa 0..3.1416.

**Tipo:** float

### trackDeadzone

Fração da tela em volta do centro dentro da qual a câmera não gira. Faixa 0..0.5, padrão 0.

**Tipo:** float

### trackScreenOffset

Onde o alvo fica na tela, sendo (0, 0) o centro; um Y negativo põe o alvo mais baixo. Cada valor em -0.5..0.5.

**Tipo:** list of 2 floats

### droneAmplitude

Intensidade do movimento de flutuação no modo Drone. Faixa 0..20, padrão 1.

**Tipo:** float

### droneFrequency

Frequência do movimento de flutuação no modo Drone. Faixa 0..20, padrão 1.

**Tipo:** float

### trackBank

Quanto a câmera inclina nas curvas no modo Drone. Faixa 0..5, padrão 0.3.

**Tipo:** float

### trackOrientation

A orientação que é desenhada: a orientação base mais o rastreamento mais o roll do tremor. `worldOrientation` não é alterada pelo rastreamento.

**Tipo:** `mathutils.Matrix` (read only)

### gazeDirection

Direção no mundo para onde a câmera olha, incluindo head tracking e rastreamento. Use com raios no estilo `getScreenRay` para mirar com o olhar.

**Tipo:** `mathutils.Vector` (read only)

### useDof

Liga o efeito Depth of Field (bokeh).

**Tipo:** bool

### useSpeedBlur

Liga o Speed Blur radial, que cresce com a velocidade da câmera.

**Tipo:** bool

### useDirectionalBlur

Liga o desfoque na direção em que a câmera gira.

**Tipo:** bool

### useBlurProtect

Mantém a faixa de foco (por exemplo o carro) fora do Speed Blur e do Directional Blur.

**Tipo:** bool

### useCatEye

Transforma o disco do bokeh em formato de olho de gato perto das bordas da tela (precisa de `useDof`).

**Tipo:** bool

### useChromatic

Liga a aberração cromática (franjas de cor nas bordas).

**Tipo:** bool

### useChromaticSpeed

Faz a aberração cromática crescer com a velocidade da câmera.

**Tipo:** bool

### useVignette

Liga a vinheta (cantos escuros) e a distorção olho de peixe.

**Tipo:** bool

### useShakeRoll

Faz o tremor também inclinar (roll) um pouco a câmera.

**Tipo:** bool

### useTrackUpLock

Keep Horizon: o rastreamento não inclina a câmera.

**Tipo:** bool

### dofQuality

Qualidade do Depth of Field: 0 Low (2 anéis), 1 Medium (3 anéis), 2 High (5 anéis). Limitado a 0..2, padrão 1.

**Tipo:** int

### dofBlur

Raio máximo do desfoque do Depth of Field em pixels. Faixa 0..32, padrão 6.

**Tipo:** float

### speedBlurStrength

Intensidade do Speed Blur. Faixa 0..2, padrão 0.5.

**Tipo:** float

### speedBlurMaxSpeed

Velocidade da câmera em m/s em que o Speed Blur chega à força total. Faixa 0.1..1000, padrão 40.

**Tipo:** float

### speedOverride

Um valor de 0 ou mais substitui `cameraSpeed` no Speed Blur e na aberração cromática; -1 volta à velocidade automática.

**Tipo:** float

### cameraSpeed

Velocidade em m/s da câmera desenhada, suavizada.

**Tipo:** float (read only)

### directionalBlurStrength

Intensidade do Directional Blur. Faixa 0..2, padrão 0.5.

**Tipo:** float

### directionalBlurMax

Comprimento máximo do Directional Blur. Faixa 0..0.2, padrão 0.05.

**Tipo:** float

### catEyeStrength

Intensidade do bokeh de olho de gato. Faixa 0..1, padrão 0.5.

**Tipo:** float

### chromaticStrength

Intensidade da aberração cromática. Faixa 0..5, padrão 0.5.

**Tipo:** float

### vignetteStrength

Intensidade da vinheta. Faixa 0..1, padrão 0.4.

**Tipo:** float

### vignetteRadius

Raio da vinheta. Faixa 0..2, padrão 0.75.

**Tipo:** float

### fisheyeStrength

Distorção olho de peixe: positivo é barril, negativo é almofada. Faixa -1..1, padrão 0.

**Tipo:** float

### shakeAmplitude

Deslocamento do tremor: o deslocamento da lente é trauma ao quadrado vezes esta amplitude. Faixa 0..0.5, padrão 0.02.

**Tipo:** float

### shakeFrequency

Frequência do ruído do tremor. Faixa 0..60, padrão 15.

**Tipo:** float

### shakeDecay

Trauma perdido por segundo quando `shake` foi chamado sem duração. Faixa 0..20, padrão 1.5.

**Tipo:** float

### shakeTrauma

Trauma atual do tremor, 0..1. Soma com o terremoto do World.

**Tipo:** float (read only)

### fov

O campo de visão da câmera.

**Tipo:** float

### ortho_scale

A escala da visão da câmera no modo ortográfico.

**Tipo:** float

### near

A distância de corte próxima (near clip) da câmera.

**Tipo:** float

### far

A distância de corte distante (far clip) da câmera.

**Tipo:** float

### shift_x

O deslocamento horizontal da câmera.

**Tipo:** float

### shift_y

O deslocamento vertical da câmera.

**Tipo:** float

### perspective

True se a câmera usa projeção em perspectiva; False para projeção ortográfica.

**Tipo:** boolean

### frustum_culling

True se a câmera faz frustum culling.

**Tipo:** boolean

### activityCulling

True se esta câmera é usada para calcular a distância dos objetos no culling de atividade.

**Tipo:** boolean

### projection_matrix

A matriz de projeção 4x4 da câmera.

:::note
Antes do primeiro frame renderizado, é a matriz identidade (vale para qualquer Python rodado no frame 1).
:::

**Tipo:** 4x4 Matrix [[float]]

### projectionMatrixLeft

A matriz de projeção 4x4 do olho esquerdo.

:::note
Antes do primeiro frame renderizado, é a matriz identidade (vale para qualquer Python rodado no frame 1).
:::

**Tipo:** 4x4 Matrix [[float]]

### projectionMatrixRight

A matriz de projeção 4x4 do olho direito.

:::note
Antes do primeiro frame renderizado, é a matriz identidade (vale para qualquer Python rodado no frame 1).
:::

**Tipo:** 4x4 Matrix [[float]]

### modelview_matrix

A matriz model view 4x4 da câmera (somente leitura).

**Tipo:** 4x4 Matrix [[float]]

:::note
Esta matriz é recalculada a cada frame a partir da posição e da orientação da câmera. Antes do primeiro frame renderizado, é a matriz identidade (vale para qualquer Python rodado no frame 1).
:::

### camera_to_world

A transformação da câmera para o mundo (somente leitura).

**Tipo:** 4x4 Matrix [[float]]

:::note
Esta matriz é recalculada a cada frame a partir da posição e da orientação da câmera.
:::

### world_to_camera

A transformação do mundo para a câmera (somente leitura).

**Tipo:** 4x4 Matrix [[float]]

:::note
Recalculada a cada frame a partir da posição e da orientação da câmera.
:::

:::note
É a inversa de camera_to_world.
:::

### useViewport

True quando a câmera é usada como viewport; defina True para ligar uma viewport para esta câmera.

**Tipo:** boolean

### viewport

Retângulo da viewport usado no último render desta câmera, em pixels (somente leitura). Proporções definidas no editor já vêm convertidas para a janela.

**Tipo:** list [left, bottom, right, top]

### sphereInsideFrustum(centre, radius)

Testa a esfera dada contra o frustum da visão.

- **`centre`**: O centro da esfera (em coordenadas do mundo).
  - tipo: list [x, y, z]
- **`radius`**: O raio da esfera
  - tipo: float

**Retorna:** `INSIDE`, `OUTSIDE` ou `INTERSECT`

**Tipo do retorno:** integer

:::note
Logo que a câmera é iniciada, o resultado é inválido, porque a matriz de projeção ainda não foi definida.
:::

```python

from Range import logic
cont = logic.getCurrentController()
cam = cont.owner

# Uma esfera de raio 4.0 em [x, y, z] = [1.0, 1.0, 1.0]
if (cam.sphereInsideFrustum([1.0, 1.0, 1.0], 4) != cam.OUTSIDE):
    # A esfera está dentro do frustum!
    # Faça algo útil!
else:
    # A esfera está fora do frustum
```

### boxInsideFrustum(box)

Testa a caixa dada contra o frustum da visão.

- **`box`**: Oito (8) pontos dos cantos da caixa (em coordenadas do mundo), ou um `KX_GameObject` para testar a caixa delimitadora dele no mundo.
  - tipo: list of lists or `KX_GameObject`

**Retorna:** `INSIDE`, `OUTSIDE` ou `INTERSECT`

:::note
Logo que a câmera é iniciada, o resultado é inválido, porque a matriz de projeção ainda não foi definida.
:::

```python

from Range import logic
cont = logic.getCurrentController()
cam = cont.owner

# Caixa a testar...
box = []
box.append([-1.0, -1.0, -1.0])
box.append([-1.0, -1.0,  1.0])
box.append([-1.0,  1.0, -1.0])
box.append([-1.0,  1.0,  1.0])
box.append([ 1.0, -1.0, -1.0])
box.append([ 1.0, -1.0,  1.0])
box.append([ 1.0,  1.0, -1.0])
box.append([ 1.0,  1.0,  1.0])

if (cam.boxInsideFrustum(box) != cam.OUTSIDE):
  # A caixa está dentro ou cruza o frustum!
  # Faça algo útil!
else:
  # A caixa está fora do frustum!
```

Para testar um objeto do jogo, passe o próprio objeto. É o mesmo que passar os cantos dele no mundo, vindos de `getBoundBoxCorners`:

```python

if cam.boxInsideFrustum(obj) != cam.OUTSIDE:
    print(obj.name, "is visible (at least partly)")

# mesmo resultado:
cam.boxInsideFrustum(obj.getBoundBoxCorners('WORLD'))
```

### pointInsideFrustum(point)

Testa o ponto dado contra o frustum da visão.

- **`point`**: O ponto a testar (em coordenadas do mundo).
  - tipo: 3D Vector

**Retorna:** True se o ponto está dentro do frustum de visão desta câmera.

**Tipo do retorno:** boolean

:::note
Logo que a câmera é iniciada, o resultado é inválido, porque a matriz de projeção ainda não foi definida.
:::

```python

from Range import logic
cont = logic.getCurrentController()
cam = cont.owner

# Testa o ponto [0.0, 0.0, 0.0]
if (cam.pointInsideFrustum([0.0, 0.0, 0.0])):
  # O ponto está dentro do frustum!
  # Faça algo útil!
else:
  # A caixa está fora do frustum!
```

### getCameraToWorld()

Devolve a transformação da câmera para o mundo.

**Retorna:** A matriz de transformação da câmera para o mundo.

**Tipo do retorno:** matrix (4x4 list)

### getWorldToCamera()

Devolve a transformação do mundo para a câmera.

Devolve a inversa de getCameraToWorld().

**Retorna:** A matriz de transformação do mundo para a câmera.

**Tipo do retorno:** matrix (4x4 list)

### setOnTop()

Coloca a viewport desta câmera por cima de todas as outras.

### setViewport(left, bottom, right, top)

Define a região desta viewport na tela, em pixels.

Use `Range.render.getWindowHeight` e `Range.render.getWindowWidth` para calcular valores relativos à tela inteira.

- **`left`**: Coordenada da esquerda desta viewport, em pixels
  - tipo: integer
- **`bottom`**: Coordenada de baixo desta viewport, em pixels
  - tipo: integer
- **`right`**: Coordenada da direita desta viewport, em pixels
  - tipo: integer
- **`top`**: Coordenada de cima desta viewport, em pixels
  - tipo: integer

### getScreenPosition(object)

Pega a posição de um objeto projetada na tela.

```python

# Para um objeto no meio da tela, coord = [0.5, 0.5]
coord = camera.getScreenPosition(object)
```

- **`object`**: Nome do objeto ou lista [x, y, z]
  - tipo: `KX_GameObject` or 3D Vector

**Retorna:** A posição do objeto em coordenadas de tela.

**Tipo do retorno:** list [x, y]

### getScreenVect(x, y)

Pega o vetor que sai da posição da câmera na direção da coordenada de tela.

- **`x`**: Eixo X
  - tipo: float
- **`y`**: Eixo Y
  - tipo: float

**Tipo do retorno:** 3D Vector

**Retorna:** O vetor a partir da coordenada de tela.

```python

# Pega o vetor da direção da frente da câmera:
m_vect = camera.getScreenVect(0.5, 0.5)
```

### getScreenRay(x, y, dist, property="", xray=False, mask=0xFFFF)

Olha na direção de uma coordenada de tela (x, y) e acha o primeiro objeto atingido dentro de dist que tenha a propriedade prop. O raio funciona como KX_GameObject->rayCastTo.

- **`x`**: Eixo X
  - tipo: float
- **`y`**: Eixo Y
  - tipo: float
- **`dist`**: Distância máxima (pode ser negativa, para olhar para trás); 0 ou omitido detecta até o alvo
  - tipo: float
- **`property`**: Nome da propriedade que o objeto precisa ter; se omitido, detecta qualquer objeto
  - tipo: string
- **`xray`**: O raio atravessa os objetos que não têm a propriedade, como a opção X-Ray do sensor Mouse
  - tipo: boolean
- **`mask`**: Máscara de colisão; o raio só atinge objetos destes grupos de colisão
  - tipo: bitfield

**Tipo do retorno:** `KX_GameObject`

**Retorna:** O primeiro objeto atingido, ou None se não atingir nada ou se o objeto não tiver a propriedade

```python

# Pega um objeto com a propriedade "wall" na frente da câmera, a até 100 de distância:
target = camera.getScreenRay(0.5, 0.5, 100, "wall")
```

### shake(trauma, duration=0.0)

Adiciona tremor de câmera, somado ao terremoto do World. Com duração, o tremor some nesse tempo; sem duração, diminui a `shakeDecay` por segundo.

- **`trauma`**: quantidade de tremor a adicionar, 0..1
  - tipo: float
- **`duration`**: segundos até o tremor acabar, 0 para usar `shakeDecay`
  - tipo: float

