import type * as React from "react"

import { cn } from "@/lib/utils"
import { Button } from "@/registry/ui/button"

/**
 * A Callout is page content, not an ephemeral message: it carries no live
 * region, no dismiss action and no timer. Each variant reuses the token pair
 * of its Alert equivalent on a light surface and adds a 4 px left rule in the
 * variant colour without dropping the 1 px surface border.
 */

export type CalloutVariant = "info" | "success" | "warning" | "highlight"

export type CalloutCta = {
  label: string
  href: string
}

export type CalloutProps = Omit<React.ComponentProps<"div">, "children"> & {
  variant: CalloutVariant
  title: string
  body: string
  cta?: CalloutCta
}

export const calloutClasses =
  "flex w-full flex-col gap-2 rounded-md border p-4 text-sm"

export const calloutTitleClasses = "font-semibold leading-snug"

export const calloutBodyClasses = "leading-relaxed"

export const calloutCtaClasses = "mt-1 w-fit"

export const calloutVariantClasses: Record<CalloutVariant, string> = {
  info:
    "border-[var(--info-surface)] border-l-4 border-l-[var(--info)] bg-[var(--info-surface)] text-[var(--info-surface-foreground)]",
  success:
    "border-[var(--success-surface)] border-l-4 border-l-[var(--success-surface-foreground)] bg-[var(--success-surface)] text-[var(--success-surface-foreground)]",
  warning:
    "border-[var(--warning)] border-l-4 border-l-[var(--warning-foreground)] bg-[var(--warning)] text-[var(--warning-foreground)]",
  highlight:
    "border-[var(--highlight)] border-l-4 border-l-[var(--highlight-strong)] bg-[var(--highlight)] text-[var(--highlight-foreground)]",
}

export function Callout({
  variant,
  title,
  body,
  cta,
  className,
  ...props
}: CalloutProps) {
  return (
    <div
      data-slot="callout"
      data-variant={variant}
      className={cn(calloutClasses, calloutVariantClasses[variant], className)}
      {...props}
    >
      <p data-slot="callout-title" className={calloutTitleClasses}>
        {title}
      </p>
      <p data-slot="callout-body" className={calloutBodyClasses}>
        {body}
      </p>
      {cta ? (
        <Button asChild variant="tertiary" className={calloutCtaClasses}>
          <a data-slot="callout-cta" href={cta.href}>
            {cta.label}
          </a>
        </Button>
      ) : null}
    </div>
  )
}
