# Vitest type tests baseline

GitHub issue #116 (TOOLING-03) · branch `issue/116-vitest-type-tests`.

## Specs

Canonical specification: GitHub issue #116 body. Acceptance quoted verbatim:

- S1: "`package.json` declara `vitest` en devDependencies y el script `test`."
- S2: "`npm test` sale 0 en el estado final sin tests versionados; con un `registry/smoke.test-d.ts` temporal que contiene `expectTypeOf` y un `@ts-expect-error` sobre un error real, sale 0; si ese `@ts-expect-error` no corresponde a ningún error, sale distinto de 0. El archivo temporal se borra antes del commit."
- S3: "`scripts/check.sh` ejecuta `npm test` después de `tsc --noEmit` (o muestra la omisión si no hay dependencias locales) y `sh scripts/check_chain_test.sh` sale 0."
- S4: "`.github/workflows/verify-tokens.yml` incluye `npm test` después de `npx tsc --noEmit`."
- S5: "`npm run check` sale 0."

Scope constraints from the issue: `vitest` is typecheck-only (no jsdom or Testing Library); `vitest.config.ts` enables `test.typecheck`, includes `**/*.test-d.ts` outside `node_modules`, and sets `passWithNoTests: true`; no existing `scripts/*_type_test.sh` is migrated or removed.

## Tasks

| Task | Specs | Route | Commit |
| --- | --- | --- | --- |
| T1 branch, trace and feature document | S1-S5 | inline | 093aa9e |
| T2 pin the new check step and workflow ordering in check_chain_test.sh (RED) | S3-S4 | inline | 093aa9e |
| T3 install vitest, add vitest.config.ts and the test script | S1-S2 | inline | 093aa9e |
| T4 integrate types vitest in check.sh and the workflow (GREEN) | S3-S4 | inline | 093aa9e |
| T5 temporary smoke file proof and full verification | S2, S5 | inline | 093aa9e |
| T6 commits, PR closing #116, CI and native review | S1-S5 | inline | pending |

## Log

- L1 (2026-12-17): User asked to return to `main`, update the branch and continue with #116. Issue #116 body (TOOLING-03) is the specification; PR #131 for #115 was merged as `2b26b01`.
- L2 (2026-12-17): Installed Vitest 5.1.2 as a devDependency and added `vitest.config.ts` with typecheck enabled, `**/*.test-d.ts` outside `node_modules`, and `passWithNoTests: true`. `npm test` exits 0 without versioned tests. A temporary `registry/smoke.test-d.ts` with `expectTypeOf` and a real `@ts-expect-error` exited 0; with an unused directive it exited 1 (removed before commit). `scripts/check.sh` runs `types vitest` after `types`, the workflow runs `Run Vitest type tests` after `npx tsc --noEmit`, `sh scripts/check_chain_test.sh` exits 0, `npm run check` exits 0, and `npx biome lint --error-on-warnings .` reports 26 files with no fixes.
- L3 (2026-12-17): CI run 50033240249 failed at `Test the check chain`: the new assertion required exact `== types ==` headers, but that CI step runs before Node and `npm ci`, so `check.sh` prints the `skipped` headers. `check_chain_test.sh` now matches the header prefix so both the local run and the skipped CI run pass.
