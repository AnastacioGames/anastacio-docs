# Inventário da API Python

Gerado por `tools/docs/api_inventario.py`. Módulos expostos como `Range.<módulo>` e `bge.<módulo>`.

**Total:** 109 classes, 10 módulos | documentados 1467 · sem doc 248 · novos 252 · só no rst 113

Legenda: **novo** = existe no C++ e não está no rst (provável função da Anastacio); **sem doc** = está no rst sem descrição; **só no rst** = documentado mas não achado no C++ (removido, herdado de classe base ou definido de outro jeito).

## Módulos

| Nome | Itens | Documentados | Sem doc | Novos | Só no rst | rst? |
|---|---:|---:|---:|---:|---:|:---:|
| `Range.logic` | 359 | 152 | 137 | 64 | 6 | sim |
| `Range.imgui` | 42 | 0 | 0 | 42 | 0 | **não** |
| `Range.network` | 41 | 0 | 0 | 41 | 0 | **não** |
| `Range.audio` | 37 | 0 | 0 | 37 | 0 | **não** |
| `Range.render` | 70 | 48 | 0 | 21 | 1 | sim |
| `Range.events` | 135 | 9 | 111 | 15 | 0 | sim |
| `Range.network.steam` | 9 | 0 | 0 | 9 | 0 | **não** |
| `Range.constraints` | 52 | 43 | 0 | 8 | 1 | sim |
| `Range.texture` | 36 | 4 | 0 | 0 | 32 | sim |
| `Range.track` | 4 | 4 | 0 | 0 | 0 | sim |

## Classes (Range.types)

