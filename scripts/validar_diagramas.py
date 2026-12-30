#!/usr/bin/env python3
"""Portão G6: valida os diagramas draw.io de `exemplos/` e as imagens exportadas.

Este workshop é só de modelagem, sem código e sem Docker. O "exemplo executável"
é o arquivo `.drawio` que o participante abre em https://app.diagrams.net. Para
cada arquivo, o portão confere:

1. O arquivo é XML válido, com raiz `mxfile` e ao menos uma página (`diagram`).
2. Cada página tem nome e pode ser lida, esteja ela gravada em XML puro ou no
   formato compactado do draw.io (deflate + base64 + URL encoding).
3. Cada página tem ao menos um elemento desenhado (`mxCell` com `vertex="1"`).
4. A imagem exportada de cada página existe na pasta declarada em
   `workshop.toml` e é um PNG ou SVG válido. Com uma página, o nome é
   `<arquivo>.png` ou `<arquivo>.svg`; com várias, `<arquivo>-<página>.png|svg`,
   em que `<página>` é o nome da página em minúsculas, sem acento, com hífens.
5. Nível C4 pelo nome (`[[portoes.diagramas.niveis]]`): um arquivo cujo nome
   contém o sufixo (por exemplo, `conteineres`) precisa ter, em cada página,
   ao menos um elemento cujo texto traz o marcador (por exemplo, `[Contêiner`).
6. Diagrama dinâmico (`[portoes.diagramas.dinamico]`, sessão 4): um arquivo
   cujo nome contém o sufixo (`dinamico`) precisa ter, em cada página, setas
   numeradas em sequência a partir de 1 ("1. ...", "2. ..."), no mínimo
   `minimo_de_setas_numeradas`, porque a ordem das chamadas é o que o diagrama
   dinâmico do C4 mostra.
7. Se `workshop.toml` declara `copias_para_download`, o site publica uma cópia
   idêntica de cada `.drawio` nessa pasta (é o arquivo que o participante baixa
   na oficina), e não há cópia sem o original em `exemplos/`.

Uso:

    python scripts/validar_diagramas.py
    python scripts/validar_diagramas.py --caminho exemplos/reclame-aqui/contexto.drawio
"""

from __future__ import annotations

import argparse
import base64
import html
import re
import sys
import tomllib
import unicodedata
import zlib
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import unquote
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
CONFIG_PATH = ROOT / "workshop.toml"
PNG_ASSINATURA = b"\x89PNG\r\n\x1a\n"


@dataclass(frozen=True)
class Parametros:
    pasta: Path
    imagens: Path
    formatos: tuple[str, ...]
    downloads: Path | None = None
    niveis: tuple[tuple[str, str], ...] = ()
    # Diagrama dinâmico: sufixo do nome do arquivo e mínimo de setas numeradas.
    dinamico: tuple[str, int] | None = None


def carregar_parametros(caminho: Path = CONFIG_PATH) -> Parametros:
    with open(caminho, "rb") as arquivo:
        portoes = tomllib.load(arquivo).get("portoes", {})
    diagramas = portoes.get("diagramas", {})
    return Parametros(
        pasta=ROOT / diagramas.get("pasta", "exemplos"),
        imagens=ROOT / diagramas.get("imagens_exportadas", "docs/assets/images"),
        formatos=tuple(diagramas.get("formatos_exportados", ("svg", "png"))),
        downloads=ROOT / diagramas["copias_para_download"] if diagramas.get("copias_para_download") else None,
        niveis=tuple((n["sufixo"], n["marcador"]) for n in diagramas.get("niveis", ())),
        dinamico=((diagramas["dinamico"]["sufixo"], int(diagramas["dinamico"].get("minimo_de_setas_numeradas", 2)))
                  if diagramas.get("dinamico") else None),
    )


NUMERO_DA_SETA_RE = re.compile(r"^\s*(\d+)\.\s")


def erros_do_dinamico(relativo: str, nome: str, modelo: ElementTree.Element, minimo: int) -> list[str]:
    """As setas numeradas da página formam a sequência 1, 2, ..., n, com n >= mínimo."""
    numeros = []
    for celula in modelo.iter("mxCell"):
        if celula.get("edge") != "1":
            continue
        achado = NUMERO_DA_SETA_RE.match(texto_da_celula(celula))
        if achado:
            numeros.append(int(achado.group(1)))
    if len(numeros) < minimo:
        return [f"{relativo}: página '{nome}' com {len(numeros)} seta(s) numerada(s); o diagrama dinâmico pede ao menos {minimo}"]
    if sorted(numeros) != list(range(1, len(numeros) + 1)):
        return [f"{relativo}: página '{nome}' com setas numeradas fora de sequência: {sorted(numeros)}"]
    return []


def texto_da_celula(celula: ElementTree.Element) -> str:
    """Texto visível de uma célula: o valor HTML do draw.io sem tags e sem entidades."""
    return html.unescape(re.sub(r"<[^>]+>", " ", celula.get("value") or ""))


def slug(texto: str) -> str:
    sem_acento = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode("ascii")
    return re.sub(r"[^a-z0-9]+", "-", sem_acento.lower()).strip("-")


def descompactar(conteudo: str) -> str:
    """Formato compactado do draw.io: base64 de deflate cru de texto URL-encoded."""
    bruto = base64.b64decode(conteudo.strip(), validate=True)
    return unquote(zlib.decompress(bruto, -15).decode("utf-8"))


def modelo_da_pagina(diagrama: ElementTree.Element) -> ElementTree.Element:
    modelo = diagrama.find("mxGraphModel")
    if modelo is not None:
        return modelo
    texto = (diagrama.text or "").strip()
    if not texto:
        raise ValueError("página vazia")
    modelo = ElementTree.fromstring(descompactar(texto))
    if modelo.tag != "mxGraphModel":
        raise ValueError(f"conteúdo compactado não é mxGraphModel ({modelo.tag})")
    return modelo


