---
title: "KX_GameObject"
description: "Range.types.KX_GameObject class reference"
---

Base class: [`SCA_IObject`](../sca_iobject/)

:::tip[See also]
[`KX_Scene`](../../types/kx_scene/), [`KX_Mesh`](../../types/kx_mesh/), [`KX_PythonComponent`](../../types/kx_pythoncomponent/), [`KX_VehicleWrapper`](../../types/kx_vehiclewrapper/), [`KX_ParticleSystem`](../../types/kx_particlesystem/)
:::



All game objects are derived from this class.

Properties assigned to game objects are accessible as attributes of this class.

:::note
Calling ANY method or attribute on an object that has been removed from a scene will raise a SystemError,
if an object may have been removed since last accessing it use the `invalid` attribute to check.
:::

KX_GameObject can be subclassed to extend functionality. For example:

```python

import Range

class CustomGameObject(Range.types.KX_GameObject):
    RATE = 0.05

    def __init__(self, old_owner):
        # "old_owner" can just be ignored. At this point, "self" is
        # already the object in the scene, and "old_owner" has been
        # destroyed.

        # New attributes can be defined - but we could also use a game
        # property, like "self['rate']".
        self.rate = CustomGameObject.RATE

    def update(self):
        self.worldPosition.z += self.rate

        # switch direction
        if self.worldPosition.z > 1.0:
            self.rate = -CustomGameObject.RATE
        elif self.worldPosition.z < 0.0:
            self.rate = CustomGameObject.RATE

# Called first
def mutate(cont):
    old_object = cont.owner
    mutated_object = CustomGameObject(cont.owner)

    # After calling the constructor above, references to the old object
    # should not be used.
    assert(old_object is not mutated_object)
    assert(old_object.invalid)
    assert(mutated_object is cont.owner)

# Called later - note we are now working with the mutated object.
def update(cont):
    cont.owner.update()
```

When subclassing objects other than empties and meshes, the specific type
should be used - e.g. inherit from `BL_ArmatureObject` when the object
to mutate is an armature.

```python

# Move and turn the object with W and A. Run it every frame (Always sensor with True Pulse).
import Range

obj = Range.logic.getCurrentController().owner
keys = Range.logic.keyboard.events

if keys[Range.events.WKEY]:
    obj.applyMovement((0, 0.1, 0), True)
if keys[Range.events.AKEY]:
    obj.applyRotation((0, 0, 0.05), True)
```

```python

# Read and change game properties.
import Range

obj = Range.logic.getCurrentController().owner

obj["health"] = obj.get("health", 100) - 10

if obj["health"] <= 0:
    obj.endObject()
```

```python

# Look for the ground under the object.
import Range

obj = Range.logic.getCurrentController().owner
below = obj.worldPosition - obj.getAxisVect((0, 0, 1))

hit, point, normal = obj.rayCast(below, obj, 10.0)

if hit is not None:
    print(hit.name, point)
```

```python

# Chase the player when it comes close.
import Range

scene = Range.logic.getCurrentScene()
obj = Range.logic.getCurrentController().owner
player = scene.objects["Player"]

if obj.getDistanceTo(player) < 15.0:
    distance, direction, local = obj.getVectTo(player)
    obj.alignAxisToVect(direction, 1, 0.1)
    obj.applyMovement((0, 0.05, 0), True)
```

```python

# Play the frames 1 to 30 of an action.
import Range

obj = Range.logic.getCurrentController().owner

if not obj.isPlayingAction():
    obj.playAction("Walk", 1, 30)
```

```python

# Attach the object to a hand, and release it later.
import Range

scene = Range.logic.getCurrentScene()
obj = Range.logic.getCurrentController().owner

obj.setParent(scene.objects["Hand"])

# Later:
obj.removeParent()
```

### name

The object's name.

**Type:** string

### mass

The object's mass

**Type:** float

:::note
The object must have a physics controller for the mass to be applied, otherwise the mass value will be returned as 0.0.
:::

### friction

The object's friction

**Type:** float

### isSuspendDynamics

The object's dynamic state (read-only).

**Type:** boolean

:::tip
:py:meth:`suspendDynamics` and :py:meth:`restoreDynamics` allow you to change the state.
:::

### linearDamping

The object's linear damping, also known as translational damping. Can be set simultaneously with angular damping using the :py`setDamping` method.

**Type:** float between 0 and 1 inclusive.

:::note
The object must have a physics controller for the linear damping to be applied, otherwise the value will be returned as 0.0.
:::

### angularDamping

The object's angular damping, also known as rotationation damping. Can be set simultaneously with linear damping using the :py`setDamping` method.

**Type:** float between 0 and 1 inclusive.

:::note
The object must have a physics controller for the angular damping to be applied, otherwise the value will be returned as 0.0.
:::

### linVelocityMin

Enforces the object keeps moving at a minimum velocity.

**Type:** float

:::note
Applies to dynamic and rigid body objects only.
:::

:::note
A value of 0.0 disables this option.
:::

:::note
While objects are stationary the minimum velocity will not be applied.
:::

### linVelocityMax

Clamp the maximum linear velocity to prevent objects moving beyond a set speed.

**Type:** float

:::note
Applies to dynamic and rigid body objects only.
:::

:::note
A value of 0.0 disables this option (rather than setting it stationary).
:::

### angularVelocityMin

Enforces the object keeps rotating at a minimum velocity. A value of 0.0 disables this.

**Type:** non-negative float

:::note
Applies to dynamic and rigid body objects only.
While objects are stationary the minimum velocity will not be applied.
:::

### angularVelocityMax

Clamp the maximum angular velocity to prevent objects rotating beyond a set speed.
A value of 0.0 disables clamping; it does not stop rotation.

**Type:** non-negative float

:::note
Applies to dynamic and rigid body objects only.
:::

### localInertia

the object's inertia vector in local coordinates. Read only.

**Type:** Vector((ix, iy, iz))

### parent

The object's parent object. (read-only).

**Type:** `KX_GameObject` or None

### groupMembers

Returns the list of group members if the object is a group object (dupli group instance), otherwise None is returned.

**Type:** `EXP_ListValue` of `KX_GameObject` or None

### groupObject

Returns the group object (dupli group instance) that the object belongs to or None if the object is not part of a group.

**Type:** `KX_GameObject` or None

### collisionGroup

The object's collision group.

**Type:** bitfield

### collisionMask

The object's collision mask.

**Type:** bitfield

### collisionCallbacks

A list of functions to be called when a collision occurs.

**Type:** list of functions and/or methods

Callbacks should either accept one argument `(object)`, or four
arguments `(object, point, normal, points)`. For simplicity, per
colliding object the first collision point is reported in second
and third argument.

