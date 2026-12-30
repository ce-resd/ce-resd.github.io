"""Conteúdo que muda com frequência.

    MENU                 itens do menu principal
    NOTICIAS             notícias
    DOCUMENTOS           documentos e seus arquivos
    GESTAO_ATUAL         coordenação e comitê gestor de agora
    GESTOES_ANTERIORES   gestões passadas
    HOMENAGEADOS         Prêmio Destaque SBRC
    FOTOS                fotos das pessoas citadas acima

Depois de editar, rode:  python3 gerar.py
"""

# Menu principal: (arquivo, rótulo, subitens)
MENU = [
    ("index.html", "Início", []),
    ("noticias.html", "Notícias", []),
    ("eventos.html", "Eventos", [
        ("eventos.html", "Todos os eventos"),
        ("sbrc.html", "SBRC"),
    ]),
    ("documentos.html", "Documentos", [
        ("documentos.html#regimento", "Regimento"),
        ("documentos.html#atas", "Atas"),
        ("documentos.html#manual-sbrc", "Manual de Organização do SBRC"),
        ("documentos.html#identidade", "Identidade Visual"),
    ]),
    ("homenagens.html", "Homenagens", []),
    ("coordenacao.html", "Coordenação", []),
    ("contato.html", "Contato", []),
]

# Notícias: coloque a mais recente primeiro. A página inicial mostra as 3 primeiras.
NOTICIAS = [
    {
        "data": "2026-05-26",
        "titulo": "Prof. Edmundo Madeira recebe o Prêmio Destaque SBRC",
        "resumo": "A entrega ocorreu na cerimônia de abertura do SBRC 2026, na Praia do Forte (BA).",
        "link": "https://iconiot.ic.unicamp.br/2026/05/29/prof-edmundo-madeira-recebe-o-premio-destaque-sbrc/",
    },
    {
        "data": "2026-05-25",
        "titulo": "SBRC 2026 acontece na Praia do Forte (BA)",
        "resumo": "A 44ª edição, de 25 a 29 de maio, teve como tema "
                  "“Comunidade em Rede, Conexões que Iluminam o Futuro”.",
        "link": "https://sol.sbc.org.br/index.php/sbrc/index",
    },
]

# Documentos: para publicar um PDF, copie-o para site/arquivos/ e acrescente
# um item em "arquivos", por exemplo:
#     "arquivos": [("Regimento (PDF)", "arquivos/regimento.pdf")],
# Lista vazia mostra o aviso "Arquivo em breve". Use nomes sem espaços e acentos.
DOCUMENTOS = [
    {
        "id": "regimento",
        "titulo": "Regimento",
        "descricao": "Normas de funcionamento da comissão.",
        "arquivos": [],
    },
    {
        "id": "atas",
        "titulo": "Atas",
        "descricao": 'Registros das reuniões. Há atas de reuniões conjuntas no '
                     '<a href="http://www.larc.org.br/index.php/reunioes">site do LARC</a>.',
        "arquivos": [],
    },
    {
        "id": "manual-sbrc",
        "titulo": "Manual de Organização do SBRC",
        "descricao": "Orientações para as equipes organizadoras.",
        "arquivos": [],
    },
    {
        "id": "identidade",
        "titulo": "Identidade Visual",
        "descricao": "Logomarca e manual da marca.",
        "arquivos": [("Logomarca (PNG)", "assets/logo-completa.png")],
    },
]

# Gestão atual. Em "comite", escreva os nomes entre aspas, separados por vírgula.
# Lista vazia mostra o aviso "A composição será publicada em breve".
GESTAO_ATUAL = {
    "periodo": "2025–2027",
    "coordenacao": "Everton Cavalcante",
    "instituicao": "UFRN",  # opcional: aparece abaixo do nome
    "comite": [],
}

# Gestões anteriores, da mais recente para a mais antiga, no mesmo formato.
GESTOES_ANTERIORES = [
    {
        "periodo": "2023–2025",
        "coordenacao": "Rossana Maria de Castro Andrade",
        "comite": ["Carlos Alberto Kamienski", "Eduardo Coelho Cerqueira",
                   "Leandro Aparecido Villas", "Flávia Coimbra Delicato"],
    },
    {
        "periodo": "2021–2023",
        "coordenacao": "Miguel Elias Mitre Campista",
        "comite": ["Alberto Egon Schaeffer Filho", "Anelise Munaretto",
                   "Fábio Luciano Verdi", "Marcelo Gonçalves Rubinstein"],
    },
    {
        "periodo": "2019–2021",
        "coordenacao": "Alberto Egon Schaeffer Filho",
        "comite": ["Antônio Abelém", "Fabíola Greve",
                   "Luiz Fernando Bittencourt", "Rossana Andrade"],
    },
    {
        "periodo": "2017–2019",
        "coordenacao": "Fabíola Greve",
        "comite": ["Antônio Loureiro", "Marinho Barcellos",
                   "Edmundo Madeira", "Michele Nogueira"],
    },
]

# Prêmio Destaque SBRC, do ano mais recente para o mais antigo.
# Cada pessoa é um par: ("Nome", "Instituição ou observação"). Use "" se não houver.
HOMENAGEADOS = [
    {"ano": "2026", "pessoas": [("Edmundo Roberto Mauro Madeira", "Unicamp")]},
    {"ano": "2025", "pessoas": [("Elias Procópio Duarte Jr.", "UFPR")]},
    {"ano": "2024", "pessoas": [("Antônio Abelém", "UFPA")]},
    {"ano": "2023", "pessoas": [("Juergen Rochol", "in memoriam"),
                                ("Rossana Maria de Castro Andrade", "")]},
]

# Fotos: copie a imagem para site/fotos/ e acrescente uma linha entre as chaves:
#     "Nome exatamente como escrito acima": "fotos/nome-sobrenome.jpg",
# Se o nome aparece escrito de duas formas, faça uma linha para cada uma.
# Quem não tem foto aparece com as iniciais.
FOTOS = {
}
