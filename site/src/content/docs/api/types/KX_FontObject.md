---
title: "KX_FontObject"
description: "Referência da classe Range.types.KX_FontObject"
---

Classe base: [`KX_GameObject`](../kx_gameobject/)



Um objeto de fonte.

```python

# Mostra uma mensagem sobre a tecla de saída usando um objeto de fonte.
import Range

co = Range.logic.getCurrentController()
font = co.owner

exit_key = Range.events.EventToString(Range.logic.getExitKey())

if exit_key.endswith("KEY"):
    exit_key = exit_key[:-3]

font.text = "Press key '%s' to quit the game." % exit_key
```

```python

# Mostra a pontuação guardada em uma propriedade de jogo.
import Range

font = Range.logic.getCurrentController().owner
font.text = "Score: %d" % font["score"]
```

```python

# Centraliza o texto no eixo X, usando a largura atual dele.
import Range

font = Range.logic.getCurrentController().owner
font.text = "Game Over"
font.localPosition.x = -font.dimensions.x / 2
```

```python

# Revela o texto letra por letra. Rode a cada frame (sensor Always com True Pulse).
import Range

font = Range.logic.getCurrentController().owner

if font.visibleCharacters < font.characterCount:
    font.visibleCharacters += 1
```

```python

# Coloca uma sombra escura atrás do texto.
import Range

font = Range.logic.getCurrentController().owner
font.useShadows = True
font.shadowColor = [0.0, 0.0, 0.0, 0.8]
font.shadowOffset = [0.02, -0.02]
```

### text

O texto mostrado por este objeto de fonte.

**Tipo:** string

### resolution

A resolução da fonte.

:::caution
Resoluções altas podem usar muita memória e travar.
:::

**Tipo:** float (0.1 to 50.0)

### size

O tamanho (fator de escala) do objeto de fonte, a partir da origem dele (afeta a resolução do texto).

:::caution
Tamanhos grandes podem usar muita memória e travar.
:::

**Tipo:** float (0.0001 to 40.0)

### dimensions

O tamanho (largura e altura) do texto atual, em unidades do Blender.

**Tipo:** `mathutils.Vector`

### useShadows

Desenha uma sombra atrás do texto.

**Tipo:** boolean

### shadowOffset

Deslocamento da sombra.

**Tipo:** tuple of 2 floats

### shadowColor

Cor RGBA da sombra.

**Tipo:** tuple of 4 floats

### font

Nome da fonte no arquivo do jogo. Definir um nome desconhecido gera ValueError.

**Tipo:** string or None

### atlas

Nome do dado de texto que guarda um atlas de bitmap. Um nome vazio usa o dado de texto do próprio objeto. Definir um nome desconhecido gera ValueError.

**Tipo:** string or None

### translationKey

Chave de tradução; o texto é traduzido de novo no próximo desenho.

**Tipo:** string

### useLanguageFont

Usa a fonte do idioma atual.

**Tipo:** boolean

### textBox

Tamanho da caixa de texto. Valores negativos contam como 0.

**Tipo:** tuple of 2 floats

### page

Página atual do texto na caixa.

**Tipo:** int

### visibleCharacters

Número de caracteres mostrados, -1 para todos.

**Tipo:** int

### lines

As linhas do texto depois da quebra (somente leitura).

**Tipo:** list of strings (read only)

### pageCount

Número de páginas (somente leitura).

**Tipo:** int (read only)

### characterCount

Número de caracteres na página atual (somente leitura).

**Tipo:** int (read only)

