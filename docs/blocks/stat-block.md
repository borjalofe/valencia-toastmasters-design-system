# StatBlock

Cifra destacada con su etiqueta debajo: filete superior en `--primary`, número en `--text-7xl` con `--font-display` y leyenda en `--text-sm` con `--tracking-wide`. Se dispone en una, dos o tres columnas y alinea la celda a la izquierda o a la derecha.

## Archivos

| Archivo | Qué hace |
| --- | --- |
| `registry/blocks/stat-block/stat-block.tsx` | El bloque `StatBlock` y sus clases exportadas |
| `scripts/check_stat_block.py` | Contrato del bloque, del artboard, de la hoja y de este doc |
| `scripts/check_stat_block_test.sh` | Pruebas de mutación del checker sobre copias |
| `scripts/stat_block_type_test.sh` | El tipo exige `items` con `value` y `label` |

## Uso

```tsx
import { StatBlock } from "@/registry/blocks/stat-block/stat-block"

<StatBlock
  items={[
    { value: "+12.000", label: "Personas formadas desde 2014" },
    { value: "48", label: "Encuentros al año" },
    { value: "18", label: "Clubes en la provincia" },
  ]}
/>
```

`align` elige la variante: `"left"` es la del sitio de referencia `.stat-block-l` y `"right"` es `.stat-block-r`. En las dos, la cifra y la etiqueta siguen la misma dirección de grilla.

## Mapeo al sitio de referencia

| Referencia | Bloque | Diferencia |
| --- | --- | --- |
| `.stat-block-l` | `<StatBlock align="left">` | Igual: cifra y etiqueta alineadas a la izquierda de la celda |
| `.stat-block-r` | `<StatBlock align="right">` | Igual: cifra y etiqueta alineadas a la derecha de la celda |

La grilla sale de tokens y utilidades, no de las media queries del sitio: `grid-cols-1`, `md:grid-cols-2` y `lg:grid-cols-3`, con `gap-[var(--space-grid-gutter)]`.

## Tokens que consume

| Token | Uso |
| --- | --- |
| `--text-7xl` | Tamaño de la cifra |
| `--font-display` | Familia de la cifra |
| `--text-sm` | Tamaño de la etiqueta |
| `--tracking-wide` | Espaciado de la etiqueta |
| `--primary` | Color del filete superior |
| `--space-grid-gutter` | Separación entre celdas |
| `--space-card-stack` | Aire entre el filete y la cifra |
| `--space-control-y` | Aire entre la cifra y la etiqueta |
| `--foreground` | Color del texto (artboard) |

## Estados y límites

No hay estados interactivos: el bloque no es un control. No hay animación de conteo ni formateo automático de números; el valor entra como texto, tal cual se escribe. Tampoco incluye el fondo navy completo de la sección: para eso está `Card data-variant="navy"`.

## La cifra larga

El caso de prueba es `+12.000` con una etiqueta larga en dos columnas desde `md`. La celda lleva `min-w-0`, la etiqueta `break-words` y la cifra no lleva ancho fijo, así que ninguna etiqueta desborda la celda ni en `md` ni en `lg`. El archivo del bloque no tiene tamaños en píxeles sueltos: todos los valores salen de tokens o de la escala de utilidades.
