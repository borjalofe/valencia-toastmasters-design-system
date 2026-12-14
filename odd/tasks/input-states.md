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
| T1 | S1-S9 | inline: documento de feature, traza del gate y rama `issue/6-input-states` | `5e3192e` |
| T2 | S1, S5, S6 | inline: `registry/ui/input.tsx` y extracción de `scripts/control_height.py` | `7ba1712` |
| T3 | S1, S3, S6 | inline: sección `#input` en `design/system.html` | `0f69545` |
| T4 | S4 | inline: parejas nuevas en `verify_tokens.py` y comentario de `--input` | `a23c746`, `df3c89c` |
| T5 | S6, S7 | inline: `scripts/check_input.py` y `scripts/check_input_test.sh` | `1b40fbd` |
| T6 | S8 | inline: fila en `design/system.md` y `docs/input.md` | `854b9ae` |
| T7 | S7, S9 | inline: `check.sh`, workflow y prueba de cadena | `4b7d59e` |
| T8 | S1-S9 | verificación independiente y PR que cierra el issue | — |

## Log

L1. Pedido humano, literal: "#87 mergeada, continúa con #6".

L2. El issue copia el ratio del comentario de la hoja: "3.23:1 sobre blanco y sobre `--muted`". Medido, `--input` `#7f8b89` sobre `--background` `#ffffff` da **3.53:1**, no 3.23:1; 3.23:1 es el ratio contra `--muted` `#f5f5f5`. El comentario de `preset/tokens.css` que dice "3.23:1 on white and on #f5f5f5" arrastra el mismo error desde V01-01. Se corrige el comentario, no el valor: ambos ratios pasan el mínimo de 3:1 para contraste no textual y el spec pide medir las dos parejas.

L3. El módulo de altura se extrae a `scripts/control_height.py` para que botón e input resuelvan la escala de Tailwind con una sola verdad. `check_button.py` pasa a importarlo; su fixture de 10 casos y sus 37 comprobaciones son la red que prueba que la extracción no cambió el contrato.

L4. El artboard ya tiene desde antes una sección libre de "Formularios" con un `.input` propio. La sección nueva es `#input`, `component-section`, y no toca ese bloque: la sección vieja es prosa del sitio de referencia, la nueva es el contrato publicado del registry y es la que `check_artboard.py` exige por cada slug.

L5. `check_input.py` comprueba lo que el issue nombra y nada más: que el borde sea `--input` y no `--border`, que el fondo sea `--background`, que el placeholder sea `--muted-foreground`, que el anillo sea `--ring` con offset 2 px, que `aria-invalid` cambie el borde a `--destructive` sin apagar el anillo, que `disabled` use `--muted` y que la altura declarada llegue a 44 px sin utilidades que recorten el texto. No renderiza: leer clases declaradas no es ver la página pintada, y `docs/input.md` lo dice.

L6. El estado de foco del artboard es una muestra estática gemela de `:focus-visible`, como en el botón: un archivo abierto desde el disco no tiene foco de teclado.

L7. Frontera de rebanada: la unidad autorada llega a 722 líneas en 8 commits, por encima del objetivo de ~400. No se reescribe historia pusheada y la forma de entrega se decide al publicar: un PR con ocho commits legibles, o dos rebanadas con el artboard y su verificación en la segunda. Lo que no se negocia es que tests, documentación y comportamiento viajen juntos.

L8. El fixture del input falló tres veces en su primera corrida y las tres veces tuvo razón: una mutación borraba un espacio final que no existía, otra escondía la clase detrás de una coma y la tercera renombraba una muestra mientras su gemela `inválido y enfocado` conservaba la palabra. Las tres mutaciones se estrecharon a la cadena exacta que rompen; el chequeo no se aflojó.

L9. Observación de alcance: la sección legacy de "Formularios" del artboard usaba `.input` con `height:2.5rem` (40 px, debajo del piso que este issue declara) y un halo de dos tonos en foco. Se corrigió en el lugar en vez de crear una segunda clase: dos inputs con dos contratos en la misma página de documentación enseñan lo contrario de lo que el issue pide.

L10. Los ratios que la tabla de `design/system.md` cita salen de `verify_tokens.py`: 3.53 y 3.23 en claro, 4.60 y 3.44 en oscuro para el borde; 5.85 y 4.82 para el borde inválido, pareja que el verificador no medía y ahora mide; 5.08 y 5.20 para el texto deshabilitado. 65 comprobaciones de tokens.

L11. Revisión nativa: **no disponible**. El grupo de tres lentes (`review-risk`, `review-readability`, `review-reliability`) falló en `nan/glm5.3-flash` con `stopReason: length` — 46.971 tokens de salida, todos de razonamiento, 0 de texto, sobre un techo de 65.536 — a los 384 s. Es la sexta vez con la misma firma en este repositorio y no es un hallazgo sobre el candidato. Linaje `review-94e1d2b8579cb28f`, tier `high`, 730 líneas congeladas, presupuesto de corrección 200, árbol `d550db33`, abierto y sin quemar. El humano eligió, ante la decisión presentada: "Cerrar sin revisión y abrir el PR". Se registra como disposición, no como aprobación ni como rechazo.

L12. Verificación independiente (`gentle-ai-verify`) sobre los diez commits: **PASS** en los cinco criterios y en S1-S9, con sus propias mutaciones en copia —piso de 44 px fijado, `truncate`, `aria-invalid:outline-none`, borde movido a `--border`, `--input` oscuro oscurecido en hoja y artboard a la vez (1.29:1), error de TypeScript— y `git status --porcelain` vacío en el árbol vivo antes y después. Dos observaciones y una nota: (a) la fila de `--input` en `design/system.md:92` seguía citando 3.23:1 sobre blanco, arreglada aquí junto con el comentario de la hoja; (b) el caso del `--input` oscuro oscurecido en los dos archivos no estaba en `verify_tokens_test.sh` y sí podía quedar sin medir, así que ahora es el séptimo y octavo caso del fixture: la tabla espejo queda verde y el verificador falla igual, nombrando el ratio; (c) `design/system.html:549` fija `#6f93a8` a mano en un estilo heredado del botón, fuera de la superficie auditada —queda anotado, no se toca en este issue.
