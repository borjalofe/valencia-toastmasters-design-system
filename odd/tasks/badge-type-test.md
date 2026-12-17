# Badge type test migration to Vitest

GitHub issue #118 (TYPES-BADGE) · branch `issue/118-badge-type-test`.

## Specs

Canonical specification: GitHub issue #118 body. Acceptance quoted verbatim:

- S1: "`registry/ui/badge.test-d.ts` contiene los casos positivos y negativos listados; `npm test` sale 0 y typechequea el archivo."
- S2: "Cada caso negativo usa `@ts-expect-error`; al quitar uno, `npm test` (o `npx tsc --noEmit`) falla, y al restaurarlo vuelve a salir 0."
- S3: el script de tipos shell de Badge ya no existe; no quedan referencias en `scripts/check.sh`, `.github/workflows/verify-tokens.yml` ni `scripts/check_chain_test.sh`; `sh scripts/check_chain_test.sh` sale 0.
- S4: "`npm run check` sale 0."

Scope constraints from the issue: keep the same cases expressed with `expectTypeOf` and `@ts-expect-error`; no contract or type changes; no new cases; do not touch `scripts/check_badge.py` or its fixture; do not change the artboard or user documentation; remove internal references to the deleted script if any appear.

## Tasks

| Task | Specs | Route | Commit |
| --- | --- | --- | --- |
| T1 branch, trace and feature document | S1-S4 | inline | este commit |
| T2 migrate the badge type test to registry/ui/badge.test-d.ts | S1-S2 | inline | este commit |
| T3 remove the shell script and its references, clean internal docs | S1-S3 | inline | este commit |
| T4 verification and evidence | S1-S4 | inline | este commit |
| T5 commits, PR closing #118, CI and native review | S1-S4 | inline | pending |

## Log

- L1 (2026-12-17): User asked to return to `main`, update the branch and continue with #118. Issue #118 body (TYPES-BADGE) is the specification.
- L2 (2026-12-17): Added `registry/ui/badge.test-d.ts` with the three cases from the deleted shell script, removed the old shell type script and its references from `scripts/check.sh`, `.github/workflows/verify-tokens.yml`, `scripts/check_chain_test.sh`, `docs/badge.md` and `odd/tasks/badge-labels.md`. Evidence: `npm test -- --reporter=verbose` → 3 files, 9 tests, no type errors, including `registry/ui/badge.test-d.ts`; removing the `@ts-expect-error` directive made `npm test` exit 1 with `Type "ghost" is not assignable to type "default" | "highlight" | "outline" | undefined`, restoring it returned exit 0; `npx tsc --noEmit` exit 0; `sh scripts/check_chain_test.sh` OK; `npx biome lint --error-on-warnings .` 28 files no fixes; grep for the deleted script name empty; `npm run check` exit 0 (`all available checks passed`).
