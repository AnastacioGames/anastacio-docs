---
title: "Transições de cena"
description: "Troque de cena com efeito de tela, por logic brick ou Python."
---

:::note
Este recurso entrou depois da versão 0.7.2 e chega na próxima versão publicada.
:::

A troca de cena pode acontecer com um efeito sobre a tela inteira, HUD incluído.

## Com logic bricks

1. No atuador **Scene**, escolha o modo **Set Scene** e a cena de destino.
2. Em **Transition**, escolha o efeito (**None** troca na hora).
3. Ajuste **Duration**, em segundos. **Color** vale para o Fade e também é enviada aos efeitos Custom.
4. Use **Preview** para ver o efeito sobre a 3D View com duas imagens de exemplo; Esc ou um clique para.

Efeitos prontos: `FADE`, `CROSSFADE`, `WIPE`, `SLIDE`, `CIRCLE`, `BLINDS`, `PIXELIZE`, `DISSOLVE`, `SWIRL`, `CLOCK`, `ZOOM`, `GLITCH`.

## Com Python

O nome do efeito vai em `effect`. A função devolve `False` se a cena ou o efeito não existir.

```python
import Range

Range.logic.transitionScene("Fase2", effect="CIRCLE", duration=1.5)
```

## Efeito próprio (Custom)

Escolha **Custom** e aponte um Text do arquivo (o botão **+** cria um modelo). O texto define `vec4 transition(vec2 uv)`, como no gl-transitions, com `progress` de 0 a 1, `ratio`, `transition_color`, `getFromColor(uv)` e `getToColor(uv)`. Escreva números com ponto (`1.0`, não `1`), porque a versão Web exige. Em Python, passe o nome do Text em `effect`. Não dê ao Text o nome de um efeito pronto (como `FADE`): o efeito pronto tem prioridade.

```glsl
vec4 transition(vec2 uv)
{
	return mix(getFromColor(uv), getToColor(uv), progress);
}
```

## Limites

- Só vale para substituir a cena atual.
- Com estéreo ou duração 0, ou se o Custom tiver erro de compilação, a cena troca sem efeito. O erro aparece no console na prévia.
- Testado no Windows e, os doze efeitos prontos, na Web. No celular ainda não foi testado.
