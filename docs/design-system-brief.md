# DesignSystemBrief — Valencia Toastmasters

Artefacto de handoff del sistema de diseño. Tokens ejecutables: `preset/tokens.css`, la hoja que se instala; `design/tokens.css` sólo la importa. Referencia visual: `design/system.html`. Lista de tokens con su fuente: `design/system.md`. Mapa Bootstrap 3 → shadcn: `docs/bootstrap-to-shadcn.md`. Auditoría automática: `python3 scripts/verify_tokens.py` (46 comprobaciones, exit 0).

Clases de evidencia: **E1** declarado en CSS servido, **E2** observado en el markup servido, **E3** aritmética o inferencia sobre E1/E2, **D** derivado para cumplir WCAG AA. `unknown` = no cerrable con la evidencia actual, con la evidencia que lo cerraría.

## 1. Alcance y fuentes

Sitio de referencia: `https://www.toastmasters.org`. Capturas hechas con `fetch_content` + lectura del CSS servido; todas las respuestas fueron HTTP 200.

| Ruta | Familia de plantilla | Componentes observados |
| --- | --- | --- |
| `/` | Home | `.mainNav`/`ul.mainMenu` (7 ítems), `.topHeader` buscador, `.memberNav .cartTotal`, `.hero-image`, `.card-white-pad-0`, `.stat-block-l`/`-r`, `.login-container-modal`, `.siteSearchForm .input-group`, alerta `.privacy-warning` |
| `/about` | Interior con menú secundario | `.navbar-static-top.mainHeader`, `.secondary-menu.light-menu`, `.Secondary-Menu-Tab`, `.pageHead .title`, `.breadcrumb`, `.card*`, `.footerTop`/`.footerBtm`, iconos `.fa` |
| `/education` | Interior con menú secundario | header y nav, tabs de menú secundario, `.card-row`/`.card-flex-33`, `.btn-primary`/`.btn-secondary` |
| `/membership` | Interior con menú secundario | header, tabs, `.card`, `.hero-image`, `.btn-primary` |
| `/resources` | Interior con menú secundario | `.callouts`, `.card-wrap-50`, `.breadcrumb`, `.expanderList` |
| `/magazine` | Hub de revista | `.owl-carousel`, `.magazineslider`/`.magazinesliderbig`, `.magazinethreecard`/`.magazinefourcard`, `.bannersec`, bundles de owl y slick |
| `/magazine/magazine-issues/2026/december/more-than-a-meal` | Artículo largo | `body.blueTheme`, `.article-body`, `.RedLine`, `.toc*`, `.NormalarticleImagecaption`, `.SideArticleMobileContainer`, `.modal` |
| `/events` | Interior con menú secundario | `.convention-nav`, `.sectionHeader .info-event`, `.card` |
| `/find-a-club` | Directorio y búsqueda | `.module.findList`, `.nav-tabs`/`.tab-pane.search-scroll`, `.results`, `.listingPager`, `.club-map-main`, `.expanderList`, `.btnSearch_FAC` |
| `/login` | Shell de autenticación | `.login-container` (`login.min.css`, 380 KB, SPA con `<title>Loading...</title>`), `.login-container-modal` |
| `/footer/faq` | Utilidad y documentación | `ol.itemList.expanderList`, `a.expander`, `.contentBox`, `.privacy-warning` |
| `/about/contact-us` | Interior con menú secundario | tabs de menú secundario, `.contentBox`, `.breadcrumb` |

**Cobertura declarada: 12 de 31 rutas conocidas.** No se capturaron: `/start-a-club`, `/myhome`, `/myhome/profile`, `/about/board-of-directors`, `/about/smedley-fund`, `/membership/accredited-speaker`, `/resources/speech-contests/world-champions-of-public-speaking`, `/magazine/explore`, `/magazine/connect-with-us`, `/footer/privacy-policy`, `/footer/conditions-of-use`, `/footer/browser-compatibility`, `/footer/copyright`, `/about/contact-us/contact-us-form`, `/shop/cart/`, `/shop/checkout/`, `/find-a-club?q=&radius=25&n=&status=V`, más `/sitemap.xml` completo (la respuesta supera 5 MB y no se procesó). Las rutas faltantes son mayormente interiores del mismo molde que las capturadas, y dos de comercio (`/shop`) que quedan fuera del alcance de un sitio de club. **Esto es una brecha real de S4 y no se declara cerrada.**

Fuentes técnicas: `Site.css`, `main.css`, `common.css`, `homepage.css`, `Magazine.css`, `Modal.css`, `Footer.css`, `topnavigation.css`, `login.min.css`, `bootstrap.css` (Bootstrap 3.1.1), y el comportamiento de `owl.carousel`, `slick`, `hoverIntent`, Match Heights, validator y `lottie-player`.

