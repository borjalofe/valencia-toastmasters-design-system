import type * as React from "react"
import * as RadioGroupPrimitive from "@radix-ui/react-radio-group"

import { cn } from "@/lib/utils"

/**
 * The club's radio group. Radix owns the roving selection: the arrow keys move
 * the choice and the focus together, and `Tab` leaves the group in one stop
 * instead of one stop per option, which is what a group of radios promises.
 *
 * Each item is a 44 px target that holds an 18 px circle, so the touch floor
 * never inflates the mark. The circle keeps the `--input` boundary on
 * `--background`; when chosen, the boundary and the dot are `--primary`. A
 * disabled item keeps the muted pair and never dims by opacity, because
 * transparency also fades the focus ring.
 *
 * A group without a name is not a control, it is a pile of circles. The type
 * requires `aria-label` or `aria-labelledby`, so a nameless group does not
 * compile; `scripts/check_radio_group.py` resolves the same rule on the
 * artboard, where the name is a `<label>` that points at the group id.
 */
const radioGroupClasses = "grid gap-2"

const radioGroupItemClasses = [
  "group inline-flex min-h-11 min-w-11 shrink-0 items-center justify-center",
  "focus-visible:outline-3 focus-visible:outline-offset-2 focus-visible:outline-ring",
  "disabled:cursor-not-allowed",
].join(" ")

const radioItemClasses = [
  "flex size-[18px] shrink-0 items-center justify-center rounded-full border border-input bg-background",
  "group-data-[state=checked]:border-primary",
  "group-data-[disabled]:border-input group-data-[disabled]:bg-muted",
].join(" ")

const radioDotClasses = [
  "size-2 rounded-full bg-primary",
  "group-data-[disabled]:bg-muted-foreground",
].join(" ")

type RadioGroupName =
  | { "aria-label": string; "aria-labelledby"?: string }
  | { "aria-labelledby": string; "aria-label"?: string }

type RadioGroupProps = Omit<
  React.ComponentProps<typeof RadioGroupPrimitive.Root>,
  "aria-label" | "aria-labelledby"
> &
  RadioGroupName

function RadioGroup({ className, ...props }: RadioGroupProps) {
  return (
    <RadioGroupPrimitive.Root
      data-slot="radio-group"
      className={cn(radioGroupClasses, className)}
      {...props}
    />
  )
}

function RadioGroupItem({
  className,
  ...props
}: React.ComponentProps<typeof RadioGroupPrimitive.Item>) {
  return (
    <RadioGroupPrimitive.Item
      data-slot="radio-group-item"
      className={cn(radioGroupItemClasses, className)}
      {...props}
    >
      <span data-slot="radio-group-mark" aria-hidden="true" className={radioItemClasses}>
        <RadioGroupPrimitive.Indicator
          data-slot="radio-group-indicator"
          className="flex items-center justify-center"
        >
          <span data-slot="radio-group-dot" className={radioDotClasses} />
        </RadioGroupPrimitive.Indicator>
      </span>
    </RadioGroupPrimitive.Item>
  )
}

export {
  RadioGroup,
  RadioGroupItem,
  radioGroupItemClasses as radioGroupControlClasses,
  radioItemClasses as radioGroupMarkClasses,
}
