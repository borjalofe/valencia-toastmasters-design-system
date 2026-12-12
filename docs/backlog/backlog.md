# Backlog del sistema de diseño — Valencia Toastmasters

## Qué es este backlog

El plan de trabajo del **design system** de Valencia Toastmasters hasta v0.7: los tokens como preset publicable y el registro shadcn que los consume. El producto terminado de v0.1 es un artefacto consumible y documentado, no un proyecto de sitio: preset de tokens (`components.json` + CSS + `@theme inline`) más registro shadcn (`registry.json`) con las primitivas de marca y los 6 bloques compuestos propios.

Los tokens ya existen y están auditados: `design/tokens.css`, `design/system.md`, `design/system.html`, `docs/design-system-brief.md`, `docs/bootstrap-to-shadcn.md` y `scripts/verify_tokens.py`. Este backlog no los reescribe: los publica, los empaqueta y agrega componentes encima, versión por versión.

## Qué no es

- **No es el backlog del sitio web del club.** Adoptar el sistema en la web (páginas, contenido, rutas, formularios reales, SEO, hosting) es otro backlog posterior. Acá el techo es el artefacto consumible y su documentación.
- **No es una librería de componentes con build propio ni peer dependencies.** No hay bundler, no hay `dist/`, no hay `peerDependencies` de React. El consumo es el flujo estándar de shadcn: `npx shadcn@latest add`.
- **No es un rediseño de marca.** El club no tiene identidad propia y hereda la de Toastmasters International (gate G1 cerrado en el brief). Ningún issue inventa paleta, escudo ni tipografía local.
- **No incluye componentes fuera del inventario de 68 shadcn/ui ni renombra slugs.** Los 6 bloques propios son composiciones con nombre propio y se declaran como bloques del registro, no como primitivas.

## Índice de milestones (MECE)

Cada versión es un milestone con un solo concern. Ningún issue aparece en dos milestones y ningún concern queda fuera.

| Milestone | Versión | Concern único | Componentes shadcn | Bloques propios | Issues |
| --- | --- | --- | --- | --- | --- |
| M1 | v0.1 | Núcleo publicable: preset de tokens, primitivas base y bloques de portada | 13 | 6 | 27 |
| M2 | v0.2 | Formularios y entradas | 10 | 0 | 10 |
| M3 | v0.3 | Superposiciones y menús | 13 | 0 | 13 |
| M4 | v0.4 | Navegación y estructura | 8 | 0 | 8 |
| M5 | v0.5 | Datos y visualización | 10 | 0 | 10 |
| M6 | v0.6 | Tipografía, código y media | 5 | 0 | 5 |
| M7 | v0.7 | Experimentales de IA y deprecaciones | 9 | 0 | 9 |
| — | **Total** | — | **68** | **6** | **82** |

Suma de componentes shadcn: 13 + 10 + 13 + 8 + 10 + 5 + 9 = **68**. Bloques propios: **6** (sólo en v0.1). Total de issues: 27 + 10 + 13 + 8 + 10 + 5 + 9 = **82**.

## Versiones

| Versión | Entrega | Estado de partida |
| --- | --- | --- |
| v0.1 | Preset de tokens publicable, registro con 13 primitivas de marca y 6 bloques compuestos, artboard vivo, verificador en CI, README de adopción, ADR de derivación y release v0.1.0 | Tokens y artboard existen; nada publicado como artefacto consumible |
| v0.2 | Formularios y entradas completos sobre el preset de v0.1 | Depende de v0.1 |
| v0.3 | Superposiciones y menús | Depende de v0.1 |
| v0.4 | Navegación y estructura | Depende de v0.1 |
| v0.5 | Datos y visualización sobre los tokens `--chart-1..5` | Depende de v0.1 |
| v0.6 | Tipografía, código y media | Depende de v0.1 |
| v0.7 | Experimentales de IA y deprecaciones, último por no ser primitivas Radix | Depende de v0.1 |

v0.1 es el único milestone que produce un artefacto publicable. Las versiones v0.2 a v0.7 amplían el mismo preset y el mismo registro; ninguna cambia los valores de token sin pasar por la política semver de V01-27.

## Dependencias entre versiones

| Desde | Hacia | Tipo | Detalle |
| --- | --- | --- | --- |
| v0.2 | v0.1 | Dura | Todo v0.2 consume `--background`, `--foreground`, `--primary`, `--ring`, `--input` y `--destructive` del preset, y los primitivos `label`, `input` y `button` como base de composición. |
| v0.3 | v0.1 | Dura | Los triggers son `button` y el foco es `--ring`. Un `dialog` sin `button` no tiene punto de entrada. |
| v0.3 | v0.2 | Dura, acotada | `combobox` compone `popover` + `command`, y `date-picker` compone `popover` + `calendar` (V02-06). Conviven en el mismo milestone para que ninguno quede bloqueado. |
| v0.4 | v0.1 | Dura | `tabs`, `accordion`, `navigation-menu` y `sidebar` consumen primitivas de v0.1 para sus acciones internas. |
| v0.5 | v0.1 | Dura | `chart` depende de `--chart-1..5`; `data-table` compone `table` + `dropdown-menu` (v0.3) + `pagination` (v0.4). |
| v0.6 | v0.1 | Dura | `typography` y `code-block` consumen la escala tipográfica y `--font-mono` del preset. |
| v0.7 | v0.1 | Dura | `toast` (deprecado) y los ocho experimentales consumen la misma capa semántica. |
| v0.2 a v0.7 | v0.6 | Blando | `direction` (v0.6) habilita RTL para todos. Ninguna versión anterior bloquea por esto. |

Los bloques propios de v0.1 se construyen sólo con primitivas de v0.1. La navegación móvil del header usa un disclosure propio y no `sheet` (v0.3); el hero no usa `carousel` (v0.6). Cuando esas piezas lleguen, la adopción se decide en el backlog del sitio, no acá.

## Partición de los 68 componentes shadcn/ui

Verificado uno por uno contra `ui.shadcn.com/docs/components`. Cada slug aparece exactamente una vez.

**v0.1 — núcleo publicable (13):** `button`, `input`, `label`, `textarea`, `select`, `checkbox`, `radio-group`, `switch`, `alert`, `card`, `badge`, `separator`, `breadcrumb`.

**v0.1 — bloques compuestos propios (6, no son shadcn):** `site-header`, `hero-banner`, `stat-block`, `callout`, `expander-list`, `section-menu`.

**v0.2 — formularios y entradas (10):** `field`, `form`, `input-group`, `input-otp`, `native-select`, `calendar`, `slider`, `toggle`, `toggle-group`, `button-group`.

**v0.3 — superposiciones y menús (13):** `dialog`, `alert-dialog`, `sheet`, `drawer`, `popover`, `hover-card`, `tooltip`, `dropdown-menu`, `context-menu`, `menubar`, `command`, `combobox`, `date-picker`.

**v0.4 — navegación y estructura (8):** `tabs`, `accordion`, `collapsible`, `navigation-menu`, `pagination`, `sidebar`, `scroll-area`, `resizable`.

**v0.5 — datos y visualización (10):** `table`, `data-table`, `chart`, `progress`, `spinner`, `skeleton`, `avatar`, `empty`, `item`, `kbd`.

**v0.6 — tipografía, código y media (5):** `typography`, `code-block`, `aspect-ratio`, `carousel`, `direction`.

**v0.7 — experimentales de IA y deprecaciones (9):** `attachment`, `bubble`, `marker`, `message`, `message-scroller`, `questionnaire`, `trace`, `toast`, `sonner`.

Dos aclaraciones sobre v0.7, que es el último milestone a propósito:

- **`toast` está deprecado en favor de `sonner`.** Se documenta la deprecación, no se mejora `toast`; `sonner` es el camino de reemplazo y ninguno de los dos se usa en el sitio antes de esa decisión.
- **`attachment`, `bubble`, `marker`, `message`, `message-scroller`, `questionnaire`, `trace` y `sonner` no son primitivas Radix.** Son composiciones recientes de shadcn, sin el contrato de accesibilidad del primitivo original. Van al final, después de todo lo que sí es Radix.

## Convenciones

- **IDs.** `V<versión>-<n>`, versión sin punto: `V01-01` … `V07-09`. Los IDs no se renumeran si un issue se abre o se cierra.
- **Títulos.** `[UPDATE] <resultado observable>`. Un issue, un resultado verificable.
- **Cuerpo en v0.1.** Sólo estas secciones: Alcance, Exclusiones, Aceptación observable, Evidencia esperada, Documentación, Validación.
- **Aceptación.** Verificable por un tercero: qué se ve, qué se mide y qué falla. Nada de "queda lindo" ni "funciona bien".
- **Cada issue de componente entrega:** el archivo del registro (`registry/ui/<slug>.tsx` o `registry/blocks/<slug>/`), su sección en el artboard con el slug como `id`, y sus comprobaciones en el verificador cuando toca contraste.
- **Nombres de archivo:** archivos en inglés (`button.tsx`), prosa y documentación en español. Los slugs no se traducen ni se renombran.
- **Comandos.** El harness de v0.1 fija tres comandos y todos los issues de componente los usan:

