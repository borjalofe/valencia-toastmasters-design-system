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
| T1 | S1-S9 | inline: documento de feature, traza del gate y rama `issue/9-select` | `TBD` |
| T2 | S1, S2 | inline: dependencia `@radix-ui/react-select` y `registry/ui/select.tsx` | `TBD` |
| T3 | S1, S3 | inline: sección `#select`, reglas `.select-*` y renumeración en `design/system.html` | `TBD` |
| T4 | S1, S4, S5 | inline: `scripts/check_select.py` sobre `field_contract.py` y su fixture | `TBD` |
| T5 | S8 | inline: fila en `design/system.md`, `docs/select.md` | `TBD` |
| T6 | S6, S9 | inline: `check.sh`, workflow y prueba de cadena | `TBD` |
| T7 | S1-S9 | verificación independiente y PR que cierra el issue | `TBD` |

## Log

L1. Pedido humano, literal: "mergeada, continúa" (después del merge del PR #90, que cerró #8). `main` quedó en `2b32e14`.
