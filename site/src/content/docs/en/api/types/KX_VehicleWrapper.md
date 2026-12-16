---
title: "KX_VehicleWrapper"
description: "Range.types.KX_VehicleWrapper class reference"
---

Base class: [`EXP_PyObjectPlus`](../exp_pyobjectplus/)

:::tip[See also]
[`KX_GameObject`](../../types/kx_gameobject/), [`Range.constraints`](../../modulos/constraints/), [`KX_CharacterWrapper`](../../types/kx_characterwrapper/)
:::



KX_VehicleWrapper

TODO - description

```python
# Create a vehicle with four wheels. The wheel objects must be set to No Collision.
import Range
from Range import constraints

scene = Range.logic.getCurrentScene()
own = Range.logic.getCurrentController().owner

vehicle = constraints.createVehicle(own.getPhysicsId())
own["vehicle_id"] = vehicle.getConstraintId()

wheels = (
    ("WheelFL", (-1.0, 1.5, 0.0), True),
    ("WheelFR", (1.0, 1.5, 0.0), True),
    ("WheelRL", (-1.0, -1.5, 0.0), False),
    ("WheelRR", (1.0, -1.5, 0.0), False),
)

for name, position, steering in wheels:
    vehicle.addWheel(scene.objects[name], position, (0, 0, -1), (-1, 0, 0), 0.4, 0.5, steering)
```

```python
# Drive it every frame.
import Range
from Range import constraints

own = Range.logic.getCurrentController().owner
vehicle = constraints.getVehicleConstraint(own["vehicle_id"])
keys = Range.logic.keyboard.inputs

force = -800.0 if keys[Range.events.WKEY].active else 0.0
steer = 0.3 if keys[Range.events.AKEY].active else 0.0

for wheel in range(vehicle.getNumWheels()):
    vehicle.applyEngineForce(force, wheel)

vehicle.setSteeringValue(steer, 0)
vehicle.setSteeringValue(steer, 1)
print(vehicle.getCurrentSpeedKmh())
```

```python
# Adjust the suspension of each wheel.
for wheel in range(vehicle.getNumWheels()):
    vehicle.setSuspensionStiffness(20.0, wheel)
    vehicle.setSuspensionDamping(2.0, wheel)
    vehicle.setSuspensionCompression(4.0, wheel)
    vehicle.setTyreFriction(2.0, wheel)
```

### addWheel(wheel, attachPos, downDir, axleDir, suspensionRestLength, wheelRadius, hasSteering)

Add a wheel to the vehicle

- **`wheel`**: The object to use as a wheel.
  - type: `KX_GameObject` or a `KX_GameObject` name
- **`attachPos`**: The position to attach the wheel, relative to the chassis object center.
  - type: vector of 3 floats
- **`downDir`**: The direction vector pointing down to where the vehicle should collide with the floor.
  - type: vector of 3 floats
- **`axleDir`**: The axis the wheel rotates around, relative to the chassis.
  - type: vector of 3 floats
- **`suspensionRestLength`**: The length of the suspension when no forces are being applied.
  - type: float
- **`wheelRadius`**: The radius of the wheel (half the diameter).
  - type: float
- **`hasSteering`**: True if the wheel should turn with steering, typically used in front wheels.
  - type: boolean

### applyBraking(force, wheelIndex)

Apply a braking force to the specified wheel

- **`force`**: the brake force
  - type: float
- **`wheelIndex`**: index of the wheel where the force needs to be applied
  - type: integer

### applyEngineForce(force, wheelIndex)

Apply an engine force to the specified wheel

- **`force`**: the engine force
  - type: float
- **`wheelIndex`**: index of the wheel where the force needs to be applied
  - type: integer

### getConstraintId()

Get the constraint ID

**Returns:** the constraint id

**Return type:** integer

### getConstraintType()

Returns the constraint type.

**Returns:** constraint type

**Return type:** integer

### getNumWheels()

Returns the number of wheels.

**Returns:** the number of wheels for this vehicle

**Return type:** integer

### getWheelOrientationQuaternion(wheelIndex)

Returns the wheel orientation as a quaternion.

- **`wheelIndex`**: the wheel index
  - type: integer

**Returns:** TODO Description

**Return type:** TODO - type should be quat as per method name but from the code it looks like a matrix

### getWheelPosition(wheelIndex)

Returns the position of the specified wheel

- **`wheelIndex`**: the wheel index
  - type: integer

**Returns:** position vector

**Return type:** list[x, y, z]

### getWheelRotation(wheelIndex)

