# Alert

`registry/ui/alert.tsx` es un mensaje persistente dentro de la página. No es un toast: queda donde el lector puede volver a leerlo, no se descarta y no se apaga solo en v0.1.

## Archivos

| Archivo | Qué hace |
| --- | --- |
| `registry/ui/alert.tsx` | El componente: cuatro variantes, `title` obligatorio, `description` opcional, icono opcional con nombre y `role` derivado de la severidad |
| `design/system.html` | Sección `#alert` con las cuatro variantes en claro y en oscuro |
| `scripts/check_alert.py` | 71 comprobaciones sobre las declaraciones, el marcado, el CSS y las parejas de contraste |
| `scripts/check_alert_test.sh` | 32 casos de mutación que prueban que el chequeo falla |
| `scripts/alert_type_test.sh` | Compila el componente tres veces: un icono sin nombre no compila |

## Cuatro variantes y ninguna más

| Variante | Superficie | Texto | Borde | `role` | Claro | Oscuro |
| --- | --- | --- | --- | --- | --- | --- |
| `info` | `--info-surface` | `--info-surface-foreground` | `--info-surface` | `status` | 4.53:1 | 9.35:1 |
| `success` | `--success-surface` | `--success-surface-foreground` | `--success-surface` | `status` | 6.55:1 | 9.78:1 |
| `warning` | `--warning` (`#fffaba`) | `--warning-foreground` (`#5e6b74`) | `--warning` | `status` | 5.13:1 | 9.38:1 |
| `destructive` | `--background` | `--destructive` | `--destructive` | `alert` | 5.85:1 | 4.75:1 |

`success` no usa el verde Bootstrap crudo (`#5cb85c`): la superficie queda en `#dff0d8` y el texto usa `--success-surface-foreground`, derivado a `#2d5c30`, que lleva el contraste a 6.55:1. `destructive` es la única variante con borde y la única que se anuncia con `role="alert"`; las otras tres usan `role="status"`.

Las ocho parejas (cuatro por tema) están declaradas en `scripts/verify_tokens.py`, que las mide y falla por debajo de 4.5:1; `check_alert.py` comprueba que sigan declaradas.

## El rol sale de la variante

```tsx
const role = variant === "destructive" ? "alert" : "status"
```

Un `role="alert"` interrumpe al lector en el momento en que el mensaje aparece; un `role="status"` espera una pausa. Derivarlo de la variante evita que quien llama anuncie con cortesía un error destructivo, o con urgencia un aviso informativo.

## El icono nunca carga el significado solo

El icono es opcional y es un `ReactNode` que inyecta quien lo usa, por ejemplo un icono de `lucide-react`. Cuando se pasa `icon`, el tipo también exige `iconLabel`: el envoltorio es `role="img"` con `aria-label={iconLabel}` y el glifo adentro queda oculto. Un icono sin nombre no compila.

```tsx
<Alert
  variant="destructive"
  title="No pudimos guardar el formulario"
  description="Revisá los campos marcados y volvé a intentar."
  icon={<CircleAlert aria-hidden="true" />}
  iconLabel="Error"
/>
```

## Qué no hace

- **No se descarta.** No hay botón de cierre ni `onClick` en el componente; el chequeo falla si aparece uno.
- **No se apaga solo.** No hay `useEffect`, `setTimeout` ni `setInterval`.
- **No es un toast.** `sonner` (v0.7) no se usa para anuncios persistentes.
- **No agrega variantes.** Son cuatro y el chequeo compara la lista de claves contra esas cuatro.
- **No renderiza.** `check_alert.py` lee declaraciones, marcado, CSS y parejas de tokens; que los colores se vean lo prueba el artboard en el navegador.

## Verificación

```sh
python3 scripts/check_alert.py      # 71 comprobaciones
sh scripts/check_alert_test.sh      # 32 casos, 0 fallos
sh scripts/alert_type_test.sh       # 3 casos, 0 fallos
python3 scripts/verify_tokens.py    # 74 comprobaciones
```

`npm run check` corre todo lo anterior junto con el resto de los contratos y los tipos.
