# Campo de texto

El segundo componente del registro. Repite el patrón del botón, con una diferencia que importa: acá el
contraste que hay que defender no es el de la etiqueta sino el del borde, porque un campo sin borde
visible no parece un campo.

## Archivos

| Archivo | Qué contiene |
| --- | --- |
| `registry/ui/input.tsx` | El componente: un `<input>` con los cuatro estados y el piso de 44 px |
| `scripts/control_height.py` | La resolución de la escala de Tailwind a píxeles, compartida con el botón |
| `scripts/check_input.py` | El contrato: borde `--input`, anillo, inválido, deshabilitado y piso |
| `scripts/check_input_test.sh` | Los casos que prueban que ese contrato falla cuando debe fallar |
| `design/system.html` | La sección `#input`, con las seis muestras en claro y en oscuro |
| `design/system.md` | La tabla de estados y el motivo por el que cada pareja pasa |
| `scripts/verify_tokens.py` | Cada ratio que cita la tabla |

## El borde es `--input`, no `--border`

`--border` existe y se usa: es la línea decorativa de una tarjeta o de una tabla. No sirve como
borde de un campo, porque no llega a 3:1 contra las superficies donde un campo aterriza y a ese
espesor la línea desaparece. `--input` se deriva justamente para eso y mide `3.53:1` contra el fondo
de página y `3.23:1` contra `--muted` en tema claro; `4.60:1` y `3.44:1` en oscuro. La diferencia
entre los dos tokens no es de gusto: uno decora, el otro delimita.

El fondo del campo es `--background` y no `--card`. Contra el blanco de página la diferencia no se
ve en claro, pero en oscuro sí: una tarjeta sobre un fondo oscuro tiene superficie propia, y un campo
adentro de esa tarjeta se lee como parte de ella si hereda el color en vez de recortarse del fondo.

## Los cuatro estados

| Estado | Cómo se declara | Qué cambia |
| --- | --- | --- |
| Reposo | `border-input bg-background` | nada: es el estado base |
| Foco | `focus-visible:outline-3 focus-visible:outline-offset-2 focus-visible:outline-ring` | el anillo, con el borde intacto |
| Inválido | `aria-invalid:border-destructive` | sólo el borde |
| Deshabilitado | `disabled:bg-muted disabled:text-muted-foreground` | la superficie y el texto |

El foco usa `:focus-visible` y no `:focus`, para no encender el anillo con un clic de ratón. El
anillo es el mismo del botón: `3px solid var(--ring)`, `outline-offset: 2px`, medido contra la
superficie de la página y no contra el relleno del control. Sobre el pozo `--muted` el anillo mide
`5.63:1` en claro y `8.37:1` en oscuro; sobre el fondo de página, `6.14:1` y `11.17:1`.

El estado inválido es el borde y nada más. `aria-invalid` no toca el anillo, no cambia la opacidad y
no agrega iconos: un campo inválido y enfocado muestra las dos cosas a la vez, y el artboard tiene
una muestra para probarlo. Cuando lleguen `field` y `form` en la v0.2, el mensaje de error es texto
debajo del campo, no un reemplazo del anillo.

Deshabilitado no es inválido ni vacío: es un campo que existe y no acepta edición. Por eso conserva
su borde a `--input` y pinta el texto con `--muted-foreground` sobre `--muted`, la pareja que la hoja
mide a `5.08:1` en claro y `5.20:1` en oscuro.

## El piso de 44 px y por qué nunca se fija la altura

Las clases base declaran `min-h-11`, que son 44 px. `text-base` es 1rem y el campo lleva
`px-3 py-2`, así que el alto real es el piso mientras el valor entra en una línea y crece cuando no
entra. Con `height` fijo, un correo largo o un nombre compuesto se recortarían justo en el caso que
hay que soportar, y el piso se cumpliría igual: fijar la altura no es cumplir el contrato, es
esquivarlo.

`scripts/check_input.py` resuelve esa declaración con el mismo resolvedor que el botón
(`scripts/control_height.py`), y falla cuando:

- el piso resuelve a menos de 44 px, o no hay piso;
- hay una altura fija además del piso;
- aparece una utilidad que recorta el valor (`truncate`, `line-clamp`, `overflow-hidden`,
  `whitespace-nowrap`).

El artboard repite el piso en CSS plano con `min-height: 2.75rem` y sin `height`, y el script
comprueba las dos mitades. Si el espejo del artboard bajara de 44 px, el script lo diría.

## Qué no hace

- No valida. Un `<input>` con `aria-invalid` puesto a mano es el límite de este issue; decidir
  cuándo un valor es inválido es de `field` y `form`.
- No pone etiquetas ni mensajes, y no usa `aria-describedby`. La muestra del artboard lleva
  `aria-label` sólo para que un lector de pantalla tenga algo que decir en una página de muestra.
- No estiliza `type="file"`: el navegador lo dibuja con su propio control y disfrazarlo de campo de
  texto es peor que dejarlo como está.
- No renderiza. Lee clases y CSS declarados, así que el navegador sigue siendo la única prueba del
  resultado pintado.
- Los nombres de estado del artboard se buscan como subcadena, así que `inválido y enfocado` cuenta
  como muestra de `inválido`. Es a propósito: la muestra extra existe para probar que los dos
  estados conviven, no para escapar del chequeo.

## Cómo se verifica

```sh
sh scripts/check.sh              # tokens, artboard, altura del botón, contrato del input y el resto
sh scripts/check_input_test.sh   # los casos que prueban que el contrato del input falla
sh scripts/verify_tokens_test.sh # los que prueban que la prohibición del blanco sobre oro falla
```

El segundo comando muta una copia del componente y del artboard para probar que fallan un piso de
34 px, un borde en `--border`, un placeholder sin token, un inválido sin cambio de borde, un inválido
que apaga el anillo, un deshabilitado sin `--muted`, una altura fija, una utilidad de recorte, una
muestra de estado renombrada y tres reglas del artboard que tapan lo que el contrato pide.