```python

# Function form
def callback_four(object, point, normal, points):
    print('Hit by %r with %i contacts points' % (object.name, len(points)))

def callback_three(object, point, normal):
    print('Hit by %r at %s with normal %s' % (object.name, point, normal))

def callback_one(object):
    print('Hit by %r' % object.name)

def register_callback(controller):
    controller.owner.collisionCallbacks.append(callback_four)
    controller.owner.collisionCallbacks.append(callback_three)
    controller.owner.collisionCallbacks.append(callback_one)

# Method form
class YourGameEntity(Range.types.KX_GameObject):
    def __init__(self, old_owner):
        self.collisionCallbacks.append(self.on_collision_four)
        self.collisionCallbacks.append(self.on_collision_three)
        self.collisionCallbacks.append(self.on_collision_one)

    def on_collision_four(self, object, point, normal, points):
        print('Hit by %r with %i contacts points' % (object.name, len(points)))

    def on_collision_three(self, object, point, normal):
        print('Hit by %r at %s with normal %s' % (object.name, point, normal))

    def on_collision_one(self, object):
        print('Hit by %r' % object.name)
```

:::note
For backward compatibility, a callback with variable number of
arguments (using `*args`) will be passed only the `object`
argument. Only when there is more than one fixed argument (not
counting `self` for methods) will the four-argument form be
used.
:::

### scene

The object's scene. (read-only).

**Type:** `KX_Scene` or None

### visible

visibility flag.

**Type:** boolean

:::note
Game logic will still run for invisible objects.
:::

### layer

The layer mask used for shadow and real-time cube map render.

**Type:** bitfield

### cullingBox

The object's bounding volume box used for culling.

**Type:** `KX_BoundingBox`

### culled

Returns True if the object is culled, else False.

:::caution
This variable returns an invalid value if it is called outside the scene's callbacks `KX_Scene.pre_draw` and `KX_Scene.post_draw`.
:::

**Type:** boolean (read only)

### color

The object color of the object. [r, g, b, a]

**Type:** `mathutils.Vector`

### occlusion

occlusion capability flag.

**Type:** boolean

### physicsCulling

True if the object suspends its physics depending on its nearest distance to any camera.

**Type:** boolean

### physicsCullingVelocity

Stop physics after the object stops.

**Type:** boolean

### logicCulling

True if the object suspends its logic and animation depending on its nearest distance to any camera.

**Type:** boolean

### logicCullingComponents

No Suspend execution of object components.

**Type:** boolean

### physicsCullingRadius

Suspend object's physics if this radius is smaller than its nearest distance to any camera
and `physicsCulling` set to `True`.

**Type:** float

### logicCullingRadius

Suspend object's logic and animation if this radius is smaller than its nearest distance to any camera
and `logicCulling` set to `True`.

**Type:** float

### ~~position~~

The object's position. [x, y, z] On write: local position, on read: world position

:::danger[Deprecated use :data:`localPosition` and :data:`worldPosition`.]

:::

**Type:** `mathutils.Vector`

### ~~orientation~~

The object's orientation. 3x3 Matrix. You can also write a Quaternion or Euler vector. On write: local orientation, on read: world orientation

:::danger[Deprecated use :data:`localOrientation` and :data:`worldOrientation`.]

:::

**Type:** `mathutils.Matrix`

### ~~scaling~~

The object's scaling factor. [sx, sy, sz] On write: local scaling, on read: world scaling

:::danger[Deprecated use :data:`localScale` and :data:`worldScale`.]

:::

**Type:** `mathutils.Vector`

### localOrientation

The object's local orientation. 3x3 Matrix. You can also write a Quaternion or Euler vector.

**Type:** `mathutils.Matrix`

### worldOrientation

The object's world orientation. 3x3 Matrix.

**Type:** `mathutils.Matrix`

### localScale

The object's local scaling factor. [sx, sy, sz]

**Type:** `mathutils.Vector`

### worldScale

The object's world scaling factor. [sx, sy, sz]

**Type:** `mathutils.Vector`

### localPosition

The object's local position. [x, y, z]

**Type:** `mathutils.Vector`

### worldPosition

The object's world position. [x, y, z]

**Type:** `mathutils.Vector`

### localTransform

The object's local space transform matrix. 4x4 Matrix.

**Type:** `mathutils.Matrix`

### worldTransform

The object's world space transform matrix. 4x4 Matrix.

**Type:** `mathutils.Matrix`

### linearVelocity

Linear velocity. Legacy name: reading it gives the local velocity (as `localLinearVelocity`) but setting it sets the world velocity (as `worldLinearVelocity`). Prefer the explicit names. Raises AttributeError on an object without a physics controller.

**Type:** `mathutils.Vector`

### angularVelocity

Angular velocity. Legacy name: reading it gives `localAngularVelocity` but setting it sets `worldAngularVelocity`. Prefer the explicit names. Raises AttributeError on an object without a physics controller.

**Type:** `mathutils.Vector`

### activitycullingdistance

Distance used by the scene's activity culling for this object (read-only).

**Type:** float (read only)

### animationEventManager

The animation event manager of this object, or None when it has none (read-only).

**Type:** KX_AnimationEventManager or None (read only)

### anisotropicFriction

True when anisotropic friction is enabled on the physics controller. False when the object has no physics controller.

**Type:** boolean

### anisotropicFrictionCoefficients

Friction coefficients [x, y, z] used when `anisotropicFriction` is on. Each value must be zero or above.

**Type:** `mathutils.Vector`

### hiddenFromCamera

The camera this object is hidden from, or None.

**Type:** KX_Camera or None

### parentRecursive

The parent, its parent and so on up to the root (read-only).

**Type:** list of `KX_GameObject` (read only)

### particles

The GPU particle system of this object, or None when it has none (read-only).

**Type:** KX_ParticleSystem or None (read only)

### particlesMix

The second (mix) particle system of this object, or None (read-only).

**Type:** KX_ParticleSystem or None (read only)

### passIndex

Object pass index, 0..32767, sent to the material shaders together with the object.

**Type:** int

### isDeformable

True if Physics > Deform is enabled on this object (read-only).

**Type:** boolean (read only)

### fragments

Name of the group of fragments created when the object breaks. Destruction panel: setting it on an object that is not destructible raises AttributeError.

**Type:** string or None

### burstSpeed

Speed in m/s at which fragments fly apart, 0..1000. Destruction panel: setting it on an object that is not destructible raises AttributeError.

**Type:** float

### debrisLifetime

Seconds the fragments stay, 0..3600. Destruction panel: setting it on an object that is not destructible raises AttributeError.

**Type:** float

### useBreakOnCollision

The object breaks when it is hit hard enough (see `breakImpulse`). Destruction panel: setting it on an object that is not destructible raises AttributeError.

**Type:** boolean

### useInheritVelocity

Fragments inherit the velocity of the object. Destruction panel: setting it on an object that is not destructible raises AttributeError.

**Type:** boolean

### impactImpulse

Impulse that makes an explosive object explode on impact, 0..100000. Explosive panel: setting it on an object that is not explosive raises AttributeError.

**Type:** float

### useExplodeOnImpact

The explosive object explodes when hit with `impactImpulse`. Explosive panel: setting it on an object that is not explosive raises AttributeError.

**Type:** boolean

### useChainReaction

The blast sets off other explosive objects. Explosive panel: setting it on an object that is not explosive raises AttributeError.

**Type:** boolean

### dentImpulse

Impulse that dents the object, 0..100000. Deform panel: setting it on an object that is not deformable raises AttributeError.

