# V01-07 · Label asociada al control con marcador de obligatorio accesible

Issue #7 del backlog (milestone v0.1, M1). Depende de V01-01, V01-02, V01-04, todas mergeadas.

## Specs

S1. "`registry/ui/label.tsx` con `--foreground`, peso y tamaño de la escala tipográfica, asociación por `htmlFor` obligatoria, marcador de campo obligatorio visible y anunciado (no sólo color), y variante para controles en fila. Sección `#label` en el artboard."

S2. Exclusiones: "No se implementan labels flotantes ni animaciones de etiqueta. No se asocia por proximidad visual: si no hay `htmlFor` o `aria-labelledby`, el patrón es inválido."

S3. "El artboard muestra label sola, label en fila con checkbox y label con marcador de obligatorio."

S4. "El marcador de obligatorio no depende sólo del color: incluye texto o `aria-hidden` con texto alterno en el control."

S5. "Un lector de pantalla anuncia el nombre del control al enfocarlo (probado con una pasada manual y registrado en el PR)."

S6. "`npm run check` sale 0."

S7. Evidencia esperada: "Secciones del artboard, el marcado del ejemplo de obligatorio y la nota de la pasada con lector de pantalla (herramienta, versión y resultado)."

S8. Documentación: "Regla "asociación explícita de etiqueta" en `design/system.md`."

S9. Validación: "`python3 scripts/check_artboard.py` → exit 0. `npm run check` → exit 0."

## Tasks

| ID | Spec | Route | Commit |
| --- | --- | --- | --- |
| T1 | S1-S9 | inline: documento de feature, traza del gate y rama `issue/7-label` | `TBD` |
| T2 | S1, S4 | inline: `registry/ui/label.tsx` con `htmlFor` obligatorio en el tipo | `TBD` |
| T3 | S1, S2, S3 | inline: sección `#label` y unificación de `.label` en `design/system.html` | `TBD` |
| T4 | S1, S4, S6 | inline: `scripts/artboard_css.py` compartido, `check_label.py` y su fixture | `TBD` |
| T5 | S8 | inline: regla y tabla de canales en `design/system.md`, `docs/label.md` | `TBD` |
| T6 | S6, S9 | inline: `check.sh`, workflow y prueba de cadena | `TBD` |
| T7 | S1-S9 | verificación independiente, pasada con lector de pantalla y PR que cierra el issue | `TBD` |

## Log

L1. Pedido humano, literal: "mergeada, continúa".

L2. Alcance leído del issue #7 (`gh api ... /issues/7`, porque `gh issue view` falla por la deprecación de Projects clásicos): alcance, exclusiones, cuatro criterios de aceptación, evidencia, documentación y validación. Gate-key `V01-07`.

L3. Decisión: **`htmlFor` es una prop obligatoria del tipo, no una convención documentada**. La exclusión del issue dice que sin `htmlFor` o `aria-labelledby` el patrón es inválido; un chequeo sólo puede leer lo que está escrito, así que la garantía vive en el compilador: `htmlFor: string` sobre `React.ComponentProps<"label">` angosta la prop opcional a requerida y un label que no nombra nada no compila.

L4. Decisión: **el marcador usa tres canales y ninguno alcanza solo** — `*` en `--destructive` con `aria-hidden="true"`, texto `sr-only` «(obligatorio)» y `aria-required` en el control. El color no es el aviso; la palabra sí.

L5. Decisión: **`.label` reemplaza a `label.field` en el artboard**. La sección legacy de «Formularios» ya tenía una etiqueta con otro contrato (`label.field`); dos etiquetas con dos contratos en la misma página de documentación enseñan lo contrario de lo que el issue pide, igual que pasó con `.input` en L6 de V01-06. Se corrigieron las dos marcas y se borró la regla vieja.

L6. Decisión: **el parseo del `<style>` del artboard se extrajo a `scripts/artboard_css.py`** y ahora lo comparten `check_input.py` y `check_label.py`. Una segunda copia del parser derivaría y un chequeo que responde otra pregunta que su hermano es peor que ninguno. Sus 33 comprobaciones y sus 13 casos prueban que la extracción no movió el contrato del input, y el fixture tuvo que copiar el módulo nuevo: sin él la copia de trabajo no arranca.

L7. Decisión: **el chequeo de asociación es estructural, no de intención**: cada `<label>` de la sección debe nombrar un `for` que resuelva a un `id` de la misma sección. Un `for` que apunta a ninguna parte es la forma silenciosa de la asociación por cercanía.

