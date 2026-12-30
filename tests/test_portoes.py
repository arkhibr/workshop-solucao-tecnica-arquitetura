"""Testa os scripts dos portões G4, G5, G6 e G7: cada checagem precisa ser capaz de reprovar."""

from pathlib import Path
import base64
import subprocess
import sys
import zlib
from urllib.parse import quote
import tempfile
import unittest

import registro_revisao
import scripts.validar_diagramas as g6
import scripts.verificar_links as g5
from scripts.validate_content import CONFIG, ROOT


def processo(codigo=0, saida="", erro=""):
    return subprocess.CompletedProcess([], codigo, saida, erro)


class ParametrosDosPortoesTest(unittest.TestCase):
    def test_portoes_declaram_tentativas_e_links_ignorados(self):
        portoes = CONFIG["portoes"]
        self.assertGreaterEqual(int(portoes["links_externos_tentativas"]), 1)
        self.assertIsInstance(portoes["links_ignorados"], list)

    def test_g6_declara_pasta_de_diagramas_e_imagens_exportadas(self):
        parametros = g6.carregar_parametros()
        self.assertEqual(ROOT / "exemplos", parametros.pasta)
        self.assertEqual(ROOT / "docs" / "assets" / "images", parametros.imagens)
        self.assertTrue(set(parametros.formatos) <= {"svg", "png"} and parametros.formatos)


class LinksExternosTest(unittest.TestCase):
    def test_extrai_links_de_markdown_e_ignora_blocos_de_codigo(self):
        texto = (
            "Veja [a doc](https://docs.docker.com/build/).\n"
            "Fonte: <https://example.org/a>, e também https://example.org/b.\n"
            "```bash\ncurl https://nao-conta.example.org\n```\n"
        )
        self.assertEqual(
            ["https://docs.docker.com/build/", "https://example.org/a", "https://example.org/b"],
            g5.extrair_links(texto),
        )

    def test_ignora_codigo_inline_e_enderecos_locais(self):
        texto = (
            "Abra `http://localhost:8080/` no navegador ou http://127.0.0.1:3000/saude.\n"
            "Comando: `curl https://exemplo-em-codigo.example.org`.\n"
            "Fonte: <https://docs.docker.com/build/building/multi-stage/>\n"
        )
        self.assertEqual(["https://docs.docker.com/build/building/multi-stage/"], g5.extrair_links(texto))

    def test_nova_tentativa_ate_responder(self):
        respostas = iter([(False, "HTTP 503"), (True, "200")])
        ok, motivo = g5.verificar("https://x", 3, consulta=lambda _: next(respostas), espera=0)
        self.assertTrue(ok)
        self.assertEqual("200", motivo)

    def test_reprova_depois_de_esgotar_as_tentativas(self):
        chamadas = []

        def falha(url):
            chamadas.append(url)
            return False, "HTTP 404"

        ok, motivo = g5.verificar("https://x", 3, consulta=falha, espera=0)
        self.assertFalse(ok)
        self.assertEqual(3, len(chamadas))
        self.assertEqual("HTTP 404", motivo)


MODELO = (
    '<mxGraphModel><root><mxCell id="0"/><mxCell id="1" parent="0"/>'
    '<mxCell id="2" value="Sistema" vertex="1" parent="1"><mxGeometry as="geometry"/></mxCell>'
    "</root></mxGraphModel>"
)
MODELO_VAZIO = '<mxGraphModel><root><mxCell id="0"/><mxCell id="1" parent="0"/></root></mxGraphModel>'
SVG = '<svg xmlns="http://www.w3.org/2000/svg" width="10" height="10"></svg>'


def compactar(xml: str) -> str:
    compressor = zlib.compressobj(9, zlib.DEFLATED, -15)
    return base64.b64encode(compressor.compress(quote(xml, safe="").encode()) + compressor.flush()).decode()


