# V01-11 · RadioGroup con selección por flechas y etiquetas asociadas

Issue #11 del backlog (milestone v0.1, M1). Depende de V01-01, V01-02, V01-04 y V01-07, todas mergeadas. Spec canónica: cuerpo de #11 (esta tabla la cita verbatim).

## Specs

S1. Alcance: "`registry/ui/radio-group.tsx` (Radix) con círculo de `--primary`, borde `--input`, grupo siempre con label o `aria-labelledby`, recorrido por flechas, estado deshabilitado por ítem y área táctil de 44 px. Sección `#radio-group` en el artboard."

S2. Exclusiones: "No se convierte en un grupo con checkboxes. No hay variante visual de tarjeta seleccionable en v0.1."

S3. Aceptación observable 1: "El artboard muestra grupo en reposo, con una opción elegida, con foco de teclado y con un ítem deshabilitado."

S4. Aceptación observable 2: "Las flechas mueven la selección y el foco juntos; `Tab` sale del grupo con una sola parada."

S5. Aceptación observable 3: "El grupo tiene nombre accesible: sin label ni `aria-labelledby`, el ejemplo del artboard es inválido y no se publica."

S6. Aceptación observable 4: "`npm run check` sale 0."

S7. Evidencia esperada: "Capturas de los cuatro estados, la secuencia de teclado y el nombre accesible del grupo en el marcado."

S8. Documentación: "Regla "un grupo de radios, un nombre" en `design/system.md`."

S9. Validación: "`python3 scripts/check_artboard.py` → exit 0. `npm run check` → exit 0."

## Tasks

| ID | Spec | Route | Commit |
| --- | --- | --- | --- |
| T1 | S1 | inline | `3a5b933` (dependencia `@radix-ui/react-radio-group@^1.5.4`, rama `issue/11-radio-group`) |
| T2 | S1, S4, S5 | inline | `3a5b933` (componente `registry/ui/radio-group.tsx`) |
| T3 | S1, S3, S5 | inline | `3a5b933` (sección `#radio-group` con los cuatro estados en ambos temas) |
| T4 | S1-S6 | inline | `c1f17be` (checker, fixture, type test y encadenado) |
| T5 | S8 | inline | `a92defa` (regla y `docs/radio-group.md`) |
| T6 | S6, S9 | inline | PR de la rama (evidencia abajo) |

## Log

L1. Usuario: «mergeada, continúa con #11».

L2. Evidencia del 2026-12-15: `python3 scripts/check_artboard.py` 43/43 (13 eyebrows, 7 secciones de componente); `python3 scripts/check_radio_group.py` 94/94; `sh scripts/check_radio_group_test.sh` 35 casos, 0 fallos; `sh scripts/radio_group_type_test.sh` 3 casos, 0 fallos; `npm run check` exit 0.

L3. Corte de commits: 1087 líneas autoradas en tres commits sobre `origin/main`, por encima del slice de ~400. El corte sigue la unidad de revisión: componente y artboard, contrato y encadenado, documentación.
