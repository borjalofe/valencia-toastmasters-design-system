import { createElement, type ReactElement } from "react"
import { expectTypeOf, test } from "vitest"

import { RadioGroup, RadioGroupItem } from "./radio-group"

test("a radio group named by aria-labelledby compiles", () => {
  const group = createElement(
    RadioGroup,
    { "aria-labelledby": "sample-name" },
    createElement("span", { id: "sample-name" }, "Turno"),
    createElement(RadioGroupItem, { value: "a" }),
  )
  expectTypeOf(group).toMatchTypeOf<ReactElement>()
})

test("a radio group named by aria-label compiles", () => {
  const group = createElement(
    RadioGroup,
    { "aria-label": "Turno de la reunión" },
    createElement(RadioGroupItem, { value: "a" }),
  )
  expectTypeOf(group).toMatchTypeOf<ReactElement>()
})

test("a radio group with no name is a compile error", () => {
  // @ts-expect-error a radio group needs aria-label or aria-labelledby
  createElement(RadioGroup, {}, createElement(RadioGroupItem, { value: "a" }))
})
