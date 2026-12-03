---
title: "Física no jogo: campos de força, tecido e CCD"
description: "Vento, redemoinho e turbulência no jogo, pano preso por vértices, juntas e colisão contínua."
---

:::note
Este recurso entrou depois da versão 0.7.2 e chega na próxima versão publicada.
:::

Tudo aqui fica na aba **Physics**.

## Campos de força

1. Selecione o objeto que será o campo (um Empty serve).
2. No painel **Force Field**, clique em **Add Force Field** e deixe **Enabled in Game** marcado.
3. Escolha o tipo e a força (**Strength**), a forma e o falloff.

No jogo agem quatro tipos: **Force**, **Wind**, **Vortex** e **Turbulence**, em rigid bodies e soft bodies. Os campos vêm desligados no jogo, para arquivos antigos não mudarem de comportamento. Trocar o tipo do campo de um objeto já na cena durante o jogo não é detectado.

## Tecido

Num soft body, o preset **Cloth** aplica valores de pano (rigidez, dobra, arrasto e sustentação para o vento). Para prender bainha, bandeira ou capa, crie um grupo de vértices e escolha em **Pin Group**; **Pin Threshold** é o peso mínimo para um vértice ficar fixo. Os pinos valem só para soft bodies de malha de triângulos.

## Juntas

O painel **Rigid Body Joints** liga dois corpos (ball, hinge, cone twist, 6DoF): selecione o outro corpo e adicione a junta no ativo.

## Colisão contínua (CCD)

Corpos pequenos e rápidos podem atravessar paredes finas. Em corpos **Dynamic** ou **Rigid Body**, a caixa **Continuous Collision (CCD)** resolve:

- **Motion Threshold**: quanto o corpo precisa andar num passo para o CCD agir. 0 = desligado.
- **Swept Sphere Radius**: raio da esfera varrida, em geral um pouco menor que metade do tamanho do corpo.

No teste, uma bola a 150 m/s atravessa uma parede de 2 cm sem CCD e quica com ele.
