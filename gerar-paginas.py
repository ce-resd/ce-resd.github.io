"""
Monta as páginas do site: junta o conteúdo do diretório "src" 
e grava o HTML no diretório "site"

Uso: python3 gerar-paginas.py

    src/modelo.html     cabeçalho e rodapé comuns a todas as páginas
    src/paginas/*.html  conteúdo próprio de cada página
    src/conteudo.json   menu, notícias, documentos, pessoas e fotos

Nas páginas, marcadores como $documentos são substituídos por blocos HTML
montados pelas funções definidas neste script.
"""

import json
import sys
from datetime import date
from html import escape
from pathlib import Path
from string import Template
from textwrap import indent
from urllib.parse import urlsplit

root = Path(__file__).parent


def ler_conteudo():
    """Lê o arquivo "src/conteudo.json". Se houver algum erro, informa em qual linha."""
    arquivo = root / "src" / "conteudo.json"
    try:
        return json.loads(arquivo.read_text(encoding="utf-8"))
    except json.JSONDecodeError as erro:
        sys.exit(f"Erro em {arquivo}, linha {erro.lineno}, coluna {erro.colno}: "
                 "confira vírgulas, aspas e colchetes nessa linha e na anterior.")
    except FileNotFoundError:
        sys.exit(f"Erro: arquivo não encontrado: {arquivo}")
    except OSError as erro:
        sys.exit(f"Erro ao ler {arquivo}: {erro}")

conteudo = ler_conteudo()

meses = ("janeiro fevereiro março abril maio junho julho agosto "
         "setembro outubro novembro dezembro").split()


# Auxiliares

def data_por_extenso(texto_iso):
    """Converte uma data no formato "yyyy-MM-dd" em "dd de mês de yyyy"."""
    try:
        dia = date.fromisoformat(texto_iso)
    except (TypeError, ValueError):
        sys.exit(f"Erro: data inválida {texto_iso!r}; use o formato AAAA-MM-DD.")
    return f"{dia.day} de {meses[dia.month - 1]} de {dia.year}"


def envolver(abertura, itens, fechamento):
    """Coloca os itens (um por linha, recuados) entre duas tags HTML."""
    miolo = indent("\n".join(itens), "  ")
    return f"{abertura}\n{miolo}\n{fechamento}"


def bloco_expansivel(titulo, itens, aberto=False, identificador=""):
    """Bloco que abre e fecha ao clicar no título (elemento <details>)."""
    atributos = f' id="{identificador}"' if identificador else ""
    if aberto:
        atributos += " open"
    return envolver(f"<details{atributos}>",
                    [f"<summary>{titulo}</summary>"] + itens,
                    "</details>")


def marca_pagina_atual(link, pagina_atual):
    """Atributo que informa aos leitores de tela qual é a página aberta."""
    return ' aria-current="page"' if link == pagina_atual else ""


def texto(valor):
    """Escapa texto que será usado dentro do conteúdo HTML."""
    return escape(str(valor), quote=False)


def atributo(valor):
    """Escapa texto que será usado dentro de um atributo HTML."""
    return escape(str(valor), quote=True)


# Menu

def montar_menu(pagina_atual):
    """Gera o menu de navegação, com destaque para a página atual."""
    itens = []
    for numero, item in enumerate(conteudo["menu"]):
        link, rotulo = item["pagina"], item["rotulo"]
        subitens = item.get("subitens", [])
        paginas_do_item = [link] + [sub["pagina"] for sub in subitens]
        classe = ' class="ativo"' if pagina_atual in paginas_do_item else ""

        if not subitens:
            atual = marca_pagina_atual(link, pagina_atual)
            itens.append(f'<li{classe}><a href="{atributo(link)}"{atual}>{texto(rotulo)}</a></li>')
            continue

        links = [
            f'<li><a href="{atributo(sub["pagina"])}"{marca_pagina_atual(sub["pagina"], pagina_atual)}>'
            f'{texto(sub["rotulo"])}</a></li>'
            for sub in subitens
        ]
        botao = (f'<button type="button" aria-expanded="false" '
                 f'aria-controls="submenu-{numero}">{texto(rotulo)}</button>')
        submenu = envolver(f'<ul id="submenu-{numero}" class="submenu">', links, "</ul>")
        itens.append(envolver(f"<li{classe}>", [botao, submenu], "</li>"))

    return "\n".join(itens)


# Notícias e documentos

def montar_card_noticia(noticia):
    """
    Cria um card de notícia, com data, título e resumo, 
    para ser usado na página inicial e na página de notícias.
    """
    artigo = envolver("<article>", [
        f'<time datetime="{atributo(noticia["data"])}">{texto(data_por_extenso(noticia["data"]))}</time>',
        f'<h3><a href="{atributo(noticia["link"])}">{texto(noticia["titulo"])}</a></h3>',
        f'<p>{texto(noticia["resumo"])}</p>',
    ], "</article>")
    return envolver("<li>", [artigo], "</li>")


