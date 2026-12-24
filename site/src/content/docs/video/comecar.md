---
title: Editor de vídeo
description: Monte vídeos dentro da engine, com o editor Video Properties, efeitos de texto, áudio e controle por IA.
---

A engine monta vídeos no **Video Sequencer**: cortes, textos, transições, efeitos, som e exportação em MP4.

:::note
Estes recursos são posteriores à versão 0.7.4: chegam na próxima versão e, por enquanto, estão no código do repositório.
:::

## Começar

1. Abra o **Video Sequencer** e, ao lado, o editor **Video Properties** (no menu de editores). Ele mostra os ajustes do clipe selecionado.
2. Na linha do tempo, use **+ Add** para trazer vídeo, imagem, som, texto ou legendas, ou arraste da seção **Media**.
3. Defina o formato e os quadros por segundo na seção **Project**.
4. Termine com **Export Video**.

## Exportar

**Export Video** abre o seletor de arquivo com estas opções no painel lateral:

- **Quality**: `Standard (8-bit)` toca em qualquer player. `High (10-bit)` evita faixas em cenas escuras; o YouTube aceita, o player padrão do Windows não abre (VLC e mpv abrem).
- **Film Grain** e **Grain Amount**: somam grão numa segunda passada. Leva cerca do dobro do tempo.
- **Size %**: porcentagem da resolução.

Durante a exportação o editor mostra quadro, porcentagem, fps e tempo restante.

## Aprender

O botão **?** na coluna do Video Properties abre os tutoriais **Começando um vídeo** e **Cortar e juntar** (português, inglês e espanhol).

## Fixar a seção

O Video Properties troca de seção sozinho conforme o clipe selecionado: texto abre **Text**, som abre **Audio**. Para manter a mesma seção ao trocar de clipe, clique no **alfinete** (Pin Section) na barra de ícones à esquerda. Clique de novo para voltar ao automático. Útil para ajustar a mesma coisa em vários clipes, como a animação.

## Linha do tempo

Botões flutuantes acompanham o trabalho: sem clipe selecionado há adicionar, desfazer, lâmina, fechar espaço e ver tudo; sobre um clipe há cortar, duplicar, apagar, fade, transição, efeitos e velocidade.

**Velocidade** (0,25x a 4x nos botões) muda a duração do vídeo e ajusta o que vem depois. O som é outro clipe e **não muda de velocidade**.

**Visão geral do editor de vídeo**

![Visão geral do editor de vídeo](/anastacio-docs/video/editor_geral.png)

**Botões flutuantes sobre um clipe de imagem**

![Botões flutuantes sobre um clipe de imagem](/anastacio-docs/video/botoes_flutuantes.png)

**Menu de velocidade de um clipe de vídeo (0,25x a 4x)**

![Menu de velocidade de um clipe de vídeo (0,25x a 4x)](/anastacio-docs/video/velocidade.png)
