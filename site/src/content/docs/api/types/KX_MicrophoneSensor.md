---
title: "KX_MicrophoneSensor"
description: "Referência da classe Range.types.KX_MicrophoneSensor"
---

Classe base: [`SCA_ISensor`](../sca_isensor/)



Reage ao nível do microfone. A primeira avaliação liga o microfone; ele é liberado quando o sensor é apagado. Os níveis vão de 0.0 a 1.0.

```python
# Abre a boca do personagem enquanto o jogador fala.
import Range

cont = Range.logic.getCurrentController()
sensor = cont.sensors["Microphone"]
cont.owner["mouth"] = sensor.level
```

### mode

O que deixa o sensor positivo. Faixa 0 a 2:

* 0 - falando: o nível está acima de `threshold` (e continua positivo por `hold` segundos depois de cair);
* 1 - pico: um único pulso quando o pico passa de `threshold` (uma palma ou um sopro); rearma quando o pico cai abaixo de 70% do limite;
* 2 - silêncio: o nível ficou abaixo de `threshold` por `hold` segundos.

**Tipo:** integer

### threshold

Nível que separa som de silêncio. Faixa 0.0 a 1.0.

**Tipo:** float

### hold

Tempo em segundos usado pelos modos falando e silêncio. Faixa 0.0 a 60.0.

**Tipo:** float

### propName

Nome de uma propriedade float do objeto dono que recebe o `level` atual a cada avaliação. Vazio para desligar (até 64 caracteres).

**Tipo:** string

### level

Nível atual do microfone, 0.0 a 1.0 (somente leitura).

**Tipo:** float

### peak

Pico atual do microfone, 0.0 a 1.0 (somente leitura).

**Tipo:** float

