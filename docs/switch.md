# Switch

`registry/ui/switch.tsx` enciende y apaga un ajuste que se aplica al instante. El estado vive en Radix; el componente decide el tamaño, el color y el nombre.

## Archivos

| Archivo | Qué hace |
| --- | --- |
| `registry/ui/switch.tsx` | El componente: raíz Radix de 44 px, pista de 40 × 24 px, pulgar que viaja y ninguna declaración de `aria-checked` |
| `design/system.html` | Sección `#switch` con las cuatro muestras en claro y oscuro |
| `scripts/check_switch.py` | 109 comprobaciones sobre las declaraciones, el marcado, el CSS y las parejas de contraste |
| `scripts/check_switch_test.sh` | 35 casos de mutación que prueban que el chequeo falla |
| `scripts/switch_type_test.sh` | Compila el componente tres veces: sin nombre no compila |

## El estado se anuncia y se ve

La raíz es un `button` con `role="switch"` que Radix marca con `aria-checked`. El lector anuncia «switch, activado» o «switch, desactivado»; el componente no escribe `aria-checked` a mano porque sería una segunda fuente de verdad frente a Radix, igual que en `checkbox`.

El estado no depende sólo del color: el pulgar se mueve 16 px y además cambia de relleno.

| Estado | En el DOM | Clases | Token |
| --- | --- | --- | --- |
| Apagado | `aria-checked="false"` | `bg-[var(--brand-surface-500)]` en la pista, `bg-[var(--brand-ink-900)]` en el pulgar | `#1d252c` sobre `#e0e0e0` (11.76:1 en claro y en oscuro) |
| Encendido | `aria-checked="true"` | `group-data-[state=checked]:bg-primary`, `translate-x-4`, `bg-primary-foreground` | `--primary-foreground` sobre `--primary` (10.08:1 en claro, 11.52:1 en oscuro) |
| Deshabilitado | `disabled`, `data-disabled` | `group-data-[disabled]:bg-muted`, `bg-muted-foreground` | `--muted-foreground` sobre `--muted` (5.08:1 / 5.20:1) |
| Foco | `:focus-visible` | `focus-visible:outline-3`, `outline-offset-2`, `outline-ring` | `--ring` (6.14:1 / 11.17:1) |

El pulgar apagado usa la primitiva `--brand-ink-900` y no un token semántico porque ningún semántico es oscuro en los dos temas: en `.dark` los tokens oscuros pasan a claros y el pulgar desaparecería sobre la pista gris. Las cuatro parejas del pulgar están declaradas en `scripts/verify_tokens.py`, que las mide en ambos temas y falla por debajo de 3:1.

## El área táctil y la pista

La raíz mide 44 px por 44 px (`min-h-11` y `min-w-11`) y la pista es un elemento distinto adentro, de 40 × 24 px con `p-1`. Si la píldora fuera el control, agrandarla hasta 44 px sería la única forma de acertar con el pulgar; así el objetivo cumple el piso sin tocar el dibujo.

| Regla | Declarada | Medido |
| --- | --- | --- |
| Área táctil | `min-h-11 min-w-11` | 44 px por 44 px |
| Pista | `h-6 w-10` | 40 px por 24 px |
| Pulgar | `size-4` | 16 px |
| Recorrido | `translate-x-4` | 16 px |
| Separación con la etiqueta | `gap:.5rem` en `.switch-row` | 8 px |
| Sin altura fija | el chequeo falla si la raíz fija `h-` o `size-` | el piso no se recorta |

## Deshabilitado por especificidad

La pista toma `--muted` y el pulgar `--muted-foreground`, nunca `opacity`: la transparencia apaga también el anillo de foco y borra el contraste del pulgar contra la pista. Un switch encendido y deshabilitado se lee deshabilitado porque esas clases van después de las de encendido.

## La etiqueta nombra el control

El control se nombra con `aria-labelledby` sobre su etiqueta y la etiqueta lo apunta con `for`, igual que en `checkbox`. El tipo exige `aria-label` o `aria-labelledby`: un switch sin nombre se anuncia como un «switch» suelto y no compila.

```tsx
<Switch id="recordatorios" aria-labelledby="recordatorios-name" defaultChecked />
<Label id="recordatorios-name" htmlFor="recordatorios">Recordatorios por correo</Label>
```

## Qué no hace

- **No es un checkbox.** Un switch aplica el cambio en el acto y el resultado se ve enseguida; no se usa para acciones que necesitan una confirmación visible, ni reemplaza a un checkbox en un formulario de envío.
- **No escribe su propio `aria-checked`.** Radix ya lo pone; una copia local discrepa tarde o temprano.
- **No escribe su propio manejador de teclado.** `Space` y `Enter` los atiende Radix sobre el `button` con `role="switch"`.
- **No renderiza.** `check_switch.py` lee declaraciones, marcado, CSS y parejas de tokens. Que el pulgar viaje y el anillo se dibuje lo prueba una captura del artboard en el navegador.

## Verificación

```sh
python3 scripts/check_switch.py      # 109 comprobaciones
sh scripts/check_switch_test.sh      # 35 casos, 0 fallos
sh scripts/switch_type_test.sh       # 3 casos, 0 fallos
python3 scripts/check_artboard.py    # artboard, 48 comprobaciones
```

`npm run check` corre todo lo anterior junto con tokens y tipos.
