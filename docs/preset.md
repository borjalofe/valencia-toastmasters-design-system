# Preset instalable

`preset/tokens.css` es la hoja canónica del sistema. Contiene las tres capas (marca, semántica y oscura), el bloque `@theme inline` que expone las utilidades de Tailwind v4 y las reglas base. `design/tokens.css` es un importador de una línea: existe para que las referencias históricas sigan resolviendo, no declara ningún token propio y no debe declararlo.

Los valores no cambian por instalar el preset. Si un valor o un nombre cambia, es *breaking* y lo decide `docs/release.md` (V01-27).

## Requisitos

- Tailwind CSS v4. No hay `tailwind.config.js`: la configuración viaja en la hoja.
- `npx shadcn@latest` para agregar componentes contra el `components.json` del repositorio.
- Ningún runtime: el preset es CSS, sin build, sin `dist/` y sin dependencias.

## Instalación

La hoja ya importa `tailwindcss` y `shadcn/tailwind.css` en su encabezado, así que el consumidor no repite esos `@import`: un archivo global, una línea.

```css
/* app/globals.css */
@import "../preset/tokens.css";
```

Con el preset en su lugar, las utilidades salen del `@theme inline` y no hay que declarar colores a mano:

```html
<div class="bg-background text-foreground">
  <p class="text-muted-foreground">Texto secundario</p>
  <button class="bg-primary text-primary-foreground">Inscribirme</button>
</div>
```

Para que la CLI de shadcn resuelva rutas y variables, el proyecto consumidor usa un `components.json` como el de este repositorio: `tailwind.cssVariables: true`, `tailwind.config` vacío y `tailwind.css` apuntando a la hoja del preset.

## Tokens consumibles

| Capa | Qué aporta | Cómo se usa |
| --- | --- | --- |
| 1. Marca | Paleta derivada de la identidad de Toastmasters International (`--brand-*`) | Sólo como origen; los componentes consumen la capa semántica |
| 2. Semántica | El contrato de shadcn/ui: `--background`, `--foreground`, `--primary`, `--muted`, `--border`, `--ring`, `--chart-1..5`, `--sidebar-*` | Directo en componentes vía utilidades (`bg-primary`) |
| 3. Oscura | Los mismos nombres con valores para `.dark` | Automático con la clase `dark` en un ancestro |
| 4. Puente Tailwind v4 | `@theme inline`: 70 mapeos `--color-*` a las variables de las capas anteriores | Genera las utilidades de color, radio, sombra y tipografía |

227 nombres de token en total. La tabla completa con valor, uso y clase de evidencia por fila está en `design/system.md`; el preset no la reemplaza.

## Equivalencia con Tailwind v3

Si el proyecto consumidor arranca en v3, los nombres no cambian: cambia sólo dónde se declaran. Sin `@theme inline`, cada variable se declara en `:root` (y en `.dark`) y se mapea desde `tailwind.config.js`:

```css
:root { --background: #ffffff; --foreground: #3a3a3a; }
.dark { --background: #0f1c2b; --foreground: #f2f4f3; }
```

```js
theme: { extend: { colors: { background: "var(--background)", foreground: "var(--foreground)" } } }
```

Los breakpoints siguen siendo los de Tailwind, con la desviación declarada frente a Bootstrap 3 en `design/system.md` y en la tabla del brief.

## Tipografías (gate G3)

Inter y Source Serif 4 son las tipografías canónicas del sistema, no sustitutos provisionales: las originales del sitio de referencia (Gotham A/B y Chaparral Pro) son familias comerciales de Adobe Fonts servidas con kits de cliente que no se pueden empaquetar ni redistribuir. El preset no carga ningún kit, no sirve ninguna webfont y no empaqueta ningún binario; los nombres licenciados aparecen sólo como fallback nominal en la pila.

## Tema oscuro (gate G4)

El tema oscuro es parte del contrato de v0.1, no una capa opcional. Un componente no se acepta verificado con un solo tema.

## Verificación

Dos comandos, uno envuelve al otro:

```bash
python3 scripts/verify_tokens.py   # el verificador solo
npm run check                      # todos los pasos disponibles, en orden
```

`npm run check` corre `scripts/check.sh`, que encadena el verificador, `scripts/check_artboard.py` (V01-04), `tsc --noEmit` sobre `registry/` cuando exista (V01-05) y `shadcn build` cuando exista (V01-24). Cada paso imprime su nombre, el encadenado se detiene en el primero que falla con su propio código de salida, y un paso cuyos insumos todavía no existen se saltea con un aviso visible: saltear nunca se ve como pasar.

Prueba de la cadena, para no depender de haberla mirado a ojo una vez:

```bash
sh scripts/check_chain_test.sh
```

Corre `npm run check` en verde, desincroniza la fila `--ring` de `design/system.md` para comprobar que la cadena sale 1 con la línea `FAIL` exacta y se detiene ahí, restaura el archivo byte a byte y revisa que el workflow siga sin secretos, sin matriz y con `contents: read`. CI lo corre en el mismo job.

Qué cubre el verificador: 46 comprobaciones. Paridad bidireccional entre `preset/tokens.css` y `design/system.md`, 34 parejas de contraste en ambos temas, la excepción documentada del borde decorativo y la procedencia de los 43 colores del artboard. Sale 0 con `RESULT: all 46 checks passed`.

Qué no cubre: no valida HTML en navegador, no mide foco real y no ejecuta los componentes. El artboard y su verificador los cubre `scripts/check_artboard.py`, documentado en `docs/artboard.md`.

### En integración continua

`.github/workflows/verify-tokens.yml` corre el verificador en cada push y en cada pull request, con Python 3.12 fijado y `permissions: contents: read`. El job no usa secretos ni matrices de sistema operativo, así que también corre en pull requests desde forks, donde no hay secretos disponibles. Si una comprobación falla, el paso sale con el código de salida del verificador y el log conserva la línea `FAIL` de la comprobación rota junto con el conteo de fallas.

## Lo que el preset no hace

- No trae componentes: los primitivos empiezan en V01-05 y el registro empaquetado en V01-24.
- No publica en npm ni construye artefactos: lo consumible es la hoja y, desde V01-24, el registro estático.
- No decide la licencia del código: eso queda para V01-25.
