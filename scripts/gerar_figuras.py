"""Gera as figuras SVG da S1 em docs/assets/images/.

    python scripts/gerar_figuras.py

Cada figura é descrita uma vez neste arquivo. Para mudar um texto ou uma posição,
edite a figura aqui e rode o script de novo.
"""
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parents[1] / "docs" / "assets" / "images"

STYLE = """
    <style>
      .zone { fill: #2E7D32; font: 700 14px Arial, sans-serif; letter-spacing: 0.8px; }
      .sub { fill: #425466; font: 400 14px Arial, sans-serif; }
      .t { fill: #16243A; font: 700 16px Arial, sans-serif; }
      .d { fill: #425466; font: 400 14px Arial, sans-serif; }
      .w { fill: #FFFFFF; font: 700 16px Arial, sans-serif; }
      .wd { fill: #FFFFFF; font: 400 14px Arial, sans-serif; }
      .ws { fill: #DCE8F5; font: 400 13px Arial, sans-serif; }
      .lk { fill: #16243A; font: 700 14px Arial, sans-serif; }
      .n { fill: #FFFFFF; font: 700 14px Arial, sans-serif; }
      .big { fill: #FFFFFF; font: 700 30px Arial, sans-serif; }
      .x { fill: #B3261E; font: 700 14px Arial, sans-serif; }
      .card { fill: #FFFFFF; stroke: #16243A; stroke-width: 2; }
      .bound { fill: #F5FAF5; stroke: #81C784; stroke-width: 2.5; stroke-dasharray: 10 6; }
      .pill { fill: #FFFFFF; stroke: #425466; stroke-width: 2; }
    </style>"""

DEFS = """
    <marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#16243A"/></marker>
    <marker id="g" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#2E7D32"/></marker>"""

PESSOA, ESCOPO, EXTERNO, VERDE, ESCURO = "#083F75", "#1061B0", "#8C8496", "#2E7D32", "#16243A"


