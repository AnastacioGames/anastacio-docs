---
title: "KX_InputTable"
description: "Referência da classe Range.types.KX_InputTable"
---

Classe base: [`EXP_Value`](../exp_value/)

:::tip[Veja também]
[`KX_InputSystem`](../../types/kx_inputsystem/)
:::



Uma ação de um mapa de entrada (por exemplo "Jump" ou "Move"), com suas ligações. Obtenha em `KX_InputSystem.inputMaps`. O estado é o resultado de todas as ligações da tabela (teclado, mouse e joystick). Enquanto a UI de debug bloqueia os eventos de entrada, todo atributo lê como "sem entrada" (False, ou zeros em `values`).

```python
# Usa uma ação sem saber qual tecla está ligada a ela.
import Range

maps = Range.logic.inputSystem.inputMaps
jump = maps["Player"]["Jump"]

if jump.activated:
    print("Jump")
```

```python
# Lê um eixo.
import Range

move = Range.logic.inputSystem.inputMaps["Player"]["Move"]

if move.active:
    print(move.values)
```

### activated

True no quadro em que alguma ligação ficou ativa (somente leitura).

**Tipo:** boolean

### active

True enquanto alguma ligação está ativa (somente leitura).

**Tipo:** boolean

### released

True no quadro em que alguma ligação foi solta (somente leitura).

**Tipo:** boolean

### values

Valor atual da tabela (somente leitura), depois das ligações e dos processadores (inverter, escala, zona morta...) do mapa. Para uma tabela do tipo valor é uma tupla com um número para cada eixo da tabela (2 para controle 2D, 3 para controle 3D) ou um único float para controle 1D. As ligações de mouse dão o movimento do mouse desde o último quadro vezes a sensibilidade. Para uma tabela que não é do tipo valor é False.

**Tipo:** tuple of float, float or False