| Comando | Qué corre | Se crea en |
| --- | --- | --- |
| `python3 scripts/verify_tokens.py` | Paridad de tokens, contraste WCAG y procedencia de colores del artboard. Sale 0 sólo si todo pasa. | Ya existe |
| `python3 scripts/check_artboard.py` | Cada slug del registro tiene su sección con `id` en `design/system.html`, el HTML no tiene recursos externos ni etiquetas desbalanceadas. | V01-04 |
| `npm run check` | Encadena los pasos disponibles: el verificador de tokens, `scripts/check_artboard.py` (desde V01-04), `npx tsc --noEmit` sobre `registry/` cuando ya hay archivos (desde V01-05) y `npx shadcn@latest build` (desde V01-24). Se detiene en el primero que falla con su código de salida. | V01-03, ampliado en V01-04 y V01-24 |

Un issue de componente no se cierra con `npm run check` en rojo, ni con un chequeo salteado.

## v0.1 — Núcleo publicable

Orden de ejecución: fundaciones (V01-01 a V01-04), primitivas (V01-05 a V01-17), bloques (V01-18 a V01-23), cierre (V01-24 a V01-27). El registro de bloques va después de los bloques porque los empaqueta; el release va último porque congela el resto.

### Fundaciones (4)

#### V01-01 — [UPDATE] Artefactos del design system presentes en el repositorio y verificador en verde

Versión: v0.1 · Milestone M1 · Depende de: nada

**Alcance**
Copiar al repositorio, verbatim y sin reescribir, los artefactos producidos antes de que existiera este repo: `design/tokens.css`, `design/system.md`, `design/system.html`, `docs/bootstrap-to-shadcn.md`, `docs/design-system-brief.md`, `scripts/verify_tokens.py` y `odd/tasks/valencia-toastmasters-design-system.md`, preservando rutas relativas. Registrar el resultado del verificador en el cuerpo del PR.

**Exclusiones**
No se editan valores de token, prosa del brief ni reglas del verificador en este issue. No se mueven archivos de lugar. No se agrega CI (V01-03) ni `package.json` (V01-02).

**Aceptación observable**
1. Los siete archivos existen en las rutas indicadas y su contenido es byte a byte igual al origen: `cmp` devuelve 0 para cada uno.
2. `python3 scripts/verify_tokens.py` sale 0 e imprime `RESULT: all 46 checks passed`.
3. `git status --short` no muestra archivos fuera de esas siete rutas más el `.git` del repo.
4. Si un archivo difiere o el verificador falla, el issue queda abierto con el diff pegado en el PR.

**Evidencia esperada**
Listado de rutas con `wc -l` por archivo, salida completa del verificador con su `RESULT:`, código de salida, y una tabla de `sha256sum` origen/destino por archivo en el PR.

**Documentación**
Ninguna: el brief y el verificador no se tocan en este issue. Las rutas quedan documentadas en el README de adopción (V01-25) y en `docs/preset.md` (V01-02).

**Validación**
`python3 scripts/verify_tokens.py` → exit 0 y `RESULT: all 46 checks passed`. `for f in design/tokens.css design/system.md design/system.html docs/bootstrap-to-shadcn.md docs/design-system-brief.md scripts/verify_tokens.py odd/tasks/valencia-toastmasters-design-system.md; do test -f "$f"; done` → exit 0.

#### V01-02 — [UPDATE] Tokens publicados como preset instalable con `components.json` y `@theme inline`

Versión: v0.1 · Milestone M1 · Depende de: V01-01

**Alcance**
Convertir `design/tokens.css` en un preset consumible por `npx shadcn@latest` sin copiar y pegar. Entregar: `package.json` (nombre y versión `0.1.0`, sin `peerDependencies`), `components.json` con `tailwind.cssVariables: true`, la hoja `preset/tokens.css` con las tres capas actuales (marca, semántica, oscura) más el bloque `@theme inline` que mapea `--color-*` a las variables, y la tabla de equivalencia Tailwind v3 ya documentada. Los valores de token no cambian.

**Exclusiones**
No se agrega build, bundler ni `dist/`. No se crean componentes. No se cambia ningún valor, nombre ni capa de token. El tema oscuro forma parte del contrato (gate G4 cerrado): el preset lo incluye para los dos temas y el verificador lo comprueba en CI.

**Aceptación observable**
1. `components.json` declara `style`, `tailwind.cssVariables: true` y las rutas de `ui`, `lib` y `css`.
2. `preset/tokens.css` contiene las tres capas y el `@theme inline`; cada `--color-<x>` mapea a una variable declarada en la misma hoja.
3. `python3 scripts/verify_tokens.py` sigue saliendo 0 con `all 46 checks passed` y su lectura de paridad apunta a las rutas nuevas sin perder tokens.
4. Un consumidor puede instalar el preset sin `tailwind.config.js`: la documentación muestra el `@import` y el uso de `bg-background` y `text-foreground`.
5. Si un token falta en el preset, el verificador de paridad falla y el issue no se cierra.

**Evidencia esperada**
Diff del preset contra `design/tokens.css` que muestre sólo reubicación y `@theme inline`, salida del verificador, y un ejemplo mínimo de consumo pegado en el PR.

**Documentación**
`docs/preset.md` con instalación, lista de tokens consumibles y la advertencia de G3 (Inter y Source Serif 4 son los sustitutos abiertos; Gotham y Chaparral no se empaquetan).

**Validación**
`npm install` → exit 0. `python3 -c "import json;json.load(open('components.json'))"` → exit 0. `python3 scripts/verify_tokens.py` → exit 0, `RESULT: all 46 checks passed`.

#### V01-03 — [UPDATE] Verificador de tokens ejecutado en CI en cada push y pull request

Versión: v0.1 · Milestone M1 · Depende de: V01-01, V01-02, V01-04

**Alcance**
Workflow de GitHub Actions que corre `python3 scripts/verify_tokens.py` en cada push y pull request, con Python fijado, y falla el check con el código de salida del verificador. Agregar el script `npm run check`, que encadena el verificador, `python3 scripts/check_artboard.py` (V01-04) y, a medida que existan, `npx tsc --noEmit` sobre `registry/` (desde V01-05) y `npx shadcn@latest build` (desde V01-24).

**Exclusiones**
No se modifica la lógica del verificador. No se agregan servicios de cobertura, badges de terceros ni matrices de sistema operativo. No se publica nada.

**Aceptación observable**
1. Un pull request con un token desincronizado entre `tokens.css` y `system.md` deja el check en rojo, y el log muestra la comprobación que falló.
2. Un pull request sin cambios de token deja el check en verde.
3. El workflow no corre en forks sin secretos y no requiere ninguno.
4. `npm run check` corre los pasos disponibles en orden y se detiene en el primero que falla con su código de salida.

**Evidencia esperada**
Enlace a las dos corridas (una roja provocada a propósito en un PR de prueba y su reversión, una verde) y la salida local de `npm run check`.

**Documentación**
Sección "Verificación" en `docs/preset.md` con los comandos y qué cubre cada uno, incluida la aclaración de que el verificador no valida HTML ni foco en navegador.

**Validación**
`npm run check` → exit 0. `gh run list --limit 2` → dos corridas con el estado esperado; la roja incluye el nombre de la comprobación fallida.

#### V01-04 — [UPDATE] Artboard convertido en documentación viva de los componentes publicados

Versión: v0.1 · Milestone M1 · Depende de: V01-01

**Alcance**
Mantener `design/system.html` como documentación viva: una sección por slug con `id` igual al slug, título, descripción de una línea, muestra del componente en claro y en oscuro, y la lista de tokens que consume. Crear `scripts/check_artboard.py` que verifique que cada slug del registro tiene su sección, que el archivo no carga recursos externos y que las etiquetas están balanceadas.

**Exclusiones**
No se migra el artboard a un framework, ni a Storybook, ni a un sitio generado. No se toca la paleta ni los tokens. No se cubren los componentes de versiones posteriores todavía.

**Aceptación observable**
1. `grep -c 'class="component-section"' design/system.html` coincide con la cantidad de slugs publicados en el registro.
2. `scripts/check_artboard.py` sale 0; si se borra el `id` de una sección, sale distinto de 0 y nombra el slug faltante.
3. El archivo sigue sin recursos externos: ninguna etiqueta `link`, `script` o `img` apunta a `http://` o `https://`.
4. La página se abre con doble clic desde el disco y se ve completa sin servidor.

**Evidencia esperada**
Salida de `check_artboard.py`, conteo de secciones, listado de recursos externos (vacío) y una captura por sección en el PR.

