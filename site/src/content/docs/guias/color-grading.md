---
title: "Color Grading (correção de cor)"
description: "Ajuste o clima da imagem do jogo: temperatura, saturação, contraste e tons de sombra e luz."
---

:::note
Este recurso entrou depois da versão 0.7.2 e chega na próxima versão publicada.
:::

Na aba **Render**, no painel **Post Processing Shaders**, a caixa **Color Grading** (antes chamada Tonemap) muda o clima da imagem. O resultado aparece na viewport e no jogo.

## Como usar

1. Ligue a caixa **Color Grading**.
2. Escolha o tipo de curva de tonemap. Para mexer só nas cores, sem curva, escolha **None**.
3. Ajuste os controles. Com os valores neutros a imagem fica igual.

| Controle | O que faz |
|---|---|
| **Exposure** e **Gamma** | claridade da imagem antes da correção |
| **Saturation** | intensidade das cores (0 deixa cinza) |
| **Vibrance** | satura mais as cores fracas que as fortes |
| **Temperature** | negativo esfria (azul), positivo esquenta (laranja) |
| **Contrast** | contraste em torno do cinza médio |
| **Gain** e **Grading Gamma** | brilho geral e meios-tons |
| **Lift** | cor somada às áreas escuras |
| **Shadow / Midtone / Highlight Tint** | tom das sombras, meios-tons e luzes; cinza médio é neutro |
| **Tint Intensity** | força desses três tons |

Arquivos antigos recebem os valores neutros ao abrir, então não mudam de aparência.

## Presets prontos no Compositing

Quem monta a imagem por nós tem os presets **Grade: Warm**, **Grade: Cool** e **Grade: Desaturated** na faixa de efeitos do editor de Compositing.
