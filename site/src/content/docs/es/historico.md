---
title: Lo que ya se hizo
description: Todo lo que Anastacio Engine ha ganado desde el fork de Range Engine 1.6, mes a mes.
sidebar:
  label: Lo que ya se hizo
---

<div class="ae-h-hero">
<span class="ae-h-eyebrow">Diario de a bordo · ago → dic 2026</span>
<p class="ae-h-lead">Cada línea de abajo sale del diario técnico del motor. Esta es la versión corta: qué cambió para quien hace juegos.</p>
<dl class="ae-h-odo">
<div><dt>entradas en el diario</dt><dd>984</dd></div>
<div><dt>versiones publicadas</dt><dd>16</dd></div>
<div><dt>plataformas</dt><dd>4</dd></div>
</dl>
</div>

<section class="ae-h-month">
<header><span class="ae-h-num">08</span><div><h2>Agosto</h2><p>La base: más rápido y con partículas nuevas</p></div></header>
<div class="ae-h-grid">
<article><h3>Rendimiento</h3><ul>
<li>Personajes animados calculados en la tarjeta gráfica (GPU Skinning).</li>
<li>El follaje recortado se dibuja más rápido: 28 → 21 ms por fotograma en la prueba.</li>
<li>Los árboles lejanos se convierten automáticamente en impostores (una imagen plana).</li>
</ul></article>
<article><h3>Efectos</h3><ul>
<li>Sistema de partículas en la GPU: fuego, humo, polvo y chispas listos para usar.</li>
<li>Primeros filtros de pantalla (escala de grises, negativo, sepia).</li>
</ul></article>
<article><h3>Editor</h3><ul>
<li>Elige entre los iconos de Range y de UPBGE.</li>
<li>Menús de ImGui organizados como componentes.</li>
</ul></article>
</div>
</section>

<section class="ae-h-month">
<header><span class="ae-h-num">09</span><div><h2>Septiembre</h2><p>El motor sale de Windows</p></div></header>
<div class="ae-h-grid">
<article><h3>Web y móvil</h3><ul>
<li>El juego corre en el navegador: luces, sombras, filtros, sonido, guardado y Python.</li>
<li>Validación y "Abrir en el navegador" directo desde el editor.</li>
<li>Exporta a Android (APK y AAB), con controles en pantalla y sensores de movimiento.</li>
</ul></article>
<article><h3>Linux</h3><ul>
<li>Editor y reproductor nativos, con un paquete portátil que corre en varias distros.</li>
<li>Cycles con tarjetas NVIDIA (CUDA) y AMD (OpenCL).</li>
</ul></article>
<article><h3>Juego</h3><ul>
<li>Cinemáticas nativas con línea de tiempo.</li>
<li>Destrucción y explosiones, cámara con enfoque y temblor, lluvia y nubes en el World.</li>
<li>Áreas de eco (Reverb Area), eventos de animación y navmesh que esquiva obstáculos.</li>
<li>Los scripts antiguos de BGE/UPBGE corren sin cambiar los imports.</li>
</ul></article>
<article><h3>Editor</h3><ul>
<li>Barra flotante en la 3D View, colecciones en el Outliner y Asset Browser.</li>
<li>Interfaz en English, Português, Español y Русский.</li>
<li>Los Logic Bricks se convierten en Python con un botón.</li>
</ul></article>
<article><h3>Por dentro</h3><ul>
<li>El núcleo del juego se reorganizó en 11 etapas, con medidores de rendimiento.</li>
<li>Paso de física fijo opcional, para que el juego se comporte igual a cualquier FPS.</li>
</ul></article>
</div>
<p class="ae-h-rel">Versiones 0.3.0 a 0.4.6</p>
</section>

