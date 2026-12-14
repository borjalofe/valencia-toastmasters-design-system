# Label

`registry/ui/label.tsx` names a control. It does not decorate text.

## Archivos

| Archivo | Qué hace |
| --- | --- |
| `registry/ui/label.tsx` | El componente: `htmlFor` obligatorio, marcador de obligatorio en texto y variante `row` |
| `design/system.html` | Sección `#label` con las tres muestras en claro y oscuro |
| `scripts/check_label.py` | 40 comprobaciones sobre las declaraciones y el marcado de la sección |
| `scripts/check_label_test.sh` | 15 casos de mutación que prueban que el chequeo falla |
| `scripts/label_type_test.sh` | 2 casos que compilan: con `htmlFor` pasa, sin él falla con `TS2741` |

## La asociación no es proximidad

Un texto al lado de un campo no lo nombra. El nombre viaja por `htmlFor` en la etiqueta y `id` en el control; sin ese par, el campo no tiene nombre para quien no ve la pantalla, y el diseño se ve igual. Por eso `htmlFor` es una prop **obligatoria** del tipo, no una recomendación de la documentación:

```tsx
<Label htmlFor="email">Correo electrónico</Label>
<Input id="email" type="email" />
```

Sin `htmlFor` el archivo no compila. Es la única forma de que la regla sobreviva a la prisa, porque el `check_label.py` sólo puede leer lo que está escrito: la garantía de que nadie la omita vive en el sistema de tipos.

## El marcador no es un color

El marcador de obligatorio tiene tres canales y ninguno alcanza solo:

| Canal | Visible | Anunciado | Por qué |
| --- | --- | --- | --- |
| Asterisco | `*` en `--destructive` | oculto con `aria-hidden="true"` | Un glifo no es una palabra, y «asterisco» no informa |
| Texto alterno | `sr-only` | «(obligatorio)» | Es lo que el lector pronuncia después del nombre |
| Estado del control | nada | `aria-required` en el campo | El control confirma lo que la etiqueta dice |

La coma de `aria-hidden` es deliberada: el asterisco es decoración para quien mira y ruido para quien escucha. El color no es el aviso; el aviso es la palabra.

## Los cuatro estados del componente

| Estado | Clases | Token |
| --- | --- | --- |
| Reposo | `text-foreground text-sm font-semibold` | `--foreground` |
| En fila | `flex items-center gap-2 font-normal` | — |
| Obligatorio | `text-destructive` en el asterisco, `sr-only` en el texto | `--destructive` |
| Deshabilitado | no existe como variante: la etiqueta no se apaga | — |

Una etiqueta deshabilitada no se apaga: un control apagado sigue necesitando nombre, y una etiqueta gris sobre gris deja de nombrarlo. El estado deshabilitado es del campo, y el campo lo resolvió V01-06.

## Qué no hace

- **No flota.** No hay `transition`, `translate`, `scale` ni `animate-` en el componente ni en las reglas del artboard, y el chequeo falla si aparecen. Una etiqueta que se mueve obliga a recordar lo que ya no está en su lugar.
- **No valida.** No sabe si el campo está vacío ni si el correo es válido; eso es `form`, en v0.2.
- **No renderiza.** `check_label.py` lee declaraciones y marcado. Que la página pintada sea correcta lo prueba el navegador, y que el nombre se anuncie lo prueba una pasada con lector de pantalla, que ninguna herramienta de este repositorio puede hacer por vos.
- **No distingue un `htmlFor` vacío.** `htmlFor=""` compila. El tipo garantiza que la prop exista, no que apunte a algo; para eso está `check_label.py`, que resuelve cada `for` del artboard contra los `id` de su sección. Un chequeo que afirmara lo contrario estaría midiendo una intención.
- **No acepta `aria-labelledby`.** El componente usa `htmlFor`; `aria-labelledby` sigue siendo válido en HTML y queda fuera de este componente a propósito, para que el registro tenga una forma y no dos.

## Verificación

```sh
python3 scripts/check_label.py      # 40 comprobaciones
sh scripts/check_label_test.sh      # 15 casos de mutación
sh scripts/label_type_test.sh       # 2 casos de compilación
npm run check                       # la cadena completa
```

El primer comando es verde sobre los archivos reales y eso no dice nada por sí solo: lo que le da dientes es el segundo, que rompe una regla por caso —`htmlFor` opcional, etiqueta sin asociación, tamaño perdido, marcador sin `aria-hidden`, marcador sin palabra, `transition`, `for` que apunta a ninguna parte, `.sr-only` borrado, texto sin `--foreground`, control sin `aria-required`, fila que se pinta como bloque, muestra que falta en una sola matriz— y exige que el chequeo nombre la que rompió.

## La pasada con lector de pantalla

El criterio 3 del issue pide una pasada manual, con herramienta y versión registradas. Este repositorio no la puede automatizar: un lector de pantalla necesita un escritor de pantalla, no un archivo de texto. Los pasos, cuando la corras:

1. Abrí `design/system.html` en el navegador.
2. Recorré con Tab hasta el campo de la muestra «label con marcador de obligatorio».
3. El lector debe anunciar el nombre del campo, no el asterisco, y la palabra «obligatorio».
4. Anotá herramienta, versión y resultado en el PR del issue.