| Nome | Itens | Documentados | Sem doc | Novos | Só no rst | rst? |
|---|---:|---:|---:|---:|---:|:---:|
| `EXP_BaseListValue` | 7 | 0 | 0 | 7 | 0 | **não** |
| `Texture` | 24 | 0 | 0 | 5 | 19 | sim |
| `EXP_BaseListWrapper` | 1 | 0 | 0 | 1 | 0 | **não** |
| `KX_MeshBuilder` | 5 | 3 | 0 | 1 | 1 | sim |
| `KX_Scene` | 44 | 43 | 0 | 1 | 0 | sim |
| `BL_ActionActuator` | 12 | 12 | 0 | 0 | 0 | sim |
| `BL_ArmatureActuator` | 6 | 6 | 0 | 0 | 0 | sim |
| `BL_ArmatureBone` | 15 | 0 | 0 | 0 | 15 | sim |
| `BL_ArmatureChannel` | 34 | 3 | 0 | 0 | 31 | sim |
| `BL_ArmatureConstraint` | 14 | 14 | 0 | 0 | 0 | sim |
| `BL_ArmatureObject` | 6 | 6 | 0 | 0 | 0 | sim |
| `BL_Shader` | 26 | 26 | 0 | 0 | 0 | sim |
| `BL_Texture` | 19 | 19 | 0 | 0 | 0 | sim |
| `EXP_PyObjectPlus` | 1 | 1 | 0 | 0 | 0 | sim |
| `EXP_Value` | 1 | 1 | 0 | 0 | 0 | sim |
| `KX_2DFilter` | 12 | 12 | 0 | 0 | 0 | sim |
| `KX_2DFilterManager` | 24 | 24 | 0 | 0 | 0 | sim |
| `KX_2DFilterOffScreen` | 4 | 4 | 0 | 0 | 0 | sim |
| `KX_AddObjectActuator` | 6 | 6 | 0 | 0 | 0 | sim |
| `KX_AnimationEvent` | 2 | 2 | 0 | 0 | 0 | sim |
| `KX_AnimationEventManager` | 1 | 1 | 0 | 0 | 0 | sim |
| `KX_ArmatureSensor` | 3 | 3 | 0 | 0 | 0 | sim |
| `KX_BatchGroup` | 5 | 5 | 0 | 0 | 0 | sim |
| `KX_BlenderMaterial` | 20 | 20 | 0 | 0 | 0 | sim |
| `KX_BoundingBox` | 6 | 6 | 0 | 0 | 0 | sim |
| `KX_Camera` | 81 | 81 | 0 | 0 | 0 | sim |
| `KX_CameraActuator` | 6 | 6 | 0 | 0 | 0 | sim |
| `KX_ChangeColorActuator` | 3 | 3 | 0 | 0 | 0 | sim |
| `KX_CharacterWrapper` | 16 | 16 | 0 | 0 | 0 | sim |
| `KX_CollisionContactPoint` | 8 | 8 | 0 | 0 | 0 | sim |
| `KX_CollisionSensor` | 6 | 6 | 0 | 0 | 0 | sim |
| `KX_ConstraintActuator` | 11 | 11 | 0 | 0 | 0 | sim |
| `KX_ConstraintWrapper` | 7 | 7 | 0 | 0 | 0 | sim |
| `KX_CubeMap` | 0 | 0 | 0 | 0 | 0 | sim |
| `KX_DynamicActuator` | 2 | 2 | 0 | 0 | 0 | sim |
| `KX_EndObjectActuator` | 0 | 0 | 0 | 0 | 0 | sim |
| `KX_FontObject` | 17 | 17 | 0 | 0 | 0 | sim |
| `KX_GameActuator` | 4 | 4 | 0 | 0 | 0 | sim |
| `KX_GameObject` | 232 | 231 | 0 | 0 | 1 | sim |
| `KX_InputSystem` | 5 | 5 | 0 | 0 | 0 | sim |
| `KX_InputTable` | 4 | 4 | 0 | 0 | 0 | sim |
| `KX_LibLoadStatus` | 5 | 5 | 0 | 0 | 0 | sim |
| `KX_LightObject` | 26 | 26 | 0 | 0 | 0 | sim |
| `KX_LightningActuator` | 1 | 1 | 0 | 0 | 0 | sim |
| `KX_LodLevel` | 7 | 7 | 0 | 0 | 0 | sim |
| `KX_LodManager` | 3 | 3 | 0 | 0 | 0 | sim |
| `KX_Mesh` | 15 | 15 | 0 | 0 | 0 | sim |
| `KX_MeshBuilderSlot` | 15 | 15 | 0 | 0 | 0 | sim |
| `KX_MicrophoneSensor` | 6 | 6 | 0 | 0 | 0 | sim |
| `KX_MouseActuator` | 14 | 14 | 0 | 0 | 0 | sim |
| `KX_MouseFocusSensor` | 12 | 12 | 0 | 0 | 0 | sim |
| `KX_MovementSensor` | 2 | 2 | 0 | 0 | 0 | sim |
| `KX_NavMeshObject` | 8 | 8 | 0 | 0 | 0 | sim |
| `KX_NearSensor` | 2 | 2 | 0 | 0 | 0 | sim |
| `KX_NetworkMessageActuator` | 4 | 4 | 0 | 0 | 0 | sim |
| `KX_NetworkMessageSensor` | 4 | 4 | 0 | 0 | 0 | sim |
| `KX_ObjectActuator` | 18 | 18 | 0 | 0 | 0 | sim |
| `KX_ParentActuator` | 4 | 4 | 0 | 0 | 0 | sim |
| `KX_ParticleSystem` | 36 | 36 | 0 | 0 | 0 | sim |
| `KX_PlanarMap` | 1 | 1 | 0 | 0 | 0 | sim |
| `KX_PolyProxy` | 20 | 20 | 0 | 0 | 0 | sim |
| `KX_PythonComponent` | 5 | 1 | 0 | 0 | 4 | sim |
| `KX_PythonJoystick` | 15 | 15 | 0 | 0 | 0 | sim |
| `KX_PythonKeyboard` | 7 | 7 | 0 | 0 | 0 | sim |
| `KX_PythonMotion` | 11 | 11 | 0 | 0 | 0 | sim |
| `KX_PythonMouse` | 8 | 8 | 0 | 0 | 0 | sim |
| `KX_RadarSensor` | 5 | 5 | 0 | 0 | 0 | sim |
| `KX_RaySensor` | 14 | 14 | 0 | 0 | 0 | sim |
| `KX_ReplaceMeshActuator` | 4 | 4 | 0 | 0 | 0 | sim |
| `KX_SceneActuator` | 4 | 4 | 0 | 0 | 0 | sim |
| `KX_SoundActuator` | 17 | 17 | 0 | 0 | 0 | sim |
| `KX_Speaker` | 42 | 42 | 0 | 0 | 0 | sim |
| `KX_StateActuator` | 2 | 2 | 0 | 0 | 0 | sim |
| `KX_SteeringActuator` | 14 | 14 | 0 | 0 | 0 | sim |
| `KX_TextureRenderer` | 8 | 8 | 0 | 0 | 0 | sim |
| `KX_TrackToActuator` | 5 | 5 | 0 | 0 | 0 | sim |
| `KX_VRHeadSensor` | 6 | 6 | 0 | 0 | 0 | sim |
| `KX_VehicleWrapper` | 32 | 32 | 0 | 0 | 0 | sim |
| `KX_VertexProxy` | 28 | 28 | 0 | 0 | 0 | sim |
| `KX_VideoActuator` | 4 | 4 | 0 | 0 | 0 | sim |
| `KX_VisibilityActuator` | 3 | 3 | 0 | 0 | 0 | sim |
| `KX_VoiceActuator` | 7 | 7 | 0 | 0 | 0 | sim |
| `KX_WorldInfo` | 39 | 39 | 0 | 0 | 0 | sim |
| `SCA_2DFilterActuator` | 5 | 5 | 0 | 0 | 0 | sim |
| `SCA_ANDController` | 0 | 0 | 0 | 0 | 0 | sim |
| `SCA_ActuatorSensor` | 2 | 2 | 0 | 0 | 0 | sim |
| `SCA_AlwaysSensor` | 0 | 0 | 0 | 0 | 0 | sim |
| `SCA_AnimationEventSensor` | 0 | 0 | 0 | 0 | 0 | **não** |
| `SCA_DelaySensor` | 5 | 5 | 0 | 0 | 0 | sim |
| `SCA_IController` | 4 | 4 | 0 | 0 | 0 | sim |
| `SCA_ILogicBrick` | 4 | 3 | 0 | 0 | 1 | sim |
| `SCA_IObject` | 0 | 0 | 0 | 0 | 0 | sim |
| `SCA_ISensor` | 14 | 14 | 0 | 0 | 0 | sim |
| `SCA_InputEvent` | 8 | 8 | 0 | 0 | 0 | sim |
| `SCA_JoystickSensor` | 15 | 15 | 0 | 0 | 0 | sim |
| `SCA_KeyboardSensor` | 9 | 9 | 0 | 0 | 0 | sim |
| `SCA_MouseSensor` | 4 | 4 | 0 | 0 | 0 | sim |
| `SCA_NANDController` | 0 | 0 | 0 | 0 | 0 | sim |
| `SCA_NORController` | 0 | 0 | 0 | 0 | 0 | sim |
| `SCA_ORController` | 0 | 0 | 0 | 0 | 0 | sim |
| `SCA_PropertyActuator` | 3 | 3 | 0 | 0 | 0 | sim |
| `SCA_PropertySensor` | 5 | 5 | 0 | 0 | 0 | sim |
| `SCA_PythonController` | 5 | 4 | 0 | 0 | 1 | sim |
| `SCA_RandomActuator` | 15 | 15 | 0 | 0 | 0 | sim |
| `SCA_RandomSensor` | 2 | 2 | 0 | 0 | 0 | sim |
| `SCA_VibrationActuator` | 8 | 8 | 0 | 0 | 0 | sim |
| `SCA_WaitActuator` | 4 | 4 | 0 | 0 | 0 | sim |
| `SCA_XNORController` | 0 | 0 | 0 | 0 | 0 | sim |
| `SCA_XORController` | 0 | 0 | 0 | 0 | 0 | sim |

