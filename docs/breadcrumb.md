# Breadcrumb

La miga de una página interior: una lista ordenada de la ruta hasta la página actual. Los niveles anteriores son enlaces y el último ítem no es un enlace.

## Archivos

| Archivo | Qué hace |
| --- | --- |
| `registry/ui/breadcrumb.tsx` | Los cinco componentes de la miga más la raíz y el punto suspensivo. Exporta `Breadcrumb`, `BreadcrumbList`, `BreadcrumbItem`, `BreadcrumbLink`, `BreadcrumbPage`, `BreadcrumbSeparator`, `BreadcrumbEllipsis` y `breadcrumbLinkClasses` |
| `design/system.html` | Sección `#breadcrumb` con la miga completa, la de dos niveles y la colapsada en ancho móvil, en los dos temas |
| `design/system.md` | Fila `Breadcrumb` en las reglas de componente y la nota sobre `--link-visited` |
| `scripts/check_breadcrumb.py` | Contrato: partes, página actual, tres estados de enlace, separador decorativo, artboard, hoja y dependencia |
| `scripts/check_breadcrumb_test.sh` | Pruebas del checker sobre copias descartables |
| `scripts/breadcrumb_type_test.sh` | La miga y la página actual compiladas; un `href` en la página es error de compilación |

## Uso

```tsx
import {
  Breadcrumb,
  BreadcrumbItem,
  BreadcrumbLink,
  BreadcrumbList,
  BreadcrumbPage,
  BreadcrumbSeparator,
} from "@/registry/ui/breadcrumb"

<Breadcrumb>
  <BreadcrumbList>
    <BreadcrumbItem>
      <BreadcrumbLink href="/">Inicio</BreadcrumbLink>
    </BreadcrumbItem>
    <BreadcrumbSeparator />
    <BreadcrumbItem>
      <BreadcrumbLink href="/recursos">Recursos</BreadcrumbLink>
    </BreadcrumbItem>
    <BreadcrumbSeparator />
    <BreadcrumbItem>
      <BreadcrumbPage>Taller de evaluación</BreadcrumbPage>
    </BreadcrumbItem>
  </BreadcrumbList>
</Breadcrumb>
```

La raíz es un `nav` con `aria-label="Breadcrumb"` y la lista es un `ol`. La ruta no se calcula: el componente recibe los ítems y quien arma la página decide qué niveles mostrar.

## La página actual no es un enlace

`BreadcrumbPage` renderiza un `span` con `aria-current="page"`, sin `href` y sin `anchor`. Un enlace a la página en la que ya estás no lleva a ningún lado y se anuncia como salida; el ítem actual se anuncia como el lugar donde estás. El tipo lo acompaña: pasarle un `href` a `BreadcrumbPage` no compila, porque el `span` no acepta ese atributo.

## Los tres estados de enlace

`BreadcrumbLink` pinta los tres estados del sistema: `--link` sin visitar, `--link-visited` una vez visitado y `--link-hover` en hover y foco. `scripts/verify_tokens.py` mide la pareja de visitado sobre el fondo de la página y sobre la superficie apagada en los dos temas; sobre blanco queda en 6.16:1.

`--link-visited` es una generalización declarada: el sitio de referencia tenía exactamente una regla `:visited`, acotada al pie del formulario de sesión, con el valor `#005dc9`. El token la aplica a todo el sitio.

## El separador no se anuncia

`BreadcrumbSeparator` es un ítem `role="presentation"` con `aria-hidden="true"` y un icono `ChevronRight` de `lucide-react` adentro. La miga no gana pausas habladas entre niveles: quien navega con lector de pantalla recorre los enlaces y el ítem actual como una lista ordenada.

## Qué no hace

- No calcula la ruta ni recorta los niveles: recibe los ítems ya resueltos.
- No abre un menú de migas ocultas. `BreadcrumbEllipsis` es un punto suspensivo visual que no abre nada y se omite del árbol de accesibilidad; la colapsada se arma en la página.
- No usa `--border` ni `--input`: no dibuja bordes de control.

## Verificación

```sh
python3 scripts/check_breadcrumb.py
sh scripts/check_breadcrumb_test.sh
sh scripts/breadcrumb_type_test.sh
python3 scripts/verify_tokens.py
python3 scripts/check_artboard.py
npm run check
```
