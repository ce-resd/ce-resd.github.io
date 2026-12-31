# Site da CE-RESD

Este repositório contém o site da Comissão Especial de Redes de Computadores e Sistemas Distribuídos da Sociedade Brasileira de Computação (CE-RESD/SBC).

O site é estático: usa HTML, CSS e JavaScript, sem banco de dados ou processamento no servidor.

## Como os arquivos são organizados

Os arquivos editáveis ficam em `src/`. O diretório `site/` contém o resultado publicado e não deve ser editado manualmente.

```text
gerar-paginas.py             gera os arquivos HTML de src/ em site/
src/
  conteudo.json              conteúdo de menu, notícias, documentos e pessoas
  modelo.html                cabeçalho, menu e rodapé comuns às páginas
  paginas/                   conteúdo específico de cada página
site/
  *.html                     páginas geradas pelo script
  arquivos/                  documentos para download, como PDFs
  fotos/                     fotos das pessoas
  assets/                    CSS, JavaScript, fontes e imagens
    rede.js                  anima a rede da página inicial
.github/workflows/publish.yml publica o diretório site/ no GitHub Pages
README.md                    este guia
```

## Como as páginas são geradas

Nenhuma página HTML é escrita por inteiro à mão. O script `gerar-paginas.py` monta cada uma a partir de três partes:

| Parte | Responde a | O que contém |
|---|---|---|
| `src/modelo.html` | O que é igual em todas as páginas? | cabeçalho, menu e rodapé |
| `src/paginas/*.html` | O que é próprio de cada página? | título, textos e a posição dos blocos |
| `src/conteudo.json` | Quais são os dados que mudam? | menu, notícias, documentos e pessoas |

```mermaid
flowchart TD
    M["src/modelo.html<br>moldura comum"] --> S(["gerar-paginas.py"])
    P["src/paginas/noticias.html<br>conteúdo da página"] --> S
    C["src/conteudo.json<br>dados"] --> S
    S --> H["site/noticias.html<br>página pronta"]
```

### Marcadores

Um marcador, iniciado por `$`, indica onde o script deve inserir algo.

No `modelo.html`:

| Marcador | É substituído por |
|---|---|
| `$titulo`, `$descricao` | dados do comentário no início de cada página |
| `$menu` | menu montado a partir do `conteudo.json` |
| `$conteudo` | restante do arquivo da página |

Nas páginas de `src/paginas/`:

| Marcador | É substituído por |
|---|---|
| `$ultimas_noticias` | as três primeiras notícias |
| `$todas_noticias` | todas as notícias |
| `$documentos` | blocos de documentos |
| `$gestao_atual` | coordenação e comitê gestor atuais |
| `$gestoes_anteriores` | gestões passadas |
| `$homenageados` | homenagens por ano |

### Exemplo

A página `src/paginas/noticias.html` contém, de forma resumida:

```html
<!--
  titulo: Notícias
  descricao: Notícias da CE-RESD.
-->
<h2>Publicações recentes</h2>
$todas_noticias
```

O script então:

1. lê `titulo` e `descricao` no comentário inicial;
2. troca `$todas_noticias` pelas notícias do `conteudo.json`;
3. encaixa o resultado no lugar de `$conteudo`, no `modelo.html`;
4. grava a página pronta em `site/noticias.html`.

### O que acontece com a pasta `site/`

- Os arquivos `.html` são sobrescritos a cada execução. Não os edite.
- Um `.html` sem arquivo de mesmo nome em `src/paginas/` é **apagado**.
- As pastas `assets/`, `arquivos/` e `fotos/` não são alteradas pelo script.

## Pré-requisitos

Para gerar o site localmente, instale:

- Python 3.7 ou mais recente;
- um editor de texto, como o VS Code;
- um navegador para conferir o resultado.

Não são necessárias bibliotecas Python externas.

## Atualização rápida

No terminal, a partir da raiz do projeto:

```bash
python3 gerar-paginas.py
```

No Windows, se o comando `python3` não estiver disponível:

```powershell
py gerar-paginas.py
```

Depois, abra `site/index.html` no navegador.

Atualizações simples em HTML ou CSS podem ser vistas diretamente no navegador após serem abertas. Para alterar conteúdo proveniente de `src/conteudo.json` ou para criar ou excluir uma página, execute o gerador novamente.

## Estrutura do `src/conteudo.json`

| Chave | Conteúdo |
|---|---|
| `menu` | itens principais e subitens do menu |
| `noticias` | notícias, com a mais recente primeiro |
| `documentos` | blocos da página Documentos e seus arquivos |
| `gestao_atual` | período, coordenação, instituição e comitê da gestão atual |
| `gestoes_anteriores` | gestões anteriores, da mais recente para a mais antiga |
| `homenageados` | ano e lista de pessoas homenageadas |
| `fotos` | relação entre nomes de pessoas e arquivos de foto |