**Documentación**
`docs/artboard.md` con cómo se agrega una sección, qué se muestra y por qué no hay framework.

**Validación**
`python3 scripts/check_artboard.py` → exit 0. `python3 scripts/verify_tokens.py` → exit 0, `RESULT: all 46 checks passed` (la procedencia de los 43 colores del artboard tiene que seguir cerrando).

### Primitivas shadcn de v0.1 (13)

#### V01-05 — [UPDATE] Botón con las siete variantes de marca y objetivo táctil de 44 px

Versión: v0.1 · Milestone M1 · Depende de: V01-01, V01-02, V01-04

**Alcance**
`registry/ui/button.tsx` con las variantes `default` (marrón `--primary`), `secondary` (superficie clara), `tertiary` (contorno marrón, relleno blanco, borde 1 px, `min-width: 200px`, etiqueta centrada), `info` (navy), `highlight` (gold con etiqueta tinta), `destructive`, `outline` y `ghost`, más la escala de tamaños, altura mínima de 44 px, foco sólido de 3 px con `--ring` y offset 2 px, y estados hover/active/disabled/`aria-busy`. Sección `#button` en el artboard con la matriz completa en claro y oscuro.

**Exclusiones**
No se implementan `ButtonGroup` ni `ToggleGroup` (v0.2), ni botones icon-only con API nueva. No se usa blanco sobre `--highlight-strong`. No se agrega `asChild` con lógica propia: se usa el de shadcn.

**Aceptación observable**
1. La matriz del artboard muestra las ocho variantes en ambos temas, con el nombre de la variante visible.
2. Ninguna variante usa blanco sobre `--highlight-strong` (1.99:1); `highlight` lleva etiqueta `--foreground` y el verificador comprueba la pareja.
3. La altura renderizada es de al menos 44 px en todas las variantes y tamaños; un botón de 34 px falla la comprobación.
4. El foco es visible sobre blanco, sobre `--muted` y sobre `--primary`, con un único anillo de 3 px.
5. `npm run check` sale 0.

**Evidencia esperada**
Matriz de variantes por tema en el artboard, parejas de contraste nuevas en `verify_tokens.py` con su ratio, salida de `npm run check`, y el alto medido por variante.

**Documentación**
Tabla de variantes en `design/system.md` bajo reglas de componente, con el token de cada una y la prohibición del blanco sobre gold.

**Validación**
`python3 scripts/verify_tokens.py` → exit 0 con las parejas de botón incluidas. `python3 scripts/check_artboard.py` → exit 0. `npm run check` → exit 0.

#### V01-06 — [UPDATE] Input con borde `--input`, foco `--ring` y estado inválido accesible

Versión: v0.1 · Milestone M1 · Depende de: V01-01, V01-02, V01-04

**Alcance**
`registry/ui/input.tsx` sobre el input de shadcn: borde `--input` (nunca `--border`), fondo `--background`, placeholder `--muted-foreground`, foco con anillo `--ring`, estado inválido por `aria-invalid` con borde `--destructive`, `disabled` con `--muted` y altura mínima de 44 px. Sección `#input` en el artboard con los cuatro estados.

**Exclusiones**
No se agrega validación, `FormField`, mensajes de error ni `aria-describedby`: eso es `field` y `form` (v0.2). No se crean inputs de tipo `file` con estilo propio.

**Aceptación observable**
1. El artboard muestra reposo, foco, inválido y deshabilitado, con el nombre del estado.
2. El borde en reposo usa `--input` (3.23:1 sobre blanco y sobre `--muted`); el verificador comprueba ambas parejas.
3. `aria-invalid="true"` cambia el borde a `--destructive` sin quitar el anillo de foco.
4. La altura mínima renderizada es de 44 px y el texto no se corta con `--text-base`.
5. `npm run check` sale 0.

**Evidencia esperada**
Las cuatro capturas del artboard, las parejas de contraste con su ratio y la salida de `npm run check`.

**Documentación**
Fila de `input` en las reglas de componente de `design/system.md`, con la razón por la que el borde no es `--border`.

**Validación**
`python3 scripts/verify_tokens.py` → exit 0. `python3 scripts/check_artboard.py` → exit 0. `npm run check` → exit 0.

#### V01-07 — [UPDATE] Label asociada al control con marcador de obligatorio accesible

Versión: v0.1 · Milestone M1 · Depende de: V01-01, V01-02, V01-04

**Alcance**
`registry/ui/label.tsx` con `--foreground`, peso y tamaño de la escala tipográfica, asociación por `htmlFor` obligatoria, marcador de campo obligatorio visible y anunciado (no sólo color), y variante para controles en fila. Sección `#label` en el artboard.

**Exclusiones**
No se implementan labels flotantes ni animaciones de etiqueta. No se asocia por proximidad visual: si no hay `htmlFor` o `aria-labelledby`, el patrón es inválido.

**Aceptación observable**
1. El artboard muestra label sola, label en fila con checkbox y label con marcador de obligatorio.
2. El marcador de obligatorio no depende sólo del color: incluye texto o `aria-hidden` con texto alterno en el control.
3. Un lector de pantalla anuncia el nombre del control al enfocarlo (probado con una pasada manual y registrado en el PR).
4. `npm run check` sale 0.

**Evidencia esperada**
Secciones del artboard, el marcado del ejemplo de obligatorio y la nota de la pasada con lector de pantalla (herramienta, versión y resultado).

**Documentación**
Regla "asociación explícita de etiqueta" en `design/system.md`.

**Validación**
`python3 scripts/check_artboard.py` → exit 0. `npm run check` → exit 0.

#### V01-08 — [UPDATE] Textarea con altura mínima, redimensión vertical y mismo contrato de borde

Versión: v0.1 · Milestone M1 · Depende de: V01-01, V01-02, V01-04, V01-06

**Alcance**
`registry/ui/textarea.tsx` con la misma capa de borde, foco y estado inválido que `input`, altura mínima de tres líneas, `resize-y` permitido y `resize-x` bloqueado, y `--text-base`. Sección `#textarea` en el artboard.

**Exclusiones**
No hay autosize por JavaScript ni contador de caracteres. No se reimplementa `input`.

**Aceptación observable**
1. El artboard muestra reposo, foco, inválido y deshabilitado, y el texto largo hace scroll interno sin romper el contenedor.
2. La redimensión sólo ocurre en vertical.
3. El borde y el anillo de foco usan los mismos tokens que `input`, comprobado por inspección del archivo y por el verificador.
4. `npm run check` sale 0.

**Evidencia esperada**
Capturas de los cuatro estados, la regla de `resize` y la salida de `npm run check`.

**Documentación**
Fila de `textarea` en las reglas de componente de `design/system.md`.

**Validación**
`python3 scripts/verify_tokens.py` → exit 0. `npm run check` → exit 0.

#### V01-09 — [UPDATE] Select accesible por teclado con las variantes de marca

Versión: v0.1 · Milestone M1 · Depende de: V01-01, V01-02, V01-04

**Alcance**
`registry/ui/select.tsx` (Radix Select) con trigger del mismo alto y borde que `input`, contenido en `--popover` con borde decorativo `--border`, ítem activo en `--accent` con `--accent-foreground`, separador y etiqueta de grupo, navegación completa por teclado y `aria-expanded` gestionado por el primitivo. Sección `#select` en el artboard.

**Exclusiones**
No se implementa `native-select` (v0.2) ni `combobox` (v0.3). No se agrega búsqueda dentro del select.

**Aceptación observable**
1. El artboard muestra select cerrado, abierto, con grupo, con ítem deshabilitado y con valor seleccionado.
2. Se puede recorrer y elegir con flechas, `Enter`, `Esc` y `Home`/`End` sin mouse.
3. El trigger mantiene la altura de 44 px y no cambia de ancho al abrir.
4. `npm run check` sale 0.

**Evidencia esperada**
Capturas de los cinco estados, la secuencia de teclas probada y la salida de `npm run check`.

**Documentación**
Regla de "select no nativo" en `design/system.md`, con la razón de accesibilidad y el caso en que se usará `native-select` en v0.2.

**Validación**
`python3 scripts/check_artboard.py` → exit 0. `npm run check` → exit 0.

#### V01-10 — [UPDATE] Checkbox con estados marcado, indeterminado y foco visible

Versión: v0.1 · Milestone M1 · Depende de: V01-01, V01-02, V01-04, V01-07

**Alcance**
`registry/ui/checkbox.tsx` (Radix) con caja de `--radius-sm`, marcado en `--primary`, borde `--input`, estado indeterminado, estado deshabilitado, área táctil de 44 px aunque el cuadrado sea menor, y foco `--ring`. Sección `#checkbox` en el artboard, con label asociada por `htmlFor`.

**Exclusiones**
No se incluye `radio-group` (V01-11) ni lista de checkboxes con lógica de "seleccionar todo".

