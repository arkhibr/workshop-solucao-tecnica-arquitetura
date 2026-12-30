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

    def test_modelo_dinamico_comporta_os_rotulos_definitivos_do_exercicio_1(self):
        """O participante troca os textos do modelo pelos do exercício 1, que são mais longos."""
        modelo = g.modelo_dinamico()
        resposta = {(r.origem, r.destino): r for r in g.contratacao_falha_inventario().relacoes}
        nomes = {"a": "loja", "b": "api", "fila": "fila", "externo": "inventario"}
        por_id = {e.id: e for e in g.contratacao_falha_inventario().elementos}
        for e in modelo.elementos:
            if e.id in nomes:
                e.nome, e.descricao, e.tecnologia = (por_id[nomes[e.id]].nome, por_id[nomes[e.id]].descricao,
                                                     por_id[nomes[e.id]].tecnologia)
        for r in modelo.relacoes:
            definitiva = resposta[(nomes[r.origem], nomes[r.destino])]
            r.rotulo, r.tecnologia, r.quebra = definitiva.rotulo, definitiva.tecnologia, definitiva.quebra
            r.rotulo_em = definitiva.rotulo_em
        self.assertEqual([], g.conferir_implantacao(modelo))

    def test_rotulos_do_drawio_da_s4_ficam_onde_o_svg_mostra(self):
        """No .drawio, o deslocamento parte do meio da seta real, como o draw.io calcula."""
        import xml.etree.ElementTree as ET
        for fabrica in g.DIAGRAMAS:
            d = fabrica()
            if not d.grande or d.somente_svg:
                continue
            raiz = ET.fromstring(g.gerar_drawio(d))
            celulas = {c.get("id"): c for c in raiz.iter("mxCell")}
            for i, r in enumerate(d.relacoes, start=1):
                if not r.rotulo_em:
                    continue
                with self.subTest(diagrama=d.nome, seta=r.rotulo):
                    offset = celulas[f"rel-{i}"].find("mxGeometry/mxPoint[@as='offset']")
                    mx, my = g.meio_da_seta(g.pontos_seta(d, r))
                    dx, dy = (float(offset.get("x")), float(offset.get("y"))) if offset is not None else (0, 0)
                    self.assertAlmostEqual(r.rotulo_em[0], mx + dx, delta=1)
                    self.assertAlmostEqual(r.rotulo_em[1], my + dy, delta=1)

    def test_cada_uma_das_13_taticas_tem_ficha_com_antes_e_depois(self):
        paginas = " ".join(p.read_text(encoding="utf-8") for p in DOCS.glob("taticas-de-*.md"))
        fichas = set(re.findall(r"s4-ficha-([a-z-]+)-antes\.svg", paginas))
        self.assertEqual(13, len(fichas))
        for ficha in fichas:
            with self.subTest(ficha=ficha):
                self.assertIn(f"s4-ficha-{ficha}-depois.svg", paginas)


if __name__ == "__main__":
    unittest.main()
