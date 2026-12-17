import { createElement, type ReactElement } from "react"
import { expectTypeOf, test } from "vitest"

import { Alert } from "./alert"

test("a destructive alert with title and description compiles", () => {
  const alert = createElement(Alert, {
    variant: "destructive",
    title: "No pudimos guardar",
    description: "Revisá los campos.",
  })
  expectTypeOf(alert).toMatchTypeOf<ReactElement>()
})

test("an alert with a named icon compiles", () => {
  const alert = createElement(Alert, {
    variant: "info",
    title: "Inscripciones abiertas",
    icon: createElement("svg"),
    iconLabel: "Información",
  })
  expectTypeOf(alert).toMatchTypeOf<ReactElement>()
})

test("an alert with an icon and no label is a compile error", () => {
  // @ts-expect-error icon requires iconLabel
  createElement(Alert, {
    variant: "info",
    title: "Inscripciones abiertas",
    icon: createElement("svg"),
  })
})
