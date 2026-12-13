#!/usr/bin/env python3
"""
Gera o livro em PDF "Zenna — Guia da Clínica" a partir dos Markdown de docs/.

Uso:
    pip install weasyprint markdown-it-py mdit-py-plugins beautifulsoup4 segno
    python3 pdf/build.py            # gera pdf/Zenna-Guia-da-Clinica.pdf

A estrutura do livro (capítulos, ordem das páginas e textos de abertura)
fica na constante LIVRO, logo abaixo. Os textos extras (apresentação,
checklist e glossário) ficam em pdf/conteudo/.
"""
from __future__ import annotations

import html
import re
import sys
import unicodedata
from datetime import date
from pathlib import Path

import segno
from bs4 import BeautifulSoup, NavigableString, Tag
from markdown_it import MarkdownIt
from mdit_py_plugins.container import container_plugin

RAIZ = Path(__file__).resolve().parent.parent
DOCS = RAIZ / "docs"
PUBLIC = DOCS / "public"
PDF_DIR = Path(__file__).resolve().parent
CONTEUDO = PDF_DIR / "conteudo"
SAIDA = PDF_DIR / "Zenna-Guia-da-Clinica.pdf"
SITE = "https://docs.zenna.app.br"

MESES = ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho",
         "agosto", "setembro", "outubro", "novembro", "dezembro"]

