#!/usr/bin/env python3
"""Gera os diagramas C4 nível 1 do workshop: o `.drawio` editável e o SVG exportado.

Cada diagrama é descrito uma única vez, como dados (elementos, posições e
relacionamentos), e o script grava:

- `exemplos/<nome>.drawio`: o arquivo que se abre em https://app.diagrams.net;
- `docs/assets/diagramas/<nome>.drawio`: cópia idêntica, publicada no site para
  o participante baixar na oficina;
- `docs/assets/images/<nome>.svg`: a imagem usada nas páginas.

O runtime dos agentes não tem o draw.io instalado, então o SVG é desenhado por
este script a partir dos mesmos dados do `.drawio`, com as mesmas cores,
posições e rótulos. Quem editar um diagrama no draw.io deve exportar o SVG de
novo pelo próprio draw.io (Arquivo > Exportar como > SVG) e atualizar a cópia
de download; o G6 confere a presença da imagem e a igualdade das cópias.

    python scripts/gerar_diagramas.py            # grava os três diagramas
    python scripts/gerar_diagramas.py --verificar  # só confere se os arquivos estão atualizados
"""

from __future__ import annotations

import argparse
import sys
import textwrap
from dataclasses import dataclass, field
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
EXEMPLOS = ROOT / "exemplos"
DOWNLOAD = ROOT / "docs" / "assets" / "diagramas"
IMAGENS = ROOT / "docs" / "assets" / "images"

FONTE = "Helvetica, Arial, sans-serif"
# Cores da biblioteca C4 do draw.io.
COR = {
    "pessoa": ("#083F75", "#06315C"),
    "sistema": ("#1061B0", "#0D5091"),
    "externo": ("#8C8496", "#736782"),
    "nota": ("#F5F5F5", "#BDBDBD"),
}
ROTULO_TIPO = {"pessoa": "[Pessoa]", "sistema": "[Sistema de software]", "externo": "[Sistema externo]"}
ESTILO = {
    "pessoa": (
        "html=1;fontSize=11;dashed=0;whiteSpace=wrap;fillColor=#083F75;strokeColor=#06315C;"
        "fontColor=#ffffff;shape=mxgraph.c4.person2;align=center;metaEdit=1;"
        "points=[[0.5,0,0],[1,0.5,0],[1,0.75,0],[0.75,1,0],[0.5,1,0],[0.25,1,0],[0,0.75,0],[0,0.5,0]];"
        "resizable=0;"
    ),
    "sistema": (
        "rounded=1;whiteSpace=wrap;html=1;labelBackgroundColor=none;fillColor=#1061B0;"
        "fontColor=#ffffff;align=center;arcSize=10;strokeColor=#0D5091;metaEdit=1;fontSize=11;"
    ),
    "externo": (
        "rounded=1;whiteSpace=wrap;html=1;labelBackgroundColor=none;fillColor=#8C8496;"
        "fontColor=#ffffff;align=center;arcSize=10;strokeColor=#736782;metaEdit=1;fontSize=11;"
    ),
    "nota": (
        "rounded=0;whiteSpace=wrap;html=1;fillColor=#F5F5F5;strokeColor=#BDBDBD;fontColor=#333333;"
        "align=left;verticalAlign=top;spacing=10;fontSize=11;"
    ),
    "texto": "text;html=1;strokeColor=none;fillColor=none;align=left;verticalAlign=top;whiteSpace=wrap;",
    "relacao": (
        "endArrow=blockThin;html=1;fontSize=10;fontColor=#404040;strokeWidth=1;endFill=1;"
        "strokeColor=#828282;endSize=14;startSize=14;rounded=0;labelBackgroundColor=#ffffff;"
    ),
}
LARGURA_ROTULO = 27
LARGURA_MINIMA_PASSO = 900  # px; evita que um passo com uma só caixa fique gigante  # caracteres por linha no rótulo das setas


@dataclass
class Elemento:
    id: str
    tipo: str  # pessoa, sistema, externo, nota
    nome: str
    descricao: str
    x: int
    y: int
    w: int = 0
    h: int = 0

    def __post_init__(self):
        if not self.w:
            self.w, self.h = (200, 180) if self.tipo == "pessoa" else (240, 120)

    @property
    def centro(self) -> tuple[float, float]:
        return self.x + self.w / 2, self.y + self.h / 2


