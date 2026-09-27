"""Pregunta en lenguaje natural -> recupera chunks relevantes -> Groq responde citando fuente.

Uso: python query.py "que hice en lotuscale"
"""
import sqlite3
import sys

sys.stdout.reconfigure(encoding="utf-8")

import sqlite_vec
from dotenv import load_dotenv
from groq import Groq
from sentence_transformers import SentenceTransformer

DB_FILE = "rag.db"
MODEL_NAME = "paraphrase-multilingual-MiniLM-L12-v2"
TOP_K = 12
GROQ_MODEL = "openai/gpt-oss-120b"

SYSTEM_PROMPT = """Eres un asistente que responde preguntas sobre Carlos usando SOLO los \
fragmentos de contexto proporcionados. Cada fragmento indica su documento de origen.

Reglas:
- Cita siempre el documento de origen de cada dato que uses, entre corchetes, ej: [CV] o [growth-agent README].
- Si la respuesta no está en el contexto, di explícitamente "No tengo esa información en mis documentos" \
en vez de inventar o suponer.
- No mezcles datos de fragmentos distintos como si fueran uno solo si no tiene sentido."""


def retrieve(pregunta: str, db, model, top_k=TOP_K):
    vector = model.encode([pregunta], normalize_embeddings=True)[0]
    rows = db.execute(
        """
        SELECT c.documento, c.seccion, c.fecha_version, c.texto, v.distance
        FROM chunk_vectors v
        JOIN chunks c ON c.id = v.rowid
        WHERE v.embedding MATCH ? AND k = ?
        ORDER BY v.distance
        """,
        (vector.tobytes(), top_k),
    ).fetchall()
    return rows


def build_context(rows) -> str:
    partes = []
    for documento, seccion, fecha_version, texto, distance in rows:
        partes.append(
            f"[Documento: {documento} | Sección: {seccion} | Fecha: {fecha_version}]\n{texto}"
        )
    return "\n\n---\n\n".join(partes)


def main():
    if len(sys.argv) < 2:
        print('Uso: python query.py "tu pregunta"')
        sys.exit(1)
    pregunta = sys.argv[1]

    load_dotenv()
    db = sqlite3.connect(DB_FILE)
    db.enable_load_extension(True)
    sqlite_vec.load(db)
    db.enable_load_extension(False)

    model = SentenceTransformer(MODEL_NAME)
    rows = retrieve(pregunta, db, model)
    contexto = build_context(rows)

    print("--- Fragmentos recuperados ---")
    for documento, seccion, _, _, distance in rows:
        print(f"  {documento} > {seccion}  (distancia={distance:.3f})")
    print()

    client = Groq()
    respuesta = client.chat.completions.create(
        model=GROQ_MODEL,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {
                "role": "user",
                "content": f"Contexto:\n\n{contexto}\n\nPregunta: {pregunta}",
            },
        ],
        temperature=0.1,
    )
    print("--- Respuesta ---")
    print(respuesta.choices[0].message.content)


if __name__ == "__main__":
    main()
