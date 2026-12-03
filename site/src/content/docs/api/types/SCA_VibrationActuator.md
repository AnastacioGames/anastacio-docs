---
title: "SCA_VibrationActuator"
description: "Referência da classe Range.types.SCA_VibrationActuator"
---

Classe base: [`SCA_IActuator`](../sca_iactuator/)



Atuador Vibration.

Na exportação Web e no APK Android, o joystick 0 também vibra o próprio celular, mesmo sem controle conectado. Celulares ignoram a força (acima de zero vibra) e o navegador só permite depois que o jogador tocar na tela uma vez. Navegadores do iPhone não suportam.

```python
# Vibra o primeiro controle ao levar um golpe.
import Range

act = Range.logic.getCurrentController().actuators["Vibration"]

if act.hasVibration and not act.isVibrating:
    act.joyindex = 0
    act.strengthLeft = 1.0
    act.strengthRight = 0.5
    act.duration = 300
    act.startVibration()
```

### joyindex

Índice do joystick.

**Tipo:** integer (0 to 7)

### strengthLeft

Força do motor de baixa frequência do joystick (em geral fica à esquerda).

**Tipo:** float (0.0 to 1.0)

### strengthRight

Força do motor de alta frequência do joystick (em geral fica à direita).

**Tipo:** float (0.0 to 1.0)

### duration

Duração da vibração em milissegundos.

**Tipo:** integer (0 to infinite)

### isVibrating

Verifica o status da vibração do joystick

**Tipo:** bool (true vibrating and false stopped)

### hasVibration

Verifica se o joystick suporta vibração

**Tipo:** bool (true supported and false not supported)

### startVibration()

Começa a vibração.

**Retorna:** None

### stopVibration()

Para a vibração.

**Retorna:** None

