---
title: "KX_GameActuator"
description: "Range.types.KX_GameActuator class reference"
---

Base class: [`SCA_IActuator`](../sca_iactuator/)



The game actuator loads a new .blend file, restarts the current .blend file or quits the game.

```python
# Restart the game.
import Range

cont = Range.logic.getCurrentController()
act = cont.actuators["Game"]

act.mode = Range.logic.KX_GAME_RESTART
cont.activate(act)
```

```python
# Open another game file.
import Range

cont = Range.logic.getCurrentController()
act = cont.actuators["Game"]

act.mode = Range.logic.KX_GAME_START
act.fileName = "//level2.range"
cont.activate(act)
```

### fileName

the new .blend file to load.

**Type:** string

### mode

The mode of this actuator. Can be on of `these constants`

**Type:** Int

### extensionName

Extension used by the Save Game and Load Game modes, at most 100 characters.

**Type:** string

### saveLocation

Location used by the Save Game and Load Game modes, at most 100 characters.

**Type:** string

