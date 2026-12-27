---
title: "KX_2DFilterManager"
description: "Range.types.KX_2DFilterManager class reference"
---

Base class: [`EXP_PyObjectPlus`](../exp_pyobjectplus/)

:::tip[See also]
[`KX_2DFilter`](../../types/kx_2dfilter/), [`KX_2DFilterOffScreen`](../../types/kx_2dfilteroffscreen/), [`KX_Camera`](../../types/kx_camera/)
:::



2D filter manager used to add, remove and find filters in a scene.

```python
# Add a built-in filter, then a custom one.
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
# Remove a filter.
import Range

manager = Range.logic.getCurrentScene().filterManager

if manager.getFilter(0) is not None:
    manager.removeFilter(0)
```

```python
# Adjust the effects of the graphics options.
import Range

manager = Range.logic.getCurrentScene().filterManager

manager.changeBloomValues(True, 0.6, 0.8)
manager.changeFxaaValues(True)
manager.changeGrainValues(True, 0.1)
```

### addFilter(index, type, fragmentProgram="", owner=None, mipmap=False)

Add a filter to the pass index `index`, type `type` and fragment program if custom filter.

- **`index`**: The filter pass index.
  - type: integer
- **`type`**: The filter type, one of: * `Range.logic.RAS_2DFILTER_BLUR` * `Range.logic.RAS_2DFILTER_DILATION` * `Range.logic.RAS_2DFILTER_EROSION` * `Range.logic.RAS_2DFILTER_SHARPEN` * `Range.logic.RAS_2DFILTER_LAPLACIAN` * `Range.logic.RAS_2DFILTER_PREWITT` * `Range.logic.RAS_2DFILTER_SOBEL` * `Range.logic.RAS_2DFILTER_GRAYSCALE` * `Range.logic.RAS_2DFILTER_SEPIA` * `Range.logic.RAS_2DFILTER_OUTLINE` * `Range.logic.RAS_2DFILTER_CUSTOMFILTER`
  - type: integer
- **`fragmentProgram`**: The filter shader fragment program. Used only if `type` is `Range.logic.RAS_2DFILTER_CUSTOMFILTER`, if empty or not specified the filter is created without shader, waiting call to `BL_Shader.setSourceList`. (optional)
  - type: string
- **`owner`**: Object whose game properties feed the uniforms of the same name, like the Filter 2D actuator. (optional)
  - type: `KX_GameObject`
- **`mipmap`**: Generate mipmaps of the filter input. (optional)
  - type: boolean

**Returns:** The 2D Filter.

**Return type:** `KX_2DFilter`

### setBuiltinFilterEnabled(type, enabled=True)

Turn a built-in filter on or off with its current values, like the Filter 2D actuator.

- **`type`**: `Range.logic.RAS_2DFILTER_FXAA`, `RAS_2DFILTER_BLOOM`, `RAS_2DFILTER_TONEMAP`, `RAS_2DFILTER_SSAO`, `RAS_2DFILTER_LIGHTSCATTER` or `RAS_2DFILTER_SSR`.
  - type: integer
- **`enabled`**: The new state.
  - type: boolean

**Returns:** False when the filter is unavailable.

**Return type:** boolean

### removeFilter(index)

Remove filter to the pass index `index`.

- **`index`**: The filter pass index.
  - type: integer

### getFilter(index)

Return filter to the pass index `index`.

**warning:** If the 2D Filter is added with a `SCA_2DFilterActuator`, the filter will be available only after the 2D Filter program is linked. The python script to get the filter has to be executed one frame later. A delay sensor can be used.

- **`index`**: The filter pass index.
  - type: integer

**Returns:** The filter in the specified pass index or None.

**Return type:** `KX_2DFilter` or None

### changeFxaaValues(enabled)

Enables or disables FXAA.

- **`enabled`**: value
  - type: boolean

### changeTonemapValues(enabled, exposure, gamma)

Changes the tonemap.

- **`enabled`**: value
  - type: boolean
- **`exposure`**: optional
  - type: float
- **`gamma`**: optional
  - type: float

### changeGrainValues(enabled, strength)

Changes the film grain.

- **`enabled`**: value
  - type: boolean