class Fig:
    def __init__(self, w, h, title, desc):
        self.w, self.h, self.title, self.desc, self.parts = w, h, title, desc, []

    def add(self, s):
        self.parts.append(s)

    def text(self, x, y, s, cls, anchor="start"):
        a = f' text-anchor="{anchor}"' if anchor != "start" else ""
        self.add(f'<text x="{x}" y="{y}" class="{cls}"{a}>{escape(s)}</text>')

    def lines(self, x, y, items, cls, anchor="start", step=20):
        for i, s in enumerate(items):
            self.text(x, y + i * step, s, cls, anchor)

    def bound(self, x, y, w, h, zone, sub=None):
        self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" class="bound"/>')
        self.text(x + 22, y + 30, zone, "zone")
        if sub:
            self.text(x + 22, y + 52, sub, "sub")

    def card(self, x, y, w, h, title, desc=(), accent=ESCURO, badge=None):
        self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" class="card"/>')
        self.add(f'<rect x="{x}" y="{y}" width="10" height="{h}" rx="4" fill="{accent}"/>')
        tx = x + 26
        if badge is not None:
            self.badge(x + 38, y + 28, badge)
            tx = x + 60
        self.text(tx, y + 34, title, "t")
        self.lines(x + 26, y + 58, desc, "d")

    def solid(self, x, y, w, h, fill, title, desc=(), tipo=None, rx=12):
        self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}"/>')
        cx = x + w / 2
        titles = title if isinstance(title, (list, tuple)) else [title]
        n = len(titles) + len(desc) + (1 if tipo else 0)
        yy = y + 30 if n > 1 else y + h / 2 + 6
        for i, s in enumerate(titles):
            self.text(cx, yy + i * 20, s, "w", "middle")
        yy += (len(titles) - 1) * 20
        if tipo:
            self.text(cx, yy + 20, tipo, "ws", "middle")
            yy += 20
        self.lines(cx, yy + 24, desc, "wd", "middle")

    def person(self, cx, y, w, h, title, desc=()):
        r = 20
        self.add(f'<circle cx="{cx}" cy="{y + r}" r="{r}" fill="{PESSOA}"/>')
        top = y + 2 * r - 4
        self.solid(cx - w / 2, top, w, h, PESSOA, title, desc, "[Pessoa]", rx=22)

    def badge(self, x, y, n, fill=ESCURO, cor=None):
        """Selo numerado. `cor` troca o branco do número (selo claro sobre faixa colorida)."""
        self.add(f'<circle cx="{x}" cy="{y}" r="14" fill="{fill}"/>')
        if cor is None:
            self.text(x, y + 5, str(n), "n", "middle")
        else:
            self.add(f'<text x="{x}" y="{y + 5}" text-anchor="middle" '
                     f'style="fill:{cor};font:700 14px Arial, sans-serif">{n}</text>')

    def arrow(self, x1, y1, x2, y2, label=None, lx=None, ly=None, dashed=False, color=ESCURO, anchor="middle"):
        dash = ' stroke-dasharray="7 5"' if dashed else ""
        m = "g" if color == VERDE else "a"
        self.add(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="2.5"{dash} marker-end="url(#{m})"/>')
        if label:
            labels = label if isinstance(label, (list, tuple)) else [label]
            lx = (x1 + x2) / 2 if lx is None else lx
            ly = (y1 + y2) / 2 - 8 if ly is None else ly
            self.lines(lx, ly, labels, "lk", anchor, step=18)

    def cylinder(self, cx, y, w, h, fill, label):
        rx, ry = w / 2, 10
        self.add(f'<path d="M{cx - rx} {y + ry} V{y + h - ry} A{rx} {ry} 0 0 0 {cx + rx} {y + h - ry} V{y + ry}" fill="{fill}"/>')
        self.add(f'<ellipse cx="{cx}" cy="{y + ry}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="#FFFFFF" stroke-width="1.5"/>')
        self.text(cx, y + h / 2 + 10, label, "wd", "middle")

    def save(self, name):
        body = "\n  ".join(self.parts)
        svg = (
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" viewBox="0 0 {self.w} {self.h}" '
            f'role="img" aria-labelledby="title desc">\n'
            f'  <title id="title">{escape(self.title)}</title>\n'
            f'  <desc id="desc">{escape(self.desc)}</desc>\n'
            f"  <defs>{STYLE}{DEFS}\n  </defs>\n"
            f'  <rect width="{self.w}" height="{self.h}" fill="#FFFFFF"/>\n  {body}\n</svg>\n'
        )
        (OUT / name).write_text(svg, encoding="utf-8")


# 1. Espaço do problema e espaço da solução -------------------------------
f = Fig(1100, 560, "Espaço do problema e espaço da solução",
        "À esquerda, o espaço do problema reúne quem sofre a dificuldade, a consequência e a medida. "
        "À direita, o espaço da solução reúne funcionalidade, integração e tecnologia. "
        "No centro, o diagrama de contexto do C4 fica na fronteira entre os dois. "
        "Na parte inferior, o problema leva ao parágrafo do problema da sessão 1 e a solução leva à lista de decisões da sessão 2.")
f.bound(30, 24, 400, 400, "ESPAÇO DO PROBLEMA", "o mundo do negócio, nas palavras dele")
f.card(56, 96, 348, 92, "Quem sofre", ["o gestor de ativação não vê", "em que etapa o pedido parou"], VERDE, 1)
f.card(56, 204, 348, 92, "Consequência", ["serviço ativado com atraso", "gera reclamação do cliente"], VERDE, 2)
f.card(56, 312, 348, 92, "Medida", ["serviço ativo em até 4 horas", "depois da instalação"], VERDE, 3)
f.bound(670, 24, 400, 400, "ESPAÇO DA SOLUÇÃO", "escolhas sobre a máquina")
f.card(696, 96, 348, 92, "Funcionalidade", ["painel com os pedidos", "ordenados por vencimento"], ESCOPO)
f.card(696, 204, 348, 92, "Integração", ["mensageria com a", "Gerência de Rede"], ESCOPO)
f.card(696, 312, 348, 92, "Tecnologia", ["API em Java,", "banco PostgreSQL"], ESCOPO)
f.text(550, 60, "FRONTEIRA", "zone", "middle")
f.add('<line x1="550" y1="74" x2="550" y2="410" stroke="#81C784" stroke-width="2.5" stroke-dasharray="6 6"/>')
f.solid(452, 140, 196, 190, VERDE, ["Diagrama de", "contexto C4"], ["mostra pessoas e", "sistemas do problema", "e trata o sistema", "como uma caixa"])
f.arrow(430, 235, 448, 235)
f.arrow(670, 235, 652, 235)
f.arrow(230, 424, 230, 466, color=VERDE)
f.arrow(870, 424, 870, 466, dashed=True)
f.add('<rect x="56" y="470" width="348" height="64" rx="32" fill="#2E7D32"/>')
f.text(230, 498, "Parágrafo do problema", "w", "middle")
f.text(230, 520, "sem tecnologia · sessão 1", "wd", "middle")
f.add('<rect x="696" y="470" width="348" height="64" rx="32" class="pill"/>')
f.text(870, 498, "Lista de decisões guardada", "lk", "middle")
f.text(870, 520, "aberta na sessão 2", "d", "middle")
f.save("s1-espaco-problema-solucao.svg")

# 2. Quatro níveis do C4 ---------------------------------------------------
f = Fig(1100, 500, "Quatro níveis de zoom do modelo C4",
        "Quatro cartões lado a lado mostram o mesmo sistema cada vez mais de perto. "
        "No nível 1, o sistema é uma caixa com pessoas e sistemas externos ao redor. "
        "No nível 2, a caixa se abre em aplicação web, API e banco de dados. "
        "No nível 3, a API se abre em componentes. No nível 4, um componente aparece como classes. "
        "Na base, o nível 1 é marcado como sessão 1, os níveis 2 e 3 como sessão 2 e o nível 4 como gerado por ferramenta.")
xs = [30, 300, 570, 840]
titles = [("1 · Contexto", ["quem usa e com quem", "o sistema conversa"]),
          ("2 · Contêineres", ["aplicações e bancos", "que formam o sistema"]),
          ("3 · Componentes", ["como um contêiner", "se divide por dentro"]),
          ("4 · Código", ["classes e tabelas", "de um componente"])]
for i, x in enumerate(xs):
    hl = i == 0
    f.add(f'<rect x="{x}" y="24" width="230" height="380" rx="16" class="bound"' +
          (' style="fill:#E8F5E9;stroke:#2E7D32;stroke-dasharray:none"' if hl else "") + "/>")
    f.text(x + 18, 56, titles[i][0], "t")
    f.lines(x + 18, 80, titles[i][1], "d")
    if i < 3:
        f.arrow(x + 230, 250, x + 268, 250)
        f.text(x + 250, 236, "zoom", "lk", "middle")
# nível 1
x = 30
f.add(f'<circle cx="{x + 115}" cy="138" r="12" fill="{PESSOA}"/>')
f.add(f'<rect x="{x + 85}" y="148" width="60" height="30" rx="14" fill="{PESSOA}"/>')
f.arrow(x + 115, 180, x + 115, 214)
f.solid(x + 45, 218, 140, 64, ESCOPO, "Sistema")
f.arrow(x + 115, 284, x + 60, 326)
f.arrow(x + 115, 284, x + 170, 326)
f.solid(x + 15, 330, 90, 46, EXTERNO, "Externo")
f.solid(x + 125, 330, 90, 46, EXTERNO, "Externo")
# nível 2
x = 300
f.add(f'<rect x="{x + 15}" y="120" width="200" height="262" rx="12" fill="none" stroke="{ESCOPO}" stroke-width="2" stroke-dasharray="6 4"/>')
f.text(x + 30, 142, "Sistema", "lk")
f.solid(x + 40, 156, 150, 52, ESCOPO, "Aplicação web")
f.arrow(x + 115, 210, x + 115, 236)
f.solid(x + 40, 240, 150, 52, ESCOPO, "API")
f.arrow(x + 115, 294, x + 115, 314)
f.cylinder(x + 115, 318, 120, 56, ESCOPO, "Banco")
# nível 3
x = 570
f.add(f'<rect x="{x + 15}" y="120" width="200" height="262" rx="12" fill="none" stroke="{ESCOPO}" stroke-width="2" stroke-dasharray="6 4"/>')
f.text(x + 30, 142, "API", "lk")
for j, nome in enumerate(["Pedidos", "Reserva", "Configuração"]):
    f.add(f'<rect x="{x + 40}" y="{158 + j * 72}" width="150" height="54" rx="10" fill="#5A9BD8"/>')
    f.text(x + 115, 191 + j * 72, nome, "w", "middle")
# nível 4
x = 840
for j, (nome, attrs) in enumerate([("Pedido", ["+ id", "+ prazo"]), ("Ativação", ["+ porta", "+ situação"])]):
    y = 132 + j * 128
    f.add(f'<rect x="{x + 40}" y="{y}" width="150" height="104" rx="4" class="card"/>')
    f.add(f'<line x1="{x + 40}" y1="{y + 32}" x2="{x + 190}" y2="{y + 32}" stroke="{ESCURO}" stroke-width="2"/>')
    f.text(x + 115, y + 22, nome, "lk", "middle")
    f.lines(x + 56, y + 56, attrs, "d")
f.add(f'<line x1="{x + 115}" y1="236" x2="{x + 115}" y2="260" stroke="{ESCURO}" stroke-width="2"/>')
# faixas de sessão
f.add('<rect x="30" y="424" width="230" height="52" rx="26" fill="#2E7D32"/>')
f.text(145, 456, "Sessão 1", "w", "middle")
f.add('<rect x="300" y="424" width="500" height="52" rx="26" fill="#1061B0"/>')
f.text(550, 456, "Sessão 2", "w", "middle")
f.add('<rect x="840" y="424" width="230" height="52" rx="26" class="pill"/>')
f.text(955, 456, "gerado por ferramenta", "lk", "middle")
f.save("s1-c4-quatro-niveis.svg")

# 3. Elementos do nível 1 ---------------------------------------------------
f = Fig(1100, 600, "Os quatro elementos do diagrama de contexto",
        "Um diagrama de contexto genérico mostra uma pessoa que registra pedidos no sistema em escopo, "
        "que consulta dados num sistema externo de outra equipe e envia avisos por um sistema externo de outra empresa. "
        "Selos numerados apontam a pessoa, o sistema em escopo, o sistema externo e o relacionamento rotulado. "
        "À direita, um quadro lista o que fica fora do nível 1: banco de dados, API, fila e portal web do próprio sistema.")
f.bound(30, 24, 690, 552, "DIAGRAMA DE CONTEXTO", "título, legenda e quatro tipos de elemento")
f.person(250, 90, 200, 70, "Atendente")
f.badge(140, 112, 1, VERDE)
f.arrow(250, 198, 250, 286, ["registra", "pedidos em"], 238, 236, anchor="end")
f.badge(274, 242, 4, VERDE)
f.solid(140, 290, 220, 96, ESCOPO, "Sistema em escopo", ["uma única caixa"], "[Sistema de software]")
f.badge(140, 290, 2, VERDE)
f.arrow(360, 320, 480, 200, ["consulta", "dados em"], 404, 226, anchor="end")
f.arrow(360, 360, 480, 460, ["envia", "avisos por"], 432, 392, anchor="start")
f.solid(484, 150, 210, 96, EXTERNO, "Sistema externo", ["outra equipe"], "[Sistema de software]")
f.badge(694, 150, 3, VERDE)
f.solid(484, 420, 210, 96, EXTERNO, "Sistema externo", ["outra empresa"], "[Sistema de software]")
f.text(60, 470, "Legenda", "lk")
for j, (cor, nome) in enumerate([(PESSOA, "pessoa"), (ESCOPO, "sistema em escopo"), (EXTERNO, "sistema externo")]):
    f.add(f'<rect x="60" y="{484 + j * 28}" width="22" height="18" rx="4" fill="{cor}"/>')
    f.text(92, 498 + j * 28, nome, "d")
f.bound(750, 24, 320, 340, "FORA DO NÍVEL 1", "partes de dentro da caixa")
for j, nome in enumerate(["Banco de dados", "API", "Fila de mensagens", "Portal web do sistema"]):
    y = 84 + j * 56
    f.add(f'<rect x="776" y="{y}" width="268" height="42" rx="8" class="pill"/>')
    f.text(800, y + 27, nome, "lk")
    f.text(1024, y + 27, "✕", "x", "middle")
f.text(776, 340, "aparecem no nível 2, sessão 2", "d")
f.bound(750, 384, 320, 150, "CADA SETA TEM", None)
f.lines(776, 440, ["• uma única direção", "• um verbo no rótulo", "• o que é feito ou trafega"], "lk", step=30)
f.save("s1-c4-elementos-nivel-1.svg")

# 4. FURPS+ -------------------------------------------------------------------
f = Fig(1100, 520, "Categorias do FURPS+",
        "Três faixas separam os requisitos. A primeira traz F, funcionalidade. "
        "A segunda traz os atributos de qualidade U, R, P e S, com um exemplo do Sistema de Ativação de Rede em cada. "
        "A terceira traz o sinal de mais, com as restrições de projeto, implementação, interface e físicas.")
f.bound(30, 24, 250, 472, "FUNCIONAL", "o que o sistema faz")
f.add('<rect x="56" y="96" width="198" height="120" rx="12" fill="#1061B0"/>')
f.text(155, 136, "F", "big", "middle")
f.text(155, 168, "Funcionalidade", "w", "middle")
f.text(155, 192, "inclui segurança", "wd", "middle")
f.lines(56, 240, ["Exemplo", ""], "lk")
f.lines(56, 264, ["só o gestor cancela", "uma ativação", "em andamento"], "d")
f.bound(300, 24, 520, 472, "ATRIBUTOS DE QUALIDADE", "quanto e em que condição")
q = [("U", "Usabilidade", ["analista novo do NOC", "trata falha após 1 h"]),
     ("R", "Confiabilidade", ["configuração que falhou", "volta em até 10 min"]),
     ("P", "Desempenho", ["8 mil ativações por dia,", "cada uma em até 4 h"]),
     ("S", "Suportabilidade", ["reserva testada sem", "o Inventário no ar"])]
for j, (letra, nome, ex) in enumerate(q):
    x = 326 + (j % 2) * 246
    y = 96 + (j // 2) * 196
    f.add(f'<rect x="{x}" y="{y}" width="226" height="176" rx="12" class="card"/>')
    f.add(f'<rect x="{x}" y="{y}" width="226" height="56" rx="12" fill="{VERDE}"/>')
    f.add(f'<rect x="{x}" y="{y + 40}" width="226" height="16" fill="{VERDE}"/>')
    f.text(x + 22, y + 38, letra, "big")
    f.text(x + 62, y + 34, nome, "w")
    f.lines(x + 22, y + 94, ex, "d")
f.bound(840, 24, 230, 472, "RESTRIÇÕES", "decisões já tomadas")
f.add('<rect x="866" y="96" width="178" height="120" rx="12" fill="#8C8496"/>')
f.text(955, 136, "+", "big", "middle")
f.text(955, 168, "não se negociam", "wd", "middle")
f.text(955, 192, "como qualidade", "wd", "middle")
f.lines(866, 244, ["• de projeto", "• de implementação", "• de interface", "• físicas"], "lk", step=28)
f.lines(866, 372, ["usa a interface que", "o fornecedor da Gerência", "de Rede já oferece"], "d")
f.save("s1-furps-categorias.svg")

# 5. Cenário QAW ----------------------------------------------------------
f = Fig(1100, 470, "As seis partes de um cenário de qualidade",
        "Cinco cartões numerados seguem da esquerda para a direita: fonte do estímulo, estímulo, artefato, resposta e medida da resposta. "
        "Uma faixa abaixo do artefato representa o ambiente, a sexta parte. "
        "Cada cartão traz o valor do cenário de tolerância a falhas da integração com o portal Reclame Aqui. "
        "A medida da resposta está em destaque, porque decide se o cenário pode ser testado.")
parts = [("Fonte", ["Portal", "Reclame Aqui"]),
         ("Estímulo", ["fica fora do ar", "na publicação"]),
         ("Artefato", ["integração", "com o portal"]),
         ("Resposta", ["guarda, avisa e", "tenta de novo"]),
         ("Medida", ["nenhuma perdida,", "99% em 30 min"])]
for j, (nome, desc) in enumerate(parts):
    x = 30 + j * 214
    num = j + 1 if j < 3 else j + 2
    if j == 4:
        f.add(f'<rect x="{x}" y="60" width="184" height="170" rx="12" fill="{VERDE}"/>')
        f.badge(x + 30, 92, 6, ESCURO)
        f.text(x + 52, 98, nome, "w")
        f.lines(x + 20, 150, desc, "wd")
        f.text(x + 20, 210, "número e unidade", "wd")
    else:
        f.card(x, 60, 184, 170, nome, [], ESCURO, num)
        f.lines(x + 26, 150, desc, "d")
    if j < 4:
        f.arrow(x + 184, 145, x + 210, 145)
f.text(30, 40, "CENÁRIO DE TOLERÂNCIA A FALHAS · CATEGORIA R DO FURPS+", "zone")
f.add('<rect x="30" y="270" width="1040" height="70" rx="16" class="bound"/>')
f.badge(64, 305, 4, ESCURO)
f.text(90, 302, "Ambiente", "t")
f.text(90, 324, "operação normal, em horário comercial", "d")
f.add(f'<line x1="520" y1="268" x2="520" y2="236" stroke="{VERDE}" stroke-width="2.5" stroke-dasharray="7 5" marker-end="url(#g)"/>')
f.text(532, 258, "condição em que o artefato está", "lk")
f.add('<rect x="30" y="370" width="1040" height="76" rx="38" class="pill"/>')
f.text(550, 402, "Sem a medida, um teste mostra que o sistema respondeu,", "lk", "middle")
f.text(550, 424, "mas não diz se a resposta atendeu ao negócio.", "lk", "middle")
f.save("s1-cenario-qaw-seis-partes.svg")

# 6. Percurso da sessão ---------------------------------------------------
f = Fig(1100, 300, "Percurso da sessão 1",
        "Cinco etapas da esquerda para a direita: espaço do problema, diagrama de contexto C4, FURPS+, cenários do QAW e exercício 3. "
        "Abaixo de cada etapa aparece o produto dela: parágrafo do problema, diagrama de nível 1, requisitos classificados, "
        "cenários com medida e seis cenários QAW, um por categoria do FURPS+, que são a entrada da sessão 2.")
steps = [("Problema", "parágrafo sem", "tecnologia"),
         ("C4 nível 1", "diagrama de", "contexto"),
         ("FURPS+", "requisitos", "classificados"),
         ("QAW", "cenários", "com medida"),
         ("Exercício 3", "seis cenários QAW", "para a sessão 2")]
for j, (nome, a, b) in enumerate(steps):
    x = 30 + j * 214
    fill = ESCOPO if j == 1 else (ESCURO if j == 4 else VERDE)
    f.add(f'<path d="M{x} 40 H{x + 176} L{x + 200} 90 L{x + 176} 140 H{x} L{x + 24 if j else x} 90 Z" fill="{fill}"/>')
    f.badge(x + (48 if j else 30), 90, j + 1, "#FFFFFF", cor=fill)
    f.text(x + (70 if j else 52), 96, nome, "w")
    f.add(f'<rect x="{x + 10}" y="170" width="176" height="90" rx="12" class="card"/>')
    f.lines(x + 98, 208, [a, b], "d", "middle")
    f.add(f'<line x1="{x + 98}" y1="142" x2="{x + 98}" y2="166" stroke="{ESCURO}" stroke-width="2" stroke-dasharray="4 4"/>')
f.save("s1-percurso-sessao.svg")

# ===================================================================== sessão 2
CONTEINER, COMPONENTE = "#23A2D9", "#63BEF2"


def comp(f, x, y, w, h, nome, tipo=None):
    """Componente: azul-claro com texto escuro, para manter o contraste."""
    f.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{COMPONENTE}"/>')
    cy = y + h / 2 + (0 if tipo else 6)
    f.add(f'<text x="{x + w / 2}" y="{cy}" text-anchor="middle" '
          f'style="fill:#0B2A44;font:700 15px Arial, sans-serif">{escape(nome)}</text>')
    if tipo:
        f.add(f'<text x="{x + w / 2}" y="{cy + 20}" text-anchor="middle" '
              f'style="fill:#0B2A44;font:400 13px Arial, sans-serif">{escape(tipo)}</text>')


def fronteira(f, x, y, w, h, nome, cor=ESCOPO, topo=False):
    f.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="none" stroke="{cor}" '
          f'stroke-width="2" stroke-dasharray="6 4"/>')
    if topo:
        f.text(x + w - 14, y + 22, nome, "lk", "end")
    else:
        f.text(x + 14, y + h - 12, nome, "lk")


def pessoa_mini(f, cx, y, nome):
    f.add(f'<circle cx="{cx}" cy="{y + 14}" r="14" fill="{PESSOA}"/>')
    f.add(f'<rect x="{cx - 60}" y="{y + 24}" width="120" height="40" rx="18" fill="{PESSOA}"/>')
    f.text(cx, y + 50, nome, "wd", "middle")


# 7. Do contexto aos contêineres ------------------------------------------------
f = Fig(1100, 540, "Do diagrama de contexto ao diagrama de contêineres",
        "Duas zonas lado a lado. À esquerda, o nível 1: uma pessoa acima da caixa azul do sistema em escopo, "
        "com um sistema de outra equipe e um de outra empresa em cinza. Uma seta de zoom leva à direita, ao nível 2: "
        "a mesma pessoa e os mesmos dois sistemas externos, e no lugar da caixa uma fronteira tracejada com o nome do "
        "sistema e, dentro dela, a aplicação web, a API, o banco de dados e a fila. As setas que chegavam à caixa "
        "passam a chegar ao contêiner que faz a chamada.")
f.bound(30, 24, 400, 490, "NÍVEL 1 · CONTEXTO", "o sistema é uma caixa só")
pessoa_mini(f, 230, 92, "Pessoa")
f.arrow(230, 158, 230, 200)
f.solid(110, 204, 240, 90, ESCOPO, "Sistema em escopo", ["uma única caixa"])
f.arrow(190, 296, 140, 380)
f.arrow(270, 296, 320, 380)
f.solid(60, 384, 160, 70, EXTERNO, ["Outra equipe"])
f.solid(240, 384, 160, 70, EXTERNO, ["Outra empresa"])
f.arrow(436, 270, 494, 270)
f.text(465, 256, "zoom", "lk", "middle")
f.bound(500, 24, 570, 490, "NÍVEL 2 · CONTÊINERES", "a caixa se abre em aplicações e dados")
pessoa_mini(f, 650, 92, "Pessoa")
fronteira(f, 530, 172, 400, 220, "Sistema em escopo", topo=True)
f.arrow(650, 158, 650, 196)
f.solid(570, 200, 160, 54, CONTEINER, "Aplicação web")
f.arrow(650, 256, 650, 282)
f.solid(570, 286, 160, 54, CONTEINER, "API")
f.arrow(732, 313, 776, 313)
f.cylinder(845, 286, 120, 62, CONTEINER, "Banco")
f.arrow(732, 228, 776, 228)
f.cylinder(845, 204, 120, 58, CONTEINER, "Fila")
f.arrow(712, 342, 632, 404)
f.arrow(726, 342, 860, 404)
f.solid(540, 408, 160, 70, EXTERNO, ["Outra equipe"])
f.solid(800, 408, 160, 70, EXTERNO, ["Outra empresa"])
f.save("s2-c4-zoom-contexto-conteineres.svg")

# 8. O que conta como contêiner -------------------------------------------------
f = Fig(1100, 470, "O que conta como contêiner no C4",
        "Duas zonas. À esquerda, com barra verde, cinco exemplos que são contêiner: aplicação de página única no "
        "navegador, API em Java com Spring Boot, processo agendado que lê uma fila, banco de dados PostgreSQL do sistema "
        "e fila de mensagens usada só pelo sistema. À direita, com barra cinza, três exemplos que ficam em outro "
        "diagrama: o módulo de cálculo dentro da API vai para o nível 3, o servidor ou cluster vai para o diagrama de "
        "implantação e o sistema de outra equipe continua como sistema externo.")
f.bound(30, 24, 560, 420, "É CONTÊINER", "roda ou guarda dados por conta própria")
sim = [("Aplicação de página única", "roda no navegador do usuário"),
       ("API em Java e Spring Boot", "processo implantado à parte"),
       ("Processo agendado", "lê uma fila, sem tela nem API"),
       ("Banco PostgreSQL do sistema", "guarda os dados do sistema"),
       ("Fila usada só pelo sistema", "guarda mensagens do sistema")]
for i, (nome, motivo) in enumerate(sim):
    f.card(56, 92 + i * 68, 508, 58, nome, [], VERDE)
    f.text(330, 92 + i * 68 + 34, motivo, "d")
f.bound(620, 24, 450, 420, "FICA EM OUTRO DIAGRAMA", "não vira caixa de contêiner")
nao = [("Módulo de cálculo da API", ["é código da API:", "componente no nível 3"]),
       ("Servidor ou cluster", ["é infraestrutura:", "diagrama de implantação"]),
       ("Sistema de outra equipe", ["continua fora da fronteira:", "sistema externo"])]
for i, (nome, motivo) in enumerate(nao):
    f.card(646, 92 + i * 112, 398, 98, nome, motivo, EXTERNO)
f.save("s2-conteiner-o-que-conta.svg")

# 9. Do contêiner aos componentes -----------------------------------------------
f = Fig(1100, 540, "Do diagrama de contêineres ao diagrama de componentes",
        "Duas zonas lado a lado. À esquerda, o nível 2: a fronteira do sistema com a aplicação web, a API em destaque e "
        "o banco de dados. Uma seta de zoom leva à direita, ao nível 3: uma fronteira tracejada com o nome da API e, "
        "dentro dela, três componentes em sequência, controlador, serviço e repositório. Fora da fronteira ficam a "
        "aplicação web acima, o banco de dados abaixo e um sistema externo à direita, cada um ligado ao componente que "
        "conversa com ele.")
f.bound(30, 24, 360, 490, "NÍVEL 2 · CONTÊINERES", "um sistema, vários contêineres")
fronteira(f, 60, 96, 300, 390, "Sistema em escopo")
f.solid(130, 120, 160, 56, CONTEINER, "Aplicação web")
f.arrow(210, 178, 210, 214)
f.add('<rect x="122" y="212" width="176" height="72" rx="14" fill="none" stroke="#2E7D32" stroke-width="3"/>')
f.solid(130, 220, 160, 56, CONTEINER, "API")
f.arrow(210, 278, 210, 318)
f.cylinder(210, 322, 140, 70, CONTEINER, "Banco")
f.arrow(396, 250, 454, 250)
f.text(425, 236, "zoom", "lk", "middle")
f.bound(460, 24, 610, 490, "NÍVEL 3 · COMPONENTES", "um contêiner por diagrama")
f.solid(560, 86, 180, 50, CONTEINER, "Aplicação web")
fronteira(f, 490, 160, 400, 250, "API")
f.arrow(650, 138, 650, 184)
comp(f, 560, 188, 180, 52, "Controlador")
f.arrow(650, 242, 650, 262)
comp(f, 560, 266, 180, 52, "Serviço")
f.arrow(650, 320, 650, 340)
comp(f, 560, 344, 180, 44, "Repositório")
f.arrow(650, 390, 650, 432)
f.cylinder(650, 432, 150, 66, CONTEINER, "Banco")
f.arrow(742, 292, 914, 292)
f.solid(918, 262, 130, 60, EXTERNO, ["Externo"])
f.save("s2-c4-zoom-conteiner-componentes.svg")

# 10. Anatomia do componente ----------------------------------------------------
f = Fig(1100, 470, "Anatomia de um componente e das setas no nível 3",
        "Duas zonas. À esquerda, um cartão de componente com três selos: 1 nome, 2 tecnologia entre colchetes e "
        "3 responsabilidade em uma frase, no exemplo Coordenador de Ativação, Spring Bean, que conduz cada ativação "
        "pelas etapas. À direita, uma fronteira tracejada de contêiner com dois componentes ligados por uma seta que "
        "leva só o verbo, sem tecnologia, porque a chamada é dentro do mesmo processo, e uma seta que cruza a fronteira "
        "até um sistema externo com o verbo e o protocolo entre colchetes.")
f.bound(30, 24, 470, 420, "O COMPONENTE", "três informações em cada caixa")
f.add(f'<rect x="80" y="110" width="370" height="190" rx="14" fill="{COMPONENTE}"/>')
for y, txt, peso, tam in ((160, "Coordenador de Ativação", 700, 18), (196, "[Componente: Spring Bean]", 400, 14),
                          (236, "Conduz cada ativação pelas etapas", 400, 14), (258, "de reserva, visita e configuração", 400, 14)):
    f.add(f'<text x="265" y="{y}" text-anchor="middle" style="fill:#0B2A44;font:{peso} {tam}px Arial, sans-serif">{escape(txt)}</text>')
f.badge(56, 154, 1)
f.badge(56, 192, 2)
f.badge(56, 246, 3)
f.lines(60, 340, ["1 nome  ·  2 tecnologia entre colchetes", "3 responsabilidade em uma frase"], "lk", step=24)
f.bound(530, 24, 540, 420, "AS SETAS", "dentro e fora da fronteira")
fronteira(f, 560, 96, 280, 320, "Contêiner")
comp(f, 600, 128, 220, 58, "Componente A")
f.arrow(710, 188, 710, 280, ["verbo,", "sem tecnologia"], lx=720, ly=222, anchor="start")
comp(f, 600, 284, 220, 58, "Componente B")
f.arrow(822, 313, 940, 313)
f.solid(944, 280, 112, 66, EXTERNO, ["Externo"])
f.lines(892, 276, ["verbo", "[JSON/HTTPS]"], "lk", "middle", step=18)
f.save("s2-componente-anatomia.svg")

# 11. Do cenário ao mecanismo ---------------------------------------------------
f = Fig(1100, 250, "Do cenário de qualidade ao lugar do mecanismo no diagrama",
        "Quatro cartões numerados da esquerda para a direita, ligados por setas. 1 Cenário: o cenário de qualidade da "
        "sessão 1, no exemplo a Gerência de Rede fora do ar na janela de manutenção. 2 Tática: a tática do atributo, "
        "guardar o trabalho e tentar de novo. 3 Mecanismo: a solução técnica escolhida, fila com repetição e disjuntor. "
        "4 Lugar no diagrama: a fila no nível 2 e o adaptador que lê dela no nível 3.")
passos = [("Cenário", ["Gerência de Rede fora", "do ar na manutenção"], VERDE),
          ("Tática", ["guardar o trabalho e", "tentar de novo"], VERDE),
          ("Mecanismo", ["fila com repetição", "e disjuntor"], ESCOPO),
          ("Lugar no diagrama", ["fila no nível 2,", "adaptador no nível 3"], ESCURO)]
for i, (nome, desc, cor) in enumerate(passos):
    x = 30 + i * 266
    f.card(x, 40, 236, 130, nome, desc, cor, i + 1)
    if i < 3:
        f.arrow(x + 238, 105, x + 262, 105)
f.text(30, 220, "Cada mecanismo responde a um cenário com medida e aparece num lugar que quem lê o diagrama encontra.", "d")
f.save("s2-cenario-para-mecanismo.svg")

# 12. Os nove mecanismos no C4 --------------------------------------------------
f = Fig(1100, 640, "Onde cada mecanismo técnico aparece no diagrama de contêineres",
        "Diagrama de contêineres genérico com nove selos. Uma pessoa usa a aplicação web, com o selo 9 de validação "
        "imediata na tela. A aplicação chama a API por uma seta síncrona, selo 1. A API tem o selo 7 de várias "
        "instâncias e cache e o selo 8 de monitoração, e grava no banco, selo 5 de persistência própria. A API publica "
        "numa fila consumida por um worker, selo 2. O worker chama um sistema externo por um adaptador com tempo limite, "
        "repetição e disjuntor, selos 3 e 4. A API confere o acesso num provedor de identidade externo, selo 6. "
        "Ao lado, a lista numerada dos nove mecanismos.")
fronteira(f, 160, 120, 520, 470, "Sistema em escopo")
pessoa_mini(f, 290, 30, "Pessoa")
f.arrow(290, 96, 290, 146)
f.solid(200, 150, 180, 60, CONTEINER, "Aplicação web")
f.badge(380, 150, 9)
f.arrow(290, 212, 290, 286)
f.badge(270, 250, 1)
f.solid(200, 290, 180, 60, CONTEINER, "API")
f.badge(380, 290, 7)
f.badge(380, 340, 8)
f.arrow(290, 352, 290, 420)
f.cylinder(290, 424, 150, 70, CONTEINER, "Banco")
f.badge(375, 440, 5)
f.arrow(382, 320, 470, 320)
f.cylinder(540, 286, 130, 68, CONTEINER, "Fila")
f.badge(612, 290, 2)
f.arrow(540, 356, 540, 412)
f.solid(460, 416, 160, 60, CONTEINER, "Worker")
f.arrow(622, 446, 720, 446)
f.badge(650, 420, 3)
f.badge(690, 420, 4)
f.solid(724, 416, 150, 60, EXTERNO, ["Externo"])
f.arrow(382, 300, 720, 236)
f.solid(724, 200, 150, 64, EXTERNO, ["Provedor de", "identidade"])
f.badge(874, 200, 6)
f.bound(892, 24, 196, 590, "MECANISMOS", None)
itens = ["integração síncrona", "fila e consumidor", "falhas: tempo limite,", "porta e adaptador",
         "persistência própria", "identidade e perfil", "instâncias e cache", "observabilidade", "validação na tela"]
extra = {2: "repetição, disjuntor"}
for i, nome in enumerate(itens):
    y = 78 + i * 58
    f.badge(918, y, i + 1)
    f.text(938, y + 5, nome, "d")
    if i in extra:
        f.text(938, y + 25, extra[i], "d")
f.save("s2-mecanismos-no-c4.svg")

# ===================================================================== sessão 3
NO_BORDA, INFRA_FUNDO, INFRA_BORDA, ALERTA = "#7A7A7A", "#ECEFF1", "#546E7A", "#B3261E"


def no_impl(f, x, y, w, h, nome, linhas=("[Nó de implantação]",), rep=None):
    """Nó de implantação: caixa branca de borda cinza, nome no alto à esquerda e, se houver, as cópias à direita."""
    f.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="#FFFFFF" stroke="{NO_BORDA}" stroke-width="2"/>')
    f.add(f'<text x="{x + 12}" y="{y + 22}" style="fill:#333333;font:700 14px Arial, sans-serif">{escape(nome)}</text>')
    for i, s in enumerate(linhas):
        f.add(f'<text x="{x + 12}" y="{y + 40 + i * 18}" style="fill:#425466;font:400 14px Arial, sans-serif">{escape(s)}</text>')
    if rep:
        f.add(f'<text x="{x + w - 12}" y="{y + 24}" text-anchor="end" '
              f'style="fill:#333333;font:700 16px Arial, sans-serif">{escape(rep)}</text>')


def infra(f, x, y, w, h, nome):
    """Nó de infraestrutura: cinza-azulado, com o nome centrado (uma ou duas linhas)."""
    f.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{INFRA_FUNDO}" stroke="{INFRA_BORDA}" stroke-width="2"/>')
    nomes = nome if isinstance(nome, (list, tuple)) else [nome]
    y0 = y + h / 2 + 5 - (len(nomes) - 1) * 9
    for i, s in enumerate(nomes):
        f.add(f'<text x="{x + w / 2}" y="{y0 + i * 18}" text-anchor="middle" '
              f'style="fill:#263238;font:700 14px Arial, sans-serif">{escape(s)}</text>')


def seta_alerta(f, x1, y1, x2, y2):
    f.add(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{ALERTA}" stroke-width="2.5" '
          f'stroke-dasharray="7 5" marker-end="url(#r)"/>')


# 13. Do diagrama de contêineres ao de implantação ------------------------------
f = Fig(1100, 520, "Do diagrama de contêineres ao diagrama de implantação",
        "Duas zonas. À esquerda, o nível 2, modelo estático desenhado uma vez: a fronteira do sistema em escopo com o "
        "contêiner API e o banco de dados ligados por uma seta. À direita, o diagrama de implantação de um ambiente: "
        "o nó Nuvem contém o nó Pod, marcado com x3, com a instância da API dentro, e o nó Servidor de banco, com a "
        "instância do banco dentro. Setas verdes tracejadas levam cada contêiner à sua instância, com o rótulo vira "
        "instância. Ao lado, as notas: x3 no canto indica três cópias da mesma instância, e a instância repete o nome e "
        "a tecnologia do nível 2. Na base, a frase: o contêiner é desenhado uma vez; cada ambiente mostra onde e "
        "quantas cópias dele rodam.")
f.bound(30, 24, 400, 420, "NÍVEL 2 · CONTÊINERES", "modelo estático, desenhado uma vez")
fronteira(f, 60, 100, 340, 320, "Sistema em escopo")
f.solid(130, 140, 200, 64, CONTEINER, "API")
f.arrow(230, 206, 230, 254)
f.cylinder(230, 258, 160, 80, CONTEINER, "Banco")
f.bound(500, 24, 570, 420, "IMPLANTAÇÃO · UM AMBIENTE", "onde e quantas cópias rodam")
no_impl(f, 530, 90, 510, 340, "Nuvem")
no_impl(f, 560, 150, 260, 120, "Pod", rep="x3")
f.solid(580, 206, 220, 52, CONTEINER, "API")
no_impl(f, 560, 290, 260, 126, "Servidor de banco")
f.cylinder(690, 344, 180, 64, CONTEINER, "Banco")
f.arrow(332, 172, 576, 232, ["vira", "instância"], lx=465, ly=168, color=VERDE, dashed=True)
f.arrow(312, 300, 598, 372, ["vira", "instância"], lx=465, ly=296, color=VERDE, dashed=True)
f.lines(850, 200, ["x3 no canto:", "três cópias da", "mesma instância"], "d")
f.lines(850, 340, ["mesmo nome e", "tecnologia do", "nível 2"], "d")
f.text(550, 490, "O contêiner é desenhado uma vez; cada ambiente mostra onde e quantas cópias dele rodam.", "d", "middle")
f.save("s3-conteineres-para-implantacao.svg")

# 14. Os três elementos do diagrama de implantação ------------------------------
f = Fig(1100, 460, "Os três elementos do diagrama de implantação",
        "Três zonas numeradas. 1 Nó de implantação: caixas brancas uma dentro da outra, Datacenter, Máquina virtual e "
        "Servidor de aplicação, com a nota onde algo roda; um nó pode conter outros nós. 2 Nó de infraestrutura: quatro "
        "caixas cinza-azuladas, balanceador de carga, firewall, DNS e gateway de VPN, com a nota apoia a implantação, "
        "não é contêiner do sistema. 3 Instância de contêiner: a caixa azul API de Casos, Java e Spring Boot, dentro do "
        "nó Pod da API marcado com x3, com a nota cópia em execução de um contêiner do nível 2.")
f.bound(30, 24, 340, 410, "NÓ DE IMPLANTAÇÃO", "onde algo roda")
f.badge(340, 54, 1)
no_impl(f, 56, 96, 288, 250, "Datacenter")
no_impl(f, 76, 150, 248, 180, "Máquina virtual")
no_impl(f, 96, 204, 208, 110, "Servidor de aplicação")
f.lines(56, 380, ["onde algo roda; um nó pode", "conter outros nós"], "d")
f.bound(380, 24, 340, 410, "NÓ DE INFRAESTRUTURA", "apoia a implantação")
f.badge(690, 54, 2)
for i, nome in enumerate(["Balanceador de carga", "Firewall", "DNS", "Gateway de VPN"]):
    infra(f, 406, 96 + i * 60, 288, 48, nome)
f.lines(406, 380, ["apoia a implantação, mas não é", "contêiner do sistema"], "d")
f.bound(730, 24, 340, 410, "INSTÂNCIA DE CONTÊINER", "o que roda dentro do nó")
f.badge(1040, 54, 3)
no_impl(f, 756, 96, 288, 220, "Pod da API", rep="x3")
f.solid(786, 176, 228, 80, CONTEINER, "API de Casos", ["Java e Spring Boot"])
f.lines(756, 380, ["cópia em execução de um", "contêiner do nível 2"], "d")
f.save("s3-elementos-implantacao.svg")

# 15. Contêiner do C4, contêiner Docker, pod e cluster --------------------------
f = Fig(1100, 590, "Contêiner do C4, contêiner Docker, pod e cluster",
        "Duas zonas. À esquerda, caixas uma dentro da outra: Cluster Kubernetes, Nó do cluster, Pod e Contêiner Docker, "
        "todos nós de implantação, e no centro a instância azul API de Casos. À direita, cinco cartões dizem onde cada "
        "termo entra no C4: contêiner do C4 é a aplicação ou o banco do nível 2 e vira instância; contêiner Docker é nó "
        "de implantação, infraestrutura em contêiner; pod é nó de implantação com um ou mais contêineres; nó do cluster "
        "é nó de implantação, máquina virtual ou física; cluster é o nó de implantação que reúne os nós. Na base, a nota: "
        "no diagrama, mostre só os níveis que ajudam quem lê; muitas equipes desenham cluster, pod e instância.")
f.bound(30, 24, 480, 500, "DO CLUSTER À INSTÂNCIA", "cada caixa branca é um nó")
no_impl(f, 56, 96, 428, 400, "Cluster Kubernetes")
no_impl(f, 76, 150, 388, 326, "Nó do cluster")
no_impl(f, 96, 204, 348, 252, "Pod")
no_impl(f, 116, 258, 308, 178, "Contêiner Docker")
f.solid(146, 316, 248, 96, CONTEINER, "API de Casos", ["[Instância de contêiner]"])
f.bound(540, 24, 530, 500, "ONDE CADA TERMO ENTRA NO C4", "o mesmo nome, papéis diferentes")
termos = [("Contêiner do C4", "aplicação ou banco do nível 2; vira instância", CONTEINER),
          ("Contêiner Docker", "nó de implantação (infraestrutura em contêiner)", NO_BORDA),
          ("Pod", "nó de implantação; um ou mais contêineres", NO_BORDA),
          ("Nó do cluster", "nó de implantação; máquina virtual ou física", NO_BORDA),
          ("Cluster", "nó de implantação que reúne os nós", NO_BORDA)]
for i, (nome, desc, cor) in enumerate(termos):
    f.card(566, 96 + i * 78, 478, 68, nome, [desc], cor)
f.text(30, 560, "No diagrama, mostre só os níveis que ajudam quem lê: muitas equipes desenham Cluster > Pod > instância.", "d")
f.save("s3-conteiner-c4-docker-kubernetes.svg")

# 16. Zonas de rede e ligação híbrida -------------------------------------------
f = Fig(1100, 700, "Zonas de rede e ligação entre datacenter e nuvem",
        "À esquerda, o nó Nuvem pública. O tráfego da Internet entra pelo firewall de borda, com HTTPS da internet, e "
        "chega à DMZ, a sub-rede pública, onde ficam o firewall de aplicação web e o balanceador de carga. Do balanceador, "
        "só o tráfego liberado passa pelo firewall interno até a sub-rede de aplicações, onde roda a instância da API. "
        "A API grava em SQL no banco da sub-rede de dados, que não tem acesso da internet. A API também fala com o "
        "gateway de VPN da nuvem, ligado por um túnel VPN IPsec ao gateway de VPN do nó Datacenter da operadora, de onde "
        "a chamada em JSON/HTTPS pela VPN chega ao CRM, na rede interna. Selos: 1 entrada pela DMZ, 2 firewall entre "
        "zonas, 3 dados sem acesso da internet, 4 ligação híbrida.")
f.add(f'<rect x="190" y="24" width="160" height="40" rx="20" class="pill"/>')
f.text(270, 50, "Internet", "lk", "middle")
no_impl(f, 30, 84, 630, 556, "Nuvem pública")
f.arrow(270, 64, 270, 138, "HTTPS da internet", lx=282, ly=112, anchor="start")
infra(f, 200, 140, 140, 44, "Firewall")
f.bound(60, 206, 440, 100, "DMZ", "sub-rede pública")
f.badge(45, 236, 1)
f.arrow(270, 184, 270, 224)
infra(f, 200, 226, 140, 64, ["Firewall de", "aplicação web"])
f.arrow(340, 258, 358, 258)
infra(f, 360, 226, 130, 64, ["Balanceador", "de carga"])
f.arrow(425, 290, 425, 328)
infra(f, 355, 330, 140, 40, "Firewall interno")
f.badge(330, 350, 2)
f.text(310, 355, "só tráfego liberado", "lk", "end")
f.bound(60, 392, 440, 96, "SUB-REDE DE APLICAÇÕES", "privada")
f.arrow(425, 370, 425, 408)
f.solid(355, 410, 140, 60, CONTEINER, "API")
f.bound(60, 512, 440, 104, "SUB-REDE DE DADOS", "sem acesso da internet")
f.badge(45, 542, 3)
f.arrow(425, 470, 425, 526)
f.text(435, 505, "SQL", "lk")
f.cylinder(425, 528, 140, 72, CONTEINER, "Banco")
f.arrow(495, 440, 518, 440)
infra(f, 520, 412, 124, 64, ["Gateway", "de VPN"])
no_impl(f, 760, 84, 310, 556, "Datacenter da operadora")
infra(f, 915, 412, 150, 64, ["Gateway", "de VPN"])
f.add(f'<defs><marker id="t" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="16" markerHeight="16" '
      f'markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="{ESCURO}"/></marker></defs>')
f.add(f'<line x1="646" y1="444" x2="911" y2="444" stroke="{ESCURO}" stroke-width="5" marker-end="url(#t)"/>')
f.lines(710, 410, ["túnel", "VPN IPsec"], "lk", "middle", step=18)
f.badge(710, 476, 4)
f.bound(780, 540, 280, 92, "REDE INTERNA", None)
f.arrow(990, 476, 990, 566)
f.lines(978, 500, ["JSON/HTTPS", "pela VPN"], "lk", "end", step=18)
f.solid(930, 568, 120, 50, EXTERNO, "CRM")
f.text(30, 680, "1 entrada pela DMZ  ·  2 firewall entre zonas  ·  3 dados sem acesso da internet  ·  4 ligação híbrida", "d")
f.save("s3-zonas-de-rede-hibrido.svg")

# 17. Réplicas, balanceador e failover ------------------------------------------
f = Fig(1100, 480, "Réplicas, balanceador e failover",
        "Duas zonas. À esquerda, escala e disponibilidade da aplicação: o balanceador de carga, selo 2, envia as "
        "chamadas ao nó Pod da API marcado com x3, com a instância API dentro. Abaixo, três cópias iguais da API, selo 1, "
        "com a legenda x3 igual a três cópias iguais, e a nota: se uma réplica cai, o balanceador manda as chamadas para "
        "as outras. À direita, disponibilidade dos dados: o banco primário, na zona A, replica cada gravação para o banco "
        "em espera, na zona B. A API lê e grava no primário; uma seta vermelha tracejada, selo 3, mostra o failover: o "
        "banco em espera assume quando o primário cai.")
f.add(f'<defs><marker id="r" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" '
      f'orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="{ALERTA}"/></marker></defs>')
f.bound(30, 24, 560, 430, "ESCALA E DISPONIBILIDADE DA APLICAÇÃO", "réplicas atrás de um balanceador")
infra(f, 60, 200, 150, 64, ["Balanceador", "de carga"])
f.badge(135, 176, 2)
no_impl(f, 260, 100, 300, 200, "Pod da API", rep="x3")
f.solid(290, 176, 240, 80, CONTEINER, "API", ["instância de contêiner"])
f.arrow(212, 228, 286, 220)
f.badge(262, 350, 1)
for i in range(3):
    f.solid(290 + i * 85, 330, 70, 40, CONTEINER, "API")
f.text(410, 394, "x3 = três cópias iguais", "lk", "middle")
f.lines(56, 422, ["se uma réplica cai, o balanceador manda as chamadas para as outras"], "d")
f.bound(620, 24, 450, 430, "DISPONIBILIDADE DOS DADOS", "primário e cópia em outra zona")
f.lines(855, 140, ["replica cada", "gravação"], "lk", "middle", step=18)
f.cylinder(730, 170, 160, 90, CONTEINER, "Banco primário")
f.cylinder(980, 170, 160, 90, CONTEINER, "Banco em espera")
f.arrow(812, 214, 896, 214)
f.text(730, 282, "zona A", "d", "middle")
f.text(980, 282, "zona B", "d", "middle")
f.solid(760, 320, 200, 56, CONTEINER, "API")
f.arrow(820, 318, 750, 290, "lê e grava", lx=760, ly=314, anchor="end")
seta_alerta(f, 920, 318, 975, 292)
f.badge(1010, 320, 3)
f.text(845, 410, "failover: o banco em espera assume", "x", "middle")
f.text(845, 430, "quando o primário cai", "x", "middle")
f.save("s3-replicas-balanceador-failover.svg")

# 18. Um diagrama por ambiente --------------------------------------------------
f = Fig(1100, 660, "Um diagrama por ambiente: homologação e produção",
        "Duas zonas lado a lado com as mesmas instâncias: Painel, Orquestrador e Banco. Em homologação, o orquestrador "
        "roda num servidor x1, o banco num servidor x1, sem réplica e sem balanceador, e o orquestrador chama o "
        "Simulador da Gerência de Rede. Em produção, o painel chama um balanceador, que reparte as chamadas entre os "
        "orquestradores de um servidor x2; o banco primário tem uma réplica na nuvem; e o orquestrador chama a Gerência "
        "de Rede real através de um firewall. Na base, quatro cartões do que muda entre ambientes: instâncias, "
        "infraestrutura, sistemas externos e dados. O que não muda: os contêineres e as tecnologias.")
f.bound(30, 24, 500, 430, "HOMOLOGAÇÃO", "o mínimo para testar")
f.solid(80, 100, 160, 50, CONTEINER, "Painel")
no_impl(f, 60, 170, 220, 110, "Servidor", rep="x1")
f.solid(80, 216, 180, 50, CONTEINER, "Orquestrador")
no_impl(f, 300, 170, 210, 110, "Servidor de banco", rep="x1")
f.cylinder(405, 214, 150, 56, CONTEINER, "Banco")
f.arrow(228, 150, 228, 214)
f.arrow(262, 241, 328, 241)
f.arrow(170, 268, 170, 328)
f.solid(60, 330, 220, 64, EXTERNO, ["Simulador da", "Gerência de Rede"])
f.lines(310, 350, ["sem réplica", "sem balanceador"], "d")
f.bound(570, 24, 500, 430, "PRODUÇÃO", "o necessário para os cenários de qualidade")
f.solid(600, 100, 100, 50, CONTEINER, "Painel")
f.arrow(700, 125, 718, 125)
infra(f, 720, 100, 130, 50, "Balanceador")
no_impl(f, 600, 170, 220, 110, "Servidor", rep="x2")
f.solid(620, 216, 180, 50, CONTEINER, "Orquestrador")
f.arrow(770, 150, 770, 214)
no_impl(f, 840, 170, 210, 110, "Servidor de banco")
f.cylinder(945, 214, 150, 56, CONTEINER, "Primário")
f.arrow(802, 241, 868, 241)
no_impl(f, 840, 300, 210, 120, "Nuvem")
f.cylinder(945, 352, 150, 56, CONTEINER, "Réplica")
f.arrow(1008, 270, 1008, 354)
f.arrow(710, 268, 710, 298)
infra(f, 640, 300, 140, 40, "Firewall")
f.arrow(710, 340, 710, 368)
f.solid(600, 370, 220, 56, EXTERNO, "Gerência de Rede")
f.text(30, 490, "O QUE MUDA ENTRE AMBIENTES", "zone")
muda = [("Instâncias", ["x1 em homologação,", "x2 em produção"]),
        ("Infraestrutura", ["balanceador, firewall", "e VPN só na produção"]),
        ("Sistemas externos", ["simulador × sistema", "real"]),
        ("Dados", ["dados de teste ×", "dados reais"])]
for i, (nome, desc) in enumerate(muda):
    f.card(30 + i * 260, 506, 250, 96, nome, desc, VERDE)
f.text(30, 636, "O que não muda: os contêineres e as tecnologias.", "lk")
f.save("s3-homologacao-producao.svg")

# ===================================================================== sessão 4
TATICA_FUNDO, TATICA_BORDA, TATICA_TEXTO = "#E8F5E9", "#2E7D32", "#1B5E20"


def etiqueta_fig(f, x, y, w, h, texto):
    """Etiqueta de tática: verde-claro, borda verde tracejada (convenção do workshop)."""
    f.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="{TATICA_FUNDO}" stroke="{TATICA_BORDA}" '
          f'stroke-width="2" stroke-dasharray="6 3"/>')
    linhas_ = texto if isinstance(texto, (list, tuple)) else [texto]
    y0 = y + h / 2 + 5 - (len(linhas_) - 1) * 9
    for i, s in enumerate(linhas_):
        f.add(f'<text x="{x + w / 2}" y="{y0 + i * 18}" text-anchor="middle" '
              f'style="fill:{TATICA_TEXTO};font:700 14px Arial, sans-serif">{escape(s)}</text>')


