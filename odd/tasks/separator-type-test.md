# Separator type test migration

Issue #125 · TYPES-SEPARATOR · branch `issue/125-separator-type-test`

## Specs

S1. Migrar el type test de Separator del script de tipo del shell a `registry/ui/separator.test-d.ts`, con los mismos casos expresados con `expectTypeOf` y `@ts-expect-error`. Compilan: «un separador por defecto sin props.» «las dos orientaciones y la variante semántica.» No compila: «una orientación que no existe.»

S2. `registry/ui/separator.test-d.ts` contiene los casos positivos y negativos listados; `npm test` sale 0 y typechequea el archivo.

S3. Cada caso negativo usa `@ts-expect-error`; al quitar uno, `npm test` (o `npx tsc --noEmit`) falla, y al restaurarlo vuelve a salir 0.

S4. El script antiguo no existe y no quedan referencias en `scripts/check.sh`, `.github/workflows/verify-tokens.yml` ni `scripts/check_chain_test.sh`; `sh scripts/check_chain_test.sh` sale 0.

S5. `npm run check` sale 0.

S6. «No se cambia el tipo ni el contrato de `Separator`; no se agregan casos nuevos; no se toca `scripts/check_separator.py` ni su fixture; no se modifica el artboard ni la documentación de usuario.»

S7. Evidencia: salida de `npm test` y de `npm run check`, `git grep` del nombre del script antiguo vacío, y la corrida que muestra el fallo al quitar un `@ts-expect-error`. Documentación: ninguna de usuario; retirar referencias internas al script eliminado si aparecen.

## Tasks

- T1 · S1-S7 · route: inline · branch, trace, feature document and todo list — commit —
- T2 · S1-S2 · route: inline · add `registry/ui/separator.test-d.ts` — commit —
- T3 · S4 · route: inline · remove the old shell type script and references — commit —
- T4 · S2-S7 · route: inline · verify type tests, negative control, grep, biome, chain and full check — commit —
- T5 · S4-S7 · route: inline · commit, push, PR, CI and native review — commit —

## Log

L1. Usuario: «implmenta #125».
L2. Evidencia de verificación (S1-S7): `npm test -- --reporter=dot` exit 0 (14 archivos, 50 tests, `Type Errors no errors`); `npx tsc --noEmit` 0; control negativo: quitar `@ts-expect-error` da `npx tsc --noEmit` exit 1 con `registry/ui/separator.test-d.ts(19,30): error TS2769: No overload matches this call.` y `Type '"diagonal"' is not assignable to type 'Orientation | undefined'.`; restaurar deja el SHA256 `f30277f550e740f3038f9f329f26ed9a77ce4c1b2708c6306da33248e1ab71e6` idéntico. `npx biome lint --error-on-warnings .` «Checked 36 files in 1584ms. No fixes applied.»; `git grep` del nombre del script antiguo vacío; `git diff --check` limpio; `sh scripts/check_chain_test.sh && npm run check` exit 0 (job-12, 43s) con «all available checks passed». La verificación independiente de Risk item 3 queda pendiente.
