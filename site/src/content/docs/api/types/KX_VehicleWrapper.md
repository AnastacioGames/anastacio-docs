---
title: "KX_VehicleWrapper"
description: "Referência da classe Range.types.KX_VehicleWrapper"
---

Classe base: [`EXP_PyObjectPlus`](../exp_pyobjectplus/)

:::tip[Veja também]
[`KX_GameObject`](../../types/kx_gameobject/), [`Range.constraints`](../../modulos/constraints/), [`KX_CharacterWrapper`](../../types/kx_characterwrapper/)
:::



KX_VehicleWrapper

TODO - descrição

```python
# Cria um veículo com quatro rodas. Os objetos das rodas precisam estar em No Collision.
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
# Dirige a cada quadro.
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
# Ajusta a suspensão de cada roda.
for wheel in range(vehicle.getNumWheels()):
    vehicle.setSuspensionStiffness(20.0, wheel)
    vehicle.setSuspensionDamping(2.0, wheel)
    vehicle.setSuspensionCompression(4.0, wheel)
    vehicle.setTyreFriction(2.0, wheel)
```

### addWheel(wheel, attachPos, downDir, axleDir, suspensionRestLength, wheelRadius, hasSteering)

Adiciona uma roda ao veículo

- **`wheel`**: O objeto a usar como roda.
  - tipo: `KX_GameObject` or a `KX_GameObject` name
- **`attachPos`**: A posição onde prender a roda, relativa ao centro do objeto chassi.
  - tipo: vector of 3 floats
- **`downDir`**: O vetor de direção apontando para baixo, até onde o veículo deve colidir com o chão.
  - tipo: vector of 3 floats
- **`axleDir`**: O eixo em torno do qual a roda gira, relativo ao chassi.
  - tipo: vector of 3 floats
- **`suspensionRestLength`**: O comprimento da suspensão quando nenhuma força está sendo aplicada.
  - tipo: float
- **`wheelRadius`**: O raio da roda (metade do diâmetro).
  - tipo: float
- **`hasSteering`**: True se a roda deve virar com o volante; em geral usado nas rodas da frente.
  - tipo: boolean

### applyBraking(force, wheelIndex)

Aplica uma força de freio à roda indicada

- **`force`**: a força de freio
  - tipo: float
- **`wheelIndex`**: índice da roda em que a força deve ser aplicada
  - tipo: integer

### applyEngineForce(force, wheelIndex)

Aplica uma força de motor à roda indicada

- **`force`**: a força do motor
  - tipo: float
- **`wheelIndex`**: índice da roda em que a força deve ser aplicada
  - tipo: integer

### getConstraintId()

Pega o ID da constraint

**Retorna:** o id da constraint

**Tipo do retorno:** integer

### getConstraintType()

Devolve o tipo da constraint.

**Retorna:** tipo da constraint

**Tipo do retorno:** integer

### getNumWheels()

Devolve o número de rodas.

**Retorna:** o número de rodas deste veículo

**Tipo do retorno:** integer

### getWheelOrientationQuaternion(wheelIndex)

Devolve a orientação da roda como quaternion.

- **`wheelIndex`**: o índice da roda
  - tipo: integer

**Retorna:** TODO Descrição

**Tipo do retorno:** TODO - type should be quat as per method name but from the code it looks like a matrix

### getWheelPosition(wheelIndex)

Devolve a posição da roda indicada

- **`wheelIndex`**: o índice da roda
  - tipo: integer

**Retorna:** vetor de posição

**Tipo do retorno:** list[x, y, z]

### getWheelRotation(wheelIndex)

Devolve a rotação da roda indicada

- **`wheelIndex`**: o índice da roda
  - tipo: integer

**Retorna:** a rotação da roda

**Tipo do retorno:** float

### setRollInfluence(rollInfluece, wheelIndex)

Define a influência de rolagem da roda indicada. Quanto maior a influência, mais o veículo tende a capotar nas curvas.

- **`rollInfluece`**: a influência de rolagem da roda
  - tipo: float
- **`wheelIndex`**: o índice da roda
  - tipo: integer

### setSteeringValue(steering, wheelIndex)

Define o esterço da roda indicada

- **`steering`**: o esterço da roda
  - tipo: float
- **`wheelIndex`**: o índice da roda
  - tipo: integer

### setSuspensionCompression(compression, wheelIndex)

Define a compressão da roda indicada

