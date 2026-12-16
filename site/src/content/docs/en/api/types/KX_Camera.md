---
title: "KX_Camera"
description: "Range.types.KX_Camera class reference"
---

Base class: [`KX_GameObject`](../kx_gameobject/)

:::tip[See also]
[`KX_Scene`](../../types/kx_scene/), [`KX_2DFilterManager`](../../types/kx_2dfiltermanager/), [`KX_GameObject`](../../types/kx_gameobject/), [`Range.render`](../../modulos/render/)
:::



A Camera object.

```python

# Pick the object under the mouse.
import Range

scene = Range.logic.getCurrentScene()
x, y = Range.logic.mouse.position

hit = scene.active_camera.getScreenRay(x, y, 100.0)

if hit is not None:
    print(hit.name)
```

```python

# Check whether an object is inside the view of the camera.
import Range

scene = Range.logic.getCurrentScene()
cam = scene.active_camera
enemy = scene.objects["Enemy"]

if cam.sphereInsideFrustum(enemy.worldPosition, 1.0) != cam.OUTSIDE:
    print("Enemy on screen")
```

```python

# Shake the camera for half a second, as in an explosion.
import Range

cam = Range.logic.getCurrentScene().active_camera
cam.shake(0.8, 0.5)
```

```python

# Zoom in by closing the field of view.
import Range

cam = Range.logic.getCurrentScene().active_camera
cam.fov = 30.0
```

```python

# Split screen: this camera takes the left half of the window.
import Range

cam = Range.logic.getCurrentController().owner
width = Range.render.getWindowWidth()
height = Range.render.getWindowHeight()

cam.useViewport = True
cam.setViewport(0, 0, width // 2, height)
```

### INSIDE

See `sphereInsideFrustum` and `boxInsideFrustum`

### INTERSECT

See `sphereInsideFrustum` and `boxInsideFrustum`

### OUTSIDE

See `sphereInsideFrustum` and `boxInsideFrustum`

### lens

The camera's lens value.

**Type:** float

### lodDistanceFactor

The factor to multiply distance to camera to adjust levels of detail.
A float < 1.0f will make the distance to camera used to compute
levels of detail decrease.

**Type:** float

### focusMode

Where the camera focuses: 0 Manual, 1 Object, 2 Property, 3 Auto (the object under the aim point, found by a physics ray). Clamped to 0..3. Default 0.

**Type:** int

### focusObject