O arquivo segue a sintaxe JSON:

- use aspas duplas em nomes e textos;
- não use comentários;
- coloque vírgulas entre os itens, mas não depois do último item;
- use `\"` para incluir aspas dentro de um texto.

Se houver um erro de sintaxe ou uma data inválida, o script informa o problema no terminal.

### Adicionar uma notícia

Insira o novo objeto no início da lista `noticias`, logo após o `[`.

```json
{
  "data": "2027-01-15",
  "titulo": "Título da notícia",
  "resumo": "Uma ou duas frases sobre a notícia.",
  "link": "https://endereco-da-noticia"
},
```

A data deve usar o formato `AAAA-MM-DD`. A página inicial mostra automaticamente as três notícias mais recentes; a página Notícias mostra todas.

### Adicionar um documento

1. Copie o PDF para `site/arquivos/`.
2. Use um nome de arquivo curto, sem espaços ou acentos.
3. Adicione o documento à lista `arquivos` do bloco correspondente em `src/conteudo.json`.

```json
"arquivos": [
  {
    "nome": "Ata de maio de 2026 (PDF)",
    "endereco": "arquivos/ata-2026-05.pdf"
  },
  {
    "nome": "Ata de maio de 2025 (PDF)",
    "endereco": "arquivos/ata-2025-05.pdf"
  }
]
```

Uma lista vazia (`[]`) faz o documento aparecer com o selo “Arquivo em breve”.

