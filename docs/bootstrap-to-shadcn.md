# De Bootstrap 3 + jQuery a shadcn/ui + Radix

Mapa de correspondencias para el sitio de Valencia Toastmasters. La referencia (`toastmasters.org`) corre Bootstrap 3.1.1 con jQuery y un conjunto de plugins; acá cada pieza tiene su equivalente, su propuesta de adaptación y lo que queda abierto.

Convención: **Fuente** describe qué hace el sitio de referencia, **Equivalente** el destino en shadcn/ui, **Adaptación** la decisión de diseño. Cuando no hay correspondencia directa, la propuesta es explícita.

## 1. Grilla y layout

| Fuente | Equivalente | Adaptación |
| --- | --- | --- |
| Bootstrap `.container` 750 / 970 / 1170 px | `container` de Tailwind, `max-w-[73.125rem]` para el ancho de marca | Se conserva el ancho de 1170 px como token `--container-brand`. Los breakpoints pasan de 768/992/1200 a 768/1024/1280 (desvío de 3.2 % y 6.7 %); ninguna decisión del sitio depende de esos 12 px. |
| `.row` con márgenes negativos de -15 px y `.col-*` de 12 columnas | `grid` y `flex` de Tailwind | Se elimina el sistema de columnas. El gutter de 30 px se mantiene como `gap`. Un componente que necesite 12 columnas usa `grid-cols-12`, no `.col-md-4`. |
| Clases responsive por clase (`.col-md-push-*`, `.hidden-xs`) | Variantes `md:` y utilidades `hidden`/`grid` | No hay push/pull: el orden se resuelve con `order-*` o con el orden del DOM, que es lo correcto para lectores de pantalla. |
| `.container-fluid` | `w-full` con padding lateral | Sin token propio. |

## 2. Componentes

| Fuente | Equivalente | Adaptación |
| --- | --- | --- |
| `.btn` + `.btn-primary`/`-info`/`-secondary`/`-default` | `Button` con variantes `default`/`info`/`highlight`/`secondary`/`outline`/`ghost`/`destructive` | Bootstrap nombra por color (`btn-info`), shadcn por intención. `btn-info` de la referencia es navy: se mapea a la variante `info`, no a `secondary`. `btn-secondary` (gold) se mapea a `highlight` con etiqueta tinta. Altura mínima 44 px: Bootstrap entrega 34 px, insuficiente para tacto. |
| `.btn-group` | `ButtonGroup` de shadcn (Radix `ToggleGroup` cuando hay estado) | Si las opciones son excluyentes y persistentes, `ToggleGroup`; si son acciones, `ButtonGroup`. |
| `.form-control` + `.has-error` + `.help-block` | `Input`, `Label`, `FormMessage` sobre `react-hook-form` + `zod` | El estado de error deja de ser una clase en el contenedor y pasa a `aria-invalid` + `aria-describedby`. Bootstrap 3 asocia el mensaje por proximidad visual, no por atributo; es la mayor deuda de accesibilidad del sitio original. |
| `.alert-*` | `Alert` con variantes `info`/`success`/`warning`/`destructive` | `alert-warning` del sitio (`#fffaba` con texto `#5e6b74`) se conserva tal cual: 5.13:1. `alert-success` cambia el texto a `#2d5c30` porque el verde Bootstrap no llega a AA. |
| `.panel` + `.panel-heading` | `Card` con `CardHeader`/`CardContent`/`CardFooter` | `.panel` es cuadrado (`border-radius: 0`); el estilo de marca se mantiene con `--radius-square` cuando el diseño pide el bloque plano. Por defecto `Card` usa `--radius-lg`. |
| `.well` | `Card` con superficie `--muted`, sin borde | El `well` de Bootstrap es sólo un fondo gris con borde. No necesita componente propio. |
| `.modal` + jQuery | `Dialog` (Radix) | Foco atrapado, `Esc`, retorno de foco y `aria-modal` pasan al primitivo. El sitio de referencia no atrapa el foco correctamente. |
| `.dropdown-menu` | `DropdownMenu` (Radix) | Teclado y roles vienen del primitivo. La navegación principal del sitio usa hover (`hoverIntent`); el dropdown nuevo abre con click y con teclado. Ver adaptación 5. |
| `.tooltip` | `Tooltip` (Radix) | Bootstrap 3 inserta el tooltip en el DOM sin relación accesible; Radix usa `aria-describedby`. |
| `.popover` | `Popover` (Radix) | Igual criterio que tooltip. |
| `.tab-pane` + `.nav-tabs` | `Tabs` (Radix) | Roles y navegación con flechas vienen del primitivo. |
| `.collapse` (acordeón) | `Accordion` (Radix) | El acordeón de la referencia permite varios paneles abiertos; `type="single"` o `type="multiple"` es una decisión de contenido, no técnica. |
| `.carousel` reemplazado por `owl.carousel` y `slick` | `Carousel` de shadcn (Embla) | Embla cubre el loop y el drag sin jQuery. El hero del sitio usa autoplay con controles y puntos: se replican con `autoplay` de Embla y se pausa con foco, hover y `prefers-reduced-motion`. |
| Menú lateral `.menuWrap` (off-canvas, jQuery) | `Sheet` (Radix Dialog) | El original tenía `z-index: 9999`, por encima de los modales. Se corrige a `--z-sheet` 1040, por debajo de `--z-modal` 1050. |
| `.table` responsive con `data-label` | `Table` de shadcn + patrón de tarjeta bajo `md` | Bootstrap obliga a duplicar el encabezado en cada celda. Propuesta: `Table` normal en desktop, lista de `Card` bajo 768 px, un solo marcado y `display` por breakpoint. |
| `.pagination` | `Pagination` de shadcn | Cuadrado en la referencia; se mantiene con `--radius-md` a 3.2 px como compromiso. |
| `.breadcrumb` | `Breadcrumb` de shadcn | Sin cambios de semántica. |
| `.label` / `.badge` | `Badge` con variantes `default`/`highlight`/`outline` | El badge amarillo de la referencia lleva texto tinta: 11.52:1. |
| `.progress` | `Progress` (Radix) | Se agrega `aria-valuetext` cuando el porcentaje no alcanza para entender el estado. |
| `.list-group` | `Item`/lista con `Card` o `Table` | La referencia usa `.itemList` con sombra y hover. Se mapea a filas con `--shadow-list` en reposo y `--shadow-list-hover` en hover. |
| `.navbar` + `.mainHeader` | `NavigationMenu` (Radix) o header propio con `Sheet` en móvil | La navegación de la referencia es hover en desktop y drawer en móvil: `NavigationMenu` con `viewport={false}` evita el panel flotante y mantiene el look de barra. |
| `.affix` / header sticky | `sticky top-0` con `--z-sticky` | Se elimina el plugin de affix. |
| `scrollspy` | `IntersectionObserver` propio | No hay primitivo de shadcn. |
| `validator` de Bootstrap | `react-hook-form` + `zod` | El plugin dependía de `data-*` en el markup; la validación nueva vive en el esquema. |
| `Match Heights` (plugin propio) | `grid` con `items-stretch` | El plugin igualaba alturas por JS. CSS lo resuelve sin reflow. |
| `hoverIntent` | `pointerenter` con retardo o nada | Sólo existía para menus hover. Al pasar a click, sobra. |
| `lottie-player` | `lottie-react` o SVG animado | Fuera del sistema de tokens: si se usa animación, se pausa con `prefers-reduced-motion`. |
| Cookie consent (`cookieconsent`) | `Dialog` no descartable o banner propio | Se mantiene como región con `role="region"` y `--z-consent`, sin bloquear el foco de toda la página. |
| Microsoft Dynamics live chat | Script de terceros en un `lazy` boundary | No es parte del design system. Requiere revisión de privacidad y de consentimiento antes de cargarlo. |

