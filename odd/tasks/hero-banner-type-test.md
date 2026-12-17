# HeroBanner type test to Vitest (#122)

Source: issue #122 · branch `issue/122-hero-banner-type-test` · Milestone M1 · depends on TOOLING-03 (Vitest infrastructure).

## Specs

S1. Scope: Migrar el script shell de tipo de HeroBanner a `registry/blocks/hero-banner/hero-banner.test-d.ts`, con los mismos casos expresados con `expectTypeOf` y `@ts-expect-error`:

Compilan:
- un hero con imagen y descripción.
- un hero sin imagen sobre superficie plana.

No compilan:
- un hero sin cta.
- un hero sin title.

Eliminar el script shell de tipo de HeroBanner y quitar su paso y su rama de omisión de `scripts/check.sh`, de `.github/workflows/verify-tokens.yml` y de las aserciones de `scripts/check_chain_test.sh`.

S2. Exclusiones: No se cambia el tipo ni el contrato de `HeroBanner`; no se agregan casos nuevos; no se toca `scripts/check_hero_banner.py` ni su fixture; no se modifica el artboard ni la documentación de usuario.

S3. Aceptación observable 1: `registry/blocks/hero-banner/hero-banner.test-d.ts` contiene los casos positivos y negativos listados; `npm test` sale 0 y typechequea el archivo.

S4. Aceptación observable 2: Cada caso negativo usa `@ts-expect-error`; al quitar uno, `npm test` (o `npx tsc --noEmit`) falla, y al restaurarlo vuelve a salir 0.

S5. Aceptación observable 3: El script shell de tipo de HeroBanner no existe y no quedan referencias en `scripts/check.sh`, `.github/workflows/verify-tokens.yml` ni `scripts/check_chain_test.sh`; `sh scripts/check_chain_test.sh` sale 0.

S6. Aceptación observable 4: `npm run check` sale 0.

S7. Evidencia esperada: Salida de `npm test` y de `npm run check`, `git grep` sobre el nombre del script eliminado vacío, y la corrida que muestra el fallo al quitar un `@ts-expect-error`.

Documentación: Ninguna de usuario; retirar referencias internas al script eliminado si aparecen.

Validación: `npm test` → exit 0; `sh scripts/check_chain_test.sh` → exit 0; `npm run check` → exit 0.

## Tasks

T1 (S1-S7) Branch, trace, feature document and todo list — inline — commit `—`
T2 (S1, S3, S4) Add `registry/blocks/hero-banner/hero-banner.test-d.ts` — inline — commit `—`
T3 (S5, S7) Remove old shell type script and references — inline — commit `—`
T4 (S3-S7) Verify type tests, negative controls, grep, biome, chain and full check — inline — commit `—`
T5 (S3-S7) Commit, push, PR, native review and merge — inline — commit `—`

## Log

L1: contnúa con #122

L2 (evidencia): `npm test -- --reporter=verbose` exit 0 (10 files, 39 tests, Type Errors no errors, incluidos los 4 casos de HeroBanner); control negativo quitando `// @ts-expect-error cta is required` → exit 1 (`TypeCheckError: No overload matches this call.` en `hero-banner.test-d.ts:27`), restaurado → exit 0 con sha256 idéntico; `npx tsc --noEmit` exit 0; `npx biome lint --error-on-warnings .` 32 archivos sin correcciones; `git grep` sobre el nombre del script eliminado vacío; `git diff --check` limpio; `sh scripts/check_chain_test.sh && npm run check` exit 0 (job-5, 2m 47s; `OK check chain`, `all available checks passed`).