Cada arquivo recebe automaticamente um ícone do [Bootstrap Icons](https://icons.getbootstrap.com/) conforme a extensão do `endereco` (PDF, texto, planilha, apresentação, imagem ou compactado); outras extensões usam um ícone genérico. Endereços externos (`http` ou `https`) sem uma dessas extensões, como as atas publicadas no site do LARC, recebem um ícone de link. Os ícones ficam em `site/assets/icones/`.

### Atualizar o SBRC

- Em `src/paginas/index.html`, atualize o bloco “Destaque” para o destaque da edição atual.
- Em `src/paginas/sbrc.html`, adicione uma nova linha `<tr>` no topo da tabela de edições anteriores, com a edição (por exemplo, `44º SBRC`), a data (por exemplo, `25 a 29 de maio de 2026`), o local e o site.
- Confirme os nomes, datas, cidade e endereço do evento antes da publicação.

### Atualizar a coordenação

Para atualizar apenas o comitê da gestão atual, edite `comite` em `gestao_atual`:

```json
"gestao_atual": {
  "periodo": "2025–2027",
  "coordenacao": "Everton Cavalcante",
  "lattes": "http://lattes.cnpq.br/0000000000000000",
  "instituicao": "Universidade Federal do Rio Grande do Norte (UFRN)",
  "comite": [
    {
      "nome": "Nome do primeiro membro",
      "lattes": "http://lattes.cnpq.br/0000000000000000",
      "instituicao": "Nome da universidade (SIGLA)"
    },
    {
      "nome": "Nome do segundo membro",
      "lattes": "http://lattes.cnpq.br/0000000000000000",
      "instituicao": "Nome da universidade (SIGLA)"
    }
  ]
}
```

O campo `lattes` é opcional: quando preenchido, o nome vira um link para o Currículo Lattes. Para a coordenação, ele fica ao lado de `coordenacao` e `instituicao`.

Ao encerrar uma gestão:

1. coloque a gestão que terminou no início de `gestoes_anteriores`;
2. atualize `gestao_atual` com a nova coordenação e o novo período;
3. atualize o nome e o e-mail em `src/paginas/contato.html`;
4. execute `python3 gerar-paginas.py`.

### Adicionar uma homenagem

Insira uma nova entrada no início da lista `homenageados`:

```json
{
  "ano": "2027",
  "pessoas": [
    {
      "nome": "Nome da pessoa",
      "lattes": "http://lattes.cnpq.br/0000000000000000",
      "detalhe": "Instituição"
    }
  ]
}
```

Use `detalhe` vazio (`""`) quando não houver instituição ou outra informação adicional. O campo `lattes` é opcional: quando informado, o nome vira um link para o Currículo Lattes.

### Adicionar uma foto

1. Recorte a imagem em formato quadrado, aproximadamente 400 × 400 pixels.
2. Salve-a em `site/fotos/` com nome sem espaços ou acentos.
3. Acrescente a relação em `fotos`.

```json
"fotos": {
  "Everton Cavalcante": "fotos/everton-cavalcante.jpg"
}
```

O nome da chave deve ser idêntico ao nome usado nas listas de coordenação, comitê ou homenageados. Use somente fotos autorizadas pela pessoa ou pelos responsáveis legais.

O script verifica se o arquivo existe em `site/fotos/`. Quando não encontra uma foto cadastrada, usa automaticamente as iniciais do nome.

## Criar uma página

1. Crie `src/paginas/nova.html`:

```html
<!--
  titulo: Nova página
  descricao: Frase curta sobre o conteúdo da página.
-->
<div class="faixa">
  <div class="container">
    <h1>Nova página</h1>
    <p>Subtítulo da página.</p>
  </div>
</div>

<section>
  <div class="container">
    <p>Conteúdo da página.</p>
  </div>
</section>
```

O cabeçalho entre `<!--` e `-->` é obrigatório e deve conter `titulo` e `descricao`.

2. Acrescente a nova página ao menu em `src/conteudo.json`:

```json
{
  "pagina": "nova.html",
  "rotulo": "Nova página"
}
```

3. Execute o gerador.

Para excluir uma página:

1. remova o arquivo em `src/paginas/`;
2. remova a entrada correspondente no menu;
3. execute `python3 gerar-paginas.py`.

O script remove automaticamente a página antiga correspondente de `site/`.

## Marcadores disponíveis nas páginas

Os arquivos em `src/paginas/` podem usar marcadores substituídos pelo gerador:

| Marcador | Conteúdo inserido |
|---|---|
| `$ultimas_noticias` | três notícias mais recentes |
| `$todas_noticias` | todas as notícias |
| `$documentos` | documentos configurados em `conteudo.json` |
| `$gestao_atual` | gestão atual |
| `$gestoes_anteriores` | gestões anteriores |
| `$homenageados` | homenageados por ano |

Para exibir o caractere `$` literalmente em uma página, escreva `$$`.

## Cuidados gerais

- Não edite diretamente os arquivos HTML em `site/`; eles são gerados novamente.
- Não altere os marcadores existentes sem conferir em `src/paginas/` onde são usados.
- Não faça commits de documentos internos ou fotos sem autorização.
- Antes de alterações grandes, faça uma cópia do projeto.

## Identidade visual

| Cor | Código | Uso |
|---|---|---|
| Azul profundo | `#003B8E` | títulos, faixas e rodapé |
| Ciano tecnológico | `#00B4D8` | detalhes; não usar em texto sobre branco |
| Cinza grafite | `#4A4A4A` | texto |

As cores estão no início de `site/assets/style.css`. Não distorça, recolora ou redesenhe a logomarca. O rodapé usa a versão branca.

## Acessibilidade e responsividade

- Descreva imagens no atributo `alt`;
- use textos de link claros, como “Regimento (PDF)”, em vez de “clique aqui”;
- mantenha títulos em ordem hierárquica;
- teste o site no computador, no celular e apenas pelo teclado;
- use `Tab` para navegar, `Enter` para ativar controles e `Esc` para fechar elementos suportados.

O VLibras depende do serviço `vlibras.gov.br` e de conexão com a internet.

## Publicação no GitHub Pages

O diretório `site/` é publicado pelo arquivo `.github/workflows/publish.yml` sempre que houver alterações na branch `main`.

### Primeira publicação

1. Crie uma conta no GitHub e um repositório público.
2. Envie o conteúdo deste projeto para o repositório.
3. Confirme que a pasta `.github/workflows/publish.yml` foi enviada.
4. Em **Settings > Pages**, configure **Source** como **GitHub Actions**.
5. Vá em **Actions**, selecione **Publicar site** e execute o workflow.
6. Quando a execução terminar com sucesso, o endereço será exibido em **Settings > Pages**.

A branch `main` será usada automaticamente pelo workflow atual.

### Atualizações

No GitHub, edite os arquivos em `src/` e confirme as alterações por meio de um commit. A publicação começa automaticamente.

O workflow executa `python3 gerar-paginas.py` antes de publicar. Assim, o conteúdo de `site/` não precisa ser enviado ou atualizado manualmente.

Se a execução apresentar um `X` vermelho em **Actions**, abra a execução para ler o erro. A versão anteriormente publicada continua disponível.

### Evitar indexação durante uma versão de teste

Em `src/modelo.html`, dentro de `<head>`, adicione:

```html
<meta name="robots" content="noindex">
```

Remova essa linha antes da publicação definitiva.

## Lista de verificação antes da publicação

- [ ] Confirme o coordenador atual, o comitê gestor e o período da gestão.
- [ ] Confirme as datas e o local do próximo SBRC.
- [ ] Confira nomes, instituições e detalhes das homenagens.
- [ ] Confira documentos e links externos.
- [ ] Obtenha autorização de uso das fotos.
- [ ] Execute o gerador e confira `site/index.html`.
- [ ] Teste os links, o menu mobile, o teclado e o VLibras.
- [ ] Remova os arquivos temporários de `site/arquivos/` e `site/fotos/`.
- [ ] Remova eventuais configurações `noindex` usadas em testes.
