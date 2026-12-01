"""Testa o próprio validador: cada checagem precisa ser capaz de reprovar."""

from collections import Counter
from pathlib import Path
import tempfile
import unittest
from unittest import mock

import scripts.validate_content as validador

from scripts.validate_content import (
    Counts,
    ROOT,
    document_anchors,
    slugify,
    validate_exercises,
    validate_multiplatform,
    validate_oficina,
    validate_references,
    validate_session,
)


class ReferenciasTest(unittest.TestCase):
    def setUp(self):
        self.temporario = tempfile.TemporaryDirectory(dir=ROOT)
        self.diretorio = Path(self.temporario.name)
        self.pagina = self.diretorio / "pagina.md"

    def tearDown(self):
        self.temporario.cleanup()

    def validar(self, texto):
        errors, counts = [], Counts()
        validate_references(self.pagina, texto, errors, counts)
        return errors, counts

    def test_link_e_imagem_validos_nao_geram_erro(self):
        (self.diretorio / "destino.md").write_text("# Destino\n", encoding="utf-8")
        (self.diretorio / "figura.png").write_bytes(b"png")

        errors, counts = self.validar("[texto](destino.md)\n![Legenda](figura.png)\n")

        self.assertEqual([], errors)
        self.assertEqual(1, counts.images)

    def test_link_relativo_inexistente_e_reprovado(self):
        errors, _ = self.validar("[texto](sumiu.md)\n")

        self.assertTrue(any("sumiu.md" in erro for erro in errors), errors)

    def test_imagem_inexistente_e_reprovada(self):
        errors, _ = self.validar("![Legenda](sumiu.png)\n")

        self.assertTrue(any("sumiu.png" in erro for erro in errors), errors)

    def test_texto_alternativo_vazio_e_reprovado(self):
        (self.diretorio / "figura.png").write_bytes(b"png")

        errors, _ = self.validar("![](figura.png)\n")

        self.assertTrue(any("alternativo vazio" in erro for erro in errors), errors)

    def test_imagem_html_sem_src_e_reprovada_sem_quebrar(self):
        errors, counts = self.validar('<img alt="Diagrama">')

        self.assertTrue(any("sem origem" in erro for erro in errors), errors)
        self.assertEqual(1, counts.images)

    def test_ancora_inexistente_no_destino_e_reprovada(self):
        (self.diretorio / "destino.md").write_text("# Destino\n\n## Uma seção\n", encoding="utf-8")

        errors, _ = self.validar("[texto](destino.md#outra-secao)\n")

        self.assertTrue(any("âncora inexistente" in erro for erro in errors), errors)

    def test_ancora_de_cabecalho_existente_e_aceita(self):
        (self.diretorio / "destino.md").write_text("# Destino\n\n## Uma seção\n", encoding="utf-8")

        errors, _ = self.validar("[texto](destino.md#uma-secao)\n")

        self.assertEqual([], errors)

    def test_ancora_html_explicita_e_aceita(self):
        (self.diretorio / "destino.md").write_text(
            '# Destino\n\n<a id="ancora-preservada"></a>\n', encoding="utf-8"
        )

        errors, _ = self.validar("[texto](destino.md#ancora-preservada)\n")

        self.assertEqual([], errors)

    def test_cabecalho_dentro_de_bloco_cercado_nao_vira_ancora(self):
        (self.diretorio / "destino.md").write_text(
            "# Destino\n\n```bash\n## Não é cabeçalho\n```\n", encoding="utf-8"
        )

        errors, _ = self.validar("[texto](destino.md#nao-e-cabecalho)\n")

        self.assertTrue(any("âncora inexistente" in erro for erro in errors), errors)

    def test_referencia_sem_definicao_e_reprovada(self):
        errors, _ = self.validar("[texto][doc]\n![Legenda][img]\n")

        self.assertTrue(any("link sem definição" in erro for erro in errors), errors)
        self.assertTrue(any("imagem sem definição" in erro for erro in errors), errors)

    def test_referencia_com_definicao_quebrada_e_reprovada(self):
        errors, _ = self.validar("[texto][doc]\n\n[doc]: sumiu.md\n")

        self.assertTrue(any("sumiu.md" in erro for erro in errors), errors)

    def test_url_externa_nao_e_checada_no_disco(self):
        errors, _ = self.validar("[texto](https://example.org/pagina.md)\n")

        self.assertEqual([], errors)


