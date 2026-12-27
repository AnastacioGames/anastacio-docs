---
title: "KX_2DFilter"
description: "Referência da classe Range.types.KX_2DFilter"
---

Classe base: [`BL_Shader`](../bl_shader/)

:::tip[Veja também]
[`KX_2DFilterManager`](../../types/kx_2dfiltermanager/), [`KX_2DFilterOffScreen`](../../types/kx_2dfilteroffscreen/), [`BL_Shader`](../../types/bl_shader/)
:::



Objeto de shader de filtro 2D. Pode ser alterado com as funções de `BL_Shader`.

:::caution
O vertex shader não deve aplicar as transformações de modelview e projeção. Ele deve ficar parecido com:

```glsl

void main()
{
    gl_Position = gl_Vertex;
}
```
:::

### mipmap

Pede a geração de mipmaps da textura de render `bgl_RenderedTexture`. Acessar um nível de mipmap fica parecido com:

```glsl

uniform sampler2D bgl_RenderedTexture;

void main()
{
    float level = 2.0; // mipmap level
    gl_FragColor = textureLod(bgl_RenderedTexture, gl_TexCoord[0].st, level);
}
```

**Tipo:** boolean

### offScreen

O off screen personalizado em que o filtro renderiza (somente leitura).

**Tipo:** `Range.types.KX_2DFilterOffScreen` or None

### setTexture(index, bindCode, samplerName="")

Coloca o bind code de textura `bindCode` no slot `index`. Toda chamada a `setTexture` deve vir seguida de uma chamada a `BL_Shader.setSampler` com o mesmo `index` se `sampleName` não for passado.

- **`index`**: O slot da textura.
  - tipo: integer
- **`bindCode`**: O bind code/Id da textura.
  - tipo: integer
- **`samplerName`**: O nome do sampler do shader ligado a `index`, se `samplerName` for passado à função (opcional).
  - tipo: string

### setCubeMap(index, bindCode, samplerName="")

Coloca o bind code de textura cube map `bindCode` no slot `index`. Toda chamada a `setCubeMap` deve vir seguida de uma chamada a `BL_Shader.setSampler` com o mesmo `index` se `sampleName` não for passado.

- **`index`**: O slot da textura.
  - tipo: integer
- **`bindCode`**: O bind code/Id da textura cube map.
  - tipo: integer
- **`samplerName`**: O nome do sampler do shader ligado a `index`, se `samplerName` for passado à função (opcional).
  - tipo: string

### setTexture3D(index, bindCode, samplerName="")

Liga o bind code de uma textura 3D (`GL_TEXTURE_3D`) à posição de textura `index`, para ser lida como `sampler3D`. A textura pode ser criada com `bgl`.

- **`index`**: O slot da textura.
  - tipo: integer
- **`bindCode`**: O bind code/Id da textura 3D.
  - tipo: integer
- **`samplerName`**: O nome do sampler no shader. (opcional)
  - tipo: string

### addOffScreen(slots, depth=False, width=-1, height=-1, hdr=bge.render.HDR_NONE, mipmap=False)

Registra um off screen personalizado para o filtro renderizar.

- **`slots`**: O número de texturas de cor ligadas ao off screen, de 0 a 8 (8 excluído).
  - tipo: integer
- **`depth`**: True se o off screen usa uma textura de profundidade (opcional).
  - tipo: boolean
- **`width`**: A largura do off screen; -1 se ele pode ser redimensionado dinamicamente quando as dimensões da viewport mudam (opcional).
  - tipo: integer
- **`height`**: A altura do off screen; -1 se ele pode ser redimensionado dinamicamente quando as dimensões da viewport mudam (opcional).
  - tipo: integer
- **`hdr`**: A qualidade de imagem HDR das texturas de cor (opcional).
  - tipo: one of `these constants`
- **`mipmap`**: True se a textura de cor gera mipmaps no fim do render do filtro (opcional).
  - tipo: boolean

:::note
Se o off screen é criado com tamanho dinâmico (`width` e `height` iguais a -1), os bind codes ficam indisponíveis até o próximo render do filtro e podem mudar quando a viewport é redimensionada.
:::

### removeOffScreen()

Remove o registro do off screen personalizado em que o filtro renderiza.

### compileLog

Mensagens do compilador da última compilação (somente leitura).

**Tipo:** string (read only)

### sourceName

Nome da fonte do shader (somente leitura).

**Tipo:** string (read only)

### sourcePath

Caminho do arquivo de shader externo, vazio quando a fonte está embutida (somente leitura).

**Tipo:** string (read only)

### activeUniforms

Os uniforms que o driver manteve, como tuplas (nome, tipo, tamanho) (somente leitura). O driver remove os uniforms não usados.

**Tipo:** list of tuples (read only)

### recompile(fragmentProgram=None)

Compila uma nova fonte de fragment. Sem argumento, lê o arquivo de texto externo de novo, ou recompila a fonte atual quando não há arquivo.

- **`fragmentProgram`**: nova fonte GLSL de fragment
  - tipo: string or None

**Tipo do retorno:** boolean

**Retorna:** True em caso de sucesso; senão veja `compileLog`

### setUniform(name, value)

Define um uniform pelo nome. O tipo vem do shader (float, vec2-4, int, ivec2-4, bool, mat3, mat4 ou arrays deles). O valor é mantido depois de uma recompilação.

- **`name`**: nome do uniform
  - tipo: string
- **`value`**: novo valor
  - tipo: number, sequence or matrix

**Erro:** quando não há uniform ativo com esse nome

