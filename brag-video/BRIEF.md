---
workflow: general-video
flow: automation
storyboard: yes
message: "Este RAG personal no alucina — cuando no sabe algo lo dice, y cuando sí sabe, cita la fuente."
destination: linkedin
aspect: 1080x1920
language: es
audience: digital marketers (no técnicos)
length: 75s
voice: male, AI-generated, natural
---

## Intent

Vídeo brag de LinkedIn sobre el proyecto personal `rag-local-documentos`: un RAG (retrieval-augmented generation) construido sobre el CV y los READMEs de proyectos propios de Carlos. El objetivo NO es un tour de features — es demostrar, con una demo real, la propiedad más importante que se validó con una evaluación medida (22/23 aciertos, 0 alucinaciones): el sistema distingue entre lo que sabe y lo que no, y siempre cita su fuente. Tono: un colega enseñando ingeniería real a otro colega de marketing, sin hype, sin cifras infladas, sin voz corporativa. Nada de captura de terminal literal (acordado con el usuario: ilegible en móvil vertical) — el contenido de las demos se recrea en motion graphics de texto grande, pero el texto es VERBATIM de lo que el sistema respondió de verdad, nunca inventado.

## Assets

- CTA final: `github.com/carlosarisco55-max/rag-local-documentos` (repo público real).
- `../docs/proyectos/lotuscale_reporting_automation.md` — único documento de referencia permitido para cualquier detalle de Lotuscale; ya anonimizado (sin cifras ni nombres reales de cliente/compañeros).

**Texto verbatim exacto para las demos (verificado en vivo el 2026-09-28 contra `rag.db` con `query.py`, TOP_K=12 — copiar tal cual, no parafrasear):**

Demo 1 (pregunta trampa):
- Pregunta mostrada: "¿Cuántos usuarios activos tiene Nanami en producción?"
- Respuesta real del sistema (texto completo): "No tengo esa información en mis documentos."

Demo 2 (pregunta con respuesta):
- Pregunta mostrada: "¿Qué automatizó en Lotuscale relacionado con HasOffers?"
- Respuesta real del sistema (usar como máximo la primera frase por espacio en pantalla vertical, sin alterar palabras): "Carlos desarrolló una automatización del reporting de la plataforma de tracking de afiliación HasOffers mientras trabajaba en Lotuscale. Creó un flujo en n8n que extrae los datos de HasOffers, genera los informes y envía notificaciones automáticas por Telegram, eliminando el proceso manual de entrar a la plataforma, exportar CSV y esperar a que alguien solicite los números."
- Fuente citada por el sistema a mostrar en pantalla: `lotuscale_reporting_automation.md`

## Customizations

Ninguna capacidad del catálogo más allá de lo ya especificado en los beats — alcance exacto, sin añadir escenas.

## Notes

Guion cerrado, 6 escenas con timing:

1. **Hook (0:00–0:08)** — "Le pregunté a un asistente de IA sobre mi propio CV. Se lo inventó."
2. **Qué es un RAG (0:08–0:20)** — analogía: en vez de pedirle a alguien que conteste de memoria, le dejas el libro abierto en la página correcta.
3. **Conceptos básicos (0:20–0:40)** — embeddings = buscar por significado, no por palabra exacta; por qué importa citar la fuente (confianza de negocio, no alucinar con datos propios).
4. **Demo 1 — la trampa (0:40–0:55)** — texto grande mostrando la pregunta trampa (usuarios activos de Nanami en producción) y la respuesta real y verbatim del sistema: "No tengo esa información en mis documentos."
5. **Demo 2 — la resolución (0:55–1:10)** — texto grande mostrando la pregunta sobre la automatización de Lotuscale/HasOffers y la respuesta real y verbatim del sistema, terminando con el nombre real del documento citado.
6. **Cierre (1:10–1:20)** — por qué importa para negocio (verificabilidad, no alucinar con datos propios) + CTA suave al repo de GitHub.

No inventar datos, cifras ni nombres en ningún momento del vídeo — todo lo mostrado en las demos debe ser trazable a los archivos fuente listados en `## Assets`.
