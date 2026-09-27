<!--
fuente_original: C:\Users\carlo\dev\growth-agent\README.md
fecha_version: 2026-09-13 (último commit, working tree limpio)
convertido: 2026-09-27
verificado: consistente con dev/ESTADO.md (2026-09-21) — Fase 0 madura y validada, Fase 1 en espera de octubre 2026.
-->

# Growth Agent

Agente de IA que audita y hace crecer **SEO, GEO, SEM/Ads y CRO** de un negocio,
apoyado en el orquestador ya construido `growth-audit-runbook` y en las skills de
conocimiento de growth marketing de Claude Code, en vez de correr esa auditoría a mano
en cada conversación.

Proyecto hermano de [`marketing-analytics-agent`](../marketing-analytics-agent) (medición
GA4+GTM+Data Studio) — distintos alcances, distinto ritmo. Este repo se centra en
estrategia de adquisición y conversión, no en la capa de medición.

**Estado actual:** Fase 0 completa (proceso maduro a mano vía `growth-audit-runbook`,
validado en 2 negocios reales). Fase 1 (primer workflow automatizado en n8n) en espera
del módulo de SEO/GEO/SEM del máster (~mediados de octubre de 2026).

Detalles de arquitectura, fases y restricciones: ver [`CLAUDE.md`](./CLAUDE.md).
