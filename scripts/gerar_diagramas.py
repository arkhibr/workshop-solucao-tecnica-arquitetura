#!/usr/bin/env python3
"""Gera os diagramas C4 do workshop (níveis 1, 2 e 3 e implantação): o `.drawio` editável e o SVG exportado.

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
import math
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
    # Níveis 2 e 3: contêiner e banco no azul-claro da biblioteca C4 do draw.io;
    # componente num azul mais claro, com texto escuro para manter o contraste.
    "conteiner": ("#23A2D9", "#0E7DAD"),
    "banco": ("#23A2D9", "#0E7DAD"),
    "componente": ("#63BEF2", "#2086C9"),
    "limite": ("none", "#666666"),
    # Diagrama de implantação: o nó de implantação é uma caixa branca de borda
    # cinza, que pode conter outros nós; o nó de infraestrutura é cinza-azulado;
    # a instância de contêiner repete a cor e a forma do contêiner do nível 2.
    "no": ("#FFFFFF", "#7A7A7A"),
    "infra": ("#ECEFF1", "#546E7A"),
    "instancia": ("#23A2D9", "#0E7DAD"),
    "instancia-banco": ("#23A2D9", "#0E7DAD"),
}
COR_TEXTO = {"nota": "#333333", "componente": "#0B2A44", "limite": "#333333", "no": "#333333", "infra": "#263238"}
ROTULO_TIPO = {"pessoa": "[Pessoa]", "sistema": "[Sistema de software]", "externo": "[Sistema externo]"}
ROTULO_TECNOLOGIA = {
    "conteiner": "Contêiner", "banco": "Contêiner", "componente": "Componente",
    "no": "Nó de implantação", "infra": "Nó de infraestrutura",
    "instancia": "Instância de contêiner", "instancia-banco": "Instância de contêiner",
}
TIPOS_IMPLANTACAO = frozenset({"no", "infra", "instancia", "instancia-banco"})
TIPOS_NIVEIS_2_3 = frozenset({"conteiner", "banco", "componente", "limite"}) | TIPOS_IMPLANTACAO
IMPLANTACAO = 0  # valor de Diagrama.nivel para o diagrama de implantação
NOME_NIVEL = {
    1: "Diagrama de contexto", 2: "Diagrama de contêineres", 3: "Diagrama de componentes",
    IMPLANTACAO: "Diagrama de implantação",
}


def rotulo_tipo(e) -> str:
    """[Pessoa], [Sistema externo], [Contêiner: Java] ou [Componente: Spring MVC]."""
    if e.tipo in ROTULO_TECNOLOGIA:
        return f"[{ROTULO_TECNOLOGIA[e.tipo]}: {e.tecnologia}]" if e.tecnologia else f"[{ROTULO_TECNOLOGIA[e.tipo]}]"
    if e.tipo == "limite":
        return f"[Contêiner: {e.tecnologia}]" if e.tecnologia else "[Sistema de software]"
    return ROTULO_TIPO[e.tipo]


def rotulo_relacao(r) -> list[str]:
    partes = linhas(r.rotulo, LARGURA_ROTULO)
    return partes + [f"[{r.tecnologia}]"] if r.tecnologia else partes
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
    "conteiner": (
        "rounded=1;whiteSpace=wrap;html=1;labelBackgroundColor=none;fillColor=#23A2D9;"
        "fontColor=#ffffff;align=center;arcSize=10;strokeColor=#0E7DAD;metaEdit=1;fontSize=11;"
    ),
    "banco": (
        "shape=cylinder3;size=15;whiteSpace=wrap;html=1;boundedLbl=1;rounded=0;labelBackgroundColor=none;"
        "fillColor=#23A2D9;fontSize=11;fontColor=#ffffff;align=center;strokeColor=#0E7DAD;metaEdit=1;"
    ),
    "componente": (
        "rounded=1;whiteSpace=wrap;html=1;labelBackgroundColor=none;fillColor=#63BEF2;"
        "fontColor=#0B2A44;align=center;arcSize=6;strokeColor=#2086C9;metaEdit=1;fontSize=11;"
    ),
    "limite": (
        "rounded=1;fontSize=11;whiteSpace=wrap;html=1;dashed=1;dashPattern=8 4;arcSize=4;fillColor=none;"
        "strokeColor=#666666;fontColor=#333333;labelBackgroundColor=none;align=left;verticalAlign=bottom;"
        "spacingLeft=12;spacingBottom=6;metaEdit=1;connectable=0;"
    ),
    "no": (
        "rounded=1;arcSize=2;whiteSpace=wrap;html=1;fillColor=#FFFFFF;strokeColor=#7A7A7A;fontColor=#333333;"
        "fontSize=11;align=left;verticalAlign=top;spacingLeft=10;spacingTop=4;metaEdit=1;container=1;"
    ),
    "infra": (
        "rounded=1;arcSize=6;whiteSpace=wrap;html=1;fillColor=#ECEFF1;strokeColor=#546E7A;fontColor=#263238;"
        "fontSize=11;align=center;metaEdit=1;"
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
    tecnologia: str = ""  # contêiner, banco, componente e fronteira de contêiner
    # Diagrama de implantação: id do nó que contém o elemento e número de
    # instâncias do nó, escrito no canto como "x3".
    pai: str = ""
    replicas: str = ""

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
    tecnologia: str = ""  # protocolo da seta nos níveis 2 e 3, como "JSON/HTTPS"
    posicao: float = 0.5  # onde fica o rótulo ao longo da seta: 0 na origem, 1 no destino
    # Pontos intermediários da seta, para contornar os nós. Com pontos, o
    # rótulo fica no trecho mais longo, na fração `posicao` desse trecho.
    pontos: tuple[tuple[int, int], ...] = ()
    # Deslocamento do rótulo em relação à seta, em px. Serve para tirar o
    # rótulo de cima de uma seta curta, que ele cobriria por inteiro.
    deslocamento: tuple[int, int] = (0, 0)
    quebra: int = 0  # caracteres por linha no rótulo do diagrama de implantação; 0 usa o padrão
    rotulo_em: tuple[int, int] | None = None  # centro do rótulo, em coordenadas do diagrama

    def estilo(self) -> str:
        extra = ""
        if self.saida:
            extra += f"exitX={self.saida[0]};exitY={self.saida[1]};exitDx=0;exitDy=0;"
        if self.entrada:
            extra += f"entryX={self.entrada[0]};entryY={self.entrada[1]};entryDx=0;entryDy=0;"
        return ESTILO["relacao"] + extra


ESTILO["instancia"] = ESTILO["conteiner"]
ESTILO["instancia-banco"] = ESTILO["banco"]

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
    nivel: int = 1  # nível do C4: 1 contexto, 2 contêineres, 3 componentes; IMPLANTACAO (0) implantação
    # Diagrama de implantação mostrado dentro de um bloco recolhível, mais
    # estreito que a página: nome em 19 px e texto em 16 px, em vez de 18 e 15.
    fonte_maior: bool = False


def linhas(texto: str, largura: int) -> list[str]:
    return textwrap.wrap(texto, largura) or [""]


# ---------------------------------------------------------------- draw.io


def valor_html(e: Elemento) -> str:
    if e.tipo == "nota":
        return f"<b>{e.nome}</b><br>{e.descricao}"
    if e.tipo in ("limite", "no"):
        return f"<b>{e.nome}</b><div>{rotulo_tipo(e)}</div>"
    tamanho = 16 if e.tipo == "sistema" else 14
    return (
        f'<font style="font-size: {tamanho}px"><b>{e.nome}</b></font>'
        f"<div>{rotulo_tipo(e)}</div><br><div>{e.descricao}</div>"
    )


def celula(raiz: ET.Element, id_: str, valor: str, estilo: str, geo: tuple[int, int, int, int], pai: str = "1",
           **extra) -> None:
    c = ET.SubElement(raiz, "mxCell", id=id_, value=valor, style=estilo, parent=pai, **extra)
    x, y, w, h = geo
    ET.SubElement(c, "mxGeometry", x=str(x), y=str(y), width=str(w), height=str(h), **{"as": "geometry"})


def usa_niveis_2_3(d: Diagrama) -> bool:
    return any(e.tipo in TIPOS_NIVEIS_2_3 for e in d.elementos)


LEGENDA_NIVEIS_2_3 = (
    ("pessoa", "Pessoa", "Quem usa o sistema"),
    ("conteiner", "Contêiner", "Aplicação que roda à parte"),
    ("banco", "Banco ou fila", "Guarda dados ou mensagens"),
    ("componente", "Componente", "Parte de um contêiner"),
    ("externo", "Sistema externo", "Mantido por outra equipe ou empresa"),
)


LEGENDA_IMPLANTACAO = (
    ("no", "Nó de implantação", "Onde a instância roda"),
    ("infra", "Nó de infraestrutura", "Balanceador, firewall, VPN"),
    ("instancia", "Instância de contêiner", "Contêiner em execução"),
    ("instancia-banco", "Instância de banco", "Banco ou fila em execução"),
    ("externo", "Sistema externo", "Outra equipe ou empresa"),
)


def legenda(d: Diagrama) -> list[Elemento]:
    y = d.legenda_y
    if d.nivel == IMPLANTACAO:
        presentes = {e.tipo for e in d.elementos}
        itens, x = [], 40
        for tipo, nome, desc in LEGENDA_IMPLANTACAO:
            if tipo not in presentes:
                continue
            if x + 200 > d.largura - 10:
                x, y = 40, y + 104  # figura estreita: a legenda continua na linha de baixo
            itens.append(Elemento(f"leg-{tipo}", tipo, nome, desc, x, y + 10, 200, 90))
            x += 214
        return itens
    if usa_niveis_2_3(d):
        presentes = {e.tipo for e in d.elementos}
        itens, x = [], 40
        for tipo, nome, desc in LEGENDA_NIVEIS_2_3:
            if tipo not in presentes:
                continue
            w, h, dy = (120, 110, 0) if tipo == "pessoa" else (170, 80, 20)
            itens.append(Elemento(f"leg-{tipo}", tipo, nome, desc, x, y + dy, w, h))
            x += w + 30
        return itens
    return [
        Elemento("leg-pessoa", "pessoa", "Pessoa", "Quem usa o sistema", 40, y, 120, 110),
        Elemento("leg-sistema", "sistema", "Sistema em escopo", "A solução descrita", 190, y + 20, 170, 80),
        Elemento("leg-externo", "externo", "Sistema externo", "Mantido por outra equipe ou empresa", 390, y + 20, 170, 80),
    ]


def seta_legenda_x(d: Diagrama) -> int:
    if not usa_niveis_2_3(d):
        return 590
    itens = legenda(d)
    return max(e.x + e.w for e in itens) + 30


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
    nos = sorted((e for e in d.elementos if e.tipo == "no"), key=lambda e: -e.w * e.h)
    ordenados = (nos + [e for e in d.elementos if e.tipo == "limite"]
                 + [e for e in d.elementos if e.tipo not in ("limite", "no")])
    por_id = {e.id: e for e in d.elementos}
    for e in ordenados + d.notas:
        # No diagrama de implantação, o elemento é filho do nó que o contém:
        # no draw.io, mover o nó move tudo o que está dentro dele. A posição
        # do filho é relativa ao canto do nó.
        pai = por_id.get(e.pai)
        px, py = (pai.x, pai.y) if pai else (0, 0)
        celula(raiz, e.id, valor_html(e), ESTILO[e.tipo], (e.x - px, e.y - py, e.w, e.h),
               pai.id if pai else "1", vertex="1")
        if e.replicas:
            celula(raiz, f"{e.id}-replicas", f'<font style="font-size: 16px"><b>{e.replicas}</b></font>',
                   ESTILO["texto"].replace("align=left", "align=right"), (e.w - 70, 4, 60, 26), e.id, vertex="1")
    for i, r in enumerate(d.relacoes, start=1):
        c = ET.SubElement(
            raiz, "mxCell", id=f"rel-{i}", value="<br>".join(rotulo_relacao(r)),
            style=r.estilo(), parent="1", source=r.origem, target=r.destino, edge="1",
        )
        extra = {"x": f"{(r.posicao - 0.5) * 2:g}"} if r.posicao != 0.5 else {}
        geo = ET.SubElement(c, "mxGeometry", relative="1", **extra, **{"as": "geometry"})
        deslocamento = r.deslocamento
        if r.rotulo_em:
            por_id_ = {e.id: e for e in d.elementos}
            caminho = [ancora(por_id_[r.origem]), *r.pontos, ancora(por_id_[r.destino])]
            a, b = max(zip(caminho, caminho[1:]), key=lambda t: abs(t[1][0] - t[0][0]) + abs(t[1][1] - t[0][1]))
            deslocamento = (round(r.rotulo_em[0] - (a[0] + b[0]) / 2), round(r.rotulo_em[1] - (a[1] + b[1]) / 2))
            extra.pop("x", None)
            geo.attrib.pop("x", None)
        if deslocamento != (0, 0):
            ET.SubElement(geo, "mxPoint", x=str(deslocamento[0]), y=str(deslocamento[1]), **{"as": "offset"})
        if r.pontos:
            lista = ET.SubElement(geo, "Array", **{"as": "points"})
            for px, py in r.pontos:
                ET.SubElement(lista, "mxPoint", x=str(px), y=str(py))

    celula(raiz, "leg-titulo", "<b>Legenda</b>", ESTILO["texto"], (40, d.legenda_y - 30, 200, 24), vertex="1")
    for e in legenda(d):
        estilo = ESTILO[e.tipo].replace("resizable=0;", "")
        valor = f"<b>{e.nome}</b><br>{e.descricao}"
        celula(raiz, e.id, valor, estilo, (e.x, e.y, e.w, e.h), vertex="1")
    sx, sy = ((30, max(e.y + e.h for e in legenda(d)) + 30) if d.nivel == IMPLANTACAO
              else (seta_legenda_x(d), d.legenda_y + 55))
    celula(raiz, "leg-seta-a", "", "text;html=1;", (sx, sy, 1, 1), vertex="1")
    celula(raiz, "leg-seta-b", "", "text;html=1;", (sx + 110, sy, 1, 1), vertex="1")
    seta = ET.SubElement(
        raiz, "mxCell", id="leg-relacao",
        value="verbo + o que<br>é feito ou trafega" + ("<br>[tecnologia]" if usa_niveis_2_3(d) else ""),
        style=ESTILO["relacao"],
        parent="1", source="leg-seta-a", target="leg-seta-b", edge="1",
    )
    ET.SubElement(seta, "mxGeometry", relative="1", **{"as": "geometry"})

    if d.nivel == IMPLANTACAO:
        # Letras maiores, como no SVG: nome em 17 px e texto em 14 px.
        for c in raiz.iter("mxCell"):
            estilo, valor = c.get("style", ""), c.get("value", "")
            c.set("style", estilo.replace("fontSize=11;", "fontSize=14;").replace("fontSize=10;", "fontSize=14;"))
            c.set("value", valor.replace("font-size: 14px", "font-size: 17px").replace("font-size: 16px", "font-size: 20px")
                  .replace("font-size: 20px\"><b>", "font-size: 22px\"><b>", 1 if c.get("id") == "titulo" else 0))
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


def forma_svg(svg: ET.Element, e: Elemento, nome: str, descricao: str, tipo_rotulo: str | None, tamanho_nome: int,
              parte: str = "tudo") -> None:
    """`parte` vale para o nó de implantação: "caixa" desenha só o retângulo e
    "rotulo" só o texto, sobre um fundo branco, para ficar acima das setas."""
    fundo, borda = COR[e.tipo]
    cor_texto = COR_TEXTO.get(e.tipo, "#ffffff")
    if e.tipo == "limite":
        ET.SubElement(svg, "rect", x=str(e.x), y=str(e.y), width=str(e.w), height=str(e.h), rx="10",
                      fill="none", stroke=borda, **{"stroke-width": "1.5", "stroke-dasharray": "8 4"})
        texto_svg(svg, e.x + 14, e.y + e.h - 26, [(nome, 14, True), (tipo_rotulo or "", 11, False)],
                  cor_texto, ancora="start")
        return
    if e.tipo == "no":
        if parte in ("tudo", "caixa"):
            ET.SubElement(svg, "rect", x=str(e.x), y=str(e.y), width=str(e.w), height=str(e.h), rx="6",
                          fill=fundo, stroke=borda, **{"stroke-width": "1.5"})
        if parte == "caixa":
            return
        if parte == "contorno":
            # Borda redesenhada por cima dos fundos brancos dos rótulos.
            ET.SubElement(svg, "rect", x=str(e.x), y=str(e.y), width=str(e.w), height=str(e.h), rx="6",
                          fill="none", stroke=borda, **{"stroke-width": "1.5"})
            return
        if parte == "fundo_rotulo":
            largura = min(max(len(nome) * 8.4, len(tipo_rotulo or descricao) * 5.9) + 8, e.w - 16)
            ET.SubElement(svg, "rect", x=str(e.x + 8), y=str(e.y + 6), width=f"{largura:.0f}", height="34",
                          fill="#ffffff")
            return
        texto_svg(svg, e.x + 12, e.y + 22, [(nome, 14 if tipo_rotulo else 12, True), (tipo_rotulo or descricao, 11, False)],
                  cor_texto, ancora="start")
        if e.replicas:
            texto_svg(svg, e.x + e.w - 12, e.y + 24, [(e.replicas, 16, True)], cor_texto, ancora="end")
        return
    if e.tipo in ("banco", "instancia-banco"):
        ry = 12
        ET.SubElement(svg, "path", fill=fundo, stroke=borda, d=(
            f"M {e.x} {e.y + ry} L {e.x} {e.y + e.h - ry} "
            f"A {e.w / 2} {ry} 0 0 0 {e.x + e.w} {e.y + e.h - ry} L {e.x + e.w} {e.y + ry} "
            f"A {e.w / 2} {ry} 0 0 0 {e.x} {e.y + ry} Z"))
        ET.SubElement(svg, "ellipse", cx=f"{e.x + e.w / 2:.1f}", cy=str(e.y + ry), rx=f"{e.w / 2:.1f}", ry=str(ry),
                      fill=fundo, stroke="#ffffff", **{"stroke-width": "1.2"})
        area_y, area_h = e.y + 2 * ry, e.h - 2 * ry
    elif e.tipo == "pessoa":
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
        conteudo += [(l, 11, False) for l in linhas(tipo_rotulo, int(e.w / 6.2))]
    conteudo += [(l, 11, False) for l in linhas(descricao, int(e.w / 6.2))]
    inicio = area_y + area_h / 2 - altura_linhas(conteudo) / 2 + tamanho_nome * 0.35
    texto_svg(svg, e.x + e.w / 2, inicio, conteudo, cor_texto)


def seta_svg(svg: ET.Element, a: tuple[float, float], b: tuple[float, float], rotulo, parte: str = "tudo",
             posicao: float = 0.5, deslocamento: tuple[int, int] = (0, 0)) -> None:
    """`parte` separa a linha ("linha") do rótulo ("rotulo"), para o rótulo ficar acima dos nomes dos nós.
    "fundo" e "texto" desenham só o fundo branco ou só o texto do rótulo."""
    if parte in ("tudo", "linha"):
        ET.SubElement(svg, "line", x1=f"{a[0]:.1f}", y1=f"{a[1]:.1f}", x2=f"{b[0]:.1f}", y2=f"{b[1]:.1f}",
                      stroke="#828282", **{"stroke-width": "1.2", "marker-end": "url(#seta)"})
    if not rotulo or parte == "linha":
        return
    partes = rotulo if isinstance(rotulo, list) else linhas(rotulo, LARGURA_ROTULO)
    mx = a[0] + (b[0] - a[0]) * posicao + deslocamento[0]
    my = a[1] + (b[1] - a[1]) * posicao + deslocamento[1]
    largura = max(len(p) for p in partes) * 5.6 + 10
    altura = len(partes) * 13 + 6
    if parte != "texto":
        ET.SubElement(svg, "rect", x=f"{mx - largura / 2:.1f}", y=f"{my - altura / 2:.1f}", width=f"{largura:.1f}",
                      height=f"{altura:.1f}", fill="#ffffff")
    if parte != "fundo":
        texto_svg(svg, mx, my - altura / 2 + 13, [(p, 10, False) for p in partes], "#404040")


def _sem_ponto(texto: str) -> str:
    return texto.strip().rstrip(".")


def descricao_svg(d: Diagrama) -> str:
    """Texto do <desc>: a figura inteira em palavras, para leitor de tela e busca."""
    por_id = {e.id: e for e in d.elementos}
    grupos = (
        ("Pessoas", "pessoa"),
        ("Sistema em escopo", "sistema"),
        ("Contêineres", "conteiner"),
        ("Bancos e filas", "banco"),
        ("Componentes", "componente"),
        ("Sistemas externos", "externo"),
    )
    if d.nivel == IMPLANTACAO:
        return descricao_implantacao(d)
    nome_nivel = NOME_NIVEL[d.nivel]
    partes = [f"{nome_nivel} do modelo C4 (nível {d.nivel})."]
    for e in d.elementos:
        if e.tipo == "limite":
            partes.append(f"Uma fronteira tracejada, {e.nome} {rotulo_tipo(e)}, envolve os elementos de dentro.")
    if d.novos is not None:
        novos = [e.nome for e in d.elementos if e.id in d.novos]
        antigos = [e.nome for e in d.elementos if e.id not in d.novos]
        partes.append(f"Entram neste passo, em cor plena: {', '.join(novos)}.")
        if antigos:
            partes.append(f"Aparecem esmaecidos, porque vieram de passos anteriores: {', '.join(antigos)}.")
    for rotulo, tipo in grupos:
        itens = [
            f"{e.nome}{', ' + e.tecnologia if e.tecnologia else ''} ({_sem_ponto(e.descricao)})"
            for e in d.elementos if e.tipo == tipo
        ]
        if itens:
            partes.append(f"{rotulo}: {'; '.join(itens)}.")
    if d.relacoes:
        setas = [
            f"{por_id[r.origem].nome} {r.rotulo} {por_id[r.destino].nome}{' (' + r.tecnologia + ')' if r.tecnologia else ''}"
            for r in d.relacoes
        ]
        partes.append(f"Relações: {'; '.join(setas)}.")
    for nota in d.notas:
        itens = [_sem_ponto(i) for i in nota.descricao.split("<br>")]
        partes.append(f"{_sem_ponto(nota.nome)}: {'; '.join(itens)}.")
    if d.novos is None and not usa_niveis_2_3(d):
        partes.append(
            "Legenda: pessoa em azul-escuro, sistema em escopo em azul, sistema externo em cinza; "
            "cada seta leva um verbo e o que é feito ou trafega."
        )
    elif d.novos is None:
        partes.append(
            "Legenda: pessoa em azul-escuro, contêiner em azul-claro, banco ou fila em cilindro azul-claro, "
            "componente em azul mais claro, sistema externo em cinza; cada seta leva um verbo, o que é feito "
            "ou trafega e, entre colchetes, a tecnologia."
        )
    return " ".join(partes)


def descricao_implantacao(d: Diagrama) -> str:
    """<desc> do diagrama de implantação: cada elemento com o nó que o contém."""
    por_id = {e.id: e for e in d.elementos}

    def onde(e: Elemento) -> str:
        return f", dentro de {por_id[e.pai].nome}" if e.pai in por_id else ""

    partes = ["Diagrama de implantação do modelo C4, com um único ambiente."]
    if d.novos is not None:
        novos = [e.nome for e in d.elementos if e.id in d.novos]
        antigos = [e.nome for e in d.elementos if e.id not in d.novos]
        partes.append(f"Entram neste passo, em cor plena: {', '.join(novos)}.")
        if antigos:
            partes.append(f"Aparecem esmaecidos, porque vieram de passos anteriores: {', '.join(antigos)}.")
    grupos = (
        ("Nós de implantação", ("no",)),
        ("Nós de infraestrutura", ("infra",)),
        ("Instâncias de contêiner", ("instancia", "instancia-banco")),
        ("Sistemas externos", ("externo",)),
    )
    for rotulo, tipos in grupos:
        itens = []
        for e in d.elementos:
            if e.tipo not in tipos:
                continue
            extra = f", {e.replicas.replace('x', '')} instâncias" if e.replicas and e.replicas != "x1" else ""
            tec = f" [{e.tecnologia}]" if e.tecnologia else ""
            desc = f" ({_sem_ponto(e.descricao)})" if e.descricao else ""
            itens.append(f"{e.nome}{tec}{extra}{onde(e)}{desc}")
        if itens:
            partes.append(f"{rotulo}: {'; '.join(itens)}.")
    if d.relacoes:
        setas = [
            f"{por_id[r.origem].nome} {r.rotulo} {por_id[r.destino].nome}{' (' + r.tecnologia + ')' if r.tecnologia else ''}"
            for r in d.relacoes
        ]
        partes.append(f"Relações: {'; '.join(setas)}.")
    for nota in d.notas:
        itens = [_sem_ponto(i) for i in nota.descricao.split("<br>")]
        partes.append(f"{_sem_ponto(nota.nome)}: {'; '.join(itens)}.")
    if d.novos is None:
        partes.append(
            "Legenda: nó de implantação em caixa branca de borda cinza, com o número de instâncias no canto; "
            "nó de infraestrutura em cinza-azulado; instância de contêiner em azul-claro, com cilindro para banco "
            "ou fila; sistema externo em cinza; cada seta leva um verbo, o que trafega e, entre colchetes, a tecnologia."
        )
    return " ".join(partes)


def gerar_svg(d: Diagrama) -> str:
    if d.nivel == IMPLANTACAO:
        return gerar_svg_implantacao(d)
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
    niveis_2_3 = usa_niveis_2_3(d)
    if niveis_2_3:
        # Fronteiras ficam atrás das setas e das caixas.
        fundo_esmaecido = ET.SubElement(svg, "g", opacity="0.35")
        fundo_destaque = ET.SubElement(svg, "g")
    esmaecido = ET.SubElement(svg, "g", opacity="0.35")
    destaque = ET.SubElement(svg, "g")

    def camada(*ids: str) -> ET.Element:
        if d.novos is None or any(i in d.novos for i in ids):
            return destaque
        return esmaecido

    def camada_fundo(i: str) -> ET.Element:
        return fundo_destaque if d.novos is None or i in d.novos else fundo_esmaecido

    nos = sorted((e for e in d.elementos if e.tipo == "no"), key=lambda e: -e.w * e.h)
    for e in nos:
        forma_svg(camada_fundo(e.id), e, e.nome, e.descricao, rotulo_tipo(e), 14, parte="caixa")
    for e in d.elementos:
        if e.tipo == "limite":
            forma_svg(camada_fundo(e.id), e, e.nome, e.descricao, rotulo_tipo(e), 14)
    def setas(parte: str) -> None:
        for r in d.relacoes:
            origem, destino = por_id[r.origem], por_id[r.destino]
            inicio = ponto_fixo(origem, r.saida) if r.saida else recorte(origem, ancora(destino))
            fim = ponto_fixo(destino, r.entrada) if r.entrada else recorte(destino, ancora(origem))
            rotulo = rotulo_relacao(r) if niveis_2_3 else r.rotulo
            if r.pontos:
                caminho = [inicio, *r.pontos, fim]
                for k, (a, b) in enumerate(zip(caminho, caminho[1:])):
                    ultimo = k == len(caminho) - 2
                    if parte in ("tudo", "linha"):
                        ET.SubElement(camada(r.origem, r.destino), "line", x1=f"{a[0]:.1f}", y1=f"{a[1]:.1f}",
                                      x2=f"{b[0]:.1f}", y2=f"{b[1]:.1f}", stroke="#828282",
                                      **{"stroke-width": "1.2", **({"marker-end": "url(#seta)"} if ultimo else {})})
                if parte != "linha":
                    # O rótulo fica no trecho mais longo da seta.
                    a, b = max(zip(caminho, caminho[1:]), key=lambda t: abs(t[1][0] - t[0][0]) + abs(t[1][1] - t[0][1]))
                    seta_svg(camada(r.origem, r.destino), a, b, rotulo, parte if parte != "tudo" else "rotulo",
                             r.posicao, r.deslocamento)
                continue
            seta_svg(camada(r.origem, r.destino), inicio, fim, rotulo, parte, r.posicao, r.deslocamento)

    # No diagrama de implantação, as setas cruzam os nós: a linha fica abaixo
    # do nome de cada nó, e o rótulo da seta fica acima dele.
    # Ordem: linhas, fundos brancos dos rótulos, bordas dos nós de novo (para
    # o fundo não apagá-las) e, por cima, os textos.
    setas("linha" if nos else "tudo")
    if nos:
        for e in nos:
            forma_svg(camada(e.id), e, e.nome, e.descricao, rotulo_tipo(e), 14, parte="fundo_rotulo")
        setas("fundo")
        for e in nos:
            forma_svg(camada(e.id), e, e.nome, e.descricao, rotulo_tipo(e), 14, parte="contorno")
        for e in nos:
            forma_svg(camada(e.id), e, e.nome, e.descricao, rotulo_tipo(e), 14, parte="rotulo")
        setas("texto")
    for e in d.elementos:
        if e.tipo in ("limite", "no"):
            continue
        forma_svg(camada(e.id), e, e.nome, e.descricao, rotulo_tipo(e), 16 if e.tipo == "sistema" else 14)
    for nota in d.notas:
        forma_svg(svg, nota, nota.nome, nota.descricao.split("<br>"), None, 12)

    if d.novos is None:
        texto_svg(svg, 40, d.legenda_y - 12, [("Legenda", 13, True)], "#222222", ancora="start")
        for e in legenda(d):
            forma_svg(svg, e, e.nome, e.descricao, None, 12)
        sx = seta_legenda_x(d)
        seta_svg(svg, (sx, d.legenda_y + 55), (sx + 110, d.legenda_y + 55), "")
        rotulo_seta = [("verbo + o que", 10, False), ("é feito ou trafega", 10, False)]
        if niveis_2_3:
            rotulo_seta.append(("[tecnologia]", 10, False))
        texto_svg(svg, sx + 55, d.legenda_y + 80, rotulo_seta, "#404040")

    ET.indent(svg, space="  ")
    return '<?xml version="1.0" encoding="UTF-8"?>\n' + ET.tostring(svg, encoding="unicode") + "\n"



# ---------------------------------------------------------------- SVG do diagrama de implantação
#
# O diagrama de implantação tem desenho próprio, com letras maiores, porque a
# figura aparece com cerca de 690 px de largura na página. Numa tela de até
# 1120 px, o nome em 18 px e o texto em 15 px chegam à tela com 11 px e
# 9 px, no mínimo. Os diagramas das sessões 1 e 2 continuam com gerar_svg.

FI_NOME, FI_TEXTO, FI_SETA, FI_TITULO, FI_SUBTITULO = 18, 15, 15, 24, 16
FI_ROTULO_SETA = 22  # caracteres por linha no rótulo das setas
LARGURA_MINIMA_PASSO_IMPLANTACAO = 700


def caber(texto: str, largura_px: float, fonte: float, negrito: bool = False) -> list[str]:
    """Quebra o texto para caber em `largura_px`, pela largura média dos caracteres."""
    por_linha = max(6, int(largura_px / (fonte * (0.6 if negrito else 0.53))))
    return linhas(texto, por_linha)


def rotulo_no_linhas(e: Elemento) -> list[tuple[str, int, bool]]:
    livre = e.w - 24 - (44 if e.replicas else 0)
    return ([(l, FI_NOME, True) for l in caber(e.nome, livre, FI_NOME, True)]
            + [(l, FI_TEXTO, False) for l in caber(rotulo_tipo(e), e.w - 24, FI_TEXTO)])


def altura_rotulo_no(e: Elemento) -> float:
    return 14 + sum(t * 1.3 for _, t, _ in rotulo_no_linhas(e))


def conteudo_caixa(e: Elemento) -> list[tuple[str, int, bool]]:
    largura = e.w - 18
    tipo = ROTULO_TIPO.get(e.tipo) or rotulo_tipo(e)
    return ([(l, FI_NOME, True) for l in caber(e.nome, largura, FI_NOME, True)]
            + [(l, FI_TEXTO, False) for l in caber(tipo, largura, FI_TEXTO)]
            + [(l, FI_TEXTO, False) for l in caber(e.descricao, largura, FI_TEXTO)])


def rotulo_seta_linhas(r: Relacao) -> list[str]:
    largura = r.quebra or FI_ROTULO_SETA
    return linhas(r.rotulo, largura) + (linhas(f"[{r.tecnologia}]", max(largura, 12)) if r.tecnologia else [])


def caixa_rotulo_seta(r: Relacao, a, b) -> tuple[float, float, float, float]:
    partes = rotulo_seta_linhas(r)
    largura = max(len(t) for t in partes) * FI_SETA * 0.53 + 12
    altura = len(partes) * FI_SETA * 1.25 + 8
    mx = a[0] + (b[0] - a[0]) * r.posicao + r.deslocamento[0]
    my = a[1] + (b[1] - a[1]) * r.posicao + r.deslocamento[1]
    if r.rotulo_em:
        mx, my = r.rotulo_em
    return mx - largura / 2, my - altura / 2, largura, altura


def pontos_seta(d: Diagrama, r: Relacao) -> list[tuple[float, float]]:
    por_id = {e.id: e for e in d.elementos}
    origem, destino = por_id[r.origem], por_id[r.destino]
    alvo_ini = r.pontos[0] if r.pontos else ancora(destino)
    alvo_fim = r.pontos[-1] if r.pontos else ancora(origem)
    inicio = ponto_fixo(origem, r.saida) if r.saida else recorte(origem, alvo_ini)
    fim = ponto_fixo(destino, r.entrada) if r.entrada else recorte(destino, alvo_fim)
    return [inicio, *r.pontos, fim]


def trecho_do_rotulo(caminho):
    return max(zip(caminho, caminho[1:]), key=lambda t: abs(t[1][0] - t[0][0]) + abs(t[1][1] - t[0][1]))


def bloco_titulo(d: Diagrama, largura: float) -> list[tuple[str, int, bool]]:
    return ([(l, FI_TITULO, True) for l in caber(d.titulo, largura - 60, FI_TITULO, True)]
            + [(l, FI_SUBTITULO, False) for l in caber(d.subtitulo, largura - 60, FI_SUBTITULO)])


def area_implantacao(d: Diagrama) -> tuple[float, float, float, float]:
    """Área da figura: o diagrama inteiro ou, num passo, o recorte dos elementos presentes."""
    if d.novos is None:
        return 0, 0, d.largura, d.altura
    x0 = min(e.x for e in d.elementos) - 30
    x1 = max(e.x + e.w for e in d.elementos) + 30
    for r in d.relacoes:
        for px, _ in r.pontos:
            x0, x1 = min(x0, px - 30), max(x1, px + 30)
    x0, x1 = max(x0, 0), min(x1, d.largura)  # o recorte nunca passa da largura do diagrama completo
    largura = max(x1 - x0, LARGURA_MINIMA_PASSO_IMPLANTACAO)
    if largura > x1 - x0:
        x0 -= (largura - (x1 - x0)) / 2
    titulo = 20 + sum(t * 1.3 for _, t, _ in bloco_titulo(d, largura)) + 20
    topo = min([e.y for e in d.elementos] + [py for r in d.relacoes for _, py in r.pontos])
    y0 = topo - titulo
    altura = max([e.y + e.h for e in d.elementos] + [py for r in d.relacoes for _, py in r.pontos]) + 30 - y0
    return x0, y0, largura, altura


def usar_fontes(d: Diagrama) -> None:
    global FI_NOME, FI_TEXTO, FI_SETA
    FI_NOME, FI_TEXTO, FI_SETA = (19, 16, 16) if d.fonte_maior else (18, 15, 15)


def gerar_svg_implantacao(d: Diagrama) -> str:
    usar_fontes(d)
    x0, y0, largura, altura = area_implantacao(d)
    svg = ET.Element("svg", xmlns="http://www.w3.org/2000/svg", width=f"{largura:.0f}", height=f"{altura:.0f}",
                     viewBox=f"{x0:.0f} {y0:.0f} {largura:.0f} {altura:.0f}", role="img")
    ET.SubElement(svg, "title").text = f"{d.titulo}. {d.subtitulo}"
    ET.SubElement(svg, "desc").text = descricao_svg(d)
    defs = ET.SubElement(svg, "defs")
    marcador = ET.SubElement(defs, "marker", id="seta", viewBox="0 0 10 10", refX="10", refY="5",
                             markerWidth="9", markerHeight="9", orient="auto-start-reverse")
    ET.SubElement(marcador, "path", d="M 0 0 L 10 5 L 0 10 z", fill="#6E6E6E")
    ET.SubElement(svg, "rect", x=f"{x0:.0f}", y=f"{y0:.0f}", width=f"{largura:.0f}", height=f"{altura:.0f}",
                  fill="#ffffff")
    texto_svg(svg, x0 + 30, y0 + 20 + FI_TITULO, bloco_titulo(d, largura), "#222222", ancora="start")

    por_id = {e.id: e for e in d.elementos}
    esmaecido = ET.SubElement(svg, "g", opacity="0.35")
    destaque = ET.SubElement(svg, "g")

    def camada(*ids: str) -> ET.Element:
        if d.novos is None or any(i in d.novos for i in ids):
            return destaque
        return esmaecido

    nos = sorted((e for e in d.elementos if e.tipo == "no"), key=lambda e: -e.w * e.h)
    caminhos = {id(r): pontos_seta(d, r) for r in d.relacoes}
    # 1. Caixas dos nós, de fora para dentro.
    for e in nos:
        ET.SubElement(camada(e.id), "rect", x=str(e.x), y=str(e.y), width=str(e.w), height=str(e.h), rx="8",
                      fill="#FFFFFF", stroke=COR["no"][1], **{"stroke-width": "1.6"})
    # 2. Linhas das setas.
    for r in d.relacoes:
        caminho = caminhos[id(r)]
        g = camada(r.origem, r.destino)
        for k, (a, b) in enumerate(zip(caminho, caminho[1:])):
            extra = {"marker-end": "url(#seta)"} if k == len(caminho) - 2 else {}
            ET.SubElement(g, "line", x1=f"{a[0]:.1f}", y1=f"{a[1]:.1f}", x2=f"{b[0]:.1f}", y2=f"{b[1]:.1f}",
                          stroke="#6E6E6E", **{"stroke-width": "1.6", **extra})
    # 3. Fundos brancos dos nomes dos nós e dos rótulos das setas.
    for e in nos:
        conteudo = rotulo_no_linhas(e)
        larg = min(e.w - 16, max(len(t) * f * (0.6 if n else 0.53) for t, f, n in conteudo) + 12)
        ET.SubElement(camada(e.id), "rect", x=str(e.x + 8), y=str(e.y + 6), width=f"{larg:.0f}",
                      height=f"{altura_rotulo_no(e) - 8:.0f}", fill="#ffffff")
    rotulos = []
    for r in d.relacoes:
        a, b = trecho_do_rotulo(caminhos[id(r)])
        cx, cy, cw, ch = caixa_rotulo_seta(r, a, b)
        rotulos.append((r, cx, cy, cw, ch))
        ET.SubElement(camada(r.origem, r.destino), "rect", x=f"{cx:.1f}", y=f"{cy:.1f}", width=f"{cw:.1f}",
                      height=f"{ch:.1f}", fill="#ffffff", rx="3")
    # 4. Bordas dos nós de novo, por cima dos fundos.
    for e in nos:
        ET.SubElement(camada(e.id), "rect", x=str(e.x), y=str(e.y), width=str(e.w), height=str(e.h), rx="8",
                      fill="none", stroke=COR["no"][1], **{"stroke-width": "1.6"})
    # 5. Textos dos nós e das setas.
    for e in nos:
        texto_svg(camada(e.id), e.x + 14, e.y + 8 + FI_NOME, rotulo_no_linhas(e), COR_TEXTO["no"], ancora="start")
        if e.replicas:
            texto_svg(camada(e.id), e.x + e.w - 12, e.y + 8 + FI_NOME + 2, [(e.replicas, 20, True)],
                      COR_TEXTO["no"], ancora="end")
    # A ponta de cada seta é desenhada de novo por cima dos nomes dos nós.
    for r in d.relacoes:
        a, b = caminhos[id(r)][-2:]
        comprimento = math.dist(a, b) or 1
        k = min(1, 11 / comprimento)
        inicio = (b[0] - (b[0] - a[0]) * k, b[1] - (b[1] - a[1]) * k)
        ET.SubElement(camada(r.origem, r.destino), "line", x1=f"{inicio[0]:.1f}", y1=f"{inicio[1]:.1f}",
                      x2=f"{b[0]:.1f}", y2=f"{b[1]:.1f}", stroke="#6E6E6E",
                      **{"stroke-width": "1.6", "marker-end": "url(#seta)"})
    for r, cx, cy, cw, ch in rotulos:
        texto_svg(camada(r.origem, r.destino), cx + cw / 2, cy + 4 + FI_SETA,
                  [(t, FI_SETA, False) for t in rotulo_seta_linhas(r)], "#333333")
    # 6. Caixas: nós de infraestrutura, instâncias e sistemas externos.
    for e in d.elementos:
        if e.tipo in ("no", "limite"):
            continue
        caixa_implantacao(camada(e.id), e)
    for nota in d.notas:
        caixa_nota_implantacao(svg, nota)
    if d.novos is None:
        texto_svg(svg, 30, d.legenda_y - 14, [("Legenda", FI_NOME, True)], "#222222", ancora="start")
        for e in legenda(d):
            caixa_implantacao(svg, e, legenda_=True)
        sy = max(e.y + e.h for e in legenda(d)) + 30
        ET.SubElement(svg, "line", x1="30", y1=str(sy), x2="150", y2=str(sy),
                      stroke="#6E6E6E", **{"stroke-width": "1.6", "marker-end": "url(#seta)"})
        texto_svg(svg, 165, sy + 5, [("seta: verbo e o que trafega, com a [tecnologia] entre colchetes", FI_TEXTO, False)],
                  "#333333", ancora="start")
    ET.indent(svg, space="  ")
    return '<?xml version="1.0" encoding="UTF-8"?>\n' + ET.tostring(svg, encoding="unicode") + "\n"


def caixa_implantacao(svg: ET.Element, e: Elemento, legenda_: bool = False) -> None:
    fundo, borda = COR[e.tipo]
    cor = COR_TEXTO.get(e.tipo, "#ffffff")
    if e.tipo == "no":
        ET.SubElement(svg, "rect", x=str(e.x), y=str(e.y), width=str(e.w), height=str(e.h), rx="8",
                      fill="#FFFFFF", stroke=borda, **{"stroke-width": "1.6"})
    elif e.tipo == "instancia-banco":
        ry = 12
        ET.SubElement(svg, "path", fill=fundo, stroke=borda, d=(
            f"M {e.x} {e.y + ry} L {e.x} {e.y + e.h - ry} "
            f"A {e.w / 2} {ry} 0 0 0 {e.x + e.w} {e.y + e.h - ry} L {e.x + e.w} {e.y + ry} "
            f"A {e.w / 2} {ry} 0 0 0 {e.x} {e.y + ry} Z"))
        ET.SubElement(svg, "ellipse", cx=f"{e.x + e.w / 2:.1f}", cy=str(e.y + ry), rx=f"{e.w / 2:.1f}", ry=str(ry),
                      fill=fundo, stroke="#ffffff", **{"stroke-width": "1.2"})
    else:
        ET.SubElement(svg, "rect", x=str(e.x), y=str(e.y), width=str(e.w), height=str(e.h), rx="10",
                      fill=fundo, stroke=borda)
    if legenda_:
        conteudo = [(l, 16, True) for l in caber(e.nome, e.w - 16, 16, True)] + \
                   [(l, FI_TEXTO, False) for l in caber(e.descricao, e.w - 16, FI_TEXTO)]
    else:
        conteudo = conteudo_caixa(e)
    topo = e.y + (24 if e.tipo == "instancia-banco" else 0)
    alt = e.h - (24 if e.tipo == "instancia-banco" else 0)
    if e.tipo == "no":
        texto_svg(svg, e.x + 12, e.y + 24, conteudo, cor, ancora="start")
        return
    total = sum(t * 1.3 for _, t, _ in conteudo)
    inicio = topo + (alt - total) / 2 + conteudo[0][1] * 0.95
    texto_svg(svg, e.x + e.w / 2, inicio, conteudo, cor)


def caixa_nota_implantacao(svg: ET.Element, nota: Elemento) -> None:
    ET.SubElement(svg, "rect", x=str(nota.x), y=str(nota.y), width=str(nota.w), height=str(nota.h),
                  fill=COR["nota"][0], stroke=COR["nota"][1])
    conteudo = [(nota.nome, FI_NOME, True)]
    for item in nota.descricao.split("<br>"):
        conteudo += [(l, FI_TEXTO, False) for l in caber(item, nota.w - 28, FI_TEXTO)]
    texto_svg(svg, nota.x + 14, nota.y + 12 + FI_NOME, conteudo, COR_TEXTO["nota"], ancora="start")


def conferir_implantacao(d: Diagrama) -> list[str]:
    """Problemas de leitura: texto que não cabe, rótulo sobre caixa ou sobre outro rótulo, seta escondida."""
    usar_fontes(d)
    problemas = []
    caixas = [e for e in d.elementos if e.tipo not in ("no", "limite")]
    nos = [e for e in d.elementos if e.tipo == "no"]
    por_id = {e.id: e for e in d.elementos}

    def sobrepoe(a, b, folga=0):
        return a[0] < b[0] + b[2] - folga and b[0] < a[0] + a[2] - folga and a[1] < b[1] + b[3] - folga and b[1] < a[1] + a[3] - folga

    for e in caixas:
        alt = e.h - (24 if e.tipo == "instancia-banco" else 0)
        total = sum(t * 1.3 for _, t, _ in conteudo_caixa(e))
        if total > alt - 6:
            problemas.append(f"texto não cabe em {e.id}: {total:.0f} > {alt - 6}")
    for e in nos:
        topo_texto = e.y + altura_rotulo_no(e)
        for f in d.elementos:
            if f is not e and f.pai == e.id and f.y < topo_texto - 1:
                problemas.append(f"{f.id} encosta no nome do nó {e.id} ({f.y} < {topo_texto + 4:.0f})")
        pai = por_id.get(e.pai)
        if pai and not (pai.x <= e.x and pai.y <= e.y and e.x + e.w <= pai.x + pai.w and e.y + e.h <= pai.y + pai.h):
            problemas.append(f"nó {e.id} sai do nó {pai.id}")
    for e in caixas:
        pai = por_id.get(e.pai)
        if pai and not (pai.x <= e.x and pai.y <= e.y and e.x + e.w <= pai.x + pai.w and e.y + e.h <= pai.y + pai.h):
            problemas.append(f"{e.id} sai do nó {pai.id}")
    rot = []
    for r in d.relacoes:
        caminho = pontos_seta(d, r)
        a, b = trecho_do_rotulo(caminho)
        caixa = caixa_rotulo_seta(r, a, b)
        rot.append((r, caixa))
        for e in caixas:
            if sobrepoe(caixa, (e.x, e.y, e.w, e.h)):
                problemas.append(f"rótulo {r.origem}->{r.destino} sobre {e.id}")
        for e in nos:
            nome = (e.x, e.y, min(e.w, 400), altura_rotulo_no(e))
            if sobrepoe(caixa, nome, 2):
                problemas.append(f"rótulo {r.origem}->{r.destino} sobre o nome do nó {e.id}")
        comprimento = sum(math.dist(p, q) for p, q in zip(caminho, caminho[1:]))
        # Parte do trecho do rótulo que fica fora da caixa do rótulo.
        tx0, ty0, tw, th = caixa
        passos_ = 50
        fora = sum(1 for k in range(passos_ + 1)
                   if not (tx0 <= a[0] + (b[0] - a[0]) * k / passos_ <= tx0 + tw
                           and ty0 <= a[1] + (b[1] - a[1]) * k / passos_ <= ty0 + th))
        visivel = math.dist(a, b) * fora / (passos_ + 1) + (comprimento - math.dist(a, b))
        if visivel < 36:
            problemas.append(f"seta {r.origem}->{r.destino} quase escondida ({visivel:.0f} px visíveis)")
    for r, caixa in rot:
        for e in nos:
            dentro = (e.x <= caixa[0] and e.y <= caixa[1] and caixa[0] + caixa[2] <= e.x + e.w
                      and caixa[1] + caixa[3] <= e.y + e.h)
            if sobrepoe(caixa, (e.x, e.y, e.w, e.h)) and not dentro:
                problemas.append(f"borda do nó {e.id} corta o rótulo {r.origem}->{r.destino}")
    for r, _ in rot:
        caminho = pontos_seta(d, r)
        for outro, (x0, y0, w0, h0) in rot:
            if outro is r:
                continue
            for a, b in zip(caminho, caminho[1:]):
                if any(x0 + 2 < a[0] + (b[0] - a[0]) * k / 40 < x0 + w0 - 2 and y0 + 2 < a[1] + (b[1] - a[1]) * k / 40 < y0 + h0 - 2
                       for k in range(41)):
                    problemas.append(f"seta {r.origem}->{r.destino} passa sob o rótulo {outro.origem}->{outro.destino}")
                    break
    for i in range(len(rot)):
        for j in range(i + 1, len(rot)):
            if sobrepoe(rot[i][1], rot[j][1]):
                problemas.append(f"rótulos {rot[i][0].origem}->{rot[i][0].destino} e {rot[j][0].origem}->{rot[j][0].destino} se sobrepõem")
    return problemas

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
    tipo = {1: "de contexto", 2: "de contêineres", 3: "de componentes", IMPLANTACAO: "de implantação"}[completo.nivel]
    completo.subtitulo = f"{completo.titulo.split(':')[0]}, construção gradual do diagrama {tipo}"
    completo.nome = f"{prefixo}-passo-{n}"
    completo.titulo = f"Passo {n} de {len(passos)}: {titulo.lower()}"
    completo.elementos = [e for e in completo.elementos if e.id in visiveis]
    if completo.nivel == IMPLANTACAO:
        completo.titulo = f"Passo {n} de {len(passos)}: {titulo[0].lower()}{titulo[1:]}"
        encolher_nos(completo.elementos, [r for r in completo.relacoes if {r.origem, r.destino} <= visiveis])
    completo.relacoes = [r for r in completo.relacoes if {r.origem, r.destino} <= visiveis]
    completo.novos = novos
    completo.somente_svg = True
    return completo


def encolher_nos(elementos: list[Elemento], relacoes: list[Relacao]) -> None:
    """Num passo do diagrama de implantação, cada nó termina logo abaixo do que já tem dentro.

    As posições não mudam. Só a altura do nó diminui, para o recorte do passo
    não trazer a área vazia dos elementos que ainda vão entrar."""
    por_id = {e.id: e for e in elementos}

    def descendentes(no: Elemento) -> list[Elemento]:
        filhos = [e for e in elementos if e.pai == no.id]
        return filhos + [d for f in filhos for d in descendentes(f)]

    for no in sorted((e for e in elementos if e.tipo == "no"), key=lambda e: e.w * e.h):
        dentro = descendentes(no)
        if dentro:
            ids = {d.id for d in dentro}
            fundo = [d.y + d.h + 14 for d in dentro]
            for r in relacoes:
                if r.origem in ids or r.destino in ids:
                    fundo += [py + 20 for px, py in r.pontos if no.x <= px <= no.x + no.w]
                if {r.origem, r.destino} <= ids and r.rotulo_em:
                    if r.rotulo_em:
                        fundo.append(r.rotulo_em[1] + len(rotulo_seta_linhas(r)) * FI_SETA * 0.625 + 14)
            no.h = min(no.h, max(fundo) - no.y)
    _ = por_id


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


# ---------------------------------------------------------------- sessão 2 (níveis 2 e 3)


def modelo_nivel_2() -> Diagrama:
    E = Elemento
    regras = (
        "1. Uma fronteira tracejada com o nome do sistema envolve todos os contêineres."
        "<br>2. Cada contêiner traz nome, tecnologia e uma frase de responsabilidade."
        "<br>3. Banco de dados e fila usam a forma de cilindro."
        "<br>4. Toda seta tem direção, verbo e a tecnologia entre colchetes."
        "<br>5. Pessoas e sistemas externos ficam fora da fronteira; nenhuma pessoa se liga direto a banco ou fila."
        "<br>6. O diagrama tem título com o nome do sistema e o nível, e uma legenda."
    )
    return Diagrama(
        nome="modelo-c4-nivel-2",
        pagina="Modelo",
        titulo="[Nome do sistema]: diagrama de contêineres (C4 nível 2)",
        subtitulo="[Organização ou caso] — duplique as formas abaixo (Ctrl+D ou Cmd+D) e troque os textos entre colchetes",
        largura=1640, altura=1100, nivel=2,
        elementos=[
            E("fronteira", "limite", "[Nome do sistema]", "", 330, 110, 980, 460),
            E("pessoa", "pessoa", "[Nome da pessoa]", "[Papel dela em uma frase]", 60, 130),
            E("app", "conteiner", "[Aplicação]", "[O que ela faz, em uma frase]", 400, 160, 260, 130,
              tecnologia="[tecnologia]"),
            E("api", "conteiner", "[API]", "[O que ela faz, em uma frase]", 860, 160, 260, 130,
              tecnologia="[tecnologia]"),
            E("banco", "banco", "[Banco ou fila]", "[O que guarda]", 860, 380, 260, 130,
              tecnologia="[tecnologia]"),
            E("externo", "externo", "[Nome do sistema externo]", "[Quem mantém e para que serve]", 1380, 165),
        ],
        relacoes=[
            Relacao("pessoa", "app", "[Verbo + o que é feito] em", tecnologia="HTTPS"),
            Relacao("app", "api", "[Verbo + o que trafega] para", tecnologia="JSON/HTTPS"),
            Relacao("api", "banco", "[Verbo] em", tecnologia="SQL"),
            Relacao("api", "externo", "[Verbo + o que trafega] em", tecnologia="JSON/HTTPS"),
        ],
        notas=[E("regras", "nota", "Antes de entregar, confira:", regras, 60, 640, 1520, 140)],
        legenda_y=860,
    )


def modelo_nivel_3() -> Diagrama:
    E = Elemento
    regras = (
        "1. Uma fronteira tracejada com o nome do contêiner envolve os componentes dele; um diagrama por contêiner."
        "<br>2. Cada componente traz nome, tecnologia e uma frase de responsabilidade."
        "<br>3. Setas entre componentes não levam tecnologia; setas que cruzam a fronteira mantêm a do diagrama de contêineres."
        "<br>4. Fora da fronteira ficam só os contêineres e os sistemas externos ligados a algum componente."
        "<br>5. Monte um fluxo de cada vez e pare quando o diagrama deixar de responder a uma pergunta de quem lê."
        "<br>6. O diagrama tem título com o nome do contêiner e o nível, e uma legenda."
    )
    return Diagrama(
        nome="modelo-c4-nivel-3",
        pagina="Modelo",
        titulo="[Nome do contêiner]: diagrama de componentes (C4 nível 3)",
        subtitulo="[Nome do sistema] — duplique as formas abaixo (Ctrl+D ou Cmd+D) e troque os textos entre colchetes",
        largura=1640, altura=1320, nivel=3,
        elementos=[
            E("fronteira", "limite", "[Nome do contêiner]", "", 300, 300, 960, 440, tecnologia="[tecnologia]"),
            E("chamador", "conteiner", "[Contêiner que chama]", "[O que ele faz]", 380, 110, 260, 120,
              tecnologia="[tecnologia]"),
            E("entrada", "componente", "[Componente de entrada]", "[Recebe as chamadas]", 380, 350, 240, 110,
              tecnologia="[tecnologia]"),
            E("servico", "componente", "[Componente de serviço]", "[Coordena o fluxo]", 820, 350, 240, 110,
              tecnologia="[tecnologia]"),
            E("adaptador", "componente", "[Adaptador]", "[Chama o sistema externo]", 820, 540, 240, 110,
              tecnologia="[tecnologia]"),
            E("banco", "banco", "[Banco ou fila]", "[O que guarda]", 380, 820, 260, 130, tecnologia="[tecnologia]"),
            E("externo", "externo", "[Nome do sistema externo]", "[Quem mantém e para que serve]", 1360, 535),
        ],
        relacoes=[
            Relacao("chamador", "entrada", "[Verbo + o que trafega] para", tecnologia="JSON/HTTPS"),
            Relacao("entrada", "servico", "[Verbo] para"),
            Relacao("servico", "adaptador", "[Verbo] por"),
            Relacao("servico", "banco", "[Verbo] em", tecnologia="SQL"),
            Relacao("adaptador", "externo", "[Verbo + o que trafega] em", tecnologia="JSON/HTTPS"),
        ],
        notas=[E("regras", "nota", "Antes de entregar, confira:", regras, 60, 1010, 1520, 140)],
        legenda_y=1210,
    )


def contratacao_conteineres() -> Diagrama:
    """Segue as duas tabelas do exercício 1 de docs/sessao-02-*/exercicios.md."""
    E = Elemento
    return Diagrama(
        nome="contratacao-banda-larga-conteineres",
        pagina="Contêineres",
        titulo="Sistema de Contratação de Banda Larga: diagrama de contêineres (C4 nível 2)",
        subtitulo="Operadora Horizonte, exercício 1 da sessão 2",
        largura=1940, altura=1260, nivel=2,
        elementos=[
            E("fronteira", "limite", "Sistema de Contratação de Banda Larga", "", 330, 330, 1260, 690),
            E("cliente", "pessoa", "Cliente", "Contrata a banda larga pela loja on-line.", 430, 100),
            E("vendedor", "pessoa", "Vendedor", "Registra a contratação de quem vai à loja física.", 870, 100),
            E("loja", "conteiner", "Loja On-line", "Página em que o cliente contrata a banda larga.",
              400, 380, 260, 130, tecnologia="Aplicação de página única no navegador"),
            E("portal", "conteiner", "Portal de Vendas", "Tela em que o vendedor registra a contratação.",
              840, 380, 260, 130, tecnologia="Aplicação web"),
            E("api", "conteiner", "API de Contratação", "Recebe as propostas, calcula o preço e coordena a venda.",
              400, 590, 260, 130, tecnologia="Java e Spring Boot"),
            E("banco", "banco", "Banco de Propostas", "Guarda as propostas e a situação de cada uma.",
              840, 590, 260, 130, tecnologia="PostgreSQL"),
            E("worker", "conteiner", "Worker de Integrações", "Consulta o birô de crédito fora do fluxo da venda.",
              1280, 590, 260, 130, tecnologia="Java e Spring Boot"),
            E("fila", "banco", "Fila de Pendências", "Guarda os pedidos de análise de crédito.",
              840, 820, 260, 130, tecnologia="RabbitMQ"),
            E("inventario", "externo", "Inventário de Rede", "Informa se há cobertura e porta livre no endereço. Outra equipe.",
              40, 595),
            E("biro", "externo", "Birô de Crédito", "Empresa contratada que devolve a pontuação de crédito.", 1660, 595),
        ],
        relacoes=[
            Relacao("cliente", "loja", "contrata banda larga em", tecnologia="HTTPS"),
            Relacao("vendedor", "portal", "contrata em nome do cliente em", tecnologia="HTTPS"),
            Relacao("loja", "api", "envia as propostas para", tecnologia="JSON/HTTPS"),
            Relacao("portal", "api", "envia as propostas para", tecnologia="JSON/HTTPS"),
            Relacao("api", "inventario", "consulta a cobertura em", tecnologia="JSON/HTTPS"),
            Relacao("api", "banco", "lê e grava propostas em", tecnologia="SQL"),
            Relacao("api", "fila", "publica os pedidos de análise de crédito em", tecnologia="AMQP"),
            Relacao("worker", "fila", "consome os pedidos de análise de crédito de", tecnologia="AMQP"),
            Relacao("worker", "biro", "consulta a pontuação de crédito em", tecnologia="JSON/HTTPS"),
            Relacao("worker", "banco", "atualiza a situação da proposta em", tecnologia="SQL"),
        ],
        legenda_y=1110,
    )


def contratacao_componentes() -> Diagrama:
    """Segue o texto e a resposta do exercício 2 de docs/sessao-02-*/exercicios.md."""
    E = Elemento
    return Diagrama(
        nome="contratacao-api-componentes",
        pagina="Componentes",
        titulo="API de Contratação: diagrama de componentes (C4 nível 3)",
        subtitulo="Sistema de Contratação de Banda Larga, Operadora Horizonte, exercício 2 da sessão 2",
        largura=2060, altura=1420, nivel=3,
        elementos=[
            E("sistema", "limite", "Sistema de Contratação de Banda Larga", "", 330, 110, 1380, 1100),
            E("fronteira", "limite", "API de Contratação", "", 380, 330, 1280, 620, tecnologia="Java e Spring Boot"),
            E("loja", "conteiner", "Loja On-line", "Página em que o cliente contrata a banda larga.",
              620, 150, 240, 120, tecnologia="Aplicação de página única no navegador"),
            E("portal", "conteiner", "Portal de Vendas", "Tela em que o vendedor registra a contratação.",
              1380, 150, 240, 120, tecnologia="Aplicação web"),
            E("controlador", "componente", "Controlador de Propostas", "Recebe as chamadas da loja e do portal.",
              980, 380, 240, 110, tecnologia="Spring MVC"),
            E("seguranca", "componente", "Segurança", "Confere o perfil do usuário.",
              1380, 380, 240, 110, tecnologia="Spring Security"),
            E("adapt-inv", "componente", "Adaptador do Inventário", "Chama o Inventário de Rede.",
              620, 560, 220, 110, tecnologia="Java"),
            E("servico", "componente", "Serviço de Contratação", "Coordena a venda.",
              980, 560, 240, 110, tecnologia="Java"),
            E("motor", "componente", "Motor de Preços", "Calcula o preço do plano. Código da própria equipe.",
              1380, 560, 240, 110, tecnologia="Java"),
            E("repositorio", "componente", "Repositório de Propostas", "Lê e grava propostas no banco.",
              620, 760, 220, 110, tecnologia="Spring Data JPA"),
            E("publicador", "componente", "Publicador de Pendências", "Publica os pedidos de análise de crédito.",
              980, 760, 240, 110, tecnologia="Spring AMQP"),
            E("adapt-pag", "componente", "Adaptador de Pagamentos", "Chama o gateway de pagamentos.",
              1380, 760, 240, 110, tecnologia="Java"),
            E("banco", "banco", "Banco de Propostas", "Guarda as propostas e a situação de cada uma.",
              600, 1010, 260, 120, tecnologia="PostgreSQL"),
            E("fila", "banco", "Fila de Pendências", "Guarda os pedidos de análise de crédito.",
              970, 1010, 260, 120, tecnologia="RabbitMQ"),
            E("inventario", "externo", "Inventário de Rede", "Informa se há cobertura e porta livre no endereço. Outra equipe.",
              40, 555),
            E("gateway", "externo", "Gateway de pagamentos", "Empresa contratada que valida o cartão.", 1780, 755),
        ],
        relacoes=[
            Relacao("loja", "controlador", "envia as propostas para", tecnologia="JSON/HTTPS"),
            Relacao("portal", "controlador", "envia as propostas para", tecnologia="JSON/HTTPS"),
            Relacao("controlador", "seguranca", "confere o perfil do usuário com"),
            Relacao("controlador", "servico", "entrega a proposta para"),
            Relacao("servico", "adapt-inv", "consulta a cobertura por"),
            Relacao("adapt-inv", "inventario", "consulta a cobertura em", tecnologia="JSON/HTTPS"),
            Relacao("servico", "motor", "calcula o preço com"),
            Relacao("servico", "repositorio", "grava a proposta por"),
            Relacao("repositorio", "banco", "lê e grava propostas em", tecnologia="SQL"),
            Relacao("servico", "publicador", "publica o pedido de análise por"),
            Relacao("publicador", "fila", "publica os pedidos de análise de crédito em", tecnologia="AMQP"),
            Relacao("servico", "adapt-pag", "cobra a taxa de instalação por"),
            Relacao("adapt-pag", "gateway", "cobra a taxa de instalação em", tecnologia="JSON/HTTPS"),
        ],
        legenda_y=1270,
    )


def reclame_aqui_conteineres() -> Diagrama:
    """Segue as duas tabelas de docs/sessao-02-*/exemplo-arquitetural.md. O consumidor não entra."""
    E = Elemento
    return Diagrama(
        nome="reclame-aqui-conteineres",
        pagina="Contêineres",
        titulo="Sistema de Coordenação de Reclamações: diagrama de contêineres (C4 nível 2)",
        subtitulo="Tratamento de reclamações do Reclame Aqui numa operadora de telecomunicações",
        largura=1880, altura=1400, nivel=2,
        elementos=[
            E("fronteira", "limite", "Sistema de Coordenação de Reclamações", "", 330, 330, 1180, 690),
            E("analista", "pessoa", "Analista de atendimento",
              "Analista da operadora dedicado ao canal, que trata cada caso e redige a resposta pública.", 430, 100),
            E("gestor", "pessoa", "Gestor do canal", "Acompanha prazos, volume de casos e avaliações recebidas.", 830, 100),
            E("app", "conteiner", "Aplicação de Atendimento",
              "Tela do analista para tratar os casos e painel do gestor para acompanhar prazos.",
              600, 380, 260, 130, tecnologia="Aplicação de página única no navegador"),
            E("api", "conteiner", "API de Casos",
              "Registra os casos, distribui entre os analistas, controla prazos e integra com CRM, tratativa e mensagens.",
              600, 600, 260, 130, tecnologia="Java e Spring Boot"),
            E("banco", "banco", "Banco de Casos", "Guarda casos, prazos, histórico e respostas.",
              600, 840, 260, 130, tecnologia="PostgreSQL"),
            E("integrador", "conteiner", "Integrador do Portal",
              "Busca as reclamações e réplicas novas no portal e publica as respostas aprovadas.",
              1080, 380, 260, 130, tecnologia="Java e Spring Boot, processo agendado"),
            E("fila", "banco", "Fila de Respostas", "Guarda as respostas aprovadas até o Integrador do Portal publicá-las.",
              1080, 600, 260, 130, tecnologia="RabbitMQ"),
            E("portal", "externo", "Portal Reclame Aqui",
              "Portal público onde consumidores publicam reclamações e empresas respondem.", 1600, 385),
            E("crm", "externo", "CRM",
              "Cadastro de clientes e protocolos de atendimento da operadora, mantido por outra equipe.", 40, 605),
            E("tratativa", "externo", "Sistemas de tratativa",
              "Sistemas das áreas que resolvem o caso, como cobrança e instalação.", 40, 845),
            E("mensagens", "externo", "Plataforma de mensagens",
              "Serviço contratado para contatar o consumidor por aplicativo de mensagens.", 1080, 1080),
        ],
        relacoes=[
            Relacao("analista", "app", "trata os casos e redige as respostas em", tecnologia="HTTPS"),
            Relacao("gestor", "app", "acompanha prazos e avaliações em", tecnologia="HTTPS"),
            Relacao("app", "api", "lê e atualiza os casos por", tecnologia="JSON/HTTPS"),
            Relacao("api", "banco", "lê e grava casos, prazos e respostas em", tecnologia="SQL"),
            Relacao("api", "fila", "publica as respostas aprovadas em", tecnologia="AMQP"),
            Relacao("integrador", "fila", "consome as respostas a publicar de", tecnologia="AMQP"),
            Relacao("integrador", "api", "registra as reclamações e réplicas novas por", tecnologia="JSON/HTTPS"),
            Relacao("integrador", "portal", "busca as reclamações novas e publica as respostas em",
                    tecnologia="JSON/HTTPS"),
            Relacao("api", "crm", "consulta o cliente e registra o protocolo em", tecnologia="JSON/HTTPS"),
            Relacao("api", "tratativa", "consulta a situação e abre a tratativa em", tecnologia="JSON/HTTPS"),
            Relacao("api", "mensagens", "envia contato ao consumidor por", tecnologia="JSON/HTTPS"),
        ],
        legenda_y=1250,
    )


PASSOS_RECLAME_AQUI_CONTEINERES = (
    ("A fronteira e os contêineres", {"fronteira", "app", "api", "banco", "integrador", "fila"}),
    ("Quem usa o sistema", {"analista", "gestor"}),
    ("De onde vêm as reclamações", {"portal"}),
    ("Sistemas internos de outras equipes", {"crm", "tratativa"}),
    ("Sistemas de outras empresas", {"mensagens"}),
)


def ativacao_conteineres() -> Diagrama:
    """Segue a tabela de contêineres de docs/sessao-02-*/estudo-de-caso.md e o contexto da S1."""
    E = Elemento
    return Diagrama(
        nome="ativacao-rede-conteineres",
        pagina="Contêineres",
        titulo="Sistema de Ativação de Rede: diagrama de contêineres (C4 nível 2)",
        subtitulo="Operadora Horizonte, ativação de banda larga",
        largura=1380, altura=1240, nivel=2,
        elementos=[
            E("fronteira", "limite", "Sistema de Ativação de Rede", "", 430, 330, 530, 690),
            E("noc", "pessoa", "Analista do NOC", "Trata as ativações que falharam na rede.", 460, 100),
            E("gestor", "pessoa", "Gestor de ativação", "Acompanha o prazo de ativação de cada pedido.", 860, 100),
            E("painel", "conteiner", "Painel de Ativação",
              "Tela do analista do NOC para tratar falhas e do gestor para acompanhar prazos.",
              560, 380, 260, 130, tecnologia="Aplicação de página única no navegador"),
            E("orquestrador", "conteiner", "Orquestrador de Ativação",
              "Recebe os pedidos, conduz cada ativação pelas etapas e integra com os seis sistemas externos.",
              560, 600, 260, 130, tecnologia="Java e Spring Boot"),
            E("banco", "banco", "Banco de Ativações", "Guarda os pedidos, a etapa de cada ativação, os prazos e as falhas.",
              560, 810, 260, 130, tecnologia="PostgreSQL"),
            E("pedidos", "externo", "Gestão de Pedidos", "Registra os pedidos vendidos. Mantido por outra equipe.", 40, 605),
            E("inventario", "externo", "Inventário de Rede",
              "Cadastro de portas, equipamentos e endereços IP. Outra equipe.", 40, 385),
            E("faturamento", "externo", "Faturamento", "Gera a conta mensal do cliente. Outra equipe.", 40, 825),
            E("despacho", "externo", "Despacho de Campo",
              "Agenda e acompanha as visitas técnicas. Mantido por outra equipe.", 1100, 605),
            E("gerencia", "externo", "Gerência de Rede",
              "Configura OLTs e modens. Software do fornecedor dos equipamentos.", 1100, 385),
            E("autenticacao", "externo", "Autenticação de Assinantes",
              "Valida o acesso do modem à internet. Outra equipe.", 1100, 825),
        ],
        relacoes=[
            Relacao("noc", "painel", "trata as ativações com falha em", tecnologia="HTTPS"),
            Relacao("gestor", "painel", "acompanha os prazos em", tecnologia="HTTPS"),
            Relacao("painel", "orquestrador", "lê as ativações e pede reenvios por", tecnologia="JSON/HTTPS"),
            Relacao("orquestrador", "banco", "lê e grava em", tecnologia="SQL"),
            Relacao("pedidos", "orquestrador", "envia os pedidos vendidos para", (1, 0.3), (0, 0.3),
                    tecnologia="JSON/HTTPS"),
            Relacao("orquestrador", "pedidos", "devolve a situação da ativação para", (0, 0.7), (1, 0.7),
                    tecnologia="JSON/HTTPS"),
            Relacao("orquestrador", "inventario", "reserva a porta da OLT e o endereço IP em", tecnologia="JSON/HTTPS"),
            Relacao("orquestrador", "faturamento", "informa o serviço ativo para iniciar a cobrança em",
                    tecnologia="JSON/HTTPS"),
            Relacao("orquestrador", "despacho", "pede a visita em", (1, 0.3), (0, 0.3), tecnologia="JSON/HTTPS"),
            Relacao("despacho", "orquestrador", "envia a confirmação da instalação para", (0, 0.7), (1, 0.7),
                    tecnologia="JSON/HTTPS"),
            Relacao("orquestrador", "gerencia", "envia a configuração da porta e do modem para",
                    tecnologia="API do fornecedor"),
            Relacao("orquestrador", "autenticacao", "cadastra as credenciais em", tecnologia="JSON/HTTPS"),
        ],
        legenda_y=1090,
    )


def ativacao_componentes() -> Diagrama:
    """Segue as tabelas de componentes e de setas de docs/sessao-02-*/estudo-de-caso.md."""
    E = Elemento
    C = "componente"
    return Diagrama(
        nome="ativacao-rede-componentes",
        pagina="Componentes",
        titulo="Orquestrador de Ativação: diagrama de componentes (C4 nível 3)",
        subtitulo="Sistema de Ativação de Rede, Operadora Horizonte",
        largura=2140, altura=1480, nivel=3,
        elementos=[
            E("sistema", "limite", "Sistema de Ativação de Rede", "", 330, 280, 1760, 760),
            E("fronteira", "limite", "Orquestrador de Ativação", "", 380, 330, 1300, 660, tecnologia="Java e Spring Boot"),
            E("receptor", C, "Receptor de Eventos",
              "Recebe os pedidos vendidos e as confirmações de instalação.", 420, 380, 220, 110, tecnologia="Spring MVC"),
            E("adapt-despacho", C, "Adaptador do Despacho", "Pede a visita técnica ao Despacho de Campo.",
              740, 380, 220, 110, tecnologia="Spring Bean"),
            E("api-painel", C, "API do Painel", "Atende o painel com as ativações, as falhas e os reenvios.",
              1400, 380, 220, 110, tecnologia="Spring MVC"),
            E("notificador", C, "Notificador Corporativo",
              "Informa o Faturamento e devolve a situação à Gestão de Pedidos.", 420, 600, 220, 110,
              tecnologia="Spring Bean"),
            E("coordenador", C, "Coordenador de Ativação",
              "Conduz cada ativação pelas etapas de reserva, visita, configuração e liberação.",
              900, 600, 240, 110, tecnologia="Spring Bean"),
            E("repositorio", C, "Repositório de Ativações", "Lê e grava as ativações e o histórico.",
              1400, 600, 220, 110, tecnologia="Spring Data JPA"),
            E("adapt-inv", C, "Adaptador do Inventário", "Reserva a porta da OLT e o endereço IP.",
              560, 840, 220, 110, tecnologia="Spring Bean"),
            E("adapt-ger", C, "Adaptador da Gerência de Rede", "Envia a configuração da porta e do modem.",
              910, 840, 220, 110, tecnologia="Spring Bean"),
            E("adapt-aut", C, "Adaptador de Autenticação", "Cadastra as credenciais do assinante.",
              1240, 840, 220, 110, tecnologia="Spring Bean"),
            E("painel", "conteiner", "Painel de Ativação", "Tela do NOC e do gestor de ativação.",
              1780, 380, 240, 110, tecnologia="Aplicação de página única no navegador"),
            E("banco", "banco", "Banco de Ativações", "Guarda as ativações, os prazos e as falhas.",
              1780, 590, 240, 130, tecnologia="PostgreSQL"),
            E("pedidos", "externo", "Gestão de Pedidos", "Registra os pedidos vendidos. Mantido por outra equipe.", 40, 485),
            E("faturamento", "externo", "Faturamento", "Gera a conta mensal do cliente. Outra equipe.", 40, 725),
            E("despacho", "externo", "Despacho de Campo",
              "Agenda e acompanha as visitas técnicas. Mantido por outra equipe.", 420, 100),
            E("inventario", "externo", "Inventário de Rede",
              "Cadastro de portas, equipamentos e endereços IP. Outra equipe.", 550, 1110),
            E("gerencia", "externo", "Gerência de Rede",
              "Configura OLTs e modens. Software do fornecedor dos equipamentos.", 900, 1110),
            E("autenticacao", "externo", "Autenticação de Assinantes",
              "Valida o acesso do modem à internet. Outra equipe.", 1230, 1110),
        ],
        relacoes=[
            Relacao("pedidos", "receptor", "envia os pedidos vendidos para", tecnologia="JSON/HTTPS"),
            Relacao("despacho", "receptor", "envia a confirmação da instalação para", tecnologia="JSON/HTTPS"),
            Relacao("receptor", "coordenador", "entrega pedidos e confirmações para"),
            Relacao("coordenador", "repositorio", "grava e lê as ativações por"),
            Relacao("repositorio", "banco", "lê e grava em", tecnologia="SQL"),
            Relacao("coordenador", "adapt-inv", "pede a reserva de rede ao"),
            Relacao("adapt-inv", "inventario", "reserva a porta da OLT e o endereço IP em", tecnologia="JSON/HTTPS"),
            Relacao("coordenador", "adapt-despacho", "pede a visita técnica ao"),
            Relacao("adapt-despacho", "despacho", "pede a visita em", tecnologia="JSON/HTTPS"),
            Relacao("coordenador", "adapt-ger", "pede a configuração ao"),
            Relacao("adapt-ger", "gerencia", "envia a configuração da porta e do modem para",
                    tecnologia="API do fornecedor"),
            Relacao("coordenador", "adapt-aut", "pede o cadastro do assinante ao"),
            Relacao("adapt-aut", "autenticacao", "cadastra as credenciais em", tecnologia="JSON/HTTPS"),
            Relacao("coordenador", "notificador", "informa o serviço ativo ao"),
            Relacao("notificador", "faturamento", "informa o serviço ativo para iniciar a cobrança em",
                    tecnologia="JSON/HTTPS"),
            Relacao("notificador", "pedidos", "devolve a situação da ativação para", tecnologia="JSON/HTTPS"),
            Relacao("painel", "api-painel", "lê as ativações e pede reenvios por", tecnologia="JSON/HTTPS"),
            Relacao("api-painel", "repositorio", "lê as ativações e as falhas por"),
            Relacao("api-painel", "coordenador", "pede o reenvio de uma etapa ao"),
        ],
        legenda_y=1330,
    )


PASSOS_ATIVACAO_COMPONENTES = (
    ("Pedido recebido e reserva de rede",
     {"sistema", "fronteira", "receptor", "coordenador", "repositorio", "adapt-inv", "pedidos", "banco", "inventario"}),
    ("Visita técnica", {"adapt-despacho", "despacho"}),
    ("Configuração e liberação do serviço",
     {"adapt-ger", "adapt-aut", "notificador", "gerencia", "autenticacao", "faturamento"}),
    ("Acompanhamento pelo painel", {"api-painel", "painel"}),
)



# ---------------------------------------------------------------- sessão 3 (implantação)
#
# Os nós de implantação podem ficar um dentro do outro. O campo `pai` registra
# o nó que contém o elemento (usado na descrição para leitor de tela), e as
# coordenadas são absolutas, como nos demais diagramas.


def modelo_implantacao() -> Diagrama:
    E = Elemento
    regras = (
        "1. Um diagrama por ambiente: o título traz o nome do sistema e o ambiente, como homologação ou produção."
        "<br>2. Nó de implantação é onde algo roda: datacenter, nuvem, rede, servidor, máquina virtual, cluster ou pod. Um nó pode ficar dentro de outro."
        "<br>3. Toda instância fica dentro do nó em que roda e repete o nome e a tecnologia do contêiner do nível 2."
        "<br>4. Quando o nó se repete, o número de cópias fica no canto, como x2."
        "<br>5. Balanceador, firewall e gateway de VPN são nós de infraestrutura, e não contêineres."
        "<br>6. Toda seta tem direção, verbo e a tecnologia entre colchetes, e o diagrama tem legenda."
    )
    return Diagrama(
        nome="modelo-c4-implantacao",
        pagina="Modelo",
        titulo="[Nome do sistema]: diagrama de implantação, ambiente de [nome do ambiente]",
        subtitulo="[Organização ou caso]. Duplique as formas (Ctrl+D ou Cmd+D) e troque os textos entre colchetes",
        largura=780, altura=1570, nivel=IMPLANTACAO,
        elementos=[
            E("local", "no", "[Datacenter ou nuvem]", "", 20, 160, 740, 560, tecnologia="[tecnologia ou região]"),
            E("infra", "infra", "[Balanceador, firewall ou gateway]", "[O que ele faz com o tráfego]",
              40, 225, 300, 118, tecnologia="[tecnologia]", pai="local"),
            E("servidor", "no", "[Servidor, máquina virtual ou pod]", "", 40, 430, 300, 285,
              tecnologia="[tecnologia]", pai="local", replicas="x[n]"),
            E("instancia", "instancia", "[Contêiner do nível 2]", "[O que ele faz, em uma frase]",
              55, 520, 260, 120, tecnologia="[tecnologia]", pai="servidor"),
            E("servidor-banco", "no", "[Servidor de banco]", "", 440, 430, 300, 285,
              tecnologia="[tecnologia]", pai="local"),
            E("banco", "instancia-banco", "[Banco ou fila do nível 2]", "[O que guarda]",
              455, 520, 270, 140, tecnologia="[tecnologia]", pai="servidor-banco"),
            E("externo", "externo", "[Nome do sistema externo]", "[Quem mantém e para que serve]",
              40, 810, 300, 100),
        ],
        relacoes=[
            Relacao("infra", "instancia", "[Verbo] para", (0.45, 1), (0.5, 0), tecnologia="HTTPS",
                    rotulo_em=(185, 386)),
            Relacao("instancia", "banco", "[Verbo] em", (1, 0.5), (0, 0.4), tecnologia="SQL", quebra=10,
                    rotulo_em=(390, 580)),
            Relacao("instancia", "externo", "[Verbo + o que trafega] em", (0.5, 1), (0.58, 0),
                    tecnologia="JSON/HTTPS", rotulo_em=(190, 765)),
        ],
        notas=[E("regras", "nota", "Antes de entregar, confira:", regras, 20, 960, 740, 310)],
        legenda_y=1320,
    )


def reclame_aqui_implantacao() -> Diagrama:
    """Segue as tabelas de docs/sessao-03-*/exemplo-arquitetural.md e os contêineres da S2."""
    E, R = Elemento, Relacao
    return Diagrama(
        nome="reclame-aqui-implantacao",
        pagina="Produção",
        titulo="Sistema de Coordenação de Reclamações: diagrama de implantação, ambiente de produção",
        subtitulo="Tratamento de reclamações do Reclame Aqui numa operadora, infraestrutura híbrida",
        largura=1120, altura=1640, nivel=IMPLANTACAO,
        elementos=[
            E("pc", "no", "Computador do analista", "", 20, 140, 330, 300, tecnologia="Windows ou macOS"),
            E("navegador", "no", "Navegador", "", 32, 222, 306, 206, tecnologia="Chrome, Edge ou Firefox", pai="pc"),
            E("app", "instancia", "Aplicação de Atendimento", "Tela do analista e painel do gestor.",
              40, 302, 290, 116, tecnologia="Aplicação de página única no navegador", pai="navegador"),
            E("nuvem", "no", "Nuvem pública", "", 500, 140, 608, 1136, tecnologia="Região principal do provedor"),
            E("balanceador", "infra", "Balanceador de carga", "Reparte as chamadas entre as réplicas.",
              512, 205, 286, 118, tecnologia="Balanceador gerenciado", pai="nuvem"),
            E("vm-fila", "no", "Servidor de mensageria", "", 812, 205, 290, 225, tecnologia="Linux com RabbitMQ",
              pai="nuvem"),
            E("fila", "instancia-banco", "Fila de Respostas", "Guarda as respostas aprovadas.",
              822, 287, 270, 128, tecnologia="RabbitMQ", pai="vm-fila"),
            E("cluster", "no", "Cluster Kubernetes", "", 506, 565, 596, 395, tecnologia="Kubernetes gerenciado",
              pai="nuvem"),
            E("pod-api", "no", "Pod da API", "", 514, 627, 286, 208, tecnologia="Pod do Kubernetes",
              pai="cluster", replicas="x3"),
            E("api", "instancia", "API de Casos", "Registra, distribui e controla os prazos dos casos.",
              522, 707, 270, 114, tecnologia="Java e Spring Boot", pai="pod-api"),
            E("pod-int", "no", "Pod do Integrador", "", 812, 627, 290, 226, tecnologia="Pod do Kubernetes",
              pai="cluster", replicas="x1"),
            E("integrador", "instancia", "Integrador do Portal", "Busca reclamações e publica respostas.",
              822, 707, 270, 132, tecnologia="Java e Spring Boot, processo agendado", pai="pod-int"),
            E("db", "no", "Banco gerenciado", "", 512, 1035, 290, 228,
              tecnologia="PostgreSQL gerenciado pelo provedor", pai="nuvem"),
            E("banco", "instancia-banco", "Banco de Casos", "Guarda casos, prazos e respostas.",
              522, 1117, 270, 134, tecnologia="PostgreSQL", pai="db"),
            E("dc", "no", "Datacenter da operadora", "", 20, 520, 330, 425, tecnologia="Datacenter próprio"),
            E("crm", "externo", "CRM", "Cadastro de clientes e protocolos. Outra equipe.", 40, 600, 290, 104, pai="dc"),
            E("tratativa", "externo", "Sistemas de tratativa", "Sistemas das áreas que resolvem o caso.",
              40, 820, 290, 104, pai="dc"),
            E("mensagens", "externo", "Plataforma de mensagens", "Serviço contratado, na internet.", 40, 1060, 290, 100),
            E("portal", "externo", "Portal Reclame Aqui", "Portal público de reclamações, na internet.",
              822, 1310, 270, 104),
        ],
        relacoes=[
            R("app", "balanceador", "lê e atualiza os casos por", (1, 0.4), (0, 0.5), tecnologia="JSON/HTTPS",
              quebra=16, rotulo_em=(425, 305)),
            R("balanceador", "api", "reparte as chamadas entre as réplicas da", (0.3, 1), (0.3, 0), tecnologia="HTTPS",
              rotulo_em=(600, 450)),
            R("integrador", "api", "registra as reclamações e réplicas novas por", (0.5, 1), (0.6, 1),
              tecnologia="JSON/HTTPS", pontos=((957, 905), (684, 905)), rotulo_em=(820, 905)),
            R("api", "fila", "publica as respostas aprovadas em", (0.9, 0), (0.2, 1), tecnologia="AMQP",
              rotulo_em=(800, 468)),
            R("integrador", "fila", "consome as respostas a publicar de", (0.5, 0), (0.5, 1), tecnologia="AMQP",
              rotulo_em=(1000, 530)),
            R("api", "banco", "lê e grava casos, prazos e respostas em", (0.2, 1), (0.2, 0), tecnologia="SQL",
              rotulo_em=(620, 997)),
            R("integrador", "portal", "busca as reclamações novas e publica as respostas em", (0.85, 1), (0.85, 0),
              tecnologia="JSON/HTTPS", rotulo_em=(990, 1100)),
            R("api", "crm", "consulta o cliente e registra o protocolo em", (0, 0.2), (1, 0.5),
              tecnologia="JSON/HTTPS, pela VPN", quebra=16, rotulo_em=(425, 690)),
            R("api", "tratativa", "consulta a situação e abre a tratativa em", (0, 0.8), (1, 0.5),
              tecnologia="JSON/HTTPS, pela VPN", quebra=16, rotulo_em=(425, 835)),
            R("api", "mensagens", "envia contato ao consumidor por", (0.05, 1), (1, 0.5), tecnologia="JSON/HTTPS",
              quebra=16, rotulo_em=(425, 975)),
        ],
        legenda_y=1470,
    )


PASSOS_RECLAME_AQUI_IMPLANTACAO = (
    ("O computador do analista", {"pc", "navegador", "app"}),
    ("A nuvem e a API de Casos", {"nuvem", "cluster", "pod-api", "api"}),
    ("O Integrador do Portal", {"pod-int", "integrador"}),
    ("A fila e o banco", {"vm-fila", "fila", "db", "banco"}),
    ("O balanceador de carga", {"balanceador"}),
    ("O datacenter e os sistemas externos", {"dc", "crm", "tratativa", "mensagens", "portal"}),
)


def ativacao_implantacao_producao() -> Diagrama:
    """Segue as tabelas de docs/sessao-03-*/estudo-de-caso.md e os contêineres da S2."""
    E, R = Elemento, Relacao
    return Diagrama(
        nome="ativacao-rede-implantacao-producao",
        pagina="Produção",
        titulo="Sistema de Ativação de Rede: diagrama de implantação, ambiente de produção",
        subtitulo="Operadora Horizonte, site principal no datacenter próprio e contingência na nuvem",
        largura=1120, altura=1940, nivel=IMPLANTACAO,
        elementos=[
            E("estacao", "no", "Estação do NOC", "", 20, 140, 330, 300, tecnologia="Windows"),
            E("navegador", "no", "Navegador", "", 32, 222, 306, 206, tecnologia="Chrome ou Edge", pai="estacao"),
            E("painel", "instancia", "Painel de Ativação", "Tela do analista do NOC e do gestor de ativação.",
              40, 302, 290, 116, tecnologia="Aplicação de página única no navegador", pai="navegador"),
            E("dc", "no", "Datacenter da operadora", "", 380, 140, 728, 1130,
              tecnologia="Site principal, datacenter próprio"),
            E("rede-app", "no", "Rede de aplicações", "", 392, 205, 704, 520, tecnologia="Sub-rede interna",
              pai="dc"),
            E("balanceador", "infra", "Balanceador interno", "Reparte as chamadas entre as réplicas.",
              804, 270, 286, 118, tecnologia="Balanceador de carga", pai="rede-app"),
            E("vm-db", "no", "Servidor de banco primário", "", 404, 465, 290, 255,
              tecnologia="Máquina virtual com PostgreSQL", pai="rede-app"),
            E("banco", "instancia-banco", "Banco de Ativações", "Primário: recebe todas as gravações.",
              414, 576, 260, 134, tecnologia="PostgreSQL", pai="vm-db"),
            E("vm-orq", "no", "Servidor de aplicação", "", 800, 465, 290, 255,
              tecnologia="Máquina virtual Linux", pai="rede-app", replicas="x2"),
            E("orquestrador", "instancia", "Orquestrador de Ativação", "Conduz cada ativação pelas etapas.",
              820, 576, 260, 132, tecnologia="Java e Spring Boot", pai="vm-orq"),
            E("corp", "externo", "Sistemas corporativos",
              "Pedidos, inventário, despacho, autenticação e faturamento. Outras equipes.", 404, 850, 286, 124, pai="dc"),
            E("firewall", "infra", "Firewall interno", "Só deixa passar a API do fornecedor.",
              804, 850, 286, 104, tecnologia="Firewall", pai="dc"),
            E("rede-ger", "no", "Rede de gerência", "", 792, 1040, 304, 210, tecnologia="Sub-rede isolada", pai="dc"),
            E("gerencia", "externo", "Gerência de Rede", "Configura OLTs e modens. Software do fornecedor.",
              804, 1120, 286, 104, pai="rede-ger"),
            E("vpn-dc", "infra", "Gateway de VPN", "Ponta da VPN no datacenter.",
              404, 1130, 286, 104, tecnologia="VPN IPsec", pai="dc"),
            E("nuvem", "no", "Nuvem pública", "", 20, 1340, 1088, 390, tecnologia="Site de contingência"),
            E("vpn-nuvem", "infra", "Gateway de VPN", "Ponta da VPN na nuvem.",
              404, 1405, 286, 118, tecnologia="VPN gerenciada do provedor", pai="nuvem"),
            E("vm-orq-cont", "no", "Servidor de contingência", "", 32, 1405, 330, 262,
              tecnologia="Máquina virtual Linux", pai="nuvem", replicas="x1"),
            E("orq-cont", "instancia", "Orquestrador de Ativação", "Em espera: assume as chamadas no failover.",
              52, 1485, 270, 140, tecnologia="Java e Spring Boot", pai="vm-orq-cont"),
            E("vm-db-rep", "no", "Servidor de banco réplica", "", 792, 1405, 304, 250,
              tecnologia="Máquina virtual com PostgreSQL", pai="nuvem"),
            E("banco-rep", "instancia-banco", "Banco de Ativações", "Réplica: vira primário no failover.",
              809, 1485, 270, 134, tecnologia="PostgreSQL", pai="vm-db-rep"),
        ],
        relacoes=[
            R("painel", "balanceador", "consulta as ativações e pede reenvios por", (1, 0.3), (0, 0.5),
              tecnologia="JSON/HTTPS", rotulo_em=(600, 333)),
            R("balanceador", "orquestrador", "reparte as chamadas entre as réplicas do", (0.5, 1), (0.5, 0),
              tecnologia="HTTPS", rotulo_em=(947, 429)),
            R("orquestrador", "banco", "lê e grava em", (0, 0.5), (1, 0.5), tecnologia="SQL", quebra=10,
              rotulo_em=(747, 643)),
            R("orquestrador", "corp", "integra pedidos, visitas, credenciais e cobrança com", (0.1, 1), (0.8, 0),
              tecnologia="JSON/HTTPS", rotulo_em=(735, 800)),
            R("orquestrador", "firewall", "envia a configuração da porta e do modem por", (0.6, 1), (0.6, 0),
              tecnologia="API do fornecedor", rotulo_em=(990, 800)),
            R("firewall", "gerencia", "repassa o tráfego liberado para", (0.5, 1), (0.5, 0),
              tecnologia="API do fornecedor", rotulo_em=(947, 997)),
            R("vpn-dc", "vpn-nuvem", "liga o datacenter à nuvem por", (0.5, 1), (0.5, 0), tecnologia="VPN IPsec",
              rotulo_em=(547, 1305)),
            R("banco", "banco-rep", "copia cada gravação, sem esperar a réplica, para", (0, 0.5), (0.5, 1),
              tecnologia="replicação do PostgreSQL, pela VPN", quebra=20, pontos=((365, 643), (365, 1700), (944, 1700)),
              rotulo_em=(275, 930)),
            R("painel", "orq-cont", "chama, no failover, o", (0.5, 1), (0.5, 0), tecnologia="JSON/HTTPS",
              rotulo_em=(185, 760)),
            R("orq-cont", "banco-rep", "lê e grava, depois do failover, em", (1, 0.6), (0, 0.6), tecnologia="SQL",
              rotulo_em=(560, 1565)),
        ],
        legenda_y=1780,
    )


PASSOS_ATIVACAO_IMPLANTACAO = (
    ("A estação do NOC", {"estacao", "navegador", "painel"}),
    ("O datacenter e o orquestrador", {"dc", "rede-app", "vm-orq", "orquestrador"}),
    ("O balanceador e o banco primário", {"balanceador", "vm-db", "banco"}),
    ("O firewall e os sistemas de outras equipes", {"corp", "firewall", "rede-ger", "gerencia"}),
    ("A ligação com a nuvem", {"vpn-dc", "nuvem", "vpn-nuvem"}),
    ("A contingência na nuvem", {"vm-orq-cont", "orq-cont", "vm-db-rep", "banco-rep"}),
)


def ativacao_implantacao_homologacao() -> Diagrama:
    """Segue a comparação entre ambientes de docs/sessao-03-*/estudo-de-caso.md."""
    E, R = Elemento, Relacao
    return Diagrama(
        nome="ativacao-rede-implantacao-homologacao",
        pagina="Homologação",
        titulo="Sistema de Ativação de Rede: diagrama de implantação, ambiente de homologação",
        subtitulo="Operadora Horizonte, mesmos contêineres da produção, sem réplicas nem contingência",
        largura=780, altura=1510, nivel=IMPLANTACAO,
        elementos=[
            E("estacao", "no", "Estação do NOC", "", 20, 160, 330, 300, tecnologia="Windows"),
            E("navegador", "no", "Navegador", "", 32, 242, 306, 206, tecnologia="Chrome ou Edge", pai="estacao"),
            E("painel", "instancia", "Painel de Ativação", "Tela do analista do NOC e do gestor de ativação.",
              40, 322, 290, 116, tecnologia="Aplicação de página única no navegador", pai="navegador"),
            E("dc", "no", "Datacenter da operadora", "", 20, 540, 740, 660, tecnologia="Datacenter próprio"),
            E("rede-hom", "no", "Rede de homologação", "", 32, 605, 716, 580, tecnologia="Sub-rede interna",
              pai="dc"),
            E("vm-orq", "no", "Servidor de aplicação", "", 44, 670, 290, 255,
              tecnologia="Máquina virtual Linux", pai="rede-hom", replicas="x1"),
            E("orquestrador", "instancia", "Orquestrador de Ativação", "Conduz cada ativação pelas etapas.",
              59, 781, 260, 132, tecnologia="Java e Spring Boot", pai="vm-orq"),
            E("vm-db", "no", "Servidor de banco", "", 444, 670, 290, 255,
              tecnologia="Máquina virtual com PostgreSQL", pai="rede-hom"),
            E("banco", "instancia-banco", "Banco de Ativações", "Dados de teste, sem réplica.",
              459, 781, 260, 134, tecnologia="PostgreSQL", pai="vm-db"),
            E("corp", "externo", "Sistemas corporativos de homologação", "Ambientes de teste das outras equipes.",
              44, 1040, 290, 124, pai="rede-hom"),
            E("simulador", "externo", "Simulador da Gerência de Rede",
              "Responde como a gerência, sem configurar equipamento.", 444, 1040, 290, 124, pai="rede-hom"),
        ],
        relacoes=[
            R("painel", "orquestrador", "consulta as ativações e pede reenvios por", (0.5, 1), (0.5, 0),
              tecnologia="JSON/HTTPS", rotulo_em=(189, 500)),
            R("orquestrador", "banco", "lê e grava em", (1, 0.5), (0, 0.5), tecnologia="SQL", quebra=10,
              rotulo_em=(389, 847)),
            R("orquestrador", "corp", "integra pedidos, visitas, credenciais e cobrança com", (0.5, 1), (0.5, 0),
              tecnologia="JSON/HTTPS", rotulo_em=(189, 978)),
            R("orquestrador", "simulador", "envia a configuração da porta e do modem para", (0.9, 1), (0.3, 0),
              tecnologia="API do fornecedor", rotulo_em=(430, 978)),
        ],
        legenda_y=1250,
    )


def contratacao_implantacao_homologacao() -> Diagrama:
    """Segue as tabelas do exercício 1 de docs/sessao-03-*/exercicios.md."""
    E, R = Elemento, Relacao
    return Diagrama(
        nome="contratacao-implantacao-homologacao",
        pagina="Homologação",
        titulo="Sistema de Contratação de Banda Larga: diagrama de implantação, ambiente de homologação",
        subtitulo="Operadora Horizonte, exercício 1 da sessão 3",
        largura=1120, altura=1720, nivel=IMPLANTACAO, fonte_maior=True,
        elementos=[
            E("pc", "no", "Computador do cliente", "", 20, 140, 330, 300, tecnologia="Computador ou celular"),
            E("navegador", "no", "Navegador", "", 32, 222, 306, 206, tecnologia="Qualquer navegador atual", pai="pc"),
            E("loja", "instancia", "Loja On-line", "Página da contratação.",
              40, 302, 290, 116, tecnologia="Aplicação de página única no navegador", pai="navegador"),
            E("dc", "no", "Datacenter da operadora", "", 20, 520, 330, 215, tecnologia="Datacenter próprio"),
            E("inventario", "externo", "Inventário de Rede", "Ambiente de homologação da outra equipe.",
              40, 600, 290, 104, pai="dc"),
            E("biro", "externo", "Birô de Crédito", "Ambiente de testes da empresa contratada.", 40, 945, 290, 104),
            E("nuvem", "no", "Nuvem pública", "", 500, 140, 608, 1335, tecnologia="Região principal do provedor"),
            E("balanceador", "infra", "Balanceador de carga", "Recebe o HTTPS da internet.",
              512, 205, 286, 104, tecnologia="Balanceador gerenciado", pai="nuvem"),
            E("cluster", "no", "Cluster Kubernetes de homologação", "", 506, 400, 596, 630,
              tecnologia="Kubernetes gerenciado", pai="nuvem"),
            E("pod-api", "no", "Pod da API", "", 514, 462, 286, 210, tecnologia="Pod do Kubernetes",
              pai="cluster", replicas="x1"),
            E("api", "instancia", "API de Contratação", "Recebe as propostas e coordena a venda.",
              527, 545, 260, 114, tecnologia="Java e Spring Boot", pai="pod-api"),
            E("pod-portal", "no", "Pod do Portal", "", 812, 462, 286, 210, tecnologia="Pod do Kubernetes",
              pai="cluster", replicas="x1"),
            E("portal", "instancia", "Portal de Vendas", "Tela em que o vendedor registra a contratação.",
              825, 545, 260, 114, tecnologia="Aplicação web", pai="pod-portal"),
            E("pod-worker", "no", "Pod do Worker", "", 812, 800, 286, 210, tecnologia="Pod do Kubernetes",
              pai="cluster", replicas="x1"),
            E("worker", "instancia", "Worker de Integrações", "Consulta o birô fora do fluxo da venda.",
              825, 883, 260, 120, tecnologia="Java e Spring Boot", pai="pod-worker"),
            E("vm-dados", "no", "Máquina virtual de dados", "", 506, 1250, 596, 216,
              tecnologia="Linux com RabbitMQ e PostgreSQL", pai="nuvem"),
            E("fila", "instancia-banco", "Fila de Pendências", "Pedidos de análise de crédito.",
              527, 1312, 260, 140, tecnologia="RabbitMQ", pai="vm-dados"),
            E("banco", "instancia-banco", "Banco de Propostas", "Propostas e situação de cada uma.",
              825, 1312, 260, 140, tecnologia="PostgreSQL", pai="vm-dados"),
        ],
        relacoes=[
            R("loja", "balanceador", "envia as propostas para", (1, 0.4), (0, 0.5), tecnologia="JSON/HTTPS",
              quebra=16, rotulo_em=(425, 305)),
            R("balanceador", "portal", "encaminha o acesso dos vendedores para", (1, 0.6), (0.5, 0),
              tecnologia="HTTPS", rotulo_em=(900, 355)),
            R("balanceador", "api", "encaminha as propostas da loja para", (0.3, 1), (0.27, 0),
              tecnologia="JSON/HTTPS", rotulo_em=(600, 355)),
            R("portal", "api", "envia as propostas para", (0.3, 1), (0.66, 1), tecnologia="JSON/HTTPS",
              pontos=((903, 750), (699, 750)), rotulo_em=(850, 750)),
            R("api", "fila", "publica os pedidos de análise de crédito em", (0.3, 1), (0.3, 0), tecnologia="AMQP",
              rotulo_em=(605, 860)),
            R("worker", "fila", "consome os pedidos de análise de crédito de", (0.1, 1), (0.85, 0),
              tecnologia="AMQP", rotulo_em=(720, 1190)),
            R("api", "banco", "lê e grava propostas em", (0.85, 1), (0.15, 0), tecnologia="SQL",
              rotulo_em=(720, 930)),
            R("worker", "banco", "atualiza a situação da proposta em", (0.5, 1), (0.5, 0), tecnologia="SQL",
              rotulo_em=(955, 1150)),
            R("api", "inventario", "consulta a cobertura em", (0, 0.3), (1, 0.5), tecnologia="JSON/HTTPS, pela VPN",
              quebra=16, rotulo_em=(425, 615)),
            R("worker", "biro", "consulta a pontuação de crédito em", (0, 0.95), (1, 0.5), tecnologia="JSON/HTTPS",
              quebra=16, rotulo_em=(425, 997)),
        ],
        legenda_y=1525,
    )


def contratacao_implantacao_producao() -> Diagrama:
    """Segue as tabelas e a resposta do exercício 2 de docs/sessao-03-*/exercicios.md."""
    E, R = Elemento, Relacao
    return Diagrama(
        nome="contratacao-implantacao-producao",
        pagina="Produção",
        titulo="Sistema de Contratação de Banda Larga: diagrama de implantação, ambiente de produção",
        subtitulo="Operadora Horizonte, exercício 2 da sessão 3",
        largura=1120, altura=2900, nivel=IMPLANTACAO, fonte_maior=True,
        elementos=[
            E("pc", "no", "Computador do cliente", "", 20, 140, 330, 300, tecnologia="Computador ou celular"),
            E("navegador", "no", "Navegador", "", 32, 222, 306, 206, tecnologia="Qualquer navegador atual", pai="pc"),
            E("loja", "instancia", "Loja On-line", "Página da contratação.",
              40, 302, 290, 116, tecnologia="Aplicação de página única no navegador", pai="navegador"),
            E("biro", "externo", "Birô de Crédito", "Empresa contratada, na internet.", 40, 1330, 290, 104),
            E("nuvem", "no", "Nuvem pública", "", 500, 140, 608, 2230, tecnologia="Região principal do provedor"),
            E("rede-pub", "no", "Sub-rede pública (DMZ)", "", 506, 200, 596, 430, tecnologia="Sub-rede",
              pai="nuvem"),
            E("waf", "infra", "Firewall de aplicação web", "Barra requisições maliciosas.",
              518, 262, 286, 136, tecnologia="Firewall gerenciado", pai="rede-pub"),
            E("balanceador", "infra", "Balanceador de carga", "Reparte as chamadas entre as réplicas.",
              518, 503, 286, 114, tecnologia="Balanceador gerenciado", pai="rede-pub"),
            E("rede-app", "no", "Sub-rede de aplicações", "", 506, 705, 596, 725, tecnologia="Sub-rede privada",
              pai="nuvem"),
            E("cluster", "no", "Cluster Kubernetes de produção", "", 512, 767, 584, 648,
              tecnologia="Kubernetes gerenciado, nós em duas zonas de disponibilidade", pai="rede-app"),
            E("pod-api", "no", "Pod da API", "", 520, 847, 282, 210, tecnologia="Pod do Kubernetes",
              pai="cluster", replicas="x4"),
            E("api", "instancia", "API de Contratação", "Recebe as propostas e coordena a venda.",
              531, 930, 260, 114, tecnologia="Java e Spring Boot", pai="pod-api"),
            E("pod-portal", "no", "Pod do Portal", "", 810, 847, 282, 210, tecnologia="Pod do Kubernetes",
              pai="cluster", replicas="x2"),
            E("portal", "instancia", "Portal de Vendas", "Tela em que o vendedor registra a contratação.",
              821, 930, 260, 114, tecnologia="Aplicação web", pai="pod-portal"),
            E("pod-worker", "no", "Pod do Worker", "", 810, 1185, 282, 210, tecnologia="Pod do Kubernetes",
              pai="cluster", replicas="x2"),
            E("worker", "instancia", "Worker de Integrações", "Consulta o birô fora do fluxo da venda.",
              821, 1268, 260, 120, tecnologia="Java e Spring Boot", pai="pod-worker"),
            E("rede-dados", "no", "Sub-rede de dados", "", 506, 1600, 596, 620, tecnologia="Sub-rede privada",
              pai="nuvem"),
            E("vm-fila", "no", "Máquinas de mensageria", "", 518, 1662, 286, 258,
              tecnologia="Linux com RabbitMQ em cluster", pai="rede-dados", replicas="x3"),
            E("fila", "instancia-banco", "Fila de Pendências", "Pedidos de análise de crédito.",
              531, 1772, 260, 140, tecnologia="RabbitMQ", pai="vm-fila"),
            E("db-a", "no", "Banco primário", "", 812, 1662, 284, 228,
              tecnologia="PostgreSQL gerenciado, zona A", pai="rede-dados"),
            E("banco", "instancia-banco", "Banco de Propostas", "Primário: leituras e gravações.",
              824, 1742, 260, 140, tecnologia="PostgreSQL", pai="db-a"),
            E("db-b", "no", "Banco em espera", "", 812, 1970, 284, 230,
              tecnologia="PostgreSQL gerenciado, zona B", pai="rede-dados"),
            E("banco-b", "instancia-banco", "Banco de Propostas", "Em espera: assume no failover.",
              824, 2050, 260, 140, tecnologia="PostgreSQL", pai="db-b"),
            E("vpn-nuvem", "infra", "Gateway de VPN", "Ponta da VPN na nuvem.",
              518, 2240, 286, 118, tecnologia="VPN gerenciada do provedor", pai="nuvem"),
            E("dc", "no", "Datacenter da operadora", "", 20, 2440, 1088, 220, tecnologia="Datacenter próprio"),
            E("inventario", "externo", "Inventário de Rede", "Cobertura e portas livres. Outra equipe.",
              40, 2520, 290, 104, pai="dc"),
            E("vpn-dc", "infra", "Gateway de VPN", "Ponta da VPN no datacenter.",
              518, 2520, 286, 104, tecnologia="VPN IPsec", pai="dc"),
        ],
        relacoes=[
            R("loja", "waf", "envia as propostas para", (1, 0.4), (0, 0.4), tecnologia="JSON/HTTPS", quebra=16,
              rotulo_em=(425, 305)),
            R("waf", "balanceador", "repassa as requisições filtradas para", (0.5, 1), (0.5, 0), tecnologia="HTTPS",
              rotulo_em=(661, 450)),
            R("balanceador", "portal", "encaminha o acesso dos vendedores para", (1, 0.6), (0.5, 0),
              tecnologia="HTTPS", rotulo_em=(900, 667)),
            R("balanceador", "api", "reparte as propostas entre as réplicas da", (0.3, 1), (0.27, 0),
              tecnologia="JSON/HTTPS", rotulo_em=(600, 667)),
            R("portal", "api", "envia as propostas para", (0.3, 1), (0.64, 1), tecnologia="JSON/HTTPS",
              pontos=((899, 1135), (697, 1135)), rotulo_em=(862, 1135)),
            R("api", "fila", "publica os pedidos de análise de crédito em", (0.3, 1), (0.3, 0), tecnologia="AMQP",
              rotulo_em=(609, 1240)),
            R("worker", "fila", "consome os pedidos de análise de crédito de", (0.1, 1), (0.85, 0),
              tecnologia="AMQP", rotulo_em=(722, 1540)),
            R("api", "banco", "lê e grava propostas em", (0.85, 1), (0.15, 0), tecnologia="SQL",
              rotulo_em=(712, 1310)),
            R("worker", "banco", "atualiza a situação da proposta em", (0.5, 1), (0.5, 0), tecnologia="SQL",
              rotulo_em=(955, 1490)),
            R("banco", "banco-b", "copia cada gravação para", (0.5, 1), (0.5, 0), tecnologia="replicação síncrona",
              rotulo_em=(955, 1930)),
            R("api", "inventario", "consulta a cobertura em", (0, 0.5), (1, 0.5), tecnologia="JSON/HTTPS, pela VPN",
              quebra=16, pontos=((480, 987), (480, 2572)), rotulo_em=(405, 1740)),
            R("vpn-nuvem", "vpn-dc", "liga a nuvem ao datacenter por", (0.5, 1), (0.5, 0), tecnologia="VPN IPsec",
              rotulo_em=(661, 2405)),
            R("worker", "biro", "consulta a pontuação de crédito em", (0, 0.95), (1, 0.5), tecnologia="JSON/HTTPS",
              quebra=16, rotulo_em=(405, 1382)),
        ],
        legenda_y=2710,
    )


DIAGRAMAS = (
    (modelo_nivel_1, reclame_aqui, reclamacoes_exercicio_1, ativacao_rede, contratacao_banda_larga)
    + (modelo_nivel_2, modelo_nivel_3, contratacao_conteineres, contratacao_componentes)
    + (reclame_aqui_conteineres, ativacao_conteineres, ativacao_componentes)
    + (modelo_implantacao, reclame_aqui_implantacao, ativacao_implantacao_producao, ativacao_implantacao_homologacao)
    + (contratacao_implantacao_homologacao, contratacao_implantacao_producao)
    + tuple((lambda n=n: passo(reclame_aqui_implantacao, PASSOS_RECLAME_AQUI_IMPLANTACAO, "reclame-aqui-implantacao", n))
            for n in range(1, len(PASSOS_RECLAME_AQUI_IMPLANTACAO) + 1))
    + tuple((lambda n=n: passo(ativacao_implantacao_producao, PASSOS_ATIVACAO_IMPLANTACAO, "ativacao-rede-implantacao", n))
            for n in range(1, len(PASSOS_ATIVACAO_IMPLANTACAO) + 1))
    + tuple((lambda n=n: passo(reclame_aqui_conteineres, PASSOS_RECLAME_AQUI_CONTEINERES, "reclame-aqui-conteineres", n))
            for n in range(1, len(PASSOS_RECLAME_AQUI_CONTEINERES) + 1))
    + tuple((lambda n=n: passo(ativacao_componentes, PASSOS_ATIVACAO_COMPONENTES, "ativacao-rede-componentes", n))
            for n in range(1, len(PASSOS_ATIVACAO_COMPONENTES) + 1))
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
