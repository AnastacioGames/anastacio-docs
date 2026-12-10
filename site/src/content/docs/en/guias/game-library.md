---
title: Game Library (objects for the whole game)
description: Load the objects used in several scenes once, when the game starts, and create them with Add Object in any scene, even after a scene change.
---

The **Game Library** is a hidden scene the engine creates when the game starts. The objects you put in it are converted once, at startup, and stay there for the whole game as **models** (inactive, not shown). The **Add Object** actuator and `scene.addObject()` in **any** scene find these models and create copies of them, without converting them again.

Use it for what appears in several scenes: racers, cars, enemies, bullets, items.

## Why use it

Without the library, Add Object only finds the model on an inactive layer of the current scene or of another running scene. With several levels, that means repeating the same objects in every scene, or using External Files (LibLoad). Compare:

| | External Files | Game Library |
|---|---|---|
| When it converts | On the first Add Object, inside the current scene (the game may stutter at that moment) | Once, when the game starts |
| Scene change (`scene.replace`) | What was loaded is lost with the scene | Stays loaded |
| Where Add Object finds it | Only in the scene that loaded it | In any scene |

When looking up a model by name, the engine checks in this order: **the current scene**, then **the Game Library**, then **the other running scenes**. So a model with the same name in the current scene takes priority.

## How to put objects in the library

In the **3D View**, select the objects and use **Ctrl+L > Objects to Game Library**.

You can also use the object's **Load Mode**, which now has four options: **With Scene**, **On Demand**, **Editor Only** and **Game Library**. The row with all four appears in the **Add Object** actuator, right below the chosen object. The first three modes are covered in the [Fast loading](../load-mode/) guide.

**Children** follow their parent: mark only the root object. Group instances (dupligroup) also work; the group members must be on one of the group's layers.

<!-- PRINT: Ctrl+L with Objects to Game Library -->

### From the Outliner

In the Outliner, in **All Scenes** mode, the **Game Library** section sits below **External Files** and lists everything the game loads at startup. Its icon is a RAM memory stick.

- **+** on the section row: pick an external `.range` file and send it straight to the library.
- **RAM** next to a file in **External Files**: moves that file to the Game Library.
- **X** on an item of the section: takes it out of the library.

<!-- PRINT: Outliner with the Game Library section -->

### A whole scene

Click the **RAM** button on the scene's row, under **Scenes**. All its objects become library models, with two exceptions:

- cameras stay out;
- an object that is also linked to a regular scene stays with the regular scene.

It is a handy way to build a "stock" scene (for example, `Racers` or `Enemies`) and keep it out of play.

:::caution[Don't mark the starting scene]
If the scene the game starts in goes to the Game Library, its objects become models and it starts empty.
:::

## Creating the copies in the game

With Logic Bricks nothing changes: the **Add Object** actuator with a library object works in any scene.

From a script, use the model's name:

```python
import Range

scene = Range.logic.getCurrentScene()
car = scene.addObject("Car_Blue", scene.objects["Start"])
```

This works in the level 1 scene, the level 2 scene or a menu, and keeps working after `scene.replace("Level2")`.

`convertObject()` and `Range.logic.setObjectConvert()` refuse Game Library objects: they are already loaded.

## From the editor's Python

```python
import bpy

bpy.data.objects["Car_Blue"].game_load_mode = 'LIBRARY'     # one object
bpy.data.scenes["Racers"].use_game_library = True           # a whole scene
bpy.data.libraries["cars.range"].use_game_library = True    # an external file
```

## Things to watch

- **Memory and startup**: the models stay in memory for the whole game and the game takes a bit longer to open. Put in the library only what is used in several scenes.
- **Lamps**: a lamp in the library works, but adding a new lamp to a scene recompiles all of that scene's shaders. Prefer a lamp that already exists in the scene. The editor warns you when you send a lamp to the library.
- **Python components**: the models' components start in the library's hidden scene, when the game opens. If `start()` looks up objects in the scene, remember it runs there, not in the level scene.
- **Nothing is unloaded**: in this version the library does not free memory during the game.