L8. Decisión: **la variante de fila es un booleano, no un `cva` de ocho variantes**. Dos formas no necesitan una tabla de variantes; el botón la tiene porque tiene ocho.

L9. Límite declarado: **el criterio S5 no se puede ejecutar acá**. Un lector de pantalla necesita un escritor de pantalla; el chequeo prueba la asociación y el texto alterno, no la locución. La pasada queda para el humano, con los cuatro pasos escritos en `docs/label.md`, y mientras no ocurra se reporta como pendiente, nunca como aprobada.

L10. Mutación que falló con razón en el fixture del label: `s/"text-sm",/"",/` no rompía nada porque el literal real es una sola cadena (`"text-foreground text-sm font-semibold"`). Se estrechó la mutación a la cadena exacta; el caso pasó de falso verde a rojo. Misma lección que L8 de V01-06: el fixture no se afloja, se afina la mutación.

L11. Frontera de rebanada: **686 líneas autoradas en 7 commits**, por encima de las ~400 de una rebanada revisable. Se registra la frontera y no se reescribe historia; la forma de entrega se decide al abrir el PR (un PR de siete commits con la frontera declarada, o dos rebanadas sobre el mismo issue). El peso viene del chequeo y su fixture, que son la mitad del diff y no se pueden partir sin dejar una regla sin prueba.

L12. Observación del verificador aceptada y corregida: **`check_label.py` buscaba los nombres en toda la sección**, así que una muestra presente sólo en la matriz clara aprobaba la oscura. El chequeo ahora parte la sección por `data-theme` (`matrices()` en `artboard_css.py`, compartido) y pregunta cada tema por separado: 37 → 40 comprobaciones, y un caso nuevo en el fixture renombra la muestra **sólo** en la matriz oscura y exige el fallo. La misma ceguera existía en `check_input.py` desde V01-06 y se corrigió ahí: 33 → 37 comprobaciones y su caso gemelo. Dos chequeos gemelos no pueden responder la misma pregunta de dos maneras.

L13. **El tipo no rechaza `htmlFor=""`.** El primer intento del tercer caso del antiguo script de tipo del shell lo afirmaba y falló: `htmlFor=""` compila. Se borró el caso en vez de invertirlo, porque un test que fija un agujero llama contrato al agujero; el límite quedó escrito en `docs/label.md` y la resolución de cada `for` contra los `id` vive en `check_label.py`.

L14. **La prueba de compilación es durable, no manual.** El verificador probó `TS2741` a mano; el antiguo script de tipo del shell lo deja en la cadena: copia `tsconfig.json`, `package.json`, `lib/` y enlaza `registry/ui` y `node_modules`, compila una muestra con asociación (exit 0) y otra sin ella (exit 1 con `TS2741`). Sin `tsc` local avisa y sale 0, porque un salto que se hace pasar por verde es la única trampa peor que no tener el chequeo.

L15. Frontera de rebanada actualizada: el total queda en **~800 líneas en 9 commits**, muy por encima de las ~400. El peso lo ponen dos chequeos, dos fixtures y la prueba de compilación, que son la mitad del diff y no se pueden partir sin dejar reglas sin prueba. Se entrega como un PR con la frontera declarada; partir en dos rebanadas obligaría a una segunda rama sobre el mismo issue y a un segundo ciclo de verificación de un solo tema.

L16. Disposición humana sobre la revisión nativa de #7, elegida tras la **séptima** caída del revisor (`pi-host-relay-transport-failure`, `kind: reviewer-empty-output`, `reasoning-exhausted-output-budget`, `nan/glm5.3-flash`, 33.270 tokens de razonamiento, `stopReason: length`, 602 s, sin veredicto): "Cerrar sin revisión y abrir el PR". Se registra literalmente. No es aprobación ni rechazo del candidato, no cierra el linaje `review-638613cd763a9d36` y no quema autoridad: queda abierto, con target `sha256:07892f7f42dfaa15c1359a9f68ab9c9e49042483cc01706d6120f70d2eb675ed`. La caída es del transporte del revisor, nunca un hallazgo sobre el cambio.

L17. Disposición humana sobre el criterio S5: "La corrés vos y la registro". La pasada con lector de pantalla queda a cargo del humano, con los cuatro pasos de `docs/label.md`; el resultado y la herramienta se transcriben al PR cuando ocurra. Hasta entonces S5 y la parte de S7 que nombra la nota se reportan como **pendientes**, nunca como aprobadas.
