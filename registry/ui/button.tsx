import type * as React from "react"
import { Slot } from "@radix-ui/react-slot"
import { cva, type VariantProps } from "class-variance-authority"

import { cn } from "@/lib/utils"

/**
 * The club's button. Eight variants, because the reference site has eight
 * distinct button roles and folding any two of them would lose a brand
 * decision: maroon primary, quiet surface, outlined maroon call to action,
 * navy information, gold attention, destructive, outline and ghost.
 *
 * Every size clears 44 px through `min-h-11` on the base classes. Sizes are
 * allowed to grow that floor, never to lower it: the first size that drops
 * below 44 px is a defect, and scripts/check_button.py fails on it.
 *
 * Focus is a single 3 px ring with a 2 px offset, inherited from the base
 * `:focus-visible` rule in preset/tokens.css and restated here so the
 * component states its own contract. Because the ring is drawn outside the
 * border box, it is always contrasted against the page behind it and never
 * against the button fill; see docs/button.md for the resulting usage rule.
 */
const buttonVariants = cva(
  [
    "inline-flex min-h-11 shrink-0 items-center justify-center gap-2",
    "whitespace-nowrap rounded-md text-sm font-medium transition-colors",
    "focus-visible:outline-3 focus-visible:outline-offset-2 focus-visible:outline-ring",
    "disabled:pointer-events-none disabled:opacity-50",
    "aria-busy:cursor-progress aria-busy:opacity-70",
    "[&_svg]:pointer-events-none [&_svg]:shrink-0 [&_svg:not([class*='size-'])]:size-4",
  ],
  {
    variants: {
      variant: {
        // Maroon primary on white: 10.08:1. Hover is the declared brand hover.
        default: "bg-primary text-primary-foreground hover:bg-primary-hover active:bg-primary-hover",
        // Quiet surface, never the brand's second colour. The only neutral the
        // token sheet exposes one step darker in both themes is --border.
        secondary: "bg-secondary text-secondary-foreground hover:bg-border active:bg-border",
        // E1 main.css .button-secondary: white fill, maroon border and label,
        // 200 px wide, centred label. 10.08:1.
        tertiary:
          "min-w-50 border border-tertiary-border bg-tertiary text-center text-tertiary-foreground hover:bg-secondary active:bg-border",
        // Navy information: 10.80:1.
        info: "bg-info text-info-foreground hover:bg-brand-navy-800 active:bg-brand-navy-900",
        // Gold attention with ink label: 11.52:1. Hover moves to the strong
        // gold at 7.80:1 with ink. White on either gold is forbidden: 1.99:1
        // and 1.62:1 would fail AA, so --highlight-foreground is the only label.
        highlight:
          "bg-highlight text-highlight-foreground hover:bg-highlight-strong active:bg-highlight-strong",
        destructive: "bg-destructive text-destructive-foreground hover:bg-destructive/90 active:bg-destructive/80",
        outline: "border border-input bg-background text-foreground hover:bg-muted active:bg-border",
        ghost: "text-foreground hover:bg-muted active:bg-border",
      },
      size: {
        default: "px-4 py-2 has-[>svg]:px-3",
        sm: "px-3 py-1.5",
        lg: "min-h-12 px-6 py-3 text-base",
      },
    },
    defaultVariants: {
      variant: "default",
      size: "default",
    },
  }
)

function Button({
  className,
  variant,
  size,
  asChild = false,
  ...props
}: React.ComponentProps<"button"> &
  VariantProps<typeof buttonVariants> & {
    asChild?: boolean
  }) {
  const Comp = asChild ? Slot : "button"

  return (
    <Comp
      data-slot="button"
      className={cn(buttonVariants({ variant, size, className }))}
      {...props}
    />
  )
}

export { Button, buttonVariants }
