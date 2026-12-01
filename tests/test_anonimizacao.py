"""Anonimização pedida pelo solicitante e insumos fora do repositório público."""

from pathlib import Path
import subprocess
import tempfile
import unittest

import scripts.verificar_anonimizacao as anonimizacao
from scripts.validate_content import ROOT

VETADO = [(len("orbita"), anonimizacao.hash_termo("orbita"))]


class AnonimizacaoTest(unittest.TestCase):
    def test_ha_termo_vetado_declarado_so_como_hash(self):
        vetados = anonimizacao.carregar_vetados()
        self.assertTrue(vetados)
        for tamanho, digest in vetados:
            self.assertGreater(tamanho, 0)
            self.assertRegex(digest, r"^[0-9a-f]{64}$")

    def test_repositorio_nao_contem_termo_vetado(self):
        erros = anonimizacao.problemas()
        self.assertEqual([], erros, "\n" + "\n".join(erros))

    def test_termo_e_encontrado_sem_acento_e_dentro_de_outra_palavra(self):
        for texto in ("A Órbita lançou", "ORBITATech", "sistema-orbita"):
            with self.subTest(texto=texto):
                self.assertTrue(anonimizacao.ocorrencias(texto, VETADO))

    def test_texto_sem_o_termo_passa(self):
        self.assertEqual(0, anonimizacao.ocorrencias("Órbitas não, só a solução fictícia", [(7, "0" * 64)]))

    def test_nome_de_arquivo_e_diagrama_compactado_sao_conferidos(self):
        import base64, zlib
        from urllib.parse import quote

        with tempfile.TemporaryDirectory() as pasta:
            raiz = Path(pasta)
            (raiz / "orbita.md").write_text("texto neutro\n", encoding="utf-8")
            compressor = zlib.compressobj(9, zlib.DEFLATED, -15)
            pagina = base64.b64encode(
                compressor.compress(quote('<mxGraphModel value="Orbita"/>', safe="").encode()) + compressor.flush()
            ).decode()
            (raiz / "c4.drawio").write_text(f'<mxfile><diagram name="p">{pagina}</diagram></mxfile>', encoding="utf-8")
            erros = anonimizacao.problemas(raiz, VETADO)
        self.assertTrue(any("nome do arquivo" in e for e in erros), erros)
        self.assertTrue(any("c4.drawio" in e for e in erros), erros)


class InsumosTest(unittest.TestCase):
    def test_nenhum_documento_do_office_ou_pdf_e_versionado(self):
        resultado = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True)
        if resultado.returncode != 0:
            self.skipTest("fora de um repositório git")
        proibidos = [f for f in resultado.stdout.splitlines() if Path(f).suffix.lower() in {".docx", ".doc", ".pptx", ".xlsx", ".pdf"}]
        self.assertEqual([], proibidos)


if __name__ == "__main__":
    unittest.main()
