---
title: What's been done
description: Everything Anastacio Engine has gained since forking Range Engine 1.6, month by month.
sidebar:
  label: What's been done
---

<div class="ae-h-hero">
<span class="ae-h-eyebrow">Dev log · Aug → Nov 2026</span>
<p class="ae-h-lead">Every line below comes from the engine's technical log. Here is the short version: what changed for people who make games.</p>
<dl class="ae-h-odo">
<div><dt>log entries</dt><dd>984</dd></div>
<div><dt>releases published</dt><dd>16</dd></div>
<div><dt>platforms</dt><dd>4</dd></div>
</dl>
</div>

<section class="ae-h-month">
<header><span class="ae-h-num">08</span><div><h2>August</h2><p>The base: faster, with new particles</p></div></header>
<div class="ae-h-grid">
<article><h3>Performance</h3><ul>
<li>Animated characters computed on the graphics card (GPU Skinning).</li>
<li>Cutout foliage draws faster: 28 → 21 ms per frame in the test.</li>
<li>Distant trees automatically become impostors (a flat image).</li>
</ul></article>
<article><h3>Effects</h3><ul>
<li>GPU particle system: fire, smoke, dust and sparks ready to use.</li>
<li>First screen filters (grayscale, negative, sepia).</li>
</ul></article>
<article><h3>Editor</h3><ul>
<li>Choose between the Range and UPBGE icons.</li>
<li>ImGui menus organized as components.</li>
</ul></article>
</div>
</section>

<section class="ae-h-month">
<header><span class="ae-h-num">09</span><div><h2>September</h2><p>The engine leaves Windows</p></div></header>
<div class="ae-h-grid">
<article><h3>Web and mobile</h3><ul>
<li>The game runs in the browser: lights, shadows, filters, sound, saves and Python.</li>
<li>Validation and "Open in browser" straight from the editor.</li>
<li>Export to Android (APK and AAB), with on-screen controls and motion sensors.</li>
</ul></article>
<article><h3>Linux</h3><ul>
<li>Native editor and player, with a portable package that runs on many distros.</li>
<li>Cycles on NVIDIA (CUDA) and AMD (OpenCL) cards.</li>
</ul></article>
<article><h3>Game</h3><ul>
<li>Native cutscenes with a timeline.</li>
<li>Destruction and explosions, camera focus and shake, rain and clouds in the World.</li>
<li>Echo areas (Reverb Area), animation events and a navmesh that avoids obstacles.</li>
<li>Old BGE/UPBGE scripts run without changing the imports.</li>
</ul></article>
<article><h3>Editor</h3><ul>
<li>Floating bar in the 3D View, collections in the Outliner and Asset Browser.</li>
<li>Interface in English, Português, Español and Русский.</li>
<li>Logic Bricks turn into Python with one button.</li>
</ul></article>
<article><h3>Under the hood</h3><ul>
<li>The game core was reorganized into 11 stages, with performance meters.</li>
<li>Optional fixed physics step, so the game plays the same at any FPS.</li>
</ul></article>
</div>
<p class="ae-h-rel">Versions 0.3.0 to 0.4.6</p>
</section>

<section class="ae-h-month">
<header><span class="ae-h-num">10</span><div><h2>October</h2><p>New graphics, no-code logic and multiplayer</p></div></header>
<div class="ae-h-grid">
<article><h3>Graphics</h3><ul>
<li>Cycles material nodes work in the game: glass, hair, volume, sky.</li>
<li>Reflections (probes and planar mirror), colored stained-glass shadow and cascaded shadows.</li>
<li>Sun shadow with cascades (CSM) and soft penumbra shadows (PCSS).</li>
<li>Post-processing effects in the game: Directional Blur, Color Correction, Tonemap, Glare, Crop and more.</li>
<li>Volumetric clouds, volumetric fog and indirect lighting (bake and SSGI).</li>
<li>Node shaders with wind, waves, fur and toon outline.</li>
</ul></article>
<article><h3>Loading</h3><ul>
<li>"Cooked" file (<code>.cooked</code>): physics, shaders and meshes ready on open.</li>
<li>Loading screen with real progress and compressed DDS textures.</li>
<li>Choose what loads with the scene and what loads only when needed.</li>
</ul></article>
<article><h3>Performance</h3><ul>
<li>Static Batch: with it on, we tie with ThunderPlayer in the benchmark.</li>
<li>About 100 spots of repeated work reviewed in the engine.</li>
<li>Game Trace, Performance Report and Scene Doctor show where the game is heavy.</li>
<li>Auto Static Batch, a compact FPS counter and a cheaper Python API.</li>
</ul></article>
<article><h3>No-code logic</h3><ul>
<li>Logic Bricks 2.0 and Logic Tree: node logic that becomes native bricks.</li>
<li>Smart Components with a wizard, and 2D filters with fields in the panel.</li>
<li>UI Tree: menus and HUD built in the node editor.</li>
</ul></article>
<article><h3>Game</h3><ul>
<li>Native multiplayer (LAN, internet and browser) and a Steam add-on.</li>
<li>World Sound with music, ambience, rain and thunder.</li>
<li>VR on the phone, ragdoll, crash dents and arcade vehicles.</li>
<li>Game languages and screen recording with sound.</li>
<li><code>Range.types.TrackLine</code>: a track for the racing AI to follow.</li>
</ul></article>
<article><h3>Text and dialogue</h3><ul>
<li>Text Boxes in the game: line wrapping, pages and a typewriter effect.</li>
<li>No-code dialogue: Dialogue Box node in the UI Tree.</li>
</ul></article>
<article><h3>Time and stability</h3><ul>
<li>A single clock with time scale; the cutscene pauses along with the scene.</li>
<li>Full review of scene, objects, joystick, LibLoad and multiplayer, with several crashes fixed.</li>
<li>Export: Compile Scripts works and the open <code>.range</code> no longer ships in the package.</li>
<li>Fixed Timestep with interpolated drawing, on by default in new scenes (0.6.1).</li>
</ul></article>
</div>
<p class="ae-h-rel">Versions 0.5.0 to 0.6.1</p>
</section>

