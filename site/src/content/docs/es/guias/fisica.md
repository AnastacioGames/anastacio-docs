---
title: "Física en el juego: campos de fuerza, tela y CCD"
description: "Viento, remolino y turbulencia en el juego, tela fijada por vértices, juntas y colisión continua."
---

:::note
Esta función llegó después de la versión 0.7.2 y saldrá en la próxima versión publicada.
:::

Todo está en la pestaña **Physics**.

## Campos de fuerza

1. Selecciona el objeto que será el campo (sirve un Empty).
2. En el panel **Force Field**, haz clic en **Add Force Field** y deja marcado **Enabled in Game**.
3. Elige el tipo, la fuerza (**Strength**), la forma y el falloff.

En el juego actúan cuatro tipos: **Force**, **Wind**, **Vortex** y **Turbulence**, en rigid bodies y soft bodies. Vienen desactivados en el juego para que los archivos antiguos no cambien. Cambiar el tipo de campo de un objeto ya en la escena durante el juego no se detecta.

## Tela

En un soft body, el preajuste **Cloth** aplica valores de tejido (rigidez, flexión, arrastre y sustentación para el viento). Para fijar un borde, bandera o capa, crea un grupo de vértices y elígelo en **Pin Group**; **Pin Threshold** es el peso mínimo para que un vértice quede fijo. Los pines solo valen para soft bodies de malla triangular.

## Juntas

El panel **Rigid Body Joints** une dos cuerpos (ball, hinge, cone twist, 6DoF): selecciona el otro cuerpo y añade la junta en el activo.

## Colisión continua (CCD)

Los cuerpos pequeños y rápidos pueden atravesar paredes finas. En objetos **Dynamic** o **Rigid Body**, la caja **Continuous Collision (CCD)** lo resuelve:

- **Motion Threshold**: cuánto debe avanzar el cuerpo en un paso para que actúe. 0 = desactivado.
- **Swept Sphere Radius**: radio de la esfera barrida, normalmente algo menor que la mitad del cuerpo.

En la prueba, una bola a 150 m/s atraviesa una pared de 2 cm sin CCD y rebota con él.
