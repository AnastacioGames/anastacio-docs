---
title: "KX_VRHeadSensor"
description: "Referência da classe Range.types.KX_VRHeadSensor"
---

Classe base: [`SCA_ISensor`](../sca_isensor/)



Detecta gestos da cabeça pela orientação da câmera ativa da cena (o headset VR quando ele a controla). Os ângulos estão em radianos.

```python
# Confirma com um aceno de cabeça.
import Range

sensor = Range.logic.getCurrentController().sensors["VRHead"]

sensor.mode = 4
sensor.time = 1.0

if sensor.positive:
    print("Yes")
```

```python
# Lê a rotação atual da cabeça.
import Range

sensor = Range.logic.getCurrentController().sensors["VRHead"]

print(sensor.yaw, sensor.pitch, sensor.roll)
```

### mode

Gesto que deixa o sensor positivo. Faixa 0 a 5:

* 0 - olhar para cima (pitch >= `angle`);
* 1 - olhar para baixo (pitch <= -`angle`);
* 2 - cabeça inclinada para a esquerda (roll >= `angle`);
* 3 - cabeça inclinada para a direita (roll <= -`angle`);
* 4 - assentir: o pitch se afasta do valor de repouso por `angle` e volta, dentro de `time`;
* 5 - negar: o mesmo com o yaw.

**Tipo:** integer

### angle

Ângulo do gesto, em radianos. Faixa 0.0 a 1.6.

**Tipo:** float

### time

Tempo permitido para os gestos de assentir e negar, em segundos. Faixa 0.05 a 10.0.

**Tipo:** float

### pitch

Pitch atual da cabeça em radianos; positivo olhando para cima (somente leitura).

**Tipo:** float

### yaw

Yaw atual da cabeça em radianos, desenrolado para não pular em +-180 graus (somente leitura).

**Tipo:** float

### roll

Roll atual da cabeça em radianos; positivo quando inclinada para a esquerda (somente leitura).

**Tipo:** float

