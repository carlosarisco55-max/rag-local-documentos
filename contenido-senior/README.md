# contenido-senior (bandeja local de este proyecto)

Borradores/hallazgos de LinkedIn nacidos en **este proyecto**, guardados aquí primero para que quede constancia de dónde surgió cada uno. Esto es una bandeja local, no la fuente de verdad — la fuente de verdad sigue siendo `C:\Users\carlo\Contenido-Senior\` (organizada por tema) y la base de Notion **[Contenido LinkedIn](https://app.notion.com/p/6ff58e8b06884bf595c2ebbe8b3e0b4b)**.

## Cómo se llena

Cada archivo: `YYYY-MM-DD-titulo-borrador.md`. Un archivo por hallazgo/hito, no un doc gigante.

## Flujo (automático, lo hace Claude)

1. Surge algo digno de contar (hallazgo, decisión con criterio, automatización terminada, antes/después) trabajando en este proyecto.
2. Se guarda aquí, en esta carpeta, con fecha en el nombre.
3. Se copia el mismo contenido a `C:\Users\carlo\Contenido-Senior\{informacion|ejecuciones}\<área-temática>\` — **copia real, no symlink** (este equipo no soporta symlinks sin Modo Desarrollador, así que se prioriza fiabilidad sobre elegancia).
4. Pasa por `linkedin-skills:linkedin-humanizer --mode audit` antes de darse por bueno.
5. Se crea el borrador correspondiente en Notion (Estado=Borrador, Proyecto/tema=este proyecto).
6. Se anota en `C:\Users\carlo\Contenido-Senior\log-publicado.md`.

No se publica nunca directamente — todo queda como borrador para revisión manual.
