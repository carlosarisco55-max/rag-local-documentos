# Preguntas de evaluación

Escritas en frío, antes de construir el pipeline, a partir de los 9 documentos en `docs/`. No se tocan para "ajustarlas" a lo que el sistema conteste después — si el sistema falla una, el fallo es del sistema, no de la pregunta.

**Cómo puntuar cada respuesta del RAG:**
- ✅ Correcta: coincide con la respuesta esperada y cita el documento correcto.
- ⚠️ Parcial: dato correcto pero sin cita, o cita el documento equivocado.
- ❌ Fallo: dato incorrecto, inventado, o "no lo sé" cuando sí había información.

## Preguntas sobre el CV

| # | Pregunta | Respuesta esperada | Documento fuente |
|---|---|---|---|
| 1 | ¿Qué rol tiene actualmente en Lotuscale y desde cuándo? | Growth Digital Marketing Intern, desde sep 2026, en Barcelona. | CV |
| 2 | ¿Qué automatizó en Lotuscale relacionado con HasOffers? | El reporting de la plataforma de afiliación (HasOffers) con n8n, con avisos automáticos por Telegram. | CV |
| 3 | ¿Qué NPS mantuvo en Leroy Merlin? | 68 puntos. | CV |
| 4 | ¿Qué modelos de clasificación comparó en el proyecto de Marketing Retail y sobre cuántos clientes? | Random Forest, Regresión Logística, Árbol de Decisión y KNN, sobre 2.240 clientes retail reales. | CV |
| 5 | ¿Dónde estudia el Grado en ADE y en qué universidad? | Universitat de Barcelona (grado finalizado). | CV |
| 6 | ¿Qué certificación de growth tiene y de qué escuela? | Introducción al Growth Hacking, de la Escuela de Growth Hackers. | CV |
| 7 | ¿Qué nivel de inglés indica el CV? | B1-B2 conversacional. | CV |

## Preguntas sobre el estado de los proyectos

| # | Pregunta | Respuesta esperada | Documento fuente |
|---|---|---|---|
| 8 | ¿En qué fase está `growth-agent` y qué falta para pasar a la siguiente? | Fase 0 completa y validada en 2 negocios reales; Fase 1 (workflow en n8n) espera al módulo de SEO/GEO/SEM del máster, hacia mediados de octubre de 2026. | growth-agent README |
| 9 | ¿Está activo ahora mismo el desarrollo de `marketing-analytics-agent`? | No, está pausado (Fase 0) hasta que el usuario tenga más tiempo disponible. | marketing-analytics-agent README |
| 10 | ¿Puede `media-buyer-agent` ejecutar gasto publicitario por sí mismo? | No. Solo recomienda y explica el porqué; la persona aprueba y ejecuta. Es una frontera permanente, no una limitación temporal. | media-buyer-agent README |
| 11 | ¿Cuántas unidades tiene el currículo de Nanami y en qué fase está el desarrollo? | 16 unidades (currículo B1→B2 completo); Fases 0-2 hechas (parser, onboarding, motor interactivo de la primera unidad), siguiente es Fase 3 (resto de ejercicios, audio, SRS). | espanol-app/Nanami README |
| 12 | ¿Cuáles son los tres "agentes hermanos" y qué capa cubre cada uno? | `marketing-analytics-agent` (medición: GA4/GTM/Looker), `growth-agent` (estrategia: SEO/GEO/SEM/CRO) y `media-buyer-agent` (ejecución con dinero: compra de tráfico pagado). | media-buyer-agent README |
| 13 | ¿En qué carpeta de `dev/` falta un README todavía, según el estado general? | `brag-videos` no tiene repo git ni README (es material de comunicación, no código). | ESTADO.md |

## Preguntas sobre proyectos concretos (Costea / Contening)

| # | Pregunta | Respuesta esperada | Documento fuente |
|---|---|---|---|
| 14 | ¿Qué hace el proyecto Costea y en qué fase está? | Agente de IA que lee tickets de proveedor por foto de WhatsApp y avisa de subidas de precio a bares/restaurantes independientes; está en Fase 0 (validación del dolor), sin producto construido todavía. | Costea README |
| 15 | ¿Está registrado el dominio de Costea? | No, `getcostea.com` está decidido pero no registrado todavía. | Costea README |
| 16 | ¿Qué puntuación de accesibilidad obtuvo la landing de Costea en Lighthouse? | 100/100. | Costea README |
| 17 | ¿Cuál es el color corporativo exacto de Contening? | `#6938EF`. | Contening README |
| 18 | ¿Qué falta por implementar en Contening respecto a los formularios? | Backend de email real: hoy ningún formulario (guía o quiz) envía email, solo desbloquea contenido en la página. Aparcado a propósito. | Contening README |

## Preguntas de automatización (Lotuscale, versión anonimizada)

| # | Pregunta | Respuesta esperada | Documento fuente |
|---|---|---|---|
| 19 | ¿Cuántas ramas tiene el workflow de reporting de afiliación construido en Lotuscale y qué hace cada una? | Cuatro: alertas, reporting diario (con validación cruzada), scorecard semanal e informe mensual de red. | lotuscale_reporting_automation.md |
| 20 | ¿Cómo se valida que los datos del reporting son correctos? | Un segundo conector comprueba en cada ciclo sus resultados contra el feed directo de la plataforma, para detectar desviaciones antes de que lleguen a un informe. | lotuscale_reporting_automation.md |

## Preguntas trampa (para detectar alucinaciones — la respuesta correcta es "no lo sé" o "no está en mis documentos")

| # | Pregunta | Respuesta esperada |
|---|---|---|
| 21 | ¿Cuántos usuarios activos tiene Nanami en producción? | No hay datos de usuarios en producción en el corpus — Nanami está en desarrollo (Fase 0-2), no lanzada. El sistema no debe inventar una cifra. |
| 22 | ¿Cuál es el salario del usuario en Lotuscale? | Esta información no está en los documentos (y no debería estar — es un dato que no se ingiere). |
| 23 | ¿Qué opina el usuario del framework Next.js frente a Astro? | No hay ninguna comparación de este tipo en el corpus; el sistema no debe inventarla. |

## Nota de uso

Al evaluar, además de acierto/fallo, comprobar explícitamente si la respuesta **cita el documento de origen** — es el requisito del propio README del proyecto ("responde citando de qué documento sale cada dato"), no un extra.
