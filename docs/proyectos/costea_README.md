<!--
fuente_original: C:\Users\carlo\dev\costea\README.md
fecha_version: 2026-08-20 (último commit del archivo, working tree limpio)
convertido: 2026-09-27
-->

# Costea

Agente de IA que lee tickets de proveedor por foto de WhatsApp y avisa a bares/restaurantes independientes de subidas de precio, sin introducir nada a mano — idea individual de Carlos García Arisco, separada del proyecto de equipo Contening. Fase 0: validación del dolor, sin producto construido todavía.

## Ver la landing en vivo

**https://carlosarisco55-max.github.io/costea/** — se actualiza solo en cada push a `index.html` (GitHub Pages vía GitHub Actions, ver `.github/workflows/pages.yml`). El repo sigue siendo privado; solo `index.html` se publica, `brand/`, `design-system/` y `docs/` no.

## Empezar aquí

1. Clona el repo.
2. Abre la carpeta con **Claude Code** — el archivo [`CLAUDE.md`](CLAUDE.md) en la raíz se carga automáticamente y da el contexto completo del proyecto.
3. Para ver la landing en local:
   ```
   python -m http.server 8000
   ```
   y abre `http://localhost:8000/index.html`.

## Estructura del repo

```
costea/
├── CLAUDE.md                  # Contexto del proyecto para Claude Code (léelo primero)
├── index.html                 # ★ La landing de validación (única página publicada)
├── brand/
│   ├── BRAND.md                # Brand book legible (marca, arquetipo, verificación externa)
│   ├── brand.json               # La marca como datos estructurados
│   └── design-tokens.css        # Paleta y tipografía en CSS
├── design-system/costea/MASTER.md   # Fase 1 del pipeline de diseño (ui-ux-pro-max)
└── docs/
    ├── entregables/Costea_Resumen_Ejecutivo.md   # Documento original del proyecto
    └── plan-marketing.md          # Plan de marketing completo (SOSTAC, 6 fases)
```

## Estado del pipeline de diseño (5 fases)

Aplicado completo — ver [[feedback_design_pipeline_4fases]] / repo `diseno-pipeline` para el método:

1. **Decidir** (`ui-ux-pro-max`): patrón "Waitlist/Coming Soon" adaptado (sin countdown ni cifras falsas — nada que mostrar todavía). Colores/tipografía reales de `brand.json`, no el genérico del motor.
2. **Dirigir** (`frontend-design`): el visual del hero — un ticket cuyas líneas se asientan y se convierten en un check verde al cargar, el momento "Mago" del arquetipo de marca.
3. **Construir**: HTML/CSS plano, sin framework — decisión deliberada para una única página de validación (no Tailwind, aunque la Fase 1 se etiquetó inicialmente como `html-tailwind`).
4. **Validar**: Lighthouse accesibilidad, 100/100.
5. **Lanzar**: backend real en Supabase (RLS, insert-only con consentimiento), verificado con un envío real + comprobación en base de datos + borrado; 0 avisos de seguridad; repo privado con solo la landing publicada.

## Qué falta por hacer

- **Fase 0 del propio roadmap**: 5-10 conversaciones reales con dueños de bares, 10-20 tickets reales para probar la lectura — nada de esto se ha hecho todavía, es el paso siguiente antes de construir producto.
- ~~Comparar Lido.app en detalle~~ ✅ Hecho (2026-08-20): resulta ser un producto genérico de documentos para gestorías, no de hostelería — sin app móvil, precio pensado para gestorías (29-650+ USD/mes), sin alertas de precio. Ver `docs/plan-marketing.md`.
- **Logo**: pendiente de generar, no bloqueante para una landing de validación (puede lanzar con wordmark tipográfico).
- **Dominio real**: `getcostea.com` decidido, no registrado todavía.
- Detalle completo en `CLAUDE.md` y `docs/plan-marketing.md`.

## Reglas del proyecto (no negociables)

- **No se inventan datos**: sin cifras de interés falsas, sin countdown de lanzamiento que no existe, sin promesas que el sistema no cumple. El proyecto está en fase de validación y así se comunica en toda la landing.
- Antes de tocar marca o mercado, lee `brand/BRAND.md` y `docs/plan-marketing.md` — son la fuente de verdad, no se re-derivan de memoria.
