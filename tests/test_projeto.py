"""Estrutura do projeto e coerência entre o disco, o nav e workshop.toml."""

import re
import unittest

from scripts.validate_content import CONFIG, DOCS, DURACAO, HORARIO, IMAGES, ROOT, SESSOES

ARQUIVOS_OBRIGATORIOS = (
    "README.md",
    "workshop.toml",
    "mkdocs.yml",
    "requirements.txt",
    "scripts/validate_content.py",
    "scripts/revisar_tom.py",
    "scripts/verificar_links.py",
    "scripts/validar_diagramas.py",
    "scripts/verificar_anonimizacao.py",
    "scripts/registrar_revisao.py",
    "revisao/registro.yml",
    "docs/index.md",
    "docs/referencia/bibliografia.md",
)
NAV_PAGINA_RE = re.compile(r"(?m):\s+[\"']?([\w./-]+\.md)[\"']?\s*$")


def duracao_legivel(minutos: int) -> str:
    horas, resto = divmod(minutos, 60)
    if horas and not resto:
        return f"{horas}h"
    if horas:
        return f"{horas}h{resto:02d}"
    return f"{resto} min"


class ParametrosTest(unittest.TestCase):
    def test_workshop_declara_titulo_e_idioma(self):
        self.assertTrue(CONFIG["workshop"]["titulo"].strip())
        self.assertEqual("pt-BR", CONFIG["workshop"]["idioma"])

    def test_ha_pelo_menos_uma_sessao_declarada(self):
        self.assertTrue(SESSOES)

    def test_slug_segue_o_padrao_sessao_nn(self):
        for slug in SESSOES:
            with self.subTest(slug=slug):
                self.assertRegex(slug, r"^sessao-\d{2}-[a-z0-9-]+$")

    def test_duracao_e_positiva(self):
        for slug, minutos in DURACAO.items():
            with self.subTest(slug=slug):
                self.assertGreater(minutos, 0)


class EstruturaTest(unittest.TestCase):
    def test_arquivos_obrigatorios_existem(self):
        for relativo in ARQUIVOS_OBRIGATORIOS:
            with self.subTest(arquivo=relativo):
                self.assertTrue((ROOT / relativo).is_file())

    def test_planejamento_fica_fora_do_site(self):
        self.assertFalse((DOCS / "planejamento").exists())

    def test_workshop_toml_cobre_as_sessoes_do_disco(self):
        no_disco = sorted(p.name for p in DOCS.iterdir() if p.name.startswith("sessao-"))
        self.assertEqual(sorted(SESSOES), no_disco)

    def test_toda_sessao_tem_indice(self):
        for slug in SESSOES:
            with self.subTest(slug=slug):
                self.assertTrue((DOCS / slug / "index.md").is_file())

    def test_toda_pagina_do_disco_aparece_no_nav(self):
        config = (ROOT / "mkdocs.yml").read_text(encoding="utf-8")
        declaradas = set(re.findall(r"([\w./-]+\.md)", config))

        for caminho in sorted(DOCS.rglob("*.md")):
            relativo = caminho.relative_to(DOCS).as_posix()
            with self.subTest(pagina=relativo):
                self.assertIn(relativo, declaradas)

    def test_o_nav_nao_aponta_para_pagina_inexistente(self):
        config = (ROOT / "mkdocs.yml").read_text(encoding="utf-8")

        for relativo in NAV_PAGINA_RE.findall(config):
            with self.subTest(pagina=relativo):
                self.assertTrue((DOCS / relativo).is_file())

    def test_toda_imagem_do_disco_e_usada_por_alguma_pagina(self):
        markdown = "\n".join(p.read_text(encoding="utf-8") for p in DOCS.rglob("*.md"))

        for imagem in sorted(list(IMAGES.glob("*.png")) + list(IMAGES.glob("*.svg"))):
            if imagem.stem == "favicon":
                continue
            with self.subTest(imagem=imagem.name):
                self.assertIn(imagem.name, markdown)

    def test_todo_svg_tem_titulo_e_descricao(self):
        """Acessibilidade: <title> e <desc> não vazios, filhos diretos da raiz <svg>."""
        from xml.etree import ElementTree

        ns = "{http://www.w3.org/2000/svg}"
        for imagem in sorted(IMAGES.glob("*.svg")):
            with self.subTest(imagem=imagem.name):
                raiz = ElementTree.parse(imagem).getroot()
                for tag in ("title", "desc"):
                    filho = raiz.find(f"{ns}{tag}")
                    if filho is None:
                        filho = raiz.find(tag)
                    self.assertIsNotNone(filho, f"<{tag}> ausente")
                    self.assertTrue((filho.text or "").strip(), f"<{tag}> vazio")

    def test_sessao_incompleta_tem_apenas_o_indice(self):
        for slug, (_, completa, _) in SESSOES.items():
            if completa:
                continue
            with self.subTest(slug=slug):
                self.assertEqual(["index.md"], [p.name for p in (DOCS / slug).glob("*.md")])

    def test_roteiro_declara_duracao_e_horario_do_workshop_toml(self):
        """O título do roteiro traz a duração e, se declarado, o horário."""
        for slug, (_, completa, _) in SESSOES.items():
            if not completa:
                continue
            with self.subTest(slug=slug):
                indice = (DOCS / slug / "index.md").read_text(encoding="utf-8")
                partes = [duracao_legivel(DURACAO[slug])]
                if slug in HORARIO:
                    partes.append(HORARIO[slug])
                self.assertIn(f"## Roteiro da sessão ({', '.join(partes)})", indice)


if __name__ == "__main__":
    unittest.main()