# 19. Do cenário ao diagrama ------------------------------------------------------
f = Fig(1100, 470, "Do cenário de qualidade à tática e ao diagrama",
        "Quatro cartões numerados, da esquerda para a direita, ligados por setas: 1 Cenário de qualidade, com fonte, "
        "estímulo e medida, escrito na S1. 2 Tática, a decisão de projeto que controla a resposta, como tempo limite "
        "ou cache. 3 Mecanismo, a forma concreta da tática, como uma biblioteca, uma fila ou um gateway, assunto da S2. "
        "4 Diagrama, onde a tática aparece, com etiqueta, seta, nó ou ordem numerada. Abaixo, uma faixa verde com os "
        "quatro diagramas da S4 e o que cada um mostra: contêineres, o elemento novo. Componentes, a descrição e a "
        "etiqueta. Implantação, os nós e as réplicas. Dinâmico, o que acontece durante a falha ou o pico.")
cartoes = [("Cenário", ["fonte, estímulo e", "medida (S1)"]),
           ("Tática", ["a decisão de projeto", "que controla a resposta"]),
           ("Mecanismo", ["a forma concreta:", "biblioteca, fila (S2)"]),
           ("Diagrama", ["onde a tática", "aparece (S4)"])]
for i, (nome, desc) in enumerate(cartoes):
    x = 30 + i * 270
    f.card(x, 40, 240, 130, nome, desc, VERDE if i == 3 else ESCURO, badge=i + 1)
    if i < 3:
        f.arrow(x + 242, 105, x + 268, 105)
