---
title: "Água: ondas, espuma e mergulho"
description: "Criar mar, lago ou piscina com o Water Shader, fazer objetos boiarem e ligar o efeito debaixo da água."
---

O **Water Shader** transforma um plano em água: ondas que movem a malha, transparência que escurece com a profundidade, reflexo do céu, brilho do sol e espuma. Não precisa de textura nem de nós.

![Mar ao pôr do sol, com boias, um píer e espuma em volta deles](../../../assets/guias/agua_superficie.png)

:::note
Este recurso chega na próxima versão, depois da 0.7.4.
:::

## Criar a água

1. Na 3D View, em modo Object, use **Add > Water**. Aparece um plano já com o material pronto, no cursor 3D.
2. No painel do operador, ajuste **Width** (tamanho, padrão 16) e **Segments** (divisões, padrão 64).
3. Aperte **P** para ver no jogo.

As ondas movem os vértices. Num plano grande, aumente **Segments** (até 250), senão as ondas ficam quadradas.

Para usar um plano seu, ligue **Material > Water Shader** no material dele e subdivida a malha.

## Ajustar a aparência

Tudo fica em **Propriedades > Material > Water Shader**.

| Opção | O que faz |
|---|---|
| **Quality** (no topo) | **Auto** (padrão) usa a água simples em celular e tablet e a completa no computador. **Full** e **Simple** fixam uma delas. |
| **Shallow Color** / **Deep Color** | Cor no raso e no fundo. |
| **Depth Height** | Profundidade em que a água chega à cor do fundo. Valor baixo deixa a água mais fechada. |
| **Light Roughness** | Baixo: brilho do sol fino. Alto: brilho espalhado. |
| **Chromatic Aberration** | Separação de cores na refração. |
| **Reflection** | **Sky Only** (padrão) reflete só o céu. **Planar 256/512/1024** reflete também os objetos. |
| **Normal Scale** / **Normal Strength** | Tamanho e força das ondulações pequenas. |
| **Wave Height** / **Wave Speed** | Altura e velocidade das ondas. |
| **Wave Width** | Frequência das ondas: quanto **maior**, mais ondas e mais curtas. |
| **Wave Steepness** | Quanto a crista fica pontuda. |
| **Edges** / **Crests** | Espuma onde a água toca objetos e no topo das ondas. |
| **Foam Amount** / **Quality** (Foam) | Quantidade e detalhe da espuma. **Low** é a mais barata. |
| **Caustics** | Desenhos de luz no fundo. Começa em 0 (desligado). |

**Texturas opcionais:** no material de água, uma imagem no **primeiro** slot de textura vira o mapa de normais das ondulações, e uma no **segundo** slot vira o desenho das cáusticas.

## Mergulhar: efeito debaixo da água

![Câmera debaixo da água, com neblina, cáusticas no fundo e poeira](../../../assets/guias/agua_submersa.png)

Ligue **Enable Underwater** no mesmo painel. A água ganha um volume abaixo do plano, mostrado em arame na 3D View. Com a câmera dentro dele, a imagem muda:

| Opção | O que faz |
|---|---|
| **Volume Depth** | Fundura do volume. Fica no objeto, então cada água pode ter a sua. Padrão 5. |
| **Visibility Distance** | Distância em que quase tudo some na água. Padrão 12. |
| **Water Effect** | Balanço da imagem. |
| **Water Dust** | Partículas flutuando na água. |
| **Lens Drops** | Água escorrendo na tela quando a câmera sai. Só no jogo. |
| **Custom Fog** | Usa outra cor de neblina no lugar da Deep Color. |

:::tip
**Volume Depth** precisa chegar até o fundo. Se a câmera descer abaixo dele, o efeito desliga.
:::

## Fazer um objeto boiar

`getWaterHeight(x, y)` devolve a altura da superfície naquele ponto, já com as ondas. Fora da área do plano devolve `None`. Chame no **objeto da água**.

Crie `boia.py`, registre `boia.Boia` como componente no objeto que vai boiar (veja [Primeiro script](../primeiro-script/)) e escolha o nome da água:

```python
import Range
from collections import OrderedDict


class Boia(Range.types.KX_PythonComponent):
    args = OrderedDict([
        ("Objeto da agua", "Water"),
        ("Altura extra", 0.0),
    ])

    def start(self, args):
        self.agua = self.object.scene.objects[args["Objeto da agua"]]
        self.extra = args["Altura extra"]

    def update(self):
        pos = self.object.worldPosition
        altura = self.agua.getWaterHeight(pos.x, pos.y)
        if altura is not None:
            self.object.worldPosition.z = altura + self.extra
```

O componente põe o objeto direto na altura da onda. Use com a física do objeto em **No Collision** ou **Static**: num **Dynamic**, a gravidade briga com o script. A função está em [`KX_GameObject`](../../api/types/kx_gameobject/#getwaterheight).

## Desempenho

- **Reflection: Planar** desenha a cena uma segunda vez. Deixe em **Sky Only** se o reflexo dos objetos não fizer falta.
- Em placa fraca, mude a **Quality** do topo do painel para **Simple**: a espuma fica mais simples, sem o anel em volta dos objetos, e a **Chromatic Aberration** deixa de ter efeito. Use também menos **Segments**.
- Água fora da tela não paga o reflexo planar.

## Limites

- Testado no Windows, na Web (Chrome) e no Android. Com tela dividida e com câmera ortográfica ainda não foi testado.
- No celular a água ainda pesa: num aparelho com GPU Adreno 660, a cena de teste ficou em cerca de 41 FPS com a superfície na tela na versão **Simple**, contra cerca de 24 FPS na **Full**.
- Na Web, a primeira abertura pode demorar: no Chrome do Windows, preparar a cena de teste com água levou cerca de 25 segundos.
- A água é só visual: não empurra objetos nem freia quem nada. Isso fica por conta do seu script.
- `getWaterHeight` segue a fórmula da onda. Numa malha com poucas divisões, a altura pode diferir alguns centímetros do que aparece, e buracos na malha são ignorados.
