import type * as React from "react"

import { cn } from "@/lib/utils"

/**
 * The club's text input. One shape, four states, and a boundary that is a
 * boundary: the rest border is `--input` because that token is derived to clear
 * 3:1 against both the page and the muted well, while `--border` is decorative
 * and disappears at that size.
 *
 * Focus is the same single 3 px ring the button uses, with the same 2 px offset,
 * drawn outside the border box so it never fights the border colour.
 *
 * `aria-invalid` changes the border only. It must not touch the ring: an invalid
 * field that loses its focus indicator is the state a keyboard user needs most.
 *
 * The floor is 44 px through `min-h-11` and the field never fixes a height, so a
 * long value grows the control instead of clipping it. Validation, labels and
 * error messages are not here: those are `field` and `form` in v0.2.
 */
const inputClasses = [
  "min-h-11 w-full min-w-0 rounded-md border px-3 py-2",
  "border-input bg-background text-base text-foreground",
  "placeholder:text-muted-foreground",
  "focus-visible:outline-3 focus-visible:outline-offset-2 focus-visible:outline-ring",
  "aria-invalid:border-destructive",
  "disabled:cursor-not-allowed disabled:bg-muted disabled:text-muted-foreground",
].join(" ")

function Input({ className, type, ...props }: React.ComponentProps<"input">) {
  return (
    <input
      data-slot="input"
      type={type}
      className={cn(inputClasses, className)}
      {...props}
    />
  )
}

export { Input, inputClasses }