f.bound(30, 210, 1040, 230, "EM QUE DIAGRAMA A TÁTICA APARECE", "um recorte com os elementos que a tática toca")
onde = [("Contêineres", ["o elemento novo:", "fila, gateway, trilha"]),
        ("Componentes", ["a descrição e a", "etiqueta do componente"]),
        ("Implantação", ["os nós, as réplicas", "e a cópia em espera"]),
        ("Dinâmico", ["a ordem das chamadas", "na falha ou no pico"])]
for i, (nome, desc) in enumerate(onde):
    x = 56 + i * 254
    f.card(x, 290, 236, 120, nome, desc, CONTEINER)
f.save("s4-cenario-tatica-diagrama.svg")

# 20. Estático e dinâmico ---------------------------------------------------------
f = Fig(1100, 540, "Diagrama estático e diagrama dinâmico do C4",
        "Duas zonas lado a lado com os mesmos três elementos: Serviço, Adaptador e Sistema externo. À esquerda, o "
        "diagrama estático de contêineres ou de componentes, com setas sem número que dizem quem chama quem. À direita, "
        "o diagrama dinâmico de um cenário, a falha do sistema externo: a seta 1 vai do Serviço ao Adaptador, a seta 2 "
        "vai do Adaptador ao Sistema externo em vermelho tracejado, porque falha, e a seta 3 volta do Adaptador ao "
        "Serviço com o erro. Abaixo das zonas, três notas: os mesmos elementos e nomes do modelo estático. O número da "
        "seta diz a ordem. Um diagrama para cada cenário que vale explicar.")
