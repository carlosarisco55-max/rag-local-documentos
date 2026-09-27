# rag-local-documentos

Agente RAG local sobre mis propios documentos: le preguntas en lenguaje natural y responde citando de qué documento sale cada dato.

**Estado:** funcionando de punta a punta (2026-09-28). 9 documentos, 141 chunks, evaluado a 22/23 aciertos con 0 alucinaciones.

## Para qué sirve
- Preguntar a mi CV y READMEs de proyectos ("¿qué hice con HasOffers?", "¿en qué fase está growth-agent?") y obtener respuesta con fuente citada.
- Preparar entrevistas: respuestas ancladas en mi experiencia real, sin inventar.
- Demostrar AI engineering: chunking, embeddings, recuperación, evaluación medida.

## Cómo funciona
1. `ingest.py` — trocea los `.md` de `docs/` por sección; las secciones con 3+ viñetas se trochean además por viñeta (con su línea de contexto pegada), para no diluir datos sueltos entre otros de la misma lista. Escribe `chunks.json`.
2. `embed.py` — genera embeddings locales (`sentence-transformers`, modelo `paraphrase-multilingual-MiniLM-L12-v2`) y los guarda en `rag.db` (SQLite + `sqlite-vec`).
3. `query.py "tu pregunta"` — recupera los `TOP_K=12` chunks más relevantes y Groq (`openai/gpt-oss-120b`) genera la respuesta citando el documento de origen.
4. `evaluate.py` — corre las preguntas de `docs/evaluacion/preguntas.md` contra el sistema.

## Uso
```
.venv/Scripts/python.exe ingest.py
.venv/Scripts/python.exe embed.py
.venv/Scripts/python.exe query.py "¿qué automaticé en Lotuscale?"
.venv/Scripts/python.exe evaluate.py
```
Requiere `GROQ_API_KEY` en `.env` (ver `.env.example`).

## Corpus (`docs/`)
CV, `ESTADO.md` de proyectos, y READMEs de Costea, Contening, growth-agent, marketing-analytics-agent, media-buyer-agent, Nanami/espanol-app, y un resumen anonimizado de una automatización hecha en Lotuscale. Cada documento lleva metadata de fuente y fecha de versión, verificada contra git/filesystem antes de ingerir — ver historial de la conversación para los casos reales de desactualización detectados (CV desactualizado, ESTADO.md con proyectos faltantes, README con estado obsoleto).

## Lecciones de ingeniería (de la evaluación real)
- El LLM nunca alucinó en ninguna de las 23 preguntas — cuando falló, fue por retrieval (el chunk correcto no llegaba al top-K), no por generación.
- Subir `TOP_K` es el ajuste más barato antes de complicar el chunking.
- Trochear más fino ayuda, pero el corpus crece y el `TOP_K` tiene que crecer con él — no es una mejora gratis.

## Límites
RAM 7,75 GB: procesos ligeros, sin Docker. Sin datos sensibles en el repo (nada de la carpeta operativa de Lotuscale, solo un resumen anonimizado).
