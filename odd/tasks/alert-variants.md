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
| T1 dependency, trace and branch | S1 | inline | pendiente |
| T2 registry/ui/alert.tsx | S1, S3, S6, S7 | inline | pendiente |
| T3 artboard #alert section and CSS | S2, S4 | inline | pendiente |
| T4 pairs, check_alert.py, fixtures, chain | S5, S8, S10 | inline | pendiente |
| T5 design/system.md table and docs/alert.md | S9 | inline | pendiente |
| T6 verification, slice and PR | S8, S10 | inline | pendiente |

## Log

L1. Usuario: «mergeada, continúa con #13» — cuerpo del issue #13 (V01-13) como especificación.
