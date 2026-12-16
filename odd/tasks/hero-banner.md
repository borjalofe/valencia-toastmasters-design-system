# HeroBanner with brand scrim and pill CTA, no autoplay (V01-19)

Issue #19, Milestone M1, `registry/blocks/hero-banner/` with section `#hero-banner` in `design/system.html`.

## Specs

S1. **Alcance** verbatim: «`registry/blocks/hero-banner/` con imagen de fondo y scrim `--brand-scrim` (`rgb(0 0 0 / 0.5)`), titular `--text-7xl` con `--leading-tight`, párrafo de apoyo en `--text-lg`, CTA `tertiary` con `--radius-pill` y padding `--space-hero-pad`, y variante sin imagen sobre `--primary`. Un solo slide: sin carrusel. Sección `#hero-banner` en el artboard.»

S2. **Exclusiones** verbatim: «No hay autoplay, slides, puntos ni controles: `carousel` es v0.6 y el hero animado se decide en el backlog del sitio. No se incluyen binarios de imagen: el artboard usa un degradado y un placeholder.»

S3. **Aceptación 1** verbatim: «El artboard muestra el hero con imagen (placeholder), sin imagen y en ancho móvil.»

S4. **Aceptación 2** verbatim: «El texto sobre el scrim supera 4.5:1 en el peor caso de la imagen de prueba; sin imagen, el titular va sobre `--primary` a 10.08:1.»

S5. **Aceptación 3** verbatim: «El CTA es una píldora con altura de 44 px y no se parte en dos líneas con `--text-lg`.»

S6. **Aceptación 4** verbatim: «No hay recursos externos ni imágenes de marca en el bloque.»

S7. **Aceptación 5** verbatim: «`npm run check` sale 0.»

S8. **Documentación** verbatim: «`docs/blocks/hero-banner.md` con tokens, el placeholder usado y la nota de que el carrusel queda para v0.6.»

S9. **Validación** verbatim: «`python3 scripts/verify_tokens.py` → exit 0. `npm run check` → exit 0.»

S10. **Evidencia** verbatim: «Capturas de los tres casos por tema, el ratio medido por región del scrim y la salida de `npm run check`.»

## Tasks

| Task | What | Specs | Route | Commit |
| --- | --- | --- | --- | --- |
| T1 | Branch, trace, task file | — | inline | f6a1460 |
| T2 | `registry/blocks/hero-banner/hero-banner.tsx` | S1, S2, S4, S5, S6 | inline | f6a1460 |
| T3 | Artboard `#hero-banner`, CSS, eyebrows | S3 | inline | b4e726c |
| T4 | `scripts/check_hero_banner.py`, fixtures, chain, workflow | S4, S5, S6, S7, S9 | inline | 555b651 |
| T5 | `design/system.md` rule and `docs/blocks/hero-banner.md` | S8 | inline | f6a1460 |
| T6 | Verification, slice, PR, CI, review decision | S7, S9, S10 | inline | pendiente |

## Log

L1 (usuario): «mergeada, continúa con #19»

L2 (nota): el CTA usa `Button` con `variant="tertiary"` y `rounded-[var(--radius-pill)]`; `--text-lg` en la etiqueta y `whitespace-nowrap` para que nunca se parta. La variante sin imagen va sobre `--primary` con `--primary-foreground`, que en oscuro es tinta sobre amarillo (11.52:1). El scrim se mide contra la parada más clara del degradado placeholder, que es el peor caso del placeholder.

L3 (evidencia): `npm run check` exit 0; `python3 scripts/verify_tokens.py` 77 checks; `python3 scripts/check_artboard.py` 83 checks (21 eyebrows); `python3 scripts/check_hero_banner.py` 118 checks; `sh scripts/check_hero_banner_test.sh` 26 casos, 0 fallos; `sh scripts/hero_banner_type_test.sh` 4 casos, 0 fallos. Contraste medido desde los tokens: blanco sobre el scrim en la parada más clara del placeholder (`--brand-navy-600`) = 13.80:1, `--brand-maroon-400` = 15.19:1, `--brand-maroon-700` = 16.97:1; la variante sin imagen sobre `--primary` = 10.08:1 en claro y 11.52:1 en oscuro.

L4 (límite de slice): 1104 líneas autoradas en 3 commits (`f6a1460`, `b4e726c`, `555b651`), por encima del slice de ~400. Registrado para elegir la forma de entrega al publicar.

L5 (decisión humana): ante `reviewDue: true` del `assess` sobre `5d610bbdad43372045ab5b0cdd8f0249f4e1e1ef`, el humano eligió dejar el PR #111 sin revisión nativa. No se abrió linaje ni se invocó `gentle_review_run`. Queda pendiente la evidencia humana de S10 (capturas de los tres casos por tema, el ratio medido por región del scrim y la salida de `npm run check`).
