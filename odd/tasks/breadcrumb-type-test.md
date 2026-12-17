# Breadcrumb type test migration to Vitest (TYPES-BREADCRUMB)

Issue #119, Milestone M1, depends on TOOLING-03 (#116). The Breadcrumb type test moves from the old shell type script to `registry/ui/breadcrumb.test-d.ts` without changing the component contract.

## Specs

S1. **Alcance**: migrate the old shell type test for Breadcrumb to `registry/ui/breadcrumb.test-d.ts`, with the same cases expressed with `expectTypeOf` and `@ts-expect-error`.

S2. **Casos positivos**: a full trail compiles; the collapsed ellipsis inside the trail compiles.

S3. **Caso negativo**: an href on the current page does not compile. Each negative case uses `@ts-expect-error`; removing one makes `npm test` (or `npx tsc --noEmit`) fail, and restoring it returns 0.

S4. **Retiro**: remove the old shell type script and its step and skip branch from `scripts/check.sh`, from `.github/workflows/verify-tokens.yml`, and from the assertions in `scripts/check_chain_test.sh`. `git grep <deleted script name>` is empty; `sh scripts/check_chain_test.sh` exits 0; `npm run check` exits 0.

S5. **Exclusiones**: do not change the Breadcrumb type or contract; add no new cases; do not touch `scripts/check_breadcrumb.py` or its fixture; do not modify the artboard or user documentation.

## Tasks

| ID | Task | Spec | Route | Commit |
| --- | --- | --- | --- | --- |
| T1 | Branch, trace, feature document and todo list | S1 | inline | este commit |
| T2 | Add `registry/ui/breadcrumb.test-d.ts` with the positive and negative cases | S1, S2, S3 | inline | este commit |
| T3 | Remove the old shell type script and its references from check chain, workflow and documentation | S4, S5 | inline | este commit |
| T4 | Run `npm test`, negative control, `npx tsc --noEmit`, Biome, `sh scripts/check_chain_test.sh`, `git grep` and `npm run check` | S3, S4 | inline | este commit |
| T5 | Commit, push, open PR and merge | S1-S5 | inline | pending |

## Log

L1 (usuario, verbatim): «vuelve a `main`, actualiza la rama y sigue con #119»

L2 (evidencia, restricción de evidencia): the deleted script's literal name stays out of this feature document so `git grep <deleted script name>` can be empty at the end of the task; it is described as the old shell type script.

L3 (evidencia, verificación): `npm test -- --reporter=verbose` exit 0 (4 files, 12 tests, Type Errors no errors, including `registry/ui/breadcrumb.test-d.ts`); removing the `@ts-expect-error` from the current-page href case exits 1 with `TypeCheckError` mentioning `href`, and restoring it returns 0; `npx tsc --noEmit` exit 0; `npx biome lint --error-on-warnings .` checked 29 files with no fixes; `git grep` for the deleted script name is empty; `sh scripts/check_chain_test.sh` exit 0; `npm run check` exit 0 (all available checks passed).