- **`compression`**: a compressão da roda
  - tipo: float
- **`wheelIndex`**: o índice da roda
  - tipo: integer

### setSuspensionDamping(damping, wheelIndex)

Define o amortecimento da roda indicada

- **`damping`**: o amortecimento da roda
  - tipo: float
- **`wheelIndex`**: o índice da roda
  - tipo: integer

### setSuspensionStiffness(stiffness, wheelIndex)

Define a rigidez da roda indicada

- **`stiffness`**: a rigidez da roda
  - tipo: float
- **`wheelIndex`**: o índice da roda
  - tipo: integer

### setTyreFriction(friction, wheelIndex)

Define o atrito do pneu da roda indicada

- **`friction`**: o atrito do pneu
  - tipo: float
- **`wheelIndex`**: o índice da roda
  - tipo: integer

### rayMask

Define a máscara do ray cast.

**Tipo:** bitfield

### getCurrentSpeedKmh()

Velocidade atual em km/h.

**Tipo do retorno:** float

### getCurrentSpeedMps()

Velocidade atual em m/s.

**Tipo do retorno:** float

### getForwardVector()

A direção para a frente do veículo.

**Tipo do retorno:** `mathutils.Vector`

### getCoordinateSystem()

Os índices dos eixos (direita, cima, frente) do chassi.

**Tipo do retorno:** tuple of 3 ints

### setCoordinateSystem(rightIndex, upIndex, forwardIndex)

Define os eixos do chassi. Os três índices devem ser uma permutação de (0, 1, 2).

- **`rightIndex`**: índice do eixo
  - tipo: int
- **`upIndex`**: índice do eixo
  - tipo: int
- **`forwardIndex`**: índice do eixo
  - tipo: int

**Erro:** quando não são uma permutação de (0, 1, 2)

### resetSuspension()

Reinicia a suspensão do veículo.

### getWheelConfig(wheelIndex)

A configuração de uma roda.

- **`wheelIndex`**: índice da roda
  - tipo: int

**Tipo do retorno:** dict

**Retorna:** um dict com index, connectionPoint, downDirection, axleDirection, suspensionRestLength, wheelRadius, hasSteering e isDriveWheel

### getWheelState(wheelIndex)

O estado de uma roda no último passo de física.

- **`wheelIndex`**: índice da roda
  - tipo: int

**Tipo do retorno:** dict

**Retorna:** um dict com index, physicsTick, worldPosition, worldOrientation, rotation, isInContact, contactNormal, contactPoint, suspensionForce e hardPointWorld

### setWheelIsDriveWheel(wheelIndex, isDriveWheel)

Marca uma roda como roda motriz ou não.

- **`wheelIndex`**: índice da roda
  - tipo: int
- **`isDriveWheel`**: True para roda motriz
  - tipo: boolean

### setSuspensionRestLength(value, wheelIndex)

Enfileira um novo comprimento de repouso da suspensão para uma roda. O valor deve ser um número positivo.

- **`value`**: comprimento
  - tipo: float
- **`wheelIndex`**: índice da roda
  - tipo: int

### setWheelRadius(value, wheelIndex)

Enfileira um novo raio para uma roda. O valor deve ser um número positivo.

- **`value`**: raio
  - tipo: float
- **`wheelIndex`**: índice da roda
  - tipo: int

### savePreset(path)

Salva as configurações do veículo num arquivo de preset.

- **`path`**: caminho do arquivo
  - tipo: string

### loadPreset(path)

Carrega as configurações do veículo de um arquivo de preset.

- **`path`**: caminho do arquivo
  - tipo: string

### rebuildPreset(path, wheelObjects)

Cria um veículo substituto a partir de um arquivo de preset. O preset e os objetos de roda devem ter o mesmo número de rodas, e os objetos de roda devem ser objetos diferentes, sem controlador de física ou colisão ativo.

- **`path`**: caminho do arquivo de preset
  - tipo: string
- **`wheelObjects`**: um objeto por roda
  - tipo: sequence of KX_GameObject

**Erro:** quando o preset ou os objetos de roda não são válidos

**Erro:** quando o veículo substituto não pode ser criado ou validado

### constraint_id

Id da constraint do veículo (somente leitura).

**Tipo:** int (read only)

### constraint_type

Tipo da constraint, sempre a constraint de veículo (somente leitura).

**Tipo:** int (read only)