@dataclass
class Relacao:
    origem: str
    destino: str
    rotulo: str
    # Pontos fixos de saída e de entrada, em fração da largura e da altura da
    # forma. Servem para separar duas setas entre o mesmo par de elementos.
    saida: tuple[float, float] | None = None
    entrada: tuple[float, float] | None = None

    def estilo(self) -> str:
        extra = ""
        if self.saida:
            extra += f"exitX={self.saida[0]};exitY={self.saida[1]};exitDx=0;exitDy=0;"
        if self.entrada:
            extra += f"entryX={self.entrada[0]};entryY={self.entrada[1]};entryDx=0;entryDy=0;"
        return ESTILO["relacao"] + extra


@dataclass
class Diagrama:
    nome: str
    pagina: str
    titulo: str
    subtitulo: str
    largura: int
    altura: int
    elementos: list[Elemento]
    relacoes: list[Relacao]
    legenda_y: int
    notas: list[Elemento] = field(default_factory=list)
    # Passo de uma construção gradual: ids dos elementos que entram neste
    # passo. Os demais aparecem esmaecidos. None desenha tudo normal.
    novos: set[str] | None = None
    # Passos só têm a imagem SVG, sem .drawio nem cópia para download.
    somente_svg: bool = False


def linhas(texto: str, largura: int) -> list[str]:
    return textwrap.wrap(texto, largura) or [""]


# ---------------------------------------------------------------- draw.io


def valor_html(e: Elemento) -> str:
    if e.tipo == "nota":
        return f"<b>{e.nome}</b><br>{e.descricao}"
    tamanho = 16 if e.tipo == "sistema" else 14
    return (
        f'<font style="font-size: {tamanho}px"><b>{e.nome}</b></font>'
        f"<div>{ROTULO_TIPO[e.tipo]}</div><br><div>{e.descricao}</div>"
    )


def celula(raiz: ET.Element, id_: str, valor: str, estilo: str, geo: tuple[int, int, int, int], **extra) -> None:
    c = ET.SubElement(raiz, "mxCell", id=id_, value=valor, style=estilo, parent="1", **extra)
    x, y, w, h = geo
    ET.SubElement(c, "mxGeometry", x=str(x), y=str(y), width=str(w), height=str(h), **{"as": "geometry"})


def legenda(d: Diagrama) -> list[Elemento]:
    y = d.legenda_y
    return [
        Elemento("leg-pessoa", "pessoa", "Pessoa", "Quem usa o sistema", 40, y, 120, 110),
        Elemento("leg-sistema", "sistema", "Sistema em escopo", "A solução descrita", 190, y + 20, 170, 80),
        Elemento("leg-externo", "externo", "Sistema externo", "Mantido por outra equipe ou empresa", 390, y + 20, 170, 80),
    ]


def gerar_drawio(d: Diagrama) -> str:
    mxfile = ET.Element("mxfile", host="app.diagrams.net", agent="scripts/gerar_diagramas.py", version="24.7.17")
    diagram = ET.SubElement(mxfile, "diagram", id=d.nome, name=d.pagina)
    modelo = ET.SubElement(
        diagram, "mxGraphModel", dx="1000", dy="800", grid="1", gridSize="10", guides="1", tooltips="1",
        connect="1", arrows="1", fold="1", page="1", pageScale="1", pageWidth=str(d.largura),
        pageHeight=str(d.altura), math="0", shadow="0",
    )
    raiz = ET.SubElement(modelo, "root")
    ET.SubElement(raiz, "mxCell", id="0")
    ET.SubElement(raiz, "mxCell", id="1", parent="0")

    celula(
        raiz, "titulo",
        f'<font style="font-size: 20px"><b>{d.titulo}</b></font><br><font style="font-size: 13px">{d.subtitulo}</font>',
        ESTILO["texto"], (40, 20, d.largura - 80, 60), vertex="1",
    )
    for e in d.elementos + d.notas:
        celula(raiz, e.id, valor_html(e), ESTILO[e.tipo], (e.x, e.y, e.w, e.h), vertex="1")
    for i, r in enumerate(d.relacoes, start=1):
        c = ET.SubElement(
            raiz, "mxCell", id=f"rel-{i}", value="<br>".join(linhas(r.rotulo, LARGURA_ROTULO)),
            style=r.estilo(), parent="1", source=r.origem, target=r.destino, edge="1",
        )
        ET.SubElement(c, "mxGeometry", relative="1", **{"as": "geometry"})

    celula(raiz, "leg-titulo", "<b>Legenda</b>", ESTILO["texto"], (40, d.legenda_y - 30, 200, 24), vertex="1")
    for e in legenda(d):
        estilo = ESTILO[e.tipo].replace("resizable=0;", "")
        valor = f"<b>{e.nome}</b><br>{e.descricao}"
        celula(raiz, e.id, valor, estilo, (e.x, e.y, e.w, e.h), vertex="1")
    celula(raiz, "leg-seta-a", "", "text;html=1;", (590, d.legenda_y + 55, 1, 1), vertex="1")
    celula(raiz, "leg-seta-b", "", "text;html=1;", (700, d.legenda_y + 55, 1, 1), vertex="1")
    seta = ET.SubElement(
        raiz, "mxCell", id="leg-relacao", value="verbo + o que<br>é feito ou trafega", style=ESTILO["relacao"],
        parent="1", source="leg-seta-a", target="leg-seta-b", edge="1",
    )
    ET.SubElement(seta, "mxGeometry", relative="1", **{"as": "geometry"})

    ET.indent(mxfile, space="  ")
    return ET.tostring(mxfile, encoding="unicode") + "\n"


