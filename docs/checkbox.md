# Checkbox

`registry/ui/checkbox.tsx` marca una casilla. El estado vive en Radix; el componente decide el tamaño, el color y el nombre.

## Archivos

| Archivo | Qué hace |
| --- | --- |
| `registry/ui/checkbox.tsx` | El componente: raíz Radix, caja de 18 px dentro de un área de 44 px, dos glifos y ninguna declaración de `aria-checked` |
| `design/system.html` | Sección `#checkbox` con las cinco muestras en claro y oscuro |
| `scripts/check_checkbox.py` | 72 comprobaciones sobre las declaraciones, el marcado y el CSS de la sección |
| `scripts/check_checkbox_test.sh` | 25 casos de mutación que prueban que el chequeo falla |

## El cuadrado no es el área táctil

La caja mide 18 px y el botón que la contiene mide 44 px por 44 px (`min-h-11` y `min-w-11`). Son dos elementos distintos a propósito: la raíz de Radix es el control y la caja es una marca `aria-hidden="true"` adentro. Si el cuadrado fuera el control, agrandarlo hasta 44 px sería la única forma de que el pulgar acierte, y una casilla de 44 px deja de leerse como casilla. Así el objetivo cumple el piso sin tocar el dibujo.

| Regla | Declarada | Medido |
| --- | --- | --- |
| Área táctil | `min-h-11 min-w-11` | 44 px por 44 px |
| Caja | `size-[18px]` | 18 px |
| Separación con la etiqueta | `gap:.5rem` en `.checkbox-row` | 8 px |
| Sin altura fija | el chequeo falla si la raíz fija `h-` o `size-` | el piso no se recorta |

## Tres estados, no dos

La casilla tiene un estado más que el resto de los campos, y no se puede dibujar como si fuera el marcado:

| Estado | En el DOM | Clases | Token |
| --- | --- | --- | --- |
| Sin marcar | `aria-checked="false"` | `border-input bg-background` | `--input` sobre `--background` (3.53:1 / 4.60:1) |
| Marcado | `aria-checked="true"` | `group-data-[state=checked]:bg-primary` | `--primary-foreground` sobre `--primary` (10.08:1 / 11.52:1) |
| Indeterminado | `aria-checked="mixed"` | `group-data-[state=indeterminate]:bg-primary` | el mismo par que marcado, con un guión |
| Deshabilitado | `disabled`, `data-disabled` | `group-data-[disabled]:bg-muted` | `--muted-foreground` sobre `--muted` (5.08:1 / 5.20:1) |
| Foco | `:focus-visible` | `focus-visible:outline-3`, `outline-offset-2`, `outline-ring` | `--ring` (6.14:1 / 11.17:1) |

El componente **no declara `aria-checked`**. Radix traduce `checked="indeterminate"` a `aria-checked="mixed"` por su cuenta; escribir el atributo a mano crea una segunda fuente de verdad que en algún momento discrepa de la primera, y el lector anuncia entonces el estado equivocado. El estado indeterminado se anuncia como «mixed» y no se confunde con marcado porque el glifo también es otro: dos `<svg>` separados, uno con la tilde y otro con el guión, cada uno visible sólo en su estado. Un tilde atenuado se ve como marcado para quien no escucha el anuncio.

## Deshabilitado por especificidad

La lista de `disabled` repite `border-input` y `bg-muted` después de las reglas de marcado. La combinación importa: un checkbox marcado y deshabilitado tiene que leerse deshabilitado, y su borde no vuelve a `--primary`. El atenuado es el par `--muted` / `--muted-foreground`, nunca `opacity`: la opacidad además apaga el anillo de foco y vuelve ilegible el texto para quien lo escucha.

## La etiqueta nombra el control

Igual que `label`, la asociación es `htmlFor` en la etiqueta e `id` en la raíz. `check_checkbox.py` resuelve cada `<label for>` de la sección contra los `id` de la misma sección; un `for` que no apunta a nada falla.

```tsx
<Checkbox id="newsletter" defaultChecked={false} />
<Label htmlFor="newsletter">Quiero recibir el boletín</Label>
```

## Qué no hace

- **No es un grupo.** No hay `radio-group` (V01-11) ni una lista de checkboxes con lógica de «seleccionar todo»: si un estado afecta a varios controles, ese es otro componente.
- **No escribe su propio manejador de teclado.** `Space` marca y desmarca porque Radix renderiza un `button` con `role="checkbox"`; un `onKeyDown` propio duplicaría ese contrato y competiría con el del primitivo.
- **No valida.** Un checkbox no es un campo obligatorio en este sistema todavía; `aria-invalid` no tiene forma canónica en una casilla, que no es un campo de entrada de texto.
- **No renderiza.** `check_checkbox.py` lee declaraciones, marcado y CSS. Que el círculo de foco se dibuje y el área táctil se sienta lo prueba una captura del artboard en el navegador.

## Verificación

```sh
python3 scripts/check_checkbox.py      # 72 comprobaciones
sh scripts/check_checkbox_test.sh      # 25 casos, 0 fallos
python3 scripts/check_artboard.py      # artboard, cuatro comprobaciones
```

`npm run check` corre todo lo anterior junto con tokens y tipos.
