# Card type test to Vitest

Issue #121 · rama `issue/121-card-type-test` · spec canónica en el cuerpo del issue #121.

## Specs

S1 (alcance): migrar el type test del shell de Card a `registry/ui/card.test-d.ts` con los mismos casos expresados con `expectTypeOf` y `@ts-expect-error`.
S2 (compilan): «una tarjeta simple con las seis partes» y «una tarjeta navy».
S3 (no compilan): «una variante que no existe».
S4 (retiro): eliminar el antiguo script de tipo del shell y quitar su paso y su rama de omisión de `scripts/check.sh`, de `.github/workflows/verify-tokens.yml` y de las aserciones de `scripts/check_chain_test.sh`; retirar las referencias internas al script eliminado si aparecen.
S5 (exclusiones): «No se cambia el tipo ni el contrato de `Card`; no se agregan casos nuevos; no se toca `scripts/check_card.py` ni su fixture; no se modifica el artboard ni la documentación de usuario».
S6 (aceptación): `npm test` sale 0 y typechequea `registry/ui/card.test-d.ts`; quitar un `@ts-expect-error` hace fallar y restaurarlo vuelve a 0; el script viejo no existe y `git grep` queda vacío; `sh scripts/check_chain_test.sh` sale 0; `npm run check` sale 0.

## Tasks

T1 branch, trace, feature document and todo · S1-S6 · inline · no commit
T2 add `registry/ui/card.test-d.ts` · S1-S3 · inline · this commit
T3 remove the old shell type script and its references · S4-S5 · inline · this commit
T4 verification: tests, negative control, tsc, Biome, grep, check chain, full check · S6 · inline · this commit
T5 commit, push, PR, native review and merge · S1-S6 · inline · pending

## Log

L1 (usuario, verbatim): "contnúa con #121"

L2 (evidencia, restricción de evidencia): the deleted script's literal name stays out of this feature document so `git grep <deleted script name>` can be empty at the end of the task; it is described as the old shell type script.

L3 (evidencia observada): `npm test -- --reporter=verbose` exit 0, 10 test files / 38 tests, `Type Errors no errors`; control negativo quitando `// @ts-expect-error ghost is not a card variant` → exit 1 con `Type '"ghost"' is not assignable to type '"default" | "navy" | undefined'`, restaurado → exit 0; `npx tsc --noEmit` exit 0; `npx biome lint --error-on-warnings .` «Checked 31 files in 2s. No fixes applied.»; búsqueda del nombre literal del script eliminado sin coincidencias; `sh scripts/check_chain_test.sh && npm run check` exit 0 tras 1m 22s con `all available checks passed`; `git diff --check` limpio.
