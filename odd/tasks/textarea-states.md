# V01-08 · Textarea con altura mínima, redimensión vertical y el mismo contrato de borde

Issue #8 del backlog (milestone v0.1, M1). Depende de V01-01, V01-02, V01-04 y V01-06, todas mergeadas.

## Specs

S1. "`registry/ui/textarea.tsx` con la misma capa de borde, foco y estado inválido que `input`, altura mínima de tres líneas, `resize-y` permitido y `resize-x` bloqueado, y `--text-base`. Sección `#textarea` en el artboard."

S2. Exclusiones: "No hay autosize por JavaScript ni contador de caracteres. No se reimplementa `input`."

S3. "El artboard muestra reposo, foco, inválido y deshabilitado, y el texto largo hace scroll interno sin romper el contenedor."

S4. "La redimensión sólo ocurre en vertical."

S5. "El borde y el anillo de foco usan los mismos tokens que `input`, comprobado por inspección del archivo y por el verificador."

S6. "`npm run check` sale 0."

S7. Evidencia esperada: "Capturas de los cuatro estados, la regla de `resize` y la salida de `npm run check`."

S8. Documentación: "Fila de `textarea` en las reglas de componente de `design/system.md`."

S9. Validación: "`python3 scripts/verify_tokens.py` → exit 0. `npm run check` → exit 0."

## Tasks

| ID | Spec | Route | Commit |
| --- | --- | --- | --- |
| T1 | S1-S9 | inline: documento de feature, traza del gate y rama `issue/8-textarea` | `adc66af` |
| T2 | S1, S2, S4 | inline: `registry/ui/textarea.tsx` | `dfa3eb8` |
| T3 | S1, S3, S4 | inline: sección `#textarea` y `.textarea` en `design/system.html` | `dfa3eb8` |
| T4 | S1, S5 | inline: `scripts/field_contract.py` compartido, `check_textarea.py` y su fixture | `8349dda` |
| T5 | S5, S8 | inline: fila en `design/system.md`, `docs/textarea.md` | `e0f818b` |
| T6 | S6, S9 | inline: `check.sh`, workflow y prueba de cadena | `e0f818b` |
| T7 | S1-S9 | verificación independiente y PR que cierra el issue | `TBD` |

## Log

L1. Pedido humano, literal: "mergeada, continúa" (después del merge de #89, el PR que cerró #7).

L2. Alcance leído del issue #8 por `gh api` (gate-key `V01-08`): mismo contrato de borde que `input`, altura mínima de tres líneas, `resize-y` sí y `resize-x` no, `--text-base`, sección `#textarea` con cuatro estados y scroll interno del texto largo. Excluye autosize por JavaScript y contador de caracteres.

L3. Dependencias del issue: V01-01, V01-02, V01-04 y **V01-06** (el input). #7 no está en la lista, y el merge de #89 dejó `main` en `71bfbef`, así que esta rama arranca con `.label` ya dentro y sin conflicto sobre `design/system.html`.

L4. Decisión: **el piso de tres líneas se calcula, no se copia**. `--text-base` es 1rem y `--leading-normal` es 1.4 → 22.4 px por línea; tres líneas son 67.2 px de contenido, más `py-2` (16 px de relleno vertical) y 2 px de borde dan 85.2 px. El componente pide `min-h-22` (88 px) y el artboard `min-height:5.5rem`, ambos por encima del mínimo derivado. El chequeo recalcula ese mínimo en vez de confiar en el número escrito, así que cambiar la tipografía mueve el piso con ella.

L5. Decisión: **las reglas comunes de campo se extraen a `scripts/field_contract.py`**, compartido por `check_input.py` y `check_textarea.py`, con los tokens y las prohibiciones de la capa de borde en un solo lugar. Es la lección de #7 aplicada antes de repetirla: dos chequeos gemelos no pueden responder la misma pregunta de dos maneras. La extracción no puede mover el contrato del input: sus 37 comprobaciones y sus 14 casos lo prueban.

L6. Decisión: **`field-sizing-content` entra en las prohibiciones del textarea**. El issue excluye el autosize por JavaScript, y el autosize por CSS es la misma cosa con otro autor: un campo que crece solo deja de tener piso y deja de tener scroll interno, que es justo lo que S3 pide.

L7. Decisión: **el texto largo se prueba con `overflow` visible en la regla y con una muestra de contenido largo**, no con una captura. El scroll interno de un `textarea` es comportamiento del navegador cuando el contenido excede la altura; lo que el chequeo puede exigir es que nadie lo apague con `overflow:hidden` ni con una altura fija.

L8. Decisión: **se renumera el artboard una sola vez**: `#textarea` entra como «06 · Campos», `#label` pasa a «07 · Campos», `#componentes` a «08 · Componentes», editorial a «09» y tema oscuro a «10». Las dos últimas secciones ya venían numeradas 06 y 07, duplicando a campos y componentes; se corrige en el mismo movimiento porque el archivo se está tocando igual.

L9. Frontera de rebanada: **875 líneas autoradas en 4 commits** sobre `issue/8-textarea`, por encima del slice de ~400. El commit `dfa3eb8` es el corte entre la forma escrito y su contrato (`8349dda`), y la documentación y el wiring van en `e0f818b`. La entrega es un PR, porque el issue es una unidad atómica del backlog: partirlo en dos PR dejaría el primero sin el chequeo que lo sostiene.

L10. Hallazgo al escribir el chequeo: `artboard_css.rules()` leía las líneas de un comentario CSS como parte del selector siguiente, así que `/* ... */` encima de `.textarea{` producía un selector que empezaba con la prosa. Se corrige en el parser compartido, no en el artboard: un comentario en una hoja de estilos es prosa y no puede cambiar a quién responde una regla. Los 14 casos de `input` y los 15 de `label` siguen verdes, y la salida de `check_input.py` quedó idéntica a la de antes de la extracción.

L11. `check_textarea.py` recalcula el piso en cada corrida: `3 x 16 x 1.4 = 67.2`, techo 68, más 16 de relleno y 2 de borde, **86 px** medidos en la salida frente a los 85.2 px del comentario. La diferencia de 0.8 px es el redondeo hacia arriba de 67.2; el documento lo dice para que no parezca una discrepancia.
