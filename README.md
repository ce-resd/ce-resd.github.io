# Site da CE-RESD SBC

Este repositório contém o site da Comissão Especial de Redes de Computadores e Sistemas Distribuídos (CE-RESD) da Sociedade Brasileira de Computação (SBC).

## Como os arquivos são organizados

O site é estático e usa apenas HTML, CSS e JavaScript, sem banco de dados ou processamento no servidor. Os arquivos editáveis ficam em `src/`. O diretório `site/` contém o resultado publicado e **não deve ser editado manualmente**.

```text
├── .github/workflows/publish.yml    Publica o diretório site/ no GitHub Pages
├── gerar-paginas.py                 gera os arquivos HTML de src/ em site/
├── site/
│   ├── *.html                       Páginas geradas pelo script Python
│   ├── arquivos/                    Arquivos PDF para download
│   ├── fotos/                       Fotos de pessoas
│   ├── assets/                      Arquivos CSS, JavaScript, fontes e imagens
├── src/
│   ├── conteudo.json                Conteúdo de menu e das demais páginas
│   ├── modelo.html                  Estrutura de cabeçalho, menu e rodapé comuns às páginas (HTML)
│   ├── paginas/                     Conteúdo específico de cada página
├── README.md                        Este guia
```

## Como as páginas são geradas

Nenhuma página HTML é escrita inteiramente à mão. O *script* [`gerar-paginas.py`](gerar-paginas.py), implementado em Python, monta cada uma a partir de três partes:

| Parte | Responde a | O que contém |
| :---- | :--------- | :----------- |
| [`src/modelo.html`](src/modelo.html) | O que é igual em todas as páginas? | Cabeçalho, menu e rodapé |
| [`src/paginas/*.html`](src/paginas/) | O que é próprio de cada página? | Título, textos e posição de blocos |
| [`src/conteudo.json`](src/conteudo.json) | Quais dados mudam? | Itens de menu, notícias, documentos e pessoas |

```mermaid
flowchart TD
    M["src/modelo.html<br>template comum"] --> S(["gerar-paginas.py"])
    P["src/paginas/noticias.html<br>conteúdo da página"] --> S
    C["src/conteudo.json<br>dados"] --> S
    S --> H["site/noticias.html<br>página pronta"]
```

### Marcadores

Um marcador, iniciado por `$`, indica onde o *script* deve inserir algo.

Em [`modelo.html`](src/modelo.html):

- `$titulo` e `$descricao` são substituídos pelos respectivos dados que constam no comentário presente no início de cada página
- `$menu` refere-se ao menu montado a partir do arquivo [`conteudo.json`](src/conteudo.json)
- `$conteudo` refere-se ao restante do arquivo da página

Nas páginas em [`src/paginas/`](src/paginas):

- `$ultimas_noticias` contém apenas as três últimas notícias, exibidas na página principal
- `$todas_noticias` contém todas as notícias, exibidas na página Notícias
- `$documentos` contém blocos de documentos, listados na página Documentos
- `$gestao_atual` apresenta a Coordenação e o Comitê Gestor atuais da CE-RESD na página Coordenação
- `$gestoes_anteriores` apresenta gestões passadas da CE-RESD na página Coordenação
- `$homenageados` lista as pessoas homenageadas por ano com o Prêmio Destaque SBRC, na página Homenagens

### Exemplo

A página [`src/paginas/noticias.html`](src/paginas/noticias.html) contém, de forma resumida:

```html
<!--
  titulo: Notícias
  descricao: Notícias da CE-RESD.
-->
<div class="faixa">
  <div class="container">
    <h1>Notícias</h1>
  </div>
</div>

<section>
  <div class="container">
    <h2>Publicações Recentes</h2>
    $todas_noticias
  </div>
</section>
```

O *script* então:

1. lê `titulo` e `descricao` no comentário presente no início da página;
2. substitui `$todas_noticias` pelas notícias especificadas no arquivo [`conteudo.json`](src/conteudo.json);
3. enquadra o resultado no lugar de `$conteudo` em [`modelo.html`](src/modelo.html);
4. grava a página pronta em [`site/noticias.html`](site/noticias.html).

O que acontece com a pasta `site/`:

- Os arquivos `.html` são sobrescritos a cada execução do *script* e **não devem ser editados manualmente**.
- Arquivos `.html` sem arquivos correspondentes na pasta [`src/paginas/`](src/paginas/) são apagados.
- O *script* não altera as pastas [`assets/`](site/assets), [`arquivos/`](site/arquivos) e [`fotos/`](site/fotos).

## Pré-requisitos

Para gerar o site localmente, a máquina deve ter Python 3.7 ou mais recente, um editor de texto (de preferência um IDE) e um navegador da web para visualizar o resultado. Não são necessárias bibliotecas Python externas.