f.add('<defs><marker id="r" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" '
      'orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#B3261E"/></marker></defs>')
f.bound(30, 24, 500, 400, "ESTÁTICO · CONTÊINERES OU COMPONENTES", "quem chama quem, sempre")
f.bound(570, 24, 500, 400, "DINÂMICO · UM CENÁRIO", "a falha do sistema externo, em ordem")
for x0, dinamico in ((60, False), (600, True)):
    comp(f, x0, 110, 190, 64, "Serviço")
    comp(f, x0, 260, 190, 64, "Adaptador")
    f.solid(x0 + 250, 260, 190, 64, EXTERNO, "Sistema externo")
    if dinamico:
        f.arrow(x0 + 70, 176, x0 + 70, 256, "1", lx=x0 + 52, ly=222)
        f.add(f'<line x1="{x0 + 192}" y1="292" x2="{x0 + 246}" y2="292" stroke="#B3261E" stroke-width="2.5" '
              f'stroke-dasharray="7 5" marker-end="url(#r)"/>')
        f.add(f'<text x="{x0 + 219}" y="282" text-anchor="middle" style="fill:#B3261E;font:700 14px Arial, '
              f'sans-serif">2</text>')
        f.arrow(x0 + 130, 258, x0 + 130, 178, "3", lx=x0 + 148, ly=222)
        f.lines(x0 + 30, 370, ["1 pede · 2 chama e falha · 3 devolve o erro"], "d")
    else:
        f.arrow(x0 + 95, 176, x0 + 95, 256)
        f.arrow(x0 + 192, 292, x0 + 246, 292)
        f.lines(x0 + 30, 370, ["setas sem número, válidas em", "qualquer cenário"], "d")