def mxfile(*paginas: tuple[str, str]) -> str:
    corpo = "".join(f'<diagram id="d{i}" name="{nome}">{conteudo}</diagram>' for i, (nome, conteudo) in enumerate(paginas))
    return f'<mxfile host="app.diagrams.net">{corpo}</mxfile>'


class DiagramasTest(unittest.TestCase):
    def setUp(self):
        self.temporario = tempfile.TemporaryDirectory(dir=ROOT)
        raiz = Path(self.temporario.name)
        self.parametros = g6.Parametros(pasta=raiz / "exemplos", imagens=raiz / "imagens", formatos=("svg", "png"))
        self.parametros.pasta.mkdir()
        self.parametros.imagens.mkdir()

    def tearDown(self):
        self.temporario.cleanup()

    def diagrama(self, conteudo: str, nome="contexto") -> Path:
        arquivo = self.parametros.pasta / f"{nome}.drawio"
        arquivo.write_text(conteudo, encoding="utf-8")
        return arquivo

    def imagem(self, nome: str, conteudo: str = SVG) -> None:
        (self.parametros.imagens / nome).write_text(conteudo, encoding="utf-8")

    def erros(self, arquivo: Path) -> list[str]:
        return g6.validar_arquivo(arquivo, self.parametros)

    def test_diagrama_em_xml_puro_com_imagem_e_aceito(self):
        self.imagem("contexto.svg")
        self.assertEqual([], self.erros(self.diagrama(mxfile(("Contexto", MODELO)))))

    def test_diagrama_compactado_pelo_draw_io_e_aceito(self):
        self.imagem("contexto.svg")
        self.assertEqual([], self.erros(self.diagrama(mxfile(("Contexto", compactar(MODELO))))))

    def test_xml_invalido_e_reprovado(self):
        erros = self.erros(self.diagrama("<mxfile><diagram>"))
        self.assertTrue(any("XML inválido" in e for e in erros), erros)

    def test_raiz_diferente_de_mxfile_e_reprovada(self):
        erros = self.erros(self.diagrama("<svg></svg>"))
        self.assertTrue(any("mxfile" in e for e in erros), erros)

    def test_arquivo_sem_pagina_e_reprovado(self):
        erros = self.erros(self.diagrama("<mxfile></mxfile>"))
        self.assertTrue(any("nenhuma página" in e for e in erros), erros)

    def test_pagina_compactada_corrompida_e_reprovada(self):
        erros = self.erros(self.diagrama(mxfile(("Contexto", "nao-e-base64!"))))
        self.assertTrue(any("ilegível" in e for e in erros), erros)

    def test_pagina_sem_nome_e_reprovada(self):
        erros = self.erros(self.diagrama(f"<mxfile><diagram>{MODELO}</diagram></mxfile>"))
        self.assertTrue(any("sem nome" in e for e in erros), erros)

    def test_pagina_sem_elemento_desenhado_e_reprovada(self):
        self.imagem("contexto.svg")
        erros = self.erros(self.diagrama(mxfile(("Contexto", MODELO_VAZIO))))
        self.assertTrue(any("sem nenhum elemento" in e for e in erros), erros)

    def test_imagem_exportada_ausente_e_reprovada(self):
        erros = self.erros(self.diagrama(mxfile(("Contexto", MODELO))))
        self.assertTrue(any("imagem exportada ausente" in e for e in erros), erros)

    def test_imagem_exportada_invalida_e_reprovada(self):
        self.imagem("contexto.png", "não é PNG")
        erros = self.erros(self.diagrama(mxfile(("Contexto", MODELO))))
        self.assertTrue(any("imagem exportada inválida" in e for e in erros), erros)

    def test_varias_paginas_exigem_uma_imagem_por_pagina(self):
        self.imagem("c4-contexto.svg")
        arquivo = self.diagrama(mxfile(("Contexto", MODELO), ("Contêineres", MODELO)), nome="c4")
        erros = self.erros(arquivo)
        self.assertEqual(1, len(erros), erros)
        self.assertIn("c4-conteineres", erros[0])
        self.imagem("c4-conteineres.svg")
        self.assertEqual([], self.erros(arquivo))

    def niveis(self):
        return g6.Parametros(
            self.parametros.pasta, self.parametros.imagens, ("svg",),
            niveis=(("conteineres", "[Contêiner"), ("componentes", "[Componente")),
        )

    def test_diagrama_de_conteineres_sem_conteiner_e_reprovado(self):
        self.imagem("vistorias-conteineres.svg")
        arquivo = self.diagrama(mxfile(("Contêineres", MODELO)), nome="vistorias-conteineres")
        erros = g6.validar_arquivo(arquivo, self.niveis())
        self.assertTrue(any("[Contêiner" in e for e in erros), erros)

    def test_diagrama_de_conteineres_com_conteiner_em_html_e_aceito(self):
        modelo = MODELO.replace(
            'value="Sistema"', 'value="&lt;b&gt;API&lt;/b&gt;&lt;div&gt;[Cont&amp;ecirc;iner: Java]&lt;/div&gt;"'
        )
        self.imagem("vistorias-conteineres.svg")
        arquivo = self.diagrama(mxfile(("Contêineres", modelo)), nome="vistorias-conteineres")
        self.assertEqual([], g6.validar_arquivo(arquivo, self.niveis()))

    def test_diagrama_de_componentes_compactado_e_conferido(self):
        self.imagem("api-componentes.svg")
        arquivo = self.diagrama(mxfile(("Componentes", compactar(MODELO))), nome="api-componentes")
        erros = g6.validar_arquivo(arquivo, self.niveis())
        self.assertTrue(any("[Componente" in e for e in erros), erros)

    def test_diagrama_de_contexto_nao_exige_nivel(self):
        self.imagem("contexto.svg")
        self.assertEqual([], g6.validar_arquivo(self.diagrama(mxfile(("Contexto", MODELO))), self.niveis()))

    def dinamico(self):
        return g6.Parametros(self.parametros.pasta, self.parametros.imagens, ("svg",), dinamico=("dinamico", 2))

    def seta(self, rotulo: str, id_: str) -> str:
        return (f'<mxCell id="{id_}" value="{rotulo}" edge="1" parent="1" source="2" target="2">'
                '<mxGeometry relative="1" as="geometry"/></mxCell>')

    def test_diagrama_dinamico_sem_setas_numeradas_e_reprovado(self):
        self.imagem("falha-dinamico.svg")
        modelo = MODELO.replace("</root>", self.seta("chama", "e1") + "</root>")
        erros = g6.validar_arquivo(self.diagrama(mxfile(("Dinâmico", modelo)), nome="falha-dinamico"), self.dinamico())
        self.assertTrue(any("seta(s) numerada(s)" in e for e in erros), erros)

    def test_diagrama_dinamico_fora_de_sequencia_e_reprovado(self):
        self.imagem("falha-dinamico.svg")
        modelo = MODELO.replace("</root>", self.seta("1. chama", "e1") + self.seta("3. grava", "e2") + "</root>")
        erros = g6.validar_arquivo(self.diagrama(mxfile(("Dinâmico", modelo)), nome="falha-dinamico"), self.dinamico())
        self.assertTrue(any("fora de sequência" in e for e in erros), erros)

    def test_diagrama_dinamico_numerado_em_html_e_aceito(self):
        self.imagem("falha-dinamico.svg")
        modelo = MODELO.replace(
            "</root>", self.seta("1. chama&lt;br&gt;[JSON/HTTPS]", "e1") + self.seta("2. grava", "e2") + "</root>"
        )
        arquivo = self.diagrama(mxfile(("Dinâmico", modelo)), nome="falha-dinamico")
        self.assertEqual([], g6.validar_arquivo(arquivo, self.dinamico()))

    def test_g6_declara_a_regra_do_diagrama_dinamico(self):
        self.assertEqual(("dinamico", 2), g6.carregar_parametros().dinamico)

    def test_g6_declara_os_niveis_de_conteineres_componentes_e_implantacao(self):
        self.assertEqual(
            {"conteineres": "[Contêiner", "componentes": "[Componente", "implantacao": "[Nó de implantação"},
            dict(g6.carregar_parametros().niveis),
        )

    def test_copia_para_download_ausente_ou_diferente_e_reprovada(self):
        downloads = self.parametros.pasta.parent / "downloads"
        downloads.mkdir()
        parametros = g6.Parametros(self.parametros.pasta, self.parametros.imagens, ("svg",), downloads)
        self.imagem("contexto.svg")
        arquivo = self.diagrama(mxfile(("Contexto", MODELO)))
        self.assertTrue(any("cópia para download ausente" in e for e in g6.validar_arquivo(arquivo, parametros)))
        (downloads / "contexto.drawio").write_text("<mxfile/>", encoding="utf-8")
        self.assertTrue(any("diferente" in e for e in g6.validar_arquivo(arquivo, parametros)))
        (downloads / "contexto.drawio").write_bytes(arquivo.read_bytes())
        self.assertEqual([], g6.validar_arquivo(arquivo, parametros))

    def test_copia_para_download_sem_original_e_reprovada(self):
        downloads = self.parametros.pasta.parent / "downloads"
        downloads.mkdir()
        (downloads / "sobrou.drawio").write_text("<mxfile/>", encoding="utf-8")
        parametros = g6.Parametros(self.parametros.pasta, self.parametros.imagens, ("svg",), downloads)
        self.assertTrue(any("sobrou.drawio" in e for e in g6.copias_orfas([], parametros)))

    def test_g6_declara_a_pasta_das_copias_para_download(self):
        self.assertEqual(ROOT / "docs" / "assets" / "diagramas", g6.carregar_parametros().downloads)

    def test_diagramas_gerados_estao_atualizados(self):
        resultado = subprocess.run(
            [sys.executable, "scripts/gerar_diagramas.py", "--verificar"], cwd=ROOT, capture_output=True, text=True
        )
        self.assertEqual(0, resultado.returncode, resultado.stderr)

    def test_figuras_de_conceito_estao_iguais_ao_gerador(self):
        """scripts/gerar_figuras.py, rodado numa cópia isolada, reproduz cada SVG publicado."""
        import shutil

        with tempfile.TemporaryDirectory() as pasta:
            raiz = Path(pasta)
            (raiz / "scripts").mkdir()
            (raiz / "docs" / "assets" / "images").mkdir(parents=True)
            shutil.copy(ROOT / "scripts" / "gerar_figuras.py", raiz / "scripts")
            resultado = subprocess.run(
                [sys.executable, "-I", "scripts/gerar_figuras.py"], cwd=raiz, capture_output=True, text=True
            )
            self.assertEqual(0, resultado.returncode, resultado.stderr)
            geradas = sorted((raiz / "docs" / "assets" / "images").glob("*.svg"))
            self.assertTrue(geradas)
            for gerada in geradas:
                with self.subTest(figura=gerada.name):
                    publicada = ROOT / "docs" / "assets" / "images" / gerada.name
                    self.assertTrue(publicada.is_file())
                    self.assertEqual(gerada.read_bytes(), publicada.read_bytes(), "rode scripts/gerar_figuras.py")

    def test_diagramas_do_repositorio_passam(self):
        resultado = subprocess.run(
            [sys.executable, "scripts/validar_diagramas.py"], cwd=ROOT, capture_output=True, text=True
        )
        self.assertEqual(0, resultado.returncode, resultado.stderr)


