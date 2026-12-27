---
title: "KX_2DFilterManager"
description: "Referência da classe Range.types.KX_2DFilterManager"
---

Classe base: [`EXP_PyObjectPlus`](../exp_pyobjectplus/)

:::tip[Veja também]
[`KX_2DFilter`](../../types/kx_2dfilter/), [`KX_2DFilterOffScreen`](../../types/kx_2dfilteroffscreen/), [`KX_Camera`](../../types/kx_camera/)
:::



Gerenciador de filtros 2D, usado para adicionar, remover e achar filtros numa cena.

```python
# Adiciona um filtro pronto e depois um personalizado.
import Range

manager = Range.logic.getCurrentScene().filterManager

manager.addFilter(0, Range.logic.RAS_2DFILTER_SEPIA)

GLSL = """
uniform sampler2D bgl_RenderedTexture;
in vec4 bgl_TexCoord;
out vec4 fragColor;

void main()
{
    fragColor = texture(bgl_RenderedTexture, bgl_TexCoord.xy) * 0.5;
}
"""
manager.addFilter(1, Range.logic.RAS_2DFILTER_CUSTOMFILTER, GLSL)
```

```python
# Remove um filtro.
import Range

manager = Range.logic.getCurrentScene().filterManager

if manager.getFilter(0) is not None:
    manager.removeFilter(0)
```

```python
# Ajusta os efeitos das opções gráficas.
import Range

manager = Range.logic.getCurrentScene().filterManager

manager.changeBloomValues(True, 0.6, 0.8)
manager.changeFxaaValues(True)
manager.changeGrainValues(True, 0.1)
```

### addFilter(index, type, fragmentProgram="", owner=None, mipmap=False)

Adiciona um filtro no passe `index`, do tipo `type`, com o fragment program se for filtro personalizado.

- **`index`**: O índice do passe do filtro.
  - tipo: integer
- **`type`**: O tipo do filtro, um destes: * `Range.logic.RAS_2DFILTER_BLUR` * `Range.logic.RAS_2DFILTER_DILATION` * `Range.logic.RAS_2DFILTER_EROSION` * `Range.logic.RAS_2DFILTER_SHARPEN` * `Range.logic.RAS_2DFILTER_LAPLACIAN` * `Range.logic.RAS_2DFILTER_PREWITT` * `Range.logic.RAS_2DFILTER_SOBEL` * `Range.logic.RAS_2DFILTER_GRAYSCALE` * `Range.logic.RAS_2DFILTER_SEPIA` * `Range.logic.RAS_2DFILTER_OUTLINE` * `Range.logic.RAS_2DFILTER_CUSTOMFILTER`
  - tipo: integer
- **`fragmentProgram`**: O fragment program do shader do filtro. Só é usado se `type` for `Range.logic.RAS_2DFILTER_CUSTOMFILTER`; se vazio ou omitido, o filtro é criado sem shader, esperando uma chamada a `BL_Shader.setSourceList` (opcional).
  - tipo: string
- **`owner`**: Objeto cujas propriedades de jogo alimentam os uniforms de mesmo nome, como no atuador Filter 2D (opcional).
  - tipo: `KX_GameObject`
- **`mipmap`**: Gera mipmaps da imagem de entrada do filtro (opcional).
  - tipo: boolean

**Retorna:** O filtro 2D.

**Tipo do retorno:** `KX_2DFilter`

### setBuiltinFilterEnabled(type, enabled=True)

Liga ou desliga um filtro embutido, mantendo os valores atuais dele, como faz o atuador Filter 2D.

- **`type`**: `Range.logic.RAS_2DFILTER_FXAA`, `RAS_2DFILTER_BLOOM`, `RAS_2DFILTER_TONEMAP`, `RAS_2DFILTER_SSAO`, `RAS_2DFILTER_LIGHTSCATTER` ou `RAS_2DFILTER_SSR`.
  - tipo: integer
- **`enabled`**: O novo estado.
  - tipo: boolean

**Retorna:** False quando o filtro não está disponível.

**Tipo do retorno:** boolean

### removeFilter(index)

Remove o filtro do passe `index`.

- **`index`**: O índice do passe do filtro.
  - tipo: integer

### getFilter(index)

Devolve o filtro do passe `index`.

**aviso:** Se o filtro 2D for adicionado por um `SCA_2DFilterActuator`, ele só fica disponível depois que o programa do filtro 2D for linkado. O script Python que pega o filtro precisa rodar um frame depois. Dá para usar um sensor Delay.

- **`index`**: O índice do passe do filtro.
  - tipo: integer

**Retorna:** O filtro no passe indicado, ou None.

**Tipo do retorno:** `KX_2DFilter` or None

### changeFxaaValues(enabled)

Liga ou desliga o FXAA.

- **`enabled`**: valor
  - tipo: boolean

### changeTonemapValues(enabled, exposure, gamma)

Muda o tonemap.

- **`enabled`**: valor
  - tipo: boolean
- **`exposure`**: opcional
  - tipo: float
- **`gamma`**: opcional
  - tipo: float

