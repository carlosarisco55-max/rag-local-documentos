<!--
fuente_original: C:\Users\carlo\dev\media-buyer-agent\README.md
fecha_version: 2026-09-13 (último commit, working tree limpio)
convertido: 2026-09-27
verificado: consistente con dev/ESTADO.md (2026-09-21).
-->

# Media Buyer Agent

Agente de IA de **compra de medios en arbitraje de afiliación**: decide dónde meter
presupuesto publicitario y dónde no, razonando sobre la economía real de cada oferta
(EPC vs CPC) en vez de sobre intuición o vanity metrics.

**No lanza campañas, no mueve presupuesto, no cambia pujas.** Recomienda y explica el
porqué con el € en juego encima de la mesa; la persona aprueba y ejecuta. Esa frontera es
permanente, no una limitación temporal del MVP.

## Los tres agentes hermanos

| Repo | Capa | Alcance |
|---|---|---|
| `dev/marketing-analytics-agent` | Medición | GA4, GTM, Looker/Data Studio |
| `dev/growth-agent` | Estrategia orgánica y de conversión | SEO, GEO, SEM (auditoría), CRO |
| **`dev/media-buyer-agent`** (este) | **Ejecución con dinero** | Compra de tráfico pagado contra ofertas de afiliación |

Son hermanos, no fusionados. Este es el único de los tres que opera sobre decisiones con
gasto real, y por eso es el que tiene los guardrails más estrictos.

## Empezar por aquí

1. `CLAUDE.md` — contexto completo para trabajar en este repo.
2. `docs/contexto-negocio-arbitraje.md` — la economía del negocio, en una página.
3. `docs/decisions/2026-09-13-scope-y-fases.md` — por qué existe y las fases.
4. `docs/onboarding-plataforma.md` — cómo aprender la plataforma de tracking (HasOffers/Aftrad).

## Estado

**Fase 0 (aprendizaje humano) en curso.** El agente no se construye hasta que exista un
histórico real de decisiones sobre el que calibrarse — ver la tabla de fases en
`CLAUDE.md`. Esto es deliberado, no una tarea pendiente.