**Type:** float

### useDentOnCollision

The object dents when hit with `dentImpulse`. Deform panel: setting it on an object that is not deformable raises AttributeError.

**Type:** boolean

### bendAxis

Axis the object bends around: 'X', 'Y' or 'Z'. Deform panel: setting it on an object that is not deformable raises AttributeError.

**Type:** string

### bendAngle

Bend angle in radians, 0..pi. Deform panel: setting it on an object that is not deformable raises AttributeError.

**Type:** float

### bendMaxAngle

Largest bend angle in radians, 0..pi. Deform panel: setting it on an object that is not deformable raises AttributeError.

**Type:** float

### decal

Object used as the decal stamped on dents. Deform panel: setting it on an object that is not deformable raises AttributeError.

**Type:** KX_GameObject or None

### decalSize

Size of the decal, 0.001..1000. Deform panel: setting it on an object that is not deformable raises AttributeError.

**Type:** float

### decalLife

Seconds a decal stays, 0..100000. Deform panel: setting it on an object that is not deformable raises AttributeError.

**Type:** float

### maxDecals

Maximum number of decals on the object, 1..1000. Deform panel: setting it on an object that is not deformable raises AttributeError.

**Type:** int

### localLinearVelocity

The object's local linear velocity. [x, y, z]

**Type:** `mathutils.Vector`

### worldLinearVelocity

The object's world linear velocity. [x, y, z]

**Type:** `mathutils.Vector`

### localAngularVelocity

The object's local angular velocity. [x, y, z]

**Type:** `mathutils.Vector`

### worldAngularVelocity

The object's world angular velocity. [x, y, z]

**Type:** `mathutils.Vector`

### gravity

The object's gravity. [x, y, z]

**Type:** `mathutils.Vector`

### net

The network side of this object (read-only). Each read returns a new small wrapper around the object,
defined in `Range.network`. It has:

* `id`: the network id, `0` when the object is not replicated.
* `replicated`: `True` when `id` is not `0`.
* `owner`: the owner client id, or `None` (same as `Range.network.owner(obj)`).
* `isOwner`: `True` when this peer owns the object.
* `call(name, *args)`: calls a registered RPC with this object as target (same as `Range.network.call(name, *args, obj=obj)`).
* `predict(fn)`: same as `Range.network.predict(obj, fn)`.

Importing `Range.network` happens on each read, so keep the result in a variable inside loops.

**Type:** ObjectNet

### timeOffset

adjust the slowparent delay at runtime.

**Type:** float

### state

the game object's state bitmask, using the first 30 bits, one bit must always be set.

**Type:** int

### meshes

a list meshes for this object.

**Type:** list of `KX_Mesh`

:::note
Most objects use only 1 mesh.
:::

:::note
Changes to this list will not update the KX_GameObject.
:::

### batchGroup

The object batch group containing the batched mesh.

**Type:** `KX_BatchGroup`

### sensors

a sequence of `SCA_ISensor` objects with string/index lookups and iterator support.

**Type:** list

:::note
This attribute is experimental and may be removed (but probably wont be).
:::

:::note
Changes to this list will not update the KX_GameObject.
:::

### controllers

a sequence of `SCA_IController` objects with string/index lookups and iterator support.

**Type:** list of `SCA_ISensor`

:::note
This attribute is experimental and may be removed (but probably wont be).
:::

:::note
Changes to this list will not update the KX_GameObject.
:::

### actuators

a list of `SCA_IActuator` with string/index lookups and iterator support.

**Type:** list

:::note
This attribute is experemental and may be removed (but probably wont be).
:::

:::note
Changes to this list will not update the KX_GameObject.
:::

### attrDict

get the objects internal python attribute dictionary for direct (faster) access.

**Type:** dict

### components

All python components.

**Type:** `EXP_ListValue` of `KX_PythonComponent`'s

### children

direct children of this object, (read-only).

**Type:** `EXP_ListValue` of `KX_GameObject`'s

### childrenRecursive

all children of this object including children's children, (read-only).

**Type:** `EXP_ListValue` of `KX_GameObject`'s

### life

The number of frames until the object ends, assumes one frame is 1/50 second (read-only).

**Type:** float

### debug

If true, the object's debug properties will be displayed on screen.

**Type:** boolean

### debugRecursive

If true, the object's and children's debug properties will be displayed on screen.

**Type:** boolean

### currentLodLevel

The index of the level of detail (LOD) currently used by this object (read-only).

**Type:** int

### lodLevelMax

Highest level of detail (LOD) index this object may switch to; -1 (default) means no limit. Farther levels
are skipped while it is set, e.g. a ragdoll character keeps a mesh level instead of a sitting impostor card.

**Type:** int (-1 to 255)

### lodManager

Return the lod manager of this object.
Needed to access to lod manager to set attributes of levels of detail of this object.
The lod manager is shared between instance objects and can be changed to use the lod levels of an other object.
If the lod manager is set to `None` the object's mesh backs to the mesh of the previous first lod level.

**Type:** `KX_LodManager`

### isDestructible

True if Physics > Destruction is enabled on this object, also for objects on an inactive layer (read-only).

**Type:** boolean

### isExplosive

True if Physics > Explosive is enabled on this object, also for objects on an inactive layer (read-only).

**Type:** boolean

### breakImpulse

The impulse that breaks this destructible object, from a collision or from `KX_Scene.explode`.
Starts with the panel's Break Impulse; changing it affects only this instance.
Reads 0.0 on objects that are not destructible, and setting it on them raises AttributeError.

**Type:** float

### fuse

Seconds left before this explosive object detonates. The fuse counts from the moment the object enters
the game (scene start or `KX_Scene.addObject`). 0.0 means no fuse; setting a value lights it.
Setting it on an object that is not explosive raises AttributeError.

**Type:** float

### explosionRadius

Radius of the blast of this explosive object, in meters. Like every attribute of the
Explosive panel below, setting it on an object that is not explosive raises AttributeError.

**Type:** float

### explosionForce

Impulse of the blast at its center; it falls to 0 at `explosionRadius`.

**Type:** float

### upBias

Extra upward push of the blast (0 to 5), so objects fly up instead of sliding on the floor.

**Type:** float

### useOcclusion

Static geometry between the blast and an object shields it.

**Type:** bool

### explosionEffect

Object of an inactive layer added at the blast (fire, smoke, a sound). It must be an object of the scene file.

**Type:** `KX_GameObject` or None

### effectLife

Seconds `explosionEffect` lives (0 = until its own logic removes it).

**Type:** float

### useParticleExplosion

Built-in GPU particle explosion (core, smoke and debris) at the blast.

**Type:** bool

### particleSize

Size preset of the particle explosion: `'TINY'`, `'SMALL'`, `'MEDIUM'`, `'LARGE'` or `'HUGE'`.
It also scales the ground mark.

**Type:** str

### particleStyle

What the particle explosion is made of: `'FIRE'`, `'ELECTRIC'`, `'CONCRETE'` or `'WATER'`.
Setting it resets `fireColor`, `smokeColor` and `sparkColor` to the colors of the style.

**Type:** str

