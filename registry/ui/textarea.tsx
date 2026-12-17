import type * as React from "react"

import { cn } from "@/lib/utils"

/**
 * The club's multi-line field. Same boundary, same focus ring, same invalid
 * border and same disabled pair as `Input`, because a form where the single-line
 * and the multi-line field draw different edges is a form with two contracts.
 *
 * The floor is three lines and it is derived, not chosen: `--text-base` is 1rem
 * and `--leading-normal` is 1.4, so a line is 22.4 px; three lines are 67.2 px of
 * text, plus 8 px of padding above and below and 2 px of border, which is 85.2 px
 * before the browser draws anything. `min-h-22` (88 px) clears that on the 4 px
 * step. Changing the type scale moves the floor with it.
 *
 * Resizing is vertical only. Horizontal resizing tears a field out of its column
 * and into a layout the page cannot reflow, so `resize-y` is declared and the
 * `resize-x` forms are not.
 *
 * No autosize and no character counter: those are v0.2, and `field-sizing-content`
 * would make the floor and the internal scroll above both meaningless.
 */
const textareaClasses = [
  "min-h-22 w-full min-w-0 rounded-md border px-3 py-2",
  "border-input bg-background text-base text-foreground",
  "placeholder:text-muted-foreground",
  "resize-y",
  "focus-visible:outline-3 focus-visible:outline-offset-2 focus-visible:outline-ring",
  "aria-invalid:border-destructive",
  "disabled:cursor-not-allowed disabled:bg-muted disabled:text-muted-foreground",
].join(" ")

function Textarea({ className, ...props }: React.ComponentProps<"textarea">) {
  return (
    <textarea
      data-slot="textarea"
      className={cn(textareaClasses, className)}
      {...props}
    />
  )
}

export { Textarea, textareaClasses }
