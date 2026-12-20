# Anastacio Engine para vídeo: guia para IA

Este guia ensina uma IA (Claude Code ou outro cliente MCP) a montar um vídeo no **Video Sequencer** da Anastacio Engine. Para programar jogos, use a referência da API Python (`anastacio-api-pt.zip`), que é outro arquivo.

## Conexão

As ferramentas vêm do servidor MCP `anastacio-criador` (pasta `tools/` do repositório [anastacio-docs](https://github.com/AnastacioGames/anastacio-docs), só precisa de Python):

```
claude mcp add anastacio-criador -- python tools/anastacio_criador_mcp.py --editor "C:/caminho/AnastacioEngine.exe"
```

1. `projeto_conectar` com `projeto` = caminho do `.range`. Se o usuário já abriu o editor com o **Controle por IA** ligado, chame sem argumentos para usar a mesma janela.
2. O projeto precisa ter sido salvo uma vez. Sem nome de arquivo não há backup nem `projeto_salvar`: peça ao usuário para salvar.
3. No modo "só observar" nada muda até o usuário liberar (`pedir_liberacao`).

## Fluxo de trabalho

1. `seq_estado`: leia antes de mexer. Guarde a `revisao`.
2. `seq_editar` com `simular: true`: confira o resultado.
3. `seq_editar` com a `revisao`: aplica. Se o usuário mexeu nesse meio tempo, é recusado; leia o estado de novo.
4. `seq_folha`: veja a montagem inteira numa imagem só; `seq_quadro` mostra um frame maior (meio das transições, texto pequeno). Não diga que ficou bom sem olhar.
5. `projeto_salvar` quando o usuário quiser manter.
6. `seq_exportar`: gera o MP4.

Para desfazer a última edição: `op_executar` com `nome: "ed.undo"`.

## Tempo, canais e textos

- Tudo é em **frames**. `frame = inicio_da_cena + segundos × fps` (o `fps` vem no `seq_estado`).
- `inicio` é o primeiro frame visível; `fim` é o primeiro depois da strip (**exclusivo**). Duas strips encostadas: o `fim` de uma é o `inicio` da outra.
- Canais de 1 a 32. O canal maior fica **por cima**. No mesmo canal as strips não podem se sobrepor.
- Organização sugerida: música no canal 1, imagens e vídeos no 2, textos do 10 em diante. Deixe livres os canais 3 a 9: as transições sobem para eles, e nada acima das imagens fica escondido.
- Só é exportado o intervalo da cena. Ajuste com `propriedade_definir` em `bpy.context.scene.frame_start` e `frame_end` (`frame_end` é **inclusivo**: o `fim` da última strip menos 1).
- Tamanho e fps: `bpy.context.scene.render.resolution_x`, `resolution_y`, `fps`. Defina antes de montar; mudar o fps depois muda a duração em segundos. Vertical: 1080×1920. Horizontal: 1920×1080.

## Operações do `seq_editar`

O lote é validado inteiro antes; se uma operação falha, nada muda. Caminhos de arquivo completos.

| `op` | Campos | Observações |
|---|---|---|
| `add_imagem` | `nome, arquivo, inicio, canal, duracao` | |
| `add_video` | `nome, arquivo, inicio, canal, duracao?` | Só a imagem. Sem `duracao`, usa a do arquivo, e o canal precisa estar livre dali em diante. |
| `add_som` | `nome, arquivo, inicio, canal` | Também traz o áudio de um arquivo de vídeo. A duração vem do arquivo, e o canal precisa estar livre dali em diante. |
| `add_texto` | `nome, texto, inicio, canal, duracao` | |
| `mover` | `nome, inicio?, canal?` | |
| `aparar` | `nome, inicio?, fim?` | Som não se apara aqui. |
| `apagar` | `nome` | |
| `fade` | `nome, entrada, saida` | Em frames. Em som, é o volume. 0 tira; omitido mantém. |
| `definir` | `nome, propriedade, valor` | Ver abaixo. |

Propriedades de `definir`: `mute`, `blend_alpha` (0 a 1), `blend_type` (`ALPHA_OVER`, `CROSS`, `ADD`, `REPLACE`...), `color_multiply`, `color_saturation`, `use_translation`, `transform.offset_x`, `transform.offset_y` (pixels), `volume`, `pitch`, `pan`, as de texto da seção "Texto com contorno, brilho e efeitos", e para texto `text`, `font_size`, `location` (`[x, y]` de 0 a 1, com y=0 embaixo), `align_x`, `align_y`, `wrap_width` (0 a 1), `use_shadow`, `color`.

Não apare nem mova uma strip no meio de uma transição sem conferir o fade dela no `seq_estado`. Se o estado mostrar `animacao_propria`, o usuário animou a opacidade ou o volume: não troque o fade.

## Atalhos com `op_executar`

`op_executar` recebe `nome` e `args`.

| Operador | `args` | Para quê |
|---|---|---|
| `sequencer.add_images` | `directory` (termina em barra), `files` (`[{"name": "a.png"}]`), `seconds`, `use_markers` | Várias imagens em sequência a partir do frame atual, em ordem de nome. Com `use_markers`, troca de imagem em cada marcador (batida da música). |
| `sequencer.import_cuts` | `filepath` (.txt) | Monta a faixa de imagens por uma lista de cortes, uma linha `tempo \| arquivo` por corte (segundos ou min:s). As imagens ficam ao lado da lista ou em `imagens/`. |
| `sequencer.import_subtitles` | `filepath` (.srt), `height` (0 a 1) | Uma strip de texto por legenda. |
| `sequencer.transition_add` | `strip`, `frames`, `type` | A strip precisa começar onde outra termina. `type`: `CROSS`, `GAMMA`, `BLACK`, `WHITE`, `BLUR`, `WIPE_LEFT`, `WIPE_RIGHT`, `WIPE_UP`, `WIPE_DOWN`, `IRIS_IN`, `IRIS_OUT`, `CLOCK`, `PUSH_LEFT`, `PUSH_RIGHT`, `PUSH_UP`, `PUSH_DOWN`, `ZOOM`, `SPIN`. |
| `sequencer.effect_apply` | `strip`, `effect` | Só imagem e vídeo. `effect`: `BW`, `VIVID`, `WARM`, `COLD`, `DARK`, `BRIGHT`, `SEPIA`, `VINTAGE`, `CONTRAST`, `VAPORWAVE`, `MIRROR`, `ZOOM_IN`, `ZOOM_OUT`, `NONE` (tira tudo). Com zoom, a strip original aparece como `mudo`: não desmute; para apagá-la, aplique `NONE` antes. |
| `sequencer.animation_set` | `strip`, `side` (`in` ou `out`), `type`, `frames`, `direction` | Entrada ou saída de imagem, vídeo ou texto. `type`: `NONE`, `FADE`, `APPEAR`, `SLIDE`, `SLIDE_BOUNCE`, `SCALE`, `SCALE_BOUNCE`, `EXPAND`, `TYPE`. `TYPE` é a máquina de escrever: só texto e sem outra animação na mesma strip. `direction` (`LEFT`, `RIGHT`, `UP`, `DOWN`) vale para os `SLIDE`. |
| `sequencer.shape_add` | `item`, `use_color`, `color` (`[r, g, b]` de 0 a 1) | Biblioteca da engine, 3 s a partir do frame atual. `item`: `CIRCLE`, `RING`, `SQUARE`, `ROUNDED`, `BAR`, `TRIANGLE`, `STAR`, `HEART`, `ARROW_RIGHT`, `ARROW_LEFT`, `ARROW_UP`, `ARROW_DOWN`, `ARROW_DIAGONAL`, `CHECK`, `CROSSMARK`, `HIGHLIGHT`, `UNDERLINE`, `MARKER`, `BUBBLE`, `BORDER`, `BORDER_THICK`, `BORDER_ROUND`, `CORNERS`, `CINEMA`, `VIGNETTE`, `BG_BLACK`, `BG_NIGHT`, `BG_SUNSET`, `BG_OCEAN`, `BG_FOREST`, `BG_PAPER`, `BG_DOTS`; aberturas com texto: `OPEN_NIGHT`, `OPEN_SUNSET`, `END_THANKS`. As imagens são gravadas em `age_biblioteca`, ao lado do projeto. |
| `sequencer.special_effect` | `strip`, `kind` | Liga ou desliga um efeito na strip (chamar de novo desliga). `kind`: `CHROMA_KEY` (tela verde: o que for transparente mostra a strip de baixo), `PIXELATE`, `VHS`. Os ajustes ficam nos modificadores da strip. Projeto salvo com eles não deve ser aberto em versão anterior da engine. |
| `sequencer.set_speed` | `strip`, `speed` (0.1 a 10) | Só vídeo. A duração acompanha (2 = metade) e o que vem depois se ajusta. O som, que é outra strip, **não muda de velocidade**: avise o usuário. |
| `sequencer.audio_fx_apply` | `strip`, `effect`, `amount`, `bass`, `treble`, `normalize`, `remove` | Só strip de som (não a de imagem). Ver "Efeitos de áudio". |
| `sequencer.fade_set` | `strip`, `fade_in`, `fade_out` | Em frames; o mesmo que a operação `fade`. |

O frame atual se muda com `propriedade_definir` em `bpy.context.scene.frame_current`.

## Efeitos de áudio

`sequencer.audio_fx_apply` grava um WAV novo na pasta `sounds`, ao lado do projeto, e a strip passa a usá-lo; o arquivo original não muda.

- `effect`: `NONE`, `ECHO`, `CAVE`, `RADIO`, `ROBOT`, `CHIPMUNK` (voz fina), `GIANT` (voz grossa), `REVERSE`.
- `amount` (0 a 1, padrão 0.7): intensidade do efeito. `bass` e `treble` (0 a 1): reforço de grave e agudo. `normalize`: volume pelo pico.
- O que você não informar fica como já está na strip. Aplicar de novo parte do original, sem acumular. `{"strip": "voz", "remove": true}` volta ao original.
- `CHIPMUNK` encurta a strip e `GIANT` alonga: confira o `seq_estado` depois.
- O `seq_estado` mostra `efeito_audio` nas strips que têm efeito. Você não ouve o resultado: peça ao usuário para conferir.

```json
{"nome": "sequencer.audio_fx_apply", "args": {"strip": "voz", "effect": "ECHO", "amount": 0.5}}
```

## Texto com contorno, brilho e efeitos

Com `definir`, em strips de texto:

| Propriedade | Valor |
|---|---|
| `use_outline`, `outline_color`, `outline_width` | contorno (largura em pixels) |
| `use_glow`, `glow_color`, `glow_size` | brilho em volta das letras |
| `use_shadow`, `shadow_color`, `shadow_offset` (`[x, y]`), `shadow_blur` | sombra |
| `text_effect` | `NONE`, `SMOKE`, `FIRE` ou `SPARKS` (animados) |
| `smoke_color`, `fire_color`, `spark_color` (`[r, g, b]`) | cor do efeito |
| `effect_size` (pixels), `effect_speed` | tamanho e ritmo do efeito |

As cores de contorno, brilho e sombra têm o mesmo número de componentes que o `color` do texto: se o lote recusar, a mensagem diz quantos. Os efeitos animados deixam o render mais lento.

## Exportar

`seq_exportar` com `arquivo` (caminho completo, `.mp4`, que ainda não exista) e `porcentagem` opcional (10 a 100; use 50 para um rascunho). Ele renderiza uma cópia do projeto sem travar o editor. Chame de novo **sem argumentos** até responder `pronto`. O `op_executar` não aceita exportar.

## O que ainda não dá para fazer por aqui

- Criar keyframes soltos (texto que segue um caminho). Há entrada e saída animadas (`sequencer.animation_set`) e zoom lento (`sequencer.effect_apply`).
- Gerar fotos, música ou voz. Há formas, setas, quadros, fundos e aberturas na biblioteca (`sequencer.shape_add`); o resto precisa de arquivos que já existem.
- Movimentar direto no preview.

## Exemplo

Três fotos de 3 s com título, música e fade, num projeto a 30 fps:

```json
{"operacoes": [
  {"op": "add_imagem", "nome": "foto1", "arquivo": "C:/fotos/1.jpg", "inicio": 1,   "canal": 2, "duracao": 90},
  {"op": "add_imagem", "nome": "foto2", "arquivo": "C:/fotos/2.jpg", "inicio": 91,  "canal": 2, "duracao": 90},
  {"op": "add_imagem", "nome": "foto3", "arquivo": "C:/fotos/3.jpg", "inicio": 181, "canal": 2, "duracao": 90},
  {"op": "add_texto",  "nome": "titulo", "texto": "Minha viagem", "inicio": 1, "canal": 10, "duracao": 75},
  {"op": "definir",    "nome": "titulo", "propriedade": "location", "valor": [0.5, 0.1]},
  {"op": "fade",       "nome": "titulo", "entrada": 15, "saida": 15},
  {"op": "add_som",    "nome": "musica", "arquivo": "C:/fotos/musica.mp3", "inicio": 1, "canal": 1}
]}
```

Depois: `frame_end` = 270, `transition_add` em `foto2` e em `foto3`, `seq_quadro` nos frames 1, 85 e 200, e `seq_exportar`. A música vai até o fim do arquivo, mas só o intervalo da cena é exportado.