# ---------------------------------------------------------------- SVG


def caixa_util(e: Elemento) -> tuple[float, float, float, float]:
    """Retângulo onde as setas encostam: na pessoa, o corpo, sem o espaço ao lado da cabeça."""
    if e.tipo != "pessoa":
        return e.x, e.y, e.w, e.h
    corpo_y = e.y + min(e.w, e.h) * 0.2 * 1.6
    return e.x, corpo_y, e.w, e.y + e.h - corpo_y


def ancora(e: Elemento) -> tuple[float, float]:
    x, y, w, h = caixa_util(e)
    return x + w / 2, y + h / 2


def recorte(e: Elemento, para: tuple[float, float]) -> tuple[float, float]:
    """Ponto em que a reta do centro de `e` até `para` cruza a borda de `e`."""
    _, _, w, h = caixa_util(e)
    cx, cy = ancora(e)
    dx, dy = para[0] - cx, para[1] - cy
    if dx == 0 and dy == 0:
        return cx, cy
    escalas = []
    if dx:
        escalas.append((w / 2) / abs(dx))
    if dy:
        escalas.append((h / 2) / abs(dy))
    t = min(escalas)
    return cx + dx * t, cy + dy * t


def ponto_fixo(e: Elemento, fracao: tuple[float, float]) -> tuple[float, float]:
    return e.x + e.w * fracao[0], e.y + e.h * fracao[1]


def texto_svg(svg: ET.Element, x: float, y: float, linhas_: list[tuple[str, int, bool]], cor: str, ancora="middle") -> None:
    """Escreve linhas (texto, tamanho, negrito) a partir de y, centradas em x."""
    t = ET.SubElement(svg, "text", x=f"{x:.1f}", y=f"{y:.1f}", fill=cor, **{"font-family": FONTE, "text-anchor": ancora})
    primeira = True
    for conteudo, tamanho, negrito in linhas_:
        attrs = {"x": f"{x:.1f}", "font-size": str(tamanho)}
        if not primeira:
            attrs["dy"] = f"{tamanho * 1.3:.1f}"
        if negrito:
            attrs["font-weight"] = "bold"
        ET.SubElement(t, "tspan", **attrs).text = conteudo or " "
        primeira = False


def altura_linhas(linhas_: list[tuple[str, int, bool]]) -> float:
    return sum(t * 1.3 for _, t, _ in linhas_[1:])


def forma_svg(svg: ET.Element, e: Elemento, nome: str, descricao: str, tipo_rotulo: str | None, tamanho_nome: int) -> None:
    fundo, borda = COR[e.tipo]
    cor_texto = "#333333" if e.tipo == "nota" else "#ffffff"
    if e.tipo == "pessoa":
        cabeca = min(e.w, e.h) * 0.2
        corpo_y = e.y + cabeca * 1.6
        ET.SubElement(svg, "rect", x=str(e.x), y=f"{corpo_y:.1f}", width=str(e.w), height=f"{e.y + e.h - corpo_y:.1f}",
                      rx="24", fill=fundo, stroke=borda)
        ET.SubElement(svg, "circle", cx=f"{e.x + e.w / 2:.1f}", cy=f"{e.y + cabeca:.1f}", r=f"{cabeca:.1f}",
                      fill=fundo, stroke=borda)
        area_y, area_h = corpo_y + cabeca * 0.4, e.y + e.h - corpo_y - cabeca * 0.4
    else:
        ET.SubElement(svg, "rect", x=str(e.x), y=str(e.y), width=str(e.w), height=str(e.h),
                      rx="0" if e.tipo == "nota" else "12", fill=fundo, stroke=borda)
        area_y, area_h = e.y, e.h

    if e.tipo == "nota":
        conteudo = [(nome, 12, True)] + [(l, 11, False) for par in descricao for l in linhas(par, int(e.w / 6.2))]
        texto_svg(svg, e.x + 12, e.y + 22, conteudo, cor_texto, ancora="start")
        return
    largura = max(10, int(e.w / (tamanho_nome * 0.5)))
    conteudo = [(l, tamanho_nome, True) for l in linhas(nome, largura)]
    if tipo_rotulo:
        conteudo.append((tipo_rotulo, 11, False))
    conteudo += [(l, 11, False) for l in linhas(descricao, int(e.w / 6.2))]
    inicio = area_y + area_h / 2 - altura_linhas(conteudo) / 2 + tamanho_nome * 0.35
    texto_svg(svg, e.x + e.w / 2, inicio, conteudo, cor_texto)