# --------------------------------------------------------------------------
# Estrutura do livro
# --------------------------------------------------------------------------
LIVRO = [
    {
        "titulo": "Primeiros passos",
        "intro": "Antes de mexer na clínica, todo mundo precisa dominar o básico: criar a conta, "
                 "entrar com segurança, entender o menu e saber qual é o seu papel. Este capítulo "
                 "também explica a ideia central do Zenna — os ambientes de trabalho — e como "
                 "aceitar o convite para entrar na equipe.",
        "publico": "Todos os membros da equipe.",
        "paginas": [
            "primeiros-passos/index", "primeiros-passos/criar-conta",
            "primeiros-passos/entrar-e-sair", "primeiros-passos/recuperar-senha",
            "primeiros-passos/conhecendo-o-zenna", "primeiros-passos/qual-e-o-meu-papel",
            "primeiros-passos/trocar-de-workspace", "primeiros-passos/aceitar-convite",
        ],
    },
    {
        "titulo": "A clínica e os papéis",
        "intro": "Na clínica, pacientes, agenda e finanças pertencem à equipe, e cada pessoa vê o que o "
                 "seu papel permite. Aqui você encontra a visão geral da clínica e a trilha de cada "
                 "papel: o que aparece no menu, o que pode e o que não pode, e a rotina recomendada.",
        "publico": "Todos — leia pelo menos a visão geral e a trilha do seu papel.",
        "paginas": [
            "clinica/index", "clinica/papeis/proprietario", "clinica/papeis/administrador",
            "clinica/papeis/secretaria", "clinica/papeis/psicologo",
            "clinica/papeis/quem-atende", "clinica/papeis/responsavel-tecnico",
        ],
    },
    {
        "titulo": "Montar a clínica",
        "intro": "Este é o capítulo da primeira semana. Ele percorre, na ordem recomendada, tudo o que "
                 "precisa estar pronto antes do primeiro atendimento: criar a clínica, completar os "
                 "dados, convidar a equipe, cadastrar profissionais, salas e horários, e ajustar as "
                 "configurações de agenda.",
        "publico": "Proprietário e administrador. Psicólogos: seções de perfil e horários.",
        "paginas": [
            "clinica/criar-clinica", "clinica/dados-da-clinica", "clinica/membros-e-convites",
            "clinica/profissionais", "clinica/salas-e-unidades",
            "configuracoes/tipos-de-sessao", "configuracoes/regras-de-agendamento",
            "configuracoes/perfil", "configuracoes/dados-bancarios",
        ],
    },
    {
        "titulo": "Pacientes e prontuário",
        "intro": "O paciente é o centro de tudo no Zenna. Este capítulo ensina a cadastrar pacientes "
                 "(já com o contrato de cobrança), vincular responsáveis, encontrar e editar fichas, "
                 "ativar lembretes e — na clínica — controlar quais profissionais atendem cada "
                 "paciente e quem pode ler o prontuário.",
        "publico": "Todos. A secretaria cadastra; os psicólogos cuidam do prontuário.",
        "paginas": [
            "pacientes/index", "pacientes/cadastrar", "pacientes/responsaveis",
            "pacientes/buscar-e-filtrar", "pacientes/editar-e-desativar",
            "pacientes/lembretes-de-sessao", "clinica/vinculo-e-prontuario",
        ],
    },
    {
        "titulo": "Agenda",
        "intro": "A agenda organiza as sessões de toda a equipe, com profissional e sala, e impede "
                 "conflitos de horário. Você vai aprender a agendar consultas avulsas e recorrentes, "
                 "remarcar, cancelar, concluir sessões, acompanhar confirmações de presença e usar "
                 "a lista de espera para aproveitar horários liberados.",
        "publico": "Todos. Secretaria e psicólogos usam este capítulo diariamente.",
        "paginas": [
            "agenda/index", "clinica/agenda-da-clinica", "agenda/nova-consulta",
            "agenda/recorrencia", "agenda/editar-remarcar-apagar", "agenda/concluir-sessao",
            "agenda/confirmacao-de-presenca", "clinica/lista-de-espera",
        ],
    },
    {
        "titulo": "Contratos",
        "intro": "O contrato define quanto e como cada paciente paga. O Zenna oferece quatro formas de "
                 "cobrança — por sessão, mensalidade, avaliação fixa e sessões pré-pagas — além de "
                 "uma política de faltas configurável. Entender bem os contratos evita surpresas na "
                 "hora de cobrar.",
        "publico": "Administração, secretaria e psicólogos.",
        "paginas": [
            "contratos/index", "contratos/por-sessao", "contratos/mensalidade",
            "contratos/avaliacao-fixa", "contratos/sessoes-pre-pagas",
            "contratos/politica-de-faltas", "contratos/editar-e-encerrar",
        ],
    },
    {
        "titulo": "Finanças e repasses",
        "intro": "Do débito ao dinheiro na conta: este capítulo mostra como gerar cobranças, receber "
                 "com PIX, registrar pagamentos e controlar o fluxo de caixa. Na parte da clínica, "
                 "explica quem recebe cada cobrança, os relatórios financeiros e o cálculo mensal "
                 "dos repasses aos profissionais.",
        "publico": "Proprietário, administrador e secretaria. Psicólogos: extrato de repasses.",
        "paginas": [
            "financas/index", "financas/nova-cobranca", "financas/registrar-pagamento",
            "financas/pix", "financas/enviar-e-baixar", "financas/fluxo-de-caixa",
            "clinica/recebedor-e-pix", "clinica/relatorios", "clinica/repasses",
        ],
    },
    {
        "titulo": "Documentos clínicos",
        "intro": "Laudos, relatórios, atestados e declarações ficam guardados na ficha do paciente. "
                 "Aqui você aprende a enviar arquivos, criar documentos a partir dos modelos do CFP, "
                 "usar o editor e contar com o assistente de IA — sempre com a sua aprovação.",
        "publico": "Psicólogos e quem administra e também atende.",
        "paginas": [
            "documentos/index", "documentos/enviar-arquivo", "documentos/criar-documento",
            "documentos/editor", "documentos/assistente-ia", "documentos/modelos",
        ],
    },
    {
        "titulo": "Indicadores e assinatura",
        "intro": "Como acompanhar a saúde da clínica pelo painel de indicadores e como funcionam o "
                 "plano, a cobrança da assinatura e os créditos de IA compartilhados pela equipe.",
        "publico": "Proprietário e administrador.",
        "paginas": [
            "dashboard/index", "clinica/painel", "assinatura/index", "clinica/plano-e-creditos",
            "assinatura/mudar-de-plano", "assinatura/creditos-extras",
        ],
    },
    {
        "titulo": "Segurança, privacidade e encerramento",
        "intro": "A clínica lida com dados sensíveis de saúde. Este capítulo reúne a trilha de "
                 "auditoria, as ferramentas da LGPD (pedidos de titulares, exportação e "
                 "anonimização) e os procedimentos para desligar um profissional ou encerrar a "
                 "clínica sem perder nenhum dado.",
        "publico": "Proprietário, administrador e responsável técnico.",
        "paginas": [
            "auditoria/index", "privacidade/index", "privacidade/pedidos-de-titulares",
            "privacidade/exportar-dados", "privacidade/anonimizar-paciente",
            "clinica/desligamento", "clinica/encerrar-clinica",
        ],
    },
]

TITULO_BOX = {"tip": "Dica", "info": "Informação", "warning": "Atenção",
              "danger": "Cuidado", "details": "Saiba mais", "video": "Vídeo"}

