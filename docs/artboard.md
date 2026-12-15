# El artboard como documentación viva

`design/system.html` no es una maqueta ni un prototipo: es la documentación que se lee en el
navegador. Se abre con doble clic desde el disco, sin servidor, sin red y sin build.

Este documento explica qué muestra, cómo se agrega una sección y qué comprueba
`scripts/check_artboard.py`.

## Qué significa "viva"

Una sección de componente no cuenta como documentación si no se puede contrastar con el código.
Por eso cada slug publicado en el registro tiene exactamente una sección, y esa sección es un
contrato comprobable:

- un `id` igual al slug, para poder enlazarla;
- un título;
- una descripción de una línea, que dice para qué sirve el componente;
- una muestra con `data-theme="light"` y otra con `data-theme="dark"`, porque el tema oscuro es
  parte del contrato de v0.1, no un extra;
- la lista de tokens que consume, para que se vea de qué depende antes de leer el código.

Si el registro publica un slug y el artboard no lo documenta, la documentación está incompleta.
Si el artboard documenta un slug que el registro no publica, documenta algo que no existe. Las dos
cosas fallan.

## Estado actual

El registro se llena desde V01-05 y cada issue de componente trae su archivo y su sección. Hoy
publica un solo slug, `button`, con su sección `#button`. El resto de los archivos del sistema
—tipografía, color, espaciado— no son componentes y no cuentan como slugs.

`scripts/check_artboard_test.sh` sigue existiendo por lo que el chequeo no puede probar sobre el
árbol real: construye árboles de prueba con slugs publicados y comprueba que falla cuando la
documentación se pudre.

## Cómo se agrega una sección

1. Publicá el componente en el registro: `registry/ui/<slug>.tsx`, o `registry/blocks/<slug>/`
   con su `.tsx` para un bloque compuesto.
2. Agregá la sección al final de la zona de componentes de `design/system.html`, con el slug como
   `id`:

```html
<section class="component-section" id="button">
  <h2>Botón</h2>
  <p class="component-section-desc">La acción principal de una pantalla, en ocho variantes.</p>
  <div class="component-sample" data-theme="light">
    <!-- muestra en claro -->
  </div>
  <div class="component-sample component-sample-dark" data-theme="dark">
    <!-- la misma muestra en oscuro -->
  </div>
  <ul class="component-tokens">
    <li><code>--primary</code></li>
    <li><code>--primary-foreground</code></li>
    <li><code>--radius-md</code></li>
  </ul>
</section>
```

3. Copiá los tokens reales que el componente usa: la lista no se adivina, se lee del archivo que
   acabas de escribir.
4. Corré `python3 scripts/check_artboard.py` y después `npm run check`.

Los nombres de archivo van en inglés y la prosa en español. Los slugs no se traducen ni se
renombran: `#button`, no `#boton`.

## De dónde salen los slugs publicados

El chequeo lee el registro del disco, sin inventar una lista aparte:

| Fuente | Slug | Desde |
| --- | --- | --- |
| `registry/ui/<slug>.tsx` | el nombre del archivo | V01-05 |
| `registry/blocks/<slug>/*.tsx` | el nombre del directorio | V01-18 |
| `registry.json` (`items[].name`) | el nombre del item | V01-24 |

Mientras ninguna de las tres exista, no hay slugs publicados y el conjunto está vacío.

## Qué comprueba `scripts/check_artboard.py`

Cuatro comprobaciones, todas de solo lectura, con el estilo del verificador de tokens: una línea por
comprobación y un `RESULT:` final.

1. **Cobertura**: cada slug publicado tiene su sección, ninguna sección se repite y ninguna
   documenta un slug sin publicar.
2. **Forma**: cada sección tiene título, descripción con texto, muestra en claro, muestra en
   oscuro y la lista de tokens, con entradas que sean nombres de token (`--nombre`). Comprueba
   que la descripción tenga texto, no cuánto: lo de una línea es contrato de quien escribe.
3. **Archivo autocontenido**: ningún atributo de ningún elemento apunta a `http://`, `https://`
   ni `//`, ningún `url()` ni `@import` remoto en los estilos y todas las etiquetas cierran en
   orden. Los atributos `xmlns` quedan afuera: un namespace es un identificador, no un recurso.
4. **Orden de eyebrows**: los eyebrows numerados (`NN · …`) ascienden desde 01 en orden de
   documento, sin repetidos ni saltos. Un eyebrow sin número no participa; sin ninguno numerado
   la comprobación es verde.

Sobre los recursos externos: que la página se abra completa sin servidor depende de que no los
tenga. Un `<script src="https://...">`, un `<iframe>` remoto, un `@import` de una tipografía o
una imagen protocol-relative rompen la garantía, y el chequeo nombra cada uno.

La muestra se reconoce por el atributo `data-theme`: el chequeo exige que exista en algún elemento
de la sección, no que sea un contenedor ni que el marcado de adentro sea el del componente.

Una muestra oscura necesita una capa oscura de verdad, no un fondo pintado a mano: la sección
`#button` la resuelve con un bloque `.dark` en el `<style>` que espeja sólo los tokens que esa
sección pinta. Ese espejo no es decorativo: `scripts/verify_tokens.py` lo compara contra la capa
oscura de `preset/tokens.css` y falla cuando un valor se separa, porque un artboard que muestra un
color que la hoja no tiene enseña mal. El espejo cubre hoy los tokens del botón; el resto del
archivo todavía arrastra diferencias propias, medidas y no exigidas.

La prueba de comportamiento, con sus árboles de prueba:

```sh
sh scripts/check_artboard_test.sh
```

Cubre los trece casos que importan: el árbol real, el registro vacío de hoy, una sección completa,
la sección sin `id`, el slug sin publicar, la lista de tokens ausente, la muestra oscura ausente,
las cuatro formas de dejar de ser autocontenido (script remoto, `@import` remoto, recurso
protocol-relative, `iframe` externo) y la etiqueta sin cerrar.

## Por qué no hay framework

El artboard no se migra a Storybook ni a un sitio generado, por tres razones concretas:

- Tiene que abrirse con doble clic, sin instalar nada y sin servidor. Un sitio generado pide
  build; un servidor pide proceso.
- La documentación de un design system chico se lee más rápido de un archivo que de una
  herramienta. La herramienta agrega superficie que después hay que mantener y actualizar.
- Cada componente llega con su archivo en el registro y su sección acá. La duplicación entre
  muestra y código se controla con el chequeo, no con un framework.

El costo de esa decisión también es concreto: la muestra es HTML escrito a mano, así que puede
verse distinta del componente real. El chequeo detecta secciones faltantes y mal formadas; no
compara la muestra contra el render.

## Lo que el chequeo no hace

- No abre un navegador: no mide alto de objetivos táctiles, no prueba foco ni teclado, no compara
  contraste.
- No compara la muestra del artboard con el componente del registro.
- No valida la sintaxis HTML completa, sólo el orden de cierre de las etiquetas.

Esas cosas se prueban donde corresponde: contraste en `scripts/verify_tokens.py`, y el resto en la
verificación manual de cada issue de componente.
