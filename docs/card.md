# Card

`registry/ui/card.tsx` es una superficie con borde que se eleva en hover. En reposo no tiene sombra; la elevación llega como `--shadow-card` más una subida de 2 px, sin tocar la caja.

## Archivos

| Archivo | Qué hace |
| --- | --- |
| `registry/ui/card.tsx` | El componente: `Card`, `CardHeader`, `CardTitle`, `CardDescription`, `CardContent`, `CardFooter` y la variante `navy` |
| `design/system.html` | Sección `#card` con tarjeta simple, con imagen, con acciones, navy y la muestra del estado hover, en claro y en oscuro |
| `scripts/check_card.py` | 65 comprobaciones sobre las declaraciones, el marcado, el CSS y las parejas de contraste |
| `scripts/check_card_test.sh` | 35 casos de mutación que prueban que el chequeo falla |
| `scripts/card_type_test.sh` | Compila el componente tres veces: una variante que no existe no compila |

## Reposo y hover

```tsx
<Card>
  <CardHeader>
    <CardTitle>Reunión de práctica</CardTitle>
    <CardDescription>Todos los martes a las 19:00 en el Aula 2.</CardDescription>
  </CardHeader>
  <CardContent>Abrimos con discursos de dos minutos y cerramos con evaluación.</CardContent>
  <CardFooter>…</CardFooter>
</Card>
```

- **Reposo.** El borde es `--border`, la superficie es `--background` y `box-shadow` calculado es `none`. El radio sale de `--radius-lg`.
- **Hover.** Se suman `--shadow-card` y `translateY(-2px)`, sobre `--duration-base` y `--ease-in-out`. El chequeo falla si aparece cualquier `hover:` que cambie tamaño de caja o de texto, si la transición no está acotada a `box-shadow` y `transform`, o si el CSS del artboard usa `scale(`.
- **Movimiento reducido.** `motion-reduce:transition-none` apaga la transición; el desplazamiento de 2 px queda como cambio de estado, no como animación.

La tarjeta del sitio de referencia tiene sombra fuerte en reposo y `scale(1.03)` en hover. Las dos cosas quedan afuera: dos movimientos simultáneos marean y el `scale` reescala el texto, así que los cortes de línea cambian a mitad del hover. La desviación está declarada en `docs/design-system-brief.md`, sección 7.

## Variante navy

| Variante | Superficie | Texto | Claro | Oscuro |
| --- | --- | --- | --- | --- |
| `default` | `--background` sobre `--border` | `--foreground` | 15.52:1 | 13.63:1 |
| `navy` | `--info` | `--info-foreground` | 10.80:1 | 6.77:1 |

`data-variant="navy"` pinta el panel navy del sitio de referencia con el mismo par auditado del botón `info`. La descripción usa `--muted-foreground` en `default` y cambia a `--info-foreground` en navy: `--muted-foreground` sobre `--info` cae a 1.95:1.

Las parejas de la descripción (`muted-foreground on background`) y de navy (`info-foreground on info`, claro y oscuro) están medidas en `scripts/verify_tokens.py`, y `check_card.py` comprueba que sigan declaradas.

## Qué no hace

- **No usa sombra en reposo.** El chequeo falla si aparece una clase `shadow-` fuera de `hover:`.
- **No escala.** No hay `scale(` en el componente ni en la hoja del artboard.
- **No es un carrusel ni una tarjeta circular de retrato.** Las dos cosas son backlog del sitio, no de v0.1.
- **No renderiza.** `check_card.py` lee declaraciones, marcado, CSS y parejas de tokens; que la sombra y el desplazamiento se vean lo prueba el artboard en el navegador.

## Verificación

```sh
python3 scripts/check_card.py      # 65 comprobaciones
sh scripts/check_card_test.sh      # 35 casos, 0 fallos
sh scripts/card_type_test.sh       # 3 casos, 0 fallos
python3 scripts/verify_tokens.py   # 74 comprobaciones
```

`npm run check` corre todo lo anterior junto con el resto de los contratos y los tipos.