def paginas(arquivo: Path) -> list[tuple[str, ElementTree.Element]]:
    """Lê o .drawio e devolve (nome, mxGraphModel) de cada página; levanta ValueError."""
    try:
        raiz = ElementTree.parse(arquivo).getroot()
    except ElementTree.ParseError as erro:
        raise ValueError(f"XML inválido: {erro}") from erro
    if raiz.tag != "mxfile":
        raise ValueError(f"raiz deveria ser mxfile, e não {raiz.tag}")
    resultado = []
    for indice, diagrama in enumerate(raiz.findall("diagram"), start=1):
        nome = (diagrama.get("name") or "").strip()
        if not nome:
            raise ValueError(f"página {indice} sem nome")
        try:
            resultado.append((nome, modelo_da_pagina(diagrama)))
        except (ValueError, zlib.error, ElementTree.ParseError, UnicodeDecodeError) as erro:
            raise ValueError(f"página '{nome}' ilegível: {erro}") from erro
    if not resultado:
        raise ValueError("nenhuma página (diagram) no arquivo")
    return resultado


def imagem_valida(caminho: Path) -> bool:
    if caminho.suffix == ".png":
        return caminho.read_bytes()[:8] == PNG_ASSINATURA
    try:
        raiz = ElementTree.parse(caminho).getroot()
    except ElementTree.ParseError:
        return False
    return raiz.tag.rsplit("}", 1)[-1] == "svg"


def nomes_esperados(arquivo: Path, nomes_das_paginas: list[str]) -> list[str]:
    if len(nomes_das_paginas) == 1:
        return [arquivo.stem]
    return [f"{arquivo.stem}-{slug(nome)}" for nome in nomes_das_paginas]


def validar_arquivo(arquivo: Path, parametros: Parametros) -> list[str]:
    relativo = arquivo.relative_to(ROOT).as_posix() if arquivo.is_relative_to(ROOT) else str(arquivo)
    try:
        lidas = paginas(arquivo)
    except ValueError as erro:
        return [f"{relativo}: {erro}"]

    erros = []
    exigidos = [(sufixo, marcador) for sufixo, marcador in parametros.niveis if sufixo in arquivo.stem]
    for nome, modelo in lidas:
        if not any(c.get("vertex") == "1" for c in modelo.iter("mxCell")):
            erros.append(f"{relativo}: página '{nome}' sem nenhum elemento desenhado")
        textos = [texto_da_celula(c) for c in modelo.iter("mxCell") if c.get("vertex") == "1"]
        for sufixo, marcador in exigidos:
            if not any(marcador in texto for texto in textos):
                erros.append(
                    f"{relativo}: página '{nome}' sem elemento '{marcador}', exigido pelo sufixo '{sufixo}'"
                )
        if parametros.dinamico and parametros.dinamico[0] in arquivo.stem:
            erros += erros_do_dinamico(relativo, nome, modelo, parametros.dinamico[1])

    for base in nomes_esperados(arquivo, [nome for nome, _ in lidas]):
        candidatas = [parametros.imagens / f"{base}.{formato}" for formato in parametros.formatos]
        presentes = [c for c in candidatas if c.is_file()]
        if not presentes:
            opcoes = " ou ".join(c.relative_to(ROOT).as_posix() for c in candidatas)
            erros.append(f"{relativo}: imagem exportada ausente ({opcoes})")
            continue
        for imagem in presentes:
            if not imagem_valida(imagem):
                erros.append(f"{imagem.relative_to(ROOT).as_posix()}: imagem exportada inválida")
    if parametros.downloads is not None:
        copia = parametros.downloads / arquivo.name
        if not copia.is_file():
            erros.append(f"{relativo}: cópia para download ausente ({rel(copia)})")
        elif copia.read_bytes() != arquivo.read_bytes():
            erros.append(f"{rel(copia)}: cópia para download diferente de {relativo}")
    return erros


def rel(caminho: Path) -> str:
    return caminho.relative_to(ROOT).as_posix() if caminho.is_relative_to(ROOT) else str(caminho)


def copias_orfas(arquivos: list[Path], parametros: Parametros) -> list[str]:
    if parametros.downloads is None or not parametros.downloads.is_dir():
        return []
    nomes = {a.name for a in arquivos}
    return [
        f"{rel(c)}: cópia para download sem o original em {rel(parametros.pasta)}"
        for c in sorted(parametros.downloads.glob("*.drawio"))
        if c.name not in nomes
    ]


def main() -> int:
    parser = argparse.ArgumentParser(description="G6: valida os diagramas draw.io e as imagens exportadas.")
    parser.add_argument("--caminho", action="append", help="arquivo .drawio específico (repetível)")
    args = parser.parse_args()

    parametros = carregar_parametros()
    arquivos = (
        [ROOT / c for c in args.caminho]
        if args.caminho
        else sorted(parametros.pasta.rglob("*.drawio")) if parametros.pasta.is_dir() else []
    )
    erros = []
    for arquivo in arquivos:
        if not arquivo.is_file():
            erros.append(f"{arquivo}: arquivo inexistente")
            continue
        erros.extend(validar_arquivo(arquivo, parametros))
    if not args.caminho:
        erros.extend(copias_orfas(arquivos, parametros))

    print(f"Diagramas verificados: {len(arquivos)}")
    if erros:
        print(f"G6 falhou com {len(erros)} erro(s):", file=sys.stderr)
        for erro in erros:
            print(f"- {erro}", file=sys.stderr)
        return 1
    print("G6 concluído sem erros.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
