---
title: "KX_VoiceActuator"
description: "Referência da classe Range.types.KX_VoiceActuator"
---

Classe base: [`SCA_IActuator`](../sca_iactuator/)



Grava, reproduz e salva a voz do microfone, e a toca ao vivo. As constantes de `mode` não são expostas em `Range.logic`; use os valores inteiros listados ali.

```python
# Troca o efeito de voz antes de tocar.
import Range

cont = Range.logic.getCurrentController()
voice = cont.actuators["Voice"]
voice.effect = "RADIO"
cont.activate(voice)
```

### mode

O que o atuador faz. Faixa 0 a 4:

* 0 - gravar do microfone (com `maxSeconds` 0 grava enquanto o sensor está ligado, senão até chegar a esse tempo);
* 1 - tocar a gravação de `slot` (termina quando a reprodução acaba);
* 2 - tocar o microfone ao vivo, enquanto o sensor está ligado;
* 3 - parar a voz ao vivo;
* 4 - salvar a gravação de `slot` como `<slot>.wav`.

**Tipo:** integer

### slot

Nome da gravação (1 a 64 caracteres).

**Tipo:** string

### effect

Preset de efeito de voz usado ao tocar (1 a 32 caracteres, padrão `NONE`).

**Tipo:** string

### amount

Quantidade do efeito. Faixa 0.0 a 1.0.

**Tipo:** float

### volume

Volume de reprodução. Faixa 0.0 a 4.0.

**Tipo:** float

### maxSeconds

Tempo máximo de gravação em segundos. Faixa 0.0 a 600.0; 0 significa sem limite (grava enquanto o sensor está ligado).

**Tipo:** float

### useReverb

Aplica reverb à voz tocada.

**Tipo:** boolean

