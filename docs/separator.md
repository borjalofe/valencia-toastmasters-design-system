# Separator

Una regla de 1 px en `--border`, horizontal o vertical, sobre la primitiva de Radix. Agrupa contenido; no es el borde de un control.

## Archivos

| Archivo | Qué hace |
| --- | --- |
| `registry/ui/separator.tsx` | Envuelve `@radix-ui/react-separator`. Exporta `Separator`, `separatorClasses` y el tipo `SeparatorProps` |
| `design/system.html` | Sección `#separator` con horizontal, vertical y dentro de una card, en los dos temas |
| `design/system.md` | Regla «a decorative border is not a control border» y la excepción documentada del verificador |
| `scripts/check_separator.py` | Contrato: Radix, decorativo por defecto, 1 px en `--border`, artboard y hoja |
| `scripts/check_separator_test.sh` | Pruebas del checker sobre copias descartables |
| `scripts/separator_type_test.sh` | Orientaciones y interruptor decorativo compilados |

## Uso

```tsx
import { Separator } from "@/registry/ui/separator"

<Separator />                                     {/* horizontal, decorativo */}
<Separator orientation="vertical" />               {/* vertical, decorativo */}
<Separator decorative={false} />                   {/* role="separator" + aria-orientation */}
<Separator orientation="vertical" decorative={false} />
```

`decorative` vale `true` por defecto y `orientation` vale `"horizontal"`. Los dos se pasan tal cual a la raíz de Radix; el componente no escribe ni `role` ni `aria-orientation`.

## Por qué decorativo por defecto

Un separador dibuja una agrupación visual. Cuando no divide dos secciones reales, anunciarlo sería ruido para quien navega con lector de pantalla: Radix escribe `role="none"` y no entra en el árbol de accesibilidad. Cuando sí divide secciones, `decorative={false}` escribe `role="separator"` junto con `aria-orientation` (`horizontal` o `vertical`), y la regla se anuncia con el lado en el que corre.

La orientación vertical toma su alto del contenedor flexible con `self-stretch`: el separador mide lo que mide el bloque que separa, no una altura inventada.

## Un separador no es un borde de control

El grosor es 1 px en las dos orientaciones (`h-px` en horizontal, `w-px` en vertical) y el color es `--border`. Ese token es decorativo a propósito y se queda por debajo del 3:1 de contraste no textual; `scripts/verify_tokens.py` fija esa excepción como excepción documentada y falla si `--border` llega a 3:1, porque entonces la regla de que un borde de control usa `--input` quedaría vencida.

El error inverso —`--border` como borde de un control— ya está resuelto en `input`. Ningún separador toma `--input`: un campo se delimita con `--input`, el contenido se agrupa con `--border`.

## Qué no hace

- No declara `role`, `aria-orientation` ni `aria-hidden` propios: el rol lo posee Radix, una sola fuente de verdad.
- No crea un área táctil ni responde a `hover`: no es un control.
- No acepta un alto o un ancho fijos por clase utilitaria; si el separador debe medir distinto, lo decide su contenedor.

## Verificación

```sh
python3 scripts/check_separator.py
sh scripts/check_separator_test.sh
sh scripts/separator_type_test.sh
python3 scripts/check_artboard.py
npm run check
```
