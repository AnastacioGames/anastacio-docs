# Anastacio Engine - Python API reference (sliced for AI)

How to use (for AI):
1. Read **GUIDE.md** once: engine rules and common pitfalls.
2. Find the class or module below and open only that page (or use `busca.json` / the `api_buscar` tool). To learn how to build a whole feature (languages, Smart Components, multiplayer...), open its guide in **guias/**.
3. Large pages have an overview file plus parts: `--props` (attributes), `--funcs` (methods and functions), `--consts` (constants).
4. Do not invent functions: if a name is not on these pages, it does not exist in the API.

124 pages, 2217 items. Guia: [GUIDE.md](GUIDE.md). Busca: `busca.json`.

## Modules

- [Range.audio](paginas/Range.audio.md) - Anastacio Engine module `Range.audio`. Also available as `bge.audio`. (37 items)
- [Range.constraints](paginas/Range.constraints.md) - Bullet Physics provides collision detection and rigid body dynamics for the Blender Game Engine. (52 items)
- [Range.events](paginas/Range.events.md) - This module holds key constants for the SCA_KeyboardSensor. (135 items)
- [Range.imgui](paginas/Range.imgui.md) - Anastacio Engine module `Range.imgui`. Also available as `bge.imgui`. (42 items)
- [Range.logic](paginas/Range.logic.md) - Module to access logic functions, imported automatically into the python controllers namespace. (358 items; parts: props, funcs, consts)
- [Range.network](paginas/Range.network.md) - Anastacio Engine module `Range.network`. Also available as `bge.network`. (36 items)
- [Range.network.steam](paginas/Range.network.steam.md) - Anastacio Engine module `Range.network.steam`. Also available as `bge.network.steam`. (8 items)
- [Range.render](paginas/Range.render.md) - Example of using a `Range.types.SCA_MouseSensor`, and two `Range.types.KX_ObjectActuator` to implement MouseLook: (70 items)
- [Range.texture](paginas/Range.texture.md) - The `Range.texture` module allows you to manipulate textures during the game. Several sources for texture are possible: video files, image files, video capture, memory buffer, came (162 items; parts: props, funcs, consts)
- [Range.track](paginas/Range.track.md) - Baked track data of the Track Tool (`Range.track`, alias `bge.track`). (19 items)

## Types

- [BL_ActionActuator](paginas/BL_ActionActuator.md) - Action Actuators apply an action to an actor. (12 items)
- [BL_ArmatureActuator](paginas/BL_ArmatureActuator.md) - Armature Actuators change constraint condition on armatures. (6 items)
- [BL_ArmatureBone](paginas/BL_ArmatureBone.md) - Proxy to Blender bone structure. All fields are read-only and comply to RNA names. All space attribute correspond to the rest pose. (15 items)
- [BL_ArmatureChannel](paginas/BL_ArmatureChannel.md) - Proxy to armature pose channel. Allows to read and set armature pose. The attributes are identical to RNA attributes, but mostly in read-only mode. (34 items)
- [BL_ArmatureConstraint](paginas/BL_ArmatureConstraint.md) - Proxy to Armature Constraint. Allows to change constraint on the fly. Obtained through `BL_ArmatureObject`.constraints. (14 items)
- [BL_ArmatureObject](paginas/BL_ArmatureObject.md) - An armature object. (6 items)
- [BL_Shader](paginas/BL_Shader.md) - BL_Shader is a class used to compile and use custom shaders scripts. It supports vertex, fragment and geometry shader scripts. The shader is compiled with a generated header for th (26 items)
- [BL_Texture](paginas/BL_Texture.md) - A texture object that contains attributes of a material texture. (19 items)
- [EXP_BaseListValue](paginas/EXP_BaseListValue.md) - Class `Range.types.EXP_BaseListValue`. (7 items)
- [EXP_BaseListWrapper](paginas/EXP_BaseListWrapper.md) - Class `Range.types.EXP_BaseListWrapper`. (1 items)
- [EXP_ListValue](paginas/EXP_ListValue.md) - This is a list like object used in the game engine internally that behaves similar to a python list in most ways. (7 items)
- [EXP_ListWrapper](paginas/EXP_ListWrapper.md) - A read-only list that wraps a sequence owned by an object, for example `KX_MeshBuilderSlot.vertices` or `KX_AnimationEventManager.events`. It supports the usual sequence operations (1 items)
- [EXP_PropValue](paginas/EXP_PropValue.md) - Internal base class of `EXP_ListValue`. It has no Python attributes or methods. In the running engine it is not a Python type of its own: `EXP_ListValue` derives directly from `EXP (0 items)
- [EXP_PyObjectPlus](paginas/EXP_PyObjectPlus.md) - EXP_PyObjectPlus base class of most other types in the Game Engine. (1 items)
- [EXP_Value](paginas/EXP_Value.md) - This class is a basis for other classes. (1 items)
- [KX_2DFilter](paginas/KX_2DFilter.md) - 2D filter shader object. Can be alterated with `BL_Shader`'s functions. (13 items)
- [KX_2DFilterManager](paginas/KX_2DFilterManager.md) - 2D filter manager used to add, remove and find filters in a scene. (31 items)
- [KX_2DFilterOffScreen](paginas/KX_2DFilterOffScreen.md) - 2D filter custom off screen. (4 items)
- [KX_AddObjectActuator](paginas/KX_AddObjectActuator.md) - Edit Object Actuator (in Add Object Mode) (6 items)
- [KX_AnimationEvent](paginas/KX_AnimationEvent.md) - An animation event of an object: it fires at trigger frames of an action and can call a Python function (`module.function`). Get it from `KX_AnimationEventManager.events`. (2 items)
- [KX_AnimationEventManager](paginas/KX_AnimationEventManager.md) - Holds the animation events of an object. Get it from `KX_GameObject.animationEventManager`. (1 items)
- [KX_ArmatureSensor](paginas/KX_ArmatureSensor.md) - Armature sensor detect conditions on armatures. (3 items)
- [KX_BatchGroup](paginas/KX_BatchGroup.md) - The batch group is class containing a mesh resulting of the merging of meshes used by objects. The meshes are merged with the transformation of the objects using it. An instance of (5 items)
- [KX_BlenderMaterial](paginas/KX_BlenderMaterial.md) - This is the interface to materials in the game engine. (20 items)
- [KX_BoundingBox](paginas/KX_BoundingBox.md) - A bounding volume box of a game object. Used to get and alterate the volume box or AABB. (6 items)
- [KX_Camera](paginas/KX_Camera.md) - A Camera object. (81 items)
- [KX_CameraActuator](paginas/KX_CameraActuator.md) - Applies changes to a camera. (6 items)
- [KX_ChangeColorActuator](paginas/KX_ChangeColorActuator.md) - Changes the color of the object that owns the actuator. Negative events do nothing. (3 items)
- [KX_CharacterWrapper](paginas/KX_CharacterWrapper.md) - A wrapper to expose character physics options. (16 items)
- [KX_CollisionContactPoint](paginas/KX_CollisionContactPoint.md) - A collision contact point passed to the collision callbacks. (8 items)
- [KX_CollisionSensor](paginas/KX_CollisionSensor.md) - Collision sensor detects collisions between objects. (6 items)
- [KX_ConstraintActuator](paginas/KX_ConstraintActuator.md) - A constraint actuator limits the position, rotation, distance or orientation of an object. (11 items)
- [KX_ConstraintWrapper](paginas/KX_ConstraintWrapper.md) - KX_ConstraintWrapper (7 items)
- [KX_CubeMap](paginas/KX_CubeMap.md) - Python API for realtime cube map textures. (0 items)
- [KX_DynamicActuator](paginas/KX_DynamicActuator.md) - Dynamic Actuator. (2 items)
- [KX_EndObjectActuator](paginas/KX_EndObjectActuator.md) - Edit Object Actuator (in End Object mode) (0 items)
- [KX_FontObject](paginas/KX_FontObject.md) - A Font object. (17 items)
- [KX_GameActuator](paginas/KX_GameActuator.md) - The game actuator loads a new .blend file, restarts the current .blend file or quits the game. (4 items)
- [KX_GameObject](paginas/KX_GameObject.md) - All game objects are derived from this class. (232 items; parts: props, funcs)
- [KX_InputSystem](paginas/KX_InputSystem.md) - The input maps of the game, available as `Range.logic.inputSystem`. Each map is a JSON file of the `KeyMapping` folder, next to the game file, and holds input tables (actions) with (5 items)
- [KX_InputTable](paginas/KX_InputTable.md) - An action of an input map (for example "Jump" or "Move"), with its bindings. Get it from `KX_InputSystem.inputMaps`. The state is the result of all the bindings of the table (keybo (4 items)
- [KX_LibLoadStatus](paginas/KX_LibLoadStatus.md) - An object providing information about a LibLoad() operation. (5 items)
- [KX_LightningActuator](paginas/KX_LightningActuator.md) - Strikes a lightning at the owner object, through the scene. Negative events do nothing. (1 items)
- [KX_LightObject](paginas/KX_LightObject.md) - !Lamp panel in the editor, with the Point, Sun, Spot, Hemi and Area types (26 items)
- [KX_LodLevel](paginas/KX_LodLevel.md) - A single lod level for a game object lod manager. (7 items)
- [KX_LodManager](paginas/KX_LodManager.md) - This class contains a list of all levels of detail used by a game object. (3 items)
- [KX_Mesh](paginas/KX_Mesh.md) - A mesh object. (15 items)
- [KX_MeshBuilder](paginas/KX_MeshBuilder.md) - Builds a new mesh from Python, vertex by vertex. Create one, add a slot for each material, fill the slots, then call `finish` to get the `KX_Mesh`. (5 items)
- [KX_MeshBuilderSlot](paginas/KX_MeshBuilderSlot.md) - One material slot of a `KX_MeshBuilder`: the vertices and indices that use one material. Get it from `KX_MeshBuilder.addSlot` or `KX_MeshBuilder.slots`. (15 items)
- [KX_MicrophoneSensor](paginas/KX_MicrophoneSensor.md) - Reacts to the level of the microphone. The first evaluation turns the microphone on; it is released when the sensor is deleted. Levels are in the range 0.0 to 1.0. (6 items)
- [KX_MouseActuator](paginas/KX_MouseActuator.md) - The mouse actuator gives control over the visibility of the mouse cursor and rotates the parent object according to mouse movement. (14 items)
- [KX_MouseFocusSensor](paginas/KX_MouseFocusSensor.md) - The mouse focus sensor detects when the mouse is over the current game object. (12 items)
- [KX_MovementSensor](paginas/KX_MovementSensor.md) - Detects when the owner object moves more than a threshold between two evaluations, along one axis or any axis. Positive when the movement starts, negative when it stops. (2 items)
- [KX_NavMeshObject](paginas/KX_NavMeshObject.md) - Python interface for using and controlling navigation meshes. (8 items)
- [KX_NearSensor](paginas/KX_NearSensor.md) - A near sensor is a specialised form of touch sensor. (2 items)
- [KX_NetworkMessageActuator](paginas/KX_NetworkMessageActuator.md) - Message Actuator (4 items)
- [KX_NetworkMessageSensor](paginas/KX_NetworkMessageSensor.md) - The Message Sensor logic brick. (4 items)
- [KX_ObjectActuator](paginas/KX_ObjectActuator.md) - The object actuator ("Motion Actuator") applies force, torque, displacement, angular displacement, velocity, or angular velocity to an object. Servo control allows to regulate forc (18 items)
- [KX_ParentActuator](paginas/KX_ParentActuator.md) - The parent actuator can set or remove an objects parent object. (4 items)
- [KX_ParticleSystem](paginas/KX_ParticleSystem.md) - GPU particle emitter of an object. Get it from `KX_GameObject.particles` (or `KX_GameObject.particlesMix`). It follows the object: when the object is freed, reading or writing any  (36 items)
- [KX_PlanarMap](paginas/KX_PlanarMap.md) - Python API for realtime planar map textures. (1 items)
- [KX_PolyProxy](paginas/KX_PolyProxy.md) - A polygon holds the index of the vertex forming the poylgon. (20 items)
- [KX_PythonComponent](paginas/KX_PythonComponent.md) - Python component can be compared to python logic bricks with parameters. The python component is a script loaded in the UI, this script defined a component class by inheriting from (5 items)
- [KX_PythonJoystick](paginas/KX_PythonJoystick.md) - A Python interface to a joystick. (15 items)
- [KX_PythonKeyboard](paginas/KX_PythonKeyboard.md) - The current keyboard. (7 items)
- [KX_PythonMotion](paginas/KX_PythonMotion.md) - Motion sensors of the device (phone or tablet), available as `Range.logic.motion`. (11 items)
- [KX_PythonMouse](paginas/KX_PythonMouse.md) - The current mouse. (8 items)
- [KX_RadarSensor](paginas/KX_RadarSensor.md) - Radar sensor is a near sensor with a conical sensor object. (5 items)
- [KX_RaySensor](paginas/KX_RaySensor.md) - A ray sensor detects the first object in a given direction. (14 items)
- [KX_ReplaceMeshActuator](paginas/KX_ReplaceMeshActuator.md) - Edit Object actuator, in Replace Mesh mode. (4 items)
- [KX_Scene](paginas/KX_Scene.md) - An active scene that gives access to objects, cameras, lights and scene attributes. (44 items)
- [KX_SceneActuator](paginas/KX_SceneActuator.md) - Scene Actuator logic brick. (4 items)
- [KX_SoundActuator](paginas/KX_SoundActuator.md) - Sound Actuator. (17 items)
- [KX_Speaker](paginas/KX_Speaker.md) - A speaker object that plays a sound in the scene. It has all the attributes and methods of `KX_GameObject`. (42 items)
- [KX_StateActuator](paginas/KX_StateActuator.md) - State actuator changes the state mask of parent object. (2 items)
- [KX_SteeringActuator](paginas/KX_SteeringActuator.md) - Steering Actuator for navigation. (14 items)
- [KX_TextureRenderer](paginas/KX_TextureRenderer.md) - Python API for object doing a render stored in a texture. (8 items)
- [KX_TrackToActuator](paginas/KX_TrackToActuator.md) - Edit Object actuator in Track To mode. (5 items)
- [KX_VehicleWrapper](paginas/KX_VehicleWrapper.md) - KX_VehicleWrapper (32 items)
- [KX_VertexProxy](paginas/KX_VertexProxy.md) - A vertex holds position, UV, color and normal information. (28 items)
- [KX_VideoActuator](paginas/KX_VideoActuator.md) - Controls the Video Player of an object (play, pause, stop, seek). The object needs a Video Player (Video Player panel of the Object tab); without it the actuator warns once and end (4 items)
- [KX_VisibilityActuator](paginas/KX_VisibilityActuator.md) - Visibility Actuator. (3 items)
- [KX_VoiceActuator](paginas/KX_VoiceActuator.md) - Records, plays back and saves the microphone voice, and plays it live. The constants for `mode` are not exposed in `Range.logic`; use the integer values listed there. (7 items)
- [KX_VRHeadSensor](paginas/KX_VRHeadSensor.md) - Detects head gestures through the orientation of the active camera of the scene (the VR headset when one drives it). Angles are in radians. (6 items)
- [KX_WorldInfo](paginas/KX_WorldInfo.md) - A world object. (39 items)
- [SCA_2DFilterActuator](paginas/SCA_2DFilterActuator.md) - Create, enable and disable 2D filters. (5 items)
- [SCA_ActuatorSensor](paginas/SCA_ActuatorSensor.md) - Actuator sensor detect change in actuator state of the parent object. It generates a positive pulse if the corresponding actuator is activated and a negative pulse if the actuator  (2 items)
- [SCA_AlwaysSensor](paginas/SCA_AlwaysSensor.md) - This sensor is always activated. (0 items)
- [SCA_ANDController](paginas/SCA_ANDController.md) - An AND controller activates only when all linked sensors are activated. (0 items)
- [SCA_AnimationEventSensor](paginas/SCA_AnimationEventSensor.md) - Class `Range.types.SCA_AnimationEventSensor`. (0 items)
- [SCA_DelaySensor](paginas/SCA_DelaySensor.md) - The Delay sensor generates positive and negative triggers at precise time, expressed in number of frames. The delay parameter defines the length of the initial OFF period. A positi (5 items)
- [SCA_IActuator](paginas/SCA_IActuator.md) - no description (0 items)
- [SCA_IController](paginas/SCA_IController.md) - no description (4 items)
- [SCA_ILogicBrick](paginas/SCA_ILogicBrick.md) - no description (4 items)
- [SCA_InputEvent](paginas/SCA_InputEvent.md) - Events for a keyboard or mouse input. (8 items)
- [SCA_IObject](paginas/SCA_IObject.md) - This class has no python functions (0 items)
- [SCA_ISensor](paginas/SCA_ISensor.md) - no description (14 items)
- [SCA_JoystickSensor](paginas/SCA_JoystickSensor.md) - This sensor detects player joystick events. (15 items)
- [SCA_KeyboardSensor](paginas/SCA_KeyboardSensor.md) - A keyboard sensor detects player key presses. (9 items)
- [SCA_MouseSensor](paginas/SCA_MouseSensor.md) - Mouse Sensor logic brick. (4 items)
- [SCA_NANDController](paginas/SCA_NANDController.md) - An NAND controller activates when all linked sensors are not active. (0 items)
- [SCA_NORController](paginas/SCA_NORController.md) - An NOR controller activates only when all linked sensors are de-activated. (0 items)
- [SCA_ORController](paginas/SCA_ORController.md) - An OR controller activates when any connected sensor activates. (0 items)
- [SCA_PropertyActuator](paginas/SCA_PropertyActuator.md) - Property Actuator (3 items)
- [SCA_PropertySensor](paginas/SCA_PropertySensor.md) - Activates when the game object property matches. (5 items)
- [SCA_PythonController](paginas/SCA_PythonController.md) - A Python controller uses a Python script to activate it's actuators, based on it's sensors. (5 items)
- [SCA_RandomActuator](paginas/SCA_RandomActuator.md) - Random Actuator (15 items)
- [SCA_RandomSensor](paginas/SCA_RandomSensor.md) - This sensor activates randomly. (2 items)
- [SCA_VibrationActuator](paginas/SCA_VibrationActuator.md) - Vibration Actuator. (8 items)
- [SCA_WaitActuator](paginas/SCA_WaitActuator.md) - Waits for `duration` seconds after a positive event and then ends. Negative pulses neither start nor stop the wait. (4 items)
- [SCA_XNORController](paginas/SCA_XNORController.md) - An XNOR controller activates when all linked sensors are the same (activated or inative). (0 items)
- [SCA_XORController](paginas/SCA_XORController.md) - An XOR controller activates when there is the input is mixed, but not when all are on or off. (0 items)
- [Texture](paginas/Texture.md) - Class `Range.types.Texture`. (5 items)
- [TrackLine](paginas/TrackLine.md) - Closed polyline for racing AI, computed in C++. Tells how far along the track a car is, gives the point and the side of the track at a distance, and stores per-point profiles (curv (6 items)

## Programming guides

- [First script](guias/primeiro-script.md) - A Python script that moves an object when you press a key.
- [Range and bge](guias/range-e-bge.md) - The two names of the main module and why Range has a capital R.
- [Quick recipes](guias/receitas.md) - Short snippets for the most common tasks with objects, scene, time and keyboard.
- [Smart Components (Range.args and the Editor class)](guias/smart-components.md) - Fields with sliders, tooltips and object pickers, warnings and buttons in the editor, with no change to the game.
- [Game languages (Range.locale)](guias/idiomas.md) - Translate the game's texts with a table, switch language on the fly and use a different font per language.
- [Scene transitions](guias/transicoes.md) - Change scenes with a screen effect, from a logic brick or Python.
- [Game camera (focus, effects and shake)](guias/camera-fx.md) - Automatic focus, a camera that follows the target, speed blur, DOF and shake, without Python filters.
- [Weather (rain, lightning, clouds and fog)](guias/clima.md) - Turn on and change the World weather during the game with setWeather and strikeLightning.
- [Water: waves, foam and diving](guias/agua.md) - Make a sea, lake or pool with the Water Shader, make objects float and turn on the underwater effect.
- [Volumetric Lighting: light you can see in the air](guias/volumetric-lighting.md) - Light cones on street lamps, halos on lanterns and sun shafts, as if the air had dust.
- [Vehicles](guias/veiculos.md) - Build a car with the Vehicle panel and drive it with the ready-made component or from Python.
- [Multiplayer](guias/multiplayer.md) - Create and join a room with the ready-made menu, replicate objects and spawn a player for each person.
- [UI Tree (menus and HUD in the Node Editor)](guias/ui-tree.md) - Build 2D game menus and HUD with nodes, no code required. Works on desktop, Web and Android.
- [Minimap](guias/minimap.md) - Create a HUD minimap with one command, as radar, whole map or 3D GPS, and mark players and items.
- [Fast loading (Load Mode and Cook)](guias/load-mode.md) - Leave objects out of loading, create them only when needed and cook the scene so it opens faster.
- [Game Library (objects for the whole game)](guias/game-library.md) - Load the objects used in several scenes once, when the game starts, and create them with Add Object in any scene, even after a scene change.
- [Microphone and voice recording](guias/microfone.md) - Record sounds in the editor and use the player's microphone in the game, with voice effects, on desktop, Web and Android.
- [Rec Play (record scenes while playing)](guias/rec-play.md) - Record actors into Takes while you play, in layers, and use them in cutscenes, video or Python.
