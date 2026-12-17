import { createElement, type ReactElement } from "react"
import { expectTypeOf, test } from "vitest"

import { Badge } from "./badge"

test("the three badge variants compile", () => {
  const defaultBadge = createElement(Badge, null, "Nuevo")
  const highlightBadge = createElement(Badge, { variant: "highlight" }, "Destacado")
  const outlineBadge = createElement(Badge, { variant: "outline" }, "Abierto")
  expectTypeOf(defaultBadge).toMatchTypeOf<ReactElement>()
  expectTypeOf(highlightBadge).toMatchTypeOf<ReactElement>()
  expectTypeOf(outlineBadge).toMatchTypeOf<ReactElement>()
})

test("a highlight badge with the label style compiles", () => {
  const badge = createElement(Badge, { variant: "highlight", label: true }, "Convocatoria")
  expectTypeOf(badge).toMatchTypeOf<ReactElement>()
})

test("a variant nobody ships is a compile error", () => {
  // @ts-expect-error ghost is not a badge variant
  createElement(Badge, { variant: "ghost" }, "Nuevo")
})
