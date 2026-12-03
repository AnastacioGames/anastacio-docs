---
title: "Color Grading (corrección de color)"
description: "Ajusta el ambiente de la imagen del juego: temperatura, saturación, contraste y tintes de sombras y luces."
---

:::note
Esta función llegó después de la versión 0.7.2 y saldrá en la próxima versión publicada.
:::

En la pestaña **Render**, en el panel **Post Processing Shaders**, la caja **Color Grading** (antes Tonemap) cambia el ambiente de la imagen. El resultado se ve en la vista 3D y en el juego.

## Cómo usarlo

1. Activa la caja **Color Grading**.
2. Elige el tipo de curva de tonemap. Para cambiar solo los colores, sin curva, elige **None**.
3. Ajusta los controles. Con los valores neutros la imagen queda igual.

| Control | Qué hace |
|---|---|
| **Exposure** y **Gamma** | claridad antes de la corrección |
| **Saturation** | intensidad del color (0 deja gris) |
| **Vibrance** | satura más los colores débiles que los fuertes |
| **Temperature** | negativo enfría (azul), positivo calienta (naranja) |
| **Contrast** | contraste alrededor del gris medio |
| **Gain** y **Grading Gamma** | brillo general y medios tonos |
| **Lift** | color añadido a las zonas oscuras |
| **Shadow / Midtone / Highlight Tint** | tinte de sombras, medios tonos y luces; el gris medio es neutro |
| **Tint Intensity** | fuerza de esos tres tintes |

Los archivos antiguos reciben valores neutros al abrirse, así que se ven igual.

## Preajustes en Compositing

Si armas la imagen con nodos, los preajustes **Grade: Warm**, **Grade: Cool** y **Grade: Desaturated** están en la franja de efectos del editor de Compositing.