def seta_svg(svg: ET.Element, a: tuple[float, float], b: tuple[float, float], rotulo: str) -> None:
    ET.SubElement(svg, "line", x1=f"{a[0]:.1f}", y1=f"{a[1]:.1f}", x2=f"{b[0]:.1f}", y2=f"{b[1]:.1f}",
                  stroke="#828282", **{"stroke-width": "1.2", "marker-end": "url(#seta)"})
    if not rotulo:
        return
    partes = linhas(rotulo, LARGURA_ROTULO)
    mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
    largura = max(len(p) for p in partes) * 5.6 + 10
    altura = len(partes) * 13 + 6
    ET.SubElement(svg, "rect", x=f"{mx - largura / 2:.1f}", y=f"{my - altura / 2:.1f}", width=f"{largura:.1f}",
                  height=f"{altura:.1f}", fill="#ffffff")
    texto_svg(svg, mx, my - altura / 2 + 13, [(p, 10, False) for p in partes], "#404040")


def _sem_ponto(texto: str) -> str:
    return texto.strip().rstrip(".")


def descricao_svg(d: Diagrama) -> str:
    """Texto do <desc>: a figura inteira em palavras, para leitor de tela e busca."""
    por_id = {e.id: e for e in d.elementos}
    grupos = (
        ("Pessoas", "pessoa"),
        ("Sistema em escopo", "sistema"),
        ("Sistemas externos", "externo"),
    )
    partes = ["Diagrama de contexto do modelo C4 (nível 1)."]
    if d.novos is not None:
        novos = [e.nome for e in d.elementos if e.id in d.novos]
        antigos = [e.nome for e in d.elementos if e.id not in d.novos]
        partes.append(f"Entram neste passo, em cor plena: {', '.join(novos)}.")
        if antigos:
            partes.append(f"Aparecem esmaecidos, porque vieram de passos anteriores: {', '.join(antigos)}.")
    for rotulo, tipo in grupos:
        itens = [f"{e.nome} ({_sem_ponto(e.descricao)})" for e in d.elementos if e.tipo == tipo]
        if itens:
            partes.append(f"{rotulo}: {'; '.join(itens)}.")
    if d.relacoes:
        setas = [f"{por_id[r.origem].nome} {r.rotulo} {por_id[r.destino].nome}" for r in d.relacoes]
        partes.append(f"Relações: {'; '.join(setas)}.")
    for nota in d.notas:
        itens = [_sem_ponto(i) for i in nota.descricao.split("<br>")]
        partes.append(f"{_sem_ponto(nota.nome)}: {'; '.join(itens)}.")
    if d.novos is None:
        partes.append(
            "Legenda: pessoa em azul-escuro, sistema em escopo em azul, sistema externo em cinza; "
            "cada seta leva um verbo e o que é feito ou trafega."
        )
    return " ".join(partes)