<section class="ae-h-month">
<header><span class="ae-h-num">10</span><div><h2>Octubre</h2><p>Gráficos nuevos, lógica sin código y multijugador</p></div></header>
<div class="ae-h-grid">
<article><h3>Gráficos</h3><ul>
<li>Los nodos de material de Cycles funcionan en el juego: vidrio, pelo, volumen, cielo.</li>
<li>Reflejos (probes y espejo plano), sombra de color de vitral y sombras en cascada.</li>
<li>Sombra de sol con cascadas (CSM) y sombras suaves con penumbra (PCSS).</li>
<li>Efectos de posprocesado en el juego: Directional Blur, Color Correction, Tonemap, Glare, Crop y más.</li>
<li>Nubes volumétricas, niebla volumétrica e iluminación indirecta (bake y SSGI).</li>
<li>Shaders por nodos con viento, olas, pelo y contorno toon.</li>
</ul></article>
<article><h3>Carga</h3><ul>
<li>Archivo "cocido" (<code>.cooked</code>): física, shaders y mallas listos al abrir.</li>
<li>Pantalla de carga con progreso real y texturas DDS comprimidas.</li>
<li>Elige qué carga con la escena y qué carga solo cuando hace falta.</li>
</ul></article>
<article><h3>Rendimiento</h3><ul>
<li>Static Batch: con él activado empatamos con ThunderPlayer en el benchmark.</li>
<li>Cerca de 100 puntos de trabajo repetido revisados en el motor.</li>
<li>Game Trace, Performance Report y Scene Doctor muestran dónde pesa el juego.</li>
<li>Auto Static Batch, un contador de FPS compacto y una API de Python más barata.</li>
</ul></article>
<article><h3>Lógica sin código</h3><ul>
<li>Logic Bricks 2.0 y Logic Tree: lógica por nodos que se convierte en bricks nativos.</li>
<li>Smart Components con asistente, y filtros 2D con campos en el panel.</li>
<li>UI Tree: menús y HUD montados en el editor de nodos.</li>
</ul></article>
<article><h3>Juego</h3><ul>
<li>Multijugador nativo (LAN, internet y navegador) y complemento de Steam.</li>
<li>World Sound con música, ambiente, lluvia y trueno.</li>
<li>VR en el móvil, ragdoll, abolladuras por golpes y vehículos arcade.</li>
<li>Idiomas del juego y grabación de pantalla con sonido.</li>
<li><code>Range.types.TrackLine</code>: una pista para que siga la IA de carreras.</li>
</ul></article>
<article><h3>Texto y diálogos</h3><ul>
<li>Text Boxes en el juego: salto de línea, páginas y efecto de máquina de escribir.</li>
<li>Diálogos sin código: nodo Dialogue Box en la UI Tree.</li>
</ul></article>
<article><h3>Tiempo y estabilidad</h3><ul>
<li>Un único reloj con escala de tiempo; la cinemática se pausa junto con la escena.</li>
<li>Revisión general de escena, objetos, joystick, LibLoad y multijugador, con varios cuelgues corregidos.</li>
<li>Exportación: Compile Scripts funciona y el <code>.range</code> abierto ya no va en el paquete.</li>
<li>Fixed Timestep con dibujo interpolado, activado por defecto en escenas nuevas (0.6.1).</li>
</ul></article>
</div>
<p class="ae-h-rel">Versiones 0.5.0 a 0.6.1</p>
</section>

<section class="ae-h-month">
<header><span class="ae-h-num">11</span><div><h2>Noviembre</h2><p>El motor gana voz</p></div></header>
<div class="ae-h-grid">
<article><h3>Micrófono</h3><ul>
<li>Botón Record en el editor y grabación en cutscenes, Logic Tree y Sequencer.</li>
<li>Micrófono en el juego: sensor, actuador Voice, nodos y <code>Range.audio</code>, con efectos de voz.</li>
<li>También funciona en Web y Android.</li>
</ul></article>
<article><h3>Creación</h3><ul>
<li>Rec Play: graba Takes mientras juegas, con capas y regrabación.</li>
<li>Personaje automático desde Fuse, sin Mixamo.</li>
<li>Posturas del Character: agacharse, arrastrarse y encogerse al saltar.</li>
<li>Track Tool: generador de pistas con carriles, peralte y escenario.</li>
<li>Minimap en UI Tree.</li>
</ul></article>
<article><h3>Gráficos</h3><ul>
<li>Light Probe Volumes: luz indirecta con una rejilla de sondas.</li>
<li>Texturas KTX2 y DDS BC5 para normal maps.</li>
<li>FSR 1 como escalado predeterminado de la resolución dinámica.</li>
<li>Superficies mojadas mientras llueve.</li>
</ul></article>
<article><h3>Rendimiento</h3><ul>
<li>Automatic Occluders: elige los oclusores y activa la oclusión solo cuando ayuda.</li>
<li>Trace Doctor explica cómo corregir lo que encuentra.</li>
</ul></article>
<article><h3>Estabilidad</h3><ul>
<li>Cierres inesperados hallados con barridos automáticos de operadores.</li>
<li>La cápsula del Character sigue la malla.</li>
<li>La exportación lleva módulos, archivos del proyecto y <code>.cooked</code> con los assets.</li>
</ul></article>
<article><h3>Aprender</h3><ul>
<li>38 tutoriales interactivos dentro de la engine, con ventana de tutoriales.</li>
<li>Botón Help: una “i” en cada panel explica qué hace.</li>
<li>Mind Map: mapas mentales dentro del editor.</li>
</ul></article>
<article><h3>Lo siguiente</h3><ul>
<li>Nodes GLSL por archivo y TAAU (escalado temporal).</li>
<li>Bake Probes de todos los volúmenes a la vez.</li>
<li>Export to Desktop: exportar a PC en una ventana, sin RangeArmor.</li>
<li>Impostor de Caja: objetos lejanos se vuelven una tarjeta con volumen.</li>
<li>El Text Editor recarga scripts guardados en VS Code y abre el archivo allí.</li>
</ul></article>
</div>
<p class="ae-h-rel">Versiones 0.7.0 a 0.7.2 · Export to Desktop e Impostor de Caja salieron en la 0.7.3</p>
</section>

