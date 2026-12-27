---
title: "Volumetric Lighting: luz visível no ar"
description: "Cone de luz nos postes, halo nas lanternas e raios de sol, como se o ar tivesse poeira."
---

O **Volumetric Lighting** faz a luz das lâmpadas aparecer no ar, como num palco com fumaça ou num poste em noite úmida. É um efeito de tela: você liga uma vez na cena e ele vale para todas as lâmpadas.

![Três postes e uma lanterna: em cima com Volumetric Lighting ligado, embaixo a mesma cena sem ele](../../../assets/guias/volumetric_ligado_desligado.png)

Em cima, com o efeito; embaixo, a mesma cena sem ele. No poste do meio, a tábua **corta o cone de luz**.

:::note
Este recurso chega na próxima versão, depois da 0.7.4.
:::

## Como ligar

1. Abra **Propriedades > Render** e o painel **Post Processing**.
2. Marque a caixa na linha **Volumetric Lighting**.
3. O ícone de câmera na mesma linha mostra ou esconde o efeito na 3D View. No jogo ele aparece de qualquer jeito.

## O que cada lâmpada faz

| Lâmpada | Efeito |
|---|---|
| **Point** | Um halo em volta da lâmpada. O tamanho é fixo; a cor e a **Energy** mudam a força. |
| **Spot** | O cone de luz. Segue **Distance**, o ângulo e a suavidade da borda da lâmpada. |
| **Sun** | Claridade no ar e raios de sol entre os objetos. Só o Sun mais forte da cena conta. |
| **Area** e **Hemi** | Não têm este efeito. |

Para um objeto cortar o cone do Spot ou formar raios com o Sun, ligue a **sombra** da lâmpada. No Spot, o tipo de sombra **Variance** não corta o cone; use outro. O halo do Point não tem sombra.

## Ajustes

| Opção | Padrão | O que faz |
|---|---|---|
| **Volumetric Steps** | 16 | Amostras por raio nos Spot e no Sun. Mais fica liso e custa mais. |
| **Max Point Lights** | 8 | Quantos Point brilham ao mesmo tempo (até 16). |
| **Point Light Intensity** | 2 | Força do halo. |
| **Max Spot Lights** | 8 | Quantos Spot brilham ao mesmo tempo (até 8). |
| **Spot Light Intensity** | 2 | Força do cone. |
| **Sun Intensity** | 1 | Força do Sun. **0 desliga** só ele. |
| **Sun Distance** | 100 | Até que distância da câmera o ar é iluminado pelo Sun. |

Se houver mais lâmpadas que o máximo, ganham as mais fortes e mais próximas da câmera.

:::tip
O cone aparece granulado? Suba **Volumetric Steps** acima de **32**: a partir daí o ruído aleatório é desligado e o cone fica bem mais liso, com custo maior. Dentro das sombras podem aparecer faixas leves; subir mais os passos diminui.
:::

## Mudar durante o jogo

O efeito acompanha a lâmpada a cada quadro: apagar, mudar a cor ou mover a lâmpada muda o brilho junto.

```python
import Range

scene = Range.logic.getCurrentScene()
poste = scene.objects["Spot"]

poste.energy = 0.0   # apaga a luz e o cone
poste.energy = 2.5   # acende de novo
```

Os ajustes do painel são escolhidos no editor. Eles não têm acesso por Python no jogo.

## Volumetric Lighting ou Fog - Volumetric?

- **Volumetric Lighting** (Render > Post Processing): só o brilho das lâmpadas. Bom para postes, faróis e lanternas.
- **Fog - Volumetric** (World): neblina de verdade no cenário, que também esconde o que está longe. Veja [Clima](../clima/).

## Desempenho

- **Volumetric Steps** é o que mais pesa, junto com o número de Spots. Comece em 16.
- Baixe **Max Spot Lights** se a cena tem muitos postes.
- O halo do Point é o mais barato: não usa os passos.

## Limites

- Testado no Windows e na Web (Chrome). No Android ainda não foi testado.
- O brilho é somado sobre a imagem pronta: ele não ilumina os objetos e não escurece o fundo como uma fumaça densa.