def gerar_svg(d: Diagrama) -> str:
    x0, y0, largura, altura = 0, 0, d.largura, d.altura
    if d.novos is not None:
        # Passo de construção gradual: a imagem recorta só a área dos elementos
        # já presentes, para o desenho ocupar a largura da página.
        x0 = min(e.x for e in d.elementos) - 60
        y0 = min(e.y for e in d.elementos) - 100
        largura = max(e.x + e.w for e in d.elementos) + 60 - x0
        altura = max(e.y + e.h for e in d.elementos) + 50 - y0
        if largura < LARGURA_MINIMA_PASSO:
            x0 -= (LARGURA_MINIMA_PASSO - largura) / 2
            largura = LARGURA_MINIMA_PASSO
    svg = ET.Element("svg", xmlns="http://www.w3.org/2000/svg", width=f"{largura:.0f}", height=f"{altura:.0f}",
                     viewBox=f"{x0:.0f} {y0:.0f} {largura:.0f} {altura:.0f}", role="img")
    ET.SubElement(svg, "title").text = f"{d.titulo}. {d.subtitulo}"
    ET.SubElement(svg, "desc").text = descricao_svg(d)
    defs = ET.SubElement(svg, "defs")
    marcador = ET.SubElement(defs, "marker", id="seta", viewBox="0 0 10 10", refX="10", refY="5",
                             markerWidth="9", markerHeight="9", orient="auto-start-reverse")
    ET.SubElement(marcador, "path", d="M 0 0 L 10 5 L 0 10 z", fill="#828282")
    ET.SubElement(svg, "rect", width="100%", height="100%", fill="#ffffff")

    ET.SubElement(svg, "rect", x=f"{x0:.0f}", y=f"{y0:.0f}", width=f"{largura:.0f}", height=f"{altura:.0f}", fill="#ffffff")
    texto_svg(svg, x0 + 40, y0 + 44, [(d.titulo, 20, True), (d.subtitulo, 13, False)], "#222222", ancora="start")

    por_id = {e.id: e for e in d.elementos}
    esmaecido = ET.SubElement(svg, "g", opacity="0.35")
    destaque = ET.SubElement(svg, "g")

    def camada(*ids: str) -> ET.Element:
        if d.novos is None or any(i in d.novos for i in ids):
            return destaque
        return esmaecido

    for r in d.relacoes:
        origem, destino = por_id[r.origem], por_id[r.destino]
        inicio = ponto_fixo(origem, r.saida) if r.saida else recorte(origem, ancora(destino))
        fim = ponto_fixo(destino, r.entrada) if r.entrada else recorte(destino, ancora(origem))
        seta_svg(camada(r.origem, r.destino), inicio, fim, r.rotulo)
    for e in d.elementos:
        forma_svg(camada(e.id), e, e.nome, e.descricao, ROTULO_TIPO[e.tipo], 16 if e.tipo == "sistema" else 14)
    for nota in d.notas:
        forma_svg(svg, nota, nota.nome, nota.descricao.split("<br>"), None, 12)

    if d.novos is None:
        texto_svg(svg, 40, d.legenda_y - 12, [("Legenda", 13, True)], "#222222", ancora="start")
        for e in legenda(d):
            forma_svg(svg, e, e.nome, e.descricao, None, 12)
        seta_svg(svg, (590, d.legenda_y + 55), (700, d.legenda_y + 55), "")
        texto_svg(svg, 645, d.legenda_y + 80, [("verbo + o que", 10, False), ("é feito ou trafega", 10, False)], "#404040")

    ET.indent(svg, space="  ")
    return '<?xml version="1.0" encoding="UTF-8"?>\n' + ET.tostring(svg, encoding="unicode") + "\n"


# ---------------------------------------------------------------- diagramas


def ativacao_rede() -> Diagrama:
    """Segue o estudo de caso de docs/sessao-01-c4-e-requisitos/estudo-de-caso.md."""
    E = Elemento
    return Diagrama(
        nome="ativacao-rede-contexto",
        pagina="Contexto",
        titulo="Sistema de Ativação de Rede: diagrama de contexto (C4 nível 1)",
        subtitulo="Operadora Horizonte, ativação de banda larga",
        largura=1560, altura=1100,
        elementos=[
            E("noc", "pessoa", "Analista do NOC",
              "Trata as ativações que falharam na rede.", 420, 100),
            E("gestor", "pessoa", "Gestor de ativação", "Acompanha o prazo de ativação de cada pedido.", 800, 100),
            E("tecnico", "pessoa", "Técnico de campo", "Instala o modem na casa do cliente.", 1220, 100),
            E("sistema", "sistema", "Sistema de Ativação de Rede",
              "Recebe os pedidos vendidos, configura a rede e libera o serviço do cliente.", 640, 440, 260, 130),
            E("pedidos", "externo", "Gestão de Pedidos",
              "Registra os pedidos vendidos. Mantido por outra equipe.", 120, 445),
            E("despacho", "externo", "Despacho de Campo",
              "Agenda e acompanha as visitas técnicas. Mantido por outra equipe.", 1200, 445),
            E("inventario", "externo", "Inventário de Rede",
              "Cadastro de portas, equipamentos e endereços IP. Outra equipe.", 120, 800),
            E("gerencia", "externo", "Gerência de Rede",
              "Configura OLTs e modens. Software do fornecedor dos equipamentos.", 470, 800),
            E("autenticacao", "externo", "Autenticação de Assinantes",
              "Valida o acesso do modem à internet. Outra equipe.", 820, 800),
            E("faturamento", "externo", "Faturamento",
              "Gera a conta mensal do cliente. Outra equipe.", 1200, 800),
        ],
        relacoes=[
            Relacao("pedidos", "sistema", "envia os pedidos vendidos para", (1, 0.3), (0, 0.3)),
            Relacao("sistema", "pedidos", "devolve a situação da ativação para", (0, 0.7), (1, 0.7)),
            Relacao("noc", "sistema", "trata as ativações com falha em"),
            Relacao("gestor", "sistema", "acompanha os prazos em"),
            Relacao("tecnico", "despacho", "recebe a ordem e confirma a instalação em"),
            Relacao("sistema", "despacho", "pede a visita e recebe a confirmação da instalação em"),
            Relacao("sistema", "inventario", "reserva a porta da OLT e o endereço IP em"),
            Relacao("sistema", "gerencia", "envia a configuração da porta e do modem para"),
            Relacao("sistema", "autenticacao", "cadastra as credenciais do assinante em"),
            Relacao("sistema", "faturamento", "informa o serviço ativo para iniciar a cobrança em"),
        ],
        legenda_y=960,
    )


