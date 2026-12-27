---
title: "KX_Scene"
description: "Referência da classe Range.types.KX_Scene"
---

Classe base: [`EXP_PyObjectPlus`](../exp_pyobjectplus/)

:::tip[Veja também]
[`KX_GameObject`](../../types/kx_gameobject/), [`KX_Camera`](../../types/kx_camera/), [`KX_WorldInfo`](../../types/kx_worldinfo/), [`KX_2DFilterManager`](../../types/kx_2dfiltermanager/), [`Range.logic`](../../modulos/logic/)
:::



Uma cena ativa, que dá acesso a objetos, câmeras, luzes e atributos da cena.

O culling de atividade deveria desligar os logic bricks quando o dono deles fica longe demais da câmera ativa. Ele veio de um código antigo escondido no KX_Scene, e ninguém sabe ao certo o que faz.

```python

from Range import logic

# pega a cena
scene = logic.getCurrentScene()

# mostra todos os objetos da cena
for object in scene.objects:
   print(object.name)

# pega o objeto chamado 'Cube'
object = scene.objects["Cube"]

# pega o primeiro objeto da cena.
object = scene.objects[0]
```

```python

# Pega a profundidade de um objeto na visão da câmera.
from Range import logic

object = logic.getCurrentController().owner
cam = logic.getCurrentScene().active_camera

# A profundidade é negativa e diminui conforme se afasta da câmera
depth = object.position[0]*cam.world_to_camera[2][0] + object.position[1]*cam.world_to_camera[2][1] + object.position[2]*cam.world_to_camera[2][2] + cam.world_to_camera[2][3]
```

@bug: Por enquanto todos os atributos são somente leitura.

```python

# Adiciona uma bala na arma. Ela some depois de 120 frames.
import Range

scene = Range.logic.getCurrentScene()
gun = Range.logic.getCurrentController().owner

bullet = scene.addObject("Bullet", gun, 120)
bullet.worldLinearVelocity = gun.getAxisVect((0, 30, 0))
```

```python

# Troca para outra câmera.
import Range

scene = Range.logic.getCurrentScene()
scene.active_camera = scene.cameras["CameraBack"]
```

```python

# Pausa ou retoma outra cena, como a fase atrás de um menu de pausa.
import Range

level = Range.logic.getSceneList()["Level"]

if level.suspended:
    level.resume()
else:
    level.suspend()
```

```python

# Procura objetos pela propriedade e vai para a próxima fase.
import Range

scene = Range.logic.getCurrentScene()
coins = [obj for obj in scene.objects if "coin" in obj]

if not coins:
    scene.replace("Level2")
```

```python

# Roda uma função logo antes de cada frame ser desenhado.
import Range

def before_draw():
    print("Drawing")

scene = Range.logic.getCurrentScene()
scene.pre_draw.append(before_draw)
```

### name

O nome da cena (somente leitura).

**Tipo:** string

### objects

Lista dos objetos da cena (somente leitura).

**Tipo:** `EXP_ListValue` of `KX_GameObject`

### objectsInactive

Lista dos objetos nas camadas de fundo, usados pelo atuador Add Object (somente leitura).

**Tipo:** `EXP_ListValue` of `KX_GameObject`

### lights

Lista das luzes da cena (somente leitura).

**Tipo:** `EXP_ListValue` of `KX_LightObject`

### cameras

Lista das câmeras da cena (somente leitura).

**Tipo:** `EXP_ListValue` of `KX_Camera`

### texts

Lista dos textos da cena (somente leitura).

**Tipo:** `EXP_ListValue` of `KX_FontObject`

### active_camera

A câmera ativa atual.

**Tipo:** `KX_Camera`

:::note
Pode ser definida direto pelo Python, sem precisar do `KX_SceneActuator`.
:::

### overrideCullingCamera

Câmera usada no lugar da padrão para o culling da cena. Se for None, o culling usa a câmera que está renderizando.

**Tipo:** `KX_Camera` or None

### world

O mundo ativo atual (somente leitura).

**Tipo:** `KX_WorldInfo`

### filterManager

O gerenciador de filtros 2D da cena (somente leitura).

**Tipo:** `KX_2DFilterManager`

### unconvertedObjects

Nomes dos objetos desta cena que ficaram de fora no carregamento pela flag Convert e ainda podem ser criados com `convertObject` (somente leitura).

**Tipo:** list of strings

### speakers