Target of focus mode Object (the same object as the camera's `dof_object`).

**Type:** `KX_GameObject` or None

### focusProperty

Name of the game property used by focus mode Property: the nearest object whose property is true (a bool true or a number other than 0) is the target. At most 63 characters.

**Type:** string

### focusTarget

The object that is in focus this frame, or None.

**Type:** `KX_GameObject` or None (read only)

### focusPosition

World position of the focus point.

**Type:** `mathutils.Vector` (read only)

### focusDistance

Smoothed focus distance in meters, measured along the camera axis.

**Type:** float (read only)

### focusScreenPosition

Focus point on screen, 0..1 with Y from the top (like `getScreenPosition`).

**Type:** `mathutils.Vector` (read only)

### focusValid

True when there is a real focus target or point, False when the camera falls back to `focusManualDistance`.

**Type:** bool (read only)

### focusManualDistance

Focus distance in meters used by focus mode Manual and as fallback when there is no target. Minimum 0. It starts from the camera's own Focus Distance setting.

**Type:** float

### focusRange

Depth in meters that stays sharp around the focus point. Minimum 0, default 2.

**Type:** float

### focusSmooth

Seconds the focus distance takes to reach a new value. Range 0..10, default 0.2.

**Type:** float

### trackMode

Camera tracking: 0 Off, 1 Look At (the camera only rotates toward the target, smoothed), 2 Drone (Look At plus hover and banking in turns). Needs focus mode Object or Property. Clamped to 0..2, default 0.

**Type:** int

### trackSpeed

Seconds (time constant) the rotation takes to follow the target; the same speed at any frame rate. Range 0..10, default 0.25.

**Type:** float

### trackLimit

Maximum angle in radians from the camera's own orientation. 0 means no limit. Range 0..3.1416.

**Type:** float

### trackDeadzone

Fraction of the screen around the center inside which the camera does not rotate. Range 0..0.5, default 0.

**Type:** float

### trackScreenOffset

Where the target sits on screen, (0, 0) being the center; a negative Y puts the target lower. Each value in -0.5..0.5.

**Type:** list of 2 floats

### droneAmplitude

Strength of the hover motion in Drone mode. Range 0..20, default 1.

**Type:** float

### droneFrequency

Frequency of the hover motion in Drone mode. Range 0..20, default 1.

**Type:** float

### trackBank

How much the camera rolls in turns in Drone mode. Range 0..5, default 0.3.

**Type:** float

### trackOrientation

The orientation that is drawn: the base orientation plus tracking plus the shake roll. `worldOrientation` is not changed by tracking.

**Type:** `mathutils.Matrix` (read only)

### gazeDirection

World direction the camera looks at, including head tracking and tracking. Use it with `getScreenRay`-style ray casts for gaze aiming.

**Type:** `mathutils.Vector` (read only)

### useDof

Enables the Depth of Field effect (bokeh).

**Type:** bool

### useSpeedBlur

Enables the radial Speed Blur, which grows with the camera speed.

**Type:** bool

### useDirectionalBlur

Enables the blur in the direction in which the camera turns.

**Type:** bool

### useBlurProtect

Keeps the focus band (for example the car) out of Speed Blur and Directional Blur.

**Type:** bool

### useCatEye

Turns the bokeh disc into a cat's eye shape near the screen edges (needs `useDof`).

**Type:** bool

### useChromatic

Enables the chromatic aberration (color fringes at the edges).

**Type:** bool

### useChromaticSpeed

Makes the chromatic aberration grow with the camera speed.

**Type:** bool

### useVignette

Enables the vignette (dark corners) and the fisheye distortion.

**Type:** bool

### useShakeRoll

Makes the shake also roll the camera a little.

**Type:** bool

### useTrackUpLock

Keep Horizon: tracking does not roll the camera.

**Type:** bool

### dofQuality

Depth of Field quality: 0 Low (2 rings), 1 Medium (3 rings), 2 High (5 rings). Clamped to 0..2, default 1.

**Type:** int

### dofBlur

Maximum Depth of Field blur radius in pixels. Range 0..32, default 6.

**Type:** float

### speedBlurStrength

Strength of the Speed Blur. Range 0..2, default 0.5.

**Type:** float

### speedBlurMaxSpeed

Camera speed in m/s at which the Speed Blur reaches full strength. Range 0.1..1000, default 40.

**Type:** float

### speedOverride

A value of 0 or more replaces `cameraSpeed` in the Speed Blur and in the chromatic aberration; -1 goes back to the automatic speed.

**Type:** float

### cameraSpeed

Speed in m/s of the drawn camera, smoothed.

**Type:** float (read only)

### directionalBlurStrength

Strength of the Directional Blur. Range 0..2, default 0.5.

**Type:** float

### directionalBlurMax

Maximum length of the Directional Blur. Range 0..0.2, default 0.05.

**Type:** float

### catEyeStrength

Strength of the cat's eye bokeh. Range 0..1, default 0.5.

**Type:** float

### chromaticStrength

Strength of the chromatic aberration. Range 0..5, default 0.5.

**Type:** float

### vignetteStrength

Strength of the vignette. Range 0..1, default 0.4.

**Type:** float

### vignetteRadius

Radius of the vignette. Range 0..2, default 0.75.

**Type:** float

### fisheyeStrength

Fisheye distortion: positive is barrel, negative is pincushion. Range -1..1, default 0.

**Type:** float

### shakeAmplitude

Shake displacement: the lens shift is trauma squared times this amplitude. Range 0..0.5, default 0.02.

**Type:** float

### shakeFrequency

Frequency of the shake noise. Range 0..60, default 15.

**Type:** float

### shakeDecay

Trauma that is lost per second when `shake` was called without a duration. Range 0..20, default 1.5.

**Type:** float

### shakeTrauma

Current shake trauma, 0..1. It sums with the World earthquake.

**Type:** float (read only)

### fov

The camera's field of view value.

**Type:** float

### ortho_scale

The camera's view scale when in orthographic mode.

**Type:** float

### near

The camera's near clip distance.

**Type:** float

### far

The camera's far clip distance.

**Type:** float

### shift_x

The camera's horizontal shift.

**Type:** float

### shift_y

The camera's vertical shift.

**Type:** float

### perspective

True if this camera has a perspective transform, False for an orthographic projection.

**Type:** boolean

### frustum_culling

True if this camera is frustum culling.

**Type:** boolean

### activityCulling

True if this camera is used to compute object distance for object activity culling.

**Type:** boolean

### projection_matrix

This camera's 4x4 projection matrix.

:::note
This is the identity matrix prior to rendering the first frame (any Python done on frame 1).
:::

**Type:** 4x4 Matrix [[float]]

### projectionMatrixLeft

This camera's 4x4 left eye projection matrix.

:::note
This is the identity matrix prior to rendering the first frame (any Python done on frame 1).
:::

**Type:** 4x4 Matrix [[float]]

### projectionMatrixRight

This camera's 4x4 right eye projection matrix.

:::note
This is the identity matrix prior to rendering the first frame (any Python done on frame 1).
:::

**Type:** 4x4 Matrix [[float]]

### modelview_matrix

This camera's 4x4 model view matrix. (read-only).

**Type:** 4x4 Matrix [[float]]

:::note
This matrix is regenerated every frame from the camera's position and orientation. Also, this is the identity matrix prior to rendering the first frame (any Python done on frame 1).
:::

### camera_to_world

This camera's camera to world transform. (read-only).

**Type:** 4x4 Matrix [[float]]

:::note
This matrix is regenerated every frame from the camera's position and orientation.
:::

### world_to_camera

This camera's world to camera transform. (read-only).

**Type:** 4x4 Matrix [[float]]

:::note
Regenerated every frame from the camera's position and orientation.
:::

:::note
This is camera_to_world inverted.
:::

### useViewport

True when the camera is used as a viewport, set True to enable a viewport for this camera.

**Type:** boolean

### viewport

The viewport rectangle used for the last render of this camera, in pixels (read-only).
Ratios set in the editor are already resolved against the window.

**Type:** list [left, bottom, right, top]

### sphereInsideFrustum(centre, radius)

Tests the given sphere against the view frustum.

- **`centre`**: The centre of the sphere (in world coordinates.)
  - type: list [x, y, z]
- **`radius`**: the radius of the sphere
  - type: float

**Returns:** `INSIDE`, `OUTSIDE` or `INTERSECT`

**Return type:** integer

:::note
When the camera is first initialized the result will be invalid because the projection matrix has not been set.
:::

```python

from Range import logic
cont = logic.getCurrentController()
cam = cont.owner

# A sphere of radius 4.0 located at [x, y, z] = [1.0, 1.0, 1.0]
if (cam.sphereInsideFrustum([1.0, 1.0, 1.0], 4) != cam.OUTSIDE):
    # Sphere is inside frustum !
    # Do something useful !
else:
    # Sphere is outside frustum
```

### boxInsideFrustum(box)

Tests the given box against the view frustum.

- **`box`**: Eight (8) corner points of the box (in world coordinates), or a `KX_GameObject` to test its world bounding box.
  - type: list of lists or `KX_GameObject`

**Returns:** `INSIDE`, `OUTSIDE` or `INTERSECT`

:::note
When the camera is first initialized the result will be invalid because the projection matrix has not been set.
:::

```python

from Range import logic
cont = logic.getCurrentController()
cam = cont.owner

# Box to test...
box = []
box.append([-1.0, -1.0, -1.0])
box.append([-1.0, -1.0,  1.0])
box.append([-1.0,  1.0, -1.0])
box.append([-1.0,  1.0,  1.0])
box.append([ 1.0, -1.0, -1.0])
box.append([ 1.0, -1.0,  1.0])
box.append([ 1.0,  1.0, -1.0])
box.append([ 1.0,  1.0,  1.0])

if (cam.boxInsideFrustum(box) != cam.OUTSIDE):
  # Box is inside/intersects frustum !
  # Do something useful !
else:
  # Box is outside the frustum !
```

To test a game object, pass the object itself. It is the same as passing its world corners
from `getBoundBoxCorners`:

```python

if cam.boxInsideFrustum(obj) != cam.OUTSIDE:
    print(obj.name, "is visible (at least partly)")

# same result:
cam.boxInsideFrustum(obj.getBoundBoxCorners('WORLD'))
```

### pointInsideFrustum(point)

Tests the given point against the view frustum.

- **`point`**: The point to test (in world coordinates.)
  - type: 3D Vector

**Returns:** True if the given point is inside this camera's viewing frustum.

**Return type:** boolean

:::note
When the camera is first initialized the result will be invalid because the projection matrix has not been set.
:::

```python

from Range import logic
cont = logic.getCurrentController()
cam = cont.owner

# Test point [0.0, 0.0, 0.0]
if (cam.pointInsideFrustum([0.0, 0.0, 0.0])):
  # Point is inside frustum !
  # Do something useful !
else:
  # Box is outside the frustum !
```

### getCameraToWorld()

Returns the camera-to-world transform.

**Returns:** the camera-to-world transform matrix.

**Return type:** matrix (4x4 list)

### getWorldToCamera()

Returns the world-to-camera transform.

This returns the inverse matrix of getCameraToWorld().

**Returns:** the world-to-camera transform matrix.

**Return type:** matrix (4x4 list)

### setOnTop()

Set this cameras viewport ontop of all other viewport.

### setViewport(left, bottom, right, top)

Sets the region of this viewport on the screen in pixels.

Use `Range.render.getWindowHeight` and `Range.render.getWindowWidth` to calculate values relative to the entire display.

- **`left`**: left pixel coordinate of this viewport
  - type: integer
- **`bottom`**: bottom pixel coordinate of this viewport
  - type: integer
- **`right`**: right pixel coordinate of this viewport
  - type: integer
- **`top`**: top pixel coordinate of this viewport
  - type: integer

### getScreenPosition(object)

Gets the position of an object projected on screen space.

```python

# For an object in the middle of the screen, coord = [0.5, 0.5]
coord = camera.getScreenPosition(object)
```

- **`object`**: object name or list [x, y, z]
  - type: `KX_GameObject` or 3D Vector

**Returns:** the object's position in screen coordinates.

**Return type:** list [x, y]

### getScreenVect(x, y)

Gets the vector from the camera position in the screen coordinate direction.

- **`x`**: X Axis
  - type: float
- **`y`**: Y Axis
  - type: float

**Return type:** 3D Vector

**Returns:** The vector from screen coordinate.

```python

# Gets the vector of the camera front direction:
m_vect = camera.getScreenVect(0.5, 0.5)
```

### getScreenRay(x, y, dist, property="", xray=False, mask=0xFFFF)

Look towards a screen coordinate (x, y) and find first object hit within dist that matches prop.
The ray is similar to KX_GameObject->rayCastTo.

- **`x`**: X Axis
  - type: float
- **`y`**: Y Axis
  - type: float
- **`dist`**: max distance to look (can be negative => look behind); 0 or omitted => detect up to other
  - type: float
- **`property`**: property name that object must have; can be omitted => detect any object
  - type: string
- **`xray`**: the ray goes through objects without the property, like the X-Ray option of the Mouse sensor
  - type: boolean
- **`mask`**: collision mask, only objects of these collision groups are hit
  - type: bitfield

**Return type:** `KX_GameObject`

**Returns:** the first object hit or None if no object or object does not match prop

```python

# Gets an object with a property "wall" in front of the camera within a distance of 100:
target = camera.getScreenRay(0.5, 0.5, 100, "wall")
```

### shake(trauma, duration=0.0)

Adds camera shake, summed with the World earthquake.
With a duration the shake fades out over that time, otherwise it fades at `shakeDecay` per second.

- **`trauma`**: amount of shake to add, 0..1
  - type: float
- **`duration`**: seconds until the shake is gone, 0 to use `shakeDecay`
  - type: float