### fireColor

Tint of the core of the particle explosion (white = the natural colors of the style).

**Type:** Vector((r, g, b))

### smokeColor

Color of the smoke (dust cloud, mist) of the particle explosion when it is born.

**Type:** Vector((r, g, b))

### sparkColor

Color of the sparks (debris, droplets) of the particle explosion.

**Type:** Vector((r, g, b))

### fireAmount

How many core particles, relative to the size preset (0 to 4, 0 = none).

**Type:** float

### smokeAmount

How much smoke, relative to the size preset (0 to 4, 0 = none).

**Type:** float

### sparkAmount

How many sparks, relative to the size preset (0 to 4, 0 = none).

**Type:** float

### smokeDuration

How long the smoke lasts, relative to the style (0.2 to 4).

**Type:** float

### blastSpeed

How hard the particles are thrown out, relative to the size preset (0.2 to 4).

**Type:** float

### useLightFlash

A point light flashes at the blast (one light shared by the whole scene).

**Type:** bool

### flashStrength

Strength of the flash, as a multiplier of the size preset (0 to 10). 0 means not set: the flash then uses the color and strength of the explosion style.

**Type:** float

### flashDuration

Duration of the flash, as a multiplier of the size preset (0.1 to 10).

**Type:** float

### useGroundMark

Paint the material of `groundMark` on the static surface under the blast.

**Type:** bool

### useMarkNearby

With `useGroundMark`: also paint a smaller mark on the objects around the blast (12 closest).

**Type:** bool

### groundMark

Mesh object of an inactive layer whose material is the ground mark. It must be an object of the scene file.

**Type:** `KX_GameObject` or None

### markSize

Size of the ground mark, relative to `particleSize` (0.1 to 4).

**Type:** float

### markLife

Seconds the ground mark stays (0 = forever).

**Type:** float

### onBreak

A list of functions called when this object breaks, with the arguments `(object, fragments)`.
They run right after the fragments enter the scene, before any explosion pushes them.
Callbacks set on an object of an inactive layer are copied to every object added from it.

**Type:** list of functions and/or methods

```python

def on_break(obj, fragments):
    print('%s broke into %d pieces' % (obj.name, len(fragments)))

controller.owner.onBreak.append(on_break)
```

### onExplode

A list of functions called when this object explodes, with the arguments `(object, position)`.
On an object that is both destructible and explosive, they run after `onBreak`.
Callbacks set on an object of an inactive layer are copied to every object added from it.

**Type:** list of functions and/or methods

### onDent

A list of functions called when this deformable object dents (collision, explosion or
`dent`), with the arguments `(object, point, impulse)`: world hit point (the blast center
for an explosion) and hit strength, e.g. to play a metal sound or spawn sparks there.
Callbacks set on an object of an inactive layer are copied to every object added from it.

**Type:** list of functions and/or methods

### endObject()

Delete this object, can be used in place of the EndObject Actuator.

The actual removal of the object from the scene is delayed.

```python

# A collectible: count it and remove it.
if "Player" in obj.scene.objects and obj.getDistanceTo(obj.scene.objects["Player"]) < 1.0:
    Range.logic.globalDict["coins"] = Range.logic.globalDict.get("coins", 0) + 1
    obj.endObject()
```

### shatter(origin=None, burst=None)

Break this destructible object now, replacing it by the pieces of its Fragments group.
On an object that is also explosive, it detonates as well.

- **`origin`**: The point the pieces fly away from, the object's position by default.
  - type: 3D Vector
- **`burst`**: The speed given to the pieces away from origin, the panel's Burst Speed by default.
  - type: float

**Returns:** The new pieces, an empty list if the object is not destructible or has already broken.

**Return type:** list of `KX_GameObject`

### detonate()

Make this explosive object explode now: a blast like `KX_Scene.explode` with the panel's settings,
the Effect object, and the removal of the object. A destructible explosive breaks as well.

**Returns:** False if the object is not explosive or has already exploded.

**Return type:** boolean

### dent(point, direction, impulse)

Dent this deformable object (Deformation panel) as a hit of the given strength: the vertices within
the panel's Radius of point move along direction (into the object) by
(impulse - Dent Impulse) * Depth, limited by Max Depth. Only this instance changes, other objects
sharing the mesh keep their shape.

- **`point`**: hit point in world space.
  - type: 3D vector
- **`direction`**: hit direction in world space, flipped to point into the object.
  - type: 3D vector
- **`impulse`**: hit strength (N*s), compared with Dent Impulse.
  - type: float

**Returns:** False if the object is not deformable, the impulse is too weak or no vertex moved.

**Return type:** boolean

### resetDent()

Restore the shape of a dented object.

**Returns:** False if the object was never dented.

**Return type:** boolean

### replaceMesh(mesh, useDisplayMesh=True, usePhysicsMesh=False)

Replace the mesh of this object with a new mesh. This works the same was as the actuator.

- **`mesh`**: mesh to replace or the meshes name.
  - type: `MeshProxy` or string
- **`useDisplayMesh`**: when enabled the display mesh will be replaced (optional argument).
  - type: boolean
- **`usePhysicsMesh`**: when enabled the physics mesh will be replaced (optional argument).
  - type: boolean

### setVisible(visible[, recursive])

Sets the game object's visible flag.

- **`visible`**: the visible state to set.
  - type: boolean
- **`recursive`**: optional argument to set all childrens visibility flag too, defaults to False if no value passed.
  - type: boolean

### setOcclusion(occlusion[, recursive])

Sets the game object's occlusion capability.

- **`occlusion`**: the state to set the occlusion to.
  - type: boolean
- **`recursive`**: optional argument to set all childrens occlusion flag too, defaults to False if no value passed.
  - type: boolean

### alignAxisToVect(vect, axis=2, factor=1.0)

Aligns any of the game object's axis along the given vector.

- **`vect`**: a vector to align the axis.
  - type: 3D vector
- **`axis`**: The axis you want to align * 0: X axis * 1: Y axis * 2: Z axis
  - type: integer
- **`factor`**: Only rotate a feaction of the distance to the target vector (0.0 - 1.0)
  - type: float

### getAxisVect(vect)

Returns the axis vector rotates by the object's worldspace orientation.
This is the equivalent of multiplying the vector by the orientation matrix.

- **`vect`**: a vector to align the axis.
  - type: 3D Vector

**Returns:** The vector in relation to the objects rotation.

**Return type:** 3d vector.

### applyMovement(movement[, local])

Sets the game object's movement.

- **`movement`**: movement vector.
  - type: 3D Vector
- **`local`**:  * False: get the "global" movement ie: relative to world orientation. * True: get the "local" movement ie: relative to object orientation. Default to False if not passed.
- **`local`**: boolean

```python

# Move 0.1 units along the object's own Y axis (its front), once per call.
obj.applyMovement((0.0, 0.1, 0.0), True)
```

### applyRotation(rotation[, local])

Sets the game object's rotation.

- **`rotation`**: rotation vector.
  - type: 3D Vector
- **`local`**:  * False: get the "global" rotation ie: relative to world orientation. * True: get the "local" rotation ie: relative to object orientation. Default to False if not passed.
- **`local`**: boolean