**Aceptación observable**
1. El artboard muestra sin marcar, marcado, indeterminado, deshabilitado y con foco.
2. El estado indeterminado se anuncia como `mixed` y no se confunde con marcado.
3. La separación entre el cuadrado y la label es de al menos 8 px y el área táctil es de 44 px.
4. `npm run check` sale 0.

**Evidencia esperada**
Capturas de los cinco estados, el atributo `aria-checked="mixed"` en el ejemplo y la salida de `npm run check`.

**Documentación**
Fila de `checkbox` en las reglas de componente de `design/system.md`.

**Validación**
`python3 scripts/check_artboard.py` → exit 0. `npm run check` → exit 0.

#### V01-11 — [UPDATE] RadioGroup con selección por flechas y etiquetas asociadas

Versión: v0.1 · Milestone M1 · Depende de: V01-01, V01-02, V01-04, V01-07

**Alcance**
`registry/ui/radio-group.tsx` (Radix) con círculo de `--primary`, borde `--input`, grupo siempre con label o `aria-labelledby`, recorrido por flechas, estado deshabilitado por ítem y área táctil de 44 px. Sección `#radio-group` en el artboard.

**Exclusiones**
No se convierte en un grupo con checkboxes. No hay variante visual de tarjeta seleccionable en v0.1.

**Aceptación observable**
1. El artboard muestra grupo en reposo, con una opción elegida, con foco de teclado y con un ítem deshabilitado.
2. Las flechas mueven la selección y el foco juntos; `Tab` sale del grupo con una sola parada.
3. El grupo tiene nombre accesible: sin label ni `aria-labelledby`, el ejemplo del artboard es inválido y no se publica.
4. `npm run check` sale 0.

**Evidencia esperada**
Capturas de los cuatro estados, la secuencia de teclado y el nombre accesible del grupo en el marcado.

**Documentación**
Regla "un grupo de radios, un nombre" en `design/system.md`.

**Validación**
`python3 scripts/check_artboard.py` → exit 0. `npm run check` → exit 0.

#### V01-12 — [UPDATE] Switch con estado anunciado y área táctil de 44 px

Versión: v0.1 · Milestone M1 · Depende de: V01-01, V01-02, V01-04, V01-07

**Alcance**
`registry/ui/switch.tsx` (Radix) con pista en `--primary` cuando está encendido y `--brand-surface-500` cuando está apagado, pulgar con contraste contra la pista, área táctil de 44 px, foco `--ring` y etiqueta asociada. Sección `#switch` en el artboard.

**Exclusiones**
No se usa para acciones que se aplican al instante sin confirmación visible. No reemplaza a checkbox en formularios de envío.

**Aceptación observable**
1. El artboard muestra encendido, apagado, deshabilitado y con foco.
2. El estado se anuncia como `on`/`off` y no depende sólo del color: la posición y el pulgar cambian.
3. El contraste del pulgar contra la pista es de al menos 3:1 en claro y en oscuro; el verificador lo comprueba.
4. `npm run check` sale 0.

**Evidencia esperada**
Capturas de los cuatro estados, los ratios del pulgar y la salida de `npm run check`.

**Documentación**
Fila de `switch` en las reglas de componente de `design/system.md`, con la diferencia de uso frente a `checkbox`.

**Validación**
`python3 scripts/verify_tokens.py` → exit 0 con la pareja del pulgar. `npm run check` → exit 0.

#### V01-13 — [UPDATE] Alert con las cuatro variantes semánticas y contraste auditado

Versión: v0.1 · Milestone M1 · Depende de: V01-01, V01-02, V01-04

**Alcance**
`registry/ui/alert.tsx` con variantes `info` (`--info-surface`/`--info-surface-foreground`), `success` (`--success-surface`/`--success-surface-foreground`), `warning` (`--warning`/`--warning-foreground`) y `destructive` (`--destructive` como borde y como texto sobre superficie clara), más `title` y `description`, icono opcional de `lucide-react` con texto alterno, y `role` correcto según severidad. Sección `#alert` en el artboard.

**Exclusiones**
No hay alertas descartables ni temporizadas. No se agregan variantes fuera de las cuatro. No se usa `sonner` (v0.7) para anuncios persistentes.

**Aceptación observable**
1. El artboard muestra las cuatro variantes en claro y en oscuro.
2. Cada pareja texto/fondo declarada supera 4.5:1 y el verificador la comprueba; `warning` conserva `#fffaba` con `#5e6b74` (5.13:1).
3. La variante `success` usa `#2d5c30` sobre `#dff0d8` y nunca el verde Bootstrap crudo.
4. La variante `destructive` se anuncia con `role="alert"`; las otras tres, con `role="status"`.
5. `npm run check` sale 0.

**Evidencia esperada**
Matriz de las cuatro variantes por tema, ratios por pareja, roles por variante y salida de `npm run check`.

**Documentación**
Tabla de variantes de alerta en `design/system.md` con el token de cada una y el motivo de la derivación de `success`.

**Validación**
`python3 scripts/verify_tokens.py` → exit 0 con las cuatro parejas por tema. `npm run check` → exit 0.

#### V01-14 — [UPDATE] Card sin sombra en reposo y con elevación sólo en hover

Versión: v0.1 · Milestone M1 · Depende de: V01-01, V01-02, V01-04

**Alcance**
`registry/ui/card.tsx` con `Card`, `CardHeader`, `CardTitle`, `CardDescription`, `CardContent` y `CardFooter`; reposo con borde `--border` y sin sombra, hover con `--shadow-card` y desplazamiento de 2 px, `--radius-lg`, y variante `data-variant="navy"` sobre `--info` para los paneles navy del sitio de referencia. Sección `#card` en el artboard con tarjeta simple, con imagen, con acciones y navy.

**Exclusiones**
No se replica la sombra fuerte en reposo ni el `scale(1.03)` del sitio original. No se implementa el carrusel de tarjetas ni las tarjetas circulares de retrato (backlog del sitio).

**Aceptación observable**
1. El artboard muestra los cuatro casos en claro y oscuro y el estado hover con la sombra aplicada.
2. En reposo no hay sombra: el valor computado de `box-shadow` es `none`.
3. El hover no cambia el tamaño del texto ni provoca saltos de layout: sólo sombra y `translateY(-2px)`.
4. La variante navy mantiene 10.80:1 de texto blanco sobre `--info`.
5. `npm run check` sale 0.

**Evidencia esperada**
Capturas de reposo y hover, valores computados de `box-shadow` y `transform`, el ratio de la variante navy y la salida de `npm run check`.

**Documentación**
Fila de `card` en las reglas de componente y la desviación declarada del plan de fidelidad (sombra en hover en vez de reposo).

**Validación**
`python3 scripts/verify_tokens.py` → exit 0. `npm run check` → exit 0.

#### V01-15 — [UPDATE] Badge con variantes default, highlight y outline y etiqueta legible

Versión: v0.1 · Milestone M1 · Depende de: V01-01, V01-02, V01-04

**Alcance**
`registry/ui/badge.tsx` con variantes `default` (marrón), `highlight` (gold con etiqueta tinta) y `outline` (borde `--border`, texto `--foreground`), tamaño compacto con `--text-caption`, y variante de etiqueta en mayúsculas con `--tracking-caps`. Sección `#badge` en el artboard con las tres variantes sueltas y dentro de una card.

**Exclusiones**
No hay badge interactivo ni badge con acción de cierre. No se usa blanco sobre `--highlight-strong`.

**Aceptación observable**
1. El artboard muestra las tres variantes en claro y oscuro, sueltas y en una card.
2. `highlight` da 11.52:1 con tinta y el verificador comprueba la pareja; ninguna variante usa blanco sobre gold.
3. La variante de etiqueta aplica `text-transform: uppercase` con `letter-spacing: 0.08em` y no se usa como cuerpo de texto.
4. `npm run check` sale 0.

**Evidencia esperada**
Capturas por tema y contexto, ratio de `highlight`, y valor computado de `letter-spacing`.

**Documentación**
Fila de `badge` en las reglas de componente, con la regla de mayúsculas sólo en etiquetas cortas.

**Validación**
`python3 scripts/verify_tokens.py` → exit 0. `npm run check` → exit 0.

#### V01-16 — [UPDATE] Separator decorativo con orientación y semántica correctas

Versión: v0.1 · Milestone M1 · Depende de: V01-01, V01-02, V01-04

**Alcance**
`registry/ui/separator.tsx` (Radix) con orientación horizontal y vertical, grosor de 1 px en `--border`, comportamiento puramente decorativo (`decorative` por defecto) y variante semántica con `role="separator"` cuando divide secciones reales. Sección `#separator` en el artboard.

**Exclusiones**
No se usa `--input` para separadores decorativos ni `--border` como borde de control, que es el error inverso y ya está resuelto en `input`.

