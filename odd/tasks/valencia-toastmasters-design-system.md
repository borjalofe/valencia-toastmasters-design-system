# Valencia Toastmasters design system

Objetivo: proponer el sistema de diseño (tokens + mapeo de componentes) de la nueva web de Valencia Toastmasters, con shadcn/ui (Radix) como base y la identidad visual de toastmasters.org como referencia.
Alcance: propuesta de tokens y adaptaciones documentadas. Sin implementación de la web ni del paquete shadcn.

## Specs

- S1: "Quiero crear un sistema de diseño para la nueva web de Valencia Toastmasters."
- S2: "Para ello quiero usar ShadCN UI (radix) como base y adaptarlo a la identidad visual de toastmasters.org (la web oficial de Toastmasters International, organización de la que depende Valencia Toastmasters)."
- S3: "toastmasters.org está creada con Bootstrap 3 y JQuery por lo que entiendo que habrá cosas que sean diferentes e incluso que no tengan correspondencia con ShadCN UI. en esos casos quiero propuestas de adaptación o alternativas en ShadCN UI (radix) que cumplan con la misma función que lo que hay en Bootstrap 3 y JQuery."
- S4: "Para tener una buena visión de la marca, quiero que revises todas las páginas públicas del dominio toastmasters.org y me hagas una propuesta de tokens."

## Tasks

| ID | Spec | Route | Commit |
| --- | --- | --- | --- |
| T1 | S4 | Inline + gentle-ai-explore (background) | n/a (sin repo git) |
| T2 | S1, S4 | Inline | n/a |
| T3 | S2 | Inline | n/a |
| T4 | S3 | Inline | n/a |
| T5 | S1 | Inline | n/a |
| T6 | S1-S4 | Inline | n/a |
| T7 | issue #2 (V01-02) | Inline | issue/2-preset-instalable |

## Log

L1 (usuario, verbatim): "Quiero crear un sistema de diseño para la nueva web de Valencia Toastmasters. Para ello quiero usar ShadCN UI (radix) como base y adaptarlo a la identidad visual de toastmasters.org (la web oficial de Toastmasters International, organización de la que depende Valencia Toastmasters). toastmasters.org está creada con Bootstrap 3 y JQuery por lo que entiendo que habrá cosas que sean diferentes e incluso que no tengan correspondencia con ShadCN UI. en esos casos quiero propuestas de adaptación o alternativas en ShadCN UI (radix) que cumplan con la misma función que lo que hay en Bootstrap 3 y JQuery. Para tener una buena visión de la marca, quiero que revises todas las páginas públicas del dominio toastmasters.org y me hagas una propuesta de tokens."

L2 (decision): root del proyecto = /home/borjalofe/Pro/toastmasters-ds (directorio existente y vacío, sin git). No hay tracker; declaración `tracker: none`.

L3 (decision): stack profile = Next.js App Router (o React SPA) + Tailwind CSS v4 + shadcn/ui sobre Radix. Los tokens se entregan como CSS custom properties (modelo shadcn) con espejo `@theme` de Tailwind v4 y tabla de equivalencia para v3.

L4 (decision): evidencia de marca = capturas de páginas públicas de toastmasters.org con clase E1-E4; los valores no cerrables sin screenshot/computed style quedan como `unknown` con la evidencia que los cerraría.

L5 (evidencia, shadcn/ui v4): contrato de tokens confirmado en docs oficiales (theming.mdx y skills/shadcn/customization.md) vía context7 `/shadcn-ui/ui`: Tailwind v4 con `@import "tailwindcss"`, `@theme inline` mapeando `--color-*` a CSS vars, colores en OKLCH, escala de radios derivada de `--radius` (`--radius-sm` a `--radius-4xl`), y tokens `--sidebar-*` + `--chart-1..5`. Convención `name` / `name-foreground`.

L6 (incógnita a nombrar en el brief): (a) capa de marca local de Valencia Toastmasters (¿identidad propia o solo la del club dentro de la marca madre?); (b) licencia de las tipografías del sitio, que bloquea el bundling y exige sustituto abierto con declaración de gate.

