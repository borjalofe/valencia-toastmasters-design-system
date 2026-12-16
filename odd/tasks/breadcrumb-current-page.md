# Breadcrumb with announced current page and three link states (V01-17)

Issue #17, Milestone M1, `registry/ui/breadcrumb.tsx` with `lucide-react`, section `#breadcrumb` in `design/system.html`.

## Specs

S1. **Alcance** verbatim: «`registry/ui/breadcrumb.tsx` con `BreadcrumbList`, `BreadcrumbItem`, `BreadcrumbLink`, `BreadcrumbPage` y `BreadcrumbSeparator`; separador con icono de `lucide-react`, último ítem con `aria-current="page"` y sin enlace, y los tres estados de enlace del sistema (`--link`, `--link-visited`, `--link-hover`). Sección `#breadcrumb` en el artboard, con la miga de una página interior y su versión colapsada en móvil.»

S2. **Exclusiones** verbatim: «No se calcula la ruta automáticamente: el componente recibe los ítems. No se agrega menú de "migas ocultas".»

S3. **Aceptación 1** verbatim: «El artboard muestra la miga completa, la versión de dos niveles y la colapsada en ancho móvil.»

S4. **Aceptación 2** verbatim: «El último ítem no es un enlace y lleva `aria-current="page"`.»

S5. **Aceptación 3** verbatim: «Los enlaces visitados usan `--link-visited` (6.16:1 sobre blanco) y el verificador comprueba la pareja.»

S6. **Aceptación 4** verbatim: «El separador es decorativo y no se anuncia.»

S7. **Aceptación 5** verbatim: «`npm run check` sale 0.»

S8. **Evidencia esperada** verbatim: «Capturas de los tres casos, el atributo `aria-current` en el marcado y los ratios de los tres estados de enlace.»

S9. **Documentación** verbatim: «Fila de `breadcrumb` en las reglas de componente y la nota de que `--link-visited` es una generalización declarada del único `:visited` del sitio de referencia.»

S10. **Validación** verbatim: «`python3 scripts/verify_tokens.py` → exit 0. `npm run check` → exit 0.»

## Tasks

| ID | Task | Spec | Route | Commit |
| --- | --- | --- | --- | --- |
| T1 | Branch, trace, task file and `lucide-react` | S1 | inline | a91b1d3 |
| T2 | registry/ui/breadcrumb.tsx | S1, S2, S4, S5, S6 | inline | a91b1d3 |
| T3 | Artboard `#breadcrumb`, CSS and eyebrow order | S3, S4, S6 | inline | a91b1d3 |
| T4 | check_breadcrumb.py, fixtures, type test, chain | S4, S5, S6, S7, S10 | inline | e66f5d6 |
| T5 | design/system.md row and docs/breadcrumb.md | S5, S9 | inline | a91b1d3 |
| T6 | Verification, slice and PR | S7, S8, S10 | inline | pendiente |

## Log

L1 (usuario, verbatim): «mergeada, continúa con #17»

L2 (evidencia, dependencia): `lucide-react` was not in `package.json`; the issue asks for the separator icon from it, so `npm install --save lucide-react` added it. This also closes the mismatch noted while closing #13, where `docs/alert.md` named `lucide-react` while `alert.tsx` takes an injected `ReactNode`; the alert contract itself is unchanged and the docs note is handled separately.

L3 (evidencia, verificación): `npm run check` exit 0: tokens 77, artboard 73 (19 eyebrows 01..19), breadcrumb 67, breadcrumb fixtures 35 cases 0 failures, breadcrumb type 3 cases 0 failures, check_chain_test.sh OK, verify_tokens_test.sh 8/0.

L4 (límite de slice): the harness reported 925 authored changed lines in 2 commits on `issue/17-breadcrumb` since `origin/main` (lock files excluded), past the ~400-line slice. The slice stays as two commits and the PR carries the whole issue; the boundary is recorded here for delivery.

L5 (capturas pendientes): S8 asks for screenshots of the three trail cases, the `aria-current` attribute in the markup and the ratios of the three link states. They need a browser over `design/system.html`; still pending from the human, like #8-#16.

L6 (decisión humana): `assess` on `2421d3cfe5460b06716dda5124615b5cf67d930c..d1d2cc8` returned `reviewDue: true` (`risk: medium`, `nativeRisk: high`, signals `executable_mode` and `process_boundary` on `scripts/breadcrumb_type_test.sh`, `shell_source` on `.github/workflows/verify-tokens.yml`, 14 files, 947 changed lines). The human chose `leave-unreviewed`; no lineage was opened and no review was started. The PR stays as published for a manual merge.