Lista dos speakers da cena (somente leitura).

**Tipo:** `EXP_ListValue` of speaker objects

### takes

Nomes das gravações do Rec Play feitas nesta cena (somente leitura). Veja `play_take`.

**Tipo:** list of strings

### worldSun

A luz que age como o sol do World, ou None quando não há (somente leitura).

**Tipo:** `KX_LightObject` or None

### visible

Quando False a cena não é desenhada. Ela continua rodando a lógica, a menos que também esteja suspensa.

**Tipo:** boolean

### thread_logic_1

Lista de callables executados a cada quadro de lógica, depois da atualização da lógica e enquanto a cena não está suspensa. Os callbacks não recebem argumento.

**Tipo:** list

### suspended

True se a cena estiver suspensa (somente leitura).

**Tipo:** boolean

### activityCulling

True se a cena permite o culling de atividade dos objetos.

**Tipo:** boolean

### dbvt_culling

True quando a árvore de volumes dinâmica (DBVT) está ligada (somente leitura).

**Tipo:** boolean

### pre_draw

Lista de funções chamadas antes da etapa de render. Elas podem receber como argumento a câmera que está renderizando.

**Tipo:** list

### post_draw

Lista de funções chamadas depois da etapa de render.

**Tipo:** list

### pre_draw_setup

Lista de funções chamadas antes da preparação do desenho, ou seja, antes de calcular as matrizes de visão e projeção. Elas podem receber como argumento a câmera que está renderizando; essa câmera pode ser temporária no render estéreo.

**Tipo:** list

### onRemove

Lista de funções chamadas quando a cena é destruída.

```python

@scene.onRemove.append
def callback(scene):
      print('exiting %s...' % scene.name)
```

**Tipo:** list

### gravity

A gravidade da cena nos eixos x, y e z do mundo.

**Tipo:** Vector((gx, gy, gz))

### maxDebris

Quantos fragmentos de objetos quebrados ficam vivos na cena; acima disso, os mais antigos são removidos. Começa com o valor de Scene > Game Physics > Max Debris. 0 significa sem limite. Diminuir o valor remove os pedaços excedentes na hora.

**Tipo:** integer in [0, 100000]

### explode(position, radius=5.0, force=20.0, upBias=0.3, occlusion=True, mask=0xFFFF, ignore=None)

Impulso radial nos objetos dinâmicos em volta de position, que cai a zero em radius (`force * (1 - distance / radius)`). Objetos destrutíveis atingidos acima do seu `KX_GameObject.breakImpulse` quebram e os pedaços são empurrados, dividindo o impulso pela massa. Objetos explosivos atingidos acima do seu Impact Impulse (com Chain Reaction ligado) detonam no frame seguinte.

- **`position`**: O centro da explosão.
  - tipo: 3D Vector
- **`radius`**: A distância que a explosão alcança.
  - tipo: float
- **`force`**: O impulso no centro.
  - tipo: float
- **`upBias`**: Quanto o empurrão é inclinado para cima; 0.0 empurra reto para longe do centro.
  - tipo: float
- **`occlusion`**: Se True, a geometria estática entre o centro e um objeto o protege.
  - tipo: boolean
- **`mask`**: Os grupos de colisão atingidos.
  - tipo: bitfield
- **`ignore`**: Um objeto ou uma lista de objetos que ficam de fora.
  - tipo: `KX_GameObject` or list

**Retorna:** Os objetos atingidos (sem contar os pedaços novos).

**Tipo do retorno:** list of `KX_GameObject`

### addObject(object, reference, time=0.0)

Adiciona um objeto à cena, como o atuador Add Object faria.

- **`object`**: O objeto a adicionar (ou o nome dele).
  - tipo: `KX_GameObject` or string
- **`reference`**: O objeto (ou o nome dele) de onde copiar posição, orientação e escala (opcional). Se o objeto adicionado for uma luz e não houver referência, a camada da luz será a camada ativa da cena do Blender.
  - tipo: `KX_GameObject` or string
- **`time`**: O tempo de vida do objeto adicionado, em frames (considera um frame como 1/50 de segundo). 0.0 significa que o objeto dura para sempre (opcional).
  - tipo: float

**Retorna:** O objeto recém-adicionado.

**Tipo do retorno:** `KX_GameObject`

