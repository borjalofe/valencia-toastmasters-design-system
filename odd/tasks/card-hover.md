# Card (V01-14): rest border, hover elevation, navy variant

Issue: borjalofe/valencia-toastmasters-design-system#14 · Spec: the issue body of #14 (gate-key V01-14). Branch: `issue/14-card`.

## Specs

- S1. Alcance, verbatim: «`registry/ui/card.tsx` con `Card`, `CardHeader`, `CardTitle`, `CardDescription`, `CardContent` y `CardFooter`; reposo con borde `--border` y sin sombra, hover con `--shadow-card` y desplazamiento de 2 px, `--radius-lg`, y variante `data-variant="navy"` sobre `--info` para los paneles navy del sitio de referencia. Sección `#card` en el artboard con tarjeta simple, con imagen, con acciones y navy.»
- S2. Exclusiones, verbatim: «No se replica la sombra fuerte en reposo ni el `scale(1.03)` del sitio original. No se implementa el carrusel de tarjetas ni las tarjetas circulares de retrato (backlog del sitio).»
- S3. Aceptación observable, verbatim:
  1. «El artboard muestra los cuatro casos en claro y oscuro y el estado hover con la sombra aplicada.»
  2. «En reposo no hay sombra: el valor computado de `box-shadow` es `none`.»
  3. «El hover no cambia el tamaño del texto ni provoca saltos de layout: sólo sombra y `translateY(-2px)`.»
  4. «La variante navy mantiene 10.80:1 de texto blanco sobre `--info`.»
  5. «`npm run check` sale 0.»
- S4. Evidencia esperada, verbatim: «Capturas de reposo y hover, valores computados de `box-shadow` y `transform`, el ratio de la variante navy y la salida de `npm run check`.»
- S5. Documentación, verbatim: «Fila de `card` en las reglas de componente y la desviación declarada del plan de fidelidad (sombra en hover en vez de reposo).»
- S6. Validación, verbatim: «`python3 scripts/verify_tokens.py` → exit 0. `npm run check` → exit 0.»

## Tasks

| ID | Task | Specs | Route | Commit |
| --- | --- | --- | --- | --- |
| T1 | Branch, trace and task file | S1 | inline | `238d3c0` |
| T2 | registry/ui/card.tsx | S1, S2, S3 | inline | `238d3c0` |
| T3 | Artboard #card section and CSS | S1, S3 | inline | `238d3c0` |
| T4 | check_card.py, fixtures, type test, chain | S3, S6 | inline | `c14a1aa` |
| T5 | design/system.md rule, docs/card.md, fidelity plan | S5 | inline | `60f4950` |
| T6 | Verification, slice and PR | S3, S4, S6 | inline | `c14a1aa` |

## Log

L1. Usuario: «mergeada, continúa con #14».
L2. Slice: 976 authored changed lines in 3 commits on `issue/14-card` since `daa6538` (`238d3c0` componente, artboard y hoja; `60f4950` docs; `c14a1aa` chequeos). Pasado el slice de ~400 líneas porque la sección del artboard trae matriz clara y oscura para cinco muestras cada una; queda registrado acá en vez de partir un componente en dos ramas.
L4. RDD: `assess` devolvió `reviewDue: true`, `risk: medium` / `nativeRisk: high` (`.github/workflows/verify-tokens.yml` y el antiguo script de tipo del shell, `shell_process`). Ante el 5.º fallo esperable de `nan/glm5.3-flash` (agotó su presupuesto de salida en #92, #10, #11 y #12) el humano eligió con `ask_user_choice` dejar #14 sin revisión nativa; no se abrió linaje ni se reenvía nada.

L5. Evidencia observada: `python3 scripts/verify_tokens.py` exit 0 (74 checks), `python3 scripts/check_artboard.py` exit 0 (58 checks, 16 eyebrows), `python3 scripts/check_card.py` exit 0 (65 checks), `sh scripts/check_card_test.sh` 35 casos 0 fallos, el antiguo script de tipo del shell 3 casos 0 fallos, `sh scripts/check_chain_test.sh` OK, `sh scripts/check_artboard_test.sh` OK, `sh scripts/verify_tokens_test.sh` 8 casos 0 fallos, `npm run check` exit 0. Las capturas de reposo y hover con los valores computados de `box-shadow` y `transform` quedan pendientes: piden navegador y esta sesión no tiene.