# Termos do índice remissivo: (termo exibido, expressão regular)
TERMOS_INDICE = [
    ("Administrador", r"administrador(es|a)?"),
    ("Agenda da clínica", r"agenda da clínica"),
    ("Anonimização", r"anonimiza(ção|r|do)"),
    ("Assinatura", r"assinatura"),
    ("Assistente de IA", r"assistente de IA"),
    ("Atestado", r"atestados?"),
    ("Auditoria", r"auditoria"),
    ("Ausências", r"ausências?"),
    ("Avaliação Fixa", r"avaliação fixa|pacote ou avaliação"),
    ("Cancelamento de sessão", r"cancela(mento|r)( (da|de uma|a) sessão)?"),
    ("Chave PIX", r"chave PIX"),
    ("CNPJ", r"CNPJ"),
    ("Cobrança", r"cobranças?"),
    ("Confirmação de presença", r"confirma(ção|r) (de |a )?presença"),
    ("Consultório pessoal", r"consultório pessoal"),
    ("Contrato", r"contratos?"),
    ("Convite", r"convites?"),
    ("Créditos de IA", r"créditos( de IA| extras)?"),
    ("Dados bancários", r"dados bancários"),
    ("Dashboard", r"dashboard"),
    ("Desligamento", r"desliga(mento|r)"),
    ("Documentos", r"documentos?"),
    ("E-mail de contato", r"e-mail de contato"),
    ("Encaixe", r"encaixes?|agendar mesmo assim"),
    ("Encerrar a clínica", r"encerra(r|mento d)a clínica"),
    ("Evolução", r"evolução"),
    ("Exportar dados", r"exporta(r|ção)"),
    ("Falta", r"faltas?"),
    ("Fechamentos", r"fechamentos?"),
    ("Fechar o mês", r"fecha(r|mento d)o mês"),
    ("Fluxo de caixa", r"fluxo de caixa"),
    ("Fuso horário", r"fuso( horário)?"),
    ("Horário de funcionamento", r"horário de funcionamento"),
    ("Inadimplência", r"inadimplên(cia|te)"),
    ("Laudo", r"laudos?"),
    ("Lembretes por e-mail", r"lembretes?"),
    ("LGPD", r"LGPD"),
    ("Lista de espera", r"lista de espera"),
    ("Membros", r"membros?"),
    ("Mensalidade", r"mensalidades?"),
    ("Modelos de documento", r"modelos?( de documento)?"),
    ("Painel de indicadores", r"painel|indicadores"),
    ("Papel", r"pap(el|éis)"),
    ("Pedidos de titulares", r"pedidos? (de titulares|LGPD)"),
    ("PIX", r"PIX"),
    ("Plano Clínica", r"plano (pago )?Clínica"),
    ("Plano gratuito", r"plano gratuito|plano Free"),
    ("Política de faltas", r"política de faltas"),
    ("Por Sessão (contrato)", r"por sessão"),
    ("Pré-pago", r"pré-pag(o|as)"),
    ("Prontuário", r"prontuários?"),
    ("Prontuário liberado", r"liber(ar|ação d)o prontuário|prontuário liberado"),
    ("Proprietário", r"proprietári(o|a|os)"),
    ("Psicólogo", r"psicólog(o|a|os)"),
    ("Recebedor", r"recebedor|quem recebe"),
    ("Recorrência", r"recorr(ência|entes?)"),
    ("Regras de agendamento", r"regras? de agendamento"),
    ("Relatórios financeiros", r"relatórios?( financeiros?)?"),
    ("Remarcar sessão", r"remarca(r|da)"),
    ("Repasses", r"repasses?"),
    ("Responsável financeiro", r"responsável financeiro"),
    ("Responsável legal", r"responsável legal"),
    ("Responsável técnico", r"responsáveis? técnicos?"),
    ("Salas", r"salas?"),
    ("Secretaria", r"secretári(a|as)|secretaria"),
    ("Senha", r"senhas?"),
    ("Sessões recorrentes", r"séries?|sessões recorrentes"),
    ("Status da sessão", r"status"),
    ("Suspender membro", r"suspen(der|so|são)"),
    ("Também atende pacientes", r"também atend(e|o)"),
    ("Tipos de sessão", r"tipos? de (sessão|atendimento)"),
    ("Transferir paciente", r"transferi(r|do|da)( o)? paciente"),
    ("Transferir propriedade", r"transferi(r|ra) (a )?propriedade"),
    ("Unidades", r"unidades?"),
    ("Vínculo", r"víncul(o|ar|os)"),
    ("Workspace", r"workspace|ambiente de trabalho|seletor"),
]

# --------------------------------------------------------------------------
# Utilidades
# --------------------------------------------------------------------------

def slug_vitepress(texto: str) -> str:
    """Reproduz o slug de âncoras do VitePress (para resolver links #ancora)."""
    s = unicodedata.normalize("NFKD", texto)
    s = re.sub(r"[̀-ͯ]", "", s)
    s = re.sub(r"[\u0000-\u001f]", "", s)
    s = re.sub(r"[\s~`!@#$%^&*()\-_+=\[\]{}|\\;:\"'“”‘’<>,.?/]+", "-", s)
    s = re.sub(r"-{2,}", "-", s).strip("-")
    return s.lower()


def id_pagina(caminho: str) -> str:
    return "p-" + re.sub(r"[^a-z0-9]+", "-", caminho.lower()).strip("-")


def normaliza_link(href: str) -> tuple[str, str]:
    """'/clinica/repasses#x' -> ('clinica/repasses', 'x'); '/agenda/' -> ('agenda/index', '')."""
    caminho, _, ancora = href.partition("#")
    caminho = caminho.strip("/")
    if caminho.endswith(".md"):
        caminho = caminho[:-3]
    if caminho == "" or caminho.endswith("/") or (DOCS / caminho).is_dir():
        caminho = (caminho.rstrip("/") + "/index").lstrip("/")
    return caminho, ancora


