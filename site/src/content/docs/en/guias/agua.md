---
title: "Water: waves, foam and diving"
description: "Make a sea, lake or pool with the Water Shader, make objects float and turn on the underwater effect."
---

The **Water Shader** turns a plane into water: waves that move the mesh, transparency that darkens with depth, sky reflection, sun highlights and foam. It needs no textures and no nodes.

![Sea at sunset, with buoys, a pier and foam around them](../../../../assets/guias/agua_superficie.png)

:::note
This feature arrives in the next version, after 0.7.4.
:::

## Create the water

1. In the 3D View, in Object mode, use **Add > Water**. A plane with the material ready appears at the 3D cursor.
2. In the operator panel, set **Width** (size, default 16) and **Segments** (divisions, default 64).
3. Press **P** to see it in the game.

The waves move the vertices. On a large plane, raise **Segments** (up to 250), or the waves will look blocky.

To use a plane of your own, turn on **Material > Water Shader** in its material and subdivide the mesh.

## Adjust the look

Everything is in **Properties > Material > Water Shader**.

| Option | What it does |
|---|---|
| **Quality** (at the top) | **Auto** (default) uses the simple water on phones and tablets and the full one on a computer. **Full** and **Simple** force one of them. |
| **Shallow Color** / **Deep Color** | Color in shallow and in deep water. |
| **Depth Height** | Depth at which the water reaches the deep color. A low value makes the water murkier. |
| **Light Roughness** | Low: tight sun highlight. High: spread highlight. |
| **Chromatic Aberration** | Color separation in the refraction. |
| **Reflection** | **Sky Only** (default) reflects only the sky. **Planar 256/512/1024** also reflects the objects. |
| **Normal Scale** / **Normal Strength** | Size and strength of the small ripples. |
| **Wave Height** / **Wave Speed** | Height and speed of the waves. |
| **Wave Width** | Frequency of the waves: the **higher** it is, the more and shorter the waves. |
| **Wave Steepness** | How pointed the crests are. |
| **Edges** / **Crests** | Foam where the water touches objects and on top of the waves. |
| **Foam Amount** / **Quality** (Foam) | Amount and detail of the foam. **Low** is the cheapest. |
| **Caustics** | Light patterns on the bottom. Starts at 0 (off). |

**Optional textures:** in a water material, an image in the **first** texture slot becomes the normal map of the ripples, and one in the **second** slot becomes the caustics pattern.

## Diving: the underwater effect

![Camera underwater, with fog, caustics on the bottom and dust](../../../../assets/guias/agua_submersa.png)

Turn on **Enable Underwater** in the same panel. The water gets a volume below the plane, drawn as a wireframe in the 3D View. With the camera inside it, the image changes:

| Option | What it does |
|---|---|
| **Volume Depth** | How deep the volume goes. It belongs to the object, so each water can have its own. Default 5. |
| **Visibility Distance** | Distance at which almost everything fades into the water. Default 12. |
| **Water Effect** | Swaying of the image. |
| **Water Dust** | Particles drifting in the water. |
| **Lens Drops** | Water running down the screen when the camera comes out. Game only. |
| **Custom Fog** | Uses another fog color instead of Deep Color. |

:::tip
**Volume Depth** must reach the bottom. If the camera goes below it, the effect turns off.
:::

## Make an object float

`getWaterHeight(x, y)` returns the height of the surface at that point, waves included. Outside the area of the plane it returns `None`. Call it on the **water object**.

Create `boia.py`, register `boia.Boia` as a component on the object that will float (see [First script](../primeiro-script/)) and choose the name of the water:

```python
import Range
from collections import OrderedDict


class Boia(Range.types.KX_PythonComponent):
    args = OrderedDict([
        ("Water object", "Water"),
        ("Extra height", 0.0),
    ])

    def start(self, args):
        self.agua = self.object.scene.objects[args["Water object"]]
        self.extra = args["Extra height"]

    def update(self):
        pos = self.object.worldPosition
        altura = self.agua.getWaterHeight(pos.x, pos.y)
        if altura is not None:
            self.object.worldPosition.z = altura + self.extra
```

The component places the object right at the wave height. Use it with the object physics set to **No Collision** or **Static**: on a **Dynamic** object, gravity fights the script. The function is in [`KX_GameObject`](../../api/types/kx_gameobject/#getwaterheight).

## Performance

- **Reflection: Planar** draws the scene a second time. Keep **Sky Only** if you do not need objects in the reflection.
- On a weak GPU, set the **Quality** at the top of the panel to **Simple**: the foam is simpler, without the ring around objects, and **Chromatic Aberration** has no effect. Use fewer **Segments** too.
- Water outside the screen does not pay for the planar reflection.

## Limits

- Tested on Windows, on the Web (Chrome) and on Android. Not yet tested with split screen or with an orthographic camera.
- Water is still heavy on phones: on a device with an Adreno 660 GPU, the test scene ran at about 41 FPS with the surface on screen in **Simple**, against about 24 FPS in **Full**.
- On the Web, the first load can be slow: in Chrome on Windows, preparing the test scene with water took about 25 seconds.
- The water is visual only: it does not push objects or slow down swimmers. That is up to your script.
- `getWaterHeight` follows the wave formula. On a mesh with few divisions the height can differ by a few centimeters from what you see, and holes in the mesh are ignored.
