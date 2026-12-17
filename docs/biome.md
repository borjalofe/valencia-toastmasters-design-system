# Biome en el pre-commit

Biome analiza el código JavaScript, TypeScript y JSON del repositorio antes de cada commit local. No es parte de `scripts/check.sh` ni del workflow de CI: el workflow sigue con su job `Check Tokens` y sus pasos actuales, y los tokens y el artboard no se tocan desde esta configuración.

## Dependencias y alcance

`package.json` fija tres devDependencies:

- `@biomejs/biome@2.6.10`, la versión que fija `biome-quality`.
- `biome-security@1.2.1`, que requiere Biome 2.6.0 o superior.
- `biome-quality@1.2.0`, con las reglas GritQL de calidad.

`biome.json` declara el schema local y los plugins. `files.includes` limita el linter a `**/*.js`, `**/*.jsx`, `**/*.mjs`, `**/*.cjs`, `**/*.ts`, `**/*.tsx`, `**/*.json` y `**/*.jsonc`. El HTML de `design/system.html` y los CSS de tokens quedan fuera del alcance, de modo que un commit que sólo los modifica no pasa por Biome.

## Plugins y reglas

`biome.json` carga `biome-security/presets/recommended` y todas las reglas publicadas por `biome-quality`:

| Plugin | Reglas |
| --- | --- |
| `biome-security` | preset `recommended` |
| `biome-quality` | `noAbsoluteImportPath`, `noArrayFillWithReferenceType`, `noArrayReverse`, `noCodeAfterDone`, `noDuplicateLogicalOperands`, `noDuplicateModuleImports`, `noEmptyNamedBlocks`, `noEqualsInForTermination`, `noImpossibleLengthComparison`, `noLiteralCall`, `noNewStatics`, `noNonExistentOperator`, `noNonNullAssertedNullishCoalescing`, `noObjectAsDefaultParameter`, `noSameArgumentAssert`, `noUndefinedAssignment`, `noUrlInSearchParams`, `noUselessPromiseResolveReject`, `noWebpackLoaderSyntax`, `paramNames`, `preferNumberCoercion`, `preferPromiseShorthand`, `preferThenCatch`, `requireChildProcessTimeout`, `validParams` |

La lista efectiva se consulta con:

```sh
npx biome inspect plugins
```

Los plugins de `biome-quality` emiten diagnósticos de severidad `warning`; por eso el comando local y el hook usan `--error-on-warnings` para que un warning también bloquee.

## Cómo correr Biome a mano

```sh
npx biome lint --error-on-warnings .
npx biome lint --error-on-warnings registry/ui/button.tsx
npx biome explain lint/style/useImportType
```

El reporter JSON es experimental; para revisar una lista de diagnósticos se puede usar `npx biome lint --reporter=json .`.

## Hook `.githooks/pre-commit`

El hook es un script POSIX versionado con modo `100755`:

- Toma los archivos preparados con estado añadido, copiado, modificado o renombrado.
- Se queda sólo con las extensiones que configura `files.includes` y con archivos existentes.
- Si no quedan archivos analizables, termina sin error para que un commit de documentación o de assets no se bloquee.
- Ejecuta `npx biome lint --error-on-warnings --no-errors-on-unmatched` sobre esa lista y deja que Biome imprima el diagnóstico. Cualquier error o warning aborta el commit.

`package.json` agrega el script `prepare`:

```json
"prepare": "git config core.hooksPath .githooks"
```

Al ejecutar `npm ci` o `npm install`, npm corre `prepare` y activa el hook en ese clon. Para activarlo a mano:

```sh
npm run prepare
git config --get core.hooksPath
```

El valor esperado es `.githooks`. La configuración es local del clon; `git ls-files -s .githooks/pre-commit` debe mostrar el modo `100755` una vez versionado.

## Hallazgos corregidos

El inventario inicial sobre los archivos del alcance dio 5 errores y 23 warnings. Todos se corrigieron en el código sin desactivar reglas ni agregar ignores:

- `lint/style/useImportType` (16 archivos): el tipo de React se importa con `import type * as React from "react"`, coherente con `verbatimModuleSyntax`.
- `plugin` / `noObjectAsDefaultParameter` (7 avisos en `label.tsx`, `select.tsx`, `hero-banner.tsx`, `stat-block.tsx` y `site-header.tsx`): el plugin señalaba expresiones JSX entre paréntesis que contienen atributos con valor `{...}`. Se quitaron los paréntesis innecesarios en los `return`, en los callbacks de `map` y en las ramas de ternarios.
- `lint/correctness/noArrayIndexKey` (`stat-block.tsx`): la key de cada estadística usa `item.value` y `item.label` en lugar del índice.
- `lint/a11y/noSvgWithoutTitle` (`select.tsx`): el ícono decorativo del indicador lleva `aria-hidden="true"`.
- `lint/a11y/noStaticElementInteractions` (2) y `lint/a11y/useSemanticElements` (`site-header.tsx`): los listeners de teclado se registran en efectos sobre el header y el panel mediante refs, sin handler en un elemento estático, y la búsqueda usa el elemento semántico `<search>` con su `<form>` dentro. Los handlers quedaron envueltos en `React.useCallback` para satisfacer `lint/correctness/useExhaustiveDependencies`.
- El contrato de `scripts/check_site_header.py` y su test se actualizaron para verificar `<search>` en lugar de `role="search"`; la sección de artboard conserva su marcado propio y no se modificó.

## Verificación

```sh
npx biome inspect plugins
npx biome lint --error-on-warnings .
npm run check
git ls-files -s .githooks/pre-commit
git config --get core.hooksPath
```

La prueba del hook se hace preparando un archivo con una violación de plugin y comprobando que `git commit` falla con el diagnóstico de Biome; después se quita del índice y se prepara un cambio limpio para comprobar que el commit se completa.