<section class="ae-h-month">
<header><span class="ae-h-num">12</span><div><h2>Diciembre</h2><p>Escenas grandes, color y física</p></div></header>
<div class="ae-h-grid">
<article><h3>Rendimiento</h3><ul>
<li>Menos CPU por objeto en escenas grandes.</li>
<li>Depth Pre-Pass opcional.</li>
<li>Draw Call Debugger: encuentra el objeto pesado.</li>
<li>Cerrar escenas con miles de objetos ya no se cuelga.</li>
</ul></article>
<article><h3>Gráficos</h3><ul>
<li>Panel Color Grading.</li>
<li>Transiciones de escena: 12 efectos y shader propio.</li>
<li>Hierba estática con un botón.</li>
<li>Perfil de material simple para PCs débiles.</li>
<li>Interior Mapping y Texture Array en nodos GLSL.</li>
<li>Retrorreflexión para señales, adhesivos y tela reflectante.</li>
<li>Niebla con color en vivo y Auto Color (sigue el horizonte).</li>
</ul></article>
<article><h3>Física</h3><ul>
<li>Campos de fuerza en el juego: viento, remolino y turbulencia.</li>
<li>Tela fijada por vértices y panel de juntas.</li>
<li>Colisión continua (CCD) en el panel.</li>
</ul></article>
<article><h3>Juego y editor</h3><ul>
<li>Pantalla “Please Wait” al cargar.</li>
<li>El teléfono vibra en Web y APK.</li>
<li>Cambiar el script de un componente sin quitarlo.</li>
<li>Carpeta de configuración separada de Range.</li>
</ul></article>
</div>
<p class="ae-h-rel">Publicado en la versión 0.7.3 (11/12)</p>
</section>

<section class="ae-h-month">
<header><span class="ae-h-num">▶</span><div><h2>Versión 0.8.0</h2><p>Editor de vídeo, agua y luz</p></div></header>
<div class="ae-h-grid">
<article><h3>Vídeo</h3><ul>
<li>Editor de vídeo propio (Video Properties), con medios, línea de tiempo sencilla y botones flotantes.</li>
<li>Transiciones, animaciones, pantalla verde, VHS y texto con brillo, humo y fuego.</li>
<li>Velocidad del vídeo y efectos de audio: eco, radio, robot, graves y agudos.</li>
</ul></article>
<article><h3>Juego e imagen</h3><ul>
<li>Agua lista en el material: olas, espuma, reflejo, cáusticas y efecto bajo el agua.</li>
<li>Volumetric Lighting: el resplandor de las lámparas en el aire, en el juego y en la 3D View.</li>
<li>La Area Lamp puede proyectar sombra.</li>
<li>Bake Scene funciona en segundo plano, con progreso y Esc para parar.</li>
<li>Vídeo 4K en el juego decodificado por la tarjeta gráfica (Windows).</li>
<li>Un archivo <code>.range</code> dañado muestra un aviso en lugar de cerrar el juego.</li>
</ul></article>
</div>
<p class="ae-h-rel">Publicado en la versión 0.8.0 (01/01/2027). Paquete de Windows disponible; el de Linux está en preparación</p>
</section>

<p class="ae-h-foot">¿Quieres el detalle de algo? El diario completo está en el repositorio del motor, en <code>docs/changelog.md</code>. Lo que aún falta está en <code>docs/roadmap.md</code>.</p>