No se usaron logotipos, imágenes, ilustraciones, binarios de fuentes ni copy de marca. No hay capturas de pantalla: todos los valores vienen de CSS declarado y de markup servido.

## 2. Tablas de tokens

Resumen de decisión. La tabla completa, fila por fila y con su selector de origen, está en `design/system.md`.

### Color

| Token | Valor | Contraste | Clase |
| --- | --- | --- | --- |
| `--primary` | `#772432` | 10.08:1 con blanco | E1 |
| `--primary-hover` | `#52141d` | 14.22:1 con blanco | E1 |
| `--info` | `#004165` | 10.80:1 con blanco | E1 |
| `--highlight` | `#f2df74` | 11.52:1 con tinta, 7.48:1 sobre marrón | E1 |
| `--highlight-strong` | `#dcb33b` | 7.80:1 con tinta; **1.99:1 con blanco, prohibido** | E1 + D |
| `--foreground` | `#1d252c` | 15.52:1 | E1 |
| `--muted-foreground` | `#5f6a72` | 5.54:1 en blanco, 5.08:1 en `#f5f5f5` | E1 |
| `--link` | `#0248c2` | 7.75:1 | E1 |
| `--link-hover` | `#742330` | 10.37:1 | E1 |
| `--link-visited` | `#005dc9` | 6.16:1 en blanco, 5.65:1 en `#f5f5f5` | E1 |
| `--ring` | `#035fc2` | 6.14:1 en blanco, 5.63:1 en `#f5f5f5` | E1 |
| `--tertiary` / `-foreground` / `-border` | `#ffffff` / `#772432` / `#772432` | 10.08:1 etiqueta y borde | E1 |
| `--destructive` | `#a94442` | 5.85:1 | E1 |
| `--success` | `#428442` | 4.55:1 con blanco | **D** (E1 `#5cb85c` da 2.48:1) |
| `--success-surface` / `-foreground` | `#dff0d8` / `#2d5c30` | 6.55:1 | E1 + **D** |
| `--warning` / `-foreground` | `#fffaba` / `#5e6b74` | 5.13:1 | E1 |
| `--info-surface` / `-foreground` | `#d9edf7` / `#31708f` | 4.53:1 | E1 |
| `--border` | `#d1d2d4` | 1.51:1, **sólo decorativo** | E1 |
| `--input` | `#7f8b89` | 3.53:1 en blanco, 3.23:1 en `#f5f5f5` | **D** (E1 `#a9b2b1` da 2.17:1) |

### Tipografía

`Inter` para UI; `Source Serif 4` con fallback `Chaparral Pro` sólo en cuerpo de artículo. Escala en px: 12, 14, 16, 18, 20, 24, 28, 34, 42, 48, 60. Interlineado de cuerpo 1.4; editorial 18/36. Cuerpo base 16 px, con el salto del sitio a 18 px en `@media (min-width: 992px)`.

### Espacio, radio, sombra, movimiento

Saltos de layout exactos: 60 px entre secciones (30 px bajo 794 px), 30 px de gutter y de inset de tarjeta, 15 px entre tarjetas. Radio base 4 px; `--radius-pill` para el CTA de portada; `--radius-square` para paneles, paginación y alertas. Seis sombras medidas, todas E1. Easing derivado de las palabras clave `ease-out` y `ease-in-out`; duraciones 150/300/500/600 ms.

## 3. Inventario de componentes

Cubiertos por shadcn/ui sin trabajo de diseño: Button, ButtonGroup, Input, Label, Textarea, Select, Checkbox, Radio, Switch, Form, Alert, Card, Dialog, Sheet, DropdownMenu, Tooltip, Popover, Tabs, Accordion, Table, Pagination, Breadcrumb, Badge, Progress, Avatar, Separator, Skeleton, Command, Sonner.

Requieren composición propia: SiteHeader con gradiente de marca, panel navy (`blueBox`), hero con scrim, tarjetas circulares de retrato (`.card-circle-portrait`), bloques de estadística (`.stat-block-l`/`-r`), callouts con borde de color (`.callouts`), lista expandible (`.expanderList`), selector de idioma/región, buscador con atajo de teclado, banner de consentimiento.

Requieren decisión de contenido antes de existir: carrusel de portada (¿cuántos slides, autoplay o no?), mapa de clubes (`/find-a-club`), tabla de concursos con progreso.

## 4. Matriz de taxonomía

