---
title: "KX_2DFilter"
description: "Range.types.KX_2DFilter class reference"
---

Base class: [`BL_Shader`](../bl_shader/)

:::tip[See also]
[`KX_2DFilterManager`](../../types/kx_2dfiltermanager/), [`KX_2DFilterOffScreen`](../../types/kx_2dfilteroffscreen/), [`BL_Shader`](../../types/bl_shader/)
:::



2D filter shader object. Can be alterated with `BL_Shader`'s functions.

:::caution
The vertex shader must not apply modelview and projection transformation. It should be similar to:

```glsl

void main()
{
    gl_Position = gl_Vertex;
}
```
:::

### mipmap

Request mipmap generation of the render `bgl_RenderedTexture` texture. Accessing mipmapping level is similar to:

```glsl

uniform sampler2D bgl_RenderedTexture;

void main()
{
    float level = 2.0; // mipmap level
    gl_FragColor = textureLod(bgl_RenderedTexture, gl_TexCoord[0].st, level);
}
```

**Type:** boolean

### offScreen

The custom off screen the filter render to (read-only).

**Type:** `Range.types.KX_2DFilterOffScreen` or None

### setTexture(index, bindCode, samplerName="")

Set specified texture bind code `bindCode` in specified slot `index`. Any call to `setTexture`
should be followed by a call to `BL_Shader.setSampler` with the same `index` if `sampleName` is not specified.

- **`index`**: The texture slot.
  - type: integer
- **`bindCode`**: The texture bind code/Id.
  - type: integer
- **`samplerName`**: The shader sampler name set to `index` if `samplerName` is passed in the function. (optional)
  - type: string

### setCubeMap(index, bindCode, samplerName="")

Set specified cube map texture bind code `bindCode` in specified slot `index`. Any call to `setCubeMap`
should be followed by a call to `BL_Shader.setSampler` with the same `index` if `sampleName` is not specified.

- **`index`**: The texture slot.
  - type: integer
- **`bindCode`**: The cube map texture bind code/Id.
  - type: integer
- **`samplerName`**: The shader sampler name set to `index` if `samplerName` is passed in the function. (optional)
  - type: string

### setTexture3D(index, bindCode, samplerName="")

Set a 3D texture (`GL_TEXTURE_3D`) bind code in the texture slot `index`, to be sampled as `sampler3D`.
The texture can be created with `bgl`.

- **`index`**: The texture slot.
  - type: integer
- **`bindCode`**: The 3D texture bind code/Id.
  - type: integer
- **`samplerName`**: The shader sampler name. (optional)
  - type: string

### addOffScreen(slots, depth=False, width=-1, height=-1, hdr=bge.render.HDR_NONE, mipmap=False)

Register a custom off screen to render the filter to.

- **`slots`**: The number of color texture attached to the off screen, between 0 and 8 excluded.
  - type: integer
- **`depth`**: True of the off screen use a depth texture (optional).
  - type: boolean
- **`width`**: The off screen width, -1 if it can be resized dynamically when the viewport dimensions changed (optional).
  - type: integer
- **`height`**: The off screen height, -1 if it can be resized dynamically when the viewport dimensions changed (optional).
  - type: integer
- **`hdr`**: The image quality HDR of the color textures (optional).
  - type: one of `these constants`
- **`mipmap`**: True if the color texture generate mipmap at the end of the filter rendering (optional).
  - type: boolean

:::note
If the off screen is created using a dynamic size (`width` and `height` to -1) its bind codes will be unavailable before
the next render of the filter and the it can change when the viewport is resized.
:::

### removeOffScreen()

Unregister the custom off screen the filter render to.

### compileLog

Compiler messages of the last compile (read-only).

**Type:** string (read only)

### sourceName

Name of the shader source (read-only).

**Type:** string (read only)

### sourcePath

Path of the external shader file, empty when the source is inline (read-only).

**Type:** string (read only)

### activeUniforms

The uniforms the driver kept, as (name, type, size) tuples (read-only). The driver removes unused uniforms.

**Type:** list of tuples (read only)

### recompile(fragmentProgram=None)

Compiles a new fragment source. Without an argument it reads the external text file again, or recompiles the current source when there is none.

- **`fragmentProgram`**: new GLSL fragment source
  - type: string or None

**Return type:** boolean

**Returns:** True on success, otherwise see `compileLog`

### setUniform(name, value)

Sets a uniform by name. The type comes from the shader (float, vec2-4, int, ivec2-4, bool, mat3, mat4 or arrays of them). The value is kept after a recompile.

- **`name`**: uniform name
  - type: string
- **`value`**: new value
  - type: number, sequence or matrix

**Raises:** when there is no active uniform with that name

