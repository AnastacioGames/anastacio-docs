---
title: "EXP_PropValue"
description: "Range.types.EXP_PropValue class reference"
---

Base class: [`EXP_Value`](../exp_value/)



Internal base class of `EXP_ListValue`. It has no Python attributes or methods. In the running engine it is not a Python type of its own: `EXP_ListValue` derives directly from `EXP_Value`, so `isinstance(x, EXP_PropValue)` is not available. It is kept here only to match the C++ class hierarchy.

```python
# This is an internal base class and is not available in Range.types. Check the public base class instead.
import Range

own = Range.logic.getCurrentController().owner

print(isinstance(own, Range.types.EXP_Value))
```



