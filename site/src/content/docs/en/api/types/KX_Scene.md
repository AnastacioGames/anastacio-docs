---
title: "KX_Scene"
description: "Range.types.KX_Scene class reference"
---

Base class: [`EXP_PyObjectPlus`](../exp_pyobjectplus/)

:::tip[See also]
[`KX_GameObject`](../../types/kx_gameobject/), [`KX_Camera`](../../types/kx_camera/), [`KX_WorldInfo`](../../types/kx_worldinfo/), [`KX_2DFilterManager`](../../types/kx_2dfiltermanager/), [`Range.logic`](../../modulos/logic/)
:::



An active scene that gives access to objects, cameras, lights and scene attributes.

The activity culling stuff is supposed to disable logic bricks when their owner gets too far
from the active camera.  It was taken from some code lurking at the back of KX_Scene - who knows
what it does!

```python

from Range import logic

# get the scene
scene = logic.getCurrentScene()

# print all the objects in the scene
for object in scene.objects:
   print(object.name)

# get an object named 'Cube'
object = scene.objects["Cube"]

# get the first object in the scene.
object = scene.objects[0]
```

```python

# Get the depth of an object in the camera view.
from Range import logic

object = logic.getCurrentController().owner
cam = logic.getCurrentScene().active_camera

# Depth is negative and decreasing further from the camera
depth = object.position[0]*cam.world_to_camera[2][0] + object.position[1]*cam.world_to_camera[2][1] + object.position[2]*cam.world_to_camera[2][2] + cam.world_to_camera[2][3]
```

@bug: All attributes are read only at the moment.

```python

# Add a bullet at the gun. It disappears after 120 frames.
import Range

scene = Range.logic.getCurrentScene()
gun = Range.logic.getCurrentController().owner

bullet = scene.addObject("Bullet", gun, 120)
bullet.worldLinearVelocity = gun.getAxisVect((0, 30, 0))
```

```python

# Switch to another camera.
import Range

scene = Range.logic.getCurrentScene()
scene.active_camera = scene.cameras["CameraBack"]
```

```python

# Pause or resume another scene, like the level behind a pause menu.
import Range

level = Range.logic.getSceneList()["Level"]

if level.suspended:
    level.resume()
else:
    level.suspend()
```

```python

# Find objects by property and go to the next level.
import Range

scene = Range.logic.getCurrentScene()
coins = [obj for obj in scene.objects if "coin" in obj]

if not coins:
    scene.replace("Level2")
```

```python

# Run a function right before each frame is drawn.
import Range

def before_draw():
    print("Drawing")

scene = Range.logic.getCurrentScene()
scene.pre_draw.append(before_draw)
```

### name

The scene's name, (read-only).

**Type:** string

### objects

A list of objects in the scene, (read-only).

**Type:** `EXP_ListValue` of `KX_GameObject`

### objectsInactive

A list of objects on background layers (used for the addObject actuator), (read-only).

**Type:** `EXP_ListValue` of `KX_GameObject`

### lights

A list of lights in the scene, (read-only).

**Type:** `EXP_ListValue` of `KX_LightObject`

### cameras

A list of cameras in the scene, (read-only).

**Type:** `EXP_ListValue` of `KX_Camera`

### texts

A list of texts in the scene, (read-only).

**Type:** `EXP_ListValue` of `KX_FontObject`

### active_camera

The current active camera.

**Type:** `KX_Camera`

:::note
This can be set directly from python to avoid using the `KX_SceneActuator`.
:::

### overrideCullingCamera

The override camera used for scene culling, if set to None the culling is proceeded with the camera used to render.

**Type:** `KX_Camera` or None

### world

The current active world, (read-only).

**Type:** `KX_WorldInfo`

### filterManager

The scene's 2D filter manager, (read-only).

**Type:** `KX_2DFilterManager`

### unconvertedObjects

Names of the objects of this scene that were left out at load by their Convert flag and can still be
created with `convertObject` (read-only).

**Type:** list of strings

### speakers

A list of the scene's speakers (read-only).

**Type:** `EXP_ListValue` of speaker objects

### takes

Names of the Rec Play takes recorded in this scene (read-only). See `play_take`.

**Type:** list of strings

### worldSun

The light that acts as the World sun, or None when there is none (read-only).

**Type:** `KX_LightObject` or None

### visible

When False the scene is not drawn. It keeps running its logic unless it is also suspended.

**Type:** boolean

### thread_logic_1

A list of callables run every logic frame, after the logic update and while the scene is not suspended.
The callbacks receive no argument.

**Type:** list

### suspended

True if the scene is suspended, (read-only).

**Type:** boolean

### activityCulling

True if the scene allow object activity culling.

**Type:** boolean

### dbvt_culling

True when Dynamic Bounding box Volume Tree is set (read-only).

**Type:** boolean

### pre_draw

A list of callables to be run before the render step. The callbacks can take as argument the rendered camera.

**Type:** list

### post_draw

A list of callables to be run after the render step.

**Type:** list

### pre_draw_setup

A list of callables to be run before the drawing setup (i.e., before the model view and projection matrices are computed).
The callbacks can take as argument the rendered camera, the camera could be temporary in case of stereo rendering.

**Type:** list

### onRemove

A list of callables to run when the scene is destroyed.

```python

@scene.onRemove.append
def callback(scene):
      print('exiting %s...' % scene.name)
```

**Type:** list

### gravity

The scene gravity using the world x, y and z axis.

**Type:** Vector((gx, gy, gz))

### maxDebris

The number of fragments of broken objects kept alive in the scene; past it the oldest are removed.
Starts with Scene > Game Physics > Max Debris. 0 means no limit. Lowering it removes the extra pieces at once.