def reclamacoes_exercicio_1() -> Diagrama:
    """Resposta do exercício 1 de docs/sessao-01-c4-e-requisitos/exercicios.md."""
    E = Elemento
    return Diagrama(
        nome="reclamacoes-exercicio-1",
        pagina="Contexto",
        titulo="Sistema de Coordenação de Reclamações: diagrama de contexto (C4 nível 1)",
        subtitulo="Versão reduzida do exercício 1",
        largura=1180, altura=740,
        elementos=[
            E("consumidor", "pessoa", "Consumidor", "Cliente da operadora que reclama no portal.", 40, 100),
            E("analista", "pessoa", "Analista de atendimento", "Trata os casos e redige as respostas.", 820, 100),
            E("portal", "externo", "Portal Reclame Aqui", "Portal público de reclamações. Outra empresa.", 20, 420),
            E("sistema", "sistema", "Sistema de Coordenação de Reclamações",
              "Recebe as reclamações, distribui os casos e publica as respostas.", 450, 415, 260, 130),
            E("crm", "externo", "CRM", "Cadastro de clientes. Outra equipe.", 870, 420),
        ],
        relacoes=[
            Relacao("consumidor", "portal", "publica a reclamação em"),
            Relacao("portal", "sistema", "envia as reclamações para", (1, 0.3), (0, 0.3)),
            Relacao("sistema", "portal", "publica as respostas em", (0, 0.7), (1, 0.7)),
            Relacao("analista", "sistema", "trata os casos em"),
            Relacao("sistema", "crm", "consulta o cliente em"),
        ],
        legenda_y=600,
    )


def contratacao_banda_larga() -> Diagrama:
    """Resposta do exercício 2 de docs/sessao-01-c4-e-requisitos/exercicios.md."""
    E = Elemento
    return Diagrama(
        nome="contratacao-banda-larga-contexto",
        pagina="Contexto",
        titulo="Sistema de Contratação de Banda Larga: diagrama de contexto (C4 nível 1)",
        subtitulo="Operadora Horizonte, exercício 2 do workshop",
        largura=1720, altura=1120,
        elementos=[
            E("cliente", "pessoa", "Cliente", "Contrata a banda larga pela loja on-line.", 300, 90),
            E("vendedor", "pessoa", "Vendedor da loja", "Registra a contratação de quem vai à loja física.", 760, 90),
            E("backoffice", "pessoa", "Analista de backoffice",
              "Revisa as propostas que o crédito não aprovou sozinho.", 1220, 90),
            E("sistema", "sistema", "Sistema de Contratação de Banda Larga",
              "Consulta cobertura e crédito, formaliza o contrato e gera o pedido.", 700, 440, 320, 130),
            E("inventario", "externo", "Inventário de Rede",
              "Informa se há cobertura e porta livre no endereço. Outra equipe.", 120, 445),
            E("crm", "externo", "CRM", "Cadastro de clientes da operadora. Outra equipe.", 1360, 445),
            E("credito", "externo", "Birô de crédito", "Empresa contratada que devolve a pontuação de crédito.", 40, 820),
            E("pagamentos", "externo", "Gateway de pagamentos", "Empresa contratada que valida o cartão.", 370, 820),
            E("assinatura", "externo", "Assinatura eletrônica", "Empresa contratada que colhe a assinatura do contrato.", 700, 820),
            E("despacho", "externo", "Despacho de Campo", "Oferece os horários de instalação. Outra equipe.", 1030, 820),
            E("pedidos", "externo", "Gestão de Pedidos", "Recebe o pedido vendido para ativação. Outra equipe.", 1360, 820),
        ],
        relacoes=[
            Relacao("cliente", "sistema", "contrata a banda larga em"),
            Relacao("vendedor", "sistema", "registra as contratações da loja em"),
            Relacao("backoffice", "sistema", "aprova ou recusa as propostas pendentes em"),
            Relacao("sistema", "inventario", "consulta a cobertura do endereço em"),
            Relacao("sistema", "crm", "cadastra o cliente em"),
            Relacao("sistema", "credito", "consulta a pontuação de crédito em"),
            Relacao("sistema", "pagamentos", "valida o cartão do cliente em"),
            Relacao("sistema", "assinatura", "envia o contrato para assinatura em"),
            Relacao("sistema", "despacho", "reserva o horário de instalação em"),
            Relacao("sistema", "pedidos", "envia o pedido vendido para"),
        ],
        legenda_y=980,
    )


