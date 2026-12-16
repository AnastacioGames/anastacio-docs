---
title: "KX_LightningActuator"
description: "Referência da classe Range.types.KX_LightningActuator"
---

Classe base: [`SCA_IActuator`](../sca_iactuator/)



Faz um raio cair no objeto dono, através da cena. Eventos negativos não fazem nada.

```python
# Dispara um clarão com o raio visível.
import Range

cont = Range.logic.getCurrentController()
act = cont.actuators["Lightning"]

act.bolt = True
cont.activate(act)
```

### bolt

Passado à cena quando o raio cai (a opção `bolt` do atuador).

**Tipo:** boolean

