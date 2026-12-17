import type * as React from "react"
import * as SeparatorPrimitive from "@radix-ui/react-separator"

import { cn } from "@/lib/utils"

/**
 * The club's separator: a 1 px rule in `--border`, horizontal or vertical.
 *
 * It is decorative by default. Radix writes `role="none"` for a decorative
 * separator, so it never reaches the accessibility tree, and `role="separator"`
 * with `aria-orientation` when `decorative={false}`, so a rule that divides two
 * real sections is announced with the side it runs along. The component never
 * writes a role of its own: a second source of truth for one role eventually
 * disagrees with the first.
 *
 * The colour is `--border`, which is decorative and stays below the 3:1
 * non-text minimum on purpose: `scripts/verify_tokens.py` documents that
 * exception and fails if `--border` ever passes 3:1, because then the rule that
 * a control boundary uses `--input` would be stale. A separator is not a
 * control edge and never takes `--input`.
 */
const separatorClasses = [
  "shrink-0 bg-[var(--border)]",
  "data-[orientation=horizontal]:h-px data-[orientation=horizontal]:w-full",
  "data-[orientation=vertical]:w-px data-[orientation=vertical]:self-stretch",
].join(" ")

function Separator({
  className,
  orientation = "horizontal",
  decorative = true,
  ...props
}: React.ComponentProps<typeof SeparatorPrimitive.Root>) {
  return (
    <SeparatorPrimitive.Root
      data-slot="separator"
      decorative={decorative}
      orientation={orientation}
      className={cn(separatorClasses, className)}
      {...props}
    />
  )
}

type SeparatorProps = React.ComponentProps<typeof SeparatorPrimitive.Root>

export { Separator, separatorClasses }
export type { SeparatorProps }
