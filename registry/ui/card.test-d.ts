import { createElement, type ReactElement } from "react"
import { expectTypeOf, test } from "vitest"

import {
  Card,
  CardContent,
  CardDescription,
  CardFooter,
  CardHeader,
  CardTitle,
} from "./card"

test("a plain card with all six parts compiles", () => {
  const card = createElement(
    Card,
    {},
    createElement(
      CardHeader,
      {},
      createElement(CardTitle, {}, "Reunión de práctica"),
      createElement(CardDescription, {}, "Todos los martes a las 19:00."),
    ),
    createElement(CardContent, {}, "Una ronda de discursos de dos minutos."),
    createElement(CardFooter, {}, "Inscribirme"),
  )
  expectTypeOf(card).toMatchTypeOf<ReactElement>()
})

test("a navy card compiles", () => {
  const card = createElement(
    Card,
    { variant: "navy" },
    createElement(CardContent, {}, "Panel de la sede."),
  )
  expectTypeOf(card).toMatchTypeOf<ReactElement>()
})

test("a variant nobody ships is a compile error", () => {
  // @ts-expect-error ghost is not a card variant
  createElement(Card, { variant: "ghost" }, createElement(CardContent, {}, "Panel de la sede."))
})
