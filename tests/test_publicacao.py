"""Os workflows e a configuração do site também são artefatos versionados e testados."""

import re
import subprocess
import sys
import unittest

from scripts.validate_content import ROOT

DEFINITIVO = ROOT / ".github" / "workflows"
# Provisório: o token dos agentes não tem o escopo `workflow`, então os arquivos
# ficam em ci/workflows-pendentes/ até alguém com permissão movê-los para
# .github/workflows/ (veja o README). Depois disso, este desvio sai.
PENDENTE = ROOT / "ci" / "workflows-pendentes"
WORKFLOWS = DEFINITIVO if (DEFINITIVO / "validar.yml").is_file() else PENDENTE
PUBLICAR = WORKFLOWS / "publicar-site.yml"
VALIDAR = WORKFLOWS / "validar.yml"
MKDOCS = ROOT / "mkdocs.yml"


def acoes(texto: str) -> list[str]:
    return re.findall(r"uses: ([^\s]+)", texto)


class LocalDosWorkflowsTest(unittest.TestCase):
    def test_workflows_existem_em_um_unico_lugar(self):
        definitivos = sorted(p.name for p in DEFINITIVO.glob("*.yml")) if DEFINITIVO.is_dir() else []
        pendentes = sorted(p.name for p in PENDENTE.glob("*.yml")) if PENDENTE.is_dir() else []
        self.assertFalse(definitivos and pendentes, "mova ci/workflows-pendentes/ para .github/workflows/ e apague a pasta")
        self.assertEqual(["publicar-site.yml", "validar.yml"], definitivos or pendentes)


class PublicarSiteTest(unittest.TestCase):
    def setUp(self):
        self.texto = PUBLICAR.read_text(encoding="utf-8")

    def test_publica_no_push_da_main_e_permite_disparo_manual(self):
        self.assertIn("branches:\n      - main", self.texto)
        self.assertIn("workflow_dispatch:", self.texto)

    def test_ramo_de_revisao_publica_no_push_sem_tirar_a_main(self):
        gatilho = self.texto.split("\non:", 1)[1].split("\npermissions:", 1)[0]
        self.assertIn("      - main\n", gatilho)
        self.assertRegex(gatilho, r"(?m)^      - wksp/ARKH-\d+$")

    def test_permissoes_minimas_e_concorrencia_por_grupo(self):
        for trecho in ("contents: read", "pages: write", "id-token: write", "group: pages", "cancel-in-progress: true"):
            with self.subTest(trecho=trecho):
                self.assertIn(trecho, self.texto)

    def test_acoes_de_terceiros_estao_fixadas_por_versao_maior(self):
        usos = acoes(self.texto)
        self.assertTrue(usos)
        for uso in usos:
            with self.subTest(uso=uso):
                self.assertRegex(uso, r"@v\d+$")

    def test_roda_testes_e_validacao_antes_de_construir_o_site(self):
        ordem = [
            self.texto.index("python -m unittest discover -s tests"),
            self.texto.index("python scripts/validate_content.py --all"),
            self.texto.index("mkdocs build --strict"),
        ]
        self.assertEqual(sorted(ordem), ordem)

    def test_publica_no_ambiente_do_github_pages(self):
        self.assertIn("environment:\n      name: github-pages", self.texto)
        self.assertIn("actions/deploy-pages@v4", self.texto)
        self.assertIn("needs: build", self.texto)

    def test_publicacao_so_acontece_com_o_pages_habilitado(self):
        """O workflow consulta a API do Pages; sem o Pages ligado, constrói e termina verde sem publicar."""
        self.assertNotIn("enablement: true", self.texto)
        self.assertNotIn("vars.", self.texto, "a publicação não depende de variável de repositório")
        self.assertIn('gh api "repos/${{ github.repository }}/pages" --jq .build_type', self.texto)
        self.assertIn('if [ "$origem" = "workflow" ]', self.texto, "origem legada (ramo) não publica por Actions")
        self.assertIn("pages: ${{ steps.pages.outputs.habilitado }}", self.texto)
        condicao = "if: steps.pages.outputs.habilitado == 'true'"
        for passo in ("actions/configure-pages", "actions/upload-pages-artifact"):
            with self.subTest(passo=passo):
                antes = self.texto[: self.texto.index(passo)]
                passo_atual = antes[antes.rindex("- name:") :]
                self.assertIn(condicao, passo_atual)
        deploy = self.texto.split("\n  deploy:", 1)[1]
        self.assertIn("if: needs.build.outputs.pages == 'true'", deploy)

    def test_consulta_ao_pages_vem_depois_do_build(self):
        self.assertLess(self.texto.index("mkdocs build --strict"), self.texto.index("id: pages"))

class ValidarTest(unittest.TestCase):
    def setUp(self):
        self.texto = VALIDAR.read_text(encoding="utf-8")

    def test_roda_em_pull_request_e_disparo_manual_sem_publicar(self):
        self.assertIn("pull_request:", self.texto)
        self.assertIn("workflow_dispatch:", self.texto)
        self.assertNotIn("deploy-pages", self.texto)
        self.assertNotIn("pages: write", self.texto)

    def test_roda_os_portoes_g1_a_g5_e_g7(self):
        for comando in (
            "python -m unittest discover -s tests",
            "python scripts/validate_content.py --all",
            "mkdocs build --strict",
            "python scripts/revisar_tom.py",
            "python scripts/verificar_links.py",
            "python -m unittest tests.registro_revisao",
        ):
            with self.subTest(comando=comando):
                self.assertIn(comando, self.texto)

    def test_g6_valida_os_diagramas_a_cada_pull_request_sem_docker(self):
        g6 = self.texto.split("\n  g6:", 1)[1]
        self.assertNotIn("if:", g6)
        self.assertIn("python scripts/validar_diagramas.py", g6)
        self.assertNotIn("docker", g6.lower())

    def test_anonimizacao_roda_na_ci(self):
        self.assertIn("python scripts/verificar_anonimizacao.py", self.texto)

    def test_acoes_de_terceiros_estao_fixadas_por_versao_maior(self):
        for uso in acoes(self.texto):
            with self.subTest(uso=uso):
                self.assertRegex(uso, r"@v\d+$")


