# HeroBanner

Un solo slide: imagen de fondo con scrim de marca, titular grande y una llamada a la acción en píldora. Sin carrusel, sin autoplay y sin controles.

## Archivos

| Archivo | Qué hace |
| --- | --- |
| `registry/blocks/hero-banner/hero-banner.tsx` | El bloque `HeroBanner` y sus clases exportadas |
| `scripts/check_hero_banner.py` | Contrato del bloque, del artboard, de la hoja y de este doc |
| `scripts/check_hero_banner_test.sh` | Pruebas de mutación del checker sobre copias |
| `scripts/hero_banner_type_test.sh` | El tipo exige `title` y `cta` |

## Uso

```tsx
import { HeroBanner } from "@/registry/blocks/hero-banner/hero-banner"

<HeroBanner
  title="Aprende a hablar en público"
  description="Un club donde cada semana practicas y recibís feedback."
  image={{ src: "/fotos/encuentro.jpg", alt: "Socios en una reunión del club" }}
  cta={{ label: "Inscribirme", href: "/inscripcion" }}
/>
```

Sin `image`, el bloque usa la variante lisa sobre `--primary`. Una imagen decorativa no necesita `alt`: el bloque la marca `aria-hidden` cuando `alt` falta o está vacío.

## Tokens que consume

| Token | Uso |
| --- | --- |
| `--brand-scrim` | Velo sobre la imagen: `rgb(0 0 0 / 0.5)` |
| `--brand-surface-0` | Color del texto sobre el scrim |
| `--primary` / `--primary-foreground` | Superficie y texto de la variante sin imagen |
| `--text-7xl` + `--leading-tight` | Titular |
| `--text-lg` | Párrafo de apoyo y etiqueta del CTA |
| `--space-hero-pad` | Padding del contenido del hero |
| `--container-nav` | Ancho máximo del contenido |
| `--radius-pill` | Forma de píldora del CTA |
| `--tertiary`, `--tertiary-foreground`, `--tertiary-border` | CTA `tertiary` del botón |
| `--brand-maroon-700` | Fondo de la variante con imagen antes de pintar la foto |

## Estados

| Variante | Superficie | Texto | CTA |
| --- | --- | --- | --- |
| Con imagen | `--brand-maroon-700` + foto + `--brand-scrim` | `--brand-surface-0` | `tertiary` en píldora |
| Sin imagen | `--primary` | `--primary-foreground` | `tertiary` en píldora |

El CTA mide 44 px de alto (`min-h-11` del botón), no se parte en dos líneas (`whitespace-nowrap`) y su etiqueta va en `--text-lg`.

## El placeholder y el scrim

El artboard no usa binarios de imagen ni recursos externos. El placeholder es un degradado de tokens: `--brand-maroon-400`, `--brand-navy-600` al 55 % y `--brand-maroon-700`. Su parada más clara es `--brand-navy-600`; sobre ella, el scrim al 50 % deja el blanco en **13.80:1**, el peor caso medido, por encima de 4.5:1. La parada `--brand-maroon-400` queda en 15.19:1 y `--brand-maroon-700` en 16.97:1. Una foto real tiene que ser tan oscura como esa parada o más oscura; si la imagen trae zonas claras, el scrim solo no alcanza.

Sin imagen, el titular va sobre `--primary`: 10.08:1 en claro (blanco sobre `--brand-maroon-500`) y 11.52:1 en oscuro (tinta sobre `--brand-yellow-400`).

## Por qué no hay carrusel

`carousel` es v0.6: el hero animado, con slides, puntos y autoplay, se decide en el backlog del sitio y no en este bloque. Un solo slide es una afirmación; varios slides sin decisión de producto son ruido.

Los archivos del bloque no tienen recursos externos: no hay `http`, ni fuentes, ni imágenes de marca. La foto la pasa quien usa el bloque.
