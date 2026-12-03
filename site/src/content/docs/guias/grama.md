---
title: "Grama (Build Grass)"
description: "Espalhe grama sobre uma malha em células estáticas, com vento e LOD."
---

:::note
Este recurso entrou depois da versão 0.7.2 e chega na próxima versão publicada.
:::

O botão **Build Grass** espalha grama sobre as faces de uma malha, sem partículas.

## Como usar

1. Selecione a malha do chão.
2. Na aba **Object**, abra o painel **Grass** e clique em **Build Grass...**.
3. Ajuste os valores e confirme.

| Opção | O que faz |
|---|---|
| **Density** | lâminas por metro quadrado |
| **Cell Size** | lado de cada célula, em metros (padrão 16) |
| **Height** e **Width** | tamanho das lâminas |
| **Fade Distance** | além desta distância da câmera o vento da grama para |
| **LOD Distance** | até aqui a célula tem todas as lâminas; depois, 1 de cada 3; além de Fade Distance ela sai do desenho. 0 = sem LOD |
| **Seed** | muda o sorteio |
| **Max Blades** | limite de segurança |

Cada célula vira uma malha só (um draw call), com o material de folhagem em modo grama.

## Limites

- Usa a malha base, sem modificadores.
- Sem **LOD Distance**, a grama continua sendo desenhada além da Fade Distance; só o vento para.
- Grama densa se sobrepõe muito: vale testar o [Depth Pre-Pass](../performance/#depth-pre-pass).