```python

import math

# Turn 2 degrees around the object's Z axis, once per call. Angles are in radians.
obj.applyRotation((0.0, 0.0, math.radians(2.0)), True)
```

### applyForce(force[, local])

Sets the game object's force.

This requires a dynamic object.

- **`force`**: force vector.
  - type: 3D Vector
- **`local`**:  * False: get the "global" force ie: relative to world orientation. * True: get the "local" force ie: relative to object orientation. Default to False if not passed.
  - type: boolean

### applyTorque(torque[, local])

Sets the game object's torque.

This requires a dynamic object.

- **`torque`**: torque vector.
  - type: 3D Vector
- **`local`**:  * False: get the "global" torque ie: relative to world orientation. * True: get the "local" torque ie: relative to object orientation. Default to False if not passed.
  - type: boolean

### getLinearVelocity([local])

Gets the game object's linear velocity.

This method returns the game object's velocity through it's center of mass, ie no angular velocity component.

- **`local`**:  * False: get the "global" velocity ie: relative to world orientation. * True: get the "local" velocity ie: relative to object orientation. Default to False if not passed.
  - type: boolean

**Returns:** the object's linear velocity.

**Return type:** Vector((vx, vy, vz))

### setLinearVelocity(velocity[, local])

Sets the game object's linear velocity.

This method sets game object's velocity through it's center of mass,
ie no angular velocity component.

This requires a dynamic object.

- **`velocity`**: linear velocity vector.
  - type: 3D Vector
- **`local`**:  * False: get the "global" velocity ie: relative to world orientation. * True: get the "local" velocity ie: relative to object orientation. Default to False if not passed.
  - type: boolean

```python

# Dynamic or rigid body object: move forward at 5 units per second
# and keep the vertical velocity, so gravity still acts.
velocity = obj.getLinearVelocity(True)
obj.setLinearVelocity((0.0, 5.0, velocity.z), True)
```

### getAngularVelocity([local])

Gets the game object's angular velocity.

- **`local`**:  * False: get the "global" velocity ie: relative to world orientation. * True: get the "local" velocity ie: relative to object orientation. Default to False if not passed.
  - type: boolean

**Returns:** the object's angular velocity.

**Return type:** Vector((vx, vy, vz))

### setAngularVelocity(velocity[, local])

Sets the game object's angular velocity.

This requires a dynamic object.

- **`velocity`**: angular velocity vector.
  - type: boolean
- **`local`**:  * False: get the "global" velocity ie: relative to world orientation. * True: get the "local" velocity ie: relative to object orientation. Default to False if not passed.

### getVelocity([point])

Gets the game object's velocity at the specified point.

Gets the game object's velocity at the specified point, including angular
components.

- **`point`**: optional point to return the velocity for, in local coordinates, defaults to (0, 0, 0) if no value passed.
  - type: 3D Vector

**Returns:** the velocity at the specified point.

**Return type:** Vector((vx, vy, vz))

### getReactionForce()

Gets the game object's reaction force.

The reaction force is the force applied to this object over the last simulation timestep.
This also includes impulses, eg from collisions.

**Returns:** the reaction force of this object.

**Return type:** Vector((fx, fy, fz))

:::note
This is not implimented at the moment.
:::

### applyImpulse(point, impulse[, local])

Applies an impulse to the game object.

This will apply the specified impulse to the game object at the specified point.
If point != position, applyImpulse will also change the object's angular momentum.
Otherwise, only linear momentum will change.

- **`point`**: the point to apply the impulse to (in world or local coordinates)
  - type: point [ix, iy, iz] the point to apply the impulse to (in world or local coordinates)
- **`impulse`**: impulse vector.
  - type: 3D Vector
- **`local`**:  * False: get the "global" impulse ie: relative to world coordinates with world orientation. * True: get the "local" impulse ie: relative to local coordinates with object orientation. Default to False if not passed.
  - type: boolean

### setDamping(linear_damping, angular_damping)

Sets both the :py`linearDamping` and :py`angularDamping` simultaneously. This is more efficient than setting both properties individually.

- **`linear_damping`**: Linear ("translational") damping factor.
  - type: float ∈ [0, 1]
- **`angular_damping`**: Angular ("rotational") damping factor.
  - type: float ∈ [0, 1]

### suspendPhysics([freeConstraints])

Suspends physics for this object.

- **`freeConstraints`**: When set to `True` physics constraints used by the object are deleted. Else when `False` (the default) constraints are restored when restoring physics.
  - type: bool

### restorePhysics()

Resumes physics for this object. Also reinstates collisions.

### suspendDynamics([ghost])

Suspends dynamics physics for this object.

- **`ghost`**: When set to `True`, collisions with the object will be ignored, similar to the "ghost" checkbox in Blender. When `False` (the default), the object becomes static but still collide with other objects.
  - type: bool

:::tip
:py:attr:`isSuspendDynamics` allows you to inspect whether the object is in a suspended state.
:::

### restoreDynamics()

Resumes dynamics physics for this object. Also reinstates collisions; the object will no longer be a ghost.

:::note
The objects linear velocity will be applied from when the dynamics were suspended.
:::

### enableRigidBody()

Enables rigid body physics for this object.

Rigid body physics allows the object to roll on collisions.

### disableRigidBody()

Disables rigid body physics for this object.

### setParent(parent, compound=True, ghost=True)

Sets this object's parent.
Control the shape status with the optional compound and ghost parameters:

In that case you can control if it should be ghost or not:

- **`parent`**: new parent object.
  - type: `KX_GameObject`
- **`compound`**: whether the shape should be added to the parent compound shape. * True: the object shape should be added to the parent compound shape. * False: the object should keep its individual shape.
  - type: boolean
- **`ghost`**: whether the object should be ghost while parented. * True: if the object should be made ghost while parented. * False: if the object should be solid while parented.
  - type: boolean

:::note
If the object type is sensor, it stays ghost regardless of ghost parameter
:::

### removeParent()

Removes this objects parent.

### getPhysicsId()

Returns the user data object associated with this game object's physics controller.

### getPropertyNames()

Gets a list of all property names.

**Returns:** All property names for this object.

**Return type:** list

### getBoundBoxSize()

Size of the bounding box (`cullingBox`) along the object's own axes, with its world scale.

**Returns:** width, depth and height.

**Return type:** `mathutils.Vector`

### getBoundBoxCorners(space='WORLD')

The 8 corners of the bounding box. Corner `i` uses the max X when bit 0 is set, max Y for bit 1
and max Z for bit 2, so `[0]` is the minimum corner and `[7]` the maximum one.

- **`space`**: `'WORLD'` (positions in the world), `'OFFSET'` (from `worldPosition`, with rotation and scale) or `'LOCAL'` (object space, without scale).
  - type: string

**Return type:** list of `mathutils.Vector`

The `'WORLD'` corners can be passed straight to
`boxInsideFrustum` to test if the object is in the camera view.

### getBoundBoxVolume()

