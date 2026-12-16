# StatBlock (V01-20)

Issue #20 · rama `issue/20-stat-block` · spec canónica en el cuerpo del issue.

## Specs

- S1 (alcance): `registry/blocks/stat-block/` con las dos variantes del sitio de referencia (`stat-block-l` y `-r`).
- S2 (alcance): cifra en `--text-7xl` con `--font-display`, etiqueta en `--text-sm` con `--tracking-wide`, filete superior en `--primary`.
- S3 (alcance): disposición en una, dos o tres columnas según `md` y `lg`; sección `#stat-block` en el artboard.
- S4 (exclusiones): «No hay animación de conteo ni formateo automático de números: el valor entra como texto. No se incluye el fondo navy completo de la sección (`Card data-variant="navy"` cubre ese caso).»
- S5 (aceptación 1): «El artboard muestra la variante izquierda y la derecha, en una, dos y tres columnas.»
- S6 (aceptación 2): «Con la cifra más larga de ejemplo (`+12.000`), ninguna etiqueta desborda la celda en `md`.»
- S7 (aceptación 3): «La cifra y la etiqueta usan los tokens declarados; no hay tamaños en píxeles sueltos en el archivo.»
- S8 (aceptación 4): «`npm run check` sale 0.»
- S9 (documentación): «`docs/blocks/stat-block.md` con el mapeo a `.stat-block-l` y `.stat-block-r` del sitio de referencia.»
- S10 (validación): «`python3 scripts/check_artboard.py` → exit 0. `npm run check` → exit 0.»
- S11 (evidencia esperada): «Capturas de las tres densidades, el caso de cifra larga y la lista de tokens usados.»

## Tasks

| ID | Tarea | Specs | Ruta | Commit |
| --- | --- | --- | --- | --- |
| T1 | Branch, trace, task file | — | inline | pendiente |
| T2 | `registry/blocks/stat-block/stat-block.tsx` | S1–S4, S6, S7 | inline | pendiente |
| T3 | Artboard `#stat-block`, CSS, eyebrows | S3, S5 | inline | pendiente |
| T4 | `scripts/check_stat_block.py`, fixtures, tipo, cadena, workflow | S3, S5–S8, S10 | inline | pendiente |
| T5 | `design/system.md` y `docs/blocks/stat-block.md` | S9 | inline | pendiente |
| T6 | Verificación, slice, PR, CI, revisión | S8, S10, S11 | inline | pendiente |

## Log

L1 (pedido): «mergeada, continúa con #20».
L2 (nota): la variante `-l` alinea la celda a la izquierda y `-r` a la derecha (valor y etiqueta a la misma dirección de grilla); la grilla es `grid-cols-1 md:grid-cols-2 lg:grid-cols-3` con `gap-[var(--space-grid-gutter)]`, el filete es `border-t` en `--primary` y la celda usa `min-w-0` con la etiqueta en `break-words` para que `+12.000` o una etiqueta larga no desborden en `md`. El artboard muestra las densidades con modificadores `.stat-block--one/--two/--three` y apila a una columna en el media query existente.

L5 (decisión humana): ante `reviewDue: true` del `assess` sobre `2ff3ca5553d5a29cbc2d5b3d2f598b293ac6cc21`, el humano eligió dejar el PR #112 sin revisión nativa. No se abrió linaje ni se invocó `gentle_review_run`. Queda pendiente la evidencia humana de S11 (capturas de las tres densidades, el caso de cifra larga y la lista de tokens usados).
