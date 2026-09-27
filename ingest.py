"""Trocea los .md de docs/ en chunks por sección (##) y los guarda en chunks.json.

Cada chunk lleva: texto, documento de origen, título de sección y fecha_version
(sacada del comentario HTML de metadata al principio del archivo), para que las
citas del RAG puedan decir de qué documento y de qué versión sale cada dato.
"""
import json
import re
from pathlib import Path

DOCS_DIR = Path("docs")
OUT_FILE = Path("chunks.json")

METADATA_RE = re.compile(r"<!--\s*(.*?)\s*-->", re.DOTALL)
FECHA_RE = re.compile(r"fecha_version:\s*(.+)")


def parse_metadata(text: str) -> str | None:
    m = METADATA_RE.search(text)
    if not m:
        return None
    fecha = FECHA_RE.search(m.group(1))
    return fecha.group(1).strip() if fecha else None


LIST_ITEM_RE = re.compile(r"^\s*(?:[-*]|\d+\.)\s+")


def split_dense_list(titulo: str, contenido: str) -> list[tuple[str, str]]:
    """Si una sección tiene 3+ viñetas en total, cada viñeta pasa a ser su propio
    chunk, pegada a la última línea de contexto no-viñeta (ej. el puesto/empresa
    de la que cuelga, en el caso del CV) -- así un dato suelto no se diluye entre
    otros 4-5 de la misma lista, sin perder a qué pertenece cada viñeta."""
    lines = contenido.splitlines()
    total_items = sum(1 for l in lines if LIST_ITEM_RE.match(l))
    if total_items < 3:
        return [(titulo, contenido)]

    groups: list[tuple[list[str], list[str]]] = []
    context: list[str] = [lines[0]]  # la línea de cabecera de sección siempre acompaña
    items: list[str] = []
    for line in lines[1:]:
        if not line.strip():
            continue
        if LIST_ITEM_RE.match(line):
            items.append(line)
        else:
            if context != [lines[0]] or items:
                groups.append((context, items))
            context = [lines[0], line]
            items = []
    groups.append((context, items))

    sub_chunks = []
    for context, items in groups:
        if items:
            for item in items:
                sub_chunks.append((titulo, "\n".join(context) + "\n" + item))
        else:
            sub_chunks.append((titulo, "\n".join(context)))
    return sub_chunks


def split_into_chunks(text: str) -> list[tuple[str, str]]:
    """Devuelve lista de (titulo_seccion, contenido) trocenado por encabezados ##,
    con las secciones de lista larga sub-trocenadas por viñeta."""
    # quita el bloque de metadata antes de trocear
    text = METADATA_RE.sub("", text, count=1).strip()

    # el H1 (# Título) + todo lo que hay antes del primer ## va como "Introducción"
    parts = re.split(r"\n(?=##\s)", text)
    chunks = []
    for part in parts:
        part = part.strip()
        if not part:
            continue
        first_line = part.splitlines()[0].lstrip("#").strip()
        chunks.extend(split_dense_list(first_line, part))
    return chunks


def main():
    all_chunks = []
    md_files = sorted(
        p for p in DOCS_DIR.rglob("*.md") if "evaluacion" not in p.parts
    )
    for path in md_files:
        text = path.read_text(encoding="utf-8")
        fecha_version = parse_metadata(text)
        for titulo, contenido in split_into_chunks(text):
            all_chunks.append(
                {
                    "documento": str(path.relative_to(DOCS_DIR)),
                    "seccion": titulo,
                    "fecha_version": fecha_version,
                    "texto": contenido,
                }
            )

    OUT_FILE.write_text(
        json.dumps(all_chunks, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(f"{len(md_files)} documentos -> {len(all_chunks)} chunks -> {OUT_FILE}")


if __name__ == "__main__":
    main()
