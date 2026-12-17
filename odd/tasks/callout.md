# Callout (V01-21)

Issue #21 · rama `issue/21-callout` · spec canónica en el cuerpo del issue.

## Specs

- S1 (alcance): `registry/blocks/callout/` con filete izquierdo de color, superficie clara, titular y cuerpo, y cuatro variantes alineadas con `alert`: informativa (`--info`), exitosa (`--success-surface-foreground`), advertencia (`--warning-foreground`) y destacada (`--highlight-strong` con tinta). Variante con CTA opcional. Sección `#callout` en el artboard.
- S2 (exclusiones): «No duplica `alert` en comportamiento: el callout es contenido de página, no un mensaje efímero, y no lleva `role` de alerta. No hay callout descartable.»
- S3 (aceptación 1): «El artboard muestra las cuatro variantes con y sin CTA, en claro y oscuro.»
- S4 (aceptación 2): «Cada variante usa la misma pareja de tokens que su `alert` equivalente y el verificador comprueba las parejas.»
- S5 (aceptación 3): «El filete mide 4 px y no reemplaza al borde de la superficie.»
- S6 (aceptación 4): «`npm run check` sale 0.»
- S7 (evidencia esperada): «Matriz de variantes por tema, ratios por pareja y salida de `npm run check`.»
- S8 (documentación): «`docs/blocks/callout.md` con la diferencia de uso frente a `alert`.»
- S9 (validación): «`python3 scripts/verify_tokens.py` → exit 0. `npm run check` → exit 0.»

## Tasks

| ID | Tarea | Specs | Ruta | Commit |
| --- | --- | --- | --- | --- |
| T1 | Branch, trace, task file | — | inline | 37d8ca9 |
| T2 | `registry/blocks/callout/callout.tsx` | S1–S5 | worker | 37d8ca9 |
| T3 | Artboard `#callout`, CSS, eyebrows | S3, S5 | worker | 6126670 |
| T4 | `scripts/check_callout.py`, fixtures, tipo, cadena, workflow | S1, S3–S6, S9 | worker | bbe122e |
| T5 | `design/system.md` y `docs/blocks/callout.md` | S8 | worker | 37d8ca9 |
| T6 | Verificación, slice, PR, CI, revisión | S6, S7, S9 | inline | bbe122e |

## Log

L1 (pedido): «mergeada, continúa con #21».

L2 (evidencia): worker en rama `issue/21-callout`; `npm run check` exit 0 (tokens 77, artboard 93, callout 176, fixtures 30/0, tipo 7/0, cadena OK). RED observado antes de la implementación en `check_callout.py` (exit 1) y el antiguo script de tipo del shell (exit 1).

L3 (límite de slice): 986 líneas autoradas en 3 commits (`37d8ca9`, `6126670`, `bbe122e`), por encima del slice de ~400. Registrado para elegir la forma de entrega al publicar.

L4 (decisión humana): ante `reviewDue: true` del `assess` sobre `43ed312e62fadac43b1dcbc1883644327f6d0451`, el humano eligió dejar el PR #113 sin revisión nativa. No se abrió linaje ni se invocó `gentle_review_run`. Queda pendiente la evidencia humana de S7 (matriz de variantes por tema, ratios por pareja y salida de `npm run check` como capturas).