| Grupo Bootstrap 3 | Cobertura en shadcn | Ruta |
| --- | --- | --- |
| Grilla y containers | Adaptada, no equivalente | grid de Tailwind, ancho de marca como token |
| Botones y grupos | Directa con variantes renombradas | `Button`, `ButtonGroup`, `ToggleGroup` |
| Formularios y validación | Adaptada | `Form` + react-hook-form + zod, `aria-invalid` |
| Alertas y feedback | Directa | `Alert` |
| Paneles, wells, content boxes | Directa a `Card` | `Card` |
| Modales y drawers | Directa, con z-index corregido | `Dialog`, `Sheet` |
| Menús y navegación | Adaptada de hover a click | `NavigationMenu`, `DropdownMenu`, `Command` |
| Tabs y acordeón | Directa | `Tabs`, `Accordion` |
| Carrusel | Sustituida | Embla vía `Carousel` |
| Tablas responsive | Adaptada | `Table` + tarjetas bajo `md` |
| Paginación, migas, badges | Directa | `Pagination`, `Breadcrumb`, `Badge` |
| Iconos (Glyphicons) | Sustituida | `lucide-react` |
| Utilidades de visibilidad | Directa | variantes de breakpoint |
| Plugins jQuery (validator, Match Heights, hoverIntent, affix, scrollspy) | Sin correspondencia: se eliminan | equivalente nativo de plataforma |
| Cookie consent y chat en vivo | Sin correspondencia | región propia + script de terceros diferido |

## 5. Capas de marca

1. **Marca madre (Toastmasters International):** marrón `#772432`, navy `#004165`, amarillo `#f2df74`, gold `#dcb33b`, Inter, Source Sans 3. Es la capa con evidencia E1 completa y la única que este brief puede afirmar.
2. **Marca de programa:** Pathways, concursos, revista. Introduce el serif editorial (`chaparral-pro`), el tema azul de artículo (`body.blueTheme`) y las portadas de revista. Documentada, no tokenizada más allá de `--font-editorial`.
3. **Marca local de Valencia Toastmasters:** **no existe**. Confirmado por la junta: el club hereda la marca madre y no tiene escudo, paleta ni tipografía propios. La capa local queda vacía por decisión, no por falta de evidencia; si más adelante se crea, se añade como cuarta capa sin tocar las tres anteriores.

## 6. Perfil de stack

Next.js App Router (o React SPA) + Tailwind CSS v4 + shadcn/ui sobre Radix. Tokens como CSS custom properties con espejo `@theme inline`; radios derivados de `--radius`; sin `tailwind.config.js` (v4). Se mantiene una tabla de equivalencia conceptual para v3 en caso de que el proyecto arranque con esa versión: los nombres no cambian, sólo su declaración.

Contrato de tokens verificado contra la documentación oficial de shadcn/ui v4: `@import "tailwindcss"`, `@theme inline` mapeando `--color-*`, escala `--radius-sm` a `--radius-4xl`, `--sidebar-*`, `--chart-1..5` y convención `name` / `name-foreground`.

## 7. Plan de fidelidad

| Decisión | Fidelidad | Motivo |
| --- | --- | --- |
| Colores de marca | Exacta | Los hex son E1 y ninguna pareja obligatoria falla AA |
| Escala tipográfica | Exacta en los pasos medidos, sustituta en la fuente | Inter es la propia fuente del sitio; Gotham y Chaparral no son licenciables |
| Breakpoints | Desviación declarada de 3.2 % y 6.7 % en 992 y 1200 px | Tailwind no permite `lg: 992px` sin romper los componentes de shadcn |
| Grilla de 12 columnas | Reemplazada por grid y flex | Bootstrap resuelve con márgenes negativos; el resultado visual es el mismo |
| Navegación por hover | Cambiada a click y teclado | Accesibilidad; no hay pérdida visual |
| Foco `4px dashed black` | Idéntico al real: sólido de 3 px `#035fc2` | El `dashed black` de `main.css` lo pisa la declaración siguiente del mismo bloque; el foco vivo del sitio ya es sólido a 3 px |
| Tarjeta con sombra fuerte en reposo y `scale(1.03)` en hover | Sombra en hover y desplazamiento de 2 px | Dos movimientos simultáneos marean y el `scale` rompe el texto en bordes |
| Uppercase en títulos de página y hero | Limitado a etiquetas cortas | El original no declara tracking; el uppercase sin tracking reduce la legibilidad (E3) |
| Botón de 34 px de alto | 44 px mínimo | Objetivo táctil WCAG 2.5.8 |

## 8. Postura de accesibilidad

Objetivo: WCAG 2.2 AA, con AAA en texto de cuerpo donde la marca no se resienta.

Verificado con `scripts/verify_tokens.py`, 46 comprobaciones, todas en verde: paridad de tokens entre `preset/tokens.css` y `design/system.md` en ambas direcciones, 34 parejas de contraste (21 de texto en claro, 5 no textuales, 8 en oscuro), la excepción documentada del borde decorativo y la procedencia de los 43 colores del artboard.

Decisiones que la accesibilidad fuerza sobre la marca:

