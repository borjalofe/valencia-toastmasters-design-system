# Campo de varias líneas

`registry/ui/textarea.tsx` es un `<textarea>` con la misma capa de borde, foco y estado inválido que el campo de texto, un piso derivado de tres líneas y redimensión vertical. Este documento explica por qué cada una de esas tres cosas se declara como se declara.

## Archivos

| Archivo | Qué contiene |
| --- | --- |
| `registry/ui/textarea.tsx` | El componente: piso de tres líneas, `resize-y` y la capa de borde compartida |
| `registry/ui/input.tsx` | El molde: la misma capa, con piso de 44 px y una sola línea |
| `scripts/field_contract.py` | Las reglas de campo que las dos formas comparten, en un solo lugar |
| `scripts/check_textarea.py` | El contrato propio: piso de tres líneas, eje de redimensión y ausencia de autosize |
| `scripts/check_textarea_test.sh` | Los 18 casos que prueban que ese contrato falla cuando debe fallar |
| `scripts/artboard_css.py` | La lectura del `<style>` del artboard, compartida con `input` y `label` |
| `design/system.html` | La sección `#textarea`, con cinco muestras en claro y en oscuro |
| `design/system.md` | La fila de `textarea` en las reglas de componente |
| `docs/input.md` | El contrato de campo de una línea, del que éste hereda la capa de borde |

## El mismo borde que el campo de texto

Un formulario donde la línea simple y la línea múltiple dibujan bordes distintos tiene dos contratos. Por eso la capa de borde **no se copia: se comparte**. `scripts/field_contract.py` declara los diez tokens requeridos y las siete prohibiciones, y `check_input.py` y `check_textarea.py` llaman a la misma función. Si mañana el borde cambia de token, cambia en un archivo y los dos chequeos lo exigen a la vez.

La capa compartida es:

| Regla | Tokens | Por qué |
| --- | --- | --- |
| Borde | `border-input` | `--border` es decorativo y no llega a 3:1 |
| Superficie | `bg-background`, `placeholder:text-muted-foreground` | el mismo par medido que el campo de una línea |
| Foco | `focus-visible:outline-3 outline-offset-2 outline-ring` | un solo anillo de 3 px, separado 2 px |
| Inválido | `aria-invalid:border-destructive` | cambia el borde y nada más: el anillo sigue ahí |
| Deshabilitado | `disabled:bg-muted disabled:text-muted-foreground` | el par medido en la hoja de tokens |
| Texto | `text-base` | el tamaño para el que se calculó el piso |

## La redimensión es vertical

El control declara `resize-y` y **no** declara `resize`, `resize-x` ni `resize-none`.

- `resize` (los dos ejes) deja al usuario estirar el borde hacia el costado. El campo se sale de su columna y ninguna hoja de estilos reflowea alrededor de un ancho que el usuario eligió. El ancho lo decide la grilla.
- `resize-x` es el mismo daño, declarado más corto.
- `resize-none` quita el tirador y convierte el campo en algo que no crece: es la negación de la línea múltiple.

La altura sí la puede tocar el usuario: crece hacia abajo, dentro de la columna, y el resto de la página se acomoda porque la altura se reflowea.

## El piso de tres líneas se deriva

El número no se eligió a ojo. La hoja de tokens publica `--text-base` en 1rem y `--leading-normal` en 1.4, así que una línea mide 22.4 px y tres líneas son 67.2 px de texto. Sumando 8 px de relleno arriba, 8 abajo y 1 px de borde de cada lado quedan **85.2 px** como altura mínima real.

El componente pide `min-h-22` (88 px) y el artboard `min-height:5.5rem`, los dos por encima del mínimo y sobre el paso de 4 px de la escala de control. `check_textarea.py` no lleva esos números escritos: lee `--text-base` y `--leading-normal` de `preset/tokens.css` en cada corrida, calcula el piso (hoy 86 px por el redondeo hacia arriba de 85.2) y falla si el piso declarado queda por debajo. Cambiar la escala tipográfica en la hoja mueve el piso con ella, sin editar el chequeo; si la hoja deja de declarar cualquiera de los dos tokens, el chequeo falla en vez de adivinar.

## El texto largo hace scroll interno

El piso es un piso, no una altura. La regla no declara `height`, así que el navegador decide la altura del campo entre el piso y lo que el usuario haya estirado, y el contenido que no entra **hace scroll dentro del campo**. Eso es comportamiento del navegador para un `<textarea>`; lo que el chequeo puede exigir, y exige, es que nadie lo apague:

- ninguna declaración `height` en `.textarea`;
- ningún `overflow:hidden`, que cortaría el texto sin dejar verlo;
- ninguna altura fija en el componente, que haría lo mismo desde la clase.

La muestra «texto largo con scroll interno» de la sección lleva nueve líneas de nombres en las dos matrices, así que la prueba pintada se ve al abrir el archivo.

## Qué no hace

- **No hace autosize.** No hay medición por JavaScript ni `field-sizing-content` en CSS: las dos cosas quitan el piso y el scroll interno, que son las dos promesas de esta forma. El chequeo prohíbe cualquier token `field-sizing-*`.
- **No cuenta caracteres.** No hay contador, ni `maxlength` por defecto, ni mensaje de límite.
- **No reimplementa el campo de texto.** `input.tsx` sigue siendo el de una línea, con su piso de 44 px.
- **No valida.** El estado inválido es una declaración del consumidor (`aria-invalid`); el componente no decide cuándo un valor es inválido.
- **No trae etiqueta.** La asociación es del consumidor: `Label` con `htmlFor` obligatorio, y el control con su `id`.

## Cómo se verifica

```
python3 scripts/check_textarea.py      # el contrato: 48 comprobaciones
sh scripts/check_textarea_test.sh      # 20 casos de mutación sobre una copia
python3 scripts/check_artboard.py      # la sección existe y tiene forma
npm run check                          # la cadena completa
```

`check_textarea.py` lee declaraciones, no renderiza: comprueba qué tokens y qué propiedades están escritos. La prueba de lo que se ve es `design/system.html` en el navegador, con las dos matrices y las cinco muestras.

El fixture no se afloja cuando falla. Cada caso rompe **una** regla en una copia (`mktemp -d`) y exige exit 1 con el mensaje exacto:

| Caso | Rotura esperada |
| --- | --- |
| Piso del componente | `min-h-22` → `min-h-11`, por debajo de tres líneas |
| Escala tipográfica | `--text-base` 1rem → 2rem en la hoja: el mismo 88 px deja de alcanzar |
| Escala ausente | se quita `--leading-normal`: el chequeo falla en vez de adivinar |
| Redimensión ausente | sin `resize-y` |
| Dos ejes | `resize-y` → `resize` |
| Eje horizontal | `resize-y` → `resize-x` |
| Autosize | se agrega `field-sizing-content` |
| Borde | `border-input` → `border-border` |
| Anillo | se quita `focus-visible:outline-ring` |
| Tamaño | `text-base` → `text-sm` |
| Recorte | se agrega `truncate` |
| Piso del artboard | `min-height` de 5.5rem → 3rem |
| Redimensión en la hoja | `resize:vertical` → `resize:both` |
| Scroll apagado | se agrega `overflow:hidden` |
| Altura fija | se agrega `height:3rem` |
| Inválido | se quita `border-color:var(--destructive)` |
| Deshabilitado | `background:var(--muted)` → `var(--background)` |
| Ceguera de tema | sólo la matriz oscura pierde el nombre `deshabilitado` |
| Regla ausente | `.textarea` deja de existir como selector |
| Verde de partida | el conjunto sin mutar pasa las 48 |
