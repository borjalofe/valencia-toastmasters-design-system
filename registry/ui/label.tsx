import * as React from "react"

import { cn } from "@/lib/utils"

const labelClasses = [
  "text-foreground text-sm font-semibold",
  "select-none",
]

const labelRowClasses = [
  "flex items-center gap-2 font-normal",
]

type LabelProps = React.ComponentProps<"label"> & {
  /**
   * Required, not optional: a label that is not tied to a control by id names
   * nothing. Proximity is not an association, so the type refuses to compile
   * without it.
   */
  htmlFor: string
  /** Puts the label beside its control instead of above it. */
  row?: boolean
  /** Marks the field as required in text, never by colour alone. */
  required?: boolean
  /** The word the screen reader hears after the label. */
  requiredText?: string
}

function Label({
  htmlFor,
  row = false,
  required = false,
  requiredText = "obligatorio",
  className,
  children,
  ...props
}: LabelProps) {
  return (
    <label
      htmlFor={htmlFor}
      data-slot="label"
      className={cn(...labelClasses, row && labelRowClasses, className)}
      {...props}
    >
      {children}
      {required ? (
        <>
          <span aria-hidden="true" className="text-destructive">
            *
          </span>
          <span className="sr-only"> ({requiredText})</span>
        </>
      ) : null}
    </label>
  )
}

export { Label, labelClasses, labelRowClasses }
