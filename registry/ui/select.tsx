import type * as React from "react"
import * as SelectPrimitive from "@radix-ui/react-select"

import { cn } from "@/lib/utils"

/**
 * The club's select. The trigger is a field: it carries the same boundary,
 * focus ring, invalid border and disabled pair as `input`, at the same 44 px
 * floor, so a select next to a text field does not read as a different kind of
 * control.
 *
 * The popup is the one place `--border` is allowed: a panel edge is decorative,
 * the field edge is a boundary. The highlighted item is the accent pair, which
 * is what the keyboard moves and what the eye follows.
 *
 * Keyboard navigation, `aria-expanded`, typeahead and the roving focus belong to
 * the Radix primitive. This file adds no key handler and no ARIA state of its
 * own: a hand-written `onKeyDown` here would be a second keyboard model fighting
 * the one that already works.
 */
const triggerClasses = [
  "flex min-h-11 w-full min-w-0 items-center justify-between gap-2 rounded-md border px-3 py-2 text-left",
  "border-input bg-background text-base text-foreground",
  "data-[placeholder]:text-muted-foreground",
  "data-[state=open]:border-ring",
  "focus-visible:outline-3 focus-visible:outline-offset-2 focus-visible:outline-ring",
  "aria-invalid:border-destructive",
  "disabled:cursor-not-allowed disabled:bg-muted disabled:text-muted-foreground",
].join(" ")

const contentClasses = [
  "z-50 max-h-[var(--radix-select-content-available-height)] min-w-32 overflow-hidden overflow-y-auto rounded-md border border-border",
  "bg-popover p-1 text-popover-foreground shadow-md",
].join(" ")

const itemClasses = [
  "relative flex w-full cursor-default select-none items-center gap-2 rounded-sm py-1.5 pr-2 pl-8 text-base outline-hidden",
  "focus:bg-accent focus:text-accent-foreground",
  "data-[disabled]:pointer-events-none data-[disabled]:text-muted-foreground",
].join(" ")

const labelClasses = "px-2 py-1.5 text-sm font-semibold text-muted-foreground"

const Select = SelectPrimitive.Root
const SelectGroup = SelectPrimitive.Group
const SelectValue = SelectPrimitive.Value

function SelectTrigger({
  className,
  children,
  ...props
}: React.ComponentProps<typeof SelectPrimitive.Trigger>) {
  return (
    <SelectPrimitive.Trigger
      data-slot="select-trigger"
      className={cn(triggerClasses, className)}
      {...props}
    >
      {children}
      <SelectPrimitive.Icon asChild>
        <svg
          aria-hidden="true"
          viewBox="0 0 16 16"
          className="size-4 shrink-0 text-muted-foreground"
          fill="none"
          stroke="currentColor"
          strokeWidth="2"
        >
          <path d="M4 6l4 4 4-4" />
        </svg>
      </SelectPrimitive.Icon>
    </SelectPrimitive.Trigger>
  )
}

function SelectContent({
  className,
  children,
  position = "popper",
  ...props
}: React.ComponentProps<typeof SelectPrimitive.Content>) {
  return (
    <SelectPrimitive.Portal>
      <SelectPrimitive.Content
        data-slot="select-content"
        position={position}
        className={cn(contentClasses, className)}
        {...props}
      >
        <SelectPrimitive.Viewport>{children}</SelectPrimitive.Viewport>
      </SelectPrimitive.Content>
    </SelectPrimitive.Portal>
  )
}

function SelectLabel({ className, ...props }: React.ComponentProps<typeof SelectPrimitive.Label>) {
  return (
    <SelectPrimitive.Label
      data-slot="select-label"
      className={cn(labelClasses, className)}
      {...props}
    />
  )
}

function SelectItem({
  className,
  children,
  ...props
}: React.ComponentProps<typeof SelectPrimitive.Item>) {
  return (
    <SelectPrimitive.Item
      data-slot="select-item"
      className={cn(itemClasses, className)}
      {...props}
    >
      <span className="absolute left-2 flex size-3.5 items-center justify-center" aria-hidden="true">
        <SelectPrimitive.ItemIndicator>
          <svg
            aria-hidden="true"
            viewBox="0 0 16 16"
            className="size-3.5"
            fill="none"
            stroke="currentColor"
            strokeWidth="2"
          >
            <path d="M3 8l3.5 3.5L13 5" />
          </svg>
        </SelectPrimitive.ItemIndicator>
      </span>
      <SelectPrimitive.ItemText>{children}</SelectPrimitive.ItemText>
    </SelectPrimitive.Item>
  )
}

function SelectSeparator({
  className,
  ...props
}: React.ComponentProps<typeof SelectPrimitive.Separator>) {
  return (
    <SelectPrimitive.Separator
      data-slot="select-separator"
      className={cn("my-1 h-px bg-border", className)}
      {...props}
    />
  )
}

export {
  Select,
  SelectGroup,
  SelectValue,
  SelectTrigger,
  SelectContent,
  SelectLabel,
  SelectItem,
  SelectSeparator,
  triggerClasses as selectTriggerClasses,
  contentClasses as selectContentClasses,
  itemClasses as selectItemClasses,
}
