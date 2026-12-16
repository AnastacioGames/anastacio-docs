---
title: "SCA_WaitActuator"
description: "Referência da classe Range.types.SCA_WaitActuator"
---

Classe base: [`SCA_IActuator`](../sca_iactuator/)



Espera `duration` segundos depois de um evento positivo e então termina. Pulsos negativos não iniciam nem param a espera.

```python
# Espera três segundos.
import Range

cont = Range.logic.getCurrentController()
act = cont.actuators["Wait"]

act.duration = 3.0
act.useRestart = False
cont.activate(act)
```

```python
# Mostra o tempo que falta.
import Range

act = Range.logic.getCurrentController().actuators["Wait"]

if act.waiting:
    print(act.duration - act.elapsed)
```

### duration

Tempo de espera, em segundos. Faixa 0.0 a 100000.0.

**Tipo:** float

### useRestart

Quando True, um novo evento positivo durante a espera reinicia a contagem.

**Tipo:** boolean

### waiting

True enquanto a espera está em andamento (somente leitura).

**Tipo:** boolean

### elapsed

Segundos desde que a espera começou; 0.0 quando não está esperando (somente leitura).

**Tipo:** float

