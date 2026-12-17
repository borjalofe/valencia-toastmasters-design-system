import type * as React from "react"

import { cn } from "@/lib/utils"

/**
 * A persistent message inside the page. It is not a toast: an alert stays
 * where the reader can read it again, and it cannot be dismissed or timed out
 * in v0.1, so nothing that matters is ever shown only briefly.
 *
 * Four variants, one per severity, each carrying its own token pair:
 * `info` and `success` and `warning` are tinted surfaces with their own
 * foreground; `destructive` is the only outline, drawn with `--destructive`
 * as border and as text on the page surface. `success` never uses the raw
 * Bootstrap green: `--success-surface-foreground` darkens it to 6.55:1.
 *
 * The severity decides the live region. `destructive` announces itself with
 * `role="alert"` the moment it mounts; the quieter three use `role="status"`,
 * which waits for a pause. Both roles are derived from the variant, so a
 * caller cannot accidentally announce a destructive message politely.
 *
 * The icon is optional and never carries meaning alone: when an `icon` is
 * passed, the type also requires `iconLabel`, which names the wrapper as an
 * image so a reader without the glyph still hears why the icon is there.
 */
const alertClasses = "flex w-full items-start gap-3 rounded-md border p-4 text-sm"

const alertVariantClasses = {
  info:
    "border-[var(--info-surface)] bg-[var(--info-surface)] text-[var(--info-surface-foreground)]",
  success:
    "border-[var(--success-surface)] bg-[var(--success-surface)] text-[var(--success-surface-foreground)]",
  warning: "border-[var(--warning)] bg-[var(--warning)] text-[var(--warning-foreground)]",
  destructive: "border-destructive bg-background text-destructive",
}

const alertTitleClasses = "font-semibold leading-snug"
const alertDescriptionClasses = "mt-1 leading-relaxed"
const alertIconClasses = "mt-0.5 shrink-0"

type AlertVariant = keyof typeof alertVariantClasses

type AlertIcon =
  | { icon?: undefined; iconLabel?: undefined }
  | { icon: React.ReactNode; iconLabel: string }

type AlertProps = {
  variant: AlertVariant
  title: string
  description?: string
  className?: string
} & AlertIcon

function Alert({ variant, title, description, icon, iconLabel, className }: AlertProps) {
  const role = variant === "destructive" ? "alert" : "status"

  return (
    <div
      data-slot="alert"
      data-variant={variant}
      role={role}
      className={cn(alertClasses, alertVariantClasses[variant], className)}
    >
      {icon !== undefined ? (
        <span data-slot="alert-icon" role="img" aria-label={iconLabel} className={alertIconClasses}>
          {icon}
        </span>
      ) : null}
      <div data-slot="alert-body" className="min-w-0">
        <p data-slot="alert-title" className={alertTitleClasses}>
          {title}
        </p>
        {description ? (
          <p data-slot="alert-description" className={alertDescriptionClasses}>
            {description}
          </p>
        ) : null}
      </div>
    </div>
  )
}

export {
  Alert,
  alertClasses,
  alertVariantClasses,
  alertTitleClasses,
  alertDescriptionClasses,
  alertIconClasses,
}
export type { AlertProps, AlertVariant }
