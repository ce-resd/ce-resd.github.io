# Site da CE-RESD

Site da Comissão Especial de Redes de Computadores e Sistemas Distribuídos (SBC). É **estático**: usa HTML, CSS e JavaScript, sem banco de dados nem processamento no servidor.

## 1. Estrutura

```text
gerar.py              monta as páginas
README.md             este guia
.github/workflows/publish.yml   publicação automática no GitHub Pages
src/                  ONDE VOCÊ EDITA
  conteudo.json         menu, notícias, documentos, pessoas e fotos
  modelo.html         cabeçalho e rodapé de todas as páginas
  paginas/            texto de cada página
site/                 O QUE É PUBLICADO
  *.html              gerados (não edite)
  arquivos/           seus PDFs
  fotos/              fotos das pessoas
  assets/
    estilo.css        aparência
    menu.js           funcionamento do menu
    documentos.js     abre o documento escolhido no menu
    vlibras.js        ativa o tradutor de Libras
    logo-topo.png     logomarca do cabeçalho
    logo-branca.png   logomarca do rodapé
    logo-completa.png logomarca para download
    icone.png         ícone da aba do navegador
    fonts/            Montserrat
```

## 2. Como atualizar

É preciso ter o **Python 3.7 ou mais recente** e um editor de texto, como o VS Code.

1. Edite o arquivo desejado.
2. No terminal, dentro da pasta do projeto, rode `python3 gerar.py` (no Windows, `py gerar.py`).
3. Abra `site/index.html` no navegador e confira.
4. Publique o conteúdo de `site/`.

Trocar um arquivo sem mudar o nome não exige o passo 2. Cadastrar uma foto ou um documento em `conteudo.json` exige.

## 3. Tarefas comuns

### Como editar o `conteudo.json`

O arquivo tem estas partes:

| Chave | O que contém |
|---|---|
| `menu` | itens do menu: `pagina`, `rotulo` e, se houver, `subitens` |
| `noticias` | a mais recente primeiro; a página inicial mostra três |
| `documentos` | blocos da página Documentos e seus `arquivos` |
| `gestao_atual` | `periodo`, `coordenacao`, `instituicao` e `comite` |
| `gestoes_anteriores` | da mais recente para a mais antiga |
| `homenageados` | `ano` e `pessoas`, cada uma com `nome` e `detalhe` |
| `fotos` | nome da pessoa e o arquivo da foto |

Regras do formato JSON: textos entre aspas duplas; vírgula entre os itens, **mas não depois do último**; não há comentários. Aspas dentro de um texto levam barra: `\"assim\"` (ou use “aspas curvas”).

### Adicionar uma notícia

Cole no **início** da lista `noticias`, logo após o `[`:

```json
{
  "data": "2027-01-15",
  "titulo": "Título da notícia",
  "resumo": "Uma ou duas frases.",
  "link": "https://endereco-da-noticia"
},
```

A data segue a ordem ano-mês-dia.

### Adicionar um documento

1. Copie o PDF para `site/arquivos/`, com nome sem espaços nem acentos.
2. Em `documentos`, preencha `arquivos` no item correspondente:

```json
"arquivos": [
  { "nome": "Ata de maio de 2026 (PDF)", "endereco": "arquivos/ata-2026-05.pdf" },
  { "nome": "Ata de maio de 2025 (PDF)", "endereco": "arquivos/ata-2025-05.pdf" }
]
```

Lista vazia (`[]`) mostra "Arquivo em breve".

### Atualizar o SBRC

- `src/paginas/index.html`: bloco "Destaque" (nome, datas, cidade e link).
- `src/paginas/sbrc.html`: nova linha `<tr>` no topo da tabela.

### Atualizar a coordenação

**Comitê da gestão atual:** preencha a lista `comite`:

```json
"gestao_atual": {
  "periodo": "2025–2027",
  "coordenacao": "Everton Cavalcante",
  "instituicao": "UFRN",
  "comite": ["Nome do primeiro membro", "Nome do segundo membro"]
},
```

**Troca de gestão:**

1. Cole a gestão que está saindo no início de `gestoes_anteriores`:

```json
{
  "periodo": "2025–2027",
  "coordenacao": "Nome de quem coordenou",
  "comite": ["Nome", "Nome"]
},
```

2. Atualize `gestao_atual`.
3. Atualize o nome e o e-mail em `src/paginas/contato.html`.

### Adicionar uma homenagem

No início de `homenageados`:

```json
{ "ano": "2027", "pessoas": [{ "nome": "Nome da pessoa", "detalhe": "Instituição" }] },
```

### Adicionar uma foto

1. Recorte a imagem em formato quadrado (cerca de 400 x 400 px).
2. Salve em `site/fotos/`, com nome sem espaços nem acentos.
3. Preencha `fotos`, sem vírgula após a última linha:

```json
"fotos": {
  "Everton Cavalcante": "fotos/everton-cavalcante.jpg"
}
```