class ExerciciosTest(unittest.TestCase):
    def setUp(self):
        self.pagina = ROOT / "docs" / "exercicios-ficticios.md"

    def validar(self, texto):
        errors, counts = [], Counts()
        validate_exercises(self.pagina, texto, errors, counts)
        return errors, counts

    RUBRICA = (
        "**Critérios de avaliação**\n\n| Critério | Peso | Evidência |\n|---|---|---|\n"
        "| Atores | 40% | ... |\n| Sistemas externos | 60% | ... |\n"
    )

    def test_pagina_sem_exercicio_numerado_e_reprovada(self):
        errors, _ = self.validar("## Exercícios aplicados\n\ntexto solto\n")

        self.assertTrue(any("sem exercício numerado" in erro for erro in errors), errors)

    def test_exercicio_com_rubrica_e_resposta_recolhivel_e_aceito(self):
        errors, counts = self.validar(
            "### 1. Contexto\n\nenunciado\n\n" + self.RUBRICA + '\n??? success "Ver resposta"\n    | a | b |\n'
        )

        self.assertEqual([], errors)
        self.assertEqual(1, counts.exercises)

    def test_resposta_em_details_cru_e_reprovada(self):
        errors, _ = self.validar(
            "### 1. Contexto\n\n" + self.RUBRICA + "\n<details><summary>Ver</summary>x</details>\n"
        )

        self.assertTrue(any("<details> cru" in erro for erro in errors), errors)

    def test_exercicio_sem_criterios_e_aceito(self):
        errors, _ = self.validar("### 1. Contexto\n\nenunciado sem critérios\n")

        self.assertEqual([], errors)

    def test_rubrica_sem_coluna_de_peso_e_reprovada(self):
        errors, _ = self.validar(
            "### 1. Contexto\n\n**Critérios de avaliação**\n\n"
            "| Critério | Evidência |\n|---|---|\n| Atores | ... |\n"
        )

        self.assertTrue(any("Critério | Peso" in erro for erro in errors), errors)

    def test_pesos_que_nao_somam_100_sao_reprovados(self):
        errors, _ = self.validar(
            "### 1. Contexto\n\n**Critérios de avaliação**\n\n| Critério | Peso | Evidência |\n|---|---|---|\n"
            "| Atores | 40% | ... |\n| Limites | 50% | ... |\n"
        )

        self.assertTrue(any("somam 90%" in erro for erro in errors), errors)


class MultiplataformaTest(unittest.TestCase):
    def setUp(self):
        self.pagina = ROOT / "docs" / "oficina-ficticia.md"

    def validar(self, texto):
        errors = []
        validate_multiplatform(self.pagina, texto, errors)
        return errors

    def test_aba_posix_sem_par_windows_e_reprovada(self):
        errors = self.validar('=== "macOS/Linux"\n\n    ls -la\n')

        self.assertTrue(any("sem a aba Windows" in erro for erro in errors), errors)

    def test_par_completo_e_aceito(self):
        errors = self.validar(
            '=== "macOS/Linux"\n\n    ls -la\n\n=== "Windows (PowerShell)"\n\n    dir\n'
        )

        self.assertEqual([], errors)

    def test_aba_windows_que_cita_o_linux_fecha_o_par(self):
        texto = '=== "macOS"\n\n    Cmd+S\n\n=== "Windows e Linux"\n\n    Ctrl+S\n'
        self.assertEqual([], self.validar(texto + "\n" + texto))

    def test_aba_macos_sem_par_continua_reprovada(self):
        errors = self.validar('=== "Windows e Linux"\n\n    Ctrl+S\n\n=== "macOS"\n\n    Cmd+S\n')

        self.assertTrue(any("'macOS' sem a aba Windows" in erro for erro in errors), errors)

    def test_marcador_de_aba_dentro_de_prosa_nao_conta(self):
        errors = self.validar('O agente escreve `tipo === "Atacado"` sem saber a convenção.\n')

        self.assertEqual([], errors)


