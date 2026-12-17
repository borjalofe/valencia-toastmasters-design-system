import { createElement, type ReactElement } from "react"
import { expectTypeOf, test } from "vitest"

import { Callout } from "./callout"

test("an info callout without CTA compiles", () => {
  const callout = createElement(Callout, {
    variant: "info",
    title: "Inscripciones abiertas",
    body: "El formulario cierra el viernes 30 a las 18:00.",
  })
  expectTypeOf(callout).toMatchTypeOf<ReactElement>()
})

test("a highlight callout with CTA compiles", () => {
  const callout = createElement(Callout, {
    variant: "highlight",
    title: "Destacado del mes",
    body: "El taller de evaluación abre el calendario de marzo.",
    cta: { label: "Inscribirme", href: "#inscripcion" },
  })
  expectTypeOf(callout).toMatchTypeOf<ReactElement>()
})

test("a callout without variant is a compile error", () => {
  // @ts-expect-error variant is required
  createElement(Callout, { title: "Aviso", body: "Contenido" })
})

test("a callout without title is a compile error", () => {
  // @ts-expect-error title is required
  createElement(Callout, { variant: "warning", body: "Contenido" })
})

test("a callout without body is a compile error", () => {
  // @ts-expect-error body is required
  createElement(Callout, { variant: "success", title: "Aviso" })
})

test("an unknown variant is a compile error", () => {
  // @ts-expect-error destructive is not a callout variant
  createElement(Callout, { variant: "destructive", title: "Aviso", body: "Contenido" })
})

test("a CTA without href is a compile error", () => {
  // @ts-expect-error cta requires href
  createElement(Callout, { variant: "info", title: "Aviso", body: "Contenido", cta: { label: "Inscribirme" } })
})
