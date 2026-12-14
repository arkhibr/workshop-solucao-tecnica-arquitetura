"""Invariantes da organização por tema e do roteiro cronometrado.

A teoria de cada sessão vive em páginas temáticas, uma por assunto. O roteiro
da sessão soma exatamente a duração declarada em workshop.toml.
"""

import re
import unittest

from scripts.validate_content import (
    CONFIG,
    DOCS,
    DURACAO,
    EM_PRODUCAO,
    SEM_TRANSICAO,
    SESSOES,
    exige_completude,
    paginas_fixas,
    strip_fences,
    thematic_pages,
)

COMPLETAS = tuple(slug for slug, (_, completa, _) in SESSOES.items() if completa)
# Completa e fora de produção: todas as exigências de estrutura valem.
PRONTAS = tuple(slug for slug in COMPLETAS if exige_completude(slug))
ROTEIROS = CONFIG.get("portoes", {}).get("roteiros", {})


def tem_roteiro(slug: str) -> bool:
    return "## Roteiro da sessão" in (DOCS / slug / "index.md").read_text(encoding="utf-8")


# Roteiros a conferir: o de toda sessão pronta e o de uma sessão em produção
# que já tenha roteiro escrito (o organizador escreve o roteiro antes das páginas).
COM_ROTEIRO = tuple(slug for slug in COMPLETAS if slug in PRONTAS or tem_roteiro(slug))
LINHA_TABELA_RE = re.compile(r"(?m)^\|(?!-)(.+)\|[ \t]*$")
LINK_PAGINA_RE = re.compile(r"\[[^\]]+\]\(([a-z0-9.-]+\.md)\)")
MINUTOS_RE = re.compile(r"(\d+)\s*min")
TOTAL_RE = re.compile(r"\*\*(\d+)\s*min\*\*")


def tabela_do_roteiro(slug: str) -> str:
    texto = (DOCS / slug / "index.md").read_text(encoding="utf-8")
    if "## Roteiro da sessão" not in texto:
        return ""  # test_sessao_pronta_tem_roteiro aponta a ausência
    return texto.split("## Roteiro da sessão", 1)[1].split("\n## ", 1)[0]


def linhas_do_roteiro(slug: str) -> list[tuple[int, list[str], bool]]:
    """Cada linha da tabela vira (minutos, páginas citadas, é a linha de total)."""
    linhas = []
    for bruta in LINHA_TABELA_RE.findall(tabela_do_roteiro(slug)):
        paginas = LINK_PAGINA_RE.findall(bruta)
        total = TOTAL_RE.search(bruta)
        if total:
            linhas.append((int(total.group(1)), paginas, True))
            continue
        encontrados = [int(m) for m in MINUTOS_RE.findall(bruta)]
        linhas.append((encontrados[0] if encontrados else 0, paginas, False))
    return linhas


def blocos_do_roteiro(slug: str) -> list[tuple[int, str]]:
    """(minutos, coluna Bloco) de cada linha com tempo, sem a linha de total."""
    blocos = []
    for bruta in LINHA_TABELA_RE.findall(tabela_do_roteiro(slug)):
        if TOTAL_RE.search(bruta):
            continue
        celulas = [c.strip() for c in bruta.split("|")]
        if len(celulas) < 4 or celulas[0] == "#":
            continue
        minutos = MINUTOS_RE.findall(celulas[3])
        if minutos:
            blocos.append((int(minutos[0]), celulas[2]))
    return blocos


def paginas_do_roteiro(slug: str) -> list[str]:
    """Páginas na ordem da primeira aparição no roteiro, sem repetição."""
    ordem = []
    for _, paginas, _ in linhas_do_roteiro(slug):
        for nome in paginas:
            if nome not in ordem:
                ordem.append(nome)
    return ordem


