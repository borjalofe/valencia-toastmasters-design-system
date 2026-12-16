# SiteHeader with brand gradient, click navigation and visible search (V01-18)

Issue #18, Milestone M1, `registry/blocks/site-header/` with section `#site-header` in `design/system.html`.

## Specs

S1. **Alcance** verbatim: «`registry/blocks/site-header/` con el header de marca: barra superior marrón `--brand-maroon-600`, gradiente `#892c3b` → `#69212d`, ancho `--container-nav`, sticky con `--z-sticky`, ítems de navegación que abren con click y teclado (nunca por hover), buscador con `Input` y `Button` visible desde `md`, y disclosure móvil propio con `aria-expanded` y foco contenido. Sección `#site-header` en el artboard, en escritorio y en móvil.»

S2. **Exclusiones** verbatim: «No se usa `Sheet` (v0.3) ni `NavigationMenu` (v0.4): el disclosure móvil es propio y la navegación es una lista de enlaces. No se implementa el selector de idioma (v0.3 `combobox`). No se incluye el login ni el carrito del sitio de referencia.»

S3. **Aceptación 1** verbatim: «El artboard muestra el header en escritorio, en móvil cerrado y en móvil abierto, en claro y en oscuro.»

S4. **Aceptación 2** verbatim: «Ningún submenú se abre con hover: sólo click, `Enter`, `Space` o flechas.»

S5. **Aceptación 3** verbatim: «El header queda fijo al scrollear y no tapa el foco: el elemento enfocado siempre es visible.»

S6. **Aceptación 4** verbatim: «El disclosure móvil devuelve el foco al botón que lo abrió y se cierra con `Esc`.»

S7. **Aceptación 5** verbatim: «`npm run check` sale 0.»

S8. **Documentación** verbatim: «`docs/blocks/site-header.md` con tokens que consume, estados y la razón de la navegación por click.»

S9. **Validación** verbatim: «`python3 scripts/check_artboard.py` → exit 0. `npm run check` → exit 0. `npx shadcn@latest build` → `public/r/site-header.json` presente (el registro se crea en V01-24; este issue sólo deja el bloque listo para empaquetar).»

S10. **Evidencia** verbatim: «Capturas de los tres estados por tema, la secuencia de teclado del submenú y del disclosure, y la salida de `npm run check`.»

## Tasks

| Task | What | Specs | Route | Commit |
| --- | --- | --- | --- | --- |
| T1 | Branch, trace, task file | — | inline | pendiente |
| T2 | `registry/blocks/site-header/site-header.tsx` | S1, S2, S4, S5, S6 | inline | pendiente |
| T3 | Artboard `#site-header`, CSS and eyebrow order | S3 | inline | pendiente |
| T4 | `scripts/check_site_header.py`, fixtures, type test, chain | S4, S5, S6, S7, S9 | inline | pendiente |
| T5 | `design/system.md` row and `docs/blocks/site-header.md` | S8 | inline | pendiente |
| T6 | Verification, slice, PR, CI, review decision | S7, S9, S10 | inline | pendiente |

## Log

L1 (usuario): «mergeada, continúa con #18»

L2 (nota): `check_artboard.py` ya descubre `registry/blocks/<slug>/`, así que la sección `#site-header` cubre el bloque sin tocar el checker del artboard. `npx shadcn@latest build` queda fuera de este issue: el registro se crea en V01-24 y `scripts/check.sh` ya imprime el skip de `registry build`.

L5 (decisión humana): ante `reviewDue: true` del `assess` sobre `544f19028ca84013a9f98406a1dfef5b525ea647..dd978c4`, el humano eligió dejar el PR #110 sin revisión nativa. No se abrió linaje ni se invocó `gentle_review_run`. Queda pendiente la evidencia humana de S10 (capturas de los tres estados por tema y secuencia de teclado).
