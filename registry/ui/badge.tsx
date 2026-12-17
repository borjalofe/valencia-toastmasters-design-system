import type * as React from "react"

import { cn } from "@/lib/utils"

/**
 * A badge is a compact label attached to content: a state, a count, a topic.
 * It is not a control and it has no dismiss action, so its root is a plain
 * span and the caller decides whether it belongs inside a button or a card.
 *
 * The compact size takes `--text-caption` from the sheet, and the shape takes
 * `--radius-sm`, the radius the sheet reserves for chips and badges.
 *
 * `default` is the maroon chip of the brand. No semantic token is maroon in
 * both themes: `--primary` flips to yellow in the dark layer, so the pair here
 * is the theme-invariant brand primitive `--brand-maroon-500` with the white
 * `--brand-surface-0` on top, 10.08:1 in both themes. `highlight` is the
 * attention chip: `--highlight` with `--highlight-foreground`, 11.52:1 with
 * ink in both themes. White on `--highlight-strong` is forbidden: it never
 * reaches 4.5:1, which is why the gold chip always carries ink.
 *
 * `outline` draws the edge with `--border` and the text with `--foreground` on
 * the surface behind it, for badges that sit on a card without competing with
 * its headline.
 *
 * The `label` variant is the uppercase eyebrow style: `text-transform:
 * uppercase` with `--tracking-caps` (0.08em). Uppercase is a label style, so
 * it belongs to short labels only and never to body text.
 */
const badgeClasses =
  "inline-flex items-center gap-1 rounded-sm px-2 py-0.5 text-caption font-semibold"

const badgeVariantClasses = {
  default: "bg-[var(--brand-maroon-500)] text-[var(--brand-surface-0)]",
  highlight: "bg-[var(--highlight)] text-[var(--highlight-foreground)]",
  outline: "border border-[var(--border)] text-[var(--foreground)]",
}

const badgeLabelClasses = "uppercase tracking-caps"

type BadgeVariant = keyof typeof badgeVariantClasses

type BadgeProps = React.ComponentProps<"span"> & {
  variant?: BadgeVariant
  label?: boolean
}

function Badge({ variant = "default", label = false, className, ...props }: BadgeProps) {
  return (
    <span
      data-slot="badge"
      data-variant={variant}
      className={cn(badgeClasses, badgeVariantClasses[variant], label && badgeLabelClasses, className)}
      {...props}
    />
  )
}

export { Badge, badgeClasses, badgeVariantClasses, badgeLabelClasses }
export type { BadgeProps, BadgeVariant }
