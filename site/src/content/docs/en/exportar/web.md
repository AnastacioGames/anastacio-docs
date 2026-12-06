---
title: Export to the browser (Web)
description: Step by step to build the WebGL 2 version of the game, test it in the browser and publish it on a website.
---

Web export creates a folder that runs the game **inside the browser** (Chrome, Edge, Firefox and phone browsers), using WebGL 2 and WebAssembly. The player opens a link, clicks **Play**, and that's it: nothing to install.

:::note
The Web runtime already ships in the engine zip, in the `web/` folder next to `AnastacioEngine.exe` (or `AnastacioEngine` on Linux). Nothing else to download.
:::

## 1. Open the window

There are two ways to open it:

- **File > Export Game To Web...**, or
- **Properties > Export Game > Web**, **Export Window** panel, **Export to Web...** button

The window takes you through five steps, shown at the top: **Game → Controls → Options → Export → Test**. The **PT / EN / ES** buttons switch the window language; **Esc** or the **X** close it. The earlier panel is still right below, under **Classic Menu**, with the same options: what you change in one is changed in the other.

![1. Game](../../../../assets/exportar/export_web_game_en.png)

1. Game: title and loading screen, output folder and entry scene (section 2).

![2. Controls](../../../../assets/exportar/export_web_controls_en.png)

2. Controls: the on-screen phone controls, with a drawn preview, and the microphone (section 3).

![3. Options](../../../../assets/exportar/export_web_options_en.png)

3. Options: ZIP, preflight, prepared textures and the runtime (section 5).

![4. Export](../../../../assets/exportar/export_web_export_en.png)

4. Export: summary, **Validate Web** and **Save and export** (sections 4 and 5).

![5. Test](../../../../assets/exportar/export_web_testar_en.png)

5. Test: open in the browser, test on the phone over Wi-Fi or check the package (section 6).

![When the export finishes, the Test step shows where the package is, with **Open folder** and **Test the game**.](../../../../assets/exportar/export_web_pronto_en.png)

When the export finishes, the Test step shows where the package is, with **Open folder** and **Test the game**.

## 2. Package

| Field | What it does |
|---|---|
| **Web runtime** | Which runtime to use. Keep `web-runtime-release`. |
| **Entry scene** | First scene of the game. Empty uses the current scene. |
| **Destination** | Output folder. The default `//web/` creates a `web` folder next to the `.range`. |

## 3. Touch Controls

Phones and tablets have no keyboard. Here you pick the virtual controller shown **only on touch screens**. It also applies to Android.

| Layout | For games that read... |
|---|---|
| **Stick + 2 buttons** | Gamepad: left stick and A/B buttons |
| **D-pad + 4 buttons** | Gamepad: d-pad and A/B/X/Y |
| **Two sticks** | Gamepad: two sticks |
| **Stick as WASD + Space** | Keyboard: the stick presses W/A/S/D and the button presses Space |
| **D-pad as arrows + Space/Enter** | Keyboard: arrows, Space and Enter |
| **First person (WASD + look)** | Keyboard and mouse: move with WASD, look around with the right stick |
| **Racing (steer + pedals)** | Gamepad: steering on the stick, pedals on the triggers; the player can switch to arrows or tilting the device |
| **None** | No controls; taps become mouse clicks |

**Stick mode** chooses whether the stick appears where the finger touches (**Where the finger touches**) or stays fixed in the corner (**In the corner**).

:::tip
Pick the layout that matches what your game reads. If the game uses a **Keyboard** sensor, use *WASD* or *arrows*; if it uses **Joystick**, use a gamepad layout. **Validate Web** warns you (rule `WEB-INPUT-001`) when the layout doesn't press a key the game uses.
:::

To see the controls on a PC, open the game with `?touch=1` at the end of the address and use the mouse as your finger.

### Microphone

If the game uses the microphone, check the **Microphone** option in the panel: **Auto** turns it on when the scene has a Microphone sensor, Voice actuator, microphone node or script that uses it; **On** always asks; **Off** never asks. The microphone starts after the first tap or click and needs `https` (or `localhost`).

## 4. Validate

Click **Validate Web**. The engine checks scenes, logic bricks, scripts and files and lists the problems:

- **Error** (✖ icon): blocks the export. Must be fixed.
- **Warning** (⚠ icon): exports, but something may not work in the browser.
- **Info**: information only.

Many items have a **Locate** button that selects the problem object. After fixing, validate again.

## 5. Export

1. Save the file (`Ctrl+S`).
2. Options:
   - **Preflight after export**: after exporting, opens the package in a hidden Chrome/Edge for about 15 s and adds the errors the browser saw to the report. Leave it on.
   - **Open after export**: opens the game in the browser when done.
3. Click **Export Web**.

Export validates again before building. If it fails, the previous package is kept.

## 6. Test in the browser

You can't just double-click `index.html`: browsers block WebAssembly loaded from local files. Use the engine's server:

- **Browser Test > Open in browser**: starts a local server and opens the game. Click **Play** on the page.
- **Stop server** shuts the server down (it also closes with the engine).

:::caution
Pressing **P** in the editor is **not** a Web test. The browser has limits the PC doesn't; always test with **Open in browser**.
:::

Tip: `?debug=1` at the end of the address shows the runtime log on the page.

## 7. Publish

The destination folder is a ready website (`index.html`, `RangeRuntime.*`, `game/`, `manifest.json`...). It includes a `HOSTING.md` with recipes for each service.

- **itch.io**: zip the *contents* of the folder (`index.html` must be at the root of the zip), create an **HTML** project and check *This file will be played in the browser*.
- **GitHub Pages, Netlify, your own server**: upload the whole folder.

Server requirements:

- Serve `.wasm` as `application/wasm`.
- Enable gzip or brotli compression: the download drops from ~46 MB to ~17 MB.
- COOP/COEP headers are not needed.

When you publish a new version, change the package version so browsers don't use the old cached one.

## Good to know

- **Sound** only starts after the player clicks **Play** (a browser rule). Formats: WAV, MP3 and OGG. OpenAL sound effects don't exist on Web.
- **Saves** (`saveGlobalDict`) are stored in the browser, per site. Changing domain or clearing site data erases the save.
- The page has a **Fullscreen** button. On Android it tries to lock landscape; on iPhone the button is hidden (Safari doesn't allow it).
- Minimum graphics: **WebGL 2**.
