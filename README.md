# Anastacio Docs
## 🚀 Acesse o site aqui!

| 📘 Versão ao Vivo | 🎨 Protótipo | 💻 Rodar Localmente |
|------------------|-------------|-------------------|
| [Site publicado](https://anastacioGames.github.io/anastacio-docs/) | [Visualizar HTML](https://github.com/AnastacioGames/anastacio-docs/blob/main/prototipo/site-prototipo.html) | `cd site && npm install && npm run dev` |
Site da documentação da API Python da Anastacio Engine (hospedado no GitHub Pages) e as ferramentas que geram o conteúdo dele.

O código da engine fica em outro repositório (`D:\AnastacioEngine`). Este repositório só lê de lá.

## Pastas

| Pasta | O que tem |
|---|---|
| `tools/` | Scripts. `api_inventario.py` levanta a API e audita a cobertura Python dos controles de jogo. |
| `inventario/` | Saída do inventário (`api_inventario.*`) e da cobertura (`cobertura_python.*`). |
| `prototipo/` | Protótipo visual aprovado do site (`site-prototipo.html`, abre direto no navegador). |
| `site/` | Projeto Astro Starlight do site. Páginas escritas à mão em `site/src/content/docs/` (início, sobre, guias); `api/` é gerada. |
| `docs/` | Planos de trabalho do site. [plano-editor-web.md](docs/plano-editor-web.md): divisão do editor web e sua atualização automática. |

## Como atualizar a documentação

Sempre que a engine ganhar funções novas:

1. **Rodar o inventário**
   ```
   python tools/api_inventario.py --engine D:/AnastacioEngine
   ```
   Demora ~2 min porque consulta o git da engine para saber quando cada item entrou. `--sem-origem` pula essa parte.

2. **Revisar `inventario/api_inventario.md`**
   - **novo**: existe no C++ e não está nos `.rst` da Range. Marcado com ✦data quando entrou depois de 15/09/2026 (commit `28775369`, snapshot inicial do código), ou seja, com certeza é da Anastacio.
   - **sem doc**: está no `.rst` mas sem descrição.
   - **só no rst**: documentado mas não achado no C++ (removido, herdado de classe base ou registrado de outro jeito).
   - Comparar com a versão anterior pelo `git diff inventario/` mostra só o que mudou.
   - Revisar também `inventario/cobertura_python.md`: ele cruza os controles RNA de partículas,
     explosões e clima com os bindings Python e aponta os que ainda não têm acesso em runtime.
     “Sem binding” é uma fila de decisão técnica, não uma ordem para expor todo controle de editor.

3. **Gerar as páginas da API**
   ```
   python tools/gerar_paginas.py --engine D:/AnastacioEngine
   ```
   Apaga e recria `site/src/content/docs/api/`. Junta o texto da Range (`.rst`), o inventário e as docstrings do C++. **Não edite à mão os arquivos de `api/`**: o texto de itens novos deve ir para a docstring no C++ (4º campo do `PyMethodDef`) ou para o `.rst` da engine, e aparece na próxima geração.

   **Tradução:** o texto da Range sai em português quando o trecho está em `traducao/pt.json` (inglês → português). O que falta traduzir fica em `traducao/pendente.json`, separado por página. Para traduzir uma página: escreva um `.txt` em `traducao/lotes/` com uma tradução por linha, na ordem do `pendente.json`, e rode `python tools/aplicar_lote.py <pagina> traducao/lotes/<pagina>.txt`. Código, nomes de funções, parâmetros e tipos continuam em inglês; comentários dos exemplos são traduzidos. Para várias páginas de uma vez, use um arquivo com seções `===== <pagina>` e rode `python tools/aplicar_varios.py <arquivo>` (uma linha `=` mantém o texto original).

   **Itens novos sem docstring:** escreva a descrição em português em `conteudo/descricoes.json` (`{"Classe": {"item": "texto"}}`). Ela aparece na página e ganha da docstring do C++.

   **Exemplos de código:** ficam em `conteudo/exemplos.txt`, em seções `=== <pagina>` separadas por `---`. Cada comentário é escrito como `# inglês ||| português`. O gerador põe os blocos antes do primeiro título da página, onde o botão Mostrar mais os alcança. Depois de gerar, rode `python tools/checar_exemplos.py`: ele confere sintaxe, tradução e se os nomes existem na API.

4. **Ver o site no PC**
   ```
   cd site
   npm install      (só na primeira vez)
   npm run dev      (abre em http://localhost:4321/anastacio-docs/)
   ```

   **Arquivo único para baixar:** depois de gerar, rode `python tools/gerar_md_unico.py`. Ele grava `site/public/anastacio-api-en.md` e `-pt.md` (índice + um título por função, com os guias de programação da lista `GUIAS` no fim), publicados em `/anastacio-docs/anastacio-api-en.md`.

   **Versão fatiada para IA:** rode também `python tools/gerar_api_ia.py`. Ele grava `site/public/api-ia/<pt|en>/` com `INDEX.md` (uma linha por classe/módulo), `paginas/` (uma por classe; as grandes viram visão geral + `--props`, `--funcs`, `--consts`), `guias/` (os mesmos guias da lista `GUIAS`), `busca.json` (um registro por item e por guia) e `GUIA.md`/`GUIDE.md` (regras e armadilhas, escritas à mão em `conteudo/guia-ia-<lang>.md`). Também grava `inventario/sem_descricao.md`, a fila de itens sem frase de descrição. O arquivo único de 450 KB é grande demais para o contexto de uma IA; use a versão fatiada. Publicada em `/anastacio-docs/api-ia/pt/`. O botão da página inicial baixa `anastacio-api-<lang>.zip`, com o arquivo único e a versão fatiada (rode `gerar_md_unico.py` antes de `gerar_api_ia.py`).

   **Servidor MCP:** `tools/anastacio_api_mcp.py` (só biblioteca padrão) serve a versão fatiada com as ferramentas `api_guia`, `api_indice`, `api_buscar`, `api_pagina` e `api_item`. No Claude Code:
   ```
   claude mcp add anastacio-api -- python tools/anastacio_api_mcp.py --lang pt
   claude mcp add anastacio-api -- python tools/anastacio_api_mcp.py --fonte https://anastaciogames.github.io/anastacio-docs/api-ia/pt/
   ```
   (a segunda forma lê a doc publicada, sem clonar o repositório). Ao mudar a API, regere e publique os dois conjuntos (`gerar_md_unico.py` e `gerar_api_ia.py`).

5. **Publicar**: commit + push na `main`. A Action `.github/workflows/deploy.yml` compila e publica no GitHub Pages.
   Na primeira vez: no GitHub, Settings > Pages > Source = **GitHub Actions**. Se o repositório ou o usuário não forem `AnastacioGames/anastacio-docs`, ajuste `SITE` e `BASE` em `site/astro.config.mjs`.

## MCP do criador de jogos

`tools/anastacio_criador_mcp.py` deixa uma IA ajudar a criar jogos no editor: descrever a cena, criar e mudar objetos, ver a tela, rodar o jogo e ler os erros. Só usa a biblioteca padrão. É diferente de `anastacio_api_mcp.py` (que serve a documentação) e não é a ferramenta interna dos agentes da engine (`tools/testes_engine/controle.py`).

Passo a passo de uso: [docs/exemplo-criar-jogo-com-ia.md](docs/exemplo-criar-jogo-com-ia.md).

```
claude mcp add anastacio-criador -- python tools/anastacio_criador_mcp.py --editor "C:/caminho/AnastacioEngine.exe" --runtime "C:/caminho/AnastacioRuntime.exe"
```

- **Modo A (este):** o MCP abre o editor com o projeto (`projeto_conectar`), com janela visível, carregando `tools/criador/servidor_editor.py`. Nada muda na engine. Se já existir um editor com o servidor aberto (arquivo de sessão), ele conecta nele.
- **Modo B (editor que você já abriu):** na engine, ative o addon **Controle por IA** em Preferências > Add-ons (Game Engine) e clique em Ligar (ou no botão da barra superior). Ele começa em **só observar**: a IA lê cena, objeto, propriedades e tela, mas qualquer alteração é recusada até você clicar em **Liberar edição**. O `projeto_conectar` acha sozinho o editor ligado (arquivo de sessão em `%LOCALAPPDATA%\AnastacioEngine\criador\`, no Linux `~/.local/state/anastacio-engine/criador/`) e informa o modo. Para desligar, use o botão Desligar; o editor continua aberto. Dois editores com o controle ligado ao mesmo tempo não são aceitos.
- **Teste com a engine real:** `python tools/criador/teste_editor.py --editor C:/caminho/AnastacioEngine.exe` abre o editor (janela visível), liga o addon numa pasta de sessão própria e roda 25 verificações: observar x liberar, bloqueios de código, cliente que aborta, conexão travada, `fechar`, PID reaproveitado e segundo editor.
- **Fonte única:** `tools/criador/nucleo_editor.py`, `caminhos.py` e `sessao.py` são copiados para o addon da engine com `python tools/criador/sincronizar_addon.py <raiz da engine>` (`--verificar` só compara).
- **Segurança:** o servidor só escuta em 127.0.0.1, com token. `propriedade_ler`/`definir` aceitam só caminhos `bpy.a.b[0]["x"]` sem chamadas (`tools/criador/caminhos.py`). Código livre (`editor_py`, `jogo_py`), operadores que executam código e `definir` fora dos dados do projeto ficam desligados; ligue com `ANASTACIO_CRIADOR_PY=1` (no ambiente do editor, nunca por botão). Na primeira alteração da sessão o MCP grava um backup em `<projeto>.backups/`.
- **Os programas** são achados por `--editor`/`--runtime`, pelas variáveis `ANASTACIO_EDITOR`/`ANASTACIO_RUNTIME` ou pelo PATH. O instalador não é adivinhado.
- **Teste:** `python tools/criador/teste_mcp.py` roda o MCP contra um editor falso que fala o mesmo protocolo (25 verificações). O `servidor_editor.py`, o addon e o MCP foram testados com a engine real e num Claude Code real em 2026-11-22.
- **Plano para seguir no PC (partes A e B):** [docs/plano-ia-criador.md](docs/plano-ia-criador.md).
- **Testes pendentes com a engine:** [docs/testes-pendentes.md](docs/testes-pendentes.md).
- **Skill para a IA:** `skills/criar-jogo-anastacio/SKILL.md` (copie para `.claude/skills/` do projeto do jogo).
- `tools/criador/servidor_jogo.py` é cópia do `servidor_jogo.py` da engine com `py` desligado por padrão.

## Regras do conteúdo

- Nome principal do módulo é `Range`, com **R maiúsculo** (`import Range`, `from Range import logic`). A Range usou maiúscula para não confundir com a função `range()` do Python.
- `import bge` também funciona: a engine registra cada `Range.<módulo>` também como `bge.<módulo>`.
- Módulos: `Range.logic`, `Range.types`, `Range.render`, `Range.events`, `Range.constraints`, `Range.application` (`bge.app` no rst antigo), `Range.texture`, `Range.imgui`, `Range.network`, `Range.network.steam`.
- Cada item recebe um selo: **da Range**, **alterado na Anastacio** ou **novo na Anastacio**.

## Fontes que o inventário lê (na engine)

- Bindings das classes: tabelas `PyMethodDef X::Methods[]` e `PyAttributeDef X::Attributes[]` em `source/source/gameengine/**/*.cpp`.
- Funções e constantes dos módulos: `KX_PythonInit.cpp`, `KX_PyNetwork.cpp`, `KX_PyConstraintBinding.cpp`, `KXImgui/KX_PythonImgui.cpp`, `VideoTexture/blendVideoTex.cpp`.
- Documentação herdada: `source/doc/python_api/rst/` (módulos) e `rst/bge_types/` (classes).

## Visual do site

Fundo escuro com dourado/laranja da marca, degradê dourado escuro → preto no topo, cubo dourado rachado (`source/release/windows/icons/anastacio-engine-cube-splash-v2.png` na engine), banner da Anastacio Games na página Sobre. Ver `prototipo/site-prototipo.html`.