## 3. Utilidades y ayudantes

| Fuente | Equivalente | Adaptación |
| --- | --- | --- |
| `.text-center`, `.pull-left`, `.pull-right` | `text-center`, `float-*` o `flex` | Sin tokens. |
| `.sr-only` | `sr-only` | Igual. |
| `.visible-xs` / `.hidden-md` | `md:hidden` / `hidden md:block` | Igual. |
| `.clearfix` | `flow-root` | Igual. |
| `.img-responsive` | `max-w-full h-auto` | Igual. |
| Glyphicons | `lucide-react` | Iconos por componente, no por fuente de iconos. Tamaño 16/20/24 px. |
| `.label-default` con `text-transform: uppercase` | `Badge` + `eyebrow` | El uppercase del sitio no declara tracking; se agrega `--tracking-caps` en etiquetas cortas. |

## 4. Lo que no tiene correspondencia y hay que decidir

1. **Gradiente del header** (`#892c3b` → `#69212d`, más borde superior marrón de 42 px). shadcn no trae header. Propuesta: un `SiteHeader` propio que consume `--brand-maroon-*` y `--gradient-header`, fuera de la librería de componentes.
2. **Paneles navy** (`blueBox`, `bg-graidient-blue`). No hay variante de `Card` oscura en el tema base. Propuesta: `Card` con `data-variant="navy"` apoyado en `--info`, o un bloque de sección propio.
3. **Barra de progreso del concurso y bloques de cita editorial**. Sin equivalente; se construyen con tokens.
4. **Hover como mecanismo de navegación**. El sitio abre menús con hover. En la propuesta se abre con click y teclado: es una mejora de accesibilidad, no una pérdida visual.
5. **Selector de idioma y de región** (el sitio global tiene selector de país). No hay componente shadcn. Propuesta: `Combobox` sobre `Command`, con el idioma actual visible en el trigger.
6. **Buscador del header** (`.siteSearch` sticky). Propuesta: `CommandDialog` invocable con `⌘K`, más un `Input` visible en el header en pantallas grandes.

## 5. Deuda técnica del sitio de referencia que no se traslada

- Dos hojas declaran `button-secondary` con valores distintos (`#dcb33b` en `Site.css`, blanco sobre `#772432` en `main.css`). La propuesta resuelve con una sola variante `highlight` y documenta el conflicto en el brief (D2).
- `z-index: 9999` en el menú móvil, por encima de los modales.
- Foco con `4px dashed black`: visible pero sin relación con la paleta. Se reemplaza por un anillo sólido de 2 px con `--ring`.
- Iconos de Bootstrap glyphicons, que no existen fuera de Bootstrap 3.
- `!important` en cascada sobre `.btn-primary`, que hace imposible reusar el componente base.
- Validación de formularios por proximidad visual, sin `aria-describedby`.
