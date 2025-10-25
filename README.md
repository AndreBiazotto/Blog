# Blog (Projeto Flask)

Este é um projeto simples de blog em Flask criado por André Rafael Souza Biazotto.

## Visão geral

Aplicação web minimalista que carrega posts salvos como JSON em `posts_content/` e os exibe usando templates Jinja2 em `templates/`.

Principais arquivos e pastas:

- `main.py` — inicializa a aplicação Flask e registra o blueprint `posts_bp`.
- `posts.py` — blueprint que contém as rotas para listar, criar e exibir posts.
- `templates/` — templates Jinja2: `base.html`, `index.html`, `post.html`, `criar_post.html`.
- `static/` — arquivos estáticos (CSS, imagens, etc.).
- `posts_content/` — posts armazenados como arquivos JSON (um arquivo por post).

## Requisitos

- Python 3.10+ (recomendado)
- Dependências: listar em `requirements.txt` (ex.: Flask)

## Instalação (local)

1. Crie e ative um ambiente virtual (recomendado):

```bash
python -m venv .venv
source .venv/bin/activate
```

2. Instale dependências:

```bash
pip install -r requirements.txt
```

3. Execute a aplicação em modo de desenvolvimento:

```bash
python main.py
```

Por padrão a aplicação roda em `http://127.0.0.1:5000` com `debug=True` (ver `main.py`).

## Rotas principais

- `/` — rota raiz definida em `main.py` (atualmente retorna uma string simples "Welcome to the Blog!").
- `/` (Blueprint `posts`) — ao registrar o `posts_bp`, a blueprint também define `/` para a página inicial do blog que lista posts (veja `posts.py`); dependendo de como o blueprint é registrado, esta rota renderiza `templates/index.html` e recebe um contexto `posts`.
- `/posts/<post_titulo>` — exibe um post específico. O post é carregado de `posts_content/{post_titulo}.json`.
- `/criar_post` — formulário para criar um novo post (GET mostra o formulário; POST salva um JSON em `posts_content/` e redireciona para o post criado).

Observação: há duas definições de `/` no projeto: a rota na raiz de `main.py` (retorna texto simples) e a rota `/` dentro do blueprint em `posts.py` (renderiza `index.html`). Quando o blueprint é registrado sem prefixo, a rota do blueprint sobrescreverá/concorrerá com a rota principal dependendo da ordem e do roteamento do Flask. Recomenda-se manter apenas uma rota `/` clara (por exemplo, mover a rota do `main.py` para `index` ou remover a rota simples).

## Formato esperado dos arquivos de post (JSON)

Cada post é salvo como um arquivo JSON em `posts_content/` com o nome `TítuloDoPost.json`.

Estrutura esperada (exemplo):

```json
{
    "Título": "Meu Post Exemplo",
    "Data": "2025-10-25",
    "Conteúdo": "Texto do post...",
    "Tags": ["python", "flask"]
}
```

Observações e dicas:
- O código atual usa `titulo` como nome de arquivo diretamente (`posts_content/{titulo}.json`). Evite caracteres inválidos em nomes de arquivo (espaços, barras, acentos problemáticos) ou normalize o `titulo` antes de salvar.
- `posts.py` atualmente lê `Tags` como `tags.replace(" ", "").split(",")` ao criar o JSON, então o HTML espera que `Tags` seja uma lista no JSON lido.

## Templates / Contexto

- `index.html` espera receber no contexto `posts`, onde cada item em `posts` no código atual é uma tupla `(Título, Tags)`; no template as tags são iteradas com `{% for tag in post[1] %}`.
- `index.html` também itera sobre `categorias`, mas o blueprint atual não fornece `categorias` ao renderizar a página. Se quiser mostrar categorias, adicione `categorias` no contexto em `posts.py` ou atualize o template para ser resiliente quando `categorias` for ausente.

## Boas práticas e melhorias sugeridas

- Normalizar títulos antes de usar como nome de arquivo (slugify) ou usar IDs únicos para os filenames.
- Validar os dados do formulário ao criar posts (título obrigatório, conteúdo mínimo, escape de HTML conforme necessário).
- Tratar erros ao abrir/ler arquivos (arquivo ausente, JSON inválido) e mostrar página 404 personalizada para posts não encontrados.
- Adicionar paginação e filtro por tags/categorias.
- Proteger contra overwrites acidentais (confirmar se arquivo com mesmo nome existe antes de salvar).

