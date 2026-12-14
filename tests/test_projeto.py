"""Estrutura do projeto e coerência entre o disco, o nav e workshop.toml."""

import re
import unittest

from scripts.validate_content import CONFIG, DOCS, DURACAO, EM_PRODUCAO, IMAGES, ROOT, SESSOES

ARQUIVOS_OBRIGATORIOS = (
    "README.md",
    "workshop.toml",
    "zensical.toml",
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
NAV_PAGINA_RE = re.compile(r"(?m)=\s+[\"']([\w./-]+\.md)[\"']\s*\}")


DIA_DA_SEMANA_RE = re.compile(
    r"(segunda|terça|terca|quarta|quinta|sexta)(-feira)?|s[áa]bado|domingo", re.IGNORECASE
)
TITULO_ROTEIRO_RE = re.compile(r"(?m)^## Roteiro da sessão.*$")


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
        config = (ROOT / "zensical.toml").read_text(encoding="utf-8")
        declaradas = set(re.findall(r"([\w./-]+\.md)", config))

        for caminho in sorted(DOCS.rglob("*.md")):
            relativo = caminho.relative_to(DOCS).as_posix()
            if caminho.parent.name in EM_PRODUCAO and relativo not in declaradas:
                continue  # sessão em produção: entra no nav junto com o roteiro
            with self.subTest(pagina=relativo):
                self.assertIn(relativo, declaradas)

    def test_o_nav_nao_aponta_para_pagina_inexistente(self):
        config = (ROOT / "zensical.toml").read_text(encoding="utf-8")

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

    def test_todo_svg_declara_largura_e_altura_iguais_ao_viewbox(self):
        """Sem width e height na raiz, o navegador e o zoom abrem o SVG com uns 300 px."""
        from xml.etree import ElementTree

        for imagem in sorted(IMAGES.glob("*.svg")):
            with self.subTest(imagem=imagem.name):
                raiz = ElementTree.parse(imagem).getroot()
                largura, altura = raiz.get("width"), raiz.get("height")
                self.assertTrue(largura and altura, "raiz <svg> sem width ou height")
                caixa = (raiz.get("viewBox") or "").split()
                if len(caixa) == 4:
                    self.assertEqual((float(caixa[2]), float(caixa[3])), (float(largura), float(altura)))

    def test_sessao_incompleta_tem_apenas_o_indice(self):
        for slug, (_, completa, _) in SESSOES.items():
            if completa:
                continue
            with self.subTest(slug=slug):
                self.assertEqual(["index.md"], [p.name for p in (DOCS / slug).glob("*.md")])

    def test_roteiro_tem_titulo_sem_informacao_fragil(self):
        """Informação frágil: o título é só '## Roteiro da sessão', sem duração, dia ou horário.

        A duração continua conferida pela soma das linhas (test_roteiro_soma_a_duracao_declarada).
        """
        for slug, (_, completa, _) in SESSOES.items():
            if not completa:
                continue
            indice = (DOCS / slug / "index.md").read_text(encoding="utf-8")
            titulos = TITULO_ROTEIRO_RE.findall(indice)
            if slug in EM_PRODUCAO and not titulos:
                continue  # o organizador ainda não escreveu o roteiro desta sessão
            with self.subTest(slug=slug):
                self.assertEqual(1, len(titulos), "a sessão completa precisa de um único título de roteiro")
                self.assertNotRegex(titulos[0], DIA_DA_SEMANA_RE, "dia da semana no título do roteiro")
                self.assertEqual("## Roteiro da sessão", titulos[0].rstrip())

if __name__ == "__main__":
    unittest.main()