## Atualização rápida

No terminal, a partir da raiz do projeto, execute o seguinte comando:

```bash
python3 gerar-paginas.py
```

Depois, abra o arquivo [`site/index.html`](site/index.html) no navegador.

Atualizações simples em HTML ou CSS podem ser vistas diretamente no navegador após abrir o arquivo. Por outro lado, alterações no conteúdo proveniente do arquivo [`conteudo.json`](src/conteudo.json) ou a criação ou exclusão de uma página exigem executar o *script* novamente.

## Estrutura do arquivo [`conteudo.json`](src/conteudo.json)

| Chave | Conteúdo |
| :---- | :------- |
| `menu` | Itens principais e subitens do menu |
| `noticias` | Notícias, ordenadas da mais recente para a mais antiga |
| `documentos` | Blocos da página Documentos e seus arquivos |
| `gestao_atual` | Período da gestão atual, com nomes do Coordenador e dos membros do Comitê Gestor |
| `gestoes_anteriores` | Gestões anteriores, da mais recente para a mais antiga, com nomes de Coordenadores e dos membros do Comitê Gestor |
| `homenageados` | Ano e lista de pessoas homenageadas com o Prêmio Destaque SBRC |
| `fotos` | Lista de nomes de pessoas e respectivos arquivos de foto |

O arquivo segue a sintaxe JSON. Portanto:

- use aspas duplas em nomes e textos;
- não use comentários;
- coloque vírgulas entre os itens, mas não depois do último item;
- use `\"` para incluir aspas dentro de um texto.

Se houver erro de sintaxe ou data inválida, o *script* informa o problema no terminal.

### Para adicionar uma notícia

Insira o novo objeto no início da lista `noticias`, logo após `[`. Por exemplo:

```json
{
  "data": "2027-01-15",
  "titulo": "Título da notícia",
  "resumo": "Uma ou duas frases sobre a notícia.",
  "link": "https://endereco-da-noticia"
},
```

Use o formato `yyyy-MM-dd` para o atributo `data`; ele será automaticamente convertido para o formato de dia, mês e ano em português.

A página inicial mostra automaticamente as três notícias mais recentes, enquanto a página Notícias mostra todas.

### Para adicionar um documento

1. Copie o arquivo para a pasta [`site/arquivos/`](site/arquivos/).
2. Use um nome de arquivo curto, sem espaços ou acentos.
3. Adicione o documento à lista `arquivos` do bloco correspondente em [`conteudo.json`](src/conteudo.json). Por exemplo:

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

Uma lista vazia (`[]`) faz com que o selo "Arquivo em breve" seja exibido.