<section class="ae-h-month">
<header><span class="ae-h-num">11</span><div><h2>November</h2><p>The engine gets a voice</p></div></header>
<div class="ae-h-grid">
<article><h3>Microphone</h3><ul>
<li>Record button in the editor, plus recording in cutscenes, Logic Tree and Sequencer.</li>
<li>Microphone in the game: sensor, Voice actuator, nodes and <code>Range.audio</code>, with voice effects.</li>
<li>Also works on Web and Android.</li>
</ul></article>
<article><h3>Creation</h3><ul>
<li>Rec Play: record Takes while playing, with layers and re-recording.</li>
<li>Automatic character from Fuse, without Mixamo.</li>
<li>Character postures: crouch, crawl and tuck while jumping.</li>
<li>Track Tool: track generator with lanes, banking and scenery.</li>
<li>Minimap in UI Tree.</li>
</ul></article>
<article><h3>Graphics</h3><ul>
<li>Light Probe Volumes: indirect light from a probe grid.</li>
<li>KTX2 textures and DDS BC5 for normal maps.</li>
<li>FSR 1 as the default dynamic resolution upscale.</li>
<li>Surfaces get wet while it rains.</li>
</ul></article>
<article><h3>Performance</h3><ul>
<li>Automatic Occluders: picks the occluders and enables occlusion only when it helps.</li>
<li>Trace Doctor explains how to fix what it finds.</li>
</ul></article>
<article><h3>Stability</h3><ul>
<li>Crashes found by automated operator sweeps.</li>
<li>The Character capsule follows the mesh.</li>
<li>Export carries modules, project files and <code>.cooked</code> with the assets.</li>
</ul></article>
<article><h3>Learning</h3><ul>
<li>38 interactive tutorials inside the engine, with a tutorials window.</li>
<li>Help button: an “i” on each panel explains what it does.</li>
<li>Mind Map: mind maps inside the editor.</li>
</ul></article>
<article><h3>Next up</h3><ul>
<li>File-based GLSL nodes and TAAU (temporal upscaling).</li>
<li>Bake Probes for every volume at once.</li>
<li>Export to Desktop: export to PC in one window, without RangeArmor.</li>
<li>Box Impostor: distant objects become a card with depth.</li>
<li>Text Editor reloads scripts saved in VS Code and opens the file there.</li>
</ul></article>
</div>
<p class="ae-h-rel">Versions 0.7.0 to 0.7.2 · Export to Desktop and Box Impostor shipped in 0.7.3</p>
</section>

<section class="ae-h-month">
<header><span class="ae-h-num">12</span><div><h2>December</h2><p>Large scenes, color and physics</p></div></header>
<div class="ae-h-grid">
<article><h3>Performance</h3><ul>
<li>Less CPU per object in large scenes.</li>
<li>Optional Depth Pre-Pass.</li>
<li>Draw Call Debugger: find the heavy object.</li>
<li>Closing scenes with thousands of objects no longer hangs.</li>
</ul></article>
<article><h3>Graphics</h3><ul>
<li>Color Grading panel.</li>
<li>Scene transitions: 12 effects and your own shader.</li>
<li>One-click static grass.</li>
<li>Simple material profile for weak PCs.</li>
<li>Interior Mapping and Texture Array in GLSL nodes.</li>
<li>Retroreflection for road signs, stickers and reflective fabric.</li>
<li>Mist with a live color and Auto Color (follows the horizon).</li>
</ul></article>
<article><h3>Physics</h3><ul>
<li>Force fields in the game: wind, vortex and turbulence.</li>
<li>Pinned cloth and a joints panel.</li>
<li>Continuous collision (CCD) in the panel.</li>
</ul></article>
<article><h3>Game and editor</h3><ul>
<li>“Please Wait” loading screen.</li>
<li>Phone vibration on Web and APK.</li>
<li>Change a component script without removing it.</li>
<li>Settings folder separate from Range.</li>
</ul></article>
</div>
<p class="ae-h-rel">Published in version 0.7.3 (Dec 11)</p>
</section>

<section class="ae-h-month">
<header><span class="ae-h-num">▶</span><div><h2>Version 0.8.0</h2><p>Video editor, water and light</p></div></header>
<div class="ae-h-grid">
<article><h3>Video</h3><ul>
<li>A dedicated video editor (Video Properties), with media, a simple timeline and floating buttons.</li>
<li>Transitions, animations, green screen, VHS and text with glow, smoke and fire.</li>
<li>Video speed and audio effects: echo, radio, robot, bass and treble.</li>
</ul></article>
<article><h3>Game and image</h3><ul>
<li>Ready-made water in the material: waves, foam, reflection, caustics and an underwater effect.</li>
<li>Volumetric Lighting: the glow of the lamps in the air, in the game and in the 3D View.</li>
<li>Area Lamps can cast shadows.</li>
<li>Bake Scene runs in the background, with progress and Esc to stop.</li>
<li>4K video in the game decoded by the graphics card (Windows).</li>
<li>A damaged <code>.range</code> file gives a warning instead of crashing the game.</li>
</ul></article>
</div>
<p class="ae-h-rel">Published in version 0.8.0 (Jan 1, 2027). Windows package available; the Linux one is on the way</p>
</section>

<p class="ae-h-foot">Want the detail on something? The full log lives in the engine repository, in <code>docs/changelog.md</code>. What is still missing is in <code>docs/roadmap.md</code>.</p>
