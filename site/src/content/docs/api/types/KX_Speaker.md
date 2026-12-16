---
title: "KX_Speaker"
description: "Referência da classe Range.types.KX_Speaker"
---

Classe base: [`KX_GameObject`](../kx_gameobject/)

:::tip[Veja também]
[`KX_SoundActuator`](../../types/kx_soundactuator/), [`KX_Scene`](../../types/kx_scene/)
:::



Um objeto speaker que toca um som na cena. Tem todos os atributos e métodos de `KX_GameObject`.

```python
# Controla um speaker da cena.
import Range

scene = Range.logic.getCurrentScene()

for speaker in scene.speakers:
    speaker.volume = 0.5
    speaker.pitch = 1.0
    speaker.Play()
```

```python
# Pausa, recomeça ou para.
import Range

speaker = Range.logic.getCurrentScene().speakers[0]

speaker.Pause()
speaker.Restart()
speaker.Stop()
```

```python
# Som que abaixa com a distância.
import Range

speaker = Range.logic.getCurrentScene().speakers[0]

speaker.distance_reference = 2.0
speaker.distance_maximum = 40.0
speaker.attenuation = 1.0
```

### Play()

Inicia o som. Se está pausado, retoma; se já está tocando, nada acontece.

### Restart()

Volta à posição inicial quando está tocando; retoma quando pausado; senão inicia o som.

### Pause()

Pausa o som.

### Stop()

Para o som. Um `Play` posterior o inicia de novo.

### SetSound(sound, cache=False)

Muda o som do speaker e para o que estava tocando.

- **`sound`**: o novo som.
  - tipo: `aud.Sound`
- **`cache`**: quando True o som fica em cache na memória.
  - tipo: boolean

### SetEffect(effectType, filterType=0)

Aplica um efeito de som (e opcionalmente um filtro) ao som que está tocando. Daí em diante o script é dono do efeito e as áreas de reverb não mudam mais este speaker.

- **`effectType`**: tipo de efeito (os mesmos números devolvidos por `GetActiveEffect`).
  - tipo: integer
- **`filterType`**: tipo de filtro (os números devolvidos por `GetActiveEffectFilter`).
  - tipo: integer

### RemoveEffect()

Remove o efeito e o filtro. Não tem efeito antes de o som ter começado.

### GetActiveEffect()

Devolve o tipo do efeito ativo.

**Retorna:** o tipo do efeito ativo (0 quando não há).

**Tipo do retorno:** integer

### GetActiveEffectFilter()

Devolve o tipo do filtro ativo.

**Retorna:** o tipo do filtro ativo (0 quando não há).

**Tipo do retorno:** integer

### sound

O som do speaker, ou None.

**Tipo:** `aud.Sound` or None

### playbackManager

O gerenciador de reprodução que toca este speaker, ou None.

### catkey

Chave da categoria de reprodução, ou None quando não há.

**Tipo:** integer or None

### is3D

True quando o speaker tem posicionamento 3D (somente leitura).

**Tipo:** boolean

### mode

O que acontece quando o som termina. Faixa 1 a 3: 1 - tocar uma vez, 2 - repetir, 3 - repetir indo e voltando.

**Tipo:** integer

### volume

Volume do speaker.

**Tipo:** float

### pitch

Pitch do speaker.

**Tipo:** float

### time

Posição de reprodução em segundos. 0.0 quando o som não está tocando.

**Tipo:** float

### volume_maximum

Volume máximo (som 3D).

**Tipo:** float

### volume_minimum

Volume mínimo (som 3D).

**Tipo:** float

### distance_reference

Distância em que o volume é o volume cheio (som 3D).

**Tipo:** float

### distance_maximum

Distância a partir da qual o volume não cai mais (som 3D).

**Tipo:** float

### attenuation

Quão rápido o volume cai com a distância (som 3D).

**Tipo:** float

### cone_angle_inner

Ângulo interno do cone de som (som 3D).

**Tipo:** float

### cone_angle_outer

Ângulo externo do cone de som (som 3D).

**Tipo:** float

### cone_volume_outer

Volume fora do cone externo (som 3D).

**Tipo:** float

### use_reverb_area

Quando True o speaker usa o reverb da área de reverb em que está.

**Tipo:** boolean

### reverb_density

Parâmetro do efeito de reverb do speaker (o parâmetro usual de reverb da biblioteca de áudio).

**Tipo:** float

### reverb_diffusion

Parâmetro do efeito de reverb do speaker (o parâmetro usual de reverb da biblioteca de áudio).

**Tipo:** float

### reverb_gain

Parâmetro do efeito de reverb do speaker (o parâmetro usual de reverb da biblioteca de áudio).

**Tipo:** float

### reverb_gain_hf

Parâmetro do efeito de reverb do speaker (o parâmetro usual de reverb da biblioteca de áudio).

**Tipo:** float

### reverb_decay_time

Parâmetro do efeito de reverb do speaker (o parâmetro usual de reverb da biblioteca de áudio).

**Tipo:** float

### reverb_decay_hf_ratio

Parâmetro do efeito de reverb do speaker (o parâmetro usual de reverb da biblioteca de áudio).

**Tipo:** float

### reverb_reflections_gain

Parâmetro do efeito de reverb do speaker (o parâmetro usual de reverb da biblioteca de áudio).

**Tipo:** float

### reverb_reflections_delay

Parâmetro do efeito de reverb do speaker (o parâmetro usual de reverb da biblioteca de áudio).

**Tipo:** float

### reverb_late_reverb_gain

Parâmetro do efeito de reverb do speaker (o parâmetro usual de reverb da biblioteca de áudio).

**Tipo:** float

### reverb_late_reverb_delay

Parâmetro do efeito de reverb do speaker (o parâmetro usual de reverb da biblioteca de áudio).

**Tipo:** float

### reverb_air_absorption_gain_hf

Parâmetro do efeito de reverb do speaker (o parâmetro usual de reverb da biblioteca de áudio).

**Tipo:** float

### reverb_room_rolloff_factor

Parâmetro do efeito de reverb do speaker (o parâmetro usual de reverb da biblioteca de áudio).

**Tipo:** float

### reverb_decay_limit_hf

Parâmetro do efeito de reverb do speaker (o parâmetro usual de reverb da biblioteca de áudio).

**Tipo:** float

### filter_gain

Ganho geral do filtro do speaker.

**Tipo:** float

### filter_gainlf

Ganho do filtro do speaker para baixas frequências.

**Tipo:** float

### filter_gainhf

Ganho do filtro do speaker para altas frequências.

**Tipo:** float

