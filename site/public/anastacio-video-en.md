# Anastacio Engine for video: guide for AI

This guide teaches an AI (Claude Code or another MCP client) to build a video in the Anastacio Engine **Video Sequencer**. To program games, use the Python API reference (`anastacio-api-en.zip`), which is a separate file.

## Connecting

The tools come from the `anastacio-criador` MCP server (folder `tools/` of the [anastacio-docs](https://github.com/AnastacioGames/anastacio-docs) repository, only needs Python). Tool, field and operation names are in Portuguese; use them exactly as written.

```
claude mcp add anastacio-criador -- python tools/anastacio_criador_mcp.py --editor "C:/path/AnastacioEngine.exe"
```

1. `projeto_conectar` with `projeto` = path of the `.range` file. If the user already opened the editor with **AI Control** on, call it with no arguments to use that window.
2. The project must have been saved once. Without a file name there is no backup and no `projeto_salvar`: ask the user to save.
3. In "observe only" mode nothing changes until the user allows it (`pedir_liberacao`).

## Workflow

1. `seq_estado`: read before touching anything. Keep the `revisao` (revision).
2. `seq_editar` with `simular: true`: check the result.
3. `seq_editar` with `revisao`: applies. It is refused if the user changed the timeline meanwhile; read the state again.
4. `seq_folha`: see the whole edit in one image; `seq_quadro` shows one larger frame (middle of transitions, small text). Do not say it looks good without looking.
5. `projeto_salvar` when the user wants to keep it.
6. `seq_exportar`: writes the MP4.

To undo the last edit: `op_executar` with `nome: "ed.undo"`.

## Time, channels and text

- Everything is in **frames**. `frame = scene_start + seconds × fps` (`fps` comes in `seq_estado`).
- `inicio` (start) is the first visible frame; `fim` (end) is the first frame after the strip (**exclusive**). For two touching strips, the `fim` of one is the `inicio` of the other.
- Channels 1 to 32. The higher channel is **on top**. Strips cannot overlap on the same channel.
- Suggested layout: music on channel 1, images and videos on 2, texts from 10 up. Keep channels 3 to 9 free: transitions move up into them, and nothing above the images gets hidden.
- Only the scene range is exported. Set it with `propriedade_definir` on `bpy.context.scene.frame_start` and `frame_end` (`frame_end` is **inclusive**: the `fim` of the last strip minus 1).
- Size and fps: `bpy.context.scene.render.resolution_x`, `resolution_y`, `fps`. Set them before editing; changing fps later changes durations in seconds. Vertical: 1080×1920. Horizontal: 1920×1080.

## `seq_editar` operations

The whole batch is validated first; if one operation fails, nothing changes. Use full file paths.

| `op` | Fields | Notes |
|---|---|---|
| `add_imagem` | `nome, arquivo, inicio, canal, duracao` | Add an image. |
| `add_video` | `nome, arquivo, inicio, canal, duracao?` | Picture only. Without `duracao` the file length is used, and the channel must be free from there on. |
| `add_som` | `nome, arquivo, inicio, canal` | Also brings the audio of a video file. The length comes from the file, and the channel must be free from there on. |
| `add_texto` | `nome, texto, inicio, canal, duracao` | Add a text. |
| `mover` | `nome, inicio?, canal?` | Move. |
| `aparar` | `nome, inicio?, fim?` | Trim. Sound cannot be trimmed here. |
| `apagar` | `nome` | Delete. |
| `fade` | `nome, entrada, saida` | Fade in and out, in frames. For sound it is the volume. 0 removes; omitted keeps. |
| `definir` | `nome, propriedade, valor` | Set a property. |

Properties for `definir`: `mute`, `blend_alpha` (0 to 1), `blend_type` (`ALPHA_OVER`, `CROSS`, `ADD`, `REPLACE`...), `color_multiply`, `color_saturation`, `use_translation`, `transform.offset_x`, `transform.offset_y` (pixels), `volume`, `pitch`, `pan`, the text ones in "Text outline, glow and effects", and for text `text`, `font_size`, `location` (`[x, y]` from 0 to 1, y=0 at the bottom), `align_x`, `align_y`, `wrap_width` (0 to 1), `use_shadow`, `color`.

Check the fade of a strip in `seq_estado` before trimming or moving it inside a transition. If the state shows `animacao_propria`, the user animated opacity or volume: do not change the fade.

## Shortcuts with `op_executar`

`op_executar` takes `nome` (operator) and `args`.

| Operator | `args` | What for |
|---|---|---|
| `sequencer.add_images` | `directory` (ends with a slash), `files` (`[{"name": "a.png"}]`), `seconds`, `use_markers` | Many images in a row from the current frame, in name order. With `use_markers`, the image changes at each marker (music beat). |
| `sequencer.import_cuts` | `filepath` (.txt) | Builds the image track from a cut list, one `time \| file` line per cut (seconds or min:s). Images sit beside the list or in `images/`. |
| `sequencer.import_subtitles` | `filepath` (.srt), `height` (0 to 1) | One text strip per subtitle. |
| `sequencer.transition_add` | `strip`, `frames`, `type` | The strip must start where another one ends. `type`: `CROSS`, `GAMMA`, `BLACK`, `WHITE`, `BLUR`, `WIPE_LEFT`, `WIPE_RIGHT`, `WIPE_UP`, `WIPE_DOWN`, `IRIS_IN`, `IRIS_OUT`, `CLOCK`, `PUSH_LEFT`, `PUSH_RIGHT`, `PUSH_UP`, `PUSH_DOWN`, `ZOOM`, `SPIN`. |
| `sequencer.effect_apply` | `strip`, `effect` | Pictures and videos only. `effect`: `BW`, `VIVID`, `WARM`, `COLD`, `DARK`, `BRIGHT`, `SEPIA`, `VINTAGE`, `CONTRAST`, `VAPORWAVE`, `MIRROR`, `ZOOM_IN`, `ZOOM_OUT`, `NONE` (removes everything). With zoom, the original strip shows as `mute`: do not unmute it; to delete it, apply `NONE` first. |
| `sequencer.animation_set` | `strip`, `side` (`in` or `out`), `type`, `frames`, `direction` | Entrance or exit of a picture, video or text. `type`: `NONE`, `FADE`, `APPEAR`, `SLIDE`, `SLIDE_BOUNCE`, `SCALE`, `SCALE_BOUNCE`, `EXPAND`, `TYPE`. `TYPE` is the typewriter: text only, and no other animation on the same strip. `direction` (`LEFT`, `RIGHT`, `UP`, `DOWN`) applies to the `SLIDE` types. |
| `sequencer.shape_add` | `item`, `use_color`, `color` (`[r, g, b]` from 0 to 1) | Built-in library, 3 s from the current frame. `item`: `CIRCLE`, `RING`, `SQUARE`, `ROUNDED`, `BAR`, `TRIANGLE`, `STAR`, `HEART`, `ARROW_RIGHT`, `ARROW_LEFT`, `ARROW_UP`, `ARROW_DOWN`, `ARROW_DIAGONAL`, `CHECK`, `CROSSMARK`, `HIGHLIGHT`, `UNDERLINE`, `MARKER`, `BUBBLE`, `BORDER`, `BORDER_THICK`, `BORDER_ROUND`, `CORNERS`, `CINEMA`, `VIGNETTE`, `BG_BLACK`, `BG_NIGHT`, `BG_SUNSET`, `BG_OCEAN`, `BG_FOREST`, `BG_PAPER`, `BG_DOTS`; openings with text: `OPEN_NIGHT`, `OPEN_SUNSET`, `END_THANKS`. The pictures are written to `age_biblioteca`, next to the project. |

Change the current frame with `propriedade_definir` on `bpy.context.scene.frame_current`.

## Audio effects

`sequencer.audio_fx_apply` writes a new WAV to the `sounds` folder next to the project and the strip uses it; the original file is not changed.

- `effect`: `NONE`, `ECHO`, `CAVE`, `RADIO`, `ROBOT`, `CHIPMUNK` (thin voice), `GIANT` (deep voice), `REVERSE`.
- `amount` (0 to 1, default 0.7): effect intensity. `bass` and `treble` (0 to 1): boost. `normalize`: volume by the peak.
- Whatever you leave out stays as the strip already has it. Applying again starts from the original, so nothing stacks. `{"strip": "voice", "remove": true}` restores the original.
- `CHIPMUNK` shortens the strip and `GIANT` lengthens it: check `seq_estado` afterwards.
- `seq_estado` shows `efeito_audio` on strips that have an effect. You cannot hear the result: ask the user to check it.

```json
{"nome": "sequencer.audio_fx_apply", "args": {"strip": "voice", "effect": "ECHO", "amount": 0.5}}
```

## Text outline, glow and effects

With `definir`, on text strips:

| Property | Value |
|---|---|
| `use_outline`, `outline_color`, `outline_width` | outline (width in pixels) |
| `use_glow`, `glow_color`, `glow_size` | glow around the letters |
| `use_shadow`, `shadow_color`, `shadow_offset` (`[x, y]`), `shadow_blur` | shadow |
| `text_effect` | `NONE`, `SMOKE`, `FIRE` or `SPARKS` (animated) |
| `smoke_color`, `fire_color`, `spark_color` (`[r, g, b]`) | effect color |
| `effect_size` (pixels), `effect_speed` | effect size and pace |

Outline, glow and shadow colors take the same number of components as the text `color`: if the batch refuses, the message says how many. Animated effects make rendering slower.

## Exporting

`seq_exportar` with `arquivo` (full path, `.mp4`, not existing yet) and optional `porcentagem` (10 to 100; use 50 for a draft). It renders a copy of the project without freezing the editor. Call it again **with no arguments** until it answers `pronto` (done). `op_executar` does not export.

## Not possible from here yet

- Creating free keyframes (text following a path). There are animated entrances and exits (`sequencer.animation_set`) and a slow zoom (`sequencer.effect_apply`).
| `sequencer.special_effect` | `strip`, `kind` | Turns an effect on or off in the strip (call again to turn off). `kind`: `CHROMA_KEY` (green screen: what becomes transparent shows the strip below), `PIXELATE`, `VHS`. The settings live in the strip modifiers. Do not open a project saved with them in an older engine version. |
| `sequencer.set_speed` | `strip`, `speed` (0.1 to 10) | Video only. The duration follows (2 = half) and what comes later adjusts. The sound, a separate strip, **does not change speed**: tell the user. |
| `sequencer.audio_fx_apply` | `strip`, `effect`, `amount`, `bass`, `treble`, `normalize`, `remove` | Sound strips only (not the picture one). See "Audio effects". |
| `sequencer.fade_set` | `strip`, `fade_in`, `fade_out` | In frames; same as the `fade` operation. |
- Generating photos, music or voice. The library has shapes, arrows, frames, backgrounds and openings (`sequencer.shape_add`); anything else needs existing files.
- Dragging directly on the preview.

## Example

Three 3 s photos with a title, music and fade, in a 30 fps project:

```json
{"operacoes": [
  {"op": "add_imagem", "nome": "photo1", "arquivo": "C:/photos/1.jpg", "inicio": 1,   "canal": 2, "duracao": 90},
  {"op": "add_imagem", "nome": "photo2", "arquivo": "C:/photos/2.jpg", "inicio": 91,  "canal": 2, "duracao": 90},
  {"op": "add_imagem", "nome": "photo3", "arquivo": "C:/photos/3.jpg", "inicio": 181, "canal": 2, "duracao": 90},
  {"op": "add_texto",  "nome": "title", "texto": "My trip", "inicio": 1, "canal": 10, "duracao": 75},
  {"op": "definir",    "nome": "title", "propriedade": "location", "valor": [0.5, 0.1]},
  {"op": "fade",       "nome": "title", "entrada": 15, "saida": 15},
  {"op": "add_som",    "nome": "music", "arquivo": "C:/photos/music.mp3", "inicio": 1, "canal": 1}
]}
```

Then: `frame_end` = 270, `transition_add` on `photo2` and `photo3`, `seq_quadro` on frames 1, 85 and 200, and `seq_exportar`. The music runs to the end of the file, but only the scene range is exported.