Compatibility with Range 1.x scripts: returns `[volume, corner1, ..., corner8]`. The volume uses
the world scale and the corners are the `'OFFSET'` ones of `getBoundBoxCorners`, so
`obj.worldPosition + box[i]` is a corner in the world.

**Return type:** list

### getDistanceTo(other)

- **`other`**: a point or another `KX_GameObject` to measure the distance to.
  - type: `KX_GameObject` or list [x, y, z]

**Returns:** distance to another object or point.

**Return type:** float

```python

player = obj.scene.objects["Player"]
if obj.getDistanceTo(player) < 2.0:
    print("close enough")
```

### getWaterHeight(x, y)

World height of this object's water surface at the world point (x, y), waves included. For floating
objects. Call it on the object with the water material. It follows the wave formula, not the mesh
faces (a few centimeters apart on a coarse grid), and ignores holes or an irregular outline.

- **`x`**: world X.
  - type: float
- **`y`**: world Y.
  - type: float

**Returns:** the height, or None outside the water or when the object has no water material.

**Return type:** float

### getVectTo(other)

Returns the vector and the distance to another object or point.
The vector is normalized unless the distance is 0, in which a zero length vector is returned.

- **`other`**: a point or another `KX_GameObject` to get the vector and distance to.
  - type: `KX_GameObject` or list [x, y, z]

**Returns:** (distance, globalVector(3), localVector(3))

**Return type:** 3-tuple (float, 3-tuple (x, y, z), 3-tuple (x, y, z))

```python

target = obj.scene.objects["Player"]
distance, direction, local_direction = obj.getVectTo(target)

if distance > 1.0:
    obj.alignAxisToVect(direction, 1, 0.1)       # turn the Y axis towards the target
    obj.alignAxisToVect((0.0, 0.0, 1.0), 2, 1.0)  # and stay upright
    obj.applyMovement((0.0, 0.05, 0.0), True)
```

### rayCastTo(other, dist=0, prop="")

Look towards another point/object and find first object hit within dist that matches prop.

The ray is always casted from the center of the object, ignoring the object itself.
The ray is casted towards the center of another object or an explicit [x, y, z] point.
Use rayCast() if you need to retrieve the hit point

- **`other`**: [x, y, z] or object towards which the ray is casted
  - type: `KX_GameObject` or 3-tuple
- **`dist`**: max distance to look (can be negative => look behind); 0 or omitted => detect up to other
  - type: float
- **`prop`**: property name that object must have; can be omitted => detect any object
  - type: string

**Returns:** the first object hit or None if no object or object does not match prop

**Return type:** `KX_GameObject`

```python

# Line of sight: the first thing hit up to the player must be the player.
player = obj.scene.objects["Player"]
if obj.rayCastTo(player) == player:
    print("I can see the player")
```

### rayCast(objto, objfrom=None, dist=0, prop="", face=False, xray=False, poly=0, mask=0xFFFF)

Look from a point/object to another point/object and find first object hit within dist that matches prop.
if poly is 0, returns a 3-tuple with object reference, hit point and hit normal or (None, None, None) if no hit.
if poly is 1, returns a 4-tuple with in addition a `KX_PolyProxy` as 4th element.
if poly is 2, returns a 5-tuple with in addition a 2D vector with the UV mapping of the hit point as 5th element.

```python

# shoot along the axis gun-gunAim (gunAim should be collision-free)
obj, point, normal = gun.rayCast(gunAim, None, 50)
if obj:
   # do something
   pass
```

The face parameter determines the orientation of the normal.

* 0 => hit normal is always oriented towards the ray origin (as if you casted the ray from outside)
* 1 => hit normal is the real face normal (only for mesh object, otherwise face has no effect)

The ray has X-Ray capability if xray parameter is 1, otherwise the first object hit (other than self object) stops the ray.
The prop and xray parameters interact as follow.

* prop off, xray off: return closest hit or no hit if there is no object on the full extend of the ray.
* prop off, xray on : idem.
* prop on, xray off: return closest hit if it matches prop, no hit otherwise.
* prop on, xray on : return closest hit matching prop or no hit if there is no object matching prop on the full extend of the ray.

The `KX_PolyProxy` 4th element of the return tuple when poly=1 allows to retrieve information on the polygon hit by the ray.
If there is no hit or the hit object is not a static mesh, None is returned as 4th element.

The ray ignores collision-free objects and faces that dont have the collision flag enabled, you can however use ghost objects.

- **`objto`**: [x, y, z] or object to which the ray is casted
  - type: `KX_GameObject` or 3-tuple
- **`objfrom`**: [x, y, z] or object from which the ray is casted; None or omitted => use self object center
  - type: `KX_GameObject` or 3-tuple or None
- **`dist`**: max distance to look (can be negative => look behind); 0 or omitted => detect up to to
  - type: float
- **`prop`**: property name that object must have; can be omitted or "" => detect any object
  - type: string
- **`face`**: normal option: 1=>return face normal; 0 or omitted => normal is oriented towards origin
  - type: integer
- **`xray`**: X-ray option: 1=>skip objects that don't match prop; 0 or omitted => stop on first object
  - type: integer
- **`poly`**: polygon option: 0, 1 or 2 to return a 3-, 4- or 5-tuple with information on the face hit. * 0 or omitted: return value is a 3-tuple (object, hitpoint, hitnormal) or (None, None, None) if no hit * 1: return value is a 4-tuple and the 4th element is a `KX_PolyProxy` or None if no hit or the object doesn't use a mesh collision shape. * 2: return value is a 5-tuple and the 5th element is a 2-tuple (u, v) with the UV mapping of the hit point or None if no hit, or the object doesn't use a mesh collision shape, or doesn't have a UV mapping.
  - type: integer
- **`mask`**: collision mask: The collision mask (16 layers mapped to a 16-bit integer) is combined with each object's collision group, to hit only a subset of the objects in the scene. Only those objects for which `collisionGroup & mask` is true can be hit.
  - type: bitfield

**Returns:** (object, hitpoint, hitnormal) or (object, hitpoint, hitnormal, polygon) or (object, hitpoint, hitnormal, polygon, hituv). * object, hitpoint and hitnormal are None if no hit. * polygon is valid only if the object is valid and is a static object, a dynamic object using mesh collision shape or a soft body object, otherwise it is None * hituv is valid only if polygon is valid and the object has a UV mapping, otherwise it is None

**Return type:**  * 3-tuple (`KX_GameObject`, 3-tuple (x, y, z), 3-tuple (nx, ny, nz)) * or 4-tuple (`KX_GameObject`, 3-tuple (x, y, z), 3-tuple (nx, ny, nz), `KX_PolyProxy`) * or 5-tuple (`KX_GameObject`, 3-tuple (x, y, z), 3-tuple (nx, ny, nz), `KX_PolyProxy`, 2-tuple (u, v))

:::note
The ray ignores the object on which the method is called. It is casted from/to object center or explicit [x, y, z] points.
:::

### collide(obj)

Test if this object collides object `obj`.

- **`obj`**: the object to test collision with
  - type: string or `KX_GameObject`

**Returns:** (collide, points) * collide, True if this object collides object `obj` * points, contact point data of the collision or None

