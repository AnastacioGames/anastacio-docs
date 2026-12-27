---
title: "Agua: olas, espuma y buceo"
description: "Crear un mar, lago o piscina con el Water Shader, hacer flotar objetos y activar el efecto bajo el agua."
---

El **Water Shader** convierte un plano en agua: olas que mueven la malla, transparencia que se oscurece con la profundidad, reflejo del cielo, brillo del sol y espuma. No necesita texturas ni nodos.

![Mar al atardecer, con boyas, un muelle y espuma a su alrededor](../../../../assets/guias/agua_superficie.png)

:::note
Esta función llega en la próxima versión, después de la 0.7.4.
:::

## Crear el agua

1. En la 3D View, en modo Object, usa **Add > Water**. Aparece un plano con el material listo en el cursor 3D.
2. En el panel del operador, ajusta **Width** (tamaño, 16 por defecto) y **Segments** (divisiones, 64 por defecto).
3. Pulsa **P** para verlo en el juego.

Las olas mueven los vértices. En un plano grande, aumenta **Segments** (hasta 250) o las olas se verán cuadradas.

Para usar un plano tuyo, activa **Material > Water Shader** en su material y subdivide la malla.

## Ajustar el aspecto

Todo está en **Propiedades > Material > Water Shader**.

| Opción | Qué hace |
|---|---|
| **Quality** (arriba) | **Auto** (por defecto) usa el agua simple en móviles y tabletas y la completa en el ordenador. **Full** y **Simple** fijan una de ellas. |
| **Shallow Color** / **Deep Color** | Color en la parte poco profunda y en la profunda. |
| **Depth Height** | Profundidad a la que el agua llega al color profundo. Un valor bajo la hace más turbia. |
| **Light Roughness** | Bajo: brillo del sol fino. Alto: brillo extendido. |
| **Chromatic Aberration** | Separación de colores en la refracción. |
| **Reflection** | **Sky Only** (por defecto) refleja solo el cielo. **Planar 256/512/1024** refleja también los objetos. |
| **Normal Scale** / **Normal Strength** | Tamaño y fuerza de las ondulaciones pequeñas. |
| **Wave Height** / **Wave Speed** | Altura y velocidad de las olas. |
| **Wave Width** | Frecuencia de las olas: cuanto **mayor**, más olas y más cortas. |
| **Wave Steepness** | Lo puntiagudas que son las crestas. |
| **Edges** / **Crests** | Espuma donde el agua toca objetos y en lo alto de las olas. |
| **Foam Amount** / **Quality** (Foam) | Cantidad y detalle de la espuma. **Low** es la más barata. |
| **Caustics** | Dibujos de luz en el fondo. Empieza en 0 (desactivado). |

**Texturas opcionales:** en un material de agua, una imagen en la **primera** ranura de textura es el mapa de normales de las ondulaciones, y una en la **segunda** es el dibujo de las cáusticas.

## Bucear: el efecto bajo el agua

![Cámara bajo el agua, con niebla, cáusticas en el fondo y polvo](../../../../assets/guias/agua_submersa.png)

Activa **Enable Underwater** en el mismo panel. El agua gana un volumen debajo del plano, dibujado como alambre en la 3D View. Con la cámara dentro, la imagen cambia:

| Opción | Qué hace |
|---|---|
| **Volume Depth** | Hasta dónde baja el volumen. Pertenece al objeto, así que cada agua puede tener el suyo. 5 por defecto. |
| **Visibility Distance** | Distancia a la que casi todo se pierde en el agua. 12 por defecto. |
| **Water Effect** | Balanceo de la imagen. |
| **Water Dust** | Partículas flotando en el agua. |
| **Lens Drops** | Agua que escurre por la pantalla cuando la cámara sale. Solo en el juego. |
| **Custom Fog** | Usa otro color de niebla en lugar de Deep Color. |

:::tip
**Volume Depth** debe llegar hasta el fondo. Si la cámara baja más, el efecto se apaga.
:::

## Hacer flotar un objeto

`getWaterHeight(x, y)` devuelve la altura de la superficie en ese punto, con las olas incluidas. Fuera del área del plano devuelve `None`. Llámala en el **objeto del agua**.

Crea `boia.py`, registra `boia.Boia` como componente en el objeto que va a flotar (mira [Primer script](../primeiro-script/)) y elige el nombre del agua:

```python
import Range
from collections import OrderedDict


class Boia(Range.types.KX_PythonComponent):
    args = OrderedDict([
        ("Objeto del agua", "Water"),
        ("Altura extra", 0.0),
    ])

    def start(self, args):
        self.agua = self.object.scene.objects[args["Objeto del agua"]]
        self.extra = args["Altura extra"]

    def update(self):
        pos = self.object.worldPosition
        altura = self.agua.getWaterHeight(pos.x, pos.y)
        if altura is not None:
            self.object.worldPosition.z = altura + self.extra
```

El componente coloca el objeto justo a la altura de la ola. Úsalo con la física del objeto en **No Collision** o **Static**: en un objeto **Dynamic**, la gravedad se pelea con el script. La función está en [`KX_GameObject`](../../api/types/kx_gameobject/#getwaterheight).

## Rendimiento

- **Reflection: Planar** dibuja la escena una segunda vez. Deja **Sky Only** si no necesitas los objetos en el reflejo.
- En una GPU débil, cambia la **Quality** de la parte superior del panel a **Simple**: la espuma es más simple, sin el anillo alrededor de los objetos, y **Chromatic Aberration** deja de tener efecto. Usa también menos **Segments**.
- El agua fuera de la pantalla no paga el reflejo planar.

## Límites

- Probado en Windows, en la Web (Chrome) y en Android. Aún no se ha probado con pantalla dividida ni con cámara ortográfica.
- En el móvil el agua sigue siendo pesada: en un dispositivo con GPU Adreno 660, la escena de prueba quedó en unos 41 FPS con la superficie en pantalla en **Simple**, frente a unos 24 FPS en **Full**.
- En la Web, la primera carga puede tardar: en Chrome para Windows, preparar la escena de prueba con agua llevó unos 25 segundos.
- El agua es solo visual: no empuja objetos ni frena a quien nada. Eso queda para tu script.
- `getWaterHeight` sigue la fórmula de la ola. En una malla con pocas divisiones, la altura puede diferir unos centímetros de lo que se ve, y los agujeros de la malla se ignoran.
