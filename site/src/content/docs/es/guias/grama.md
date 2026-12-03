---
title: "Hierba (Build Grass)"
description: "Reparte hierba sobre una malla en celdas estáticas, con viento y LOD."
---

:::note
Esta función llegó después de la versión 0.7.2 y saldrá en la próxima versión publicada.
:::

El botón **Build Grass** reparte hierba sobre las caras de una malla, sin partículas.

## Cómo usarlo

1. Selecciona la malla del suelo.
2. En la pestaña **Object**, abre el panel **Grass** y haz clic en **Build Grass...**.
3. Ajusta los valores y confirma.

| Opción | Qué hace |
|---|---|
| **Density** | briznas por metro cuadrado |
| **Cell Size** | lado de cada celda en metros (por defecto 16) |
| **Height** y **Width** | tamaño de las briznas |
| **Fade Distance** | más allá de esta distancia de la cámara se detiene el viento |
| **LOD Distance** | hasta aquí la celda tiene todas las briznas; luego 1 de cada 3; más allá de Fade Distance no se dibuja. 0 = sin LOD |
| **Seed** | cambia el reparto aleatorio |
| **Max Blades** | límite de seguridad |

Cada celda es una sola malla (un draw call) con el material de follaje en modo hierba.

## Límites

- Usa la malla base, sin modificadores.
- Sin **LOD Distance**, la hierba se sigue dibujando más allá de Fade Distance; solo se detiene el viento.
- La hierba densa se solapa mucho: prueba el [Depth Pre-Pass](../performance/#depth-pre-pass).
