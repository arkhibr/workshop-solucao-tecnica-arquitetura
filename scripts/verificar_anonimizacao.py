#!/usr/bin/env python3
"""Confere que nenhum termo vetado pelo solicitante aparece no repositório público.

O material usa um caso fictício no lugar da organização real. Os termos vetados
ficam em `workshop.toml` apenas como SHA-256 (com o tamanho do termo), para que
o próprio repositório não contenha o nome que se quer evitar.

A busca normaliza o texto (sem acento, minúsculas) e procura o termo dentro de
cada palavra, então variações coladas como "<termo>Tech" também reprovam. Ela
cobre nomes de arquivo, todo arquivo de texto versionável e o conteúdo
compactado das páginas dos diagramas `.drawio`.

Para gerar o hash de um termo novo:

    python scripts/verificar_anonimizacao.py --hash "termo"

Roda dentro do G1 (tests/test_anonimizacao.py) e também sozinho:

    python scripts/verificar_anonimizacao.py
"""

from __future__ import annotations

import argparse
import base64
import hashlib
import re
import sys
import tomllib
import unicodedata
import zlib
from pathlib import Path
from urllib.parse import unquote
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
CONFIG_PATH = ROOT / "workshop.toml"
IGNORADOS = {".git", ".venv", "venv", "site", "__pycache__", "node_modules", ".cache"}
PALAVRA_RE = re.compile(r"[a-z0-9]+")


def normalizar(texto: str) -> str:
    sem_acento = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode("ascii")
    return sem_acento.casefold()


def hash_termo(termo: str) -> str:
    return hashlib.sha256(normalizar(termo).encode("utf-8")).hexdigest()


def carregar_vetados(caminho: Path = CONFIG_PATH) -> list[tuple[int, str]]:
    with open(caminho, "rb") as arquivo:
        anonimizacao = tomllib.load(arquivo).get("portoes", {}).get("anonimizacao", {})
    return [(int(t["tamanho"]), t["sha256"]) for t in anonimizacao.get("termos_vetados", ())]


def ocorrencias(texto: str, vetados: list[tuple[int, str]]) -> int:
    """Quantas vezes algum termo vetado aparece dentro das palavras do texto."""
    if not vetados:
        return 0
    por_tamanho: dict[int, set[str]] = {}
    for tamanho, digest in vetados:
        por_tamanho.setdefault(tamanho, set()).add(digest)
    total = 0
    for palavra in set(PALAVRA_RE.findall(normalizar(texto))):
        for tamanho, digests in por_tamanho.items():
            for inicio in range(len(palavra) - tamanho + 1):
                pedaco = palavra[inicio : inicio + tamanho]
                if hashlib.sha256(pedaco.encode("utf-8")).hexdigest() in digests:
                    total += 1
    return total


def descompactar(conteudo: str) -> str:
    """Mesmo formato tratado pelo G6 (scripts/validar_diagramas.py)."""
    return unquote(zlib.decompress(base64.b64decode(conteudo, validate=True), -15).decode("utf-8"))


def texto_dos_diagramas(arquivo: Path) -> str:
    """Conteúdo das páginas compactadas de um .drawio (o XML puro já é lido como texto)."""
    try:
        raiz = ElementTree.parse(arquivo).getroot()
    except ElementTree.ParseError:
        return ""
    partes = []
    for diagrama in raiz.iter("diagram"):
        texto = (diagrama.text or "").strip()
        if texto:
            try:
                partes.append(descompactar(texto))
            except Exception:  # o G6 aponta páginas ilegíveis
                pass
    return "\n".join(partes)


def arquivos(raiz: Path = ROOT):
    for caminho in sorted(raiz.rglob("*")):
        if any(parte in IGNORADOS for parte in caminho.relative_to(raiz).parts):
            continue
        yield caminho


def problemas(raiz: Path = ROOT, vetados: list[tuple[int, str]] | None = None) -> list[str]:
    vetados = carregar_vetados() if vetados is None else vetados
    erros = []
    for caminho in arquivos(raiz):
        relativo = caminho.relative_to(raiz).as_posix()
        if ocorrencias(relativo, vetados):
            erros.append(f"{relativo}: termo vetado no nome do arquivo")
        if not caminho.is_file():
            continue
        try:
            texto = caminho.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue  # binário (PNG etc.): o SVG exportado é texto e é lido
        if caminho.suffix == ".drawio":
            texto += "\n" + texto_dos_diagramas(caminho)
        quantidade = ocorrencias(texto, vetados)
        if quantidade:
            erros.append(f"{relativo}: termo vetado aparece no conteúdo")
    return erros


def main() -> int:
    parser = argparse.ArgumentParser(description="Confere a anonimização do repositório.")
    parser.add_argument("--hash", metavar="TERMO", help="imprime tamanho e SHA-256 de um termo para workshop.toml")
    args = parser.parse_args()

    if args.hash:
        termo = normalizar(args.hash)
        print(f'{{ tamanho = {len(termo)}, sha256 = "{hash_termo(termo)}" }}')
        return 0

    erros = problemas()
    if erros:
        print(f"Anonimização falhou com {len(erros)} erro(s):", file=sys.stderr)
        for erro in erros:
            print(f"- {erro}", file=sys.stderr)
        return 1
    print(f"Anonimização ok ({len(carregar_vetados())} termo(s) vetado(s) conferido(s)).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
