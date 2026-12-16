---
title: "KX_InputSystem"
description: "Referência da classe Range.types.KX_InputSystem"
---

Classe base: [`EXP_PyObjectPlus`](../exp_pyobjectplus/)

:::tip[Veja também]
[`KX_InputTable`](../../types/kx_inputtable/), [`KX_PythonKeyboard`](../../types/kx_pythonkeyboard/), [`KX_PythonJoystick`](../../types/kx_pythonjoystick/)
:::



Os mapas de entrada do jogo, disponíveis em `Range.logic.inputSystem`. Cada mapa é um arquivo JSON da pasta `KeyMapping`, ao lado do arquivo do jogo, e guarda tabelas de entrada (ações) com suas ligações.

```python

from Range import logic

jump = logic.inputSystem.inputMaps["Player"]["Jump"]
if jump.activated:
    print("jump")
```

```python
# Lista os mapas e as ações carregados.
import Range

for mapName, tables in Range.logic.inputSystem.inputMaps.items():
    print(mapName, list(tables))
```

```python
# Salva uma nova sensibilidade escolhida no menu de opções. Argumentos: mapa, ação, binding, valor.
import Range

system = Range.logic.inputSystem

if system.changeSensitivity("Player", "Jump", "keyboard", 0.5):
    system.reloadInputMaps()
```

```python
# Troca a tecla de uma ação. O mapa é o arquivo KeyMapping/Player.json, ao lado do jogo.
import Range

system = Range.logic.inputSystem

if system.changeKeyMap("Player", "Jump", "keyboard", "BUTTON", Range.events.SPACEKEY):
    system.reloadInputMaps()
```

### reloadInputMaps()

Carrega de novo os arquivos JSON dos mapas, para que as mudanças feitas com `changeKeyMap`, `changeSensitivity` e `changeJoystickIndex` tenham efeito. É lento (a engine registra um aviso), então não chame a cada quadro.

### changeKeyMap(inputMap, inputTable, name, keyType, value)

Muda a tecla de uma ligação **no arquivo JSON** do mapa (o arquivo é reescrito). Registra um erro e devolve False quando o mapa, a tabela, a ligação ou `keyType` não é encontrado, ou o arquivo não pode ser escrito.

- **`inputMap`**: nome do mapa (o nome do arquivo sem `.json`).
  - tipo: string
- **`inputTable`**: nome da tabela de entrada.
  - tipo: string
- **`name`**: nome da ligação.
  - tipo: string
- **`keyType`**: nome do campo da ligação que guarda a tecla.
  - tipo: string
- **`value`**: o novo código da tecla.
  - tipo: integer

**Retorna:** True quando o arquivo foi salvo.

**Tipo do retorno:** boolean

### changeSensitivity(inputMap, inputTable, name, value)

Muda a sensibilidade de uma ligação no arquivo JSON do mapa. Mesmos erros e valor de retorno de `changeKeyMap`.

  - tipo: string
  - tipo: string
  - tipo: string
- **`value`**: a nova sensibilidade.
  - tipo: float

**Tipo do retorno:** boolean

### changeJoystickIndex(inputMap, inputTable, name, value)

Muda o índice do joystick de uma ligação no arquivo JSON do mapa. Mesmos erros e valor de retorno de `changeKeyMap`.

  - tipo: string
  - tipo: string
  - tipo: string
- **`value`**: o novo índice do joystick.
  - tipo: integer

**Tipo do retorno:** boolean

### inputMaps

Os mapas carregados (somente leitura). Um dicionário `{nome do mapa: {nome da tabela: KX_InputTable}}`.

**Tipo:** dict

