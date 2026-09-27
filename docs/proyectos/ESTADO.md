<!--
fuente_original: C:\Users\carlo\dev\ESTADO.md
fecha_version: 2026-09-27 (corregido: faltaban brag-videos y media-buyer-agent, ver conversación)
convertido: 2026-09-27
-->

# Estado de proyectos en dev/

Una línea por carpeta, para no preguntarte "esto para qué era" dentro de un mes. Actualízalo cuando el estado de algo cambie de verdad — no hace falta más ceremonia que eso.

- **contening** — ACTIVO. TFM + producto real, repo principal de trabajo semanal (viernes tarde).
- **espanol-app** (Nanami) — ACTIVO. Currículo B1-B2, en construcción. Repo se llama `espanol-app`, el proyecto/marca es "Nanami" — nombres no coinciden, decidir si renombrar carpeta más adelante.
- **automatizaciones** — ACTIVO. Tocado por última vez 2026-09-04, en curso.
- **costea** — ACTIVO (idea propia, receipt-reader hostelería). Personal, separado del TFM de Contening.
- **geo-visibility-tracker** — ACTIVO/reciente (creado 2026-09-01), revisar qué es exactamente si no lo recuerdas al leer esto.
- **piloto-gmg** — PAUSADO. Output no convencía todavía, no subir a GitHub hasta mejorar.
- **piloto-semir** — PAUSADO. Mismo motivo que piloto-gmg.
- **open-seo** — PAUSADO. Parte del setup de SEO tools; requiere Docker, no instalado en esta máquina.
- **seonaut** — PAUSADO. Mismo bloqueo de Docker que open-seo.
- **serpbear** — ACTIVO (corriendo local, según setup de agosto) — verificar que sigue levantado si lo vas a usar.
- **quiz-marketing-appscript** — SHIPPED. Ya enlazado en el portfolio, no necesita más trabajo salvo mantenimiento.
- **smart-vice-landing** — SHIPPED. Primera prueba real de la skill /branding, cerrada.
- **powerbi-report-mcp** — ARCHIVABLE candidato. Repo de herramienta/MCP, sin actividad reciente aparente — confirmar si sigue en uso antes de archivar.
- **tools** — ACTIVO. Utilidades propias (hermes-setup, openclaw-setup, screenshot, referencia-apikey-mcp — guía de API/API key y MCP hechos bien, copiada desde Lotuscale el 16-sep para uso general).
- **media-buyer-agent** — NUEVO (2026-09-13). Agente de IA de compra de medios en arbitraje de afiliación (EPC vs CPC); solo recomienda, no ejecuta gasto. Fase 0 (aprendizaje humano) en curso, hermano de `marketing-analytics-agent` y `growth-agent`.
- **brag-videos** — ACTIVO (sin repo git, sin README). Vídeos de "brag"/presentación por proyecto: `lotuscale-presentation/` (piezas para Rania y LinkedIn, con script y borradores de post) y `nanami-mvp/` (vídeo del MVP). No es código, es material de comunicación.
- **marketing-analytics-agent** — NUEVO (2026-09-13). Agente de IA de medición: GA4+GTM+Data Studio. Fase 0 (aprendizaje, n8n), pausado hasta asentar Prácticas 3-4 del Módulo 6 y la sesión de Looker Studio del 14-sep. Hermano de `growth-agent`, no fusionar.
- **growth-agent** — NUEVO (2026-09-13). Agente de IA de estrategia: SEO+GEO+SEM+CRO, escala `~/.claude/skills/growth-audit-runbook/`. Fase 0 (proceso a mano) ya madura y validada en Contening+Lotuscale; Fase 1 (n8n) en espera del módulo de clase de SEO/GEO/SEM (~oct 2026).
- **rag-local-documentos** — PLANIFICADO (2026-09-21, carpeta + README creados, sin código). Agente RAG local sobre mis propios documentos (CV, proyectos, guías): Groq + base vectorial ligera (Chroma o SQLite-vec) + set de ~20 preguntas de evaluación. Versión mínima en 1-2 sesiones. Un repo por proyecto, hermano de `automatizaciones`.
- **lab-datos-atribucion** — PLANIFICADO (2026-09-21, aún sin carpeta). DuckDB (+ dbt-core) sobre los datos de leads de `lead-generation-multicanal` + dashboard (Evidence o Metabase, verificar requisitos antes de elegir). Cierra el hueco de "dashboard de atribución".

*(Creado 2026-09-05 en la auditoría de carpetas. No moví ninguna carpeta de sitio para no romper rutas de git/IDE.)*

**Convención (2026-09-21):** cada proyecto nuevo = carpeta propia en `dev/` + su propio repo. Cuando haya más carpetas se agrupan por área (IA, datos, automatización, marketing); de momento plano. Patrón de laboratorio local: motor local gratis + túnel estable + LLM gratis por API + almacenamiento propio. Criterios: RAM limitada (7,75 GB), preferir procesos ligeros a Docker/Java.

## Ideas por hacer (sin carpeta aún; 2026-09-21)
Orden aproximado de valor/esfuerzo. Verificar requisitos, licencias y límites gratuitos en la web antes de elegir herramienta.
- **simulador-ab-tests** — Python, significación estadística. Esfuerzo bajo, RAM mínima. Habilidad: growth, leer resultados con rigor.
- **ai-gateway** — servicio propio que habla con varios LLM gratuitos (Groq, Gemini, OpenRouter...), con fallback y control de límites. Habilidad: AI engineering.
- **observabilidad-ia** — logs y métricas por ejecución (coste y latencia por llamada). Encaja con el gateway y con leer datos.
- **plantilla-pyme-docker** — el stack n8n + túnel + LLM + datos empaquetado con `docker compose` y README de instalación. Candidato a pitch para Lotuscale/Contening (Docker no está instalado en esta máquina).
- **tracking-propio** — endpoint de eventos o Umami/Plausible en self-host. Analítica web y atribución.
- **crm-selfhost** — CRM ligero (p. ej. Twenty), probablemente pesado para 7,75 GB.
- **motores-alternativos** — probar Activepieces, Windmill o Node-RED frente a n8n; Flowise/Langflow para agentes visuales. Solo por aprendizaje.
- **lead-triage-agent-gratis** — reconstruir el original (n8n Cloud + Claude API de pago) sobre el stack gratuito.
- **ollama-local** — LLM 100% local, aparcado por la RAM; revisar en otro equipo.
- **roadmap de lead-gen y growth-marketing-automations** — pendientes en `automatizaciones/ROADMAP.md` (dashboard de atribución, capturas del README, SMS real, GA4 MCP...).
