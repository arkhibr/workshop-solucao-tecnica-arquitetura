#!/usr/bin/env python3
"""Portão G5: todo link externo do material publicado responde 2xx ou 3xx.

Lê as páginas de `docs/`, extrai os links `http(s)://` em Markdown, em HTML e em
definições de referência, e consulta cada URL uma vez, com novas tentativas.
O número de tentativas e os links ignorados vêm de `[portoes]` em
`workshop.toml`. Ignorar um link exige justificativa no parecer do curador.

Uso:
    python scripts/verificar_links.py            # verifica docs/
    python scripts/verificar_links.py --listar   # só lista os links, sem rede
"""

from __future__ import annotations

import argparse
import re
import sys
import time
import tomllib
import urllib.error
import urllib.request
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
CONFIG_PATH = ROOT / "workshop.toml"

URL_RE = re.compile(r"https?://[^\s<>\"'`)\]]+")
FENCE_RE = re.compile(r"^\s*(```|~~~)")
CODIGO_INLINE_RE = re.compile(r"`[^`\n]*`")
HOSTS_LOCAIS = ("localhost", "127.0.0.1", "0.0.0.0", "::1")
PONTUACAO_FINAL = ".,;:!?"
USER_AGENT = "Mozilla/5.0 (compatible; verificar-links-workshop/1.0)"
TIMEOUT_S = 20
ESPERA_ENTRE_TENTATIVAS_S = 2


def carregar_portoes(caminho: Path = CONFIG_PATH) -> dict:
    with open(caminho, "rb") as arquivo:
        return tomllib.load(arquivo).get("portoes", {})


def sem_blocos_de_codigo(texto: str) -> str:
    """Links dentro de blocos cercados são exemplos de comando, não referências."""
    saida, cercado = [], False
    for linha in texto.split("\n"):
        if FENCE_RE.match(linha):
            cercado = not cercado
            continue
        if not cercado:
            saida.append(linha)
    return "\n".join(saida)


def local(url: str) -> bool:
    """Endereços da máquina do participante, como http://localhost:8080, não são referências."""
    return urlsplit(url).hostname in HOSTS_LOCAIS


def extrair_links(texto: str) -> list[str]:
    """Links externos em prosa; código inline e blocos de código são comandos, não referências."""
    links = []
    for bruto in URL_RE.findall(CODIGO_INLINE_RE.sub("", sem_blocos_de_codigo(texto))):
        url = bruto.rstrip(PONTUACAO_FINAL)
        if local(url):
            continue
        if url not in links:
            links.append(url)
    return links


def coletar(docs: Path = DOCS) -> dict[str, list[str]]:
    """Mapeia cada URL para as páginas que a citam."""
    origem: dict[str, list[str]] = {}
    for caminho in sorted(docs.rglob("*.md")):
        relativo = caminho.relative_to(docs.parent).as_posix()
        for url in extrair_links(caminho.read_text(encoding="utf-8")):
            origem.setdefault(url, []).append(relativo)
    return origem


def consultar(url: str) -> tuple[bool, str]:
    """Tenta HEAD e, se o servidor recusar o método, GET.

    Alguns servidores, como os do NIST, às vezes respondem 404 ao HEAD de uma
    página que existe. Por isso o 404 no HEAD também é conferido com GET: um
    link de fato quebrado continua reprovando, porque o GET também falha."""
    ultimo = ""
    for metodo in ("HEAD", "GET"):
        pedido = urllib.request.Request(url, method=metodo, headers={"User-Agent": USER_AGENT})
        try:
            with urllib.request.urlopen(pedido, timeout=TIMEOUT_S) as resposta:
                return 200 <= resposta.status < 400, str(resposta.status)
        except urllib.error.HTTPError as erro:
            ultimo = f"HTTP {erro.code}"
            if erro.code in (403, 404, 405, 501) and metodo == "HEAD":
                continue
            return False, ultimo
        except (urllib.error.URLError, TimeoutError, OSError) as erro:
            ultimo = f"erro de rede: {getattr(erro, 'reason', erro)}"
            if metodo == "HEAD":
                continue
    return False, ultimo


def verificar(url: str, tentativas: int, consulta=consultar, espera: float = ESPERA_ENTRE_TENTATIVAS_S) -> tuple[bool, str]:
    motivo = ""
    for tentativa in range(1, max(1, tentativas) + 1):
        ok, motivo = consulta(url)
        if ok:
            return True, motivo
        if tentativa < tentativas:
            time.sleep(espera)
    return False, motivo


def main() -> int:
    parser = argparse.ArgumentParser(description="Verifica os links externos de docs/ (portão G5).")
    parser.add_argument("--listar", action="store_true", help="só lista os links, sem consultar a rede")
    args = parser.parse_args()

    portoes = carregar_portoes()
    tentativas = int(portoes.get("links_externos_tentativas", 3))
    ignorados = set(portoes.get("links_ignorados", []))
    origem = coletar()

    if args.listar:
        for url, paginas in origem.items():
            print(f"{url}  ({', '.join(paginas)})")
        print(f"{len(origem)} link(s) externo(s).")
        return 0

    falhas = []
    for url, paginas in origem.items():
        if url in ignorados:
            print(f"IGNORADO  {url}")
            continue
        ok, motivo = verificar(url, tentativas)
        print(f"{'OK      ' if ok else 'FALHOU  '}  {url}  [{motivo}]")
        if not ok:
            falhas.append((url, motivo, paginas))

    print(f"\n{len(origem)} link(s) externo(s), {len(falhas)} falha(s), {len(ignorados & set(origem))} ignorado(s).")
    if falhas:
        print("Links que falharam:", file=sys.stderr)
        for url, motivo, paginas in falhas:
            print(f"- {url} [{motivo}] em {', '.join(paginas)}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
