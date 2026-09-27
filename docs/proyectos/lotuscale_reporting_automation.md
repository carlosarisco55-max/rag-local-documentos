<!--
fuente_original: C:\Users\carlo\dev\brag-videos\lotuscale-presentation\ (brag-plan.md, SCRIPT.md) + dev\ESTADO.md
fecha_version: 2026-09-23 (última verificación de la validación de datos mencionada en el guion original)
convertido: 2026-09-27
nota: resumen deliberadamente anonimizado. El material original contiene cifras reales de cliente
      y nombres de compañeros de Lotuscale y no se ingiere tal cual en este RAG por confidencialidad
      (ver conversación 2026-09-27). Sigue el mismo criterio que la versión pública/anónima del
      vídeo ya producida ("Piece B anon"): sin nombre de empresa, sin cifras reales.
-->

# Automatización de reporting de afiliación (Lotuscale)

Durante las prácticas de Growth Digital Marketing en Lotuscale, construí una automatización de reporting sobre la plataforma de tracking de afiliación (HasOffers), pensada para sustituir el proceso manual de "entrar a la plataforma, exportar CSV, esperar a que alguien pida los números".

## Qué hace

Un único workflow en **n8n** con cuatro ramas independientes, cada una en su propio horario y con su propia recuperación ante fallos:
- Alertas
- Reporting diario (con una comprobación de validación cruzada, ver abajo)
- Scorecard semanal
- Informe mensual de red

## Lo más destacable técnicamente

- **Validación cruzada automática**: en cada ciclo, un segundo conector (construido por un compañero del equipo) comprueba sus resultados contra el feed directo de la plataforma, para detectar cualquier desviación en los datos antes de que lleguen a un informe.
- **Recuperación ante fallos**: reintentos configurados por rama, sin intervención manual.
- Resultado comunicable: se hizo una pieza de vídeo de presentación en dos versiones — una interna (con datos reales, para el equipo) y una versión pública anonimizada para LinkedIn (sin nombre de cliente ni cifras reales), mostrando que la automatización se puede explicar sin exponer datos sensibles.

## Contexto

Este proyecto es la base de la línea "Automatizaciones de growth con n8n" que aparece en el CV. Ver también `dev/ESTADO.md` para el estado general de las automatizaciones del usuario.
