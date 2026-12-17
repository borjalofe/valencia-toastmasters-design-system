# TOOLING-01 · Renombrar el job de verificación a Check Tokens y ejecutarlo sólo en pull_request

Issue #114 (milestone M1). No depende de ninguna issue.

## Specs

S1. Alcance: "En `.github/workflows/verify-tokens.yml`, cambiar el nombre visible del job `tokens` de `Design system checks` a `Check Tokens` y dejar el disparador sólo en `pull_request`, quitando `push` del bloque `on:`."

S2. Alcance: "Se conservan sin cambios el nombre del workflow (`Verify design system`), el archivo `verify-tokens.yml`, el id del job (`tokens`), `permissions: contents: read`, la concurrencia `tokens-${{ github.ref }}` y la lista completa de pasos con sus comandos."

S3. Alcance: "Actualizar `scripts/check_chain_test.sh` para que sus comprobaciones estáticas del workflow exijan el nombre `Check Tokens` en el job `tokens` y la ausencia de `push:` en `on:`, además de las aserciones que ya tiene."

S4. Exclusiones: "No se agregan filtros `paths:` ni otros eventos. No se cambian pasos, comandos, versiones de acciones ni `scripts/check.sh`. No se toca el pre-commit ni Biome."

S5. Aceptación observable 1: "`.github/workflows/verify-tokens.yml` declara `name: Check Tokens` en el job `tokens`, tiene `pull_request:` en `on:` y no contiene `push:`."

S6. Aceptación observable 2: "En el PR de este issue el run disparado tiene `event: pull_request`; no aparece ningún run con `event: push` para el mismo commit."

S7. Aceptación observable 3: "`sh scripts/check_chain_test.sh` sale 0 e incluye las dos aserciones nuevas; si se reintroduce `push:` o vuelve el nombre anterior, el test falla."

S8. Aceptación observable 4: "`npm run check` sale 0."

S9. Evidencia esperada: "Diff del workflow y de `scripts/check_chain_test.sh`, listado de runs del PR con el evento (`gh run list`), salida de `sh scripts/check_chain_test.sh` y de `npm run check`."

S10. Documentación: "Ninguna de usuario; el cambio es de CI. Actualizar el comentario de cabecera de `scripts/check_chain_test.sh` si nombra el disparador."

S11. Validación: "`sh scripts/check_chain_test.sh` → exit 0; `npm run check` → exit 0."

## Tasks

| ID | Spec | Route | Commit |
| --- | --- | --- | --- |
| T1 | S1-S11 | inline: documento de feature, traza del gate y rama `issue/114-check-tokens-job` | pendiente |
| T2 | S3, S7 | inline: aserciones nuevas en `scripts/check_chain_test.sh` (RED) | pendiente |
| T3 | S1, S2, S5 | inline: workflow con `Check Tokens` y sólo `pull_request` (GREEN) | pendiente |
| T4 | S5-S9, S11 | verificación independiente y PR que cierra el issue | pendiente |

## Log

L1. Pedido humano, literal: "sigue con #114".
