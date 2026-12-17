import { createElement, type ReactElement } from "react"
import { expectTypeOf, test } from "vitest"

import { HeroBanner } from "./hero-banner"

test("a hero with an image and description compiles", () => {
  const hero = createElement(HeroBanner, {
    title: "Aprende a hablar en público",
    description: "Un club para practicar cada semana.",
    image: { src: "/fotos/encuentro.jpg", alt: "Socios en una reunión" },
    cta: { label: "Inscribirme", href: "/inscripcion" },
  })

  expectTypeOf(hero).toMatchTypeOf<ReactElement>()
})

test("a hero without an image compiles on the plain surface", () => {
  const hero = createElement(HeroBanner, {
    title: "Aprende a hablar en público",
    cta: { label: "Inscribirme", href: "/inscripcion" },
  })

  expectTypeOf(hero).toMatchTypeOf<ReactElement>()
})

test("a hero without cta is a compile error", () => {
  // @ts-expect-error cta is required
  createElement(HeroBanner, { title: "Aprende a hablar en público" })
})

test("a hero without title is a compile error", () => {
  // @ts-expect-error title is required
  createElement(HeroBanner, { cta: { label: "Inscribirme", href: "/inscripcion" } })
})