class ComandosDocumentadosTest(unittest.TestCase):
    def rodar(self, *argumentos):
        return subprocess.run([sys.executable, *argumentos], cwd=ROOT, capture_output=True, text=True)

    def test_o_validador_expoe_ajuda_e_termina_bem(self):
        resultado = self.rodar("scripts/validate_content.py", "--help")
        self.assertEqual(0, resultado.returncode, resultado.stderr)
        self.assertIn("--all", resultado.stdout)

    def test_o_validador_exige_escolher_o_escopo(self):
        self.assertNotEqual(0, self.rodar("scripts/validate_content.py").returncode)

    def test_os_scripts_dos_portoes_expoem_ajuda(self):
        for script in (
            "scripts/revisar_tom.py",
            "scripts/verificar_links.py",
            "scripts/validar_diagramas.py",
            "scripts/verificar_anonimizacao.py",
            "scripts/registrar_revisao.py",
        ):
            with self.subTest(script=script):
                resultado = self.rodar(script, "--help")
                self.assertEqual(0, resultado.returncode, resultado.stderr)

    def test_o_readme_documenta_os_portoes_e_a_publicacao(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        for trecho in (
            "python -m unittest discover -s tests",
            "python scripts/validate_content.py --all",
            "mkdocs build --strict",
            "python scripts/revisar_tom.py",
            "python scripts/verificar_links.py",
            "python -m unittest tests.registro_revisao",
            "python scripts/validar_diagramas.py",
            "python scripts/verificar_anonimizacao.py",
            "Source = GitHub Actions",
            "GitHub Actions",
        ):
            with self.subTest(trecho=trecho):
                self.assertIn(trecho, readme)


class ConfiguracaoDoSiteTest(unittest.TestCase):
    def setUp(self):
        self.texto = MKDOCS.read_text(encoding="utf-8")

    def test_tema_verde_em_pt_br(self):
        tema = self.texto.split("\ntheme:", 1)[1].split("\n\n", 1)[0]
        self.assertRegex(tema, r"(?m)^\s+name: material\s*$")
        self.assertRegex(tema, r"(?m)^\s+language: pt-BR\s*$")
        self.assertRegex(tema, r"(?m)^\s+primary: green\s*$")
        self.assertRegex(tema, r"(?m)^\s+accent: green\s*$")

    def test_menu_com_as_cinco_opcoes_de_navegacao(self):
        tema = self.texto.split("\ntheme:", 1)[1].split("\nmarkdown_extensions:", 1)[0]
        for opcao in (
            "navigation.tabs",
            "navigation.sections",
            "navigation.indexes",
            "navigation.top",
            "navigation.footer",
        ):
            with self.subTest(opcao=opcao):
                self.assertRegex(tema, rf"(?m)^\s+- {re.escape(opcao)}\s*$")

    def test_extensoes_usadas_pelo_material_estao_habilitadas(self):
        for extensao in ("attr_list", "md_in_html", "admonition", "pymdownx.details", "pymdownx.tabbed"):
            with self.subTest(extensao=extensao):
                self.assertIn(extensao, self.texto)

    def test_abas_por_plataforma_usam_o_estilo_alternativo(self):
        self.assertIn("alternate_style: true", self.texto)

    def test_o_site_declara_endereco_de_publicacao(self):
        self.assertIn("site_url: https://arkhibr.github.io/workshop-solucao-tecnica-arquitetura/", self.texto)

    def test_zoom_das_imagens_pelo_glightbox(self):
        """Clique numa imagem abre ampliada (pedido do solicitante); a busca continua ativa."""
        plugins = self.texto.split("\nplugins:", 1)[1].split("\n\n", 1)[0]
        self.assertRegex(plugins, r"(?m)^  - search\s*$")
        self.assertRegex(plugins, r"(?m)^  - glightbox:?\s*$")
        self.assertRegex(plugins, r"(?m)^      zoomable: true\s*$")
        requisitos = (ROOT / "requirements.txt").read_text(encoding="utf-8")
        self.assertRegex(requisitos, r"(?m)^mkdocs-glightbox==\d+\.\d+\.\d+$")

    def test_figura_ampliada_ocupa_quase_toda_a_tela(self):
        """O CSS do zoom amplia a imagem até 95% da largura e 90% da altura, mantendo a proporção."""
        self.assertRegex(self.texto, r"(?m)^extra_css:\n  - assets/stylesheets/zoom\.css\s*$")
        css = (ROOT / "docs" / "assets" / "stylesheets" / "zoom.css").read_text(encoding="utf-8")
        regra = css.split(".gslide-image img", 1)[1].split("}", 1)[0]
        for declaracao in ("width: 95vw", "height: 90vh", "max-width: 95vw", "max-height: 90vh", "object-fit: contain"):
            with self.subTest(declaracao=declaracao):
                self.assertIn(declaracao, regra)

    def test_mkdocs_material_esta_fixado(self):
        requisitos = (ROOT / "requirements.txt").read_text(encoding="utf-8")
        self.assertRegex(requisitos, r"(?m)^mkdocs-material==\d+\.\d+\.\d+$")


if __name__ == "__main__":
    unittest.main()