def imagem_otimizada(origem: Path, largura: int = 1500) -> Path:
    """Reduz as capturas de tela (2560 px) para ~250 dpi no papel: PDF bem menor."""
    from PIL import Image
    destino = PDF_DIR / "build" / origem.relative_to(PUBLIC)
    if destino.exists() and destino.stat().st_mtime >= origem.stat().st_mtime:
        return destino
    destino.parent.mkdir(parents=True, exist_ok=True)
    im = Image.open(origem)
    if im.width > largura:
        im = im.resize((largura, round(im.height * largura / im.width)), Image.LANCZOS)
    # 256 cores bastam para capturas de interface e reduzem muito o PDF
    im = im.convert("RGB").quantize(256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
    im.save(destino, optimize=True)
    return destino


def qr_data_uri(url: str) -> str:
    return segno.make(url, error="m").svg_data_uri(scale=4, border=0, dark="#2c3e35")


def url_site(caminho: str) -> str:
    if caminho.endswith("/index"):
        caminho = caminho[: -len("index")]
    elif caminho == "index":
        caminho = ""
    return f"{SITE}/{caminho}"


# --------------------------------------------------------------------------
# Markdown -> HTML
# --------------------------------------------------------------------------

def _render_container(nome):
    def render(self, tokens, idx, options, env):
        tok = tokens[idx]
        if tok.nesting == 1:
            info = tok.info.strip()
            titulo = info[len(nome):].strip() or TITULO_BOX[nome]
            padrao = " padrao" if titulo == TITULO_BOX[nome] else ""
            return (f'<aside class="box box-{nome}{padrao}"><p class="box-titulo">'
                    f'{html.escape(titulo)}</p>\n')
        return "</aside>\n"
    return render


def cria_markdown() -> MarkdownIt:
    md = MarkdownIt("commonmark", {"html": True, "typographer": False}).enable("table")
    for nome in TITULO_BOX:
        md.use(container_plugin, name=nome, render=_render_container(nome))
    return md


MD = cria_markdown()


def le_markdown(arquivo: Path) -> str:
    texto = arquivo.read_text(encoding="utf-8")
    if texto.startswith("---"):
        texto = texto.split("---", 2)[2]
    # Emojis coloridos atrapalham a fonte dos números no PDF: usamos símbolos tipográficos
    texto = texto.replace("\ufe0f", "")
    texto = texto.replace("✅", '<span class="ok">✓</span>').replace("⛔", '<span class="nao">✗</span>')
    return texto


class Livro:
    def __init__(self):
        self.paginas_no_livro: set[str] = set()
        for cap in LIVRO:
            self.paginas_no_livro.update(cap["paginas"])
        self.ancoras: dict[str, set[str]] = {}  # caminho -> slugs disponíveis
        self.figuras: list[tuple[str, str, str]] = []  # (id, numero, legenda)
        self.tabelas: list[tuple[str, str, str]] = []
        self.links_quebrados: list[str] = []

    # ---- passo 1: HTML de cada página ---------------------------------
    def pagina_html(self, caminho: str) -> BeautifulSoup:
        arquivo = DOCS / f"{caminho}.md"
        return BeautifulSoup(MD.render(le_markdown(arquivo)), "html.parser")

    def extra_html(self, nome: str) -> BeautifulSoup:
        return BeautifulSoup(MD.render(le_markdown(CONTEUDO / f"{nome}.md")), "html.parser")

    # ---- passo 2: transformar o HTML ----------------------------------
    def prepara_secao(self, soup: BeautifulSoup, pid: str, caminho: str | None,
                      num_cap: str | None, contador: dict, num_secao: str | None):
        """Ajusta títulos, figuras, tabelas, vídeos e links de uma página."""
        h1 = soup.find("h1")
        titulo = h1.get_text(" ", strip=True) if h1 else ""
        if h1:
            h1.decompose()

        # Títulos: h2 -> h3 (numerado), h3 -> h4, h4 -> h5
        slugs = set()
        n_sub = 0
        for h in soup.find_all(["h2", "h3", "h4"]):
            texto = h.get_text(" ", strip=True)
            slug = slug_vitepress(texto)
            slugs.add(slug)
            nivel = int(h.name[1])
            h.name = f"h{nivel + 1}"
            h["id"] = f"{pid}--{slug}"
            if nivel == 2 and num_secao:
                n_sub += 1
                limpo = re.sub(r"^\d+\.\s+", "", texto)
                h.clear()
                num = soup.new_tag("span", attrs={"class": "num"})
                num.string = f"{num_secao}.{n_sub}"
                h.append(num)
                h.append(NavigableString(" " + limpo))
                h["data-titulo"] = limpo
        if caminho:
            self.ancoras[caminho] = slugs

        # Vídeos -> caixa com QR Code
        for v in soup.find_all("video"):
            url = url_site(caminho) if caminho else SITE
            caixa = BeautifulSoup(
                f'<aside class="box box-video"><div class="video-qr">'
                f'<img src="{qr_data_uri(url)}" alt="QR Code"></div>'
                f'<div class="video-txt"><p class="box-titulo">Vídeo passo a passo</p>'
                f'<p>Esta tarefa tem um vídeo curto na Central de Ajuda on-line. '
                f'Aponte a câmera do celular para o QR Code ou acesse:</p>'
                f'<p class="video-url"><a href="{url}">{url.replace("https://", "")}</a></p>'
                f'</div></aside>', "html.parser")
            alvo = v.parent if v.parent and v.parent.name == "p" and len(v.parent.contents) == 1 else v
            alvo.replace_with(caixa)

        # Imagens soltas num parágrafo -> figura numerada
        for img in list(soup.find_all("img")):
            if img.find_parent("aside", class_="box-video"):
                continue
            src = img.get("src", "")
            if src.startswith("/"):
                img["src"] = imagem_otimizada(PUBLIC / src.lstrip("/")).as_uri()
            fig = img.find_parent("figure")
            if fig is None:
                fig = soup.new_tag("figure")
                pai = img.parent
                if pai.name == "p" and len([c for c in pai.contents if str(c).strip()]) == 1:
                    pai.replace_with(fig)
                else:
                    img.replace_with(fig)
                img.attrs.pop("style", None)
                fig.append(img)
                cap = soup.new_tag("figcaption")
                cap.string = img.get("alt", "")
                fig.append(cap)
            fig.attrs.pop("style", None)
            cap = fig.find("figcaption")
            if cap is None:
                cap = soup.new_tag("figcaption")
                cap.string = img.get("alt", "")
                fig.append(cap)
            if num_cap:
                contador["fig"] += 1
                numero = f"{num_cap}.{contador['fig']}"
                fid = f"fig-{numero.replace('.', '-')}"
                fig["id"] = fid
                legenda = cap.get_text(" ", strip=True)
                cap.clear()
                rot = soup.new_tag("span", attrs={"class": "rotulo"})
                rot.string = f"Figura {numero}"
                cap.append(rot)
                cap.append(NavigableString(" — " + legenda))
                self.figuras.append((fid, numero, legenda))

        # Blocos lado a lado (div com várias figuras)
        for div in soup.find_all("div"):
            if div.get("style", "").startswith("display:flex"):
                div.attrs = {"class": "fig-row"}

        # Tabelas numeradas, com legenda = título da seção onde estão
        for tab in soup.find_all("table"):
            if tab.find_parent("aside"):
                tab["class"] = "tab-box"
                continue
            if not num_cap:
                continue
            contador["tab"] += 1
            numero = f"{num_cap}.{contador['tab']}"
            tid = f"tab-{numero.replace('.', '-')}"
            ant = tab.find_previous(["h3", "h4"])
            if ant is not None:
                legenda = ant.get("data-titulo") or ant.get_text(" ", strip=True)
            else:
                legenda = titulo
            # legenda como parágrafo antes da tabela (fica presa a ela na quebra de página)
            cap = soup.new_tag("p", attrs={"id": tid, "class": "tab-legenda"})
            rot = soup.new_tag("span", attrs={"class": "rotulo"})
            rot.string = f"Tabela {numero}"
            cap.append(rot)
            cap.append(NavigableString(" — " + legenda))
            tab.insert_before(cap)
            self.tabelas.append((tid, numero, legenda))
            # tabelas largas (4+ colunas) ficam com fonte menor
            prim = tab.find("tr")
            if prim and len(prim.find_all(["th", "td"])) >= 4:
                tab["class"] = "larga"

        # Marcadores especiais
        for s in soup.find_all("span", class_="papel"):
            s["class"] = "papel"
        return titulo

    def resolve_links(self, soup: BeautifulSoup, caminho_atual: str | None):
        for a in soup.find_all("a"):
            href = a.get("href", "")
            if href.startswith(("http://", "https://", "mailto:", "data:")) or href.startswith("#x"):
                if href.startswith("http"):
                    a["class"] = "externo"
                continue
            if href.startswith("#"):
                caminho, ancora = caminho_atual or "", href[1:]
            else:
                caminho, ancora = normaliza_link(href)
            if caminho not in self.paginas_no_livro:
                # Página fora do livro (ex.: trilha do consultório pessoal): texto simples
                span = Tag(name="span", attrs={"class": "fora"})
                span.extend(list(a.contents))
                a.replace_with(span)
                continue
            pid = id_pagina(caminho)
            destino = pid
            if ancora:
                slugs = self.ancoras.get(caminho, set())
                candidatos = [ancora, ancora.lstrip("_")]
                achou = next((c for c in candidatos if c in slugs), None)
                if achou:
                    destino = f"{pid}--{achou}"
                else:
                    self.links_quebrados.append(f"{caminho_atual} -> {href}")
            a["href"] = f"#{destino}"
            a["class"] = "xref"


# --------------------------------------------------------------------------
# Índice remissivo
# --------------------------------------------------------------------------

def _texto_marcavel(no: NavigableString) -> bool:
    for pai in no.parents:
        if pai.name == "section":
            return True
        if pai.name in ("a", "h1", "h2", "h3", "h4", "h5", "figcaption", "caption", "code", "span"):
            return False
    return True


def marca_indice(secoes: list[tuple[str, str, Tag]]):
    """secoes: (id, titulo, tag <section>). Devolve {termo: [(id_ancora, principal)]}."""
    entradas: dict[str, list[tuple[str, bool]]] = {}
    for termo, padrao in TERMOS_INDICE:
        rx = re.compile(rf"(?<![\wÀ-ÿ])({padrao})(?![\wÀ-ÿ])", re.IGNORECASE)
        candidatos = []
        for ordem, (sid, titulo, sec) in enumerate(secoes):
            no_titulo = bool(rx.search(titulo))
            corpo = sec.get_text(" ")
            n = len(rx.findall(corpo))
            if n == 0 and not no_titulo:
                continue
            candidatos.append((n + (100 if no_titulo else 0), ordem, sid, sec, no_titulo))
        escolhidos = sorted(candidatos, key=lambda c: -c[0])[:7]
        escolhidos.sort(key=lambda c: c[1])
        lista = []
        for k, (_, _, sid, sec, no_titulo) in enumerate(escolhidos):
            if no_titulo:
                lista.append((sid, True))
                continue
            aid = f"ix-{abs(hash(termo)) % 10**8}-{k}"
            marcado = False
            for no in sec.find_all(string=rx):
                if not isinstance(no, NavigableString) or not _texto_marcavel(no):
                    continue
                m = rx.search(no)
                antes, meio, depois = no[: m.start()], m.group(0), no[m.end():]
                span = Tag(name="span", attrs={"id": aid, "class": "ix"})
                span.string = meio
                no.replace_with(NavigableString(antes), span, NavigableString(depois))
                marcado = True
                break
            if marcado:
                lista.append((aid, False))
        if lista:
            entradas[termo] = lista
    return entradas


# --------------------------------------------------------------------------
# Montagem
# --------------------------------------------------------------------------

def monta(paginas_indice: dict[str, int] | None = None) -> tuple[str, dict]:
    livro = Livro()
    hoje = date.today()
    edicao = f"{MESES[hoje.month - 1]} de {hoje.year}"

    corpo = BeautifulSoup("", "html.parser")
    secoes_indice: list[tuple[str, str, Tag]] = []
    capitulos_html = []

    # 1ª passada: gera as seções e registra as âncoras de todas as páginas
    estrutura = []
    for ci, cap in enumerate(LIVRO, start=1):
        contador = {"fig": 0, "tab": 0}
        secs = []
        for si, caminho in enumerate(cap["paginas"], start=1):
            soup = livro.pagina_html(caminho)
            pid = id_pagina(caminho)
            titulo = livro.prepara_secao(soup, pid, caminho, str(ci), contador, f"{ci}.{si}")
            secs.append((caminho, pid, titulo, soup))
        estrutura.append((ci, cap, secs))

    # 2ª passada: resolve links e monta o HTML
    for ci, cap, secs in estrutura:
        cid = f"cap-{ci}"
        itens = "".join(
            f'<li><a class="toc" href="#{pid}"><span class="num">{ci}.{si}</span> '
            f'{html.escape(t)}</a></li>'
            for si, (_, pid, t, _) in enumerate(secs, start=1))
        abertura = f'''
<section class="capitulo" id="{cid}">
  <div class="abertura">
    <p class="cap-rotulo">Capítulo {ci}</p>
    <h1 class="cap-titulo" data-num="{ci}">{html.escape(cap["titulo"])}</h1>
    <div class="cap-filete"></div>
    <p class="cap-intro">{html.escape(cap["intro"])}</p>
    <p class="cap-publico"><strong>Quem deve ler:</strong> {html.escape(cap["publico"])}</p>
    <div class="neste-capitulo">
      <p class="nc-titulo">Neste capítulo</p>
      <ol>{itens}</ol>
    </div>
  </div>
</section>'''
        partes = [abertura]
        for si, (caminho, pid, titulo, soup) in enumerate(secs, start=1):
            livro.resolve_links(soup, caminho)
            sec = BeautifulSoup(
                f'<section class="secao" id="{pid}"><h2 data-titulo="{html.escape(titulo)}">'
                f'<span class="num">{ci}.{si}</span> {html.escape(titulo)}</h2></section>',
                "html.parser")
            st = sec.find("section")
            for filho in list(soup.contents):
                st.append(filho)
            secoes_indice.append((pid, titulo, st))
            partes.append(sec)
        capitulos_html.append(partes)

    # Extras: apresentação (sem numeração), apêndices
    def extra(nome, sid, rotulo=None):
        soup = livro.extra_html(nome)
        titulo = livro.prepara_secao(soup, sid, None, None, {"fig": 0, "tab": 0}, None)
        livro.resolve_links(soup, None)
        rot = f'<p class="cap-rotulo">{rotulo}</p>' if rotulo else ""
        sec = BeautifulSoup(
            f'<section class="extra" id="{sid}">{rot}<h1 class="extra-titulo">'
            f'{html.escape(titulo)}</h1></section>', "html.parser")
        st = sec.find("section")
        for filho in list(soup.contents):
            st.append(filho)
        return sec, titulo

    apresentacao, _ = extra("apresentacao", "apresentacao")
    checklist, _ = extra("checklist", "apendice-a", "Apêndice A")
    glossario, _ = extra("glossario", "apendice-b", "Apêndice B")
    for dl in glossario.find_all("p"):
        if dl.find("strong") and dl.contents and dl.contents[0].name == "strong":
            dl["class"] = "verbete"

    # Índice remissivo (marca termos no corpo)
    entradas = marca_indice(secoes_indice)

    # ---------- Sumário ----------
    toc = ['<section class="sumario front" id="sumario"><h1 class="extra-titulo">Sumário</h1><ul class="toc-lista">']
    toc.append('<li class="toc-extra"><a class="toc" href="#apresentacao">Apresentação</a></li>')
    for ci, cap, secs in estrutura:
        toc.append(f'<li class="toc-cap"><a class="toc" href="#cap-{ci}"><span class="num">{ci}</span> '
                   f'{html.escape(cap["titulo"])}</a><ul>')
        for si, (_, pid, t, _) in enumerate(secs, start=1):
            toc.append(f'<li><a class="toc" href="#{pid}"><span class="num">{ci}.{si}</span> {html.escape(t)}</a></li>')
        toc.append("</ul></li>")
    toc.append('<li class="toc-extra toc-sep"><a class="toc" href="#apendice-a">Apêndice A — Checklist de abertura da clínica</a></li>')
    toc.append('<li class="toc-extra"><a class="toc" href="#apendice-b">Apêndice B — Glossário</a></li>')
    toc.append('<li class="toc-extra"><a class="toc" href="#indice-remissivo">Índice remissivo</a></li>')
    toc.append("</ul></section>")

    lista_fig = ['<section class="listas front" id="lista-figuras"><h1 class="extra-titulo">Lista de figuras</h1><ul class="toc-lista lista-itens">']
    for fid, numero, legenda in livro.figuras:
        lista_fig.append(f'<li><a class="toc" href="#{fid}"><span class="num-larga">Figura {numero}</span> {html.escape(legenda)}</a></li>')
    lista_fig.append("</ul></section>")

    lista_tab = ['<section class="listas front" id="lista-tabelas"><h1 class="extra-titulo">Lista de tabelas</h1><ul class="toc-lista lista-itens">']
    for tid, numero, legenda in livro.tabelas:
        lista_tab.append(f'<li><a class="toc" href="#{tid}"><span class="num-larga">Tabela {numero}</span> {html.escape(legenda)}</a></li>')
    lista_tab.append("</ul></section>")

    # ---------- Índice remissivo ----------
    idx = ['<section class="indice" id="indice-remissivo"><h1 class="extra-titulo">Índice remissivo</h1>'
           '<p class="indice-nota">Os números indicam as páginas. Em <strong>negrito</strong>, a página '
           'onde o assunto é tratado como tema principal.</p><div class="indice-colunas">']
    letra_atual = ""
    for termo in sorted(entradas, key=lambda t: unicodedata.normalize("NFKD", t).lower()):
        letra = unicodedata.normalize("NFKD", termo)[0].upper()
        if letra != letra_atual:
            idx.append(f'<p class="indice-letra">{letra}</p>')
            letra_atual = letra
        refs = []
        vistos = set()
        for aid, principal in entradas[termo]:
            if paginas_indice is not None:
                pg = paginas_indice.get(aid)
                if pg is None or pg in vistos:
                    continue
                vistos.add(pg)
                txt = f"<strong>{pg}</strong>" if principal else str(pg)
                refs.append(f'<a href="#{aid}">{txt}</a>')
            else:
                cls = "ix-ref principal" if principal else "ix-ref"
                refs.append(f'<a class="{cls}" href="#{aid}"></a>')
        idx.append(f'<p class="indice-item">{html.escape(termo)}, {", ".join(refs)}</p>')
    idx.append("</div></section>")

    # ---------- Capa e folha de rosto ----------
    capa = f'''
<section class="capa">
  <div class="capa-topo">
    <div class="capa-logo">Z</div>
    <p class="capa-marca">Zenna · Gestão Clínica</p>
  </div>
  <div class="capa-meio">
    <p class="capa-sobre">Manual do usuário</p>
    <h1 class="capa-titulo">Guia da Clínica</h1>
    <div class="capa-filete"></div>
    <p class="capa-sub">Tudo o que a sua equipe precisa saber para abrir, organizar e operar uma clínica no Zenna — passo a passo, com imagens das telas.</p>
  </div>
  <div class="capa-base">
    <p>Proprietário · Administrador · Secretaria · Psicólogo · Responsável técnico</p>
    <p class="capa-edicao">Edição de {edicao}</p>
  </div>
</section>'''

    rosto = f'''
<section class="rosto front">
  <p class="rosto-marca">Zenna — Gestão Clínica</p>
  <h1 class="rosto-titulo">Guia da Clínica</h1>
  <p class="rosto-sub">Manual didático de uso para proprietários, administradores,<br>secretárias, psicólogos e responsáveis técnicos</p>
  <div class="rosto-meio"></div>
  <div class="rosto-ficha">
    <p><strong>Edição:</strong> {edicao}</p>
    <p><strong>Versão on-line, sempre atualizada:</strong> {SITE.replace("https://", "")}</p>
    <p>Este livro foi gerado a partir da Central de Ajuda do Zenna. As telas reproduzidas
    usam dados fictícios de demonstração. Funcionalidades e telas podem mudar com a
    evolução do produto; em caso de diferença, vale a versão on-line.</p>
  </div>
</section>'''

    partes_html = [capa, rosto, "".join(toc), "".join(lista_fig), "".join(lista_tab), str(apresentacao)]
    for partes in capitulos_html:
        partes_html.extend(str(p) for p in partes)
    partes_html.extend([str(checklist), str(glossario), "".join(idx)])

    css = (PDF_DIR / "livro.css").read_text(encoding="utf-8").replace(
        "url(fonts/", f"url({(PDF_DIR / 'fonts').as_uri()}/")
    doc = f'''<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8">
<title>Zenna — Guia da Clínica</title>
<meta name="author" content="Zenna">
<meta name="description" content="Manual de uso do Zenna para clínicas">
<meta name="generator" content="pdf/build.py">
<style>{css}</style></head>
<body>{"".join(partes_html)}</body></html>'''
    return doc, {"links_quebrados": livro.links_quebrados, "figuras": len(livro.figuras),
                 "tabelas": len(livro.tabelas), "indice": entradas}


def main():
    from weasyprint import HTML

    saida = Path(sys.argv[1]) if len(sys.argv) > 1 else SAIDA

    # Passada 1: descobre em que página cai cada âncora do índice remissivo
    doc, info = monta()
    for l in info["links_quebrados"]:
        print("aviso: âncora não encontrada:", l)
    print(f"{info['figuras']} figuras, {info['tabelas']} tabelas, {len(info['indice'])} termos no índice")
    print("renderizando (passada 1)…")
    render = HTML(string=doc, base_url=str(DOCS)).render()
    paginas = {}
    for n, pg in enumerate(render.pages, start=1):
        for ancora in pg.anchors:
            paginas.setdefault(ancora, n)

    # Passada 2: índice com números de página já sem repetições
    doc, _ = monta(paginas)
    (PDF_DIR / "build").mkdir(exist_ok=True)
    (PDF_DIR / "build" / "livro.html").write_text(doc, encoding="utf-8")
    print("renderizando (passada 2)…")
    final = HTML(string=doc, base_url=str(DOCS)).render()
    final.write_pdf(saida)
    compacta_imagens(saida)
    print(f"ok: {saida} ({len(final.pages)} páginas, {saida.stat().st_size / 1e6:.1f} MB)")


def compacta_imagens(arquivo: Path):
    """O WeasyPrint embute as imagens como RGB; regrava como indexadas (256 cores)."""
    try:
        import pikepdf
    except ImportError:
        print("aviso: instale pikepdf para um PDF menor")
        return
    import zlib
    from PIL import Image
    pdf = pikepdf.open(arquivo, allow_overwriting_input=True)
    for obj in pdf.objects:
        if not (isinstance(obj, pikepdf.Stream) and obj.get("/Subtype") == "/Image"):
            continue
        if obj.get("/ColorSpace") != "/DeviceRGB" or obj.get("/BitsPerComponent") != 8 or "/SMask" in obj:
            continue
        try:
            im = pikepdf.PdfImage(obj).as_pil_image().convert("RGB")
        except Exception:
            continue
        q = im.quantize(256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
        paleta = bytes(q.getpalette()[: 3 * 256]).ljust(768, b"\0")
        dados = zlib.compress(q.tobytes(), 9)
        if len(dados) >= len(obj.read_raw_bytes()):
            continue
        obj.write(dados, filter=pikepdf.Name.FlateDecode)
        obj.ColorSpace = pikepdf.Array([pikepdf.Name.Indexed, pikepdf.Name.DeviceRGB, 255,
                                        pikepdf.String(paleta)])
        if "/DecodeParms" in obj:
            del obj["/DecodeParms"]
    pdf.save(arquivo, compress_streams=True, object_stream_mode=pikepdf.ObjectStreamMode.generate)


if __name__ == "__main__":
    main()