**Aceptación observable**
1. El artboard muestra separador horizontal, vertical y dentro de una card.
2. El separador decorativo no aparece en el árbol de accesibilidad; el semántico sí, con su orientación.
3. El grosor computado es 1 px y el color es `--border`.
4. `npm run check` sale 0.

**Evidencia esperada**
Capturas de los tres casos y los atributos ARIA del ejemplo semántico.

**Documentación**
Regla "borde decorativo contra borde de control" en `design/system.md`, con la excepción documentada del verificador.

**Validación**
`python3 scripts/check_artboard.py` → exit 0. `npm run check` → exit 0.

#### V01-17 — [UPDATE] Breadcrumb con enlace actual anunciado y tres estados de enlace

Versión: v0.1 · Milestone M1 · Depende de: V01-01, V01-02, V01-04

**Alcance**
`registry/ui/breadcrumb.tsx` con `BreadcrumbList`, `BreadcrumbItem`, `BreadcrumbLink`, `BreadcrumbPage` y `BreadcrumbSeparator`; separador con icono de `lucide-react`, último ítem con `aria-current="page"` y sin enlace, y los tres estados de enlace del sistema (`--link`, `--link-visited`, `--link-hover`). Sección `#breadcrumb` en el artboard, con la miga de una página interior y su versión colapsada en móvil.

**Exclusiones**
No se calcula la ruta automáticamente: el componente recibe los ítems. No se agrega menú de "migas ocultas".

**Aceptación observable**
1. El artboard muestra la miga completa, la versión de dos niveles y la colapsada en ancho móvil.
2. El último ítem no es un enlace y lleva `aria-current="page"`.
3. Los enlaces visitados usan `--link-visited` (6.16:1 sobre blanco) y el verificador comprueba la pareja.
4. El separador es decorativo y no se anuncia.
5. `npm run check` sale 0.

**Evidencia esperada**
Capturas de los tres casos, el atributo `aria-current` en el marcado y los ratios de los tres estados de enlace.

**Documentación**
Fila de `breadcrumb` en las reglas de componente y la nota de que `--link-visited` es una generalización declarada del único `:visited` del sitio de referencia.

**Validación**
`python3 scripts/verify_tokens.py` → exit 0. `npm run check` → exit 0.

### Bloques compuestos propios de v0.1 (6)

#### V01-18 — [UPDATE] SiteHeader con gradiente de marca, navegación por click y buscador visible

Versión: v0.1 · Milestone M1 · Depende de: V01-05, V01-07, V01-06

**Alcance**
`registry/blocks/site-header/` con el header de marca: barra superior marrón `--brand-maroon-600`, gradiente `#892c3b` → `#69212d`, ancho `--container-nav`, sticky con `--z-sticky`, ítems de navegación que abren con click y teclado (nunca por hover), buscador con `Input` y `Button` visible desde `md`, y disclosure móvil propio con `aria-expanded` y foco contenido. Sección `#site-header` en el artboard, en escritorio y en móvil.

**Exclusiones**
No se usa `Sheet` (v0.3) ni `NavigationMenu` (v0.4): el disclosure móvil es propio y la navegación es una lista de enlaces. No se implementa el selector de idioma (v0.3 `combobox`). No se incluye el login ni el carrito del sitio de referencia.

**Aceptación observable**
1. El artboard muestra el header en escritorio, en móvil cerrado y en móvil abierto, en claro y en oscuro.
2. Ningún submenú se abre con hover: sólo click, `Enter`, `Space` o flechas.
3. El header queda fijo al scrollear y no tapa el foco: el elemento enfocado siempre es visible.
4. El disclosure móvil devuelve el foco al botón que lo abrió y se cierra con `Esc`.
5. `npm run check` sale 0.

**Evidencia esperada**
Capturas de los tres estados por tema, la secuencia de teclado del submenú y del disclosure, y la salida de `npm run check`.

**Documentación**
`docs/blocks/site-header.md` con tokens que consume, estados y la razón de la navegación por click.

**Validación**
`python3 scripts/check_artboard.py` → exit 0. `npm run check` → exit 0. `npx shadcn@latest build` → `public/r/site-header.json` presente (el registro se crea en V01-24; este issue sólo deja el bloque listo para empaquetar).

#### V01-19 — [UPDATE] HeroBanner con scrim de marca y CTA en píldora sin autoplay

Versión: v0.1 · Milestone M1 · Depende de: V01-05, V01-14

**Alcance**
`registry/blocks/hero-banner/` con imagen de fondo y scrim `--brand-scrim` (`rgb(0 0 0 / 0.5)`), titular `--text-7xl` con `--leading-tight`, párrafo de apoyo en `--text-lg`, CTA `tertiary` con `--radius-pill` y padding `--space-hero-pad`, y variante sin imagen sobre `--primary`. Un solo slide: sin carrusel. Sección `#hero-banner` en el artboard.

**Exclusiones**
No hay autoplay, slides, puntos ni controles: `carousel` es v0.6 y el hero animado se decide en el backlog del sitio. No se incluyen binarios de imagen: el artboard usa un degradado y un placeholder.

**Aceptación observable**
1. El artboard muestra el hero con imagen (placeholder), sin imagen y en ancho móvil.
2. El texto sobre el scrim supera 4.5:1 en el peor caso de la imagen de prueba; sin imagen, el titular va sobre `--primary` a 10.08:1.
3. El CTA es una píldora con altura de 44 px y no se parte en dos líneas con `--text-lg`.
4. No hay recursos externos ni imágenes de marca en el bloque.
5. `npm run check` sale 0.

**Evidencia esperada**
Capturas de los tres casos por tema, el ratio medido por región del scrim y la salida de `npm run check`.

**Documentación**
`docs/blocks/hero-banner.md` con tokens, el placeholder usado y la nota de que el carrusel queda para v0.6.

**Validación**
`python3 scripts/verify_tokens.py` → exit 0. `npm run check` → exit 0.

#### V01-20 — [UPDATE] StatBlock con cifra destacada y etiqueta alineada a la grilla

Versión: v0.1 · Milestone M1 · Depende de: V01-14

**Alcance**
`registry/blocks/stat-block/` con las dos variantes del sitio de referencia (`stat-block-l` y `-r`): cifra en `--text-7xl` con `--font-display`, etiqueta en `--text-sm` con `--tracking-wide`, filete superior en `--primary`, y disposición en una, dos o tres columnas según `md` y `lg`. Sección `#stat-block` en el artboard.

**Exclusiones**
No hay animación de conteo ni formateo automático de números: el valor entra como texto. No se incluye el fondo navy completo de la sección (`Card data-variant="navy"` cubre ese caso).

**Aceptación observable**
1. El artboard muestra la variante izquierda y la derecha, en una, dos y tres columnas.
2. Con la cifra más larga de ejemplo (`+12.000`), ninguna etiqueta desborda la celda en `md`.
3. La cifra y la etiqueta usan los tokens declarados; no hay tamaños en píxeles sueltos en el archivo.
4. `npm run check` sale 0.

**Evidencia esperada**
Capturas de las tres densidades, el caso de cifra larga y la lista de tokens usados.

**Documentación**
`docs/blocks/stat-block.md` con el mapeo a `.stat-block-l` y `.stat-block-r` del sitio de referencia.

**Validación**
`python3 scripts/check_artboard.py` → exit 0. `npm run check` → exit 0.

#### V01-21 — [UPDATE] Callout con filete de color y las cuatro superficies semánticas

Versión: v0.1 · Milestone M1 · Depende de: V01-05, V01-14

**Alcance**
`registry/blocks/callout/` con filete izquierdo de color, superficie clara, titular y cuerpo, y cuatro variantes alineadas con `alert`: informativa (`--info`), exitosa (`--success-surface-foreground`), advertencia (`--warning-foreground`) y destacada (`--highlight-strong` con tinta). Variante con CTA opcional. Sección `#callout` en el artboard.

**Exclusiones**
No duplica `alert` en comportamiento: el callout es contenido de página, no un mensaje efímero, y no lleva `role` de alerta. No hay callout descartable.

**Aceptación observable**
1. El artboard muestra las cuatro variantes con y sin CTA, en claro y oscuro.
2. Cada variante usa la misma pareja de tokens que su `alert` equivalente y el verificador comprueba las parejas.
3. El filete mide 4 px y no reemplaza al borde de la superficie.
4. `npm run check` sale 0.

**Evidencia esperada**
Matriz de variantes por tema, ratios por pareja y salida de `npm run check`.

**Documentación**
`docs/blocks/callout.md` con la diferencia de uso frente a `alert`.

**Validación**
`python3 scripts/verify_tokens.py` → exit 0. `npm run check` → exit 0.

#### V01-22 — [UPDATE] ExpanderList con disclosure accesible y contenido anidado

Versión: v0.1 · Milestone M1 · Depende de: V01-05, V01-16

