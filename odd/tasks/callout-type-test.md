# Callout type test migration to Vitest (TYPES-CALLOUT)

Issue #120, Milestone M1, depends on TOOLING-03 (#116). The Callout type test moves from the old shell type script to `registry/blocks/callout/callout.test-d.ts` without changing the component contract.

## Specs

S1. **Alcance**: migrate the old shell type test for Callout to `registry/blocks/callout/callout.test-d.ts`, with the same cases expressed with `expectTypeOf` and `@ts-expect-error`.

S2. **Casos positivos** (verbatim del issue): "un callout info sin CTA"; "un callout highlight con CTA".

S3. **Casos negativos** (verbatim del issue): "un callout sin variant"; "un callout sin title"; "un callout sin body"; "un callout con variant desconocida"; "un callout con CTA sin href". Cada caso negativo usa `@ts-expect-error`; al quitar uno, `npm test` (o `npx tsc --noEmit`) falla, y al restaurarlo vuelve a salir 0.

S4. **Retiro**: remove the old shell type script and its step and skip branch from `scripts/check.sh`, from `.github/workflows/verify-tokens.yml`, and from the assertions in `scripts/check_chain_test.sh`; remove internal references that name it. `git grep <deleted script name>` is empty; `sh scripts/check_chain_test.sh` exits 0; `npm run check` exits 0.

S5. **Exclusiones**: no se cambia el tipo ni el contrato de `Callout`; no se agregan casos nuevos; no se toca `scripts/check_callout.py` ni su fixture; no se modifica el artboard ni la documentación de usuario; retirar referencias internas al script eliminado si aparecen.

## Tasks

| ID | Task | Spec | Route | Commit |
| --- | --- | --- | --- | --- |
| T1 | Branch, trace, feature document and todo list | S1 | inline | este commit |
| T2 | Add `registry/blocks/callout/callout.test-d.ts` with the positive and negative cases | S1, S2, S3 | worker | este commit |
| T3 | Remove the old shell type script and its references from check chain, workflow and documentation | S4, S5 | worker | este commit |
| T4 | Run `npm test`, negative control, `npx tsc --noEmit`, Biome, `sh scripts/check_chain_test.sh`, `git grep` and `npm run check` | S3, S4 | worker | este commit |
| T5 | Commit, push, open PR and merge | S1-S5 | inline | pending |

## Log

L1 (usuario, verbatim): "contnúa con #120"

L2 (evidencia, restricción de evidencia): the deleted script's literal name stays out of this feature document so `git grep <deleted script name>` can be empty at the end of the task; it is described as the old shell type script.

L3 (evidencia): added `registry/blocks/callout/callout.test-d.ts` with the seven migrated cases (2 positive with `createElement` and `expectTypeOf(...).toMatchTypeOf<ReactElement>()`, 5 negative with `@ts-expect-error`); removed the old shell type script and its references from `scripts/check.sh`, `.github/workflows/verify-tokens.yml`, `scripts/check_chain_test.sh`, `docs/blocks/callout.md` and `odd/tasks/callout.md`. Verification: `npm test -- --reporter=verbose` passed 5 files and 19 tests (7/7 callout cases) with no type errors; negative control removing the unknown-variant `@ts-expect-error` made `npm test` exit 1 with `Type '"destructive"' is not assignable to type 'CalloutVariant'`, and restoring it returned exit 0; `npx tsc --noEmit` exit 0 with no output; `npx biome lint --error-on-warnings .` checked 30 files with no fixes; `sh scripts/check_chain_test.sh` printed `OK check chain`; `git grep` for the deleted script name was empty; `npm run check` exited 0 with `all available checks passed` (callout contract 176 checks, Vitest 19 tests).
