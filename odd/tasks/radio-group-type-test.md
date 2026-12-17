# RadioGroup type test migration

Issue #124 · TYPES-RADIO-GROUP · branch `issue/124-radio-group-type-test`

## Specs

S1. Migrar el type test de RadioGroup del script de tipo del shell a `registry/ui/radio-group.test-d.ts`, con los mismos casos expresados con `expectTypeOf` y `@ts-expect-error`. Compilan: «un grupo nombrado con aria-labelledby.» y «un grupo nombrado con aria-label.» No compila: «un grupo sin nombre.»

S2. `registry/ui/radio-group.test-d.ts` contiene los casos positivos y negativos listados; `npm test` sale 0 y typechequea el archivo.

S3. Cada caso negativo usa `@ts-expect-error`; al quitar uno, `npm test` (o `npx tsc --noEmit`) falla, y al restaurarlo vuelve a salir 0.

S4. El script antiguo no existe y no quedan referencias en `scripts/check.sh`, `.github/workflows/verify-tokens.yml` ni `scripts/check_chain_test.sh`; `sh scripts/check_chain_test.sh` sale 0.

S5. `npm run check` sale 0.

S6. «No se cambia el tipo ni el contrato de `RadioGroup`; no se agregan casos nuevos; no se toca `scripts/check_radio_group.py` ni su fixture; no se modifica el artboard ni la documentación de usuario.»

S7. Evidencia: salida de `npm test` y de `npm run check`, `git grep` del nombre del script antiguo vacío, y la corrida que muestra el fallo al quitar un `@ts-expect-error`. Documentación: ninguna de usuario; retirar referencias internas al script eliminado si aparecen.

## Tasks

- T1 · S1-S7 · route: inline · branch, trace, feature document and todo list — commit —
- T2 · S1-S2 · route: inline · add `registry/ui/radio-group.test-d.ts` — commit —
- T3 · S4 · route: inline · remove the old shell type script and references — commit —
- T4 · S2-S7 · route: inline · verify type tests, negative control, grep, biome, chain and full check — commit —
- T5 · S4-S7 · route: inline · commit, push, PR, CI and native review — commit —

## Log

L1. Usuario: «implmenta #124».
L2. Evidencia de verificación (S1-S7): `npm test -- --reporter=verbose` exit 0 (10 archivos, 38 tests, `Type Errors no errors`), con `registry/ui/radio-group.test-d.ts:6` (`aria-labelledby`), `:16` (`aria-label`) y `:25` (sin nombre) en verde; `npm test -- --reporter=dot` 10 archivos, 38 tests, sin errores. Control negativo: quitar `@ts-expect-error` da `npx tsc --noEmit` exit 1, `registry/ui/radio-group.test-d.ts(26,29): error TS2769: No overload matches this call.` y `Argument of type '{}' is not assignable to parameter of type '(Attributes & RadioGroupProps) | null | undefined'.`; restaurar deja el SHA256 `26d362b2f1614faaf62ad6e8f44152eb28d76352496f20dc35d55d5f23fe73f9` idéntico y `npm test` exit 0. `npx tsc --noEmit` 0; `npx biome lint --error-on-warnings .` «Checked 32 files in 3s. No fixes applied.»; el grep del nombre del script antiguo queda vacío; `git diff --check` limpio; `sh scripts/check_chain_test.sh && npm run check` exit 0 (job-9, 2m 39s) con «all available checks passed». La revisión independiente de Risk item 3 queda pendiente.
