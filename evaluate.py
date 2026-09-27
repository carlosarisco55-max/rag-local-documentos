"""Corre las preguntas de docs/evaluacion/preguntas.md contra el sistema y muestra
pregunta + respuesta esperada + respuesta real, para que TU las juzgues a ojo
(acierto / parcial / fallo) -- no hay una IA jueza de si mismo aqui a proposito.
"""
import re
import sqlite3
import sys

sys.stdout.reconfigure(encoding="utf-8")

import sqlite_vec
from dotenv import load_dotenv
from groq import Groq
from sentence_transformers import SentenceTransformer

from query import GROQ_MODEL, SYSTEM_PROMPT, build_context, retrieve

PREGUNTAS_FILE = "docs/evaluacion/preguntas.md"
DB_FILE = "rag.db"
MODEL_NAME = "paraphrase-multilingual-MiniLM-L12-v2"

# extrae filas de tabla markdown "| # | Pregunta | Respuesta esperada | ... |"
ROW_RE = re.compile(r"^\|\s*\d+\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|")


def load_preguntas():
    preguntas = []
    for line in open(PREGUNTAS_FILE, encoding="utf-8"):
        m = ROW_RE.match(line.strip())
        if m:
            preguntas.append((m.group(1), m.group(2)))
    return preguntas


def main():
    load_dotenv()
    db = sqlite3.connect(DB_FILE)
    db.enable_load_extension(True)
    sqlite_vec.load(db)
    db.enable_load_extension(False)
    model = SentenceTransformer(MODEL_NAME)
    client = Groq()

    preguntas = load_preguntas()
    print(f"{len(preguntas)} preguntas cargadas.\n")

    for i, (pregunta, esperada) in enumerate(preguntas, 1):
        rows = retrieve(pregunta, db, model)
        contexto = build_context(rows)
        respuesta = client.chat.completions.create(
            model=GROQ_MODEL,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": f"Contexto:\n\n{contexto}\n\nPregunta: {pregunta}"},
            ],
            temperature=0.1,
        ).choices[0].message.content

        print(f"=== {i}. {pregunta}")
        print(f"Esperada: {esperada}")
        print(f"Sistema : {respuesta}")
        print()


if __name__ == "__main__":
    main()