Cada arquivo recebe automaticamente um ícone do [*Bootstrap Icons*](https://icons.getbootstrap.com/) conforme a extensão do atributo `endereco` (PDF, texto, planilha, apresentação, imagem ou compactado); outras extensões usam um ícone genérico. Endereços externos (`http` ou `https`) sem uma dessas extensões, como as atas publicadas no site do LARC, recebem um ícone de *link*. Os respectivos arquivos de ícones estão em [`site/assets/icones/`](site/assets/icones/).

### Para incluir nova edição do SBRC

- No arquivo [`src/paginas/index.html`](src/paginas/index.html), atualize o bloco "Destaque" com o destaque da edição atual.
- Em [`src/paginas/sbrc.html`](src/paginas/sbrc.html), adicione uma nova linha `<tr>` no topo da tabela da edição atual com a edição (por exemplo, `45º SBRC`), a data (por exemplo, `17 a 21 de maio de 2027`), o local e o *link* para o site do evento.
- Em [`src/paginas/sbrc.html`](src/paginas/sbrc.html), adicione uma nova linha `<tr>` no topo da tabela de edições anteriores com a última edição realizada (por exemplo, `44º SBRC`), a data (por exemplo, `25 a 29 de maio de 2026`), o local e os *links* para o site e para o volume dos anais.
- Confirme todas as informações do evento antes de publicar.

### Para atualizar a Coordenação

Para atualizar a Coordenação atual, edite `gestao_atual` no arquivo [`conteudo.json`](src/conteudo.json):

```json
"gestao_atual": {
  "periodo": "2025–2027",
  "coordenacao": "Coordenador",
  "lattes": "http://lattes.cnpq.br/00000000000000000",
  "instituicao": "Universidade do Brasil",
  "comite": [
    {
      "nome": "Membro 1",
      "lattes": "http://lattes.cnpq.br/00000000000000000",
      "instituicao": "Universidade do Brasil"
    },
    {
      "nome": "Membro 2",
      "lattes": "http://lattes.cnpq.br/00000000000000000",
      "instituicao": "Universidade do Brasil"
    }
  ]
}
```

O campo `lattes` é opcional: quando preenchido, o nome vira um link para o Currículo Lattes. Confira todas as informações de cada pessoa antes de publicar.

Ao encerrar uma gestão:

1. coloque a gestão que terminou no início de `gestoes_anteriores`;
2. atualize `gestao_atual` com a nova Coordenação e o novo período;
3. atualize o nome e o e-mail na página [`src/paginas/contato.html`](src/paginas/contato.html);
4. execute o *script*.

### Para adicionar uma pessoa homenageada

Insira uma nova entrada no início da lista `homenageados` no arquivo [`conteudo.json`](src/conteudo.json):

```json
{
  "ano": "2027",
  "pessoas": [
    {
      "nome": "Nome da Pessoa",
      "lattes": "http://lattes.cnpq.br/0000000000000000",
      "detalhe": "Instituição"
    }
  ]
}
```

Use `detalhe` vazio (`""`) quando não houver instituição ou outra informação adicional. O campo `lattes` é opcional: quando informado, o nome vira um *link* para o Currículo Lattes.

### Para adicionar uma foto

1. Recorte a imagem em formato quadrado, de aproximadamente 400 × 400 pixels.
2. Salve o arquivo na pasta [`site/fotos/`](site/fotos/) com um nome sem espaços ou acentos.
3. Adicione o arquivo à lista `fotos` no arquivo [`conteudo.json`](src/conteudo.json):

```json
"fotos": {
  "Nome da Pessoa": "fotos/pessoa-x.jpg"
}
```

O nome da chave deve ser **idêntico** ao usado nas listas de Coordenação, Comitê Gestor ou homenageados.

O *script* verifica se o arquivo existe na pasta [`site/fotos/`](site/fotos). Se não encontrar uma foto cadastrada, ele usa automaticamente as iniciais do nome.

## Para criar uma página

1. Crie um novo arquivo HTML na pasta `src/paginas/` seguindo esta estrutura:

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

2. Acrescente a nova página ao menu no arquivo [`conteudo.json`](`src/conteudo.json`):

```json
{
  "pagina": "nova.html",
  "rotulo": "Nova página"
}
```

3. Execute o *script*.

Para excluir uma página:

1. remova o arquivo da pasta [`src/paginas/`](src/paginas);
2. remova a entrada correspondente no menu no arquivo [`conteudo.json`](src/conteudo.json);
3. execute novamente o *script* para remover automaticamente a página antiga correspondente de `site/`.

## Cuidados gerais

- Não edite diretamente os arquivos HTML em `site/`, pois o *script* os gera novamente a cada execução.
- Não altere os marcadores existentes sem verificar onde são usados em `src/paginas/`.
- Não faça *commits* de arquivos internos sem autorização.
- Antes de grandes alterações, faça um *backup* do projeto.

## Identidade visual

| Cor | Código | Uso |
| :-- | :----- | :-- |
| Azul profundo | `#00337F` | Títulos, faixas e rodapé |
| Ciano tecnológico | `#00A3C9` | Detalhes; não usar em texto sobre branco |
| Cinza grafite | `#4A4A4A` | Texto |

As cores estão definidas no início do arquivo [`style.css`](`site/assets/style.css`). Siga estritamente as instruções do Manual de Identidade Visual da CE-RESD.

## Publicação no GitHub Pages

A versão de homologação do site da CE-RESD está publicada no GitHub Pages para testes e validação. O arquivo [`.github/workflows/publish.yml`](.github/workflows/publish.yml) publica automaticamente o diretório `site/` do repositório sempre que houver alterações na *branch* `main`.

Para atualizar o site, edite os arquivos na pasta `src/` e confirme as alterações com um *commit* na *branch* `main`. A publicação é automática: o *workflow* executa o comando `python3 gerar-paginas.py` antes de publicar. Assim, não é necessário enviar ou atualizar manualmente o conteúdo da pasta `site/` para publicar no GitHub Pages. Se a execução mostrar um `X` vermelho em **Actions**, abra-a para ler o erro. A versão publicada anteriormente continua disponível.

## Publicação da versão oficial no site da SBC

Recomenda-se fortemente hospedar o site da CE-RESD em um servidor da SBC, como para as demais Comissões Especiais. Para publicar o conteúdo do site no servidor, basta enviar todos os arquivos da pasta `site/` para o diretório de publicação do servidor Web correspondente.

**Atenção:** A versão de homologação foi configurada para evitar indexação durante testes. Por isso, no arquivo [`modelo.html`](src/modelo.html), a *tag* `<meta>` no cabeçalho (`<head>`) está da seguinte forma:

```html
<meta name="robots" content="noindex">
```

Remova essa linha antes de publicar o site definitivamente no servidor da SBC.
