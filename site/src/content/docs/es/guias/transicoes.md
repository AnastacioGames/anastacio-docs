---
title: "Transiciones de escena"
description: "Cambia de escena con un efecto de pantalla, con un logic brick o Python."
---

:::note
Esta función llegó después de la versión 0.7.2 y saldrá en la próxima versión publicada.
:::

El cambio de escena puede mostrar un efecto sobre toda la pantalla, HUD incluido.

## Con logic bricks

1. En el actuador **Scene**, elige el modo **Set Scene** y la escena de destino.
2. En **Transition**, elige el efecto (**None** cambia al instante).
3. Ajusta **Duration**, en segundos. **Color** vale para Fade y también se envía a los efectos Custom.
4. Usa **Preview** para ver el efecto sobre la 3D View con dos imágenes de ejemplo; Esc o un clic lo detiene.

Efectos incluidos: `FADE`, `CROSSFADE`, `WIPE`, `SLIDE`, `CIRCLE`, `BLINDS`, `PIXELIZE`, `DISSOLVE`, `SWIRL`, `CLOCK`, `ZOOM`, `GLITCH`.

## Con Python

El nombre del efecto va en `effect`. La función devuelve `False` si la escena o el efecto no existen.

```python
import Range

Range.logic.transitionScene("Fase2", effect="CIRCLE", duration=1.5)
```

## Efecto propio (Custom)

Elige **Custom** e indica un Text del archivo (el botón **+** crea una plantilla). El texto define `vec4 transition(vec2 uv)`, como en gl-transitions, con `progress` de 0 a 1, `ratio`, `transition_color`, `getFromColor(uv)` y `getToColor(uv)`. Escribe los números con punto (`1.0`, no `1`), porque la versión Web lo exige. En Python, pasa el nombre del Text en `effect`. No le pongas al Text el nombre de un efecto incluido (como `FADE`): el incluido tiene prioridad.

```glsl
vec4 transition(vec2 uv)
{
	return mix(getFromColor(uv), getToColor(uv), progress);
}
```

## Límites

- Solo sirve para sustituir la escena actual.
- Con estéreo o duración 0, o si el efecto Custom no compila, la escena cambia sin efecto. La vista previa escribe el error en la consola.
- Probado en Windows y, los doce efectos incluidos, en la Web. Aún no se ha probado en móviles.