L7 (evidencia de cierre T2-T6): entregables escritos y verificados.
- `design/tokens.css` (445 líneas): capa de marca E1, capa semántica shadcn, capa oscura soportada (G4 cerrado), `@theme inline` con breakpoints, tipografía, espacio, radios, sombras, movimiento y z-index.
- `design/system.md` (216 líneas): tabla de tokens con fuente y clase de evidencia por fila.
- `design/system.html` (444 líneas): artboard autocontenido, sin recursos externos, 37 atributos ARIA, `prefers-reduced-motion` respetado.
- `docs/bootstrap-to-shadcn.md` (78 líneas): mapeo Bootstrap 3 + jQuery a shadcn/Radix con adaptaciones y deuda que no se traslada.
- `docs/design-system-brief.md` (163 líneas): las 9 secciones del contrato de `plan-design-extract`.
- `scripts/verify_tokens.py` (264 líneas): paridad de tokens bidireccional, 34 parejas de contraste, excepción del borde decorativo y procedencia de los 43 colores del artboard. `RESULT: all 39 checks passed`, exit 0.

L8 (brecha declarada, no cerrada): S4 pidió revisar todas las páginas públicas. Se capturaron 12 de 31 rutas conocidas y `/sitemap.xml` no se procesó (respuesta mayor a 5 MB). Queda como gate G7 en el brief; no se declara S4 completo.

L9 (verificación estructural): HTML sin etiquetas desbalanceadas, cero recursos externos, todos los artefactos referenciados por el brief existen, 9 secciones presentes. No verificado: render real en navegador, foco en navegador y fidelidad visual contra el sitio original.

L10 (decisiones del usuario y pasada de evidencia dirigida): el club no tiene marca propia y hereda la de Toastmasters International (G1 cerrado); el sistema se base en las 7 familias de plantilla identificadas y las rutas interiores no capturadas no se persiguen (G7 cerrado). Para las dos incógnitas se descargó el CSS real del sitio (10 hojas, 439 KB) en lugar de inferir:
- `:visited` existe una sola vez en todo el CSS: `Site.css .login-container footer a:visited { color: #005DC9 }`. Nuevo token `--link-visited` (6.16:1 en blanco, 5.65:1 en `#f5f5f5`), generalizado más allá del pie del login con inferencia declarada.
- `.btn-secondary` (Site.css) y `.button-secondary` (main.css) son clases distintas, no un conflicto de orden de carga. `Site.css` = relleno `#dcb33b` con etiqueta negra (10.55:1) y hover blanco sobre `#F2DF74` = 1.35:1, que falla; queda como `secondary`. `main.css` = píldora contorneada, blanco con borde y etiqueta marrón, `min-width: 200px`, `padding: 10px 0`; queda como `tertiary` con tokens propios.
- Corrección de registro: el resumen anterior decía que `main.css .button-secondary` era blanco sobre `#772432`. Es lo contrario: relleno blanco con etiqueta marrón. Corregido en tokens, system.md y brief.
- Corrección del foco: `main.css a:focus-visible` declara `4px dashed black` y en la línea siguiente `3px solid #035FC2`, que lo pisa. El foco vivo es sólido a 3 px. `--ring` pasa de `#0248c2` a `#035fc2` (6.14:1) y la base usa 3 px: G2 se cierra sin desviación.
- Verificador ampliado a 46 comprobaciones (link-visited en claro y oscuro, tertiary etiqueta y borde, en ambos temas). `RESULT: all 46 checks passed`, exit 0.

L11 (gates G3 y G4 cerrados por decisión del usuario):
- **G3, tipografías.** No hay licencia para Gotham A/B ni Chaparral Pro: son familias comerciales de Adobe Fonts servidas con kits de cliente (`ikt8amp.js`, `lmg8bcx`) que no se pueden empaquetar ni redistribuir. Inter y Source Serif 4 pasan a ser la tipografía canónica del sistema, no un sustituto provisional. Las originales quedan sólo como fallback nominal en la pila; no se carga kit, no se sirve webfont y no se empaqueta ningún binario. Consecuencia documentada en `design/tokens.css`, `design/system.md`, el brief y el ADR previsto en V01-26.
- **G4, tema oscuro.** La capa `.dark` entra en el contrato de v0.1: se audita con los mismos umbrales de contraste que el tema claro y ningún componente se acepta verificado en un solo tema. Sigue siendo decisión de diseño y no evidencia, porque el sitio de referencia no tiene tema oscuro; así queda escrito en tokens, system.md, artboard y brief.
- Sin cambios de valores de token: el verificador sigue en 46/46 y el alcance del backlog no se mueve (82 issues, 68 componentes).

