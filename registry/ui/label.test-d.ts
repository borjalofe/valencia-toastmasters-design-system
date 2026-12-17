import { createElement, type ReactElement } from "react"
import { expectTypeOf, test } from "vitest"

import { Label } from "./label"

test("a label that names its control compiles", () => {
  const label = createElement(Label, { htmlFor: "sample-id" }, "Nombre")
  expectTypeOf(label).toMatchTypeOf<ReactElement>()
})

test("a label with no htmlFor is a compile error", () => {
  // @ts-expect-error htmlFor is required
  createElement(Label, {}, "Nombre")
})
