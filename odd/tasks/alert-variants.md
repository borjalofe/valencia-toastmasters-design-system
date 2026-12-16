# V01-13 · Alert con cuatro variantes semánticas y contraste auditado (issue #13)

Rama `issue/13-alert`. La especificación es el cuerpo del issue #13; abajo se cita verbatim.

## Specs

- S1. «`registry/ui/alert.tsx` con variantes `info` (`--info-surface`/`--info-surface-foreground`), `success` (`--success-surface`/`--success-surface-foreground`), `warning` (`--warning`/`--warning-foreground`) y `destructive` (`--destructive` como borde y como texto sobre superficie clara), más `title` y `description`, icono opcional de `lucide-react` con texto alterno, y `role` correcto según severidad.»
- S2. «Sección `#alert` en el artboard.»
- S3. «No hay alertas descartables ni temporizadas. No se agregan variantes fuera de las cuatro. No se usa `sonner` (v0.7) para anuncios persistentes.»
- S4. «El artboard muestra las cuatro variantes en claro y en oscuro.»
- S5. «Cada pareja texto/fondo declarada supera 4.5:1 y el verificador la comprueba; `warning` conserva `#fffaba` con `#5e6b74` (5.13:1).»
- S6. «La variante `success` usa `#2d5c30` sobre `#dff0d8` y nunca el verde Bootstrap crudo.»
- S7. «La variante `destructive` se anuncia con `role="alert"`; las otras tres, con `role="status"`.»
- S8. «`npm run check` sale 0.»
- S9. «Tabla de variantes de alerta en `design/system.md` con el token de cada una y el motivo de la derivación de `success`.»
- S10. «`python3 scripts/verify_tokens.py` → exit 0 con las cuatro parejas por tema. `npm run check` → exit 0.»

## Tasks

| Task | Specs | Route | Commit |
| --- | --- | --- | --- |
| T1 dependency, trace and branch | S1 | inline | `32bad86` (base), rama `issue/13-alert` |
| T2 registry/ui/alert.tsx | S1, S3, S6, S7 | inline | `7fb1c9c` |
| T3 artboard #alert section and CSS | S2, S4 | inline | `7fb1c9c` |
| T4 pairs, check_alert.py, fixtures, chain | S5, S8, S10 | inline | `a4c6f0c` |
| T5 design/system.md table and docs/alert.md | S9 | inline | `7fb1c9c` |
| T6 verification, slice and PR | S8, S10 | inline | commit de evidencia |

## Log

L1. Usuario: «mergeada, continúa con #13» — cuerpo del issue #13 (V01-13) como especificación.

L2. Decisión de implementación: el icono se tipa como `React.ReactNode` y el componente no importa `lucide-react`, para no sumar una dependencia de ejecución que ningún test ejercita; `lucide-react` queda documentado como la fuente de los iconos y el artboard dibuja SVG en línea porque es HTML estático. El tipo exige `iconLabel` cuando hay `icon` y el envoltorio es `role="img"` con `aria-label`, así el glifo nunca carga el significado solo.

L3. Slice: 948 líneas cambiadas en 2 commits sobre `issue/13-alert`, por encima del slice de ~400. Se entrega como un PR único que cierra #13, igual que #11 y #12: los dos commits separan el componente y su documentación (`7fb1c9c`) del contrato y su cadena de checks (`a4c6f0c`).

L4. Evidencia: `npm run check` exit 0 (tokens 74, artboard 53, button 37, input 37, textarea 48, label 40, select 87, checkbox 72, radio group 94, switch 109, alert 71, tipos 2+3+3+3, registry build skipped); `sh scripts/check_alert_test.sh` 32 casos, 0 fallos; `sh scripts/alert_type_test.sh` 3 casos, 0 fallos; `sh scripts/check_chain_test.sh` OK; `sh scripts/check_artboard_test.sh` OK; `sh scripts/check_switch_test.sh` 35 casos, 0 fallos. Ratios medidos: info 4.53/9.35, success 6.55/9.78, warning 5.13/9.38, destructive 5.85/4.75. `git status --porcelain` vacío antes de commitear y después.

L5. Disposición de revisión: `assess` devolvió `reviewDue: true` (riesgo alto por el workflow y `scripts/check.sh` compartidos). Ante el quinto fallo esperable del revisor `nan/glm5.3-flash` (4 fallos consecutivos agotando el presupuesto de salida en #92, #10, #11 y #12), el humano eligió con `ask_user_choice` «Dejar #13 sin revisión nativa». No se invocó `gentle_review` para este candidato y no hay linaje abierto.
