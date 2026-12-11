---
title: "Retrorreflexión: señales, cinta y chalecos reflectantes"
description: "Un material que devuelve la luz hacia donde vino, como las señales de tránsito, los adhesivos y la tela reflectante."
---

Las señales de tránsito, las franjas de un chaleco y la cinta reflectante tienen algo en común: cuando la luz viene de cerca de quien mira (los faros de un auto, por ejemplo), **brillan con fuerza**; de lado parecen una pintura común. Eso es **retrorreflexión**: la superficie devuelve la luz hacia donde vino.

![Señales y chaleco de noche: arriba con Retroreflection activado, abajo los mismos materiales desactivado](../../../../assets/guias/retrorreflexao_placas.png)

Arriba, los materiales con **Retroreflection** activado; abajo, los mismos materiales con el efecto desactivado. La bolita blanca de la esquina marca la luz, junto a la cámara.

## Cómo activarla

**Material de escena Classic:** en **Propiedades > Material**, en el panel **Specular**, ajusta:

| Opción | Qué hace |
|---|---|
| **Retroreflection** | Fuerza del brillo devuelto. **0 lo desactiva.** Hasta 1 va ocupando el lugar del brillo especular normal; por encima de 1 es más fuerte. |
| **Width** | Ángulo, en grados, entre la lámpara y el ojo en el que el brillo cae a la mitad. Por defecto 25. Un valor pequeño da un brillo que solo aparece con la luz muy cerca de la cámara. |

**Material por nodos (Principled BSDF):** la misma fuerza y el mismo ancho están en **Material > Game Settings > Rendering** (solo aparecen si el árbol de nodos tiene un Principled BSDF). El nodo Principled también tiene la entrada **Retroreflection Mask** (0 a 1): conecta una textura para indicar **dónde** refleja el material. Así un chaleco naranja tiene solo las franjas reflectantes, con un único material.

## Cómo se comporta el brillo

- El brillo **sale con el color del material** y es más fuerte cuando la luz está **junto a la cámara**. Por eso el ejemplo nocturno usa una lámpara pegada a la cámara, como un faro.
- Funciona con luz directa (Point, Spot, Sun). La luz ambiente no retrorrefleja.
- **Metallic 0:** un material nuevo nace con Metallic 0,5, y el reflejo metálico compite con el retorno. Para señales y chalecos, pon Metallic en 0.
- Para que la franja del chaleco se queme a blanco, el ejemplo usa fuerza **18**. Con la máscara por textura basta **7** (con 18 el grano de la franja desaparece en el blanco).

## Cambiarla durante el juego

La fuerza y el ancho se pueden cambiar en el juego desde el material del objeto:

```python
import Range

scene = Range.logic.getCurrentScene()
senal = scene.objects["Senal"]
mat = senal.meshes[0].materials[0]

mat.retroreflection = 0.0        # desactiva el efecto
mat.retroreflection = 6.0        # lo activa de nuevo
mat.retroreflectionAngle = 15.0  # brillo más estrecho
```

Los atributos están en [`KX_BlenderMaterial`](../../api/types/kx_blendermaterial/#retroreflection). En un material **Classic**, el efecto solo se puede cambiar en el juego si el material **empieza por encima de cero**; deja un valor pequeño (por ejemplo 0,01) si quieres activarlo y desactivarlo por script.

## Límites

- Probado en Windows y Linux. Todavía no se probó en la Web ni en Android.
- En Classic, la lámpara **Area** no retrorrefleja, y un material retrorreflectante iluminado por ella pierde la conservación de energía. En el Principled BSDF, la lámpara Area retrorrefleja como una puntual.
- El motor usa un modelo simple, de una sola evaluación: no es una simulación física de microprismas.
