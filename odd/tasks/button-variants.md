# V01-05 — Botón con las siete variantes de marca y objetivo táctil de 44 px

Issue [#5](https://github.com/borjalofe/valencia-toastmasters-design-system/issues/5) · rama `issue/5-button-variants` · el issue manda sobre este documento.

Primer componente publicado del registro (`registry/ui/button.tsx`) y primera sección real del artboard. Con él el chequeo del artboard deja de ser verde sobre conjunto vacío.

## Specs

S1. Alcance, citado del issue: «`registry/ui/button.tsx` con las variantes `default` (marrón `--primary`), `secondary` (superficie clara), `tertiary` (contorno marrón, relleno blanco, borde 1 px, `min-width: 200px`, etiqueta centrada), `info` (navy), `highlight` (gold con etiqueta tinta), `destructive`, `outline` y `ghost`, más la escala de tamaños, altura mínima de 44 px, foco sólido de 3 px con `--ring` y offset 2 px, y estados hover/active/disabled/`aria-busy`. Sección `#button` en el artboard con la matriz completa en claro y oscuro.»

S2. Exclusiones, citadas: «No se implementan `ButtonGroup` ni `ToggleGroup` (v0.2), ni botones icon-only con API nueva. No se usa blanco sobre `--highlight-strong`. No se agrega `asChild` con lógica propia: se usa el de shadcn.»

S3. Aceptación observable, citada:
«1. La matriz del artboard muestra las ocho variantes en ambos temas, con el nombre de la variante visible.
2. Ninguna variante usa blanco sobre `--highlight-strong` (1.99:1); `highlight` lleva etiqueta `--foreground` y el verificador comprueba la pareja.
3. La altura renderizada es de al menos 44 px en todas las variantes y tamaños; un botón de 34 px falla la comprobación.
4. El foco es visible sobre blanco, sobre `--muted` y sobre `--primary`, con un único anillo de 3 px.
5. `npm run check` sale 0.»

S4. Evidencia esperada, citada: «Matriz de variantes por tema en el artboard, parejas de contraste nuevas en `verify_tokens.py` con su ratio, salida de `npm run check`, y el alto medido por variante.»

S5. Documentación, citada: «Tabla de variantes en `design/system.md` bajo reglas de componente, con el token de cada una y la prohibición del blanco sobre gold.»

S6. Validación, citada: «`python3 scripts/verify_tokens.py` → exit 0 con las parejas de botón incluidas. `python3 scripts/check_artboard.py` → exit 0. `npm run check` → exit 0.»

## Tasks

- T1 · S1, S2 · `registry/ui/button.tsx` con las ocho variantes, la escala de tamaños, `min-h-11`, foco heredado de la regla base y estados hover/active/disabled/`aria-busy`, más `lib/utils.ts` con `cn`. Commit `feat(button)`.
- T2 · S1, S3.1 · Sección `#button` en `design/system.html`: matrice claro y oscuro con el nombre de cada variante visible y la lista de tokens. Commit `feat(artboard)`.
- T3 · S3.2 · Parejas de contraste del botón en `scripts/verify_tokens.py`, incluida la prohibición del blanco sobre `--highlight-strong`. Commit `feat(tokens)`.
- T4 · S3.3 · Comprobación de altura mínima de 44 px con fixture que prueba que 34 px falla. Commit `test(button)`.
- T5 · S5 · Tabla de variantes en `design/system.md` bajo reglas de componente. Commit `docs(button)`.
- T6 · S6 · `tsconfig.json`, `tsc --noEmit` en la cadena de `npm run check`, dependencias y `npm ci` en CI. Commit `build(check)`.
- T7 · S3, S4 · Verificación de los cinco criterios, revisión nativa y PR. Commit `docs(odd)`.

## Commits

| Task | Commit | Qué contiene |
| --- | --- | --- |
| — | `00d1f14` | `chore(git)`: `.gitignore` con `__pycache__/` |
| T1 | `e85c87f` | `feat(button)`: `registry/ui/button.tsx` y `lib/utils.ts` |
| T2 | `0abe943` | `feat(artboard)`: sección `#button` y bloque `.dark` del espejo |
| T3, T4 | `a95955d` | `test(check)`: `verify_tokens.py`, `check_button.py`, sus fixtures, `check.sh`, `check_chain_test.sh` y el workflow |
| T6 | `804d710` | `build(deps)`: `tsconfig.json`, `package.json` y `package-lock.json` |
| T5 | `37143fa` | `docs(button)`: `design/system.md`, `docs/button.md`, `docs/artboard.md` |

Frontera de rebanada: 882 líneas autoradas en seis commits, por encima de la guía de ~400. La
implementación son `00d1f14`–`37143fa` y el cierre es `docs(odd)`. Se entrega como un solo PR
porque el issue #5 es una sola unidad `[UPDATE]`; la revisión se apoya en la tabla de arriba para
leerlo por partes.

## Log

L1. Pedido del humano, literal: «#86 mergeada, continúa con #5». La especificación es el cuerpo del issue #5, transcripto sin resumir en `## Specs`.

L2. El título del issue dice «siete variantes» y el alcance y el criterio 1 enumeran ocho. Manda la enumeración: se implementan las ocho y el nombre del título queda como discrepancia registrada, no corregida.

L3. Conflicto del criterio 4 con los tokens congelados, y decisión humana: el anillo de `--ring` (#035fc2) sobre una superficie `--primary` (#772432) da 1,64:1, y en oscuro `--ring` y `--primary` son el mismo amarillo (1,00:1). Con un único anillo de 3 px eso no se arregla sin tocar tokens, y tocar valores de token está fuera de alcance. El humano eligió la lectura del anillo contra el fondo de página: el anillo se dibuja con offset de 2 px sobre el fondo, se demuestran los pares `--ring` contra blanco (6,14:1), contra `--muted` (5,63:1) y en oscuro contra `--background` (11,17:1) y contra `--muted` (8,37:1), y se documenta que un control enfocado no va sobre una superficie `--primary`.

L4. El tamaño `icon` que trae el botón de shadcn se quitó: el contrato de tamaños del issue son tres, `default`, `sm` y `lg`. Un `size-11` extra habría quedado fuera de la tabla de `design/system.md` y de la matriz del artboard, y `check_button.py` lo habría marcado como tamaño indocumentado.

L5. Dos defectos del artboard aparecieron al conectar el chequeo de altura y se corrigieron antes de commitear: `.btn` usaba `height` fijo, que tapa el botón y lo recorta por debajo del piso, y `.btn-highlight` ponía etiqueta blanca, es decir el caso 1,99:1 que el issue prohíbe. El anillo del espejo también apuntaba a `--brand-blue-700` mientras la hoja dice `--brand-blue-600`.

L6. `check_chain_test.sh` dejó de fijar el conteo de checks del verificador: ahora busca `RESULT: 1 failure(s) out of` sin el número. Añadir pasos es lo normal, y un test que se rompe por eso mide mal.

L7. La CI gana `npm ci` y `npx tsc --noEmit`, y el paso `types` de `check.sh` dice ahora «no local tsc, run npm ci first» en vez de citar el issue. Verificado en los dos sentidos: con `npm ci` recién corrido, `tsc --noEmit` sale 0; con un `const broken: number = "not a number"` agregado a `lib/utils.ts`, sale 1 con `TS2322`, y vuelve a 0 al revertirlo. `tsc --listFilesOnly` confirma que `registry/ui/button.tsx` y `lib/utils.ts` están en el programa, así que el verde no es un `include` vacío.

L8. Verificación de los cinco criterios observables, con la evidencia que cada uno pide. (1) La matriz tiene ocho filas con el nombre visible en claro y ocho en oscuro: `default, secondary, tertiary, info, highlight, destructive, outline, ghost`. (2) `.btn-highlight` resuelve a `background:var(--highlight); color:var(--highlight-foreground)` y `verify_tokens.py` mide la prohibición con `FORBIDDEN_PAIRS` en vez de confiar en la nota. (3) `check_button.py` resuelve 44 px en las ocho variantes × `default` y `sm`, 48 px en × `lg`, y 44/48/44 en `.btn`/`.btn-lg`/`.btn-sm` del artboard: 37 comprobaciones. `check_button_test.sh` prueba por mutación que un piso de 34 px, un `h-8` fijo, un `h-[3em]` irresoluble, un piso ausente, una variante renombrada, un tamaño indocumentado, un hover ausente y una regla con `height` fallan: 10 casos. (4) El anillo es `.btn:focus-visible{outline:3px solid var(--ring); outline-offset:2px}`, una sola regla para las ocho variantes, con las muestras estáticas `.is-focused` sobre el fondo y sobre una superficie `--muted`; los pares están en L3. (5) `npm run check` sale 0: tokens 59, artboard 12, altura 37, `types` incluido, `registry build` salteado con aviso.

L9. TypeScript 7 ya no acepta `baseUrl`; `tsconfig.json` resuelve `@/*` con `paths` relativo al archivo de configuración. Sin ese cambio el typecheck ni arranca.

L10. El gate de traza rechazó el primer commit porque la declaración seguía apuntando al issue #4. Se reescribió `~/.gentle-shell/agent/trace/f58459124f412aee.json` a `issue: 5` y `branch: issue/5-button-variants`, fuera del repositorio y a mano: la declaración no se versiona.

L11. Verificación independiente (`gentle-ai-verify`) sobre `a277c1f`: PASS en los cinco criterios y en S6, con las mutaciones hechas por su cuenta —`min-h-[34px]` da 16 fallos de 34 px, el `tsc --noEmit` con un error inyectado en `button.tsx` da `TS2322`, y la prohibición del blanco sobre oro se demuestra cambiando el oro a `#6b4a00` (8,06:1). Tres observaciones, ninguna bloqueante. Dos se corrigieron en `46ae5da`: la tabla citaba ratios oscuros de `info` (6,77:1) y `destructive` (4,96:1) que ningún par medía, y las muestras de foco eran sólo en claro. La tercera —que el foco del componente depende de que el build de Tailwind del consumidor resuelva `--color-ring`— queda como límite conocido: `registry build` llega en V01-24 y hasta entonces ningún `npm run check` compila las clases del componente. Además, `scripts/verify_tokens_test.sh` cierra el mismo hueco que ya cubrían las otras dos suites: prueba que la prohibición falla cuando el oro se vuelve usable.

L12. Revisión nativa: no disponible. Linaje `review-1f6b1fc5b046d923`, lentes `review-risk` (orden 0), `review-readability` (orden 1) y `review-reliability` (orden 2), transporte `pi_host_relay`, 3 ejecuciones previstas y 0 enviadas. `review-reliability` falló por quinta vez con `nan/glm5.3-flash`: 52.961 tokens de razonamiento, 0 de texto, `stopReason: length`, 420 s, presupuesto de salida 65.536. El candidato congelado es `6ccf224` (`a277c1f`), anterior a `46ae5da`. El humano eligió cerrar sin revisión y abrir el PR, como en #4; la disposición se registra, no se informa como aprobada ni como rechazada. El linaje queda abierto y sin quemar, y no se reintentó: el desborde es del perfil de sesión del revisor, no un hallazgo sobre el candidato.

Cierre. La entrega del issue #5 sale como un PR (`Closes #5`) sobre `main`; push, PR y merge quedan como decisiones humanas y el merge del PR es lo que cierra el issue.
