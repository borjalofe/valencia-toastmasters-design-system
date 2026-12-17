import { createElement, type ReactElement } from "react"
import { expectTypeOf, test } from "vitest"

import { Separator } from "./separator"

test("a default separator compiles without props", () => {
  const separator = createElement(Separator)
  expectTypeOf(separator).toMatchTypeOf<ReactElement>()
})

test("both orientations and the semantic variant compile", () => {
  const vertical = createElement(Separator, { orientation: "vertical", decorative: false })
  const horizontal = createElement(Separator, { decorative: false })
  expectTypeOf(vertical).toMatchTypeOf<ReactElement>()
  expectTypeOf(horizontal).toMatchTypeOf<ReactElement>()
})

test("an orientation nobody ships is a compile error", () => {
  // @ts-expect-error diagonal is not an orientation
  createElement(Separator, { orientation: "diagonal" })
})
