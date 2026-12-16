# Badge

`registry/ui/badge.tsx` es una etiqueta compacta pegada al contenido: un estado, un conteo, un tema. Tiene tres variantes de color y un estilo de etiqueta en mayúsculas. No es un control: no se hace clic y no se cierra.

## Archivos

| Archivo | Qué hace |
| --- | --- |
| `registry/ui/badge.tsx` | El componente: `Badge`, las variantes `default`, `highlight` y `outline` y el estilo `label` |
| `design/system.html` | Sección `#badge` con las tres variantes sueltas, la muestra de la etiqueta y las tres dentro de una card, en claro y en oscuro |
| `scripts/check_badge.py` | 44 comprobaciones sobre las declaraciones, el marcado, el CSS y las parejas de contraste |
| `scripts/check_badge_test.sh` | 31 casos de mutación que prueban que el chequeo falla |
| `scripts/badge_type_test.sh` | Compila el componente tres veces: una variante que no existe no compila |

## Uso

```tsx
<Badge>Nuevo</Badge>
<Badge variant="highlight">Destacado</Badge>
<Badge variant="outline">Abierto</Badge>
<Badge variant="highlight" label>Convocatoria</Badge>
```

- **Tamaño.** El badge no fija altura: toma `--text-caption` (0.75rem) y `--radius-sm`, el radio que la hoja reserva para chips y badges.
- **Raíz.** Es un `span` con `data-slot="badge"` y `data-variant`. No hay `onClick`, ni acción de cierre, ni `role="button"`, ni clases `hover:` o `focus:`.
- **Sin interacción.** Si el badge tiene que abrir algo, el que se hace clic es un botón o un enlace que lo contiene.

## Variantes y contraste

| Variante | Superficie | Texto | Claro | Oscuro |
| --- | --- | --- | --- | --- |
| `default` | `--brand-maroon-500` | `--brand-surface-0` | 10.08:1 | 10.08:1 |
| `highlight` | `--highlight` | `--highlight-foreground` | 11.52:1 | 11.52:1 |
| `outline` | sin relleno, borde `--border` | `--foreground` | 15.52:1 | 13.63:1 |

`default` es el chip marrón de la marca. Ningún token semántico es marrón en los dos temas: `--primary` pasa a amarillo en la capa oscura, así que el par es la primitiva de marca `--brand-maroon-500` con el blanco `--brand-surface-0` encima. `outline` no pinta fondo: el texto se mide contra la superficie que tiene detrás, que en el artboard es la página o la tarjeta.

`highlight` es el chip de atención: gold con tinta, 11.52:1 en ambos temas. **Blanco sobre `--highlight-strong` queda prohibido**: no llega a 4.5:1, y el verificador lo mide como pareja negativa además de prohibirlo en el componente y en la hoja del artboard.

Las parejas `badge maroon foreground on maroon` y `highlight-foreground on highlight` están declaradas en `scripts/verify_tokens.py` para claro y para oscuro, y `check_badge.py` comprueba que sigan ahí.

## Estilo de etiqueta

`label` agrega `text-transform: uppercase` y `letter-spacing: var(--tracking-caps)`, 0.08em. No cambia el tamaño ni el color: se combina con cualquiera de las tres variantes.

Las mayúsculas son estilo de etiqueta corta. No se usa `label` en una oración ni en cuerpo de texto: la regla vive en `design/system.md`, junto a la nota de que las mayúsculas del sitio de referencia son estilo de etiqueta. El valor computado de `letter-spacing` se lee en el navegador sobre la muestra del artboard.

## Qué no hace

- **No es interactivo.** El chequeo falla si aparece `onClick`, `onDismiss`, `role="button"`, `tabIndex` o cualquier clase `hover:`, `focus:`, `active:` o `cursor-`.
- **No tiene acción de cierre.** Un badge con cruz es otro componente y no está en v0.1.
- **No usa blanco sobre gold.** Ni el componente ni el CSS de la sección mencionan `--highlight-strong`.
- **No aplica mayúsculas por defecto.** La clase base no las lleva: sólo entran cuando `label` es verdadero.
- **No renderiza.** `check_badge.py` lee declaraciones, marcado, CSS y parejas de tokens; el ratio y el `letter-spacing` computados se leen en el navegador.

## Verificación

```sh
python3 scripts/check_badge.py      # 44 comprobaciones
sh scripts/check_badge_test.sh      # 31 casos, 0 fallos
sh scripts/badge_type_test.sh       # 3 casos, 0 fallos
python3 scripts/verify_tokens.py    # 77 comprobaciones
```

`npm run check` corre todo lo anterior junto con el resto de los contratos y los tipos.
