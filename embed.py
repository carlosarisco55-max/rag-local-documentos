"""Genera embeddings de chunks.json y los guarda en una base SQLite con sqlite-vec.

Modelo local pequeño (paraphrase-multilingual-MiniLM-L12-v2, ~120MB, funciona bien
en español) en vez de una API: con 37 chunks el coste de cómputo es mínimo y así
no dependemos de un servicio externo solo para esta parte.
"""
import json
import sqlite3

import sqlite_vec
from sentence_transformers import SentenceTransformer

CHUNKS_FILE = "chunks.json"
DB_FILE = "rag.db"
MODEL_NAME = "paraphrase-multilingual-MiniLM-L12-v2"
EMBEDDING_DIM = 384  # dimensión de salida de este modelo


def main():
    chunks = json.loads(open(CHUNKS_FILE, encoding="utf-8").read())

    print(f"Cargando modelo {MODEL_NAME}...")
    model = SentenceTransformer(MODEL_NAME)

    print(f"Generando embeddings de {len(chunks)} chunks...")
    textos = [c["texto"] for c in chunks]
    vectores = model.encode(textos, show_progress_bar=True, normalize_embeddings=True)

    db = sqlite3.connect(DB_FILE)
    db.enable_load_extension(True)
    sqlite_vec.load(db)
    db.enable_load_extension(False)

    db.execute("DROP TABLE IF EXISTS chunks")
    db.execute(
        """
        CREATE TABLE chunks (
            id INTEGER PRIMARY KEY,
            documento TEXT,
            seccion TEXT,
            fecha_version TEXT,
            texto TEXT
        )
        """
    )
    db.execute("DROP TABLE IF EXISTS chunk_vectors")
    db.execute(
        f"CREATE VIRTUAL TABLE chunk_vectors USING vec0(embedding float[{EMBEDDING_DIM}])"
    )

    for i, (chunk, vector) in enumerate(zip(chunks, vectores)):
        db.execute(
            "INSERT INTO chunks (id, documento, seccion, fecha_version, texto) VALUES (?, ?, ?, ?, ?)",
            (i, chunk["documento"], chunk["seccion"], chunk["fecha_version"], chunk["texto"]),
        )
        db.execute(
            "INSERT INTO chunk_vectors (rowid, embedding) VALUES (?, ?)",
            (i, vector.tobytes()),
        )

    db.commit()
    db.close()
    print(f"Guardado en {DB_FILE}: {len(chunks)} chunks con sus embeddings.")


if __name__ == "__main__":
    main()
