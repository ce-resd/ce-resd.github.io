#!/usr/bin/env python3
"""Monta as páginas do site: junta o conteúdo de src/ e grava o HTML em site/.

Uso:  python3 gerar.py        (só precisa do Python 3.7+, sem bibliotecas extras)

    src/modelo.html     cabeçalho e rodapé comuns a todas as páginas
    src/paginas/*.html  o conteúdo próprio de cada página
    src/conteudo.py     menu, notícias, documentos, pessoas e fotos

Nas páginas, marcadores como $documentos são substituídos por blocos de HTML
montados pelas funções abaixo (a lista completa está em main).
"""
import sys
from datetime import date
from pathlib import Path
from string import Template
from textwrap import indent

RAIZ = Path(__file__).parent
sys.path.insert(0, str(RAIZ / "src"))  # permite importar src/conteudo.py

from conteudo import (  # noqa: E402
    DOCUMENTOS,
    FOTOS,
    GESTAO_ATUAL,
    GESTOES_ANTERIORES,
    HOMENAGEADOS,
    MENU,
    NOTICIAS,
)

MESES = ("janeiro fevereiro março abril maio junho julho agosto "
         "setembro outubro novembro dezembro").split()


# ---------------------------------------------------------------- Auxiliares

def data_por_extenso(texto_iso):
    """Converte "2026-05-26" em "26 de maio de 2026"."""
    dia = date.fromisoformat(texto_iso)
    return f"{dia.day} de {MESES[dia.month - 1]} de {dia.year}"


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


# ---------------------------------------------------------------------- Menu

def montar_menu(pagina_atual):
    itens = []
    for numero, (link, rotulo, subitens) in enumerate(MENU):
        paginas_do_item = [link] + [sub_link for sub_link, _ in subitens]
        classe = ' class="ativo"' if pagina_atual in paginas_do_item else ""

        if not subitens:
            atual = marca_pagina_atual(link, pagina_atual)
            itens.append(f'<li{classe}><a href="{link}"{atual}>{rotulo}</a></li>')
            continue

        links = [
            f'<li><a href="{sub_link}"{marca_pagina_atual(sub_link, pagina_atual)}>'
            f'{sub_rotulo}</a></li>'
            for sub_link, sub_rotulo in subitens
        ]
        botao = (f'<button type="button" aria-expanded="false" '
                 f'aria-controls="submenu-{numero}">{rotulo}</button>')
        submenu = envolver(f'<ul id="submenu-{numero}" class="submenu">', links, "</ul>")
        itens.append(envolver(f"<li{classe}>", [botao, submenu], "</li>"))

    return "\n".join(itens)


# ------------------------------------------------------ Notícias e documentos

def montar_cartao_noticia(noticia):
    artigo = envolver("<article>", [
        f'<time datetime="{noticia["data"]}">{data_por_extenso(noticia["data"])}</time>',
        f'<h3><a href="{noticia["link"]}">{noticia["titulo"]}</a></h3>',
        f'<p>{noticia["resumo"]}</p>',
    ], "</article>")
    return envolver("<li>", [artigo], "</li>")


def montar_noticias(noticias):
    cartoes = [montar_cartao_noticia(noticia) for noticia in noticias]
    return envolver('<ul class="cartoes">', cartoes, "</ul>")


def montar_documentos():
    blocos = []
    for documento in DOCUMENTOS:
        itens = [f'<p>{documento["descricao"]}</p>']
        for nome, endereco in documento["arquivos"]:
            itens.append(f'<p><a href="{endereco}">{nome}</a></p>')
        if not documento["arquivos"]:
            itens.append('<p class="selo">Arquivo em breve</p>')

        blocos.append(bloco_expansivel(documento["titulo"], itens,
                                       identificador=documento["id"]))
    return "\n".join(blocos)


# ------------------------------------------------------------------- Pessoas

def iniciais(nome):
    """Primeira letra do primeiro e do último nome: "Antônio Abelém" vira "AA"."""
    # Ignora "de", "da" (minúsculas) e "Jr."
    partes = [parte for parte in nome.split() if parte[0].isupper() and parte != "Jr."]
    return partes[0][0] + partes[-1][0]