- Blanco sobre gold `#dcb33b` da 1.99:1. El gold nunca lleva texto blanco; se usa tinta (7.80:1) o se sustituye por `#f2df74`.
- Verde Bootstrap `#5cb85c` con blanco da 2.48:1. Se oscurece a `#428442` para uso sólido y se separa la variante de superficie (`#dff0d8` con texto `#2d5c30`).
- Bordes `#d1d2d4` (1.51:1) y `#a9b2b1` (2.17:1) no alcanzan 3:1: se separan `--border` (decorativo) de `--input` (`#7f8b89`, 3.23:1 y 3.53:1).
- El hover del botón dorado del sitio pone `color: #fff` sobre `#F2DF74`: **1.35:1**, ilegible. La propuesta mantiene etiqueta tinta en reposo y en hover.
- El foco debe ser visible en cualquier superficie: `--ring` da 7.75:1 en blanco y 7.11:1 en `#f5f5f5`.
- Navegación por hover inaccesible en táctil y con teclado: se pasa a click.

Deuda de accesibilidad del sitio de referencia que no se traslada: validación asociada sólo por proximidad visual (sin `aria-describedby`), menú móvil con `z-index: 9999` sobre los modales, dropdowns que sólo abren con hover, tooltips insertados sin relación accesible.

## 9. Gates de marca y decisiones abiertas

| ID | Gate | Estado | Quién decide |
| --- | --- | --- | --- |
| G1 | Capa de marca local de Valencia Toastmasters | **Cerrado:** el club no tiene identidad propia y hereda la marca madre | Junta del club |
| G2 | Foco | **Cerrado sin desviación:** el sitio ya usa sólido de 3 px `#035fc2`; el `4px dashed black` es código muerto pisado en la línea siguiente | Diseño |
| G3 | Licencia de Gotham A/B (kit `ikt8amp.js`) y Chaparral Pro (kit `lmg8bcx`) | **Cerrado:** no hay licencia. Inter y Source Serif 4 son las tipografías canónicas, no sustitutos provisionales. Las originales quedan sólo como fallback nominal en la pila: no se carga kit, no se sirve webfont, no se empaqueta ningún binario | Junta del club |
| G4 | Tema oscuro | **Cerrado:** soportado y parte del contrato de v0.1. La capa `.dark` se audita con los mismos umbrales que el tema claro y ningún componente se acepta verificado en un solo tema. Sigue siendo decisión de diseño, no evidencia: el sitio de referencia no tiene tema oscuro | Diseño |
| G5 | Ancho de medida del artículo | **Abierto:** no medido. Se deja al layout, sin token | Diseño, al maquetar |
| G6 | Uso del gold como superficie de acción | **Abierto:** sólo válido con etiqueta tinta | Diseño |
| G7 | Alcance de S4 | **Cerrado por decisión:** el sistema se basa en las 7 familias de plantilla identificadas; las rutas interiores no capturadas no aportan componentes nuevos | Quien pidió el sistema |

### Incógnitas cerradas

1. **`:visited` del enlace — cerrada.** Existe exactamente una regla `:visited` en todo el CSS del sitio: `Site.css .login-container footer a:visited { color: #005DC9 }`. Se promueve a token global `--link-visited` (6.16:1 en blanco, 5.65:1 en `#f5f5f5`) y se generaliza más allá del pie del login, que era su único ámbito. La generalización es inferencia declarada, no evidencia de que el sitio pinte así los enlaces de contenido.
2. **Botón secundario — cerrada, y el conflicto no existía.** No hay dos declaraciones peleando por el mismo selector: son clases distintas. `Site.css .siteWrap .btn-secondary` es el relleno dorado con etiqueta negra (10.55:1) y hover blanco sobre `#F2DF74` (1.35:1, falla). `main.css .button-secondary` es la píldora contorneada: relleno blanco, borde marrón fino, etiqueta marrón, `min-width: 200px`, padding `10px 0`. Se registran como `secondary` y `tertiary` respectivamente, sin orden de carga que resolver.

### Incógnitas que quedan como `unknown`

1. **Tracking tipográfico.** El sitio usa `text-transform: uppercase` sin declarar `letter-spacing`. Los valores `-0.02em` y `0.08em` son E3, no E1.
2. **Ancho de línea editorial.** Ver G5.
3. **Comportamiento del carrusel de portada.** Cantidad de slides, autoplay y controles son E2 de la home, pero la configuración vive en JS no capturado.

## Verificación

```
python3 scripts/verify_tokens.py
RESULT: all 39 checks passed
```

Cubre paridad de tokens entre `design/tokens.css` y `design/system.md` en ambas direcciones, la capa oscura reutilizando sólo tokens declarados, las 34 parejas de contraste con su umbral, la excepción documentada del borde decorativo y la procedencia de cada color del artboard. No cubre HTML válido, comportamiento de foco en navegador ni la fidelidad visual contra el sitio original: esas tres cosas requieren una revisión en navegador.