class OrganizacaoTematicaTest(unittest.TestCase):
    def test_nenhuma_sessao_tem_pagina_por_tipo_de_conteudo(self):
        for slug in SESSOES:
            for proibida in ("conceitos.md", "padroes-e-decisoes.md"):
                with self.subTest(slug=slug, pagina=proibida):
                    self.assertFalse((DOCS / slug / proibida).exists())

    def test_pagina_tematica_tem_um_unico_titulo_de_nivel_um(self):
        for slug in COMPLETAS:
            for nome in thematic_pages(DOCS / slug):
                with self.subTest(slug=slug, pagina=nome):
                    prosa = strip_fences((DOCS / slug / nome).read_text(encoding="utf-8"))
                    self.assertEqual(1, len(re.findall(r"(?m)^# ", prosa)))

    def test_pagina_tematica_abre_com_contexto_antes_da_primeira_secao(self):
        """Toda página é autocontida: o leitor pode chegar direto nela."""
        for slug in COMPLETAS:
            for nome in thematic_pages(DOCS / slug):
                with self.subTest(slug=slug, pagina=nome):
                    prosa = strip_fences((DOCS / slug / nome).read_text(encoding="utf-8"))
                    corpo = prosa.split("\n", 1)[1]
                    abertura = corpo.split("\n## ", 1)[0].strip()
                    abertura = re.sub(r"<a\s+id=\"[^\"]+\"></a>", "", abertura).strip()
                    self.assertGreaterEqual(len(abertura.split()), 20)

    def test_paginas_encadeiam_ate_a_ultima_da_sessao(self):
        for slug in PRONTAS:
            for caminho in sorted((DOCS / slug).glob("*.md")):
                if caminho.name in SEM_TRANSICAO:
                    continue
                with self.subTest(slug=slug, pagina=caminho.name):
                    self.assertIn("**Próxima página:**", caminho.read_text(encoding="utf-8"))

    def test_roteiro_lista_todas_as_paginas_da_sessao_menos_o_indice(self):
        for slug in PRONTAS:
            with self.subTest(slug=slug):
                no_disco = {p.name for p in (DOCS / slug).glob("*.md")} - {"index.md"}
                self.assertEqual(sorted(no_disco), sorted(paginas_do_roteiro(slug)))

    def test_roteiro_tem_linha_de_intervalo(self):
        """Exceção só por decisão registrada em [portoes] sessoes_sem_intervalo."""
        sem_intervalo = set(CONFIG.get("portoes", {}).get("sessoes_sem_intervalo", ()))
        for slug in COM_ROTEIRO:
            if slug in sem_intervalo:
                continue
            with self.subTest(slug=slug):
                self.assertIn("Intervalo", tabela_do_roteiro(slug))

    def test_excecao_de_intervalo_so_vale_para_sessao_declarada(self):
        sem_intervalo = set(CONFIG.get("portoes", {}).get("sessoes_sem_intervalo", ()))
        self.assertLessEqual(sem_intervalo, set(SESSOES), "slug inexistente em sessoes_sem_intervalo")

    def test_roteiro_soma_a_duracao_declarada(self):
        """As linhas somam a duração de workshop.toml, e o total em negrito confere."""
        for slug in COM_ROTEIRO:
            with self.subTest(slug=slug):
                linhas = linhas_do_roteiro(slug)
                totais = [m for m, _, total in linhas if total]
                soma = sum(m for m, _, total in linhas if not total)
                self.assertEqual([DURACAO[slug]], totais, "a última linha deve trazer o total em negrito")
                self.assertEqual(DURACAO[slug], soma)

    def test_ordem_do_nav_segue_a_ordem_do_roteiro(self):
        config = (DOCS.parent / "zensical.toml").read_text(encoding="utf-8")
        for slug in PRONTAS:
            with self.subTest(slug=slug):
                no_nav = re.findall(rf"{slug}/([a-z0-9.-]+\.md)", config)
                self.assertEqual("index.md", no_nav[0])
                self.assertEqual(paginas_do_roteiro(slug), no_nav[1:])

    def test_paginas_de_papel_fixo_existem_em_sessao_completa(self):
        for slug in PRONTAS:
            for nome in paginas_fixas(slug):
                with self.subTest(slug=slug, pagina=nome):
                    self.assertTrue((DOCS / slug / nome).is_file())


    def test_roteiro_segue_os_blocos_declarados_em_portoes(self):
        """[portoes.roteiros.<slug>]: número de blocos, minutos de cada um e tipos (Teoria, Prática)."""
        for slug, regra in ROTEIROS.items():
            if slug not in COM_ROTEIRO:
                continue
            with self.subTest(slug=slug):
                blocos = blocos_do_roteiro(slug)
                self.assertEqual(int(regra["blocos"]), len(blocos), "número de blocos com tempo")
                if "minutos_por_bloco" in regra:
                    self.assertEqual(
                        [int(regra["minutos_por_bloco"])] * len(blocos), [m for m, _ in blocos]
                    )
                for tipo, quantidade in regra.get("tipos", {}).items():
                    achados = [b for _, b in blocos if re.search(rf"\b{re.escape(tipo)}\b", b, re.IGNORECASE)]
                    self.assertEqual(int(quantidade), len(achados), f"blocos de {tipo}")

    def test_regras_de_roteiro_e_producao_citam_sessoes_completas(self):
        completas = set(COMPLETAS)
        self.assertLessEqual(set(ROTEIROS), set(SESSOES), "slug inexistente em [portoes.roteiros]")
        self.assertLessEqual(set(EM_PRODUCAO), completas, "sessoes_em_producao só aceita sessão completa")

    def test_sessao_pronta_tem_roteiro(self):
        for slug in PRONTAS:
            with self.subTest(slug=slug):
                self.assertTrue(tem_roteiro(slug))


class BlocosDoRoteiroTest(unittest.TestCase):
    """A leitura da tabela do roteiro precisa reconhecer os blocos e reprovar desvios."""

    TABELA = (
        "| # | Página | Bloco | Tempo | Resultado esperado |\n|---|---|---|---|---|\n"
        "| 1 | [Contêineres](conteineres.md) | Teoria: contêineres | 20 min | x |\n"
        "| 2 | [Oficina](oficina-de-ferramentas.md) | Prática: contêineres | 20 min | x |\n"
        "| | Depois da aula: [Síntese](sintese-e-referencias.md) | | | x |\n"
        "| | | | **40 min** | |\n"
    )

    def test_conta_blocos_com_tempo_e_ignora_total_e_linha_sem_tempo(self):
        import unittest.mock as mock

        with mock.patch(f"{__name__}.tabela_do_roteiro", return_value=self.TABELA):
            self.assertEqual([(20, "Teoria: contêineres"), (20, "Prática: contêineres")], blocos_do_roteiro("s"))


if __name__ == "__main__":
    unittest.main()
