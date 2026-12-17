# Issue #115 — Biome con biome-security y biome-quality en un pre-commit versionado

Rama `issue/115-biome-pre-commit`; base `7412d778f0d644e74a3745dd5013ca5c56625ae4` (merge del PR #130). Issue: https://github.com/borjalofe/valencia-toastmasters-design-system/issues/115

## Specs

S1. Agregar Biome y los dos plugins GritQL propios como devDependencies: `@biomejs/biome@2.6.10` (versión que fija `biome-quality`; `biome-security` 1.2.1 pide ≥ 2.6.0), `biome-security` 1.2.1 y `biome-quality` 1.2.0.

S2. Crear `biome.json` con los plugins habilitados: `biome-security/presets/recommended` y todas las reglas publicadas por `biome-quality` (`biome-quality/<ruleKey>`). El linter analiza el código JS/TS/JSON del repositorio y los hallazgos que aparezcan en el código actual se corrigen en este PR, sin desactivar reglas.

S3. Crear el hook versionado `.githooks/pre-commit` (con permiso de ejecución) que corre `biome lint --error-on-warnings` sobre los archivos preparados que Biome pueda analizar y aborta el commit si hay hallazgos. Agregar `"prepare": "git config core.hooksPath .githooks"` en `package.json` para que `npm ci` active el hook en cada clon.

S4. Documentar en `docs/biome.md` los plugins, los hallazgos corregidos, cómo correr Biome a mano y cómo se activa el hook.

S5. No se integra Biome en el workflow de CI ni en `scripts/check.sh`; sólo corre en el hook local. No se instala Vitest ni se migran tests (otra issue). No se cambia el nombre del job ni los disparadores del workflow. No se modifican el artboard ni los tokens.

S6. `npm ci` instala las tres dependencias y deja `git config core.hooksPath` en `.githooks`.

S7. `npx biome inspect plugins` lista las reglas de `biome-security` y `biome-quality`, y `biome.json` declara `biome-security/presets/recommended` y todas las reglas de `biome-quality`.

S8. `npx biome lint --error-on-warnings .` sale 0 sobre el repositorio en el estado final del PR; los hallazgos que aparecieron están corregidos en el código, no desactivados.

S9. `.githooks/pre-commit` está versionado con modo 100755; un commit con un archivo preparado que viola una regla de seguridad o de calidad se aborta con el diagnóstico de Biome; un commit limpio se completa.

S10. `npm run check` sale 0.

S11. Evidencia esperada: salidas de `npx biome inspect plugins`, `npx biome lint --error-on-warnings .`, `git ls-files -s .githooks/pre-commit` y `git config --get core.hooksPath`, prueba del hook bloqueando y dejando pasar un commit, y el diff con los hallazgos corregidos.

S12. Documentación: `docs/biome.md` (nuevo): plugins y reglas, cómo ejecutar Biome, activación del hook con `npm ci` y qué revisa.

S13. Validación: `npx biome inspect plugins` → exit 0; `npx biome lint --error-on-warnings .` → exit 0; `npm run check` → exit 0; prueba manual del hook en ambos sentidos.

## Tasks

| ID | Specs | Ruta | Commit |
| --- | --- | --- | --- |
| T1 | S1-S13 | inline: traza del gate, rama `issue/115-biome-pre-commit` y documento de feature | `afe2204` |
| T2 | S1, S2, S7 | inline: instalar devDependencies exactas, crear `biome.json` con plugins y todas las reglas de `biome-quality`, inventariar hallazgos | `afe2204` |
| T3 | S2, S8 | inline: corregir todos los hallazgos en el código/JSON, sin desactivar reglas | `aa7aa71` |
| T4 | S3, S6, S9 | inline: `.githooks/pre-commit` 100755, script `prepare`, activar hook y probar bloqueo/paso | `afe2204` |
| T5 | S4, S12 | inline: `docs/biome.md` | `aa7aa71` |
| T6 | S5, S10, S11, S13 | verificación, commits en slices, PR que cierra #115 y CI | `afe2204`, `aa7aa71` y este commit |

## Log

L1. Pedido humano, literal: "sigue con #115".

L2. Inventario inicial de Biome antes de corregir: 25 archivos analizados, 5 errores y 23 warnings. Errores: 2 `noStaticElementInteractions` y 1 `useSemanticElements` en `site-header.tsx`, 1 `noArrayIndexKey` en `stat-block.tsx`, 1 `noSvgWithoutTitle` en `select.tsx`. Warnings: 16 `useImportType`, 7 del plugin `noObjectAsDefaultParameter` (`label.tsx`, `select.tsx`, `hero-banner.tsx`, `stat-block.tsx`, `site-header.tsx`). Decisión de alcance: `files.includes` sólo JS/JSX/MJS/CJS/TS/TSX/JSON/JSONC para dejar fuera `design/system.html` y `preset/tokens.css`, según S5.

L3. Correcciones aplicadas sin desactivar reglas: `import type * as React` en 16 archivos y fixtures de dos tests actualizados; paréntesis innecesarios alrededor de JSX eliminados en `label.tsx`, `select.tsx`, `hero-banner.tsx`, `stat-block.tsx` y `site-header.tsx`; key por `item.value`/`item.label` en `stat-block.tsx`; `aria-hidden="true"` en el SVG decorativo de `select.tsx`; listeners nativos con refs y `<search>` en `site-header.tsx`; handlers estabilizados con `React.useCallback` para `useExhaustiveDependencies`; `check_site_header.py` y su test aceptan `<search>`. Evidencia: `npx biome lint --error-on-warnings .` → exit 0, 25 archivos, 0 errores y 0 warnings; `npx tsc --noEmit` → OK; `python3 scripts/check_site_header.py` → 105 checks; `sh scripts/check_site_header_test.sh` → 39 casos, 0 fallos.

L4. Hook `.githooks/pre-commit` creado con modo 100755 y `"prepare": "git config core.hooksPath .githooks"` en `package.json`. `npm ci` reinstaló 56 paquetes, corrió `prepare` y dejó `core.hooksPath=.githooks`. Prueba de bloqueo: archivo preparado con `xs.reverse()` (plugin `noArrayReverse`) → `git commit` exit 1 con diagnóstico de Biome y HEAD sin cambios; archivo de prueba retirado del índice y borrado.

L5. Verificación final local: `npx biome inspect plugins` → exit 0, 49 reglas habilitadas; `npx biome lint --error-on-warnings .` → exit 0, 25 archivos, 0 errores y 0 warnings; `npm run check` → exit 0, `all available checks passed`; `git config --get core.hooksPath` → `.githooks`; `git ls-files -s .githooks/pre-commit` → modo `100755`. Commits `afe2204` (tooling, hook y biome.json) y `aa7aa71` (correcciones y `docs/biome.md`) pasaron el hook con el árbol limpio; el commit de este documento también corre el hook y no tiene archivos analizables por Biome.

