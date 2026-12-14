# Botón

El primer componente del registro. Fija el patrón que siguen los siguientes: los nombres de las
variantes salen de los tokens semánticos de la hoja, la altura que mantiene el control alcanzable
la demuestra un script, y el artboard es el lugar donde una persona lo mira.

## Archivos

| Archivo | Qué contiene |
| --- | --- |
| `registry/ui/button.tsx` | El componente: ocho variantes, tres tamaños, `asChild`, el anillo de foco |
| `lib/utils.ts` | `cn()`, `clsx` combinado con `tailwind-merge` |
| `design/system.html` | La matriz renderizada, en claro y en oscuro, con la fila de tamaños y estados |
| `design/system.md` | La tabla de variantes y el motivo por el que cada pareja pasa |
| `scripts/check_button.py` | El contrato de altura: 44 px, resueltos a partir de las clases |
| `scripts/check_button_test.sh` | Los casos que prueban que el contrato falla cuando debe fallar |
| `scripts/verify_tokens.py` | Cada ratio que cita la tabla |

## Nombres de variante

Los ocho nombres son contrato: `default`, `secondary`, `tertiary`, `info`, `highlight`,
`destructive`, `outline`, `ghost`. No se renombran a gusto, porque la hoja, el artboard y la
documentación los nombran así. `design/system.md` dice qué superficie y qué etiqueta usa cada uno;
`scripts/check_button.py` falla cuando una variante aparece, desaparece o cambia de nombre, porque
una variante indocumentada se publicaría sin tokens detrás.

`ButtonGroup` y los botones de solo icono quedan fuera de alcance hasta la v0.2. Un icono dentro
de un botón funciona hoy con las reglas `svg` de las clases base.

## Tamaños y el piso de 44 px

Las clases base declaran `min-h-11`, que son 44 px, así que toda variante y todo tamaño heredan el
piso. `lg` lo sube a `min-h-12`; `sm` conserva el piso en lugar de bajar de él, que es el punto: un
botón chico cambia su relleno y su tipografía, nunca su alcance.

Se usa `min-height` y no `height` a propósito. Una altura fija tapa el botón, así que una etiqueta
más larga o un contenedor con `flex-wrap` lo recortan; un mínimo lo deja crecer por encima del piso
y lo sigue cumpliendo en reposo.

`scripts/check_button.py` resuelve esas declaraciones:

- cada variante cruzada con cada tamaño tiene que resolver a 44 px o más;
- una clase que no puede resolver (`h-[3em]`, que depende de un tamaño de fuente heredado) falla en
  vez de pasar en silencio;
- una pareja sin ninguna declaración de altura falla, porque un piso no demostrado no es un piso;
- el `.btn`, el `.btn-sm` y el `.btn-lg` del artboard usan `min-height`, nunca `height`;
- las ocho variantes tienen regla base y regla de hover en el artboard.

Lo que no hace: no renderiza una página. Lee las clases declaradas, así que el navegador sigue
siendo la única prueba del resultado pintado. Por eso `design/system.html` lleva el mismo piso en
CSS plano y por eso se comprueban los dos: si el espejo se cayera por debajo de 44 px, el script lo
diría.

## Anillo de foco

Un solo anillo, `3px solid var(--ring)`, con `outline-offset: 2px`. El desplazamiento es lo que
hace verdadera la afirmación de contraste: dibuja el anillo fuera de la caja del borde, así que se
mide contra la superficie de la página y no contra el relleno de la variante.

Por eso un control enfocado no se apoya sobre una superficie `--primary`. `--ring` mide `1.64:1`
contra `--primary` en claro y `1.00:1` contra `--primary` en oscuro; ninguno pasa, y ningún
desplazamiento arregla una superficie que ocupa toda el área alrededor del control. Contra las
superficies donde un control sí aterriza, el anillo mide `6.14:1` sobre `background` en claro,
`5.63:1` sobre `muted` en claro, `11.17:1` sobre `background` en oscuro y `8.37:1` sobre `muted` en
oscuro.

## Estados

El hover se declara por variante en `registry/ui/button.tsx` y lo replica el artboard en sus reglas
`.btn-*`. `scripts/check_button.py` exige regla base y regla de hover para las ocho variantes, así
que la matriz no puede perder un estado sin que se note. El `active` es el paso de presionado y se
queda en el componente; el artboard no pinta un estado presionado. `disabled` baja la opacidad al
50 por ciento. `aria-busy="true"` muestra un cursor de progreso y atenúa la etiqueta, que es el
estado de un formulario que se está enviando.

`asChild` renderiza el elemento hijo con las clases del botón y elimina el elemento envoltorio. La
implementación es `Slot` de `@radix-ui/react-slot`, que es la forma de shadcn: `asChild` acá no
lleva comportamiento propio.

## Cómo se verifica

```sh
sh scripts/check.sh              # tokens, artboard, altura del botón y el resto
sh scripts/check_button_test.sh  # los casos que prueban que el contrato de altura falla
sh scripts/verify_tokens_test.sh # los que prueban que la prohibición del blanco sobre oro falla
```

El primer comando es la misma cadena que corre la CI. El segundo muta una copia del componente para
probar que fallan un botón de 34 px, un tamaño fijo de 32 px, un piso ausente, una variante
renombrada, un tamaño indocumentado, un hover que falta en el artboard y una regla del artboard que
tapa la altura. El tercero cambia el oro fuerte por uno lo bastante oscuro para que el blanco pase
4.5:1, y comprueba que el verificador falla y nombra las dos parejas con su ratio nuevo: una
prohibición que no se puede medir es folclore.
