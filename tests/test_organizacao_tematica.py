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
    SEM_TRANSICAO,
    SESSOES,
    paginas_fixas,
    strip_fences,
    thematic_pages,
)

COMPLETAS = tuple(slug for slug, (_, completa, _) in SESSOES.items() if completa)
LINHA_TABELA_RE = re.compile(r"(?m)^\|(?!-)(.+)\|[ \t]*$")
LINK_PAGINA_RE = re.compile(r"\[[^\]]+\]\(([a-z0-9.-]+\.md)\)")
MINUTOS_RE = re.compile(r"(\d+)\s*min")
TOTAL_RE = re.compile(r"\*\*(\d+)\s*min\*\*")


def tabela_do_roteiro(slug: str) -> str:
    texto = (DOCS / slug / "index.md").read_text(encoding="utf-8")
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
        for slug in COMPLETAS:
            for caminho in sorted((DOCS / slug).glob("*.md")):
                if caminho.name in SEM_TRANSICAO:
                    continue
                with self.subTest(slug=slug, pagina=caminho.name):
                    self.assertIn("**Próxima página:**", caminho.read_text(encoding="utf-8"))

    def test_roteiro_lista_todas_as_paginas_da_sessao_menos_o_indice(self):
        for slug in COMPLETAS:
            with self.subTest(slug=slug):
                no_disco = {p.name for p in (DOCS / slug).glob("*.md")} - {"index.md"}
                self.assertEqual(sorted(no_disco), sorted(paginas_do_roteiro(slug)))

    def test_roteiro_tem_linha_de_intervalo(self):
        """Exceção só por decisão registrada em [portoes] sessoes_sem_intervalo."""
        sem_intervalo = set(CONFIG.get("portoes", {}).get("sessoes_sem_intervalo", ()))
        for slug in COMPLETAS:
            if slug in sem_intervalo:
                continue
            with self.subTest(slug=slug):
                self.assertIn("Intervalo", tabela_do_roteiro(slug))

    def test_excecao_de_intervalo_so_vale_para_sessao_declarada(self):
        sem_intervalo = set(CONFIG.get("portoes", {}).get("sessoes_sem_intervalo", ()))
        self.assertLessEqual(sem_intervalo, set(SESSOES), "slug inexistente em sessoes_sem_intervalo")

    def test_roteiro_soma_a_duracao_declarada(self):
        """As linhas somam a duração de workshop.toml, e o total em negrito confere."""
        for slug in COMPLETAS:
            with self.subTest(slug=slug):
                linhas = linhas_do_roteiro(slug)
                totais = [m for m, _, total in linhas if total]
                soma = sum(m for m, _, total in linhas if not total)
                self.assertEqual([DURACAO[slug]], totais, "a última linha deve trazer o total em negrito")
                self.assertEqual(DURACAO[slug], soma)

    def test_ordem_do_nav_segue_a_ordem_do_roteiro(self):
        config = (DOCS.parent / "mkdocs.yml").read_text(encoding="utf-8")
        for slug in COMPLETAS:
            with self.subTest(slug=slug):
                no_nav = re.findall(rf"{slug}/([a-z0-9.-]+\.md)", config)
                self.assertEqual("index.md", no_nav[0])
                self.assertEqual(paginas_do_roteiro(slug), no_nav[1:])

    def test_paginas_de_papel_fixo_existem_em_sessao_completa(self):
        for slug in COMPLETAS:
            for nome in paginas_fixas(slug):
                with self.subTest(slug=slug, pagina=nome):
                    self.assertTrue((DOCS / slug / nome).is_file())


if __name__ == "__main__":
    unittest.main()
