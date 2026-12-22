# EXP_ListWrapper

Base class: [`EXP_Value`](EXP_Value.md)

A read-only list that wraps a sequence owned by an object, for example `KX_MeshBuilderSlot.vertices` or `KX_AnimationEventManager.events`. It supports the usual sequence operations (indexing, `len()`, iteration); the items are created when they are read. Reading it after its owner was freed raises `SystemError`.

## get(key, default=None)

Same as `dict.get`: returns the item whose name is `key`, or `default` when there is none. Only works for lists whose items have names; otherwise raises `SystemError`.

- **`key`**: name of the item.
  - type: string

**Returns:** the item or `default`.