**Type:** integer in [0, 100000]

### explode(position, radius=5.0, force=20.0, upBias=0.3, occlusion=True, mask=0xFFFF, ignore=None)

Radial impulse on the dynamic objects around position, falling to zero at radius
(`force * (1 - distance / radius)`). Destructible objects hit above their `KX_GameObject.breakImpulse`
break and their pieces are pushed, sharing the impulse by mass. Explosive objects hit above their Impact
Impulse (with Chain Reaction on) detonate on the next frame.

- **`position`**: The center of the blast.
  - type: 3D Vector
- **`radius`**: The distance the blast reaches.
  - type: float
- **`force`**: The impulse at the center.
  - type: float
- **`upBias`**: How much the push is tilted upwards, 0.0 is straight away from the center.
  - type: float
- **`occlusion`**: If True, static geometry between the center and an object shields it.
  - type: boolean
- **`mask`**: The collision groups reached.
  - type: bitfield
- **`ignore`**: An object or a list of objects left out.
  - type: `KX_GameObject` or list

**Returns:** The objects reached (not the new pieces).

**Return type:** list of `KX_GameObject`

### addObject(object, reference, time=0.0)

Adds an object to the scene like the Add Object Actuator would.

- **`object`**: The (name of the) object to add.
  - type: `KX_GameObject` or string
- **`reference`**: The (name of the) object which position, orientation, and scale to copy (optional), if the object to add is a light and there is not reference the light's layer will be the same that the active layer in the blender scene.
  - type: `KX_GameObject` or string
- **`time`**: The lifetime of the added object, in frames (assumes one frame is 1/50 second). A time of 0.0 means the object will last forever (optional).
  - type: float

**Returns:** The newly added object.

**Return type:** `KX_GameObject`

```python

import Range

cont = Range.logic.getCurrentController()
scene = Range.logic.getCurrentScene()

# "Bullet" is an object in a hidden (inactive) layer. The copy appears at the
# position and orientation of the owner and is removed after 100 / 50 = 2 seconds.
bullet = scene.addObject("Bullet", cont.owner, 100)
bullet.setLinearVelocity((0.0, 20.0, 0.0), True)  # "Bullet" is a dynamic object
```

### end()

Removes the scene from the game.

### restart()

Restarts the scene.

### replace(scene)

Replaces this scene with another one.

- **`scene`**: The name of the scene to replace this scene with.
  - type: string

**Returns:** True if the scene exists and was scheduled for addition, False otherwise.

**Return type:** boolean

### suspend()

Suspends this scene.

### resume()

Resume this scene.

### get(key, default=None)

Return the value matching key, or the default value if its not found.

**Returns:** The key value or a default.

### drawObstacleSimulation()

Draw debug visualization of obstacle simulation.

### convertObject(name, children=True)

Converts an object of this scene that was left out at load by its Convert flag, and its unconverted
children. The object lands in `objects` when it is on an active layer, otherwise in
`objectsInactive` (ready for `addObject`). An object that is already converted is returned as is.

- **`name`**: name of the object, see `unconvertedObjects`
  - type: string
- **`children`**: also convert the unconverted children
  - type: boolean

**Return type:** `KX_GameObject`

**Raises:** when the object cannot be converted

### setQualityPreset(name)

Sets the global quality preset. Steps and samples (SSAO, SSGI, SSR, Light Scattering, clouds,
Volumetric Fog) change now; resolutions, shadows, DOF and sky apply on the next `restart` or load.

- **`name`**: one of 'CUSTOM', 'VERY_LOW', 'LOW', 'MEDIUM', 'HIGH', 'ULTRA' or 'AUTO'
  - type: string

**Raises:** when the name is not a preset

### getQualityPreset()

Returns the name of the global quality preset ('CUSTOM', 'VERY_LOW', ..., 'AUTO').

**Return type:** string

### play_take(name)

Plays a Rec Play take on all its actors.

- **`name`**: name of the take, see `takes`
  - type: string

**Returns:** True when the take exists

**Return type:** boolean

### play_cutscene(sequence=0)

Starts the converted native Cutscene sequence.

- **`sequence`**: index of the sequence
  - type: integer

**Returns:** True on success

**Return type:** boolean

**Raises:** when the scene has no converted Cutscene, or the sequence index is out of range

### stop_cutscene()

Stops the native Cutscene and removes the objects it spawned.

**Raises:** when the scene has no converted Cutscene

### skip_cutscene()

Jumps to the end of the playing Cutscene: dialogs, waits, camera paths and fades are dropped, the other
remaining events run (camera restore, unlock, scene change). Tab or the gamepad Start button do the same
unless `range.logic.globalDict['cutscene_skip']` is False.

**Returns:** False when nothing was playing

**Return type:** boolean

**Raises:** when the scene has no converted Cutscene

### restart_cutscene()

Restarts the active native Cutscene and removes the objects it spawned.

**Raises:** when the scene has no active converted Cutscene

### release_cutscene_trigger(name)

Releases a Cutscene Wait Trigger event that is waiting for `name`. If the Cutscene is not waiting for it
yet, the trigger is kept and satisfies the next Wait Trigger with the same name. A message whose subject is
`name` does the same.

- **`name`**: name of the trigger
  - type: string

**Returns:** True if the Cutscene was waiting for it now

**Return type:** boolean

**Raises:** when the scene has no converted Cutscene

## Not in the Range documentation

These items exist in the engine but were not in the Range documentation. The ones marked **new in Anastacio** were added by Anastacio Engine.

### shadowWarmup

<span class="ae-badge novo">new in Anastacio</span> <small>attribute</small>

