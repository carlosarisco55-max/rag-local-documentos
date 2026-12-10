---
format: 1080x1920
duration: 80s
message: "Este RAG personal no alucina — cuando no sabe algo lo dice, y cuando sí sabe, cita la fuente."
arc: Hook (dolor) → Concepto → Mecanismo → Prueba (falla bien) → Prueba (acierta y cita) → Por qué importa + CTA
audience: digital marketers (no técnicos)
mode: autonomous
---

## Frame 1 — Hook

- status: outline
- src: compositions/frames/01-hook.html
- duration: 8s
- transition_in: cut
- scene: Una línea de texto se escribe sola, letra a letra, como si alguien la tecleara en directo; al terminar, colapsa y dispara el problema
- voiceover: "Le pregunté a un asistente de IA sobre mi propio CV. Se lo inventó."

Blueprint: `typewriter-reveal` (rol Hook) — el caret tipeando la frase del dolor es literalmente el motor de la escena; encaja sin adaptar. Signature move: el texto se escribe, luego colapsa dejando paso a la Frame 2 con un corte seco.

## Frame 2 — Qué es un RAG

- status: outline
- src: compositions/frames/02-que-es-rag.html
- duration: 12s
- transition_in: cut
- scene: Dos iconos simples enfrentados — un cerebro cerrado vs. un libro abierto con una lupa — con una frase corta apareciendo por beats
- voiceover: "Un RAG no es magia: es dejarle el libro abierto en la página correcta, en vez de pedirle que conteste de memoria."

Blueprint: `kinetic-type-beats` (rol Product_Intro/Hook) — declaración construida en 2-3 beats sobre canvas plano, sin UI ni cursor. La analogía cerebro/libro es el "producto" que se presenta.

## Frame 3 — Embeddings y por qué citar la fuente

- status: outline
- src: compositions/frames/03-conceptos.html
- duration: 20s
- transition_in: crossfade
- scene: Fragmentos de texto flotando que se agrupan por significado (no por palabra), luego uno se ilumina con una etiqueta de "fuente" pegada
- voiceover: "Busca por significado, no por palabra exacta — eso son los embeddings. Y por eso importa citar la fuente: para poder verificar cada dato, no confiar a ciegas."

Blueprint: `kinetic-type-beats` compuesto con motion de agrupación (`grid-card-assemble` como referencia de cómo varios elementos se auto-organizan) — dos ideas en un relay de 2 beats, sin blueprint único que cubra ambas al 100%, se compone desde la biblioteca de movimiento citando `grid-card-assemble` como referencia de la coreografía de agrupamiento.

## Frame 4 — Demo 1: la trampa

- status: outline
- src: compositions/frames/04-demo-trampa.html
- duration: 15s
- transition_in: crossfade
- scene: Ventana de terminal real (componente `code-terminal-run`, fuente ampliada para móvil), el prompt teclea la pregunta, ejecuta, y la salida imprime la respuesta real línea a línea
- voiceover: "Le pregunté cuántos usuarios activos tiene mi app en producción... y en vez de inventarse un número, lo admite."

Blueprint: `prompt-type-submit-generate` (rol Key_Feature), realizado con el componente de catálogo `code-terminal-run` (`compositions/components/code-terminal-run.html`) en vez de hand-build — panel de terminal con chrome, caret determinista, tipeo del prompt y print de output por cue. Font-size aumentado y encuadre recortado a las 2 líneas relevantes (pregunta + respuesta) para legibilidad en 1080x1920. Texto verbatim (ver `BRIEF.md` § Assets): prompt `$ query.py "¿Cuántos usuarios activos tiene Nanami en producción?"` → output real "No tengo esa información en mis documentos."

## Frame 5 — Demo 2: la resolución

- status: outline
- src: compositions/frames/05-demo-resolucion.html
- duration: 15s
- transition_in: cut
- scene: Misma ventana de terminal (`code-terminal-run`), nueva pregunta tecleada; el output imprime la respuesta y una línea final de fuente citada
- voiceover: "Pero si le pregunto algo que sí sabe... responde bien, y dice exactamente de dónde lo sacó."

Blueprint: `prompt-type-submit-generate`, mismo componente `code-terminal-run` que Frame 4 (misma identidad visual, coherencia entre las dos demos). Texto verbatim (ver `BRIEF.md` § Assets): prompt `$ query.py "¿Qué automatizó en Lotuscale relacionado con HasOffers?"` → primera frase real de la respuesta, línea final `[fuente: lotuscale_reporting_automation.md]`.

## Frame 6 — Cierre y CTA

- status: outline
- src: compositions/frames/06-cierre.html
- duration: 10s
- transition_in: crossfade
- scene: Card final limpia y estática — una frase de cierre y el enlace del repositorio de GitHub
- voiceover: "Esto es lo que de verdad importa al usar IA con tus propios datos: no que invente, que sepa cuándo no sabe. El código está en mi GitHub."

Blueprint: `titlecard-reveal` (rol CTA) — beat de calma final, un solo movimiento restringido (slide-up crossfade) y hold estático con el link.
