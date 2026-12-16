---
title: "KX_MovementSensor"
description: "Referência da classe Range.types.KX_MovementSensor"
---

Classe base: [`SCA_ISensor`](../sca_isensor/)



Detecta quando o objeto dono se move mais que um limite entre duas avaliações, em um eixo ou em qualquer eixo. Positivo quando o movimento começa, negativo quando para.

```python
# Dispara quando o objeto se move em qualquer eixo.
import Range

sensor = Range.logic.getCurrentController().sensors["Movement"]

sensor.axis = 6
sensor.threshold = 0.05

if sensor.positive:
    print("Moving")
```

### threshold

Mudança mínima de posição entre duas avaliações que conta como movimento. Faixa 0.001 a 10000.0.

**Tipo:** float

### axis

Eixo verificado. Faixa 0 a 6:

* 0, 1, 2 - movimento em direção a +X, +Y ou +Z;
* 3, 4, 5 - movimento em direção a -X, -Y ou -Z;
* 6 - movimento em qualquer direção em qualquer eixo.

**Tipo:** integer

