# V01-12 · Switch con estado anunciado y área táctil de 44 px

Issue #12, rama `issue/12-switch`, milestone M1.

## Specs

S1. «`registry/ui/switch.tsx` (Radix) con pista en `--primary` cuando está encendido y `--brand-surface-500` cuando está apagado, pulgar con contraste contra la pista, área táctil de 44 px, foco `--ring` y etiqueta asociada.»

S2. «Sección `#switch` en el artboard.»

S3. «No se usa para acciones que se aplican al instante sin confirmación visible. No reemplaza a checkbox en formularios de envío.»

S4. «El artboard muestra encendido, apagado, deshabilitado y con foco.»

S5. «El estado se anuncia como `on`/`off` y no depende sólo del color: la posición y el pulgar cambian.»

S6. «El contraste del pulgar contra la pista es de al menos 3:1 en claro y en oscuro; el verificador lo comprueba.»

S7. «`npm run check` sale 0.»

S8. «Capturas de los cuatro estados, los ratios del pulgar y la salida de `npm run check`.»

S9. «Fila de `switch` en las reglas de componente de `design/system.md`, con la diferencia de uso frente a `checkbox`.»

S10. «`python3 scripts/verify_tokens.py` → exit 0 con la pareja del pulgar. `npm run check` → exit 0.»

## Tasks

| ID | Specs | Route | Commit |
| --- | --- | --- | --- |
| T1 | S1 | inline | 35893c1 |
| T2 | S1, S5 | inline | 35893c1 |
| T3 | S2, S4 | inline | 98450ba |
| T4 | S4-S6, S10 | inline | 98450ba |
| T5 | S3, S9 | inline | 82f7be1 |
| T6 | S7, S8, S10 | inline | 5002029 |

## Log

L1. Usuario: "mergeada, continúa con #12"

L2. Decisión de diseño del pulgar: ningún token semántico es oscuro en los dos temas (en `.dark` los tokens oscuros pasan a claros o al revés), así que el pulgar apagado usa la primitiva `--brand-ink-900` (#1d252c, mismo valor en ambos temas) y el encendido usa `--primary-foreground`. Sin cambios de valor, nombre ni capa de token.

L3. Slice: 1005 authored changed lines in 3 commits (35893c1, 98450ba, 82f7be1). El contrato, la sección del artboard, las parejas de tokens, el fixture y la documentación son una sola unidad de comportamiento, así que se entregan como un PR único; se registra el límite del slice de ~400 líneas.

L4. Evidencia de S10: `python3 scripts/verify_tokens.py` → 69 checks, exit 0, con las cuatro parejas del pulgar (claro encendido 10.08:1, claro apagado 11.76:1, oscuro encendido 11.52:1, oscuro apagado 11.76:1). `npm run check` → exit 0; `check_switch.py` 109/109, `check_switch_test.sh` 35/35, `switch_type_test.sh` 3/3, `check_artboard.py` 48/48, `verify_tokens_test.sh` 8/8, `check_chain_test.sh` OK.

L5. Verificación independiente (`gentle-ai-verify`, task `mxp4efh2-a-gvfr`): S1-S7, S9 y S10 PASS; S8 UNPROVEN sólo en las capturas de los cuatro estados (requieren navegador) y PASS en ratios y salida de `npm run check`. `git status --porcelain` vacío antes y después.

L6. Revisión nativa: `gentle_review_run` con lentes readability y reliability, tier high (permisos de ejecución y scripts de shell). El revisor `nan/glm5.3-flash` agotó el presupuesto de salida en `review-reliability` (49.772 tokens de razonamiento sobre 65.536, `stopReason: length`), cuarto fallo del mismo modelo tras #92, #10 y #11. El linaje `review-8d394b41ca0c3037` queda sin quemar. El humano eligió «Dejar el PR sin revisión nativa» (`leave-unreviewed`); no se invoca la revisión de nuevo para este candidato.