class RegistroDeRevisaoTest(unittest.TestCase):
    def setUp(self):
        self.temporario = tempfile.TemporaryDirectory()
        self.raiz = Path(self.temporario.name)
        (self.raiz / "docs").mkdir()
        self.pagina = self.raiz / "docs" / "index.md"
        self.pagina.write_text("# Início\n", encoding="utf-8")

    def tearDown(self):
        self.temporario.cleanup()

    def entrada(self, **mudancas):
        base = {
            "caminho": "docs/index.md",
            "autor": "wksp-organizador",
            "humanizer": "ok",
            "tom": "ok",
            "sha256": registro_revisao.sha256(self.pagina),
            "curadoria": "pendente",
        }
        base.update(mudancas)
        return base

    def problemas(self, registro):
        return registro_revisao.problemas(registro, ["docs/index.md"], self.raiz)

    def test_registro_completo_passa(self):
        self.assertEqual([], self.problemas([self.entrada()]))

    def test_pagina_sem_registro_e_reprovada(self):
        self.assertTrue(any("sem registro" in e for e in self.problemas([])))

    def test_pagina_alterada_depois_do_registro_e_reprovada(self):
        registro = [self.entrada()]
        self.pagina.write_text("# Início\n\nTexto novo.\n", encoding="utf-8")
        self.assertTrue(any("hash não confere" in e for e in self.problemas(registro)))

    def test_humanizer_pendente_e_reprovado(self):
        self.assertTrue(any("humanizer" in e for e in self.problemas([self.entrada(humanizer="pendente")])))

    def test_registro_de_arquivo_inexistente_e_reprovado(self):
        erros = self.problemas([self.entrada(), self.entrada(caminho="docs/sumiu.md")])
        self.assertTrue(any("sumiu.md" in e for e in erros), erros)

    def test_paginas_do_nav_saem_do_zensical(self):
        paginas = registro_revisao.paginas_do_nav()
        self.assertIn("docs/index.md", paginas)
        self.assertIn("docs/referencia/bibliografia.md", paginas)


