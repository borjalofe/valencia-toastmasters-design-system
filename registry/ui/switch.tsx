import type * as React from "react"
import * as SwitchPrimitive from "@radix-ui/react-switch"

import { cn } from "@/lib/utils"

/**
 * The club's switch. Radix owns the state: the root is a `role="switch"`
 * button whose `aria-checked` is announced as on or off, and space or enter
 * flips it. The component declares no `aria-checked` of its own, because a
 * second source of truth for one state eventually disagrees with the first.
 *
 * The 44 px root is the target and the visible track sits inside it, so the
 * touch floor never inflates the control. The track is `--primary` when on and
 * `--brand-surface-500` when off; the thumb travels and changes fill, so the
 * state never rests on colour alone.
 *
 * Thumb contrast against the track has to clear 3:1 in both themes. No
 * semantic token is dark in both themes — the dark layer flips them — so the
 * off thumb uses the `--brand-ink-900` primitive, which keeps one value in
 * both, and the on thumb uses `--primary-foreground`, which follows the track.
 * A disabled switch keeps the muted pair and never dims by opacity.
 *
 * A switch without a name announces a state nobody can attribute. The type
 * requires `aria-label` or `aria-labelledby`, so a nameless switch does not
 * compile; `scripts/check_switch.py` resolves the same rule on the artboard.
 */
const switchClasses = [
  "group inline-flex min-h-11 min-w-11 shrink-0 items-center justify-center",
  "focus-visible:outline-3 focus-visible:outline-offset-2 focus-visible:outline-ring",
  "disabled:cursor-not-allowed",
].join(" ")

const switchTrackClasses = [
  "flex h-6 w-10 items-center rounded-full p-1",
  "bg-[var(--brand-surface-500)] group-data-[state=checked]:bg-primary",
  "group-data-[disabled]:bg-muted",
].join(" ")

const switchThumbClasses = [
  "size-4 rounded-full bg-[var(--brand-ink-900)]",
  "group-data-[state=checked]:translate-x-4 group-data-[state=checked]:bg-primary-foreground",
  "group-data-[disabled]:bg-muted-foreground",
].join(" ")

type SwitchName =
  | { "aria-label": string; "aria-labelledby"?: string }
  | { "aria-labelledby": string; "aria-label"?: string }

type SwitchProps = Omit<
  React.ComponentProps<typeof SwitchPrimitive.Root>,
  "aria-label" | "aria-labelledby"
> &
  SwitchName

function Switch({ className, ...props }: SwitchProps) {
  return (
    <SwitchPrimitive.Root
      data-slot="switch"
      className={cn(switchClasses, className)}
      {...props}
    >
      <span data-slot="switch-track" aria-hidden="true" className={switchTrackClasses}>
        <SwitchPrimitive.Thumb data-slot="switch-thumb" className={switchThumbClasses} />
      </span>
    </SwitchPrimitive.Root>
  )
}

export { Switch, switchClasses, switchTrackClasses, switchThumbClasses }
