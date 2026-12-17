import type * as React from "react"

import { cn } from "@/lib/utils"

/**
 * A card is a bordered surface that lifts on hover. At rest it carries no
 * shadow at all: the edge is `--border` and the surface is the page or the
 * navy panel, so a grid of cards on a page reads as boxes, not as a stack of
 * shadows. The elevation arrives on hover as `--shadow-card` together with a
 * 2 px rise, and it arrives without changing the box: a transform moves what
 * is painted, not what is laid out, so no neighbour is pushed and no line of
 * text is re-wrapped.
 *
 * The reference site kept a hard shadow at rest and added `scale(1.03)` on
 * hover. Both are left out on purpose: two simultaneous movements make the
 * text wobble, and scaling an element scales its text, so the line breaks
 * shift mid-hover. The declared deviation lives in the fidelity plan.
 *
 * `data-variant="navy"` paints the card as the navy panel of the reference
 * site: `--info` as the surface and `--info-foreground` as the text, the same
 * pair the `info` button uses. Its description keeps that pair instead of
 * dropping to `--muted-foreground`, which would fall to 1.95:1 on navy.
 */
const cardClasses =
  "group flex w-full flex-col gap-4 rounded-lg border p-6 transition-[box-shadow,transform] duration-[var(--duration-base)] ease-[var(--ease-in-out)] hover:-translate-y-0.5 hover:shadow-[var(--shadow-card)] motion-reduce:transition-none"

const cardVariantClasses = {
  default: "border-[var(--border)] bg-[var(--background)] text-[var(--foreground)]",
  navy: "border-[var(--info)] bg-[var(--info)] text-[var(--info-foreground)]",
}

const cardHeaderClasses = "flex flex-col gap-1.5"
const cardTitleClasses = "text-lg font-semibold leading-snug"
const cardDescriptionClasses =
  "text-sm text-[var(--muted-foreground)] group-data-[variant=navy]:text-[var(--info-foreground)]"
const cardContentClasses = "flex-1 text-sm leading-relaxed"
const cardFooterClasses = "flex items-center gap-3"

type CardVariant = keyof typeof cardVariantClasses

type CardProps = React.ComponentProps<"div"> & { variant?: CardVariant }

function Card({ variant = "default", className, ...props }: CardProps) {
  return (
    <div
      data-slot="card"
      data-variant={variant}
      className={cn(cardClasses, cardVariantClasses[variant], className)}
      {...props}
    />
  )
}

function CardHeader({ className, ...props }: React.ComponentProps<"div">) {
  return (
    <div data-slot="card-header" className={cn(cardHeaderClasses, className)} {...props} />
  )
}

function CardTitle({ className, ...props }: React.ComponentProps<"h3">) {
  return (
    <h3 data-slot="card-title" className={cn(cardTitleClasses, className)} {...props} />
  )
}

function CardDescription({ className, ...props }: React.ComponentProps<"p">) {
  return (
    <p
      data-slot="card-description"
      className={cn(cardDescriptionClasses, className)}
      {...props}
    />
  )
}

function CardContent({ className, ...props }: React.ComponentProps<"div">) {
  return (
    <div data-slot="card-content" className={cn(cardContentClasses, className)} {...props} />
  )
}

function CardFooter({ className, ...props }: React.ComponentProps<"div">) {
  return (
    <div data-slot="card-footer" className={cn(cardFooterClasses, className)} {...props} />
  )
}

export {
  Card,
  CardHeader,
  CardTitle,
  CardDescription,
  CardContent,
  CardFooter,
  cardClasses,
  cardVariantClasses,
  cardHeaderClasses,
  cardTitleClasses,
  cardDescriptionClasses,
  cardContentClasses,
  cardFooterClasses,
}
export type { CardProps, CardVariant }
