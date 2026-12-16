# Badge (V01-15)

Session trace for issue #15. The issue body is the specification.

## Specs

S1 (Alcance): `registry/ui/badge.tsx` con variantes `default` (marrón), `highlight` (gold con etiqueta tinta) y `outline` (borde `--border`, texto `--foreground`), tamaño compacto con `--text-caption`, y variante de etiqueta en mayúsculas con `--tracking-caps`.

S2 (Alcance): Sección `#badge` en el artboard con las tres variantes sueltas y dentro de una card.

S3 (Exclusiones): No hay badge interactivo ni badge con acción de cierre. No se usa blanco sobre `--highlight-strong`.

S4 (Aceptación observable): El artboard muestra las tres variantes en claro y oscuro, sueltas y en una card.

S5 (Aceptación observable): `highlight` da 11.52:1 con tinta y el verificador comprueba la pareja; ninguna variante usa blanco sobre gold.

S6 (Aceptación observable): La variante de etiqueta aplica `text-transform: uppercase` con `letter-spacing: 0.08em` y no se usa como cuerpo de texto.

S7 (Aceptación observable): `npm run check` sale 0.

S8 (Evidencia esperada): Capturas por tema y contexto, ratio de `highlight`, y valor computado de `letter-spacing`.

S9 (Documentación): Fila de `badge` en las reglas de componente, con la regla de mayúsculas sólo en etiquetas cortas.

S10 (Validación): `python3 scripts/verify_tokens.py` → exit 0. `npm run check` → exit 0.

## Tasks

| ID | Task | Specs | Route | Commit |
| --- | --- | --- | --- | --- |
| T1 | Branch, trace and task file | S1 | inline | 47ffe54 |
| T2 | registry/ui/badge.tsx | S1, S3, S5 | inline | 47ffe54 |
| T3 | Artboard #badge section and CSS | S2, S4, S6 | inline | 47ffe54 |
| T4 | check_badge.py, fixtures, type test, chain | S5, S6, S7, S10 | inline | 27860b0 |
| T5 | design/system.md rule and docs/badge.md | S6, S9 | inline | 47ffe54, 5cfaf5d |
| T6 | Verification, slice and PR | S7, S8, S10 | inline | este commit |

## Log

L1. Usuario: «mergeada, continúa con #15».

L2. Slice: 722 authored changed lines in 3 commits on issue/15-badge since origin/main, past the ~400-line slice. The delivery shape is chosen when publishing.

L3. Decision: `default` paints the theme-invariant brand primitive `--brand-maroon-500` with `--brand-surface-0` on top (10.08:1 in both themes). No semantic token is maroon in the dark layer: `--primary` flips to yellow there and would collide with `highlight`.

L4. Evidence observed on this branch:
- `python3 scripts/verify_tokens.py` → RESULT: all 77 checks passed (three new pairs: badge maroon foreground on maroon light and dark, dark highlight-foreground on highlight).
- `python3 scripts/check_artboard.py` → RESULT: all 63 checks passed, 17 numbered eyebrows ascend 01..17.
- `python3 scripts/check_badge.py` → RESULT: all 44 checks passed.
- `sh scripts/check_badge_test.sh` → 31 case(s), 0 failure(s).
- `sh scripts/badge_type_test.sh` → 3 case(s), 0 failure(s).
- `sh scripts/check_chain_test.sh` → OK check chain; `sh scripts/check_artboard_test.sh` OK; `sh scripts/verify_tokens_test.sh` 8 case(s), 0 failure(s).
- `npm run check` → exit 0, `all available checks passed`.

L5. Pending human evidence for S8: captures of `#badge` in both themes, loose and inside a card, plus the computed `letter-spacing` of the label sample (expected 0.08em) read in a browser. The 11.52:1 ratio of `highlight` is measured by `verify_tokens.py`.

L6. Human decision: the candidate stays unreviewed. `assess` reported `reviewDue: true` (`risk: medium`, `nativeRisk: high`, `.github/workflows/verify-tokens.yml` and `scripts/badge_type_test.sh`), the human chose "Dejar sin revisión nativa" in the choice prompt, and no review lineage was opened. The single available reviewer had already exhausted its output budget on #92, #10, #11 and #12.