Returns the rotation of the specified wheel

- **`wheelIndex`**: the wheel index
  - type: integer

**Returns:** the wheel rotation

**Return type:** float

### setRollInfluence(rollInfluece, wheelIndex)

Set the specified wheel's roll influence.
The higher the roll influence the more the vehicle will tend to roll over in corners.

- **`rollInfluece`**: the wheel roll influence
  - type: float
- **`wheelIndex`**: the wheel index
  - type: integer

### setSteeringValue(steering, wheelIndex)

Set the specified wheel's steering

- **`steering`**: the wheel steering
  - type: float
- **`wheelIndex`**: the wheel index
  - type: integer

### setSuspensionCompression(compression, wheelIndex)

Set the specified wheel's compression

- **`compression`**: the wheel compression
  - type: float
- **`wheelIndex`**: the wheel index
  - type: integer

### setSuspensionDamping(damping, wheelIndex)

Set the specified wheel's damping

- **`damping`**: the wheel damping
  - type: float
- **`wheelIndex`**: the wheel index
  - type: integer

### setSuspensionStiffness(stiffness, wheelIndex)

Set the specified wheel's stiffness

- **`stiffness`**: the wheel stiffness
  - type: float
- **`wheelIndex`**: the wheel index
  - type: integer

### setTyreFriction(friction, wheelIndex)

Set the specified wheel's tyre friction

- **`friction`**: the tyre friction
  - type: float
- **`wheelIndex`**: the wheel index
  - type: integer

### rayMask

Set ray cast mask.

**Type:** bitfield

### getCurrentSpeedKmh()

Current speed in km/h.

**Return type:** float

### getCurrentSpeedMps()

Current speed in m/s.

**Return type:** float

### getForwardVector()

The forward direction of the vehicle.

**Return type:** `mathutils.Vector`

### getCoordinateSystem()

The (right, up, forward) axis indices of the chassis.

**Return type:** tuple of 3 ints

### setCoordinateSystem(rightIndex, upIndex, forwardIndex)

Sets the chassis axes. The three indices must be a permutation of (0, 1, 2).

- **`rightIndex`**: axis index
  - type: int
- **`upIndex`**: axis index
  - type: int
- **`forwardIndex`**: axis index
  - type: int

**Raises:** when they are not a permutation of (0, 1, 2)

### resetSuspension()

Resets the suspension of the vehicle.

### getWheelConfig(wheelIndex)

The configuration of a wheel.

- **`wheelIndex`**: index of the wheel
  - type: int

**Return type:** dict

**Returns:** a dict with index, connectionPoint, downDirection, axleDirection, suspensionRestLength, wheelRadius, hasSteering and isDriveWheel

### getWheelState(wheelIndex)

The state of a wheel from the last physics tick.

- **`wheelIndex`**: index of the wheel
  - type: int

**Return type:** dict

**Returns:** a dict with index, physicsTick, worldPosition, worldOrientation, rotation, isInContact, contactNormal, contactPoint, suspensionForce and hardPointWorld

### setWheelIsDriveWheel(wheelIndex, isDriveWheel)

Marks a wheel as a drive wheel or not.

- **`wheelIndex`**: index of the wheel
  - type: int
- **`isDriveWheel`**: True for a drive wheel
  - type: boolean

### setSuspensionRestLength(value, wheelIndex)

Queues a new suspension rest length for a wheel. The value must be a positive number.

- **`value`**: length
  - type: float
- **`wheelIndex`**: index of the wheel
  - type: int

### setWheelRadius(value, wheelIndex)

Queues a new radius for a wheel. The value must be a positive number.

- **`value`**: radius
  - type: float
- **`wheelIndex`**: index of the wheel
  - type: int

### savePreset(path)

Saves the vehicle settings to a preset file.

- **`path`**: file path
  - type: string

### loadPreset(path)

Loads the vehicle settings from a preset file.

- **`path`**: file path
  - type: string

### rebuildPreset(path, wheelObjects)

Builds a replacement vehicle from a preset file. The preset and the wheel objects must have the same number of wheels, and the wheel objects must be different objects without an active physics or collision controller.

- **`path`**: preset file path
  - type: string
- **`wheelObjects`**: one object per wheel
  - type: sequence of KX_GameObject

**Raises:** when the preset or the wheel objects are not valid

**Raises:** when the replacement vehicle cannot be created or validated

### constraint_id

Id of the vehicle constraint (read-only).

**Type:** int (read only)

### constraint_type

Constraint type, always the vehicle constraint (read-only).

**Type:** int (read only)