**Return type:** 2-tuple (boolean, list of `KX_CollisionContactPoint` or None)

### setCollisionMargin(margin)

Set the objects collision margin.

- **`margin`**: the collision margin distance in blender units.
  - type: float

:::note
If this object has no physics controller (a physics ID of zero), this function will raise RuntimeError.
:::

### sendMessage(subject, body="", to="")

Sends a message.

- **`subject`**: The subject of the message
  - type: string
- **`body`**: The body of the message (optional)
  - type: string
- **`to`**: The name of the object to send the message to (optional)
  - type: string

```python

# Only the object named "Door" receives it, through a Message sensor.
obj.sendMessage("open", "", "Door")
```

### reinstancePhysicsMesh(gameObject, meshObject, dupli)

Updates the physics system with the changed mesh.

If no arguments are given the physics mesh will be re-created from the first mesh assigned to the game object.

- **`gameObject`**: optional argument, set the physics shape from this gameObjets mesh.
  - type: string, `KX_GameObject` or None
- **`meshObject`**: optional argument, set the physics shape from this mesh.
  - type: string, `MeshProxy` or None
- **`dupli`**: optional argument, duplicate the physics shape.
  - type: boolean

**Returns:** True if reinstance succeeded, False if it failed.

**Return type:** boolean

:::note
If this object has instances the other instances will be updated too.
:::

:::note
The gameObject argument has an advantage that it can convert from a mesh with modifiers applied (such as the Subdivision Surface modifier).
:::

:::caution
Only triangle mesh and convex hull type objects are supported currently.
:::

:::caution
If the object is a part of a compound object it will fail (parent or child)
:::

:::caution
Rebuilding the physics mesh can be slow, running many times per second will give a performance hit.
:::

:::caution
Duplicate the physics mesh can use much more memory, use this option only for duplicated meshes else use :py`replacePhysicsShape`.
:::

### replacePhysicsShape(gameObject)

Replace the current physics shape.

- **`gameObject`**: set the physics shape from this gameObjets.
  - type: string, `KX_GameObject`

**Returns:** True if replace succeeded, False if it failed.

**Return type:** boolean

:::caution
Triangle mesh shapes are not supported.
:::

### get(key[, default])

Return the value matching key, or the default value if its not found.
- **`key`**: the matching key
  - type: string
- **`default`**: optional default value is the key isn't matching, defaults to None if no value passed.

**Returns:** The key value or a default.

### playAction(name, start_frame, end_frame, layer=0, priority=0, blendin=0, play_mode=KX_ACTION_MODE_PLAY, layer_weight=0.0, ipo_flags=0, speed=1.0, blend_mode=KX_ACTION_BLEND_BLEND)

Plays an action.

- **`name`**: the name of the action
  - type: string
- **`start`**: the start frame of the action
  - type: float
- **`end`**: the end frame of the action
  - type: float
- **`layer`**: the layer the action will play in (actions in different layers are added/blended together)
  - type: integer
- **`priority`**: only play this action if there isn't an action currently playing in this layer with a higher (lower number) priority
  - type: integer
- **`blendin`**: the amount of blending between this animation and the previous one on this layer
  - type: float
- **`play_mode`**: the play mode
  - type: one of `these constants`
- **`layer_weight`**: how much of the previous layer to use for blending
  - type: float
- **`ipo_flags`**: flags for the old IPO behaviors (force, etc)
  - type: int bitfield
- **`speed`**: the playback speed of the action as a factor (1.0 = normal speed, 2.0 = 2x speed, etc)
  - type: float
- **`blend_mode`**: how to blend this layer with previous layers
  - type: one of `these constants`

```python

import Range

# Loop "Walk" (frames 1 to 24) while W is held. Calling it again every frame
# with the same settings does not restart the action.
if Range.logic.keyboard.inputs[Range.events.WKEY].active:
    obj.playAction("Walk", 1, 24, play_mode=Range.logic.KX_ACTION_MODE_LOOP, blendin=4)
else:
    obj.stopAction()
```

### stopAction([layer])

Stop playing the action on the given layer.

- **`layer`**: The layer to stop playing, defaults to 0 if no value passed.
  - type: integer

### getActionFrame([layer])

Gets the current frame of the action playing in the supplied layer.

- **`layer`**: The layer that you want to get the frame from, defaults to 0 if no value passed.
  - type: integer

**Returns:** The current frame of the action

**Return type:** float

### getActionName([layer])

Gets the name of the current action playing in the supplied layer.

- **`layer`**: The layer that you want to get the action name from, defaults to 0 if no value passed.
  - type: integer

**Returns:** The name of the current action

**Return type:** string

### setActionFrame(frame[, layer])

Set the current frame of the action playing in the supplied layer.

- **`layer`**: The layer where you want to set the frame, default to 0 if no value passed.
  - type: integer
- **`frame`**: The frame to set the action to
  - type: float

### isPlayingAction([layer])

Checks to see if there is an action playing in the given layer.

- **`layer`**: The layer to check for a playing action, defaults to 0 if no value passed.
  - type: integer

**Returns:** Whether or not the action is playing

**Return type:** boolean

### playNLA(speed=1.0, loop=True)

Plays the NLA tracks of an armature, like the NLA Editor does. Muted tracks and strips are skipped,
Solo is respected and the tracks are blended from the bottom up (Replace and Add, influence, blend
in/out, repeat, scale, reverse and extrapolation). Actions played with `playAction` are
blended on top of the NLA result.

Calling it again while the NLA is playing with the same arguments keeps it going, so it can be
called every frame.

Not supported yet: transition and meta strips, Subtract/Multiply modes (played as Replace),
strip time curves and NLA on objects that are not armatures.

- **`speed`**: Playback speed (1.0 = scene animation frame rate, 0.0 = stopped, use `setNLAFrame`; negative plays backwards from the last frame).
  - type: float
- **`loop`**: Restart from the first strip after the last one ends, else hold the last frame.
  - type: boolean

**Returns:** True when the NLA started (the object is an armature with at least one strip).

**Return type:** boolean

### stopNLA()

Stops the NLA playback. The armature keeps its current pose.

### isPlayingNLA()

**Returns:** True while the NLA is playing (False after a non-looping NLA reached its end).

**Return type:** boolean

### getNLAFrame()

**Returns:** The current NLA frame.

**Return type:** float

### setNLAFrame(frame)

Jumps the NLA to the given frame, clamped to the range of the strips.

- **`frame`**: The NLA frame.
  - type: float

### addDebugProperty (name[, debug])

Adds a single debug property to the debug list.

- **`name`**: name of the property that added to the debug list.
  - type: string
- **`debug`**: the debug state, default to True is no value passed.
  - type: boolean

### lookAt(vect, axis=2, factor=1.0)

Aligns an axis of the object to a direction. A factor of 0 or less does nothing and a factor above 1 counts as 1.

- **`vect`**: direction to look at
  - type: Vector
- **`axis`**: axis to align, 0 X, 1 Y, 2 Z
  - type: int
- **`factor`**: how much of the way to turn, 0..1
  - type: float

### getTurnTo(other)

Gets the local vector from this object to another point or object.

