# Separator with orientation and semantics (V01-16)

Issue #16, Milestone M1, `registry/ui/separator.tsx` over Radix, section `#separator` in `design/system.html`.

## Specs

S1. **Alcance** verbatim: «`registry/ui/separator.tsx` (Radix) con orientación horizontal y vertical, grosor de 1 px en `--border`, comportamiento puramente decorativo (`decorative` por defecto) y variante semántica con `role="separator"` cuando divide secciones reales. Sección `#separator` en el artboard.»

S2. **Exclusiones** verbatim: «No se usa `--input` para separadores decorativos ni `--border` como borde de control, que es el error inverso y ya está resuelto en `input`.»

S3. **Aceptación 1** verbatim: «El artboard muestra separador horizontal, vertical y dentro de una card.»

S4. **Aceptación 2** verbatim: «El separador decorativo no aparece en el árbol de accesibilidad; el semántico sí, con su orientación.»

S5. **Aceptación 3** verbatim: «El grosor computado es 1 px y el color es `--border`.»

S6. **Aceptación 4** verbatim: «`npm run check` sale 0.»

S7. **Evidencia esperada** verbatim: «Capturas de los tres casos y los atributos ARIA del ejemplo semántico.»

S8. **Documentación** verbatim: «Regla "borde decorativo contra borde de control" en `design/system.md`, con la excepción documentada del verificador.»

S9. **Validación** verbatim: «`python3 scripts/check_artboard.py` → exit 0. `npm run check` → exit 0.»

## Tasks

| ID | Task | Spec | Route | Commit |
| --- | --- | --- | --- | --- |
| T1 | Branch, trace and task file | S1 | inline | 30631d8..458ac1d |
| T2 | registry/ui/separator.tsx over Radix | S1, S2, S4, S5 | inline | b66aa54 |
| T3 | Artboard #separator section, CSS and eyebrow order | S3, S4, S5, S9 | inline | b66aa54 |
| T4 | check_separator.py, fixtures, type test, chain | S4, S5, S6, S9 | inline | 13bfc38, 095851e |
| T5 | design/system.md rule and docs/separator.md | S2, S8 | inline | 458ac1d |
| T6 | Verification, slice and PR | S6, S7, S9 | inline | 458ac1d |

## Log

L1 (usuario, verbatim): «mergeada, continúa con #16»
L2 (evidencia, slice): 725 authored changed lines in 4 commits on `issue/16-separator` since `origin/main`, lock files excluded. Past the ~400-line slice: the commits are split by surface (component and artboard, checker and chain wiring, contract fixtures and type test, docs) so each one reads alone; delivery shape is chosen when publishing.

L3 (evidencia, checks): `npm run check` exit 0 (`all available checks passed`), tokens 77, artboard 68 (18 eyebrows 01..18), separator 45, separator fixtures 25/0, separator type 3/0, `check_chain_test.sh` OK, `check_artboard_test.sh` OK, `verify_tokens_test.sh` 8/0.

L4 (evidencia, dependencia): `@radix-ui/react-separator` was not in `package.json`; `npm install --save @radix-ui/react-separator` added it. `registry/ui/separator.tsx` is the only consumer; the lock file is the only other change.

L5 (capturas pendientes): S7 asks for screenshots of the three cases and the ARIA attributes of the semantic sample. They need a browser over `design/system.html`; still pending from the human, like #8-#15.
L6 (decisión humana): `assess` on `3b76b89..c9c8993` returned `reviewDue: true` (`risk: medium`, `nativeRisk: high`, signals `process_boundary` on `scripts/check.sh`, `shell_source` on `.github/workflows/verify-tokens.yml`, `executable_mode` on `scripts/check_separator_test.sh`). The human chose `leave-unreviewed`; no lineage was opened and no review was started. The PR stays as published for a manual merge.
