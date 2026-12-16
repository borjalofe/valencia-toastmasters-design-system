# SiteHeader

El header de marca del club: barra superior marrón, degradado de marca, navegación por click y buscador. Vive en `registry/blocks/site-header/` porque es un bloque compuesto: arma el header con `Input`, `Button` y `Label` de `registry/ui/`.

## Archivos

| Archivo | Qué hace |
| --- | --- |
| `registry/blocks/site-header/site-header.tsx` | `SiteHeader`, `NavSubmenu`, `SiteSearch`, `headerItemClasses` y `ringClasses`; exporta además los tipos `SiteNavLink`, `SiteNavItem` y `SiteHeaderProps` |
| `design/system.html` | Sección `#site-header` con escritorio, móvil cerrado y móvil abierto en los dos temas |
| `design/system.md` | Fila `SiteHeader` en las reglas de componente |
| `scripts/check_site_header.py` | Contrato: marcas, foco, navegación por click, disclosure, buscador, artboard, hoja y doc |
| `scripts/check_site_header_test.sh` | Pruebas del checker sobre copias descartables |
| `scripts/site_header_type_test.sh` | El header con ítems anidados compila; un ítem sin `href` es error de compilación |

## Uso

```tsx
import { SiteHeader, type SiteNavItem } from "@/registry/blocks/site-header/site-header"

const items: SiteNavItem[] = [
  {
    label: "El club",
    href: "/el-club",
    children: [
      { label: "Historia", href: "/el-club/historia" },
      { label: "Autoridades", href: "/el-club/autoridades" },
    ],
  },
  { label: "Programa educativo", href: "/programa" },
]

export function Header() {
  return <SiteHeader items={items} />
}
```

El componente no calcula la ruta ni los ítems: los recibe. Tampoco usa `Sheet` (v0.3) ni `NavigationMenu` (v0.4), y no trae selector de idioma, login ni carrito.

## Tokens que consume

| Token | Uso |
| --- | --- |
| `--brand-maroon-600` | Barra superior de 42 px (`h-[2.625rem]`) |
| `--brand-maroon-400` | Parada clara del degradado (`#892c3b`) |
| `--brand-maroon-700` | Parada oscura del degradado (`#69212d`) y offset del anillo |
| `--container-nav` | Ancho máximo del contenido (74.625rem) |
| `--z-sticky` | Apilado del header fijo y del panel del submenú |
| `--brand-surface-0` | Texto sobre la marca y anillo de foco sobre el degradado |
| `--popover`, `--popover-foreground` | Superficie del submenú |
| `--border`, `--shadow-tooltip` | Borde y sombra del submenú |
| `--accent`, `--accent-foreground` | Hover del enlace del submenú |
| `--site-header-height` | Alto de referencia en `9rem` para el desplazamiento del foco |

El anillo azul `--ring` no se usa adentro del header: sobre el degradado de marca queda por debajo de 3:1. Los controles del header usan `--brand-surface-0` con offset `--brand-maroon-700`.

## Estados

| Estado | Qué lo produce | Qué cambia |
| --- | --- | --- |
| Reposo | Nada | Barra superior y degradado; en escritorio la nav y el buscador; en móvil el botón del disclosure |
| Submenú cerrado | Inicial, o `Esc`, o foco que sale del ítem | `aria-expanded="false"`, panel con `hidden` |
| Submenú abierto | Click, `Enter`, `Space`, `ArrowDown`, `ArrowUp` | `aria-expanded="true"`, panel visible, foco en el primer o el último enlace |
| Disclosure cerrado | Inicial, o `Esc`, o el botón que lo abrió | `aria-expanded="false"`, `aria-label="Abrir menú"`, panel con `hidden`, foco en el botón |
| Disclosure abierto | Click o `Enter`/`Space` en el botón | `aria-expanded="true"`, `aria-label="Cerrar menú"`, foco en el primer control del panel y `Tab` contenido |

El header es sticky con `--z-sticky` y declara `--site-header-height: 9rem`; la página suma `html { scroll-padding-top: 9rem }` para que el header no tape el elemento enfocado. Los elementos enfocados dentro del header llevan `scroll-mt-[var(--site-header-height)]`.

## Por qué la navegación abre por click

Un submenú que se abre con el puntero aparece justo debajo del enlace que el lector estaba por usar, tapa el contenido y obliga a mover el ratón por un pasillo antes de llegar al ítem. Con teclado el problema es peor: el `hover` no existe, así que el disparador tiene que ser un botón con `aria-expanded` y `aria-controls`. Por eso el disparador abre con click, `Enter`, `Space`, `ArrowDown` y `ArrowUp`; `Esc` cierra y devuelve el foco al botón; `ArrowDown` y `ArrowUp` recorren los enlaces; y salir del ítem con `Tab` cierra el panel. El bloque no registra `onMouseEnter`, `onMouseOver`, `onPointerEnter` ni `onPointerOver`, y el CSS del artboard no revela el panel con `:hover`.
