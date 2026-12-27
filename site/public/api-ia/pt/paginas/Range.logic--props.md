# Range.logic - atributos

Parte de [Range.logic](Range.logic.md).

## globalDict

Um dicionário que é mantido quando outro arquivo blend é carregado; serve para guardar inventário e outras variáveis entre cenas e arquivos blend. Ele também pode ser gravado num arquivo e carregado depois com os atuadores de carregar/salvar jogo.

> **Note:**
só tipos nativos do Python, como int/string/bool/float/tuplas/listas, podem ser salvos; GameObjects, atuadores etc. não funcionam como esperado.

```python

import Range

store = Range.logic.globalDict
store["score"] = store.get("score", 0) + 10  # survives scene and file changes
```

## keyboard

O teclado atual, dentro de um objeto `KX_PythonKeyboard`.

Rode a partir de um sensor Always com pulso verdadeiro, para ler as teclas a cada quadro.

```python

import Range

inputs = Range.logic.keyboard.inputs
obj = Range.logic.getCurrentController().owner

# active: tecla segurada. activated: só no quadro em que a tecla desce.
if inputs[Range.events.WKEY].active:
    obj.applyMovement((0.0, 0.1, 0.0), True)
if inputs[Range.events.SPACEKEY].activated:
    print("jump")
```

## mouse

O mouse atual, dentro de um objeto `KX_PythonMouse`.

```python

import Range

mouse = Range.logic.mouse
mouse.visible = True

if mouse.inputs[Range.events.LEFTMOUSE].activated:
    x, y = mouse.position  # De 0.0 a 1.0, a partir do canto superior esquerdo
    print("click at", x, y)
```

## motion

Os sensores de movimento do aparelho (giroscópio, acelerômetro, inclinação), dentro de um objeto `KX_PythonMotion`.

## joysticks

Lista de `KX_PythonJoystick` conectados. O tamanho da lista é o número máximo de joysticks suportados. Se não houver joystick num slot, o slot fica como None.

## inputSystem

Os mapas de entrada do jogo, um `KX_InputSystem`. Eles são carregados dos arquivos JSON da pasta KeyMapping, ao lado do arquivo do jogo.