**Alcance**
`registry/blocks/expander-list/` con lista de filas expandibles: botón con `aria-expanded` y `aria-controls`, panel asociado por `id`, icono que rota, filas con `--shadow-list` en reposo y `--shadow-list-hover` en hover, y soporte de contenido anidado (listas y párrafos). Sección `#expander-list` en el artboard, colapsada y abierta.

**Exclusiones**
No se usa `accordion` ni `collapsible` (v0.4): es un disclosure propio para v0.1. No hay expansión automática por URL en este issue. No se anima la altura si `prefers-reduced-motion` está activo.

**Aceptación observable**
1. El artboard muestra la lista colapsada, con una fila abierta y con todas abiertas.
2. Cada fila se abre con click, `Enter` y `Space`, y anuncia su estado.
3. Con `prefers-reduced-motion: reduce`, la apertura no anima.
4. El contenido anidado no rompe el ancho de la fila en móvil.
5. `npm run check` sale 0.

**Evidencia esperada**
Capturas de los tres estados, el atributo `aria-expanded` en el marcado y la prueba con la preferencia de movimiento reducido.

**Documentación**
`docs/blocks/expander-list.md` con la nota de que v0.4 incorpora `accordion` y `collapsible` para casos con más lógica.

**Validación**
`python3 scripts/check_artboard.py` → exit 0. `npm run check` → exit 0.

#### V01-23 — [UPDATE] SectionMenu con sección activa anunciada y scroll horizontal en móvil

Versión: v0.1 · Milestone M1 · Depende de: V01-05, V01-16

**Alcance**
`registry/blocks/section-menu/` con la fila de secciones del sitio de referencia (`.secondary-menu` y `Secondary-Menu-Tab`): enlaces con `aria-current="page"` en la sección activa, fondo `--brand-surface-100`, activo con filete `--primary`, scroll horizontal con degradado de corte en móvil y `overflow` accesible por teclado. Sección `#section-menu` en el artboard.

**Exclusiones**
No es `Tabs` (v0.4): son enlaces de navegación, no paneles. No hay estado controlado por JavaScript de scrollspy; el activo entra por prop.

**Aceptación observable**
1. El artboard muestra el menú en escritorio con tres ítems y en móvil con seis ítems con scroll.
2. Sólo un ítem lleva `aria-current="page"`.
3. El scroll horizontal no captura la rueda vertical y se recorre con `Shift` + rueda o con teclado.
4. `npm run check` sale 0.

**Evidencia esperada**
Capturas de escritorio y móvil, el `aria-current` en el marcado y la nota de la prueba de scroll.

**Documentación**
`docs/blocks/section-menu.md` con la diferencia frente a `tabs` (v0.4) y el mapeo a `.secondary-menu`.

**Validación**
`python3 scripts/check_artboard.py` → exit 0. `npm run check` → exit 0.

### Cierre de v0.1 (4)

#### V01-24 — [UPDATE] Registro shadcn publicado con las primitivas y los 6 bloques compuestos

Versión: v0.1 · Milestone M1 · Depende de: V01-05 a V01-23

**Alcance**
`registry.json` en la raíz con un ítem por componente y por bloque: `type: registry:ui` para las primitivas y `type: registry:block` para `site-header`, `hero-banner`, `stat-block`, `callout`, `expander-list` y `section-menu`, con `dependencies`, `registryDependencies` y `files` resueltos. Salida generada en `public/r/*.json` con `npx shadcn@latest build`. `scripts/check_registry.mjs` que valide que cada ítem tenga nombre único, tipo válido, archivos existentes y dependencias declaradas, y que los 6 bloques estén presentes. Publicación del registro estático en el hosting del repo (GitHub Pages o equivalente) con la URL documentada.

**Exclusiones**
No se publica en npm. No hay build de componentes ni `dist/`. No se agregan componentes fuera de los 74 publicados en v0.1.

**Aceptación observable**
1. `npx shadcn@latest build` sale 0 y genera un JSON por ítem en `public/r/`.
2. `node scripts/check_registry.mjs` sale 0; si falta uno de los 6 bloques, sale distinto de 0 y lo nombra.
3. `registry.json` tiene exactamente 19 ítems (13 primitivas + 6 bloques), sin nombres duplicados.
4. `npx shadcn@latest add <url-del-registro>/button.json` instala el botón en un proyecto de prueba limpio y el componente compila.
5. La URL del registro está documentada y responde 200 para cada uno de los 19 JSON.

**Evidencia esperada**
Salida de `shadcn build`, salida de `check_registry.mjs`, listado de `public/r/` con los 19 archivos, y la transcripción del `add` en el proyecto de prueba con su compilación.

**Documentación**
`docs/registry.md` con el formato del ítem, cómo se agrega un componente nuevo, el versionado del registro y la URL pública.

**Validación**
`npx shadcn@latest build` → exit 0. `node scripts/check_registry.mjs` → exit 0. `npm run check` → exit 0.

#### V01-25 — [UPDATE] README de adopción con la posición de licencia y de marca

Versión: v0.1 · Milestone M1 · Depende de: V01-02, V01-24

**Alcance**
`README.md` de adopción: qué instala (`shadcn add` del preset y del registro), requisitos, ejemplo de consumo, cómo se verifica el sistema, y una sección de licencia y marca con la posición explícita: el código de los componentes se distribuye con la licencia del repositorio; los tokens derivan de la identidad visual de Toastmasters International y **no** se relicencian; el club no tiene marca propia; las tipografías canónicas son Inter y Source Serif 4 (OFL) porque no hay licencia para Gotham ni Chaparral (gate G3 cerrado) y ninguna de las originales se empaqueta; y el tema oscuro es parte del contrato de v0.1, verificado en los dos temas (gate G4 cerrado). Enlaza el ADR de V01-26.

**Exclusiones**
No se elige la licencia del código por este medio: el README registra la que el repositorio ya tenga y, si no hay ninguna, deja la decisión abierta con su gate. No se usa la marca Toastmasters para promocionar el paquete.

**Aceptación observable**
1. Un lector nuevo instala el preset y un componente siguiendo sólo el README, en un proyecto limpio, sin preguntar nada.
2. El README declara en una sección propia qué se licencia, qué no y qué fuentes se empaquetan.
3. Si el repositorio no tiene archivo de licencia, el README lo dice y nombra quién decide.
4. El README no afirma que el sistema sea oficial de Toastmasters International.

**Evidencia esperada**
Transcripción de la instalación limpia, enlace a la sección de licencia y marca, y la lista de gates abiertos referenciados.

**Documentación**
El propio `README.md` y `docs/preset.md` actualizado con el enlace de vuelta.

**Validación**
Instalación de punta a punta en un directorio temporal siguiendo el README → exit 0. `grep -n 'Licencia y marca' README.md` → una coincidencia.

#### V01-26 — [UPDATE] ADR de las decisiones de derivación registrado con alternativas

Versión: v0.1 · Milestone M1 · Depende de: V01-01

**Alcance**
`docs/adr/0001-decisiones-de-derivacion.md` que registra, cada una con contexto, decisión, alternativas y consecuencias: las sustituciones por accesibilidad (`--success` `#428442` en lugar de `#5cb85c`, `--input` `#7f8b89` en lugar de `#a9b2b1`, `--border` sólo decorativo, prohibición de blanco sobre `--highlight-strong`, foco sólido de 3 px `#035fc2`); las tipografías canónicas Inter y Source Serif 4 y por qué las originales no se empaquetan (G3); el tema oscuro soportado y por qué se decide así (G4); los breakpoints de Tailwind en lugar de 992/1200 px con su desvío de 3.2 % y 6.7 %; y la separación `secondary` (relleno) contra `tertiary` (contorno) que resuelve el conflicto aparente de `button-secondary`.

**Exclusiones**
No reescribe el brief ni los tokens. No registra decisiones ya cerradas como abiertas. No define la licencia (V01-25).

**Aceptación observable**
1. El ADR existe con estado y fecha, y una sección por decisión con al menos una alternativa descartada y su motivo.
2. Cada afirmación cuantitativa cita el ratio o el valor exacto que ya está en el brief.
3. Las cuatro sustituciones por accesibilidad, las dos decisiones de gate (tipografía canónica por G3, tema oscuro soportado por G4) y los breakpoints están presentes, cada una con sus alternativas; una ausencia hace fallar la revisión.
4. El brief enlaza el ADR desde sus gates y el ADR no contradice ninguna fila de `design/system.md`.

**Evidencia esperada**
Enlace al ADR, tabla de decisión → token → ratio, y la comprobación de que ninguna fila se contradice.

**Documentación**
`docs/adr/0001-decisiones-de-derivacion.md` y el enlace agregado en `docs/design-system-brief.md`.

**Validación**
`ls docs/adr/0001-decisiones-de-derivacion.md` → existe. `grep -c '^## ' docs/adr/0001-decisiones-de-derivacion.md` → al menos 7 secciones (estado y las seis decisiones). `python3 scripts/verify_tokens.py` → exit 0.