notas = [("Mesmos elementos", "e nomes do modelo estático"), ("Número na seta", "diz a ordem das chamadas"),
         ("Um por cenário", "só o que vale explicar")]
for i, (titulo_, desc_) in enumerate(notas):
    f.card(30 + i * 350, 440, 330, 80, titulo_, [desc_], VERDE)
f.save("s4-estatico-e-dinamico.svg")


def mapa_taticas(nome_arquivo, titulo, desc, grupo, colunas):
    f = Fig(1100, 470, titulo, desc)
    f.bound(30, 24, 1040, 420, grupo, "em que diagrama cada tática aparece")
    n = 0
    for i, (diagrama, taticas) in enumerate(colunas):
        x = 56 + i * 254
        f.text(x, 110, diagrama.upper(), "zone")
        for j, (tatica, onde, *numerada) in enumerate(taticas):
            y = 130 + j * 100
            if diagrama == "Dinâmico" or numerada == [False]:
                f.card(x, y, 236, 86, tatica, [onde], CONTEINER)
                continue
            n += 1
            f.card(x, y, 236, 86, tatica, [onde], VERDE, badge=n)
    f.save(nome_arquivo)


mapa_taticas(
    "s4-taticas-confiabilidade.svg", "Táticas de confiabilidade nos diagramas do C4",
    "Uma zona com quatro colunas, uma por diagrama. Componentes: 1 tempo limite, na descrição do adaptador e na seta. "
    "2 repetição, na descrição do adaptador. 3 disjuntor, na descrição do adaptador. Contêineres: 4 fila, como "
    "contêiner novo. Implantação: 5 failover, como nó em espera em outra zona. Dinâmico: a ordem das tentativas e o "
    "disjuntor que abre, mostrados no exemplo arquitetural.",
    "CONFIABILIDADE (R)",
    [("Componentes", [("Tempo limite", "descrição e seta"), ("Repetição", "descrição do adaptador"),
                      ("Disjuntor", "descrição do adaptador")]),
     ("Contêineres", [("Fila", "contêiner novo")]),
     ("Implantação", [("Failover", "nó em espera")]),
     ("Dinâmico", [("Falha em ordem", "tentativas e disjuntor")])],
)
mapa_taticas(
    "s4-taticas-desempenho.svg", "Táticas de desempenho nos diagramas do C4",
    "Uma zona com quatro colunas, uma por diagrama. Componentes: 1 cache, na descrição do componente que lê. 2 limite de "
    "requisições, na descrição do adaptador e na seta. Contêineres: 3 processamento assíncrono, com a fila como "
    "contêiner novo. Implantação: 4 réplicas, com o número de cópias no canto do nó e o balanceador. Dinâmico: o pico "
    "de carga em ordem, quando a fila acumula.",
    "DESEMPENHO (P)",
    [("Componentes", [("Cache", "descrição de quem lê"), ("Limite", "descrição e seta")]),
     ("Contêineres", [("Assíncrono", "fila como contêiner")]),
     ("Implantação", [("Réplicas", "x2 no canto do nó")]),
     ("Dinâmico", [("Pico em ordem", "a fila acumula")])],
)
mapa_taticas(
    "s4-taticas-seguranca.svg", "Táticas de segurança nos diagramas do C4",
    "Uma zona com quatro colunas, uma por diagrama. Contêineres: 1 autenticação, com o provedor de identidade como "
    "sistema externo. 2 gateway de API, como contêiner ou nó de infraestrutura. Componentes: 3 autorização por perfil, "
    "num componente de controle de acesso. 4 trilha de auditoria, com o registrador e o banco só de inclusão. "
    "Implantação: o gateway na DMZ e o banco de auditoria na sub-rede de dados. Dinâmico: a tentativa negada em ordem.",
    "SEGURANÇA (F)",
    [("Contêineres", [("Autenticação", "provedor externo"), ("Gateway de API", "entrada única")]),
     ("Componentes", [("Autorização", "controle de acesso"), ("Auditoria", "registrador e banco")]),
     ("Implantação", [("Gateway e auditoria", "DMZ e sub-rede de dados", False)]),
     ("Dinâmico", [("Negação em ordem", "tentativa registrada")])],
)

print("figuras gravadas em", OUT)
