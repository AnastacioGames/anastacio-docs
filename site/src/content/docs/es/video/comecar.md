---
title: Editor de vídeo
description: Monta vídeos dentro del motor, con el editor Video Properties, efectos de texto y audio y control por IA.
---

El motor monta vídeos en el **Video Sequencer**: cortes, textos, transiciones, efectos, sonido y exportación en MP4.

:::note
Estas funciones son posteriores a la versión 0.7.4: llegan en la próxima versión y, por ahora, están en el código del repositorio.
:::

## Primeros pasos

1. Abre el **Video Sequencer** y, al lado, el editor **Video Properties** (en el menú de editores). Muestra los ajustes del clip seleccionado.
2. En la línea de tiempo, usa **+ Add** para traer vídeo, imagen, sonido, texto o subtítulos, o arrastra desde la sección **Media**.
3. Define el formato y los fotogramas por segundo en la sección **Project**.
4. Termina con **Export Video**.

## Exportar

**Export Video** abre el selector de archivos con estas opciones en el panel lateral:

- **Quality**: `Standard (8-bit)` se reproduce en cualquier reproductor. `High (10-bit)` evita bandas en escenas oscuras; YouTube lo acepta, el reproductor predeterminado de Windows no lo abre (VLC y mpv sí).
- **Film Grain** y **Grain Amount**: añaden grano en una segunda pasada. Tarda cerca del doble.
- **Size %**: porcentaje de la resolución.

Durante la exportación el editor muestra fotograma, porcentaje, fps y tiempo restante.

## Aprender

El botón **?** de la columna de Video Properties abre los tutoriales para empezar un vídeo y para cortar y unir (portugués, inglés y español).

## Fijar la sección

Video Properties cambia de sección solo según el clip seleccionado: un texto abre **Text**, un sonido abre **Audio**. Para mantener la misma sección al cambiar de clip, haga clic en la **chincheta** (Pin Section) de la barra de iconos de la izquierda. Haga clic de nuevo para volver al modo automático. Útil para ajustar lo mismo en varios clips, como la animación.

## Línea de tiempo

Los botones flotantes acompañan el trabajo: sin clip seleccionado hay añadir, deshacer, cuchilla, cerrar hueco y ver todo; sobre un clip hay cortar, duplicar, borrar, fundido, transición, efectos y velocidad.

**Velocidad** (0,25x a 4x en los botones) cambia la duración del vídeo y ajusta lo que viene después. El sonido es otro clip y **no cambia de velocidad**.

**Vista general del editor de video**

![Vista general del editor de video](/anastacio-docs/video/editor_geral.png)

**Botones flotantes sobre un clip de imagen**

![Botones flotantes sobre un clip de imagen](/anastacio-docs/video/botoes_flutuantes.png)

**Menú de velocidad de un clip de video (0,25x a 4x)**

![Menú de velocidad de un clip de video (0,25x a 4x)](/anastacio-docs/video/velocidade.png)