#### V01-27 — [UPDATE] Release v0.1.0 publicada con changesets y política semver escrita

Versión: v0.1 · Milestone M1 · Depende de: V01-02, V01-24, V01-25, V01-26

**Alcance**
Changesets configurado (`.changeset/config.json`), política semver escrita en `docs/release.md` y aplicada: **cambiar el valor o el nombre de un token existente es breaking, es decir major**; agregar un componente o un token nuevo es minor; corregir un defecto sin cambiar contratos es patch. Release `v0.1.0`: versión en `package.json`, `CHANGELOG.md` con las entradas del milestone, tag `v0.1.0`, preset y registro publicados en la URL documentada, y `docs/release.md` con el procedimiento.

**Exclusiones**
No se publica en npm si no hay credenciales ni decisión de nombre: el artefacto consumible de v0.1 es el preset y el registro estático. No se sube la versión de nada de v0.2 en este issue. No se reescribe el historial.

**Aceptación observable**
1. `npx changeset status` ve el changeset del release y `package.json` queda en `0.1.0`.
2. `docs/release.md` contiene la regla de que un cambio de token es major, con un ejemplo concreto: cambiar `--primary` de `#772432` a otro valor exige `1.0.0` (o el major siguiente) y una nota de migración.
3. `CHANGELOG.md` lista los cambios del milestone, incluidos el preset, el registro y los 6 bloques.
4. El tag `v0.1.0` apunta al commit de release y la URL del registro responde 200 en esa versión.
5. Un changeset de ejemplo con `patch` sobre un cambio de token es rechazado por la revisión y queda registrado como major.

**Evidencia esperada**
Salida de `changeset status`, `CHANGELOG.md` del release, `git tag --list 'v0.1.0'` con su commit, comprobación HTTP de la URL del registro y el changeset de ejemplo corregido.

**Documentación**
`docs/release.md` y `CHANGELOG.md`; el README de adopción enlaza la política semver.

**Validación**
`npx changeset status --output /tmp/cs.json` → exit 0 con un release de versión `0.1.0`. `git tag --list 'v0.1.0'` → `v0.1.0`. `curl -sI <url>/button.json` → `200`.

## v0.2 — Formularios y entradas

Milestone M2. 10 issues, 10 componentes, ningún bloque propio. Se expanden cuando se planifique la versión.

| ID | Título | Alcance en una línea |
| --- | --- | --- |
| V02-01 | [UPDATE] Field disponible con label, descripción y error asociados | Envoltorio de campo que asocia label, descripción y mensaje por `aria-describedby`, con `aria-invalid` heredado a `input`, `textarea` y `select`. |
| V02-02 | [UPDATE] Form integrado con react-hook-form y zod | `Form`, `FormField`, `FormItem`, `FormMessage` sobre react-hook-form y zod, con el error anunciado al enviar. |
| V02-03 | [UPDATE] InputGroup disponible para addons y acciones dentro del campo | Grupo de input con addons, botón interno y separador, manteniendo el borde `--input` de v0.1. |
| V02-04 | [UPDATE] InputOTP disponible para códigos de verificación | Campo de código por dígitos con pegado completo, navegación por flechas y anuncio del código incompleto. |
| V02-05 | [UPDATE] NativeSelect disponible para listas largas en móvil | Select nativo estilizado, con el mismo alto y borde que `input`, para listas que el Radix Select no debe renderizar en móvil. |
| V02-06 | [UPDATE] Calendar disponible en español con navegación por teclado | Calendario de Radix/react-day-picker con locale `es`, estados de rango, hoy y seleccionado, y navegación completa por teclado. |
| V02-07 | [UPDATE] Slider disponible con valores accesibles | Slider de Radix con una o dos manijas, `aria-valuetext` cuando corresponde y riel en `--primary` sobre `--muted`. |
| V02-08 | [UPDATE] Toggle disponible para acciones de dos estados | Botón de dos estados con `aria-pressed`, estados pressed/unpressed y tamaño táctil de 44 px. |
| V02-09 | [UPDATE] ToggleGroup disponible para opciones excluyentes | Grupo de toggles con selección simple o múltiple, navegación por flechas y un solo tab stop. |
| V02-10 | [UPDATE] ButtonGroup disponible para acciones contiguas | Grupo de botones contiguos que colapsa a una fila con scroll en móvil y preserva el foco visible. |

## v0.3 — Superposiciones y menús

Milestone M3. 13 issues, 13 componentes, ningún bloque propio.

| ID | Título | Alcance en una línea |
| --- | --- | --- |
| V03-01 | [UPDATE] Dialog con foco atrapado y retorno de foco | Diálogo modal de Radix con foco atrapado, cierre con `Esc` y click exterior, y retorno de foco al disparador. |
| V03-02 | [UPDATE] AlertDialog con confirmación destructiva explícita | Confirmación modal no descartable con click exterior, botones de acción y de cancelación ordenados por severidad. |
| V03-03 | [UPDATE] Sheet con panel lateral y `--z-sheet` corregido | Panel lateral de Radix en los cuatro lados, por debajo de los modales (`--z-sheet` 1040 contra `--z-modal` 1050). |
| V03-04 | [UPDATE] Drawer disponible para flujos del pie en móvil | Cajón inferior con arrastre, estados snap y alternativa de botón de cierre para teclado. |
| V03-05 | [UPDATE] Popover con anclaje y descarte correctos | Popover de Radix con anclaje por flechas, descarte por `Esc` y click exterior, y foco devuelto al disparador. |
| V03-06 | [UPDATE] HoverCard con retardo y contenido no esencial | Tarjeta al pasar el puntero con retardo, contenido duplicado en el enlace para teclado y nunca la única vía de información. |
| V03-07 | [UPDATE] Tooltip con `aria-describedby` y sin contenido interactivo | Tooltip de Radix para etiquetas y ayuda breve, sin controles dentro, disponible con foco además de con puntero. |
| V03-08 | [UPDATE] DropdownMenu con navegación por teclado y submenús | Menú de Radix con grupos, checkbox/radio ítems, submenús y navegación completa por teclado. |
| V03-09 | [UPDATE] ContextMenu con alternativa de teclado visible | Menú contextual de Radix, con la misma acción accesible desde un botón visible si es contenido clave. |
| V03-10 | [UPDATE] Menubar con roles de barra de menú y roving tabindex | Barra de menús de Radix con recorrido por flechas y un solo tab stop, para acciones de aplicación. |
| V03-11 | [UPDATE] Command con búsqueda, grupos y atajo de teclado | Paleta de comandos de Radix con filtro, grupos, estado vacío y atajo documentado. |
| V03-12 | [UPDATE] Combobox disponible con búsqueda y teclado | Combobox compuesto sobre `popover` (V03-05) y `command` (V03-11), con filtro, selección múltiple opcional y anuncio de resultados. |
| V03-13 | [UPDATE] DatePicker disponible sobre Calendar y Popover | Campo de fecha que abre `calendar` (V02-06) en `popover` (V03-05), con valor escrito a mano permitido y formato local. |

## v0.4 — Navegación y estructura

Milestone M4. 8 issues, 8 componentes, ningún bloque propio.

| ID | Título | Alcance en una línea |
| --- | --- | --- |
| V04-01 | [UPDATE] Tabs con roles de tablist y panel asociado | Solapas de Radix con `aria-selected`, panel por `id`, flechas y activación por `Enter`, y overflow en móvil. |
| V04-02 | [UPDATE] Accordion con modo simple y múltiple | Acordeón de Radix con animación sujeta a `prefers-reduced-motion` y encabezados con botón, sin `div` clickeable. |
| V04-03 | [UPDATE] Collapsible disponible para disclosure de una sección | Disclosure de Radix que reemplaza al disclosure propio del header y de la lista expandible cuando la lógica crezca. |
| V04-04 | [UPDATE] NavigationMenu con viewport controlado y foco visible | Menú de navegación de Radix con `viewport={false}` para el look de barra, apertura por click y teclado. |
| V04-05 | [UPDATE] Pagination con página actual anunciada y enlaces reales | Paginación con `nav` etiquetado, página actual con `aria-current`, y enlaces que funcionan sin JavaScript. |
| V04-06 | [UPDATE] Sidebar con colapso accesible y estado en teclado | Barra lateral con colapso por botón, estado en `aria-expanded`, y persistencia de la preferencia. |
| V04-07 | [UPDATE] ScrollArea con scroll por teclado y sin trampa de rueda | Área de scroll de Radix que no captura la rueda vertical del documento y se recorre con teclado. |
| V04-08 | [UPDATE] Resizable con separadores enfocables | Paneles redimensionables con separador enfocable, control por flechas y límites declarados. |

## v0.5 — Datos y visualización

Milestone M5. 10 issues, 10 componentes, ningún bloque propio.

