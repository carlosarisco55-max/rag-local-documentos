<!--
fuente_original: C:\Users\carlo\dev\contening\README.md
fecha_version: 2026-09-20 (último commit del archivo, working tree limpio; sección "Qué falta por hacer" fechada internamente 2026-08-19)
convertido: 2026-09-27
-->

# Contening

Agente de IA que genera y gestiona el contenido en redes sociales de pymes — TFM del Máster en Marketing Digital e IA Generativa (Inesdi). Este repo es la base de trabajo compartida del equipo: código, identidad de marca y documentación del proyecto en un único sitio.

## Ver el sitio en vivo

**https://carlosarisco55-max.github.io/contening/** — se actualiza solo en cada push a `open-design/` (GitHub Pages vía GitHub Actions, ver `.github/workflows/pages.yml`). El repo sigue siendo privado; solo el contenido de `open-design/` se publica, `docs/entregables/` y el resto de `brand/` no.

## Empezar aquí

1. Clona el repo.
2. Abre la carpeta con **Claude Code** — el archivo [`CLAUDE.md`](CLAUDE.md) en la raíz se carga automáticamente y le da a Claude todo el contexto del proyecto (decisiones de marca, stack, estado actual, qué falta).
3. Para ver el sitio funcionando en local, sirve la carpeta `open-design/` con cualquier servidor estático, por ejemplo:
   ```
   cd open-design
   python -m http.server 8000
   ```
   y abre `http://localhost:8000/index.html`.

## Estructura del repo

```
contening/
├── CLAUDE.md               # Contexto del proyecto para Claude Code (léelo primero)
├── open-design/             # ★ Sitio actual y funcional: landing, app demo, blog, quiz, ebook
├── brand/                   # Identidad de marca: brand.json, tokens CSS, logos, brand book
├── docs/
│   └── entregables/          # Documentos oficiales del TFM (entrega 1, plan de stacks y costes)
└── landing/                  # Versión anterior de la landing (SUPERADA — no usar, se deja como histórico)
```

### `open-design/` — el sitio real (landing, app, blog, quiz, ebook)

Sitio estático multi-página, sin build step, listo para abrir directamente:

- `index.html` — landing principal (waitlist + quiz)
- `app.html` — demo del panel de producto (calendario de contenido, onboarding, cuenta, rendimiento)
- `blog.html` + 9 posts (`blog-*.html`) — blog con casos de uso por sector
- `quiz.html` — "¿Qué creador de contenido eres?" (lead magnet, 8 preguntas)
- `ebook.html` — guía descargable de 8 capítulos (segundo lead magnet), con PDF descargable en `assets/ebook/`
- `privacidad.html` — política de privacidad
- Backend real: Supabase (tabla `waitlist`), ver detalles en `CLAUDE.md`

### `brand/` — identidad de marca

- `CONTENING-BRAND.md` — brand book consolidado (misión/visión, buyer personas, tono de voz, paleta, tipografía) — **fuente única de verdad**, no rehacer desde cero
- `brand.json` — la marca como datos estructurados (lo consumen las skills de diseño de Claude Code)
- `design-tokens.css` — paleta y tipografía como variables CSS
- `logo/` — logotipo en todas sus variantes (claro/oscuro/icono) en SVG y JPEG

### Otras ubicaciones relacionadas con este proyecto

- Seguimiento de portfolio/estado → `OneDrive/Portfolio`
- Roadmap de growth (SEO/GEO/SEM/CRO) → artefactos de Claude "Contening — Hoja de Ruta Maestra" y "Growth Contening"
- `OneDrive/Documentos/Contening_ARCHIVADO-ver-dev-contening/` — copia antigua de todo lo de `docs/proyecto-fuente/` y `brand/logo/`, ya superada por este repo (2026-09-05)

### `docs/entregables/` — documentación oficial del TFM

- `Contening_1a_Entrega_TFM.docx` — primera entrega del proyecto (base original: misión, mercado, propuesta de valor)
- `Contening_PlanAccionCostesStacks.pdf` — arquitectura técnica real (stack, 9 agentes n8n, costes, plan de acción) — **fuente de verdad para cualquier decisión de stack/coste**

## Qué falta por hacer (estado a 2026-08-19)

- **Backend de email real**: ningún formulario envía email todavía (ni la guía, ni el quiz). Hoy solo se desbloquea contenido en la propia página. Enviar copia por email (Resend + Supabase Edge Function) queda como mejora futura, aparcada a propósito — no construir sin que el equipo lo decida.
- **Migración a Lovable**: decisión tomada de quedarnos en HTML estático hasta que todo esté correcto y lanzado; no empezar la migración antes de eso.
- **CSS de componentes** (nav/footer/botones) sigue duplicado por página — los tokens de color/tipografía ya están centralizados en `assets/css/tokens.css`, el resto no.
- **Dominio real**: todas las URLs (sitemap, OG, canonical) usan el placeholder `contening.com`, que no está registrado todavía.
- Detalle completo de decisiones, bugs corregidos y aprendizajes técnicos en `CLAUDE.md`.

## Reglas del proyecto (no negociables)

- **No se inventan datos**: sin testimonios falsos, sin cifras de clientes, sin funcionalidades que no existen. El proyecto está en fase de waitlist (pre-lanzamiento) y así se comunica en todo el sitio.
- **Toda decisión visual lleva su HEX exacto y su tipografía exacta** — nunca "un morado corporativo", siempre `#6938EF`.
- Antes de tocar marca o stack, lee `brand/CONTENING-BRAND.md` y `docs/entregables/Contening_PlanAccionCostesStacks.pdf` — son la fuente de verdad, no se re-derivan de memoria.
