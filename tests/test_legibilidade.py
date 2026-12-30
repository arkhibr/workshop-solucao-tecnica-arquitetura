"""Legibilidade dos diagramas da S4 (ARKH-176).

Os diagramas da sessão 4 usam o desenho com letras grandes da S3 (nome em 18 px
e texto em 15 px). Este teste reprova texto que não cabe na caixa, rótulo de
seta sobre caixa ou sobre outro rótulo, seta escondida e borda que corta rótulo.
"""

import re
import sys
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "scripts"))

import gerar_diagramas as g  # noqa: E402

DOCS = RAIZ / "docs" / "sessao-04-c4-taticas"


class LegibilidadeS4Test(unittest.TestCase):
    def test_diagramas_da_s4_sem_problema_de_leitura(self):
        for fabrica in g.DIAGRAMAS:
            d = fabrica()
            if not d.grande:
                continue
            with self.subTest(diagrama=d.nome):
                self.assertEqual([], g.conferir_implantacao(d))

    def test_diagramas_da_s4_usam_letra_igual_ou_maior_que_a_da_s3(self):
        for fabrica in g.DIAGRAMAS:
            d = fabrica()
            if not d.grande:
                continue
            with self.subTest(diagrama=d.nome):
                self.assertLessEqual(d.largura, 1120, "largura maior que a dos diagramas completos da S3")

    def test_cada_uma_das_13_taticas_tem_ficha_com_antes_e_depois(self):
        paginas = " ".join(p.read_text(encoding="utf-8") for p in DOCS.glob("taticas-de-*.md"))
        fichas = set(re.findall(r"s4-ficha-([a-z-]+)-antes\.svg", paginas))
        self.assertEqual(13, len(fichas))
        for ficha in fichas:
            with self.subTest(ficha=ficha):
                self.assertIn(f"s4-ficha-{ficha}-depois.svg", paginas)


if __name__ == "__main__":
    unittest.main()
