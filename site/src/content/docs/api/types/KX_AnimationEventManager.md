---
title: "KX_AnimationEventManager"
description: "Referência da classe Range.types.KX_AnimationEventManager"
---

Classe base: [`EXP_Value`](../exp_value/)

:::tip[Veja também]
[`KX_AnimationEvent`](../../types/kx_animationevent/), [`SCA_AnimationEventSensor`](../../types/sca_animationeventsensor/)
:::



Guarda os eventos de animação de um objeto. Obtenha em `KX_GameObject.animationEventManager`.

```python
# Toca um som de passo nos quadros marcados na animação.
import Range

cont = Range.logic.getCurrentController()
own = cont.owner

fired = sum(event.getFireCount() for event in own.animationEventManager.events)

if fired != own.get("steps", 0):
    own["steps"] = fired
    cont.activate("StepSound")
```

### events

Os eventos de animação do objeto (somente leitura).

**Tipo:** `EXP_ListWrapper` of `KX_AnimationEvent`

