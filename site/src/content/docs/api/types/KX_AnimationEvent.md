---
title: "KX_AnimationEvent"
description: "Referência da classe Range.types.KX_AnimationEvent"
---

Classe base: [`EXP_Value`](../exp_value/)



Um evento de animação de um objeto: dispara em quadros-gatilho de uma ação e pode chamar uma função Python (`module.function`). Obtenha em `KX_AnimationEventManager.events`.

```python
# Mostra quantas vezes cada evento da animação disparou.
import Range

own = Range.logic.getCurrentController().owner

for event in own.animationEventManager.events:
    print(event.triggers, event.getFireCount())
```

### getFireCount(index=-1)

Número de vezes que um gatilho disparou.

- **`index`**: índice do gatilho em `triggers`; -1 conta todos os gatilhos juntos.
  - tipo: integer

**Tipo do retorno:** integer

### triggers

O quadro de cada gatilho do evento (somente leitura).

**Tipo:** list of integer

