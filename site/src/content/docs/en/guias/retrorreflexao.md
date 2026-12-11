---
title: "Retroreflection: road signs, tape and reflective vests"
description: "A material that sends light back toward where it came from, like road signs, stickers and reflective fabric."
---

Road signs, vest stripes and reflective tape have something in common: when the light comes from near the viewer (a car's headlights, for example), they **shine brightly**; from the side, they look like ordinary paint. That is **retroreflection**: the surface sends the light back toward its source.

![Signs and vest at night: Retroreflection on at the top, the same materials with it off at the bottom](../../../../assets/guias/retrorreflexao_placas.png)

At the top, materials with **Retroreflection** on; at the bottom, the same materials with it off. The white ball in the corner marks the light, next to the camera.

## How to turn it on

**Classic scene material:** in **Properties > Material**, in the **Specular** panel, set:

| Option | What it does |
|---|---|
| **Retroreflection** | Strength of the returned highlight. **0 turns it off.** Up to 1 it gradually takes over the normal specular highlight; above 1 it gets stronger. |
| **Width** | Angle, in degrees, between the lamp and the eye where the highlight falls to half. Default 25. A small value gives a highlight that only shows when the light is very close to the camera. |

**Node material (Principled BSDF):** the same strength and width are in **Material > Game Settings > Rendering** (they only appear if the node tree has a Principled BSDF). The Principled node also gets a **Retroreflection Mask** input (0 to 1): plug a texture into it to say **where** the material reflects. That is how an orange vest has reflective stripes only, with a single material.

## How the highlight behaves

- The highlight **comes out in the material color** and is strongest when the light is **next to the camera**. That is why the night example uses a lamp attached to the camera, like a headlight.
- It works with direct light (Point, Spot, Sun). Ambient light does not retroreflect.
- **Metallic 0:** a new material starts with Metallic 0.5, and the metallic reflection competes with the return. For signs and vests, set Metallic to 0.
- For the vest stripe to blow out to white, the example uses strength **18**. With the texture mask, **7** is enough (at 18 the grain of the stripe disappears into the white).

## Changing it during the game

Strength and width can be changed in game through the object's material:

```python
import Range

scene = Range.logic.getCurrentScene()
sign = scene.objects["Sign"]
mat = sign.meshes[0].materials[0]

mat.retroreflection = 0.0        # turn the effect off
mat.retroreflection = 6.0        # turn it back on
mat.retroreflectionAngle = 15.0  # narrower highlight
```

The attributes are in [`KX_BlenderMaterial`](../../api/types/kx_blendermaterial/#retroreflection). On a **Classic** material, the effect can only be changed in game if the material **starts above zero**; leave a small value (for example 0.01) if you want to turn it on and off by script.

## Limits

- Tested on Windows and Linux. Not tested yet on the Web and Android.
- In Classic, the **Area** lamp does not retroreflect, and a retroreflective material lit by it loses energy conservation. In the Principled BSDF, the Area lamp retroreflects like a point light.
- The engine uses a simple, single-evaluation model: it is not a physical simulation of micro-prisms.
