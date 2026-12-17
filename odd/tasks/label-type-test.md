# TYPES-LABEL — Migrar el type test de Label a Vitest

Versión: v0.1 · Milestone M1 · Depende de: TOOLING-03 (infraestructura de Vitest).

## Specs

S1. Migrar el script antiguo de tipo de Label a `registry/ui/label.test-d.ts`, con los mismos casos expresados con `expectTypeOf` y `@ts-expect-error`: compila «una etiqueta que nombra su control.» y no compila «una etiqueta sin htmlFor». «El caso negativo debe seguir siendo el prop obligatorio `htmlFor` faltante, como en el script original.»

S2. «`registry/ui/label.test-d.ts` contiene los casos positivos y negativos listados; `npm test` sale 0 y typechequea el archivo.»

S3. «Cada caso negativo usa `@ts-expect-error`; al quitar uno, `npm test` (o `npx tsc --noEmit`) falla, y al restaurarlo vuelve a salir 0.»

S4. El script antiguo de tipo de Label no existe y no quedan referencias en `scripts/check.sh`, `.github/workflows/verify-tokens.yml` ni `scripts/check_chain_test.sh`; `sh scripts/check_chain_test.sh` sale 0.

S5. «`npm run check` sale 0.»

S6. Exclusiones: «No se cambia el tipo ni el contrato de `Label`; no se agregan casos nuevos; no se toca `scripts/check_label.py` ni su fixture; no se modifica el artboard ni la documentación de usuario.»

S7. Documentación: «Ninguna de usuario; retirar referencias internas al script eliminado si aparecen.»

## Tasks

- T1 [S1-S7] Crear rama, traza, documento de feature y lista visible de tareas. — commit: —
- T2 [S1-S2] Agregar `registry/ui/label.test-d.ts` con los dos casos migrados. — commit: —
- T3 [S4, S7] Eliminar el script antiguo y retirar sus referencias internas. — commit: —
- T4 [S1-S5] Verificar tests, control negativo, grep, Biome, cadena y check completo. — commit: —
- T5 [S2-S5] Commit, push, PR, CI y revisión nativa. — commit: —

## Log

L1. «implmenta #123»
L2. Evidencia de verificación (S1-S5): `npm test -- --reporter=verbose` exit 0 (10 archivos, 37 tests, `Type Errors no errors`), con `registry/ui/label.test-d.ts:6` y `:11` en verde y los casos `a label that names its control compiles` / `a label with no htmlFor is a compile error`. Control negativo: quitar `@ts-expect-error htmlFor is required` da `npx tsc --noEmit` exit 1, `registry/ui/label.test-d.ts(12,24): error TS2769: No overload matches this call.` y `Property 'htmlFor' is missing in type '{}' but required in type '{ htmlFor: string; row?: boolean; required?: boolean; requiredText?: string; }'.`; restaurar deja el SHA256 `dc459d89580dfc29167b23f3f70dbeb28402a7c54d256c513ebf3074d294160d` idéntico y `npm test` exit 0. `npx tsc --noEmit` 0; `npx biome lint --error-on-warnings .` «Checked 32 files in 3s. No fixes applied.»; el grep del nombre del script antiguo queda vacío; `git diff --check` limpio; `sh scripts/check_chain_test.sh && npm run check` exit 0 (job-7, 1m 50s) con «all available checks passed». La revisión independiente de Risk item 3 queda pendiente.
