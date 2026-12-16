---
title: "EXP_PropValue"
description: "Referência da classe Range.types.EXP_PropValue"
---

Classe base: [`EXP_Value`](../exp_value/)



Classe base interna de `EXP_ListValue`. Não tem atributos nem métodos Python. Na engine em execução não é um tipo Python próprio: `EXP_ListValue` deriva direto de `EXP_Value`, então `isinstance(x, EXP_PropValue)` não está disponível. Fica aqui só para casar com a hierarquia de classes do C++.

```python
# Esta é uma classe base interna e não está em Range.types. Confira a classe base pública.
import Range

own = Range.logic.getCurrentController().owner

print(isinstance(own, Range.types.EXP_Value))
```



