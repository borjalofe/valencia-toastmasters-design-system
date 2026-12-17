import { createElement, type ReactElement } from "react"
import { expectTypeOf, test } from "vitest"

import {
  Breadcrumb,
  BreadcrumbEllipsis,
  BreadcrumbItem,
  BreadcrumbLink,
  BreadcrumbList,
  BreadcrumbPage,
  BreadcrumbSeparator,
} from "./breadcrumb"

test("a full trail compiles", () => {
  const trail = createElement(
    Breadcrumb,
    null,
    createElement(
      BreadcrumbList,
      null,
      createElement(
        BreadcrumbItem,
        null,
        createElement(BreadcrumbLink, { href: "/" }, "Inicio"),
      ),
      createElement(BreadcrumbSeparator),
      createElement(
        BreadcrumbItem,
        null,
        createElement(BreadcrumbPage, null, "Valencia Toastmasters"),
      ),
    ),
  )
  expectTypeOf(trail).toMatchTypeOf<ReactElement>()
})

test("the collapsed ellipsis compiles inside the trail", () => {
  const trail = createElement(
    BreadcrumbList,
    null,
    createElement(
      BreadcrumbItem,
      null,
      createElement(BreadcrumbLink, { href: "/" }, "Inicio"),
    ),
    createElement(BreadcrumbEllipsis),
    createElement(
      BreadcrumbItem,
      null,
      createElement(BreadcrumbPage, null, "Recursos"),
    ),
  )
  expectTypeOf(trail).toMatchTypeOf<ReactElement>()
})

test("an href on the current page is a compile error", () => {
  // @ts-expect-error an anchor href is not a span attribute
  createElement(BreadcrumbPage, { href: "/recursos" }, "Recursos")
})