```python

import Range

cont = Range.logic.getCurrentController()
scene = Range.logic.getCurrentScene()

# "Bullet" é um objeto numa camada escondida (inativa). A cópia aparece na
# posição e orientação do dono e é removida depois de 100 / 50 = 2 segundos.
bullet = scene.addObject("Bullet", cont.owner, 100)
bullet.setLinearVelocity((0.0, 20.0, 0.0), True)  # "Bullet" é um objeto dinâmico
```

### end()

Remove a cena do jogo.

### restart()

Reinicia a cena.

### replace(scene)

Troca esta cena por outra.

- **`scene`**: O nome da cena que vai substituir esta.
  - tipo: string

**Retorna:** True se a cena existe e foi agendada para entrar, False caso contrário.

**Tipo do retorno:** boolean

### suspend()

Suspende esta cena.

### resume()

Retoma esta cena.

### get(key, default=None)

Devolve o valor da chave, ou o valor padrão se a chave não existir.

**Retorna:** O valor da chave ou o padrão.

### drawObstacleSimulation()

Desenha a visualização de depuração da simulação de obstáculos.

### convertObject(name, children=True)

Converte um objeto desta cena que ficou de fora no carregamento pela flag Convert, e seus filhos não convertidos. O objeto vai para `objects` quando está numa camada ativa; senão vai para `objectsInactive` (pronto para `addObject`). Um objeto já convertido é devolvido como está.

- **`name`**: nome do objeto, veja `unconvertedObjects`
  - tipo: string
- **`children`**: converte também os filhos não convertidos
  - tipo: boolean

**Tipo do retorno:** `KX_GameObject`

**Erro:** quando o objeto não pode ser convertido

### setQualityPreset(name)

Define o preset global de qualidade. Passos e amostras (SSAO, SSGI, SSR, Light Scattering, nuvens, Volumetric Fog) mudam agora; resoluções, sombras, DOF e céu valem no próximo `restart` ou carregamento.

- **`name`**: um entre 'CUSTOM', 'VERY_LOW', 'LOW', 'MEDIUM', 'HIGH', 'ULTRA' ou 'AUTO'
  - tipo: string

**Erro:** quando o nome não é um preset

### getQualityPreset()

Devolve o nome do preset global de qualidade ('CUSTOM', 'VERY_LOW', ..., 'AUTO').

**Tipo do retorno:** string

### play_take(name)

Toca uma gravação do Rec Play em todos os seus atores.

- **`name`**: nome da gravação, veja `takes`
  - tipo: string

**Retorna:** True quando a gravação existe

**Tipo do retorno:** boolean

### play_cutscene(sequence=0)

Inicia a sequência nativa de Cutscene convertida.

- **`sequence`**: índice da sequência
  - tipo: integer

**Retorna:** True em caso de sucesso

**Tipo do retorno:** boolean

**Erro:** quando a cena não tem Cutscene convertida, ou o índice da sequência está fora da faixa

### stop_cutscene()

Para a Cutscene nativa e remove os objetos que ela criou.

**Erro:** quando a cena não tem Cutscene convertida

### skip_cutscene()

Pula para o fim da Cutscene em execução: diálogos, esperas, caminhos de câmera e fades são descartados, os outros eventos restantes rodam (restaurar câmera, destravar, trocar de cena). Tab ou o botão Start do gamepad fazem o mesmo, a menos que `range.logic.globalDict['cutscene_skip']` seja False.

**Retorna:** False quando nada estava tocando

**Tipo do retorno:** boolean

**Erro:** quando a cena não tem Cutscene convertida

### restart_cutscene()

Reinicia a Cutscene nativa ativa e remove os objetos que ela criou.

**Erro:** quando a cena não tem Cutscene convertida ativa

### release_cutscene_trigger(name)

Libera um evento Cutscene Wait Trigger que está esperando por `name`. Se a Cutscene ainda não espera por ele, o gatilho é guardado e satisfaz o próximo Wait Trigger com o mesmo nome. Uma mensagem cujo assunto é `name` faz o mesmo.

- **`name`**: nome do gatilho
  - tipo: string

**Retorna:** True se a Cutscene estava esperando por ele agora

**Tipo do retorno:** boolean

**Erro:** quando a cena não tem Cutscene convertida

## Sem documentação da Range

Estes itens existem na engine mas não estavam na documentação da Range. Os marcados **novo na Anastacio** foram adicionados pela Anastacio Engine.

### shadowWarmup

<span class="ae-badge novo">novo na Anastacio</span> <small>atributo</small>