- **`other`**: target
  - type: Vector or KX_GameObject

**Return type:** Vector

### getCurvePoints(world=True)

Samples the first spline of a curve object. Empty when the object is not a curve.

- **`world`**: world space, or local space when False
  - type: boolean

**Return type:** list of Vectors

### suspendAnimations()

Suspends the actions of this object. Does nothing when it never played an action.

### resumeAnimations()

Resumes the actions suspended by `suspendAnimations`.

### setHalfAnimations(value)

Updates the animations of this object only every other frame.

- **`value`**: True to enable
  - type: boolean

### setActionLayerSpeed(layer, speed=0.0)

Changes the speed of an action layer.

- **`layer`**: layer index
  - type: int
- **`speed`**: new speed
  - type: float

### setActionLayerWeight(layer, layerWeight=0.0)

Changes the weight of an action layer.

- **`layer`**: layer index
  - type: int
- **`layerWeight`**: new weight
  - type: float

### play_take(name)

Plays what a Rec Play take recorded of this object.

- **`name`**: name of the take, see `KX_Scene.takes`
  - type: string

**Return type:** boolean

**Returns:** False if the take recorded nothing of this object

### is_playing_take()

True while a Rec Play take moves this object.

**Return type:** boolean

### stop_take()

Stops the take of this object and gives it back to its logic and physics.

### strikeLightning(bolt=True)

A lightning strike now inside the area of this Empty (Object Data > Lightning). Raises TypeError when the object is not a lightning emitter.

- **`bolt`**: False gives a flash in the cloud only
  - type: boolean

### setCcdMotionThreshold(value)

Sets the continuous collision detection motion threshold.

- **`value`**: 0.0 .. 200.0
  - type: float

### setCcdSweptSphereRadius(value)

Sets the radius of the swept sphere used by continuous collision detection.

- **`value`**: 0.0 .. 200.0
  - type: float

### getVehicle()

The vehicle constraint of this object.

**Return type:** KX_VehicleWrapper or None

### setVehicleMaxRPM(value)

Sets the maximum engine RPM of the vehicle preset.

- **`value`**: RPM
  - type: float

### getVehicleMaxRPM()

Maximum engine RPM.

**Return type:** float

### setVehicleMaxTorque(value)

Sets the maximum engine torque of the vehicle preset.

- **`value`**: torque
  - type: float

### getVehicleMaxTorque()

Maximum engine torque.

**Return type:** float

### setVehicleGearRatios(ratios)

Sets the gear ratios.

- **`ratios`**: finite numbers
  - type: list of float

### getVehicleGearRatios()

The gear ratios.

**Return type:** tuple of float

### getVehicleGearboxType()

The gearbox type of the vehicle preset.

**Return type:** int

### getVehicleSteeringWheel()

The steering wheel object, searched first among the children of this object.

**Return type:** KX_GameObject or None

### setSoftVolume(value)

Soft body: volume.

- **`value`**: 0.0 .. 1.0
  - type: float

The soft body methods below write the Bullet soft body configuration of this object and do nothing without a physics controller.

### setSoftLinearStiffness(value)

Soft body: linear stiffness.

- **`value`**: float in 0.0 .. 1.0
  - type: float

### setSoftAngularStiffness(value)

Soft body: angular stiffness.

- **`value`**: float in 0.0 .. 1.0
  - type: float

### setSoftVsRigidHardness(value)

Soft body: hardness against rigid bodies (cluster only).

- **`value`**: float in 0.0 .. 1.0
  - type: float

### setSoftVsKineticHardness(value)

Soft body: hardness against kinematic bodies (cluster only).

- **`value`**: float in 0.0 .. 1.0
  - type: float

### setSoftVsSoftHardness(value)

Soft body: hardness against other soft bodies (cluster only).

- **`value`**: float in 0.0 .. 1.0
  - type: float

### setSoftVsRigidImpulseSplitCluster(value)

Soft body: impulse split against rigid bodies (cluster only).

- **`value`**: float in 0.0 .. 1.0
  - type: float

### setSoftVsKineticImpulseSplitCluster(value)

Soft body: impulse split against kinematic bodies (cluster only).

- **`value`**: float in 0.0 .. 1.0
  - type: float

### setSoftVsSoftImpulseSplitCluster(value)

Soft body: impulse split against soft bodies (cluster only).

- **`value`**: float in 0.0 .. 1.0
  - type: float

### setSoftDampingCoefficient(value)

Soft body: damping coefficient. Not range checked; Bullet expects 0.0 .. 1.0.

- **`value`**: float
  - type: float

### setSoftDynamicFrictionCoefficient(value)

Soft body: dynamic friction coefficient. Not range checked; Bullet expects 0.0 .. 1.0.

- **`value`**: float
  - type: float

### setSoftPoseMatchingCoefficient(value)

Soft body: pose matching coefficient. Not range checked; Bullet expects 0.0 .. 1.0.

- **`value`**: float
  - type: float

### setSoftRigidContactsHardness(value)

Soft body: rigid contacts hardness. Not range checked; Bullet expects 0.0 .. 1.0.

- **`value`**: float
  - type: float

### setSoftKineticContactsHardness(value)

Soft body: kinetic contacts hardness. Not range checked; Bullet expects 0.0 .. 1.0.

- **`value`**: float
  - type: float

### setSoftContactsHardness(value)

Soft body: soft contacts hardness. Not range checked; Bullet expects 0.0 .. 1.0.

- **`value`**: float
  - type: float

### setSoftAnchorsHardness(value)

Soft body: anchors hardness. Not range checked; Bullet expects 0.0 .. 1.0.

- **`value`**: float
  - type: float

### setSoftVelocitiesCorrectionFactor(value)

Soft body: velocities correction factor (Baumgarte). The value is not range checked.

- **`value`**: float
  - type: float

### setSoftDragCoefficient(value)

Soft body: drag coefficient (0 and above). The value is not range checked.

- **`value`**: float
  - type: float

### setSoftLiftCoefficient(value)

Soft body: lift coefficient (0 and above). The value is not range checked.

- **`value`**: float
  - type: float

### setSoftPressureCoefficient(value)

Soft body: pressure coefficient. The value is not range checked.

- **`value`**: float
  - type: float

### setSoftVolumeConversationCoefficient(value)

Soft body: volume conversation coefficient (0 and above). The value is not range checked.

- **`value`**: float
  - type: float

### setSoftPoseMatching(value)

Soft body: enables pose (shape) matching.

- **`value`**: True to enable
  - type: boolean

### setSoftVelocitySolverIterations(value)

Soft body: number of iterations of the velocity solver. The value is not range checked.

- **`value`**: number of iterations
  - type: int

### setSoftPositionSolverIterations(value)

Soft body: number of iterations of the position solver. The value is not range checked.

- **`value`**: number of iterations
  - type: int

### setSoftDriftSolverIterations(value)

Soft body: number of iterations of the drift solver. The value is not range checked.

- **`value`**: number of iterations
  - type: int

### setSoftClusterSolverIterations(value)

Soft body: number of iterations of the cluster solver. The value is not range checked.

- **`value`**: number of iterations
  - type: int

