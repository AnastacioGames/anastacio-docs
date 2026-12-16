---
title: "KX_ParticleSystem"
description: "Range.types.KX_ParticleSystem class reference"
---

Base class: [`EXP_PyObjectPlus`](../exp_pyobjectplus/)

:::tip[See also]
[`KX_GameObject`](../../types/kx_gameobject/), [`KX_Scene`](../../types/kx_scene/)
:::



GPU particle emitter of an object. Get it from `KX_GameObject.particles` (or `KX_GameObject.particlesMix`).
It follows the object: when the object is freed, reading or writing any attribute raises `SystemError`.

```python
# Change the fire of the object while the game runs.
import Range

own = Range.logic.getCurrentController().owner
particles = own.particles

if particles is not None:
    particles.particleCount = 200
    particles.lifetime = 1.5
    particles.blendMode = "ADDITIVE"
```

```python
# A single explosion.
import Range

particles = Range.logic.getCurrentController().owner.particles

particles.emissionMode = "BURST"
particles.burst()
```

```python
# Stop emitting.
import Range

particles = Range.logic.getCurrentController().owner.particles
particles.enabled = False
```

### burst()

Births the whole particle pool at once on the next frame. Only has an effect on emitters in burst mode (`emissionMode` `'BURST'`).

### enabled

Turns the simulation and the drawing on or off, independent of the visibility of the owner object.

**Type:** boolean

### particleCount

Size of the particle pool. Must be a positive integer; setting it resizes the pool (`RuntimeError` if that fails).

**Type:** integer

### lifetime

Life of each particle, in seconds.

**Type:** float

### gravity

Acceleration applied to the particles.

**Type:** `mathutils.Vector` (3 values)

### drag

Velocity lost per second (the velocity is multiplied by `exp(-drag * dt)`).

**Type:** float

### velocity

Base velocity of a new particle.

**Type:** `mathutils.Vector` (3 values)

### velocityRandomness

Random variation around `velocity`. Used when `emissionAngle` is 180 or more.

**Type:** float

### emitterPosition

Offset of the emission point from the owner object, in local space (it does not drift when the object moves).

**Type:** `mathutils.Vector` (3 values)

### emitterRadius

Radius of the emission area.

**Type:** float

### emissionDirection

Axis of the emission cone.

**Type:** `mathutils.Vector` (3 values)

### emissionAngle

Half-angle of the emission cone, in degrees. 180 or more (default) keeps the plain emission around `velocity`.

**Type:** float

### emissionMode

`'CONTINUOUS'` or `'BURST'`. Same switch as `burstMode`.

**Type:** string

### burstMode

True for burst emission: the pool starts dead and is born all at once after `burst`.

**Type:** boolean

### burstInterval

Seconds between automatic bursts. 0 or less means only `burst` makes a burst.

**Type:** float

### size

Size of the billboards at birth.

**Type:** float

### endSize

Size at the end of the life. Equal to `size` until a script changes it, so there is no gradient by default.

**Type:** float

### color

Color (RGBA) at birth.

**Type:** `mathutils.Vector` (4 values)

### endColor

Color at the end of the life. Equal to `color` until a script changes it.

**Type:** `mathutils.Vector` (4 values)

### texture

File path of the sprite texture. Empty string clears it (procedural round mask). Setting it loads the image (`ValueError` if it cannot be loaded).

**Type:** string

### flipbook

Sprite sheet as `(columns, rows, cycles, random_start)`. Setting accepts `(columns, rows)` or the full tuple. `(1, 1, ...)` is a plain texture.

**Type:** tuple (int, int, float, bool)

### fragmentShaderPath

Path of a `.glsl` file with the body of the fragment shader, replacing the default look. Empty string restores the default. The file is reloaded when it changes on disk. A file that does not compile raises `ValueError`.

**Type:** string

### blendMode

`'ALPHA'` or `'ADDITIVE'`.

**Type:** string

### billboardMode

`'CAMERA_FACING'`, `'VERTICAL'` or `'HORIZONTAL'`.

**Type:** string

### useBackfaceCulling

Hides the quads seen from behind (useful with `'VERTICAL'` and `'HORIZONTAL'` billboards).

**Type:** boolean

### useObjectRotation

Gravity, velocity, emission direction, emitter offset and the vortex axis follow the rotation of the owner object.

**Type:** boolean

### collisionMode

0 - none, 1 - ground plane, 2 - screen space. Any other value raises `ValueError`.

**Type:** integer

### collisionHeight

Height of the ground plane used by `collisionMode` 1.

**Type:** float

### collisionBounce

Bounce of the particles when they collide.

**Type:** float

### collisionFriction

Friction of the particles when they collide.

**Type:** float

### useVortex

Spins the particles around the Z axis of the emitter, as a funnel.

**Type:** boolean

### vortexHeight

Height of the vortex funnel.

**Type:** float

### vortexRadiusTop

Radius of the funnel at `vortexHeight`.

**Type:** float

### vortexRotationSpeed

Turns per second around the axis.

**Type:** float

### useDebugUi

Shows this emitter in the particle debug window.

**Type:** boolean

### debugUI

Whether "Live Debug UI" was checked on the emitter when the scene was converted (read-only).

**Type:** boolean

