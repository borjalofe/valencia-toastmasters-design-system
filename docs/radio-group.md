# Radio group

`registry/ui/radio-group.tsx` envuelve `@radix-ui/react-radio-group`. La raíz es el grupo con `role="radiogroup"`; cada ítem es un botón con `role="radio"`.

## Archivos

| Archivo | Qué es |
| --- | --- |
| `registry/ui/radio-group.tsx` | `RadioGroup`, `RadioGroupItem` y las listas de clases exportadas. |
| `scripts/check_radio_group.py` | El contrato: componente, artboard y CSS de la sección. |
| `scripts/check_radio_group_test.sh` | Cada regla del contrato rota en una copia y el check tiene que fallar. |
| `scripts/radio_group_type_test.sh` | Compila el componente tres veces: sin nombre no compila. |
| `design/system.html` | Sección `#radio-group` con los cuatro estados en los dos temas. |

## Un grupo de radios, un nombre

Un grupo sin nombre no dice qué se está eligiendo. Por eso `RadioGroupProps` omite `aria-label` y `aria-labelledby` del tipo de Radix y los vuelve a exigir: uno de los dos es obligatorio y omitirlos es un error de compilación. En el artboard el nombre llega por `aria-labelledby` sobre la etiqueta del grupo, y el check resuelve que el `id` exista dentro del grupo; cada ítem se nombra con `<label for>` apuntando al `id` del botón.

## Las flechas y el foco son del mismo dueño

Radix `RadioGroup` mueve la selección y el foco juntos con las flechas y deja una sola parada de `Tab` por grupo. El componente no declara `onKeyDown`, `onKeyUp` ni `onKeyPress`: un manejador propio movería el foco por un camino distinto del estado y tarde o temprano los desincroniza. El check escanea el código sin comentarios y falla si aparece uno.

Una sola opción es tabulable: la elegida, o la primera cuando no hay ninguna. Las demás llevan `tabindex="-1"`, que es lo que permite que `Tab` salga del grupo de una vez.

## El círculo no es el área táctil

Cada ítem mide al menos 44 px y el círculo visible 18 px. El círculo toma `--input` de borde y `--background` de fondo; elegido, el borde y el punto pasan a `--primary`; deshabilitado, el borde vuelve a `--input` y el fondo y el punto usan `--muted` / `--muted-foreground`, nunca `opacity`. El anillo de foco es uno solo: 3 px de `--ring` con 2 px de desplazamiento, en `:focus-visible`.

## Qué no hace

- No se convierte en un grupo de checkboxes ni en tarjetas seleccionables: fuera de v0.1.
- No escribe su propio estado ni su propio `aria-checked`: lo hace Radix.
- No declara un alto fijo: el piso de 44 px no infla el círculo.

## Verificación

`python3 scripts/check_radio_group.py` (94 comprobaciones), `sh scripts/check_radio_group_test.sh` (36 casos), `sh scripts/radio_group_type_test.sh` (3 casos). Los tres corren dentro de `npm run check` y en CI.
