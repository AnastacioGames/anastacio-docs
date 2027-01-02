---
title: Um frame do jogo
description: O que a engine faz, em ordem, a cada frame.
sidebar:
  label: 4 · Um frame
  order: 4
fontes:
  - source/source/gameengine/Ketsji/KX_KetsjiEngine.cpp
  - source/source/gameengine/Ketsji/KX_SimulationPipeline.cpp
  - source/source/gameengine/Ketsji/KX_RenderPipeline.cpp
  - source/source/gameengine/Launcher/LA_Launcher.cpp
  - source/source/gameengine/Ketsji/KX_Scene.cpp
  - source/source/gameengine/Ketsji/KX_SceneCutscene.cpp
conferido: 336af196
---

<div class="ae-x">
<span class="ae-x-eyebrow">Parada 4 de 5</span>
<p class="ae-x-cap">Os três caminhos de entrada (player, Play no editor e navegador) chegam ao mesmo <code>LA_Launcher::EngineNextFrame()</code>. No desktop um laço chama cada frame; na Web quem chama é o navegador, um frame por vez.</p>
<div class="ae-x-lanes">
<div class="ae-x-lane">
<span class="ae-x-eyebrow">Trilha A</span>
<span class="ae-x-title">NextFrame()</span>
<ol class="ae-x-steps">
<li>ImGui e eventos de joystick</li>
<li>Roda a simulação<small>trilha B, uma vez por frame</small></li>
<li>Limpa input e mensagens</li>
<li>Carrega e libera libs, troca de cena<small>KX_SceneScheduler; a transição com efeito de tela é do KX_SceneTransition</small></li>
<li>Decide se desenha<small>m_doRender</small></li>
</ol>
<span class="ae-x-go">KX_KetsjiEngine.cpp</span>
</div>
<div class="ae-x-lane hot">
<span class="ae-x-eyebrow">Trilha B · para cada cena</span>
<span class="ae-x-title">Simulação</span>
<ol class="ae-x-steps"><i class="ae-x-pulse" aria-hidden="true"></i>
<li class="opt novo">Rede: aplica o que chegou<small>só com sessão multiplayer</small></li>
<li>Atividade dos objetos</li>
<li>Cutscene e seus eventos<small>falas, tomadas de câmera com transição, Object Animation, fade; Tab/Start pula</small></li>
<li>Lógica: sensores e controladores</li>
<li>Atuadores</li>
<li>Animações e deformação<small>depois da lógica, como na BGE/UPBGE</small></li>
<li>Terremoto e física Bullet<small>campos de força marcados com Enabled in Game</small></li>
<li class="novo">Trilho do Game Trace, LOD/HLOD, sol automático</li>
<li>Hierarquia e Game FX da câmera</li>
<li class="novo">Partículas GPU, chuva, raios, flicker das luzes</li>
<li class="opt novo">Rede: servidor envia o estado<small>só com sessão multiplayer</small></li>
</ol>
<span class="ae-x-go">KX_SimulationPipeline.cpp</span>
</div>
<div class="ae-x-lane">
<span class="ae-x-eyebrow">Trilha C · se m_doRender</span>
<span class="ae-x-title">Render()</span>
<ol class="ae-x-steps">
<li>Começa o frame</li>
<li>Sombras<small>KX_ShadowRenderer</small></li>
<li>Render-to-texture e probes<small>cube maps e Light Probe Volume; etapa render.probes no relatório</small></li>
<li>Cada câmera: culling, LOD/HLOD, desenho e céu<small>Static Batch junta malhas; Depth Pre-Pass opcional; o céu vem depois dos sólidos, só onde sobrou buraco, e antes dos transparentes</small></li>
<li>Chuva e filtros 2D da cena<small>superfícies molhadas, efeito debaixo da água, Volumetric Lighting, Color Grading, TAA (com upscaling), FXAA, lente, customizados</small></li>
<li class="opt novo">Cenas de HUD por cima da imagem já ampliada<small>só com TAA Upscaling</small></li>
<li>post_draw do Python, Frame X-ray, ImGui, debug e troca de buffers<small>bgl/blf desenham sem luz; entre dois passos de lógica o ImGui redesenha o último quadro</small></li>
</ol>
<span class="ae-x-go">KX_RenderPipeline.cpp</span>
</div>
</div>
<p class="ae-x-legend"><span>sempre roda</span><span class="opt">só em certas condições</span><span class="novo">acrescentado pela Anastacio</span></p>
</div>

## Detalhes que importam

