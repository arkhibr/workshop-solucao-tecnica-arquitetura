"""Portão G7: toda página do nav está em revisao/registro.yml com o hash revisado.

Roda separado do G1, porque só fecha quando todas as páginas passaram pelo
humanizer:

    python -m unittest tests.registro_revisao -v

Para registrar ou atualizar uma página depois da revisão:

    python scripts/registrar_revisao.py docs/<caminho>.md --autor <agente>
"""

from __future__ import annotations

import hashlib
from pathlib import Path
import re
import unittest

import yaml

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
ZENSICAL = ROOT / "zensical.toml"
REGISTRO = ROOT / "revisao" / "registro.yml"
NAV_PAGINA_RE = re.compile(r"(?m)=\s+[\"']([\w./-]+\.md)[\"']\s*\}")
CURADORIA_VALIDA = ("pendente", "ok")


def paginas_do_nav(mkdocs: Path = ZENSICAL) -> list[str]:
    """Caminhos `docs/...` de todas as páginas do nav, na ordem do arquivo."""
    return [f"docs/{p}" for p in NAV_PAGINA_RE.findall(mkdocs.read_text(encoding="utf-8"))]


def sha256(caminho: Path) -> str:
    return hashlib.sha256(caminho.read_bytes()).hexdigest()


def carregar_registro(caminho: Path = REGISTRO) -> list[dict]:
    dados = yaml.safe_load(caminho.read_text(encoding="utf-8")) or {}
    return list(dados.get("paginas") or [])


def problemas(registro: list[dict], paginas: list[str], raiz: Path = ROOT) -> list[str]:
    """Lista cada motivo pelo qual o G7 reprova; vazia quando o portão passa."""
    erros = []
    por_caminho: dict[str, dict] = {}
    for entrada in registro:
        caminho = entrada.get("caminho", "")
        if caminho in por_caminho:
            erros.append(f"{caminho}: registrado mais de uma vez")
        por_caminho[caminho] = entrada
        if not (raiz / caminho).is_file():
            erros.append(f"{caminho}: registrado, mas o arquivo não existe")
    for pagina in paginas:
        entrada = por_caminho.get(pagina)
        if entrada is None:
            erros.append(f"{pagina}: página do nav sem registro em revisao/registro.yml")
            continue
        if not entrada.get("autor"):
            erros.append(f"{pagina}: registro sem autor")
        if entrada.get("humanizer") != "ok":
            erros.append(f"{pagina}: humanizer não marcado como ok")
        if entrada.get("tom") != "ok":
            erros.append(f"{pagina}: revisar_tom.py não marcado como ok")
        if entrada.get("curadoria") not in CURADORIA_VALIDA:
            erros.append(f"{pagina}: curadoria deve ser 'pendente' ou 'ok'")
        arquivo = raiz / pagina
        if arquivo.is_file() and entrada.get("sha256") != sha256(arquivo):
            erros.append(f"{pagina}: a página mudou depois do registro (hash não confere)")
    return erros


class RegistroDeRevisaoTest(unittest.TestCase):
    def test_toda_pagina_do_nav_esta_registrada_com_o_hash_revisado(self):
        erros = problemas(carregar_registro(), paginas_do_nav())
        self.assertEqual([], erros, "\n" + "\n".join(erros))


if __name__ == "__main__":
    unittest.main()
