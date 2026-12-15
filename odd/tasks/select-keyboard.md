# V01-09 · Select accesible por teclado con las variantes de marca

Issue #9 del backlog (milestone v0.1, M1). Depende de V01-01, V01-02 y V01-04, todas mergeadas.

## Specs

S1. Alcance: "`registry/ui/select.tsx` (Radix Select) con trigger del mismo alto y borde que `input`, contenido en `--popover` con borde decorativo `--border`, ítem activo en `--accent` con `--accent-foreground`, separador y etiqueta de grupo, navegación completa por teclado y `aria-expanded` gestionado por el primitivo. Sección `#select` en el artboard."

S2. Exclusiones: "No se implementa `native-select` (v0.2) ni `combobox` (v0.3). No se agrega búsqueda dentro del select."

S3. Aceptación observable 1: "El artboard muestra select cerrado, abierto, con grupo, con ítem deshabilitado y con valor seleccionado."

S4. Aceptación observable 2: "Se puede recorrer y elegir con flechas, `Enter`, `Esc` y `Home`/`End` sin mouse."

S5. Aceptación observable 3: "El trigger mantiene la altura de 44 px y no cambia de ancho al abrir."

S6. Aceptación observable 4: "`npm run check` sale 0."

S7. Evidencia esperada: "Capturas de los cinco estados, la secuencia de teclas probada y la salida de `npm run check`."

S8. Documentación: "Regla de "select no nativo" en `design/system.md`, con la razón de accesibilidad y el caso en que se usará `native-select` en v0.2."

S9. Validación: "`python3 scripts/check_artboard.py` → exit 0. `npm run check` → exit 0."

## Tasks

| ID | Spec | Route | Commit |
| --- | --- | --- | --- |
| T1 | S1-S9 | inline: documento de feature, traza del gate y rama `issue/9-select` | `086dd83` |
| T2 | S1, S2 | inline: dependencia `@radix-ui/react-select` y `registry/ui/select.tsx` | `69ed622` |
| T3 | S1, S3 | inline: sección `#select`, reglas `.select-*` y renumeración en `design/system.html` | `037c778` |
| T4 | S1, S4, S5 | inline: `scripts/check_select.py` (83 comprobaciones) y su fixture (28 casos) | `18ca3a7` |
| T5 | S8 | inline: fila en `design/system.md`, `docs/select.md` | `5adb471` |
| T6 | S6, S9 | inline: `check.sh`, workflow y prueba de cadena | `5adb471` |
| T7 | S1-S9 | verificación independiente y PR que cierra el issue | `d9713f9` (PR #91) |

## Log

L1. Pedido humano, literal: "mergeada, continúa" (después del merge del PR #90, que cerró #8). `main` quedó en `2b32e14`.

L2. Alcance leído del issue #9 (gate-key `V01-09`): `registry/ui/select.tsx` sobre Radix Select, trigger con el alto y el borde de `input`, popup en `--popover` con borde decorativo `--border`, ítem activo en `--accent` con `--accent-foreground`, separador, etiqueta de grupo, navegación completa por teclado y `aria-expanded` del primitivo; sección `#select` en el artboard. Excluye `native-select` (v0.2), `combobox` (v0.3) y la búsqueda dentro del select.

L3. Decisión: **el popup es la única superficie que usa `--border`**. El contrato del campo prohíbe `--border` porque no llega a 3:1 y el borde de un campo delimita un control; el borde de un panel no delimita nada, agrupa. Por eso el chequeo exige `border-border` en el popup y prohíbe `border-input` ahí, al revés que en el trigger.

L4. Decisión: **un solo modelo de teclado**. El chequeo falla si el archivo declara `onKeyDown`, `onKeyUp`, `aria-expanded`, `tabIndex`, `role=`, `<input` o `<select`; el escaneo corre sobre el código **sin comentarios**, porque la prosa del propio archivo nombra lo que el código no debe hacer (la primera corrida marcó dos FAIL falsos por eso mismo).

L5. Decisión: **el ítem deshabilitado no usa opacidad**. Baja a `--muted-foreground` sobre `--popover` (5.54:1 claro, 4.98:1 oscuro); `opacity-50` habría dejado el contraste sin medir. El chequeo falla ante cualquier `opacity-`.

L6. Frontera del slice, registrada antes de seguir: la rama `issue/9-select` acumula **1.092 líneas autoradas en 5 commits** (artboard, componente, chequeo y fixture). Se entrega como **un solo PR que cierra #9**, con el cuerpo dividido por área para que la revisión se pueda leer por partes.

L7. Corrida local antes de verificar: `check_select.py` 83 comprobaciones en verde, `check_select_test.sh` 28/28, `check_artboard.py` 32, `check_chain_test.sh` OK y `npm run check` exit 0.