### changeGrainValues(enabled, strength)

Muda o film grain.

- **`enabled`**: valor
  - tipo: boolean
- **`strength`**: valor
  - tipo: float

### changeBloomValues(enabled, intensity, threshold)

Muda o bloom.

- **`enabled`**: valor
  - tipo: boolean
- **`intensity`**: valor
  - tipo: float
- **`threshold`**: valor
  - tipo: float

### changeLightScatterValues(enabled, step_max, step_size, threshold, intensity)

Muda a dispersão de luz (light scattering). Parâmetros omitidos, ou passados como -1, mantêm o valor atual.

- **`enabled`**: valor
  - tipo: boolean
- **`step_max`**: valor
  - tipo: int
- **`step_size`**: valor
  - tipo: float
- **`threshold`**: valor
  - tipo: float
- **`intensity`**: valor
  - tipo: float

### changeSSRValues(enabled, step_max, bias, max_distance)

Muda os reflexos em espaço de tela (SSR). Parâmetros omitidos, ou passados como -1, mantêm o valor atual.

- **`enabled`**: valor
  - tipo: boolean
- **`step_max`**: valor
  - tipo: int
- **`bias`**: valor
  - tipo: float
- **`max_distance`**: valor
  - tipo: float

### changeSSGIValues(enabled, radius=3.0, strength=1.0, rays=4, steps=8, thickness=0.1, divisor=0)

Muda a iluminação global em espaço de tela. Um divisor de 1, 2 ou 4 muda a resolução do trace; 0 mantém. O SSGI precisa estar ligado na Scene antes do Play.

- **`enabled`**: valor
  - tipo: boolean
- **`radius`**: valor
  - tipo: float
- **`strength`**: valor
  - tipo: float
- **`rays`**: valor
  - tipo: int
- **`steps`**: valor
  - tipo: int
- **`thickness`**: valor
  - tipo: float
- **`divisor`**: valor
  - tipo: int

### changeGlobalIlluminationValues(enabled, lod=0, precision=0)

Liga ou desliga os bakes de probes Range da cena e o SSGI.

- **`enabled`**: valor
  - tipo: boolean
- **`lod`**: valor
  - tipo: int
- **`precision`**: valor
  - tipo: int

### changeSSAOValues(enabled, samples, strength, distance, attenuation)

Muda a oclusão de ambiente em espaço de tela (SSAO). Parâmetros omitidos, ou passados como -1, mantêm o valor atual.

- **`enabled`**: valor
  - tipo: boolean
- **`samples`**: valor
  - tipo: int
- **`strength`**: valor
  - tipo: float
- **`distance`**: valor
  - tipo: float
- **`attenuation`**: valor
  - tipo: float

### isFXAAEnabled()

Verdadeiro quando este filtro interno foi criado e está ligado.

**Tipo do retorno:** boolean

### isTAAEnabled()

Verdadeiro quando este filtro interno foi criado e está ligado.

**Tipo do retorno:** boolean

### isBloomEnabled()

Verdadeiro quando este filtro interno foi criado e está ligado.

**Tipo do retorno:** boolean

### isLightScatterEnabled()

Verdadeiro quando este filtro interno foi criado e está ligado.

**Tipo do retorno:** boolean

### isSSREnabled()

Verdadeiro quando este filtro interno foi criado e está ligado.

**Tipo do retorno:** boolean

### isSSAOEnabled()

Verdadeiro quando este filtro interno foi criado e está ligado.

**Tipo do retorno:** boolean

### isColorGradingEnabled()

Verdadeiro quando este filtro interno foi criado e está ligado.

**Tipo do retorno:** boolean

### compositor

O passe de filtro do compositor, ou None quando não há (somente leitura).

**Tipo:** KX_2DFilter or None (read only)

### fxaaEnabled

FXAA ligado ou desligado (Scene > Post-process).

**Tipo:** boolean

### fxaaEdgeThreshold

Limite de borda do FXAA. Limitado a 0.0 .. 1.0, a faixa do painel.

**Tipo:** float

### fxaaEdgeThresholdMin

Limite mínimo de borda do FXAA. Limitado a 0.0 .. 1.0, a faixa do painel.

**Tipo:** float

### fxaaSubpix

Qualidade de subpixel do FXAA. Limitada a 0.0 .. 1.0, a faixa do painel.

**Tipo:** float

### grainStrength

Intensidade do film grain. Limitada a 0.0 .. 1.0, a faixa do painel.

**Tipo:** float

### taaSharpen

Nitidez do TAA. Limitada a 0.0 .. 1.0, a faixa do painel.

**Tipo:** float

### fxaaSearchSteps

Número de passos de busca do FXAA, de 2 até o máximo do painel.

**Tipo:** int

### grainEnabled

Film grain ligado ou desligado.

**Tipo:** boolean

### taaEnabled

Anti-aliasing temporal ligado ou desligado.

**Tipo:** boolean

### taaUpscale

Modo de upscale do TAA: 0 Off, 1 Quality, 2 Balanced, 3 Performance.

**Tipo:** int