| ID | Título | Alcance en una línea |
| --- | --- | --- |
| V05-01 | [UPDATE] Table con encabezados asociados y borde decorativo | Tabla con `thead`/`th` asociados por `scope`, cebra opcional y borde `--border` decorativo. |
| V05-02 | [UPDATE] DataTable con orden y filtro accesibles | Tabla de datos sobre `table` y `tanstack/react-table` con orden anunciado, paginación (V04-05) y patrón de tarjeta bajo `md`. |
| V05-03 | [UPDATE] Chart con series de la paleta y resumen textual | Gráficos con `--chart-1..5`, leyenda visible y resumen de datos en texto para lectores de pantalla. |
| V05-04 | [UPDATE] Progress con `aria-valuetext` cuando el porcentaje no alcanza | Barra de progreso de Radix con valor determinado o indeterminado y texto de valor en los casos que lo necesitan. |
| V05-05 | [UPDATE] Spinner con etiqueta y respeto de movimiento reducido | Indicador de carga con texto para lectores y sin giro cuando `prefers-reduced-motion` está activo. |
| V05-06 | [UPDATE] Skeleton con anuncio de carga sin engaño | Marcador de carga que no simula contenido interactivo y anuncia el estado con texto oculto. |
| V05-07 | [UPDATE] Avatar con imagen alternativa y fallback de iniciales | Avatar con `alt` obligatorio, fallback de iniciales y contraste de la inicial sobre el fondo. |
| V05-08 | [UPDATE] Empty disponible para estados vacíos accionables | Estado vacío con titular, explicación y acción opcional, sin depender sólo del ícono. |
| V05-09 | [UPDATE] Item disponible para filas de listas con acción | Fila de lista con soporte de enlace o botón, estados hover y foco, y separación por `--border`. |
| V05-10 | [UPDATE] Kbd con contraste y semántica de tecla | Representación de tecla con `kbd`, borde `--input` y contraste suficiente en claro y oscuro. |

## v0.6 — Tipografía, código y media

Milestone M6. 5 issues, 5 componentes, ningún bloque propio.

| ID | Título | Alcance en una línea |
| --- | --- | --- |
| V06-01 | [UPDATE] Typography con la escala del sistema y serif editorial reservada | Componentes de prosa con la escala tipográfica y `--font-editorial` sólo en cuerpo largo, con ancho de medida por layout (G5). |
| V06-02 | [UPDATE] CodeBlock con copia, resaltado y contraste de sintaxis | Bloque de código con `--font-mono`, botón de copiar anunciado y tokens de sintaxis por encima de 4.5:1. |
| V06-03 | [UPDATE] AspectRatio disponible para media sin salto de layout | Contenedor de proporción fija que reserva espacio antes de cargar la imagen o el video. |
| V06-04 | [UPDATE] Carousel con autoplay pausable y navegación por teclado | Carrusel de Embla con pausa en foco, hover y `prefers-reduced-motion`, controles reales y anuncio de slide. |
| V06-05 | [UPDATE] Direction habilitado para RTL en los componentes publicados | Soporte de dirección con proveedor de Radix y verificación de al menos un componente de cada milestone anterior. |

## v0.7 — Experimentales de IA y deprecaciones

Milestone M7. 9 issues, 9 componentes, ningún bloque propio. Va último porque ocho de estos slugs no son primitivas Radix sino composiciones recientes de shadcn.

| ID | Título | Alcance en una línea |
| --- | --- | --- |
| V07-01 | [UPDATE] Attachment disponible para adjuntos en conversaciones | Tarjeta de adjunto con tipo, tamaño y acción de quitar, sobre tokens del preset y sin red. |
| V07-02 | [UPDATE] Bubble disponible para mensajes de conversación | Burbuja de mensaje con autor visible para lectores, alineación por rol y contraste por tema. |
| V07-03 | [UPDATE] Marker disponible para referencias dentro de un mensaje | Marca de referencia a una fuente o paso, anunciada como texto y no sólo como color. |
| V07-04 | [UPDATE] Message disponible para el mensaje completo con acciones | Mensaje compuesto con encabezado, cuerpo y acciones, con el foco y el orden de lectura correctos. |
| V07-05 | [UPDATE] MessageScroller disponible para hilos largos navegables | Contenedor de hilo con scroll que no captura la rueda del documento y lleva al último mensaje sin robar foco. |
| V07-06 | [UPDATE] Questionnaire disponible para preguntas guiadas accesibles | Formulario de preguntas sucesivas con progreso, validación por `aria-invalid` y vuelta atrás sin perder respuestas. |
| V07-07 | [UPDATE] Trace disponible para pasos de ejecución legibles | Registro de pasos con estado por texto y color, colapsable y sin depender de animación. |
| V07-08 | [UPDATE] Toast documentado como deprecado en favor de Sonner | Se registra `toast` tal como shadcn lo publica, se documenta su deprecación y la migración a `sonner`; no se mejora ni se usa en nuevas páginas. |
| V07-09 | [UPDATE] Sonner con anuncios no intrusivos y pausa de temporizador | Notificaciones con `sonner`, región viva, cierre accesible y temporizador que se pausa con foco o movimiento reducido. |

## Conteo y verificación

| Milestone | Versión | Issues | Componentes shadcn | Bloques propios |
| --- | --- | --- | --- | --- |
| M1 | v0.1 | 27 | 13 | 6 |
| M2 | v0.2 | 10 | 10 | 0 |
| M3 | v0.3 | 13 | 13 | 0 |
| M4 | v0.4 | 8 | 8 | 0 |
| M5 | v0.5 | 10 | 10 | 0 |
| M6 | v0.6 | 5 | 5 | 0 |
| M7 | v0.7 | 9 | 9 | 0 |
| **Total** | — | **82** | **68** | **6** |

- Comprobación de la partición: 13 + 10 + 13 + 8 + 10 + 5 + 9 = 68.
- Comprobación de unicidad: los 68 slugs son distintos entre sí; ningún componente aparece en dos versiones.
- Comprobación de v0.1: 27 issues = 8 de infraestructura (V01-01 a V01-04 y V01-24 a V01-27) + 13 primitivas (V01-05 a V01-17) + 6 bloques propios (V01-18 a V01-23).
- Los 6 bloques propios no forman parte de los 68: son composiciones con nombre propio, publicadas como `registry:block` en V01-24.

## Decisiones y supuestos

1. **Formato de ID.** `V<versión>-<n>` se escribe con la versión sin punto (`V01-01`), para que el ID sea un token estable y usable como clave. El número es correlativo dentro de la versión y no se reutiliza.
2. **Orden de v0.1.** Los 8 issues de infraestructura se reparten entre el principio (migración, preset, CI, artboard) y el cierre (registro, README, ADR, release) porque el registro empaqueta componentes que todavía no existen y el release congela todo lo anterior. La cifra de 27 se mantiene.
3. **Milestones contra semver.** v0.1 a v0.7 son etiquetas de plan y el concern de cada milestone. La versión publicada la fija la política semver de V01-27: un cambio de token es breaking y publica major, de modo que una versión publicada puede no coincidir con la etiqueta del milestone. El primer release publicado es `0.1.0`.
4. **`combobox` y `date-picker` se movieron a v0.3 por decisión.** Componen `popover` y `command`, así que en v0.2 quedaban bloqueados hasta que v0.3 cerrara. Se movieron completos en lugar de dejar un milestone que no cierra solo: v0.2 queda como entradas Radix puras (10 issues) y v0.3 entrega las superposiciones con sus dos composiciones (13 issues). El total de 68 componentes y de 82 issues no cambia; los IDs afectados se renumeraron a V03-12 y V03-13 y los correlativos de v0.2 se corrieron para no dejar huecos.
5. **Disclosure propio antes de Radix.** `expander-list`, el header móvil y `section-menu` resuelven su interacción en v0.1 sin `collapsible`, `sheet`, `navigation-menu` ni `tabs`. Cuando esas piezas lleguen, la migración es una decisión del backlog del sitio, no de este.
6. **Gestor de paquetes.** Se asume `npm` para los comandos (`npm run check`, `npm install`), por ser el default de Node sin requerir corepack. Si el repositorio adopta `pnpm` en V01-02, los comandos se renombran en ese issue y en la tabla de convenciones.
7. **Nombre del paquete y licencia del código.** No se inventan acá: el nombre se fija en V01-02 y la licencia del código en V01-25 con quien corresponda decidirla. La posición sobre la marca y las tipografías sí queda escrita en V01-25 porque ya está decidida en el brief (gates G1 y G3).
8. **Publicación.** Las issues describen publicación del preset y del registro estático. Publicar en npm queda fuera de v0.1 salvo decisión explícita; el artefacto consumible de v0.1 es el registro servido por URL documentada.
9. **Lo que no se inventó.** No se agregaron componentes fuera de los 68, no se renombró ningún slug y no se cambió ningún valor de `design/tokens.css`.