- **A simulação sempre roda; o desenho, não.** Quando o jogo está adiantado, a engine só calcula quanto dormir e pula o render.
- **Passo fixo com desenho interpolado.** Com **Fixed Timestep** ligado na cena (padrão em cenas novas desde a 0.6.1), a lógica avança em passos fixos e o desenho é interpolado entre o passo anterior e o atual, então o movimento fica liso mesmo quando o PC desenha em outro ritmo. Objetos teleportados não são suavizados. As caixas do Occlusion Culling acompanham a posição desenhada, então um objeto rápido não some na borda da tela. Com uma sessão de rede aberta o passo fixo liga sozinho, e cada passo vira um tick de rede.
- **Espera entre quadros spin/sleep.** Parte da espera dorme e só o final gira; a engine mede a precisão do sleep do sistema ao abrir, então o ritmo fica certo também no Wine. Na Web não há espera: o navegador já marca o ritmo, e a engine pula os frames dele que chegam antes da hora (60 FPS continuam 60 numa tela de 120 Hz).
- **Um relógio só, com escala.** Frame, lógica, animação, física e cutscene avançam pelo mesmo passo escalado: `setTimeScale` deixa tudo em câmera lenta junto, e escala 0 pausa a lógica. A cutscene tem relógio próprio, que para com a cena suspensa. O relógio externo foi descontinuado. Se preciso, as animações podem ignorar a escala com `Range.logic.setAnimationsUseTimeScale(False)`.
- **Modo foto com a cena suspensa.** Com a cena em `suspend()`, o Python ainda pode mover a câmera. Se o Depth of Field estiver ligado, a distância do foco da câmera ativa continua acompanhando; rastreio e tremor ficam parados.
- **TAA treme a câmera de propósito.** Com Render > TAA ligado, a projeção da câmera do jogo anda um pouco a cada frame e o filtro mistura o quadro novo com o histórico. Culling, picking e as matrizes da câmera no Python não veem esse tremor. Em tela dividida e em estéreo o TAA fica sem tremor e sem histórico, só com a nitidez.
- **Animações depois da lógica.** Como na BGE/UPBGE: uma action em `delta_location` ainda move um objeto cujo script define `worldPosition` a cada frame (o delta entra por cima). Logo depois a hierarquia é atualizada, para corpos cinemáticos e pais de osso chegarem certos na física.
- **TAA com movimento e upscaling.** Os materiais gravam o movimento de cada objeto rígido e opaco num alvo extra, e o TAA usa isso para não deixar rastro. Com **Upscaling** (Off/Quality/Balanced/Performance, ou `filterManager.taaUpscale`) a cena é desenhada menor e o TAA amplia para o tamanho da janela; cenas de HUD por cima são desenhadas já no tamanho da janela. Se uma cena de HUD tiver filtro 2D ativo, o frame volta à ampliação simples.
- **Aquecimento de shaders ao abrir.** Na primeira entrada, a cena inicial é convertida como o jogo a converte e os shaders que ela compila vão para o cache depois do primeiro frame; o jogo segue sem reiniciar e sem carregar a cena de novo. Uma janela avisa que os shaders estão compilando, para não parecer travado. O caminho antigo (converter tudo e carregar de novo) continua para os arquivos de LibLoad listados em `<jogo>.warmup` e com `RANGE_WARMUP_RESTART=1`.
- **ESC na Web.** No navegador o ESC sai da tela cheia, então não encerra o jogo; outra tecla de saída escolhida pelo jogo encerra. Qualquer fim do laço avisa a página (antes a tela congelava no último quadro).
- **Cena rodando sem aparecer.** Com `KX_Scene.visible = False` a cena continua simulando, mas sai do render; o céu passa para a próxima cena. Com `KX_Scene.shadowWarmup = True` ela ainda desenha os mapas de sombra: uma tela de loading por cima esconde esse trabalho.
- **Luz no ar e água.** O Volumetric Lighting escolhe a cada frame as lâmpadas Point e Spot mais fortes para a câmera e o Sol mais forte; o efeito debaixo da água também é atualizado a cada frame. Os dois são filtros 2D da cena e chegaram na 0.8.0.
- **Static Batch automático.** Em cenas novas o Auto Static Batch já vem ligado e junta as malhas estáticas no desenho.
- **Tela de carregamento.** O player mostra "Please Wait" com barra de progresso enquanto converte a cena inicial.
- **Cena que entra escondida.** `addScene(..., visible=False)` evita que o céu da cena apareça no primeiro quadro.
- **Web: ritmo pela taxa da tela.** A taxa de atualização é medida pelo `requestAnimationFrame` e escolhe o ritmo: até 60 Hz todo frame roda; em múltiplos (120, 180, 240 Hz) os frames do meio são pulados; em outras taxas (75, 90, 144, 165 Hz) todo frame é desenhado, com a lógica em passos fixos e interpolação. Uma mudança precisa durar meio segundo para valer, e o passo fixo aceita 2 ms de folga para o jitter do navegador.
- **A hierarquia é atualizada várias vezes:** depois da lógica, dos atuadores e da física. A trilha B resume isso numa etapa.
- **Oclusão que se desliga sozinha.** Com **Automatic Occluders**, a cada 30 quadros a câmera ativa roda o outro modo só para contar os objetos visíveis; em campo aberto, onde a oclusão esconde pouco, ela fica desligada e não gasta CPU.
- **Medir cada etapa:** o menu Performance mostra o tempo de cada trecho do frame, e o Draw Call Debugger mostra o custo de GPU de cada draw do passe principal. A física mostra também quantos substeps rodou no frame. Veja [Performance](/anastacio-docs/guias/performance/).

<div><a class="ae-x ae-x-next" href="/anastacio-docs/por-dentro/plataformas/"><div><span class="ae-x-eyebrow">Última parada</span><strong>5 · Plataformas</strong></div><span class="ae-x-go">abrir →</span></a></div>
