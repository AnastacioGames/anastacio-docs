---
title: "KX_VideoActuator"
description: "Referência da classe Range.types.KX_VideoActuator"
---

Classe base: [`SCA_IActuator`](../sca_iactuator/)



Controla o Video Player de um objeto (play, pause, stop, seek). O objeto precisa de um Video Player (painel Video Player da aba Object); sem ele o atuador avisa uma vez e termina como falho.

The Play and Restart commands keep the actuator active until the video ends. With a Fade Out, the end comes after the fade out finishes: an Actuator sensor in Finished mode (for example to remove the scene with the video) fires only when the video has faded away.

```python
# Pausa o vídeo de outro objeto.
import Range

cont = Range.logic.getCurrentController()
act = cont.actuators["Video"]

act.object = "Screen"
act.mode = 1
cont.activate(act)
```

```python
# Avança dez segundos.
import Range

cont = Range.logic.getCurrentController()
act = cont.actuators["Video"]

act.mode = 5
act.seconds = 10.0
act.useRelative = True
cont.activate(act)
```

### mode

Comando enviado ao Video Player num evento positivo. Faixa 0 a 5:

* 0 - tocar;
* 1 - pausar;
* 2 - alternar (pausa se está tocando, toca senão);
* 3 - parar;
* 4 - reiniciar (vai para 0 e toca);
* 5 - ir para `seconds`.

**Tipo:** integer

### seconds

Tempo usado pelo modo seek, em segundos. Faixa -100000.0 a 100000.0.

**Tipo:** float

### useRelative

Quando True, o seek se move a partir da posição atual em vez de ir ao tempo absoluto.

**Tipo:** boolean

### object

Objeto cujo Video Player é controlado. None significa o objeto dono do atuador.

**Tipo:** `KX_GameObject` or None