## Próximos passos que posso executar para você

- Executar a aplicação localmente e confirmar as rotas.
- Atualizar `posts.py` para normalizar o título (slug) e fornecer `categorias` ao template.
- Adicionar testes simples ou um `Makefile`/script de execução.

Se quiser, eu já posso rodar a aplicação localmente agora e verificar o comportamento atual das rotas (posso também ajustar `index.html` ou `posts.py` para resolver a falta de `categorias`).

## Estrutura de pastas (detalhada)

Descrição das pastas e arquivos mais importantes do projeto:

- `main.py` — Ponto de entrada da aplicação. Registra o blueprint `posts_bp` e inicializa o servidor Flask.
- `posts.py` — Contém o blueprint `posts_bp` com as rotas de listagem, criação e exibição de posts.
- `posts_content/` — Diretório onde cada post é armazenado como um arquivo JSON. Um arquivo por post, com o nome `TituloDoPost.json`.
- `templates/` — Templates Jinja2 usados para renderizar as páginas:
    - `base.html` — layout base (header, footer, links para CSS/JS).
    - `index.html` — lista de posts (espera `posts`, opcionalmente `categorias`).
    - `post.html` — exibe o conteúdo completo de um post; espera `post_content`.
    - `criar_post.html` — formulário para criar novos posts (POST para `/criar_post`).
- `static/` — CSS e outros recursos estáticos (ex.: `style.css`).

## Detalhes dos templates e contexto esperado

- `index.html` (template principal de listagem):
    - Recebe `posts`: atualmente o `posts.py` fornece uma lista de tuplas `(Título, Tags)` — o template usa `post[0]` para o título e `post[1]` para as tags.
    - Opcionalmente recebe `categorias`: se não fornecido, o template deve ser atualizado para lidar com ausência (ou `posts.py` deve enviar `categorias=[]`).

- `post.html`:
    - Recebe `post_content`: é o objeto JSON carregado do arquivo, com chaves como `Título`, `Data`, `Conteúdo` e `Tags`.

- `criar_post.html`:
    - Formulário com campos `titulo`, `tags` e `texto`. O servidor salva os dados recebidos em `posts_content/{titulo}.json`.

Exemplo de como melhorar a robustez do template `index.html` (trecho):

```jinja
{% set categorias = categorias if categorias is defined else [] %}
```

Isso evita erros caso `categorias` não seja passado pelo contexto.

## Exemplo: como criar um post (formulário)

O formulário `criar_post.html` envia `POST` para `/criar_post` com os campos:

- `titulo` — título do post (usado também como nome do arquivo json).
- `tags` — string separada por vírgulas, ex.: `python, flask, web`.
- `texto` — corpo do post.

Exemplo de payload (usando `curl`) — isto simula o POST do formulário:

```bash
curl -X POST \
    -F "titulo=Meu Post" \
    -F "tags=python, flask" \
    -F "texto=Conteúdo do post aqui" \
    http://127.0.0.1:5000/criar_post -v
```

Após o POST bem-sucedido, o servidor salva `posts_content/Meu Post.json` (observe riscos com caracteres no nome do arquivo).

## Recomendações de melhorias (implementação sugerida)

- Slugify / normalizar `titulo` antes de usar como filename (remover espaços, acentos e caracteres inválidos). Exemplo de função simples em Python:

```python
import re
import unicodedata

def slugify(text):
        text = unicodedata.normalize('NFKD', text).encode('ascii', 'ignore').decode('ascii')
        text = re.sub(r'[^a-zA-Z0-9-]+', '-', text).strip('-').lower()
        return text

# use: filename = f"{slugify(titulo)}.json"
```

- Adicionar tratamento de erros ao ler arquivos JSON (retornar 404 quando não encontrado) e validação no formulário.

## Exemplo rápido: fornecer `categorias` a `index.html` no `posts.py`

Substitua a linha que chama `render_template("index.html", posts=all_posts)` por:

```python
categorias = ["Desenvolvimento", "Projetos", "Tutoriais"]
return render_template("index.html", posts=all_posts, categorias=categorias)
```

Isto garante que o bloco `{% for categoria in categorias %}` no template tenha dados para iterar.

---

Se quiser, eu aplico automaticamente as alterações sugeridas (slugify do título, proteção contra overwrite e envio de `categorias`) no código `posts.py` e atualizo os templates; diga se prefere que eu implemente essas mudanças agora.
