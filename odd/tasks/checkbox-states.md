# V01-10 · Checkbox con estados marcado, indeterminado y foco visible

Issue #10 del backlog (milestone v0.1, M1). Depende de V01-01, V01-02, V01-04 y V01-07, todas mergeadas. Spec canónica: cuerpo de #10 (esta tabla la cita verbatim).

## Specs

S1. Alcance: "`registry/ui/checkbox.tsx` (Radix) con caja de `--radius-sm`, marcado en `--primary`, borde `--input`, estado indeterminado, estado deshabilitado, área táctil de 44 px aunque el cuadrado sea menor, y foco `--ring`. Sección `#checkbox` en el artboard, con label asociada por `htmlFor`."

S2. Exclusiones: "No se incluye `radio-group` (V01-11) ni lista de checkboxes con lógica de "seleccionar todo"."

S3. Aceptación observable 1: "El artboard muestra sin marcar, marcado, indeterminado, deshabilitado y con foco."

S4. Aceptación observable 2: "El estado indeterminado se anuncia como `mixed` y no se confunde con marcado."

S5. Aceptación observable 3: "La separación entre el cuadrado y la label es de al menos 8 px y el área táctil es de 44 px."

S6. Aceptación observable 4: "`npm run check` sale 0."

S7. Evidencia esperada: "Capturas de los cinco estados, el atributo `aria-checked="mixed"` en el ejemplo y la salida de `npm run check`."

S8. Documentación: "Fila de `checkbox` en las reglas de componente de `design/system.md`."

S9. Validación: "`python3 scripts/check_artboard.py` → exit 0. `npm run check` → exit 0."

## Tasks

| ID | Spec | Route | Commit |
| --- | --- | --- | --- |
| T1 | S1 | inline | rama `issue/10-checkbox`, traza y dependencia `@radix-ui/react-checkbox` (en `69eb137`) |
| T2 | S1, S4, S5 | inline | `69eb137` — componente `registry/ui/checkbox.tsx` |
| T3 | S1, S3, S5 | inline | `69eb137` — sección `#checkbox` del artboard con los cinco estados y ambos temas |
| T4 | S1-S6 | inline | `70088d9` — verificador `scripts/check_checkbox.py`, su fixture y el encadenado |
| T5 | S8 | inline | `1954c8d` — fila `checkbox` en `design/system.md` y `docs/checkbox.md` |
| T6 | S6, S9 | inline | `npm run check` exit 0, PR y revisión nativa |

## Log

L1. Usuario: «mergeada, continúa con #10».

L2. Evidencia: `python3 scripts/check_artboard.py` → `RESULT: all 33 checks passed`; `python3 scripts/check_checkbox.py` → `RESULT: all 72 checks passed`; `sh scripts/check_checkbox_test.sh` → `25 case(s), 0 failure(s)`; `npm run check` → exit 0. PR #102 con CI en verde.

L3. Revisión nativa (linaje `review-5d0f67c060dd0db3`, lentes readability, reliability, risk): el revisor `nan/glm5.3-flash` agotó el presupuesto de salida razonando (`stopReason: length`, 47488 tokens de razonamiento) sin emitir veredicto. Misma falla que #92. El humano eligió el 2026-12-15 dejar el PR sin revisión nativa: el linaje queda sin quemar y no se reenvía.