- **`strength`**: value
  - type: float

### changeBloomValues(enabled, intensity, threshold)

Changes the bloom.

- **`enabled`**: value
  - type: boolean
- **`intensity`**: value
  - type: float
- **`threshold`**: value
  - type: float

### changeLightScatterValues(enabled, step_max, step_size, threshold, intensity)

Changes the light scattering. Parameters left out, or passed as -1, keep their current value.

- **`enabled`**: value
  - type: boolean
- **`step_max`**: value
  - type: int
- **`step_size`**: value
  - type: float
- **`threshold`**: value
  - type: float
- **`intensity`**: value
  - type: float

### changeSSRValues(enabled, step_max, bias, max_distance)

Changes the screen space reflections. Parameters left out, or passed as -1, keep their current value.

- **`enabled`**: value
  - type: boolean
- **`step_max`**: value
  - type: int
- **`bias`**: value
  - type: float
- **`max_distance`**: value
  - type: float

### changeSSGIValues(enabled, radius=3.0, strength=1.0, rays=4, steps=8, thickness=0.1, divisor=0)

Changes the screen space global illumination. A divisor of 1, 2 or 4 changes the trace resolution; 0 keeps it. SSGI must be enabled in the Scene before Play.

- **`enabled`**: value
  - type: boolean
- **`radius`**: value
  - type: float
- **`strength`**: value
  - type: float
- **`rays`**: value
  - type: int
- **`steps`**: value
  - type: int
- **`thickness`**: value
  - type: float
- **`divisor`**: value
  - type: int

### changeGlobalIlluminationValues(enabled, lod=0, precision=0)

Toggles the scene's Range probe bakes and SSGI.

- **`enabled`**: value
  - type: boolean
- **`lod`**: value
  - type: int
- **`precision`**: value
  - type: int

### changeSSAOValues(enabled, samples, strength, distance, attenuation)

Changes the screen space ambient occlusion. Parameters left out, or passed as -1, keep their current value.

- **`enabled`**: value
  - type: boolean
- **`samples`**: value
  - type: int
- **`strength`**: value
  - type: float
- **`distance`**: value
  - type: float
- **`attenuation`**: value
  - type: float

### isFXAAEnabled()

True when this built-in filter was built and is enabled.

**Return type:** boolean

### isTAAEnabled()

True when this built-in filter was built and is enabled.

**Return type:** boolean

### isBloomEnabled()

True when this built-in filter was built and is enabled.

**Return type:** boolean

### isLightScatterEnabled()

True when this built-in filter was built and is enabled.

**Return type:** boolean

### isSSREnabled()

True when this built-in filter was built and is enabled.

**Return type:** boolean

### isSSAOEnabled()

True when this built-in filter was built and is enabled.

**Return type:** boolean

### isColorGradingEnabled()

True when this built-in filter was built and is enabled.

**Return type:** boolean

### compositor

The compositor filter pass, or None when there is none (read-only).

**Type:** KX_2DFilter or None (read only)

### fxaaEnabled

FXAA on or off (Scene > Post-process).

**Type:** boolean

### fxaaEdgeThreshold

FXAA edge threshold. Clamped to 0.0 .. 1.0, the range of the panel.

**Type:** float

### fxaaEdgeThresholdMin

FXAA minimum edge threshold. Clamped to 0.0 .. 1.0, the range of the panel.

**Type:** float

### fxaaSubpix

FXAA sub-pixel quality. Clamped to 0.0 .. 1.0, the range of the panel.

**Type:** float

### grainStrength

Film grain strength. Clamped to 0.0 .. 1.0, the range of the panel.

**Type:** float

### taaSharpen

TAA sharpening. Clamped to 0.0 .. 1.0, the range of the panel.

**Type:** float

### fxaaSearchSteps

Number of FXAA search steps, from 2 up to the panel's maximum.

**Type:** int

### grainEnabled

Film grain on or off.

**Type:** boolean

### taaEnabled

Temporal anti-aliasing on or off.

**Type:** boolean

### taaUpscale

TAA upscale mode: 0 Off, 1 Quality, 2 Balanced, 3 Performance.

**Type:** int

