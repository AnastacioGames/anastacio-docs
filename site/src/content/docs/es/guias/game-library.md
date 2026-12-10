---
title: Game Library (objetos para todo el juego)
description: Cargar una sola vez, al abrir el juego, los objetos usados en varias escenas y crearlos con Add Object en cualquier escena, incluso después de cambiar de escena.
---

La **Game Library** es una escena oculta que el motor crea cuando empieza el juego. Los objetos que pones en ella se convierten una sola vez, al abrir, y se quedan allí todo el juego como **moldes** (inactivos, sin mostrarse). El actuador **Add Object** y `scene.addObject()` de **cualquier** escena encuentran esos moldes y crean copias de ellos, sin convertirlos de nuevo.

Úsala para lo que aparece en varias escenas: pilotos, coches, enemigos, disparos, objetos.

## Por qué usarla

Sin la biblioteca, Add Object solo encuentra el molde en una capa inactiva de la escena actual o de otra escena en ejecución. Con varios niveles, eso obliga a repetir los mismos objetos en cada escena o a usar External Files (LibLoad). Compara:

| | External Files | Game Library |
|---|---|---|
| Cuándo convierte | En el primer Add Object, dentro de la escena actual (el juego puede trabarse en ese momento) | Una vez, al abrir el juego |
| Cambio de escena (`scene.replace`) | Lo cargado se pierde con la escena | Sigue cargado |
| Dónde lo encuentra Add Object | Solo en la escena que lo cargó | En cualquier escena |

Al buscar el molde por nombre, el motor mira en este orden: **la escena actual**, luego **la Game Library**, luego **las otras escenas en ejecución**. Así, un molde con el mismo nombre en la escena actual tiene prioridad.

## Cómo poner objetos en la biblioteca

En la **3D View**, selecciona los objetos y usa **Ctrl+L > Objects to Game Library**.

También puedes usar el **Load Mode** del objeto, que ahora tiene cuatro opciones: **With Scene**, **On Demand**, **Editor Only** y **Game Library**. La fila con las cuatro aparece en el actuador **Add Object**, justo debajo del objeto elegido. Los tres primeros modos están en la guía [Carga rápida](../load-mode/).

Los **hijos** siguen al padre: marca solo el objeto raíz. Las instancias de grupo (dupligroup) también funcionan; los miembros del grupo deben estar en una capa del grupo.

<!-- PRINT: Ctrl+L con Objects to Game Library -->

### Desde el Outliner

En el Outliner, en modo **All Scenes**, la sección **Game Library** está debajo de **External Files** y muestra todo lo que el juego carga al abrir. Su icono es un módulo de memoria RAM.

- **+** en la fila de la sección: elige un archivo `.range` externo y lo envía directo a la biblioteca.
- **RAM** junto a un archivo en **External Files**: mueve ese archivo a la Game Library.
- **X** en un elemento de la sección: lo saca de la biblioteca.

<!-- PRINT: Outliner con la sección Game Library -->

### Una escena entera

Haz clic en el botón **RAM** en la fila de la escena, en **Scenes**. Todos sus objetos se vuelven moldes de la biblioteca, con dos excepciones:

- las cámaras quedan fuera;
- un objeto que también está enlazado a una escena normal se queda con la escena normal.

Es una forma práctica de armar una escena de "almacén" (por ejemplo, `Pilotos` o `Enemigos`) y dejarla fuera del juego.

:::caution[No marques la escena inicial]
Si la escena en la que empieza el juego va a la Game Library, sus objetos se vuelven moldes y empieza vacía.
:::

## Crear las copias en el juego

Con Logic Bricks no cambia nada: el actuador **Add Object** con un objeto de la biblioteca funciona en cualquier escena.

Por script, usa el nombre del molde:

```python
import Range

escena = Range.logic.getCurrentScene()
coche = escena.addObject("Coche_Azul", escena.objects["Salida"])
```

Esto funciona en la escena del nivel 1, del nivel 2 o de un menú, y sigue funcionando después de `escena.replace("Nivel2")`.

`convertObject()` y `Range.logic.setObjectConvert()` rechazan objetos de la Game Library: ya están cargados.

## Desde el Python del editor

```python
import bpy

bpy.data.objects["Coche_Azul"].game_load_mode = 'LIBRARY'     # un objeto
bpy.data.scenes["Pilotos"].use_game_library = True            # una escena entera
bpy.data.libraries["coches.range"].use_game_library = True    # un archivo externo
```

## Precauciones

- **Memoria y apertura**: los moldes se quedan en memoria todo el juego y el juego tarda un poco más en abrir. Pon en la biblioteca solo lo que se usa en varias escenas.
- **Lámparas**: una lámpara en la biblioteca funciona, pero añadir una lámpara nueva a una escena recompila todos sus shaders. Prefiere una lámpara que ya exista en la escena. El editor avisa cuando envías una lámpara a la biblioteca.
- **Componentes Python**: los componentes de los moldes se inician en la escena oculta de la biblioteca, al abrir el juego. Si `start()` busca objetos en la escena, recuerda que se ejecuta allí y no en la escena del nivel.
- **No se descarga nada**: en esta versión la biblioteca no libera memoria durante el juego.
