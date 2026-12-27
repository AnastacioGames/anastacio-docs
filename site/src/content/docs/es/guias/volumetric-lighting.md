---
title: "Volumetric Lighting: luz visible en el aire"
description: "Conos de luz en las farolas, halos en las linternas y rayos de sol, como si el aire tuviera polvo."
---

**Volumetric Lighting** hace que la luz de las lámparas se vea en el aire, como en un escenario con humo o una farola en una noche húmeda. Es un efecto de pantalla: lo activas una vez en la escena y vale para todas las lámparas.

![Tres farolas y una linterna: arriba con Volumetric Lighting activado, abajo la misma escena sin él](../../../../assets/guias/volumetric_ligado_desligado.png)

Arriba, con el efecto; abajo, la misma escena sin él. En la farola del medio, la tabla **corta el cono de luz**.

:::note
Esta función llega en la próxima versión, después de la 0.7.4.
:::

## Cómo activarlo

1. Abre **Propiedades > Render** y el panel **Post Processing**.
2. Marca la casilla en la fila **Volumetric Lighting**.
3. El icono de cámara de la misma fila muestra u oculta el efecto en la 3D View. En el juego siempre aparece.

## Qué hace cada lámpara

| Lámpara | Efecto |
|---|---|
| **Point** | Un halo alrededor de la lámpara. El tamaño es fijo; el color y **Energy** cambian la fuerza. |
| **Spot** | El cono de luz. Sigue la **Distance**, el ángulo y la suavidad del borde de la lámpara. |
| **Sun** | Claridad en el aire y rayos de sol entre los objetos. Solo cuenta el Sun más fuerte de la escena. |
| **Area** y **Hemi** | No tienen este efecto. |

Para que un objeto corte el cono del Spot o forme rayos con el Sun, activa la **sombra** de la lámpara. En el Spot, el tipo de sombra **Variance** no corta el cono; usa otro. El halo del Point no tiene sombra.

## Ajustes

| Opción | Por defecto | Qué hace |
|---|---|---|
| **Volumetric Steps** | 16 | Muestras por rayo en los Spot y el Sun. Más es más suave y cuesta más. |
| **Max Point Lights** | 8 | Cuántos Point brillan a la vez (hasta 16). |
| **Point Light Intensity** | 2 | Fuerza del halo. |
| **Max Spot Lights** | 8 | Cuántos Spot brillan a la vez (hasta 8). |
| **Spot Light Intensity** | 2 | Fuerza del cono. |
| **Sun Intensity** | 1 | Fuerza del Sun. **0 apaga** solo el Sun. |
| **Sun Distance** | 100 | Hasta qué distancia de la cámara el Sun ilumina el aire. |

Si hay más lámparas que el máximo, ganan las más fuertes y cercanas a la cámara.

:::tip
¿El cono se ve granulado? Sube **Volumetric Steps** por encima de **32**: a partir de ahí se desactiva el ruido aleatorio y el cono queda mucho más liso, con un coste mayor. Dentro de las sombras pueden verse franjas leves; más pasos las reducen.
:::

## Cambiarlo durante el juego

El efecto sigue a la lámpara en cada fotograma: apagarla, cambiar su color o moverla cambia también el brillo.

```python
import Range

scene = Range.logic.getCurrentScene()
farola = scene.objects["Spot"]

farola.energy = 0.0   # apaga la luz y el cono
farola.energy = 2.5   # la enciende de nuevo
```

Los ajustes del panel se eligen en el editor. No se pueden cambiar con Python en el juego.

## ¿Volumetric Lighting o Fog - Volumetric?

- **Volumetric Lighting** (Render > Post Processing): solo el brillo de las lámparas. Bueno para farolas, faros y linternas.
- **Fog - Volumetric** (World): niebla de verdad en el escenario, que también oculta lo que está lejos. Mira [Clima](../clima/).

## Rendimiento

- **Volumetric Steps** es lo que más pesa, junto con el número de Spots. Empieza en 16.
- Baja **Max Spot Lights** si la escena tiene muchas farolas.
- El halo del Point es el más barato: no usa los pasos.

## Límites

- Probado en Windows y en la Web (Chrome). Aún no se ha probado en Android.
- El brillo se suma sobre la imagen terminada: no ilumina los objetos ni oscurece el fondo como un humo denso.
