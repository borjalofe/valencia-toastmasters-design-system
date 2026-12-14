# V01-06 · Input con borde `--input`, foco `--ring` y estado inválido accesible

Issue #6 del backlog (milestone v0.1, M1). Depende de V01-01, V01-02, V01-04, todas mergeadas.

## Specs

S1. "`registry/ui/input.tsx` sobre el input de shadcn: borde `--input` (nunca `--border`), fondo `--background`, placeholder `--muted-foreground`, foco con anillo `--ring`, estado inválido por `aria-invalid` con borde `--destructive`, `disabled` con `--muted` y altura mínima de 44 px. Sección `#input` en el artboard con los cuatro estados."

S2. Exclusiones: "No se agrega validación, `FormField`, mensajes de error ni `aria-describedby`: eso es `field` y `form` (v0.2). No se crean inputs de tipo `file` con estilo propio."

S3. "El artboard muestra reposo, foco, inválido y deshabilitado, con el nombre del estado."

S4. "El borde en reposo usa `--input` (3.23:1 sobre blanco y sobre `--muted`); el verificador comprueba ambas parejas."

S5. "`aria-invalid="true"` cambia el borde a `--destructive` sin quitar el anillo de foco."

S6. "La altura mínima renderizada es de 44 px y el texto no se corta con `--text-base`."

S7. "`npm run check` sale 0."

S8. "Fila de `input` en las reglas de componente de `design/system.md`, con la razón por la que el borde no es `--border`."

S9. Validación del issue: "`python3 scripts/verify_tokens.py` → exit 0. `python3 scripts/check_artboard.py` → exit 0. `npm run check` → exit 0."

## Tasks

| ID | Spec | Route | Commit |
| --- | --- | --- | --- |
| T1 | S1-S9 | inline: documento de feature, traza del gate y rama `issue/6-input-states` | `docs(odd)` |
| T2 | S1, S5, S6 | inline: `registry/ui/input.tsx` y extracción de `scripts/control_height.py` | `feat(input)` |
| T3 | S1, S3, S6 | inline: sección `#input` en `design/system.html` | `feat(artboard)` |
| T4 | S4 | inline: parejas nuevas en `verify_tokens.py` y comentario de `--input` | `test(tokens)` |
| T5 | S6, S7 | inline: `scripts/check_input.py` y `scripts/check_input_test.sh` | `test(input)` |
| T6 | S8 | inline: fila en `design/system.md` y `docs/input.md` | `docs(input)` |
| T7 | S7, S9 | inline: `check.sh`, workflow y prueba de cadena | `build(ci)` |
| T8 | S1-S9 | verificación independiente y PR que cierra el issue | — |

## Log

L1. Pedido humano, literal: "#87 mergeada, continúa con #6".

L2. El issue copia el ratio del comentario de la hoja: "3.23:1 sobre blanco y sobre `--muted`". Medido, `--input` `#7f8b89` sobre `--background` `#ffffff` da **3.53:1**, no 3.23:1; 3.23:1 es el ratio contra `--muted` `#f5f5f5`. El comentario de `preset/tokens.css` que dice "3.23:1 on white and on #f5f5f5" arrastra el mismo error desde V01-01. Se corrige el comentario, no el valor: ambos ratios pasan el mínimo de 3:1 para contraste no textual y el spec pide medir las dos parejas.

L3. El módulo de altura se extrae a `scripts/control_height.py` para que botón e input resuelvan la escala de Tailwind con una sola verdad. `check_button.py` pasa a importarlo; su fixture de 10 casos y sus 37 comprobaciones son la red que prueba que la extracción no cambió el contrato.

L4. El artboard ya tiene desde antes una sección libre de "Formularios" con un `.input` propio. La sección nueva es `#input`, `component-section`, y no toca ese bloque: la sección vieja es prosa del sitio de referencia, la nueva es el contrato publicado del registry y es la que `check_artboard.py` exige por cada slug.

L5. `check_input.py` comprueba lo que el issue nombra y nada más: que el borde sea `--input` y no `--border`, que el fondo sea `--background`, que el placeholder sea `--muted-foreground`, que el anillo sea `--ring` con offset 2 px, que `aria-invalid` cambie el borde a `--destructive` sin apagar el anillo, que `disabled` use `--muted` y que la altura declarada llegue a 44 px sin utilidades que recorten el texto. No renderiza: leer clases declaradas no es ver la página pintada, y `docs/input.md` lo dice.

L6. El estado de foco del artboard es una muestra estática gemela de `:focus-visible`, como en el botón: un archivo abierto desde el disco no tiene foco de teclado.