## Itens novos por classe/módulo

Origem pelo git: **110** adicionados depois de 15/09/2026 (Anastacio, marcados com ✦data); **71** já estavam no snapshot inicial do código (Range sem doc ou Anastacio antiga, precisa confirmar).

- **Range.audio** (source/source/gameengine/Ketsji/KX_AudioManager.cpp): `play` ✦2026-10-12, `stop` ✦2026-10-12, `pause` ✦2026-10-12, `resume` ✦2026-10-12, `next` ✦2026-10-12, `previous` ✦2026-10-12, `setVolume` ✦2026-10-12, `getVolume` ✦2026-10-12, `isPlaying` ✦2026-10-12, `playing` ✦2026-10-12, `sounds` ✦2026-10-12, `modules` ✦2026-10-12, `microphoneStart` ✦2026-11-08, `microphoneStop` ✦2026-11-08, `microphoneState` ✦2026-11-08, `microphoneError` ✦2026-11-08, `microphonePitch` ✦2026-11-09, `microphoneNote` ✦2026-11-09, `microphoneLevel` ✦2026-11-08, `microphonePeak` ✦2026-11-08, `microphoneDropped` ✦2026-11-08, `microphoneRecordStart` ✦2026-11-08, `microphoneRecordStop` ✦2026-11-08, `microphoneIsRecording` ✦2026-11-08, `microphoneRecordingSeconds` ✦2026-11-08, `microphoneSave` ✦2026-11-08, `microphone` ✦2026-11-08, `recordings` ✦2026-11-08, `recording` ✦2026-11-08, `setRecording` ✦2026-11-08, `playVoice` ✦2026-11-08, `playLive` ✦2026-11-08, `stopLive` ✦2026-11-08, `isLive` ✦2026-11-08, `voiceFx` ✦2026-11-08, `edit` ✦2026-11-08, `voicePresets` ✦2026-11-08
- **Range.constraints** (source/source/gameengine/Ketsji/KX_PyConstraintBinding.cpp): `setErp`, `setErp2`, `setGlobalCfm`, `setSplitImpulse`, `setSplitImpulsePenetrationThreshold`, `setSplitImpulseTurnErp`, `setWarmstartingFactor`, `setMaxGyroscopicForce`
- **Range.events** (source/source/gameengine/Ketsji/KX_PythonInit.cpp): `OSKEY`, `JOYSTICKA`, `JOYSTICKB`, `JOYSTICKX`, `JOYSTICKY`, `JOYSTICKBACK`, `JOYSTICKGUIDE`, `JOYSTICKLEFTSTICK`, `JOYSTICKRIGHTSTICK`, `JOYSTICKRIGHTSHOUDER`, `JOYSTICKLEFTSHOUDER`, `JOYSTICKPADUP`, `JOYSTICKPADDOWN`, `JOYSTICKPADLEFT`, `JOYSTICKPADRIGHT`
- **Range.imgui** (source/source/gameengine/Ketsji/KXImgui/KX_PythonImgui.cpp): `begin`, `end`, `text`, `button`, `checkbox`, `slider_float`, `slider_int`, `input_text`, `combo`, `listbox`, `radio_button`, `color_edit3`, `color_edit4`, `open_popup`, `begin_popup_modal`, `end_popup`, `close_current_popup`, `push_style_color`, `pop_style_color`, `load_font`, `load_default_font` ✦2026-10-08, `push_style_var` ✦2026-10-08, `pop_style_var` ✦2026-10-08, `push_item_width` ✦2026-10-08, `pop_item_width` ✦2026-10-08, `set_next_item_width` ✦2026-10-08, `push_font`, `pop_font`, `get_display_size`, `draw_rect_filled`, `separator`, `same_line`, `set_next_window_pos`, `set_next_window_size`, `image`, `invisible_button`, `set_cursor_pos`, `get_cursor_pos`, `get_cursor_screen_pos`, `get_io_want_capture_mouse`, `get_io_want_capture_keyboard`, `set_game_ui_open`
- **Range.logic** (source/source/gameengine/Ketsji/KX_PythonInit.cpp): `_setLocale` ✦2026-10-20, `getMessages` ✦2026-09-30, `preloadScene` ✦2026-10-09, `setNeedsParents`, `getRenderRate`, `setRenderRate`, `getAnimationRate`, `setAnimationRate`, `_simulateInput` ✦2026-11-08, `deltaTime`, `getRangeFileList`, `getRasecFileList`, `getGraphicsCardVendor`, `getGraphicsCardRenderer`, `getProcessorName`, `setDrawDebugger` ✦2026-12-02, `getDrawCalls` ✦2026-12-02, `setObjectConvert` ✦2026-10-07, `freeUnconvertedData` ✦2026-10-07, `getLoadLog` ✦2026-10-07, `getObjectConvert` ✦2026-10-07, `KX_MOVEMENT_AXIS_POS_X`, `KX_MOVEMENT_AXIS_POS_Y`, `KX_MOVEMENT_AXIS_POS_Z`, `KX_MOVEMENT_AXIS_NEG_X`, `KX_MOVEMENT_AXIS_NEG_Y`, `KX_MOVEMENT_AXIS_NEG_Z`, `KX_MOVEMENT_ALL_AXIS`, `KX_MOUSE_BUT_LEFTTHUMBMOUSE`, `KX_MOUSE_BUT_RIGHTTHUMBMOUSE`, `KX_MOUSE_BUT_BUTTON6`, `KX_MOUSE_BUT_BUTTON7`, `KX_MOUSESENSORMODE_LEFTBUTTON`, `KX_MOUSESENSORMODE_MIDDLEBUTTON`, `KX_MOUSESENSORMODE_RIGHTBUTTON`, `KX_MOUSESENSORMODE_LEFTTHUMBMOUSE`, `KX_MOUSESENSORMODE_RIGHTTHUMBMOUSE`, `KX_MOUSESENSORMODE_BUTTON6`, `KX_MOUSESENSORMODE_BUTTON7`, `KX_MOUSESENSORMODE_WHEELUP`, `KX_MOUSESENSORMODE_WHEELDOWN`, `KX_MOUSESENSORMODE_MOVEMENT`, `KX_JOYSTICK_BUT_A`, `KX_JOYSTICK_BUT_B`, `KX_JOYSTICK_BUT_X`, `KX_JOYSTICK_BUT_Y`, `KX_JOYSTICK_BUT_BACK`, `KX_JOYSTICK_BUT_GUIDE`, `KX_JOYSTICK_BUT_LEFTSTICK`, `KX_JOYSTICK_BUT_RIGHTSTICK`, `KX_JOYSTICK_BUT_RIGHTSHOUDER`, `KX_JOYSTICK_BUT_LEFTSHOUDER`, `KX_JOYSTICK_BUT_PADUP`, `KX_JOYSTICK_BUT_PADDOWN`, `KX_JOYSTICK_BUT_PADLEFT`, `KX_JOYSTICK_BUT_PADRIGHT`, `RAS_2DFILTER_OUTLINE`, `RAS_2DFILTER_SSAO`, `RAS_2DFILTER_BLOOM`, `RAS_2DFILTER_TONEMAP`, `RAS_2DFILTER_LIGHTSCATTER`, `RAS_2DFILTER_SSR`, `RAS_2DFILTER_FXAA`, `KX_GAME_SCREENSHOT`
- **Range.network** (source/source/gameengine/Ketsji/KX_PyNetwork.cpp): `host` ✦2026-10-04, `join` ✦2026-10-04, `disconnect` ✦2026-10-04, `set_ready` ✦2026-10-04, `send_chat` ✦2026-10-04, `return_to_lobby` ✦2026-10-08, `start_game` ✦2026-10-04, `discover_lan` ✦2026-10-04, `set_simulation` ✦2026-10-04, `replicate` ✦2026-10-04, `spawn` ✦2026-10-04, `despawn` ✦2026-10-04, `set_owner` ✦2026-10-04, `owner` ✦2026-10-04, `is_owner` ✦2026-10-04, `net_id` ✦2026-10-04, `on_connect` ✦2026-10-04, `on_disconnect` ✦2026-10-04, `on_reject` ✦2026-10-04, `on_chat` ✦2026-10-04, `on_start` ✦2026-10-04, `on_lobby` ✦2026-10-08, `on_player_join` ✦2026-10-04, `on_player_leave` ✦2026-10-04, `on_scene` ✦2026-10-04, `change_scene` ✦2026-10-04, `predict` ✦2026-10-04, `set_input` ✦2026-10-04, `input` ✦2026-10-04, `view_time` ✦2026-10-04, `prediction_stats` ✦2026-10-04, `input_stats` ✦2026-10-04, `set_client_view` ✦2026-10-04, `set_hitbox` ✦2026-10-04, `raycast_past` ✦2026-10-04, `call` ✦2026-10-04, `_register_rpc` ✦2026-10-04, `_state` ✦2026-10-04, `_set_player_name` ✦2026-10-04, `_clients` ✦2026-10-04, `_headless` ✦2026-10-04
- **Range.network.steam** (source/source/gameengine/Ketsji/KX_PyNetwork.cpp): `connection_routes` ✦2026-10-08, `_lobby_request` ✦2026-10-08, `poll_events` ✦2026-10-08, `language` ✦2026-10-08, `achievement` ✦2026-10-08, `force_relay` ✦2026-10-08, `initialize` ✦2026-10-08, `status` ✦2026-10-08, `shutdown` ✦2026-10-08
- **Range.render** (source/source/gameengine/Ketsji/KX_PythonInit.cpp): `setCustomMouse`, `setStereoMode` ✦2026-10-01, `setVRLensStrength` ✦2026-10-01, `getVRLensStrength` ✦2026-10-01, `setVRChromaticAberration` ✦2026-10-01, `getVRChromaticAberration` ✦2026-10-01, `getStereoMode` ✦2026-10-01, `setMasterVolume`, `getMasterVolume`, `showDebugPhysics`, `RAS_MIPMAP_NONE`, `RAS_MIPMAP_NEAREST`, `RAS_MIPMAP_LINEAR`, `VSYNC_OFF`, `VSYNC_ON`, `VSYNC_ADAPTIVE`, `STEREO_NOSTEREO`, `STEREO_SIDEBYSIDE`, `STEREO_ABOVEBELOW`, `STEREO_ANAGLYPH`, `STEREO_INTERLACED`
- **EXP_BaseListValue** (source/source/gameengine/Expressions/intern/BaseListValue.cpp): `append`, `reverse`, `index`, `count`, `get`, `filter`, `from_id`
- **EXP_BaseListWrapper** (source/source/gameengine/Expressions/intern/BaseListWrapper.cpp): `get`
- **KX_MeshBuilder** (source/source/gameengine/Ketsji/KX_MeshBuilder.cpp): `FromMesh`
- **KX_Scene** (source/source/gameengine/Ketsji/KX_Scene.cpp): `shadowWarmup` ✦2026-12-15
- **Texture** (source/source/gameengine/VideoTexture/Texture.cpp): `close`, `refresh`, `mipmap`, `source`, `bindId` (só leitura)