def montar_pessoa(nome, detalhe=""):
    """Foto (ou iniciais, se não houver foto) ao lado do nome."""
    foto = FOTOS.get(nome)
    if foto and not (RAIZ / "site" / foto).is_file():
        print(f"Aviso: foto não encontrada para {nome}: site/{foto}")
        foto = None

    if foto:
        imagem = f'<img class="foto" src="{foto}" alt="" width="72" height="72" loading="lazy">'
    else:
        imagem = f'<span class="foto" aria-hidden="true">{iniciais(nome)}</span>'

    extra = f"<small>{detalhe}</small>" if detalhe else ""
    return f'<li class="pessoa">{imagem}<span><strong>{nome}</strong>{extra}</span></li>'


def montar_pessoas(pessoas):
    """Recebe uma lista de pares (nome, detalhe)."""
    linhas = [montar_pessoa(nome, detalhe) for nome, detalhe in pessoas]
    return envolver('<ul class="pessoas">', linhas, "</ul>")


def montar_equipe(gestao):
    """Uma gestão, separando quem coordena dos membros do comitê gestor."""
    coordenacao = montar_pessoas([(gestao["coordenacao"], gestao.get("instituicao", ""))])

    if gestao["comite"]:
        comite = montar_pessoas([(nome, "") for nome in gestao["comite"]])
    else:
        comite = "<p>A composição será publicada em breve.</p>"

    return [
        '<h3 class="funcao">Coordenação</h3>',
        coordenacao,
        '<h3 class="funcao">Comitê gestor</h3>',
        comite,
    ]


def montar_gestao_atual():
    titulo = f'<h2>Gestão {GESTAO_ATUAL["periodo"]}</h2>'
    return "\n".join([titulo] + montar_equipe(GESTAO_ATUAL))


def montar_gestoes_anteriores():
    blocos = [
        bloco_expansivel(gestao["periodo"], montar_equipe(gestao),
                         aberto=(posicao == 0))  # só a mais recente começa aberta
        for posicao, gestao in enumerate(GESTOES_ANTERIORES)
    ]
    return "\n".join(blocos)


def montar_homenagens():
    anos = [
        envolver("<li>", [f'<h3>{edicao["ano"]}</h3>', montar_pessoas(edicao["pessoas"])], "</li>")
        for edicao in HOMENAGEADOS
    ]
    return envolver('<ol class="linha-do-tempo" reversed>', anos, "</ol>")


# ------------------------------------------------------- Geração das páginas

def ler_pagina(caminho):
    """Separa o comentário inicial (título e descrição) do conteúdo da página."""
    cabecalho, corpo = caminho.read_text(encoding="utf-8").split("-->", 1)
    dados = {}
    for linha in cabecalho.replace("<!--", "").strip().splitlines():
        chave, valor = linha.split(":", 1)
        dados[chave.strip()] = valor.strip()
    return dados, corpo.strip()


def main():
    modelo = Template((RAIZ / "src/modelo.html").read_text(encoding="utf-8"))

    # Marcadores que podem ser usados em qualquer página de src/paginas/
    blocos = {
        "ultimas_noticias": montar_noticias(NOTICIAS[:3]),
        "todas_noticias": montar_noticias(NOTICIAS),
        "documentos": montar_documentos(),
        "gestao_atual": montar_gestao_atual(),
        "gestoes_anteriores": montar_gestoes_anteriores(),
        "homenageados": montar_homenagens(),
    }

    for origem in sorted((RAIZ / "src/paginas").glob("*.html")):
        dados, corpo = ler_pagina(origem)
        html = modelo.substitute(
            titulo=dados["titulo"],
            descricao=dados["descricao"],
            menu=indent(montar_menu(origem.name), " " * 10),
            conteudo=indent(Template(corpo).substitute(blocos), " " * 4),
        )
        (RAIZ / "site" / origem.name).write_text(html, encoding="utf-8")

    print("Site gerado em", RAIZ / "site")


if __name__ == "__main__":
    main()
