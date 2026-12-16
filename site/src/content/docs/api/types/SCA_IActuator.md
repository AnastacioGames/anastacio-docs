---
title: "SCA_IActuator"
description: "Referência da classe Range.types.SCA_IActuator"
---

Classe base: [`SCA_ILogicBrick`](../sca_ilogicbrick/)



Classe base de todos os logic bricks de atuador. Não tem atributos nem métodos Python próprios. Na engine em execução não é um tipo Python: cada classe de atuador deriva direto de `SCA_ILogicBrick`, então `isinstance(x, SCA_IActuator)` não está disponível. Fica aqui só para casar com a hierarquia de classes do C++. Para testar um atuador, use a classe concreta (por exemplo `KX_SoundActuator`) ou a lista `actuators` do objeto.

```python
# Todos os atuadores são ligados e desligados pelo controlador.
import Range

cont = Range.logic.getCurrentController()

for act in cont.actuators:
    if cont.sensors[0].positive:
        cont.activate(act)
    else:
        cont.deactivate(act)
```



