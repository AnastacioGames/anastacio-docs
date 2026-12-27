# Anastacio Engine - Referência da API Python (fatiada para IA)

Como usar (para IA):
1. Leia **GUIA.md** uma vez: regras da engine e armadilhas comuns.
2. Ache a classe ou módulo abaixo e abra só essa página (ou use `busca.json` / a ferramenta `api_buscar`). Para saber como montar um recurso inteiro (idiomas, Smart Components, multiplayer...), abra o guia em **guias/**.
3. Páginas grandes têm um arquivo de visão geral e partes: `--props` (atributos), `--funcs` (métodos e funções), `--consts` (constantes).
4. Não invente funções: se um nome não está nestas páginas, ele não existe na API.

124 páginas, 2217 itens. Guia: [GUIA.md](GUIA.md). Busca: `busca.json`.

## Módulos

- [Range.audio](paginas/Range.audio.md) - Módulo `Range.audio` da Anastacio Engine. Também acessível como `bge.audio`. (37 itens)
- [Range.constraints](paginas/Range.constraints.md) - A Bullet Physics cuida da detecção de colisão e da dinâmica de corpos rígidos da game engine. (52 itens)
- [Range.events](paginas/Range.events.md) - Este módulo guarda as constantes de teclas usadas pelo SCA_KeyboardSensor. (135 itens)
- [Range.imgui](paginas/Range.imgui.md) - Módulo `Range.imgui` da Anastacio Engine. Também acessível como `bge.imgui`. (42 itens)
- [Range.logic](paginas/Range.logic.md) - Módulo com as funções de lógica do jogo, importado automaticamente no namespace dos controladores Python. (358 itens; partes: props, funcs, consts)
- [Range.network](paginas/Range.network.md) - Módulo `Range.network` da Anastacio Engine. Também acessível como `bge.network`. (36 itens)
- [Range.network.steam](paginas/Range.network.steam.md) - Módulo `Range.network.steam` da Anastacio Engine. Também acessível como `bge.network.steam`. (8 itens)
- [Range.render](paginas/Range.render.md) - Exemplo usando um `Range.types.SCA_MouseSensor` e dois `Range.types.KX_ObjectActuator` para fazer o mouse look: (70 itens)
- [Range.texture](paginas/Range.texture.md) - O módulo `Range.texture` permite manipular texturas durante o jogo. A textura pode vir de várias fontes: arquivos de vídeo, arquivos de imagem, captura de vídeo, buffer de memória, (162 itens; partes: props, funcs, consts)
- [Range.track](paginas/Range.track.md) - Dados de pista gravados pelo Track Tool (`Range.track`; `bge.track` também funciona). (19 itens)

## Tipos

- [BL_ActionActuator](paginas/BL_ActionActuator.md) - Os atuadores Action aplicam uma action a um ator. (12 itens)
- [BL_ArmatureActuator](paginas/BL_ArmatureActuator.md) - Os atuadores Armature mudam a condição das constraints em armatures. (6 itens)
- [BL_ArmatureBone](paginas/BL_ArmatureBone.md) - Proxy para a estrutura de bone do Blender. Todos os campos são somente leitura e seguem os nomes do RNA. Todos os atributos de espaço correspondem à rest pose. (15 itens)
- [BL_ArmatureChannel](paginas/BL_ArmatureChannel.md) - Proxy para um canal de pose da armature. Permite ler e definir a pose da armature. Os atributos são iguais aos do RNA, mas a maioria é somente leitura. (34 itens)
- [BL_ArmatureConstraint](paginas/BL_ArmatureConstraint.md) - Proxy para uma constraint de armature. Permite mudar a constraint em tempo real. Obtido por `BL_ArmatureObject`.constraints. (14 itens)
- [BL_ArmatureObject](paginas/BL_ArmatureObject.md) - Um objeto armature. (6 itens)
- [BL_Shader](paginas/BL_Shader.md) - BL_Shader é uma classe usada para compilar e usar scripts de shader personalizados. Suporta vertex, fragment e geometry shaders. O shader é compilado com um cabeçalho gerado para o (26 itens)
- [BL_Texture](paginas/BL_Texture.md) - Um objeto de textura com os atributos de uma textura de material. (19 itens)
- [EXP_BaseListValue](paginas/EXP_BaseListValue.md) - Classe `Range.types.EXP_BaseListValue`. (7 itens)
- [EXP_BaseListWrapper](paginas/EXP_BaseListWrapper.md) - Classe `Range.types.EXP_BaseListWrapper`. (1 itens)
- [EXP_ListValue](paginas/EXP_ListValue.md) - Este é um objeto parecido com lista, usado internamente pela game engine, que na maioria dos casos se comporta como uma lista Python. (7 itens)
- [EXP_ListWrapper](paginas/EXP_ListWrapper.md) - Uma lista somente leitura que envolve uma sequência pertencente a um objeto, por exemplo `KX_MeshBuilderSlot.vertices` ou `KX_AnimationEventManager.events`. Suporta as operações us (1 itens)
- [EXP_PropValue](paginas/EXP_PropValue.md) - sem descrição (0 itens)
- [EXP_PyObjectPlus](paginas/EXP_PyObjectPlus.md) - EXP_PyObjectPlus é a classe base da maioria dos outros tipos da Game Engine. (1 itens)
- [EXP_Value](paginas/EXP_Value.md) - Esta classe é a base de outras classes. (1 itens)
- [KX_2DFilter](paginas/KX_2DFilter.md) - Objeto de shader de filtro 2D. Pode ser alterado com as funções de `BL_Shader`. (13 itens)
- [KX_2DFilterManager](paginas/KX_2DFilterManager.md) - Gerenciador de filtros 2D, usado para adicionar, remover e achar filtros numa cena. (31 itens)
- [KX_2DFilterOffScreen](paginas/KX_2DFilterOffScreen.md) - Off screen personalizado de filtro 2D. (4 itens)
- [KX_AddObjectActuator](paginas/KX_AddObjectActuator.md) - Atuador Edit Object (no modo Add Object) (6 itens)
- [KX_AnimationEvent](paginas/KX_AnimationEvent.md) - Um evento de animação de um objeto: dispara em quadros-gatilho de uma ação e pode chamar uma função Python (`module.function`). Obtenha em `KX_AnimationEventManager.events`. (2 itens)
- [KX_AnimationEventManager](paginas/KX_AnimationEventManager.md) - Guarda os eventos de animação de um objeto. Obtenha em `KX_GameObject.animationEventManager`. (1 itens)
- [KX_ArmatureSensor](paginas/KX_ArmatureSensor.md) - O sensor de armature detecta condições em armatures. (3 itens)
- [KX_BatchGroup](paginas/KX_BatchGroup.md) - O batch group é uma classe que contém uma malha resultante da junção das malhas usadas por objetos. As malhas são juntadas com a transformação dos objetos que as usam. Uma instânci (5 itens)
- [KX_BlenderMaterial](paginas/KX_BlenderMaterial.md) - Esta é a interface para os materiais na game engine. (20 itens)
- [KX_BoundingBox](paginas/KX_BoundingBox.md) - Uma caixa de volume de um game object. Usada para ler e alterar a caixa de volume ou AABB. (6 itens)
- [KX_Camera](paginas/KX_Camera.md) - Um objeto de câmera. (81 itens)
- [KX_CameraActuator](paginas/KX_CameraActuator.md) - Aplica mudanças a uma câmera. (6 itens)
- [KX_ChangeColorActuator](paginas/KX_ChangeColorActuator.md) - Muda a cor do objeto dono do atuador. Eventos negativos não fazem nada. (3 itens)
- [KX_CharacterWrapper](paginas/KX_CharacterWrapper.md) - Um wrapper que expõe as opções de física de personagem. (16 itens)
- [KX_CollisionContactPoint](paginas/KX_CollisionContactPoint.md) - Um ponto de contato de colisão passado aos callbacks de colisão. (8 itens)
- [KX_CollisionSensor](paginas/KX_CollisionSensor.md) - O sensor de colisão detecta colisões entre objetos. (6 itens)
- [KX_ConstraintActuator](paginas/KX_ConstraintActuator.md) - Um atuador Constraint limita a posição, rotação, distância ou orientação de um objeto. (11 itens)
- [KX_ConstraintWrapper](paginas/KX_ConstraintWrapper.md) - KX_ConstraintWrapper (7 itens)
- [KX_CubeMap](paginas/KX_CubeMap.md) - API Python para texturas de cube map em tempo real. (0 itens)
- [KX_DynamicActuator](paginas/KX_DynamicActuator.md) - Atuador Dynamic. (2 itens)
- [KX_EndObjectActuator](paginas/KX_EndObjectActuator.md) - Atuador Edit Object (no modo End Object) (0 itens)
- [KX_FontObject](paginas/KX_FontObject.md) - Um objeto de fonte. (17 itens)
- [KX_GameActuator](paginas/KX_GameActuator.md) - O atuador de jogo carrega um novo arquivo .blend, reinicia o .blend atual ou fecha o jogo. (4 itens)
- [KX_GameObject](paginas/KX_GameObject.md) - Todos os objetos do jogo derivam desta classe. (232 itens; partes: props, funcs)
- [KX_InputSystem](paginas/KX_InputSystem.md) - Os mapas de entrada do jogo, disponíveis em `Range.logic.inputSystem`. Cada mapa é um arquivo JSON da pasta `KeyMapping`, ao lado do arquivo do jogo, e guarda tabelas de entrada (a (5 itens)
- [KX_InputTable](paginas/KX_InputTable.md) - Uma ação de um mapa de entrada (por exemplo "Jump" ou "Move"), com suas ligações. Obtenha em `KX_InputSystem.inputMaps`. O estado é o resultado de todas as ligações da tabela (tecl (4 itens)
- [KX_LibLoadStatus](paginas/KX_LibLoadStatus.md) - Um objeto com informações sobre uma operação LibLoad(). (5 itens)
- [KX_LightningActuator](paginas/KX_LightningActuator.md) - Faz um raio cair no objeto dono, através da cena. Eventos negativos não fazem nada. (1 itens)
- [KX_LightObject](paginas/KX_LightObject.md) - !Painel Lamp no editor, com os tipos Point, Sun, Spot, Hemi e Area (26 itens)
- [KX_LodLevel](paginas/KX_LodLevel.md) - Um nível de LOD do lod manager de um game object. (7 itens)
- [KX_LodManager](paginas/KX_LodManager.md) - Esta classe tem a lista de todos os níveis de detalhe usados por um game object. (3 itens)
- [KX_Mesh](paginas/KX_Mesh.md) - Um objeto de malha. (15 itens)
- [KX_MeshBuilder](paginas/KX_MeshBuilder.md) - Cria uma nova malha pelo Python, vértice por vértice. Crie um, adicione um slot para cada material, preencha os slots e chame `finish` para obter o `KX_Mesh`. (5 itens)
- [KX_MeshBuilderSlot](paginas/KX_MeshBuilderSlot.md) - Um slot de material de um `KX_MeshBuilder`: os vértices e índices que usam um material. Obtenha em `KX_MeshBuilder.addSlot` ou `KX_MeshBuilder.slots`. (15 itens)
- [KX_MicrophoneSensor](paginas/KX_MicrophoneSensor.md) - Reage ao nível do microfone. A primeira avaliação liga o microfone; ele é liberado quando o sensor é apagado. Os níveis vão de 0.0 a 1.0. (6 itens)
- [KX_MouseActuator](paginas/KX_MouseActuator.md) - O atuador Mouse controla a visibilidade do cursor do mouse e gira o objeto pai conforme o movimento do mouse. (14 itens)
- [KX_MouseFocusSensor](paginas/KX_MouseFocusSensor.md) - O sensor Mouse focus detecta quando o mouse está sobre o game object atual. (12 itens)
- [KX_MovementSensor](paginas/KX_MovementSensor.md) - Detecta quando o objeto dono se move mais que um limite entre duas avaliações, em um eixo ou em qualquer eixo. Positivo quando o movimento começa, negativo quando para. (2 itens)
- [KX_NavMeshObject](paginas/KX_NavMeshObject.md) - Interface Python para usar e controlar navigation meshes. (8 itens)
- [KX_NearSensor](paginas/KX_NearSensor.md) - O sensor near é uma forma especializada de sensor de toque. (2 itens)
- [KX_NetworkMessageActuator](paginas/KX_NetworkMessageActuator.md) - Atuador Message (4 itens)
- [KX_NetworkMessageSensor](paginas/KX_NetworkMessageSensor.md) - O logic brick do sensor Message. (4 itens)
- [KX_ObjectActuator](paginas/KX_ObjectActuator.md) - O atuador de objeto ("Motion Actuator") aplica força, torque, deslocamento, deslocamento angular, velocidade ou velocidade angular a um objeto. O controle servo permite regular a f (18 itens)
- [KX_ParentActuator](paginas/KX_ParentActuator.md) - O atuador parent define ou remove o objeto pai de um objeto. (4 itens)
- [KX_ParticleSystem](paginas/KX_ParticleSystem.md) - Emissor de partículas de GPU de um objeto. Obtenha em `KX_GameObject.particles` (ou `KX_GameObject.particlesMix`). Ele segue o objeto: quando o objeto é liberado, ler ou escrever q (36 itens)
- [KX_PlanarMap](paginas/KX_PlanarMap.md) - API Python para texturas de planar map em tempo real. (1 itens)
- [KX_PolyProxy](paginas/KX_PolyProxy.md) - Um polígono guarda o índice dos vértices que o formam. (20 itens)
- [KX_PythonComponent](paginas/KX_PythonComponent.md) - Um componente Python pode ser comparado a logic bricks Python com parâmetros. O componente Python é um script carregado pela UI; esse script define uma classe de componente herdand (5 itens)
- [KX_PythonJoystick](paginas/KX_PythonJoystick.md) - Uma interface Python para um joystick. (15 itens)
- [KX_PythonKeyboard](paginas/KX_PythonKeyboard.md) - O teclado atual. (7 itens)
- [KX_PythonMotion](paginas/KX_PythonMotion.md) - Sensores de movimento do dispositivo (celular ou tablet), disponíveis como `Range.logic.motion`. (11 itens)
- [KX_PythonMouse](paginas/KX_PythonMouse.md) - O mouse atual. (8 itens)
- [KX_RadarSensor](paginas/KX_RadarSensor.md) - O sensor radar é um sensor near com um objeto sensor em forma de cone. (5 itens)
- [KX_RaySensor](paginas/KX_RaySensor.md) - Um sensor Ray detecta o primeiro objeto numa direção. (14 itens)
- [KX_ReplaceMeshActuator](paginas/KX_ReplaceMeshActuator.md) - Atuador Edit Object, no modo Replace Mesh. (4 itens)
- [KX_Scene](paginas/KX_Scene.md) - Uma cena ativa, que dá acesso a objetos, câmeras, luzes e atributos da cena. (44 itens)
- [KX_SceneActuator](paginas/KX_SceneActuator.md) - Logic brick do atuador Scene. (4 itens)
- [KX_SoundActuator](paginas/KX_SoundActuator.md) - Atuador Sound. (17 itens)
- [KX_Speaker](paginas/KX_Speaker.md) - Um objeto speaker que toca um som na cena. Tem todos os atributos e métodos de `KX_GameObject`. (42 itens)
- [KX_StateActuator](paginas/KX_StateActuator.md) - O atuador State muda a máscara de estado do objeto pai. (2 itens)
- [KX_SteeringActuator](paginas/KX_SteeringActuator.md) - Atuador Steering para navegação. (14 itens)
- [KX_TextureRenderer](paginas/KX_TextureRenderer.md) - API Python para objetos que fazem um render guardado numa textura. (8 itens)
- [KX_TrackToActuator](paginas/KX_TrackToActuator.md) - Atuador Edit Object no modo Track To. (5 itens)
- [KX_VehicleWrapper](paginas/KX_VehicleWrapper.md) - KX_VehicleWrapper (32 itens)
- [KX_VertexProxy](paginas/KX_VertexProxy.md) - Um vértice guarda informações de posição, UV, cor e normal. (28 itens)
- [KX_VideoActuator](paginas/KX_VideoActuator.md) - Controla o Video Player de um objeto (play, pause, stop, seek). O objeto precisa de um Video Player (painel Video Player da aba Object); sem ele o atuador avisa uma vez e termina c (4 itens)
- [KX_VisibilityActuator](paginas/KX_VisibilityActuator.md) - Atuador Visibility. (3 itens)
- [KX_VoiceActuator](paginas/KX_VoiceActuator.md) - Grava, reproduz e salva a voz do microfone, e a toca ao vivo. As constantes de `mode` não são expostas em `Range.logic`; use os valores inteiros listados ali. (7 itens)
- [KX_VRHeadSensor](paginas/KX_VRHeadSensor.md) - Detecta gestos da cabeça pela orientação da câmera ativa da cena (o headset VR quando ele a controla). Os ângulos estão em radianos. (6 itens)
- [KX_WorldInfo](paginas/KX_WorldInfo.md) - Um objeto de mundo. (39 itens)
- [SCA_2DFilterActuator](paginas/SCA_2DFilterActuator.md) - Cria, liga e desliga filtros 2D. (5 itens)
- [SCA_ActuatorSensor](paginas/SCA_ActuatorSensor.md) - O sensor Actuator detecta mudanças no estado de um atuador do objeto pai. Ele gera um pulso positivo quando o atuador é ativado e um pulso negativo quando é desativado. (2 itens)
- [SCA_AlwaysSensor](paginas/SCA_AlwaysSensor.md) - Este sensor está sempre ativo. (0 itens)
- [SCA_ANDController](paginas/SCA_ANDController.md) - Um controlador AND só ativa quando todos os sensores ligados estão ativos. (0 itens)
- [SCA_AnimationEventSensor](paginas/SCA_AnimationEventSensor.md) - Classe `Range.types.SCA_AnimationEventSensor`. (0 itens)
- [SCA_DelaySensor](paginas/SCA_DelaySensor.md) - O sensor Delay gera disparos positivos e negativos em momentos precisos, contados em frames. O parâmetro delay define a duração do período OFF inicial. Um disparo positivo é gerado (5 itens)
- [SCA_IActuator](paginas/SCA_IActuator.md) - sem descrição (0 itens)
- [SCA_IController](paginas/SCA_IController.md) - sem descrição (4 itens)
- [SCA_ILogicBrick](paginas/SCA_ILogicBrick.md) - sem descrição (4 itens)
- [SCA_InputEvent](paginas/SCA_InputEvent.md) - Eventos de uma entrada de teclado ou mouse. (8 itens)
- [SCA_IObject](paginas/SCA_IObject.md) - Esta classe não tem funções Python (0 itens)
- [SCA_ISensor](paginas/SCA_ISensor.md) - sem descrição (14 itens)
- [SCA_JoystickSensor](paginas/SCA_JoystickSensor.md) - Este sensor detecta eventos do joystick do jogador. (15 itens)
- [SCA_KeyboardSensor](paginas/SCA_KeyboardSensor.md) - Um sensor de teclado detecta as teclas apertadas pelo jogador. (9 itens)
- [SCA_MouseSensor](paginas/SCA_MouseSensor.md) - Logic brick do sensor de mouse. (4 itens)
- [SCA_NANDController](paginas/SCA_NANDController.md) - Um controlador NAND ativa quando nem todos os sensores ligados estão ativos. (0 itens)
- [SCA_NORController](paginas/SCA_NORController.md) - Um controlador NOR só ativa quando todos os sensores ligados estão desativados. (0 itens)
- [SCA_ORController](paginas/SCA_ORController.md) - Um controlador OR ativa quando qualquer sensor ligado ativa. (0 itens)
- [SCA_PropertyActuator](paginas/SCA_PropertyActuator.md) - Atuador Property (3 itens)
- [SCA_PropertySensor](paginas/SCA_PropertySensor.md) - Ativa quando a propriedade do game object corresponde. (5 itens)
- [SCA_PythonController](paginas/SCA_PythonController.md) - Um controlador Python usa um script Python para ativar seus atuadores, com base nos seus sensores. (5 itens)
- [SCA_RandomActuator](paginas/SCA_RandomActuator.md) - Atuador Random (15 itens)
- [SCA_RandomSensor](paginas/SCA_RandomSensor.md) - Este sensor ativa aleatoriamente. (2 itens)
- [SCA_VibrationActuator](paginas/SCA_VibrationActuator.md) - Atuador Vibration. (8 itens)
- [SCA_WaitActuator](paginas/SCA_WaitActuator.md) - Espera `duration` segundos depois de um evento positivo e então termina. Pulsos negativos não iniciam nem param a espera. (4 itens)
- [SCA_XNORController](paginas/SCA_XNORController.md) - Um controlador XNOR ativa quando todos os sensores ligados estão iguais (ativos ou inativos). (0 itens)
- [SCA_XORController](paginas/SCA_XORController.md) - Um controlador XOR ativa quando as entradas estão misturadas, mas não quando todas estão ligadas ou desligadas. (0 itens)
- [Texture](paginas/Texture.md) - Classe `Range.types.Texture`. (5 itens)
- [TrackLine](paginas/TrackLine.md) - Polilinha fechada para IA de corrida, calculada em C++. Diz quanto da pista o carro já percorreu, dá o ponto e o lado da pista a uma distância e guarda perfis por ponto (curvatura, (6 itens)

## Guias de programação

- [Primeiro script](guias/primeiro-script.md) - Um script Python que move um objeto quando você aperta uma tecla.
- [Range e bge](guias/range-e-bge.md) - Os dois nomes do módulo principal e por que Range tem R maiúsculo.
- [Receitas rápidas](guias/receitas.md) - Trechos curtos para as tarefas mais comuns com objetos, cena, tempo e teclado.
- [Smart Components (Range.args e classe Editor)](guias/smart-components.md) - Campos com slider, dica e seletor de objeto, avisos e botões no editor, sem mudar nada no jogo.
- [Idiomas do jogo (Range.locale)](guias/idiomas.md) - Traduzir os textos do jogo com uma tabela, trocar o idioma na hora e usar outra fonte por idioma.
- [Transições de cena](guias/transicoes.md) - Troque de cena com efeito de tela, por logic brick ou Python.
- [Câmera do jogo (foco, efeitos e tremor)](guias/camera-fx.md) - Foco automático, câmera que segue o alvo, desfoque de velocidade, DOF e tremor, sem filtros em Python.
- [Clima (chuva, raios, nuvens e neblina)](guias/clima.md) - Ligar e mudar o clima do World durante o jogo com setWeather e strikeLightning.
- [Água: ondas, espuma e mergulho](guias/agua.md) - Criar mar, lago ou piscina com o Water Shader, fazer objetos boiarem e ligar o efeito debaixo da água.
- [Volumetric Lighting: luz visível no ar](guias/volumetric-lighting.md) - Cone de luz nos postes, halo nas lanternas e raios de sol, como se o ar tivesse poeira.
- [Veículos](guias/veiculos.md) - Montar um carro com o painel Vehicle e dirigir com o componente pronto ou pelo Python.
- [Multiplayer](guias/multiplayer.md) - Criar e entrar numa sala com o menu pronto, sincronizar objetos e criar um jogador para cada pessoa.
- [UI Tree (menus e HUD no Node Editor)](guias/ui-tree.md) - Monte menus e HUD 2D do jogo com nós, sem escrever código. Funciona no desktop, na Web e no Android.
- [Minimap](guias/minimap.md) - Crie um minimapa no HUD com um comando, com radar, mapa inteiro ou GPS 3D, e marque jogadores e itens.
- [Carregamento rápido (Load Mode e Cook)](guias/load-mode.md) - Deixar objetos de fora do carregamento, criá-los só quando precisar e cozinhar a cena para abrir mais rápido.
- [Game Library (objetos para o jogo todo)](guias/game-library.md) - Carregar uma vez, na abertura do jogo, os objetos usados em várias cenas e criá-los com Add Object em qualquer cena, mesmo depois de trocar de cena.
- [Microfone e gravação de voz](guias/microfone.md) - Grave sons no editor e use o microfone do jogador no jogo, com efeitos de voz, em desktop, Web e Android.
- [Rec Play (grave cenas jogando)](guias/rec-play.md) - Grave atores em Takes enquanto joga, em camadas, e use o resultado em cutscenes, vídeo ou Python.