L12 (ejecución del issue #1 / V01-01): los siete artefactos ya están en el repositorio y el verificador está en verde; no hubo copia ni reescritura. Desviación declarada sobre la aceptación 1 del issue: el directorio de origen `/home/borjalofe/Pro/toastmasters-ds` quedó en el estado previo a L10 y L11, así que copiarlo verbatim habría revertido las correcciones de G2, G3, G4 y del registro de `button-secondary`. El repositorio es superconjunto estricto: dos archivos son idénticos byte a byte (`docs/bootstrap-to-shadcn.md`, `scripts/verify_tokens.py`) y los cinco restantes sólo agregan o corrigen las líneas de L10/L11. Evidencia: `python3 scripts/verify_tokens.py` → exit 0, `RESULT: all 46 checks passed`; `wc -l` de los siete archivos (1737 líneas en total) y `sha256sum` por archivo en el PR. `git status --short` queda vacío tras el commit del comprobante de publicación del backlog, que era el único estado sucio heredado.

L13 (issue #2 / V01-02, preset instalable). Decisión de estructura: `preset/tokens.css` pasa a ser la hoja canónica y `design/tokens.css` queda como importador de 13 líneas sin ningún token propio, para que los bytes que audita el verificador sean los que instala un consumidor y no haya dos copias que se separen. La reubicación es pura: `git show main:design/tokens.css | cmp - preset/tokens.css` → idéntico, 480 líneas, 0 cambios de contenido.
- Verificador repointado a la ruta nueva. RED observado antes de mover (`FileNotFoundError: preset/tokens.css`, exit 1) y GREEN después (`RESULT: all 46 checks passed`, exit 0). El conteo de 46 no cambia: sólo cambian las rutas y las etiquetas que las nombran.
- Aceptación 2 comprobada por script: 70 mapeos `--color-*` dentro de `@theme inline`, 0 sin resolver contra una variable declarada en la misma hoja; las capas 1, 2, 3 y el puente están.
- Aceptación 4 comprobada con un build real, no con prosa: en un directorio temporal se instalaron `tailwindcss` (v4.3.5), `@tailwindcss/cli` y `shadcn`, se copió sólo `preset/tokens.css` y un `globals.css` con `@import "./tokens.css"` — sin `tailwind.config.js`. El build salió 0 y generó `.bg-background`, `.text-foreground`, `.bg-primary`, `.text-primary-foreground`, `.text-muted-foreground` y la variante `.dark\:bg-background` (12 637 bytes de salida).
- Aceptación 5 comprobada con un RED provocado: al borrar `--primary:` del preset el verificador falla con `FAIL 1 documented token(s) missing from preset/tokens.css: --primary` y dos parejas sin resolver, `RESULT: 3 failure(s) out of 43 checks`, exit 1. Restaurado byte a byte y verificado en 46/46.
- Entregables: `package.json` (`valencia-toastmasters-design-system` 0.1.0, sin `peerDependencies`), `components.json` (`style: new-york`, `tailwind.cssVariables: true`, `config: ""`, `css: preset/tokens.css`, `ui: @/registry/ui`, `lib: @/lib`), `docs/preset.md`, `.gitignore` y `package-lock.json` sin dependencias.
- Punteros corregidos para que la fuente de verdad no mienta: `design/system.md`, `design/system.html` (comentario y pie) y `docs/design-system-brief.md`, donde además el conteo decía 39 comprobaciones en una línea y 46 en otra; queda 46 en ambas.
- Sin cambios de valor, nombre ni capa de token. Sin build, sin bundler, sin `dist/`, sin componentes.

L13 bis (corte de revisión). El contador marca 1113 líneas porque la reubicación entra como 480 borradas más 480 agregadas: 960 de esas líneas son contenido idéntico movido de sitio, comprobable con `git show main:design/tokens.css | cmp - preset/tokens.css`. La superficie realmente escrita es de ~150 líneas (docs/preset.md 81, components.json 21, script 17, package.json 9, punteros documentales 8, .gitignore 2, bitácora 4). No se parte en PRs encadenados: el cambio es una sola unidad —hoja canónica, shim, manifiestos y punteros— y partirla dejaría una PR con los docs apuntando a una ruta inexistente.

L14 (issue #3 / V01-03, verificador en CI). Entrega: `.github/workflows/verify-tokens.yml` (push y pull request, Python 3.12 fijado, `permissions: contents: read`, sin secretos ni matriz de sistema operativo), `scripts/check.sh` y `npm run check`.
- `scripts/check.sh` encadena el verificador, `check_artboard.py` (V01-04), `tsc --noEmit` sobre `registry/` (V01-05) y `shadcn build` (V01-24). Cada paso imprime su nombre; el encadenado se detiene en el primero que falla con su propio código de salida; un paso sin insumos se saltea con aviso visible, así saltear nunca se ve como pasar. `set -eu` propaga el código.
- RED local observado: al borrar la fila `--ring` de `design/system.md`, `npm run check` sale 1, imprime `FAIL 1 token(s) declared but undocumented: --ring`, `RESULT: 1 failure(s) out of 45 checks` y se detiene ahí —no aparecen los pasos de artboard, tipos ni registro, ni la línea final de paso completo. Restaurado byte a byte: exit 0.
- La paridad del verificador es por nombre en ambas direcciones, no por valor: cambiar `--primary-foreground` de `#ffffff` a `#fffffe` no la hace fallar. La desincronización que el issue pide provocar es de nombre, y así se provocó.
- Se atiende R2-001/R3-002 de la revisión de #2 sin tocar el verificador: el comentario del shim ahora nombra el modo de falla real (deriva sin auditar en una ruta todavía consumida) en lugar de atribuirle al chequeo de paridad una guarda que no tiene. R3-001 —el shim fuera de la superficie auditada— queda abierto: pediría una aserción nueva y el alcance de #3 excluye cambiar la lógica del verificador.
- No se toca la lógica del verificador, no se agregan servicios de cobertura ni badges, no se publica nada.

L15 (issue #3, test de la cadena). La verificación independiente dio PASS en los cuatro criterios y observó un hueco: nada en el repositorio fijaba la propagación del código de salida, así que un `check.sh` que siguiera tras una falla habría pasado desapercibido. Se agrega `scripts/check_chain_test.sh`: corre la cadena en verde, desincroniza `--ring`, exige `exit 1` con la línea `FAIL` exacta y sin los pasos posteriores ni la línea de paso completo, restaura `design/system.md` byte a byte y revisa los estáticos del workflow (sin `secrets.`, sin `matrix:`, con `contents: read`). CI lo corre como segundo paso.
- Con la cadena rota a propósito (`set -eu` → `set -u` en `check.sh`) el test falla, así que el test discrimina; restaurado, pasa. Árbol limpio después de cada corrida.
- La verificación independiente no tenía red: los runs 49145498394 y 49145788969 los observé yo con `gh run watch`, y su contenido coincide con la reproducción local que él hizo.

L16 (issue #3, desenlace de la revisión nativa). `assess` con rango commiteado (`--base-ref 505ab67dac1527488b84556fb45340002734c422`, `--committed-only`) dio `nativeRisk: high`, `reviewDue: true`, 7 rutas y 168 líneas. La revisión se detuvo dos veces por la misma falla de transporte del proveedor: el revisor `nan/glm5.3-flash` gastó 44 121 tokens de razonamiento y 0 de texto, y cortó por `stopReason: length` antes de emitir veredicto para `review-reliability` (`pi-host-relay-transport-failure`, linaje `review-0b1a5befea864eba`). STATUS reofreció el grupo completo (2 ejecuciones por `pi_host_relay`) y el humano decidió no reintentar: la revisión se informa como no disponible y el linaje queda sin cerrar, con la autoridad sin quemar. Es el mismo comportamiento que ya había aparecido en el issue #2, donde un reintento autorizado sí terminó en aprobación; no es un hallazgo sobre el candidato y no cambia el veredicto del verificador independiente (PASS en los 4 criterios).

L17 (issue #4, artboard como documentación viva). El registro no publica ninguna primitiva todavía: las entrega V01-05 a V01-17 y los bloques V01-18 a V01-23, cada una con su archivo y su sección `#<slug>`. Por eso el issue entrega el mecanismo y la prueba que lo hace morder desde la primera, no secciones inventadas: crear secciones hoy daría `grep -c 'class="component-section"'` = 0 frente a 0 slugs publicados, y cualquier sección adelantada documentaría un componente que no existe.

- `scripts/check_artboard.py`: tres comprobaciones. Cobertura (cada slug publicado tiene su sección, sin duplicados y sin secciones huérfanas), forma de sección (título, descripción de una línea con texto, muestra `data-theme="light"`, muestra `data-theme="dark"`, lista `ul.component-tokens` con nombres `--token`) y archivo autocontenido (sin `link`/`script`/`img` a `http(s)://`, sin `url()` remoto, etiquetas cerradas en orden). Los slugs salen del disco: `registry/ui/<slug>.tsx`, `registry/blocks/<slug>/*.tsx` y los `items[].name` de `registry.json` desde V01-24. Salida al estilo del verificador de tokens: `RESULT: all 8 checks passed` hoy.
- `scripts/check_artboard_test.sh`: diez casos sobre árboles de prueba en `mktemp -d`. Árbol real verde, registro vacío verde con `published slugs: 0`, sección completa verde, y rojo nombrando el slug cuando falta el `id`, cuando la sección documenta un slug sin publicar, cuando falta la lista de tokens, cuando falta la muestra oscura, cuando hay un `script` remoto y cuando queda una etiqueta sin cerrar. Discriminación comprobada: anular el cálculo de slugs faltantes en el chequeo hace fallar la prueba, y el archivo se restauró byte a byte.
- `design/system.html`: sólo un comentario que describe la forma de la sección. La primera versión del comentario contenía el literal `class="component-section"` y ensuciaba el `grep -c` del criterio 1; se reescribió para no contenerlo. El archivo sigue en 43 colores inline y los 46 checks del verificador siguen cerrando.
- `.github/workflows/verify-tokens.yml`: nombre del workflow y del job pasan a "Verify design system" / "Design system checks", y se agregan los pasos del chequeo del artboard y de su prueba. Sigue sin secretos, sin matriz de SO y con `permissions: contents: read`.
- `docs/artboard.md`: qué significa viva, estado actual, cómo se agrega una sección con el bloque exacto, de dónde salen los slugs, qué comprueba el chequeo, por qué no hay framework y qué no hace.
- Evidencia observada: `python3 scripts/check_artboard.py` → `RESULT: all 8 checks passed`; `python3 scripts/verify_tokens.py` → `RESULT: all 46 checks passed`; `sh scripts/check_artboard_test.sh` → los diez casos; `sh scripts/check_chain_test.sh` → `OK check chain`; `npm run check` → exit 0 con el paso `artboard` ejecutado y los dos que faltan salteados con aviso. Recursos externos: vacío. Secciones: 0, y por eso no hay capturas por sección en la PR.
- Slices de commits, tres por debajo de las ~400 líneas: el chequeo (308), su prueba con el encadenado en CI (174) y la documentación con este registro (139).

L18 (issue #4, verificación independiente y lo que encontró). El verificador independiente dio PASS en los cuatro criterios con evidencia observada, no leída, y encontró siete defectos que ningún criterio convertía en fallo. Tres rompían la garantía central del issue —que la página se abra completa sin servidor—, así que se cierran antes de publicar:

- `REMOTE_URL` exigía esquema, así que una imagen protocol-relative (`//cdn…`) pasaba. Ahora detecta `//` y el chequeo recorre **todos** los atributos de **todos** los elementos, salvo `xmlns`, que es un identificador y no un recurso.
- `CSS_URL` sólo miraba `url(`, así que `@import "https://…"` —la forma normal de traer una tipografía— pasaba entera. Ahora cubre `@import` y `url()` con o sin esquema.
- `REMOTE_TAGS` era un conjunto de tres etiquetas, así que `<iframe src="https://…">` pasaba. Se elimina el conjunto: no queda lista que mantener ni etiqueta que olvidar.
- El mensaje decía «has a one-line description» pero nunca contaba líneas; el chequeo exige texto, así que ahora dice `has a description with text` y el contrato de una línea queda del lado de quien escribe.
- Con el `id` ausente, la comprobación de cobertura sumaba un huérfano con slug vacío (`section(s) documenting unpublished slug(s): `). La lista de documentados ahora excluye los vacíos, y el caso queda reportado una vez, por su propio mensaje.
- Una etiqueta de cierre de un elemento vacío (`</br>`) se ignoraba en silencio; ahora se reporta.
- La muestra se reconoce por el atributo `data-theme` en cualquier elemento, no en un contenedor concreto: se deja permisivo a propósito y se documenta en `docs/artboard.md`, porque el chequeo no compara el marcado interno contra el componente.

Tres casos nuevos en `scripts/check_artboard_test.sh` (13 en total): `@import` remoto, recurso protocol-relative y `iframe` externo. Discriminación comprobada por mutación en una copia descartable: volver `CSS_URL` a la forma con esquema hace fallar el caso del `@import`, y volver `REMOTE_URL` a exigir esquema hace fallar el protocol-relative; el archivo se restauró y `cmp -s` lo confirma.

Lo que el verificador dejó como advertencia y no se toca: el chequeo cuenta elementos `section` mientras `grep -c` cuenta líneas —coinciden mientras haya una sección por línea—; y la unión de fuentes de slugs asume que `items[].name` de `registry.json` coincide con el nombre de archivo, algo que recién se puede comparar cuando V01-24 publique el registro.

Evidencia: `python3 scripts/check_artboard.py` → `RESULT: all 8 checks passed`; `sh scripts/check_artboard_test.sh` → 13 casos, exit 0; `python3 scripts/verify_tokens.py` → `RESULT: all 46 checks passed`; `sh scripts/check_chain_test.sh` → `OK check chain`; `npm run check` → exit 0 con el paso `artboard` ejecutado.

La revisión nativa de este candidato volvió a fallar igual que en V01-03: el revisor `nan/glm5.3-flash` agotó 45 029 tokens de razonamiento sin emitir texto (`stopReason: length`) para `review-reliability`, linaje `review-26c38e4057fbdf27`, transporte `pi_host_relay`. No hubo reintento: es el mismo desbordamiento del perfil de sesión, no un hallazgo sobre el candidato, y la disposición humana anterior fue no reintentar. La revisión se informa como no disponible y el linaje queda abierto y sin quemar.

Slices de commits del issue #4, cuatro por debajo de las ~400 líneas: el chequeo (308), su prueba con el encadenado en CI (172), la documentación (151) y este cierre de defectos (120). CI verde sobre `4351db8` en las carreras 49177711046 (push) y 49177714900 (pull_request), con los pasos `Check the artboard` y `Test the artboard check` en verde.

L19 (issue #4, desenlace de la revisión nativa del HEAD final). Cuarto desbordamiento idéntico del mismo perfil, y disposición humana explícita: cerrar sin revisión y mergear #86.

- Sobre el HEAD anterior (`b05e544`) la revisión se intentó una vez y falló con 45 029 tokens de razonamiento y cero texto en `review-reliability`, linaje `review-26c38e4057fbdf27`.
- Sobre el HEAD final (`231234e`, target `sha256:32b7e6676a95bfc8469af6a2d109f6b67a4d467b645cc18f519414e1b1a3fba5`) se abrió el linaje `review-061d79cdeb369720` con lentes `review-risk` y `review-reliability`, se relató el pronóstico de costo —transporte `pi_host_relay`, dos ejecuciones— y se corrió con autorización explícita. Volvió a fallar igual: 46 309 tokens de razonamiento, cero texto, `stopReason: length`. STATUS reofreció el mismo grupo y no se reintentó.
- La causa es del perfil de sesión, no del candidato: el proveedor indica la ruta —otro modelo revisor o menos esfuerzo de razonamiento— y ninguna de las dos la decide el agente. Las cuatro apariciones fueron todas en `review-reliability`, nunca en `review-risk`.
- Por eso la revisión de V01-04 se informa como **no disponible**, no como aprobada ni como rechazada. El linaje queda abierto y sin quemar. Lo que sí existe es verificación independiente (L18) con PASS en los cuatro criterios y siete defectos encontrados, seis de ellos cerrados en `4351db8`.
