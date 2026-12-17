# Callout

Contenido de página con una superficie clara, título, cuerpo y un CTA opcional, marcado por un filete izquierdo de 4 px en el color de la variante. Tiene cuatro variantes alineadas con `Alert`: `info`, `success`, `warning` y `highlight`.

## Archivos

| Archivo | Qué hace |
| --- | --- |
| `registry/blocks/callout/callout.tsx` | El bloque `Callout` y sus clases exportadas |
| `scripts/check_callout.py` | Contrato del bloque, del artboard, de la hoja y de este doc |
| `scripts/check_callout_test.sh` | Pruebas de mutación del checker sobre copias |
| `scripts/callout_type_test.sh` | El tipo exige `variant`, `title` y `body`; `cta` es opcional |

## Uso

```tsx
import { Callout } from "@/registry/blocks/callout/callout"

<Callout
  variant="info"
  title="Inscripciones abiertas"
  body="El formulario cierra el viernes 30 a las 18:00."
  cta={{ label: "Inscribirme", href: "#inscripcion" }}
/>

<Callout
  variant="highlight"
  title="Destacado del mes"
  body="El taller de evaluación abre el calendario de marzo."
/>
```

`variant` elige una de las cuatro variantes: `"info"`, `"success"`, `"warning"` o `"highlight"`. `title` y `body` son obligatorios. `cta` es opcional y se pasa como `cta={{ label, href }}`; cuando existe se renderiza un `Button` `tertiary` con un enlace. El CTA no reemplaza al contenido: el callout se lee completo aunque no tenga acción.

## Diferencia con Alert

Un callout **no es un mensaje efímero**. Es contenido de página que permanece en el documento, mientras que `Alert` comunica un estado o un error de la interfaz. Por eso el callout no lleva `role="alert"` ni `aria-live`, no se descarta y no tiene temporizador ni botón de cierre. `Alert` elige su región viva según la severidad (`destructive` usa `role="alert"` y las otras tres `role="status"`), admite un ícono opcional y no tiene CTA; el callout nunca usa esos roles y su acción opcional es un enlace.

El callout tampoco reemplaza a `Alert` en mensajes transitorios ni usa `sonner`: para avisos que aparecen y desaparecen está el patrón de alerta, no este bloque.

## Variantes y tokens

Cada variante repite la pareja de tokens de su `Alert` equivalente sobre la superficie clara y añade el filete de 4 px en el color de la variante:

| Variante | Clase del artboard | Tokens de superficie y texto | Filete |
| --- | --- | --- | --- |
| `info` | `.callout-info` | `--info-surface-foreground` sobre `--info-surface` (4.53:1 en claro, 9.35:1 en oscuro) | `--info` |
| `success` | `.callout-success` | `--success-surface-foreground` sobre `--success-surface` (6.55:1 en claro, 9.78:1 en oscuro) | `--success-surface-foreground` |
| `warning` | `.callout-warning` | `--warning-foreground` sobre `--warning` (5.13:1 en claro, 9.38:1 en oscuro) | `--warning-foreground` |
| `highlight` | `.callout-highlight` | `--highlight-foreground` sobre `--highlight` (11.52:1 en ambos temas) | `--highlight-strong` |

El borde de 1 px de la superficie sigue en los cuatro lados: el filete izquierdo de 4 px (`border-l-4`) se suma y **no reemplaza** al borde de la superficie. En `highlight`, el filete va en `--highlight-strong` con texto `--highlight-foreground`; el blanco sobre `--highlight-strong` está prohibido porque no alcanza 4.5:1.

## Tokens que consume

| Token | Uso |
| --- | --- |
| `--info` | Filete de la variante `info` |
| `--info-surface` | Superficie y borde de `info` |
| `--info-surface-foreground` | Texto y CTA de `info` |
| `--success-surface` | Superficie y borde de `success` |
| `--success-surface-foreground` | Texto y filete de `success` |
| `--warning` | Superficie y borde de `warning` |
| `--warning-foreground` | Texto y filete de `warning` |
| `--highlight` | Superficie y borde de `highlight` |
| `--highlight-foreground` | Texto y CTA de `highlight` |
| `--highlight-strong` | Filete de `highlight` |
| `--radius-md` | Radio de la superficie |
| `--text-sm` | Tamaño del texto |
| `--tertiary` | Fondo del `Button` `tertiary` del CTA |
| `--tertiary-foreground` | Texto del CTA |
| `--tertiary-border` | Borde del CTA |

## Estados y límites

No hay estado de descarte, cierre, expansión ni temporizador. El bloque no es interactivo por sí mismo: solo el CTA opcional es un enlace. No incluye ícono ni recursos externos, y no usa tamaños en píxeles sueltos en el archivo del bloque: el filete de 4 px sale de `border-l-4`. La matriz del artboard muestra las cuatro variantes con y sin CTA en tema claro y en tema oscuro, y el checker mide los pares de texto contra `preset/tokens.css` en ambos temas.

Para el aviso de estado que sí debe anunciarse o cerrarse, usá `Alert`; el callout no reemplaza ese comportamiento y no duplica su región viva.