def reclame_aqui() -> Diagrama:
    """Segue as tabelas de docs/sessao-01-c4-e-requisitos/exemplo-arquitetural.md."""
    E = Elemento
    return Diagrama(
        nome="reclame-aqui-contexto",
        pagina="Contexto",
        titulo="Sistema de Coordenação de Reclamações: diagrama de contexto (C4 nível 1)",
        subtitulo="Tratamento de reclamações do Reclame Aqui numa operadora de telecomunicações",
        largura=1520, altura=1060,
        elementos=[
            E("consumidor", "pessoa", "Consumidor",
              "Cliente da operadora que publica a reclamação no portal, replica a resposta e avalia o atendimento.", 40, 360),
            E("analista", "pessoa", "Analista de atendimento",
              "Analista da operadora dedicado ao canal, que trata cada caso e redige a resposta pública.", 870, 100),
            E("gestor", "pessoa", "Gestor do canal", "Acompanha prazos, volume de casos e avaliações recebidas.", 1240, 100),
            E("sistema", "sistema", "Sistema de Coordenação de Reclamações",
              "Recebe as reclamações publicadas, distribui os casos, controla prazos e publica as respostas.",
              840, 385, 260, 130),
            E("portal", "externo", "Portal Reclame Aqui",
              "Portal público onde consumidores publicam reclamações e empresas respondem.", 420, 390),
            E("crm", "externo", "CRM",
              "Cadastro de clientes e protocolos de atendimento da operadora, mantido por outra equipe.", 560, 730),
            E("tratativa", "externo", "Sistemas de tratativa",
              "Sistemas das áreas que resolvem o caso, como cobrança e instalação.", 900, 730),
            E("mensagens", "externo", "Plataforma de mensagens",
              "Serviço contratado para contatar o consumidor por aplicativo de mensagens.", 1240, 730),
        ],
        relacoes=[
            Relacao("consumidor", "portal", "publica a reclamação, replica e avalia o atendimento em"),
            Relacao("portal", "sistema", "envia as reclamações publicadas e as réplicas para", (1, 0.3), (0, 0.3)),
            Relacao("sistema", "portal", "publica as respostas da empresa em", (0, 0.7), (1, 0.7)),
            Relacao("analista", "sistema", "trata os casos e redige as respostas em"),
            Relacao("gestor", "sistema", "acompanha prazos e avaliações em"),
            Relacao("sistema", "crm", "consulta o cliente e registra o protocolo em"),
            Relacao("sistema", "tratativa", "consulta a situação do caso e abre a tratativa em"),
            Relacao("sistema", "mensagens", "envia contato ao consumidor por"),
        ],
        legenda_y=920,
    )


# Construção gradual: cada passo acrescenta elementos ao anterior, nas mesmas
# posições do diagrama completo. Os elementos dos passos anteriores aparecem
# esmaecidos.
PASSOS_RECLAME_AQUI = (
    ("O sistema em escopo", {"sistema"}),
    ("Quem usa o sistema", {"analista", "gestor"}),
    ("De onde vêm as reclamações", {"portal", "consumidor"}),
    ("Sistemas internos de outras equipes", {"crm", "tratativa"}),
    ("Contato direto com o consumidor", {"mensagens"}),
)