class TomTest(unittest.TestCase):
    def test_modo_estrito_reprova_texto_com_cacoete(self):
        with tempfile.TemporaryDirectory(dir=ROOT) as pasta:
            pagina = Path(pasta) / "pagina.md"
            pagina.write_text("# Título\n\nA gente usa isso pra tudo, e é isso que importa.\n", encoding="utf-8")
            relativo = pagina.relative_to(ROOT).as_posix()
            resultado = subprocess.run(
                [sys.executable, "scripts/revisar_tom.py", "--caminho", relativo, "--estrito"],
                cwd=ROOT, capture_output=True, text=True,
            )
        self.assertEqual(1, resultado.returncode, resultado.stdout)

    def rodar_estrito(self, texto):
        with tempfile.TemporaryDirectory(dir=ROOT) as pasta:
            pagina = Path(pasta) / "pagina.md"
            pagina.write_text(texto, encoding="utf-8")
            relativo = pagina.relative_to(ROOT).as_posix()
            return subprocess.run(
                [sys.executable, "scripts/revisar_tom.py", "--caminho", relativo, "--estrito"],
                cwd=ROOT, capture_output=True, text=True,
            )

    def test_titulo_obrigatorio_do_padrao_nao_conta_como_titulo_oracao(self):
        resultado = self.rodar_estrito("# Título\n\n## Como conduzir\n\n- Abra a sessão com a enquete de 4 perguntas.\n")
        self.assertEqual(0, resultado.returncode, resultado.stdout)

    def test_outro_titulo_oracao_continua_reprovado(self):
        resultado = self.rodar_estrito("# Título\n\n## Como desenhar o contexto\n\n- Use as 4 formas do modelo C4.\n")
        self.assertEqual(1, resultado.returncode, resultado.stdout)
        self.assertIn("TITULO-ORACAO", resultado.stdout)


if __name__ == "__main__":
    unittest.main()