def montar_noticias(noticias):
    """Recebe uma lista de notícias e retorna uma lista de cards HTML."""
    cartoes = [montar_card_noticia(noticia) for noticia in noticias]
    return envolver('<ul class="cartoes">', cartoes, "</ul>")


# extensão: ícone em site/assets/icones/
tipos_de_arquivo = {
    "pdf": "filetype-pdf",
    "doc": "filetype-doc",
    "docx": "filetype-docx",
    "odt": "file-earmark-text",
    "xls": "filetype-xls",
    "xlsx": "filetype-xlsx",
    "csv": "filetype-csv",
    "ods": "file-earmark-spreadsheet",
    "ppt": "filetype-ppt",
    "pptx": "filetype-pptx",
    "odp": "file-earmark-slides",
    "png": "filetype-png",
    "jpg": "filetype-jpg",
    "jpeg": "filetype-jpg",
    "svg": "filetype-svg",
    "zip": "file-earmark-zip",
}


def icone_arquivo(endereco):
    """Ícone (Bootstrap Icons) que indica o tipo do arquivo, pela extensão,
    ou que se trata de um link para uma página externa."""
    partes = urlsplit(endereco)
    extensao = Path(partes.path).suffix[1:].lower()
    padrao = "link-45deg" if partes.scheme in ("http", "https") else "file-earmark"
    tipo_icone = tipos_de_arquivo.get(extensao, padrao)
    svg = (root / "site/assets/icones" / f"{tipo_icone}.svg").read_text(encoding="utf-8")
    return f'<span class="icone-arquivo" aria-hidden="true">{svg.strip()}</span>'


def montar_documentos():
    """Recebe a lista de documentos e retorna blocos expansíveis HTML."""
    blocos = []
    for documento in conteudo["documentos"]:
        itens = [f'<p>{documento["descricao"]}</p>']
        for arquivo in documento["arquivos"]:
            itens.append(
                f'<p><a class="arquivo" href="{atributo(arquivo["endereco"])}">'
                f'{icone_arquivo(arquivo["endereco"])}{texto(arquivo["nome"])}</a></p>'
            )
        if not documento["arquivos"]:
            itens.append('<p class="selo">Arquivo em breve</p>')

        blocos.append(bloco_expansivel(texto(documento["titulo"]), itens,
                                       identificador=atributo(documento["id"])))
    return "\n".join(blocos)


# Pessoas
def iniciais(nome):
    """
    Retorna as iniciais do primeiro e do último nome.
    Por exemplo, "Antônio Abelém" vira "AA".
    """
    ignoradas = {"da", "das", "de", "do", "dos", "e", "jr.", "júnior",
                 "filho", "filha", "neto", "neta"}
    partes = [
        parte for parte in nome.split("(")[0].split()  # ignora "(in memoriam)"
        if parte and parte.casefold() not in ignoradas
    ]
    if not partes:
        return "?"
    return partes[0][0].upper() + (partes[-1][0].upper() if len(partes) > 1 else "")


def montar_pessoa(nome, detalhe="", lattes=""):
    """
    Coloca foto (ou iniciais, se não houver foto) ao lado do nome.
    Se houver endereço do Currículo Lattes, o nome vira um link.
    """
    foto = conteudo["fotos"].get(nome)
    if foto and not (root / "site" / foto).is_file():
        print(f"Aviso: foto não encontrada para {nome}: site/{foto}")
        foto = None

    if foto:
        imagem = (f'<img class="foto" src="{atributo(foto)}" alt="" '
                  f'width="72" height="72" loading="lazy">')
    else:
        imagem = f'<span class="foto" aria-hidden="true">{iniciais(nome)}</span>'

    extra = f"<small>{texto(detalhe)}</small>" if detalhe else ""
    rotulo = texto(nome)
    if lattes:
        rotulo = f'<a href="{atributo(lattes)}" title="Currículo Lattes">{rotulo}</a>'
    return f'<li class="pessoa">{imagem}<span><strong>{rotulo}</strong>{extra}</span></li>'


def montar_pessoas(pessoas):
    """Recebe uma lista de tuplas (nome, detalhe) ou (nome, detalhe, lattes)."""
    linhas = [montar_pessoa(*pessoa) for pessoa in pessoas]
    return envolver('<ul class="pessoas">', linhas, "</ul>")


def montar_equipe(gestao, aviso_sem_comite=False):
    """Monta um bloco com a Coordenação e o Comitê Gestor de uma gestão."""
    coordenacao = montar_pessoas([(gestao["coordenacao"], gestao.get("instituicao", ""),
                                   gestao.get("lattes", ""))])
    bloco = ['<h3 class="funcao">Coordenação</h3>', coordenacao]

    if gestao["comite"]:
        comite = montar_pessoas([(membro["nome"], membro.get("instituicao", ""),
                                  membro.get("lattes", ""))
                                 for membro in gestao["comite"]])
    elif aviso_sem_comite:
        comite = "<p>A composição será publicada em breve.</p>"
    else:
        return bloco

    return bloco + ['<h3 class="funcao">Comitê Gestor</h3>', comite]


