#!/usr/bin/env python3
"""Registra páginas revisadas em revisao/registro.yml (evidência do portão G7).

Rode depois de passar a página pelo humanizer e por `scripts/revisar_tom.py`.
O script grava o SHA-256 do arquivo como está agora; qualquer edição posterior
faz o G7 reprovar até a página ser revisada e registrada de novo.

    python scripts/registrar_revisao.py docs/index.md --autor wksp-organizador
    python scripts/registrar_revisao.py docs/x.md docs/y.md --autor wksp-conteudista

Ao registrar de novo, a curadoria volta para `pendente`. O curador usa
`--curadoria ok` para marcar as páginas conferidas sem alterar o autor.
"""

from __future__ import annotations

import argparse
import hashlib
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
REGISTRO = ROOT / "revisao" / "registro.yml"
CABECALHO = (
    "# Evidência de humanizer, tom e curadoria por página (portão G7).\n"
    "# Atualize com scripts/registrar_revisao.py; não edite o hash à mão.\n"
)


def main() -> int:
    parser = argparse.ArgumentParser(description="Registra páginas revisadas (G7).")
    parser.add_argument("paginas", nargs="+", help="caminhos relativos à raiz, como docs/index.md")
    parser.add_argument("--autor", help="agente dono da página (obrigatório para registrar)")
    parser.add_argument("--curadoria", choices=("ok",), help="marca a curadoria das páginas como ok")
    args = parser.parse_args()

    dados = yaml.safe_load(REGISTRO.read_text(encoding="utf-8")) if REGISTRO.is_file() else None
    paginas = list((dados or {}).get("paginas") or [])
    indice = {p["caminho"]: p for p in paginas}

    for relativo in args.paginas:
        relativo = Path(relativo).as_posix()
        arquivo = ROOT / relativo
        if not arquivo.is_file():
            print(f"arquivo inexistente: {relativo}", file=sys.stderr)
            return 1
        entrada = indice.get(relativo)
        if args.curadoria:
            if entrada is None or entrada.get("sha256") != hashlib.sha256(arquivo.read_bytes()).hexdigest():
                print(f"{relativo}: registre a versão atual antes da curadoria", file=sys.stderr)
                return 1
            entrada["curadoria"] = "ok"
            print(f"curadoria ok: {relativo}")
            continue
        if not args.autor:
            print("informe --autor", file=sys.stderr)
            return 1
        if entrada is None:
            entrada = {"caminho": relativo}
            paginas.append(entrada)
            indice[relativo] = entrada
        entrada.update(
            autor=args.autor,
            humanizer="ok",
            tom="ok",
            sha256=hashlib.sha256(arquivo.read_bytes()).hexdigest(),
            curadoria="pendente",
        )
        print(f"registrado: {relativo}")

    REGISTRO.parent.mkdir(parents=True, exist_ok=True)
    corpo = yaml.safe_dump({"paginas": paginas}, allow_unicode=True, sort_keys=False)
    REGISTRO.write_text(CABECALHO + corpo, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
