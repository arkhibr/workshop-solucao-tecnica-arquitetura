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
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" role="img" aria-labelledby="title desc">\n'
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

print("figuras gravadas em", OUT)
