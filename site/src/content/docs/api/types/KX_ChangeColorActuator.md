---
title: "KX_ChangeColorActuator"
description: "Referência da classe Range.types.KX_ChangeColorActuator"
---

Classe base: [`SCA_IActuator`](../sca_iactuator/)



Muda a cor do objeto dono do atuador. Eventos negativos não fazem nada.

```python
# Muda aos poucos a cor do objeto para vermelho.
import Range

cont = Range.logic.getCurrentController()
act = cont.actuators["ChangeColor"]

act.color = [1.0, 0.0, 0.0, 1.0]
act.useLerp = True
act.lerp = 0.2
cont.activate(act)
```

### color

A cor aplicada ao objeto (RGBA).

**Tipo:** `mathutils.Vector` (4 values)

### useLerp

Quando True, a cor do objeto vai em direção a `color` por `lerp` a cada execução do atuador, em vez de pular para ela.

**Tipo:** boolean

### lerp

Fator de interpolação usado quando `useLerp` é True. Faixa 0.1 a 1.0.

**Tipo:** float