O nome deve ser idêntico ao das listas. Use apenas fotos autorizadas pela pessoa (ou pela família, em homenagem póstuma).

### Criar uma página

1. Crie `src/paginas/nova.html`:

```html
<!--
  titulo: Nova página
  descricao: Frase curta sobre a página.
-->
<div class="faixa">
  <div class="container">
    <h1>Nova página</h1>
    <p>Subtítulo.</p>
  </div>
</div>

<section>
  <div class="container">
    <p>Conteúdo.</p>
  </div>
</section>
```

2. Em `menu`, acrescente `{ "pagina": "nova.html", "rotulo": "Nova página" }`, com vírgula entre os itens.

Ao excluir uma página, apague-a em `src/paginas/`, em `site/` e no menu.

## 4. Cuidados

- Nas páginas de `src/`, o símbolo `$` é reservado. Para exibi-lo, escreva `$$`.
- Não apague marcadores como `$documentos` ou `$menu`: é neles que o conteúdo é inserido.
- Se o `conteudo.json` tiver erro de digitação, o comando informa a linha.
- Guarde uma cópia do projeto antes de mudanças grandes.

## 5. Identidade visual

| Cor | Código | Uso |
|---|---|---|
| Azul Profundo | `#003B8E` | títulos, faixas e rodapé |
| Ciano Tecnológico | `#00B4D8` | detalhes (não usar em texto sobre branco) |
| Cinza Grafite | `#4A4A4A` | texto |

As cores ficam no início de `estilo.css`. Não distorça nem recolora a logomarca; no rodapé usamos a versão branca.

## 6. Acessibilidade e responsividade

- Ao incluir imagens, preencha o `alt` com uma descrição.
- Use textos de link claros, como "Regimento (PDF)", em vez de "clique aqui".
- O VLibras depende do serviço `vlibras.gov.br` e de internet.
- Depois de mudanças, teste no celular, no computador e só com o teclado (Tab, Enter e Esc).

## 7. Antes da primeira publicação

- [ ] Confirmar o coordenador atual e as datas do SBRC.
- [ ] Conferir as homenagens (o ano de 2025 foi deduzido).
- [ ] Incluir o comitê gestor atual e o e-mail da coordenação.
- [ ] Testar o VLibras no site publicado.
- [ ] Obter as fotos e a autorização de uso.
- [ ] Apagar os `LEIAME.txt` de `site/arquivos/` e `site/fotos/`.

## 8. Fontes do conteúdo inicial

- Coordenador atual: http://www.larc.org.br/index.php/reunioes/138-2025-08-17-23-16-17
- Gestões anteriores: https://ce-resd.sbc.org.br/?page_id=31
- Prêmio: https://ce-resd.sbc.org.br/?page_id=296 , https://sbrc.sbc.org.br/2025/en/paineis/ , https://web.inf.ufpr.br/dinf/?p=2535 e https://ic.unicamp.br/noticia/12865/prof-edmundo-madeira-recebe-premio-destaque-sbrc-2026/
- SBRC 2027: https://www.sbc.org.br/evento/xlv-simposio-brasileiro-de-redes-de-computadores-e-sistemas-distribuidos/

## 9. Homologação no GitHub Pages

O site fica **público**. Na conta gratuita, o repositório também precisa ser público: não envie documentos internos nem fotos sem autorização.

### Primeira publicação (use um computador)

1. Crie uma conta em github.com e um repositório novo, por exemplo `ce-resd`, marcado como **Public**.
2. Descompacte o zip.
3. No repositório, use **Add file > Upload files** e arraste `gerar.py`, `README.md` e as pastas `src` e `site`. Confirme em **Commit changes**.
4. A pasta `.github` é oculta e pode não ir no passo 3. Use **Add file > Create new file**, digite o nome `.github/workflows/publish.yml`, cole o conteúdo do arquivo e confirme.
5. Vá em **Settings > Pages** e, em **Source**, escolha **GitHub Actions**.
6. Vá em **Actions > Publicar site > Run workflow**.
7. Ao terminar (marca verde), o endereço aparece em **Settings > Pages**, no formato `https://SEU-USUARIO.github.io/ce-resd/`.

### Alterações

Abra o arquivo no GitHub, clique no lápis, edite e confirme em **Commit changes**. A publicação é automática, sem precisar de Python no seu computador. Se aparecer um X vermelho em **Actions**, abra a execução para ver o erro; o site anterior continua no ar.

### Evitar que buscadores indexem a versão de teste

Em `src/modelo.html`, dentro de `<head>`, acrescente:

```html
<meta name="robots" content="noindex">
```

**Remova essa linha antes de publicar na SBC.**

### Depois de aprovado

Envie para a SBC o conteúdo da pasta `site/` gerada com a versão aprovada: baixe o repositório (**Code > Download ZIP**) e rode `python3 gerar.py`.