def montar_gestao_atual():
    """Monta um bloco com a Coordenação e o Comitê Gestor da gestão atual."""
    titulo = f'<h2>Gestão {texto(conteudo["gestao_atual"]["periodo"])}</h2>'
    return "\n".join([titulo] + montar_equipe(conteudo["gestao_atual"],
                                              aviso_sem_comite=True))


def montar_gestoes_anteriores():
    """Monta blocos expansíveis com as gestões anteriores."""
    blocos = [
        bloco_expansivel(texto(gestao["periodo"]), montar_equipe(gestao),
                         aberto=(posicao == 0))  # só a mais recente começa aberta
        for posicao, gestao in enumerate(conteudo["gestoes_anteriores"])
    ]
    return "\n".join(blocos)


def montar_homenagens():
    """Monta uma lista de anos com as pessoas homenageadas em cada ano."""
    anos = []
    for edicao in conteudo["homenageados"]:
        pessoas = [(pessoa["nome"], pessoa["detalhe"], pessoa.get("lattes", ""))
                   for pessoa in edicao["pessoas"]]
        anos.append(envolver(
            "<li>",
            [f'<h3>{texto(edicao["ano"])}</h3>', montar_pessoas(pessoas)],
            "</li>",
        ))
    return envolver('<ol class="linha-do-tempo" reversed>', anos, "</ol>")


# Geração das páginas

def ler_pagina(caminho):
    """Separa o comentário inicial (título e descrição) do conteúdo da página."""
    try:
        conteudo_pagina = caminho.read_text(encoding="utf-8")
    except OSError as erro:
        sys.exit(f"Erro ao ler {caminho}: {erro}")

    if "-->" not in conteudo_pagina:
        sys.exit(f"Erro em {caminho}: comentário de cabeçalho não foi fechado com -->.")

    cabecalho, corpo = conteudo_pagina.split("-->", 1)
    dados = {}
    for linha in cabecalho.replace("<!--", "").strip().splitlines():
        linha = linha.strip()
        if not linha:
            continue
        if ":" not in linha:
            sys.exit(f"Erro em {caminho}: linha inválida no cabeçalho: {linha!r}")
        chave, valor = linha.split(":", 1)
        dados[chave.strip()] = valor.strip()

    for campo in ("titulo", "descricao"):
        if campo not in dados or not dados[campo]:
            sys.exit(f"Erro em {caminho}: o cabeçalho precisa informar '{campo}'.")
    return dados, corpo.strip()


def main():
    try:
        modelo = Template((root / "src/modelo.html").read_text(encoding="utf-8"))
    except FileNotFoundError:
        sys.exit(f"Erro: modelo não encontrado: {root / 'src/modelo.html'}")
    except OSError as erro:
        sys.exit(f"Erro ao ler o modelo: {erro}")

    # Marcadores que podem ser usados em qualquer página de src/paginas/
    blocos = {
        "ultimas_noticias": montar_noticias(conteudo["noticias"][:3]),
        "todas_noticias": montar_noticias(conteudo["noticias"]),
        "documentos": montar_documentos(),
        "gestao_atual": montar_gestao_atual(),
        "gestoes_anteriores": montar_gestoes_anteriores(),
        "homenageados": montar_homenagens(),
    }

    pasta_paginas = root / "src/paginas"
    origens = sorted(pasta_paginas.glob("*.html"))
    if not origens:
        sys.exit(f"Erro: nenhuma página encontrada em {pasta_paginas}.")

    pasta_site = root / "site"
    pasta_site.mkdir(parents=True, exist_ok=True)
    nomes_originais = {origem.name for origem in origens}

    for destino in pasta_site.glob("*.html"):
        if destino.name not in nomes_originais:
            destino.unlink()

    for origem in origens:
        dados, corpo = ler_pagina(origem)
        try:
            html = modelo.substitute(
                titulo=texto(dados["titulo"]),
                descricao=texto(dados["descricao"]),
                menu=indent(montar_menu(origem.name), " " * 10),
                conteudo=indent(Template(corpo).substitute(blocos), " " * 4),
            )
        except KeyError as erro:
            sys.exit(f"Erro em {origem}: marcador desconhecido ou não disponível: {erro}")
        except ValueError as erro:
            sys.exit(f"Erro em {origem}: marcador inválido no conteúdo: {erro}")

        (pasta_site / origem.name).write_text(html, encoding="utf-8")

    print("Site gerado em", root / "site")


if __name__ == "__main__":
    main()