PASSOS_ATIVACAO = (
    ("O sistema em escopo", {"sistema"}),
    ("De onde vem o pedido", {"pedidos"}),
    ("Quem usa o sistema", {"noc", "gestor"}),
    ("Recursos de rede", {"inventario", "gerencia", "autenticacao"}),
    ("Visita técnica", {"despacho", "tecnico"}),
    ("Início da cobrança", {"faturamento"}),
)


def passo(fabrica, passos, prefixo: str, n: int) -> Diagrama:
    completo = fabrica()
    visiveis = set().union(*(ids for _, ids in passos[:n]))
    titulo, novos = passos[n - 1]
    completo.subtitulo = f"{completo.titulo.split(':')[0]}, construção gradual do diagrama de contexto"
    completo.nome = f"{prefixo}-passo-{n}"
    completo.titulo = f"Passo {n} de {len(passos)}: {titulo.lower()}"
    completo.elementos = [e for e in completo.elementos if e.id in visiveis]
    completo.relacoes = [r for r in completo.relacoes if {r.origem, r.destino} <= visiveis]
    completo.novos = novos
    completo.somente_svg = True
    return completo


def modelo_nivel_1() -> Diagrama:
    E = Elemento
    regras = (
        "1. Uma única caixa azul para o sistema em escopo. Portal, painel, banco e fila ficam dentro dela."
        "<br>2. Toda pessoa e todo sistema externo citado no caso aparece no diagrama."
        "<br>3. Toda seta tem direção e um rótulo com verbo: o que é feito ou o que trafega."
        "<br>4. Sistemas externos ficam em cinza, com quem os mantém na descrição."
        "<br>5. O diagrama tem título com o nome do sistema e o nível, e uma legenda."
    )
    return Diagrama(
        nome="modelo-c4-nivel-1",
        pagina="Modelo",
        titulo="[Nome do sistema]: diagrama de contexto (C4 nível 1)",
        subtitulo="[Organização ou caso] — duplique as formas abaixo (Ctrl+D ou Cmd+D) e troque os textos entre colchetes",
        largura=1320, altura=760,
        elementos=[
            E("pessoa", "pessoa", "[Nome da pessoa]", "[Papel dela em uma frase]", 60, 140),
            E("sistema", "sistema", "[Nome do sistema]", "[O que ele faz, em uma frase]", 500, 195, 260, 130),
            E("externo", "externo", "[Nome do sistema externo]", "[Quem mantém e para que serve]", 1000, 200),
        ],
        relacoes=[
            Relacao("pessoa", "sistema", "[Verbo + o que é feito] em"),
            Relacao("sistema", "externo", "[Verbo + o que trafega] para"),
        ],
        notas=[E("regras", "nota", "Antes de entregar, confira:", regras, 60, 430, 1180, 120)],
        legenda_y=620,
    )


DIAGRAMAS = (
    (modelo_nivel_1, reclame_aqui, reclamacoes_exercicio_1, ativacao_rede, contratacao_banda_larga)
    + tuple((lambda n=n: passo(reclame_aqui, PASSOS_RECLAME_AQUI, "reclame-aqui", n))
            for n in range(1, len(PASSOS_RECLAME_AQUI) + 1))
    + tuple((lambda n=n: passo(ativacao_rede, PASSOS_ATIVACAO, "ativacao-rede", n))
            for n in range(1, len(PASSOS_ATIVACAO) + 1))
)


def arquivos(d: Diagrama) -> dict[Path, str]:
    if d.somente_svg:
        return {IMAGENS / f"{d.nome}.svg": gerar_svg(d)}
    drawio = gerar_drawio(d)
    return {
        EXEMPLOS / f"{d.nome}.drawio": drawio,
        DOWNLOAD / f"{d.nome}.drawio": drawio,
        IMAGENS / f"{d.nome}.svg": gerar_svg(d),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Gera os diagramas C4 (.drawio e SVG) do workshop.")
    parser.add_argument("--verificar", action="store_true", help="só confere se os arquivos gravados estão atualizados")
    args = parser.parse_args()

    desatualizados = []
    for fabrica in DIAGRAMAS:
        for caminho, conteudo in arquivos(fabrica()).items():
            atual = caminho.read_text(encoding="utf-8") if caminho.is_file() else None
            if atual == conteudo:
                continue
            if args.verificar:
                desatualizados.append(caminho.relative_to(ROOT).as_posix())
                continue
            caminho.parent.mkdir(parents=True, exist_ok=True)
            caminho.write_text(conteudo, encoding="utf-8")
            print(f"gravado: {caminho.relative_to(ROOT).as_posix()}")
    if desatualizados:
        print("Arquivos diferentes do gerador:", *desatualizados, sep="\n- ", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
