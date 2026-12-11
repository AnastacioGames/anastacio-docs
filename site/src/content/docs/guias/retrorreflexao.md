---
title: "Retrorreflexão: placas, fita e colete refletivo"
description: "Material que devolve a luz na direção de onde ela veio, como placas de trânsito, adesivos e tecido refletivo."
---

Placa de trânsito, faixa de colete e fita refletiva têm uma coisa em comum: quando a luz vem de perto de quem olha (os faróis de um carro, por exemplo), eles **brilham forte**; de lado, parecem uma tinta comum. Isso é **retrorreflexão**: a superfície devolve a luz na direção de onde ela veio.

![Placas e colete à noite: em cima com Retroreflection ligado, embaixo o mesmo material desligado](../../../assets/guias/retrorreflexao_placas.png)

Em cima, os materiais com **Retroreflection** ligado; embaixo, os mesmos materiais com o recurso desligado. A bolinha branca no canto marca onde está a luz, junto da câmera.

## Como ligar

**Material de cena Classic:** em **Propriedades > Material**, no painel **Specular**, ajuste:

| Opção | O que faz |
|---|---|
| **Retroreflection** | Força do brilho devolvido. **0 desliga** o efeito. Até 1 ele vai tomando o lugar do brilho especular normal; acima de 1 fica mais forte. |
| **Width** | Ângulo, em graus, entre a lâmpada e o olho em que o brilho cai à metade. Padrão 25. Valor pequeno dá um brilho que só aparece com a luz bem junto da câmera. |

**Material por nós (Principled BSDF):** a mesma força e a mesma largura ficam em **Material > Game Settings > Rendering** (só aparecem se a árvore de nós tiver um Principled BSDF). O nó Principled ainda ganha a entrada **Retroreflection Mask** (0 a 1): ligue uma textura nela para dizer **onde** o material reflete. É assim que um colete laranja tem só as faixas refletivas, com um material só.

## Como o brilho se comporta

- O brilho **sai na cor do material** e é mais forte quando a luz está **junto da câmera**. Por isso o exemplo à noite usa uma lâmpada presa à câmera, como um farol.
- Vale para luz direta (Point, Spot, Sun). A luz de ambiente não retrorreflete.
- **Metallic 0:** um material novo nasce com Metallic 0,5, e o reflexo metálico compete com o retorno. Para placas e coletes, ponha Metallic em 0.
- Para a faixa do colete estourar em branco, o exemplo usa força **18**. Com a máscara por textura, **7** já basta (com 18 o grão da faixa some no branco).

## Mudar durante o jogo

Força e largura podem ser mudadas em jogo pelo material do objeto:

```python
import Range

scene = Range.logic.getCurrentScene()
placa = scene.objects["Placa"]
mat = placa.meshes[0].materials[0]

mat.retroreflection = 0.0        # desliga o efeito
mat.retroreflection = 6.0        # liga de novo
mat.retroreflectionAngle = 15.0  # brilho mais estreito
```

Os atributos estão em [`KX_BlenderMaterial`](../../api/types/kx_blendermaterial/#retroreflection). No material **Classic**, o efeito só pode ser mudado em jogo se o material já **começar acima de zero**; deixe um valor pequeno (por exemplo 0,01) se quiser ligar e desligar por script.

## Limites

- Testado no Windows e no Linux. Na Web e no Android ainda não foi testado.
- No Classic, a lâmpada **Area** não retrorreflete, e um material retrorrefletivo iluminado por ela perde a conservação de energia. No Principled, a lâmpada Area retrorreflete como uma pontual.
- A engine usa um modelo simples, de uma avaliação só: não é uma simulação física de microprismas.