class OficinaTest(unittest.TestCase):
    COMPLETA = (
        "# Oficina\n\nIntro.\n\n**Objetivo Bloom:** **Aplicar** algo.\n\n## Ferramenta\n\nDraw.io.\n\n"
        "**Decisão em foco:** fronteira.\n\n## Experimento A: abrir\n\nPassos.\n\n"
        "### Entrega mínima no tempo da aula\n\nO mínimo.\n"
    )

    def validar(self, texto):
        errors = []
        validate_oficina(ROOT / "docs" / "oficina-de-conteineres.md", texto, errors)
        return errors

    def test_oficina_completa_passa(self):
        self.assertEqual([], self.validar(self.COMPLETA))

    def test_cada_parte_ausente_e_reprovada(self):
        for parte, rotulo in (
            ("**Objetivo Bloom:**", "Objetivo Bloom"),
            ("## Ferramenta", "Ferramenta"),
            ("**Decisão em foco:**", "Decisão em foco"),
            ("## Experimento A", "Experimento A"),
            ("### Entrega mínima", "entrega mínima"),
        ):
            with self.subTest(parte=parte):
                errors = self.validar(self.COMPLETA.replace(parte, "Texto"))
                self.assertTrue(any(rotulo in e for e in errors), errors)

    def test_toda_oficina_e_pratica_e_nao_teoria(self):
        self.assertTrue(validador.eh_oficina("oficina-de-componentes.md"))
        self.assertFalse(validador.eh_oficina("conteineres.md"))


class ImagemDeclaradaTest(unittest.TestCase):
    """Imagem declarada com barra resolve na pasta da sessão, sem barra em docs/assets/images/."""

    SLUG = "sessao-99-teste"

    def setUp(self):
        self.temporario = tempfile.TemporaryDirectory(dir=ROOT)
        self.raiz = Path(self.temporario.name)
        self.docs = self.raiz / "docs"
        (self.docs / self.SLUG / "assets").mkdir(parents=True)
        (self.docs / "assets" / "images").mkdir(parents=True)

    def tearDown(self):
        self.temporario.cleanup()

    def validar(self, imagens):
        errors = []
        sessoes = {self.SLUG: ("Teste", True, imagens)}
        with mock.patch.multiple(
            validador,
            ROOT=self.raiz,
            DOCS=self.docs,
            IMAGES=self.docs / "assets" / "images",
            SESSOES=sessoes,
        ):
            validate_session(self.SLUG, errors, Counts(), Counter())
        return [erro for erro in errors if "imagem declarada" in erro]

    def test_caminho_com_barra_presente_na_pasta_da_sessao_e_aceito(self):
        (self.docs / self.SLUG / "assets" / "figura.png").write_bytes(b"png")

        self.assertEqual([], self.validar(("assets/figura.png",)))

    def test_caminho_com_barra_resolve_na_sessao_e_nao_em_assets_images(self):
        (self.docs / "assets" / "images" / "figura.png").write_bytes(b"png")

        erros = self.validar(("assets/figura.png",))

        self.assertEqual(1, len(erros), erros)
        self.assertIn(f"docs/{self.SLUG}/assets/figura.png", erros[0])


class SlugTest(unittest.TestCase):
    def test_slug_reproduz_a_ancora_do_python_markdown(self):
        self.assertEqual("de-prompt-engineering-para-context", slugify("De prompt engineering para context"))
        self.assertEqual("evidencia-empirica", slugify("Evidência empírica"))
        self.assertEqual("mcp-quando-conectar", slugify("MCP: quando conectar"))

    def test_ancoras_do_documento_reunem_cabecalhos_e_ancoras_html(self):
        anchors = document_anchors('# Título\n\n<a id="preservada"></a>\n\n## Outra seção\n')

        self.assertIn("titulo", anchors)
        self.assertIn("preservada", anchors)
        self.assertIn("outra-secao", anchors)


if __name__ == "__main__":
    unittest.main()
