import type * as React from "react"
import * as CheckboxPrimitive from "@radix-ui/react-checkbox"

import { cn } from "@/lib/utils"

/**
 * The club's checkbox. The hit target is the control, not the square: the root
 * clears the 44 px touch floor while the visible box stays 18 px, so a thumb
 * does not have to find a small target. The box takes `--radius-sm`, the
 * boundary `--input`, and the checked and indeterminate fills are `--primary`,
 * drawn in `--primary-foreground`.
 *
 * The indeterminate state is announced, not implied: Radix maps
 * `checked="indeterminate"` to `aria-checked="mixed"`, which is what assistive
 * technology reads. This file declares no `aria-checked` of its own — a second
 * source of truth for the state would disagree with the first.
 *
 * The disabled pair uses `--muted` and `--muted-foreground`, and it repeats
 * under the compound variant because a disabled checked box must still read as
 * disabled: the muted surface wins over the primary fill by specificity, not by
 * the order Tailwind happens to emit the two rules.
 */
const checkboxClasses = [
  "group inline-flex min-h-11 min-w-11 shrink-0 items-center justify-center",
  "focus-visible:outline-3 focus-visible:outline-offset-2 focus-visible:outline-ring",
  "disabled:cursor-not-allowed",
].join(" ")

const boxClasses = [
  "flex size-[18px] shrink-0 items-center justify-center rounded-sm border border-input bg-background text-primary-foreground",
  "group-data-[state=checked]:border-primary group-data-[state=checked]:bg-primary",
  "group-data-[state=indeterminate]:border-primary group-data-[state=indeterminate]:bg-primary",
  "group-data-[disabled]:border-input group-data-[disabled]:bg-muted group-data-[disabled]:text-muted-foreground",
  "group-data-[state=checked]:group-data-[disabled]:border-input group-data-[state=checked]:group-data-[disabled]:bg-muted",
  "group-data-[state=indeterminate]:group-data-[disabled]:border-input group-data-[state=indeterminate]:group-data-[disabled]:bg-muted",
].join(" ")

function Checkbox({
  className,
  ...props
}: React.ComponentProps<typeof CheckboxPrimitive.Root>) {
  return (
    <CheckboxPrimitive.Root
      data-slot="checkbox"
      className={cn(checkboxClasses, className)}
      {...props}
    >
      <span data-slot="checkbox-box" aria-hidden="true" className={boxClasses}>
        <CheckboxPrimitive.Indicator
          data-slot="checkbox-indicator"
          className="group/indicator flex items-center justify-center"
        >
          <svg
            viewBox="0 0 16 16"
            fill="none"
            stroke="currentColor"
            strokeWidth="2"
            aria-hidden="true"
            className="hidden size-3 group-data-[state=checked]/indicator:block"
          >
            <path d="M3 8l3.5 3.5L13 5" />
          </svg>
          <svg
            viewBox="0 0 16 16"
            fill="none"
            stroke="currentColor"
            strokeWidth="2"
            aria-hidden="true"
            className="hidden size-3 group-data-[state=indeterminate]/indicator:block"
          >
            <path d="M4 8h8" />
          </svg>
        </CheckboxPrimitive.Indicator>
      </span>
    </CheckboxPrimitive.Root>
  )
}

export { Checkbox, checkboxClasses as checkboxControlClasses, boxClasses as checkboxBoxClasses }
