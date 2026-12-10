---
title: Game Library (objetos para o jogo todo)
description: Carregar uma vez, na abertura do jogo, os objetos usados em várias cenas e criá-los com Add Object em qualquer cena, mesmo depois de trocar de cena.
---

A **Game Library** é uma cena oculta que a engine cria quando o jogo começa. Os objetos que você coloca nela são convertidos uma vez, na abertura, e ficam lá o jogo todo como **moldes** (inativos, sem aparecer). O atuador **Add Object** e `scene.addObject()` de **qualquer** cena acham esses moldes e criam cópias deles, sem converter de novo.

Use para o que aparece em várias cenas: pilotos, carros, inimigos, tiros, itens.

## Por que usar

Sem a biblioteca, Add Object só acha o molde numa camada inativa da cena atual ou de outra cena que esteja rodando. Com várias fases, isso obriga a repetir os mesmos objetos em toda cena, ou a usar External Files (LibLoad). Compare:

| | External Files | Game Library |
|---|---|---|
| Quando converte | No primeiro Add Object, dentro da cena atual (o jogo pode engasgar nessa hora) | Uma vez, na abertura do jogo |
| Troca de cena (`scene.replace`) | O que foi carregado se perde com a cena | Continua carregado |
| Onde Add Object acha | Só na cena que carregou | Em qualquer cena |

Ao procurar o molde pelo nome, a engine olha nesta ordem: **a cena atual**, depois **a Game Library**, depois **as outras cenas rodando**. Assim, um molde com o mesmo nome na cena atual tem prioridade.

## Como colocar objetos na biblioteca

Na **3D View**, selecione os objetos e use **Ctrl+L > Objects to Game Library**.

Também dá para fazer pelo **Load Mode** do objeto, que agora tem quatro opções: **With Scene**, **On Demand**, **Editor Only** e **Game Library**. A linha com as quatro aparece no atuador **Add Object**, logo abaixo do objeto escolhido. Veja os três primeiros modos no guia [Carregamento rápido](../load-mode/).

Os **filhos** seguem o pai: marque só o objeto raiz. Instâncias de grupo (dupligroup) também funcionam; os membros do grupo precisam estar numa camada do grupo.

<!-- PRINT: Ctrl+L com Objects to Game Library -->

### Pelo Outliner

No Outliner, no modo **All Scenes**, a seção **Game Library** fica abaixo de **External Files** e mostra tudo o que o jogo carrega na abertura. O ícone é um pente de memória RAM.

- **+** na linha da seção: escolhe um arquivo `.range` externo e manda direto para a biblioteca.
- **RAM** ao lado de um arquivo em **External Files**: move esse arquivo para a Game Library.
- **X** num item da seção: tira da biblioteca.

<!-- PRINT: Outliner com a seção Game Library -->

### Uma cena inteira

Clique no botão **RAM** na linha da cena, em **Scenes**. Todos os objetos dela viram moldes da biblioteca, com duas exceções:

- câmeras ficam de fora;
- um objeto que também está ligado a uma cena normal fica com a cena normal.

É um jeito prático de montar uma cena só de "estoque" (por exemplo, `Pilotos` ou `Inimigos`) e deixá-la fora do jogo.

:::caution[Não marque a cena inicial]
Se a cena em que o jogo começa for para a Game Library, os objetos dela viram moldes e ela começa vazia.
:::

## Criar as cópias no jogo

Com Logic Bricks, nada muda: o atuador **Add Object** com o objeto da biblioteca funciona em qualquer cena.

Por script, use o nome do molde:

```python
import Range

cena = Range.logic.getCurrentScene()
carro = cena.addObject("Carro_Azul", cena.objects["Largada"])
```

Isso funciona na cena da fase 1, da fase 2 ou de um menu, e continua funcionando depois de `cena.replace("Fase2")`.

`convertObject()` e `Range.logic.setObjectConvert()` recusam objetos da Game Library: eles já estão carregados.

## Pelo Python do editor

```python
import bpy

bpy.data.objects["Carro_Azul"].game_load_mode = 'LIBRARY'   # um objeto
bpy.data.scenes["Pilotos"].use_game_library = True          # uma cena inteira
bpy.data.libraries["carros.range"].use_game_library = True  # um arquivo externo
```

## Cuidados

- **Memória e abertura**: os moldes ficam na memória o jogo todo e a abertura do jogo demora um pouco mais. Coloque na biblioteca só o que é usado em várias cenas.
- **Lâmpadas**: uma lâmpada na biblioteca funciona, mas adicionar uma lâmpada nova numa cena recompila todos os shaders dela. Prefira usar uma lâmpada que já existe na cena. O editor avisa quando você manda uma lâmpada para a biblioteca.
- **Componentes Python**: os componentes dos moldes iniciam na cena oculta da biblioteca, na abertura do jogo. Se o `start()` procura objetos da cena, lembre que ele roda lá, e não na cena da fase.
- **Nada é descarregado**: nesta versão, a biblioteca não libera memória durante o jogo.
