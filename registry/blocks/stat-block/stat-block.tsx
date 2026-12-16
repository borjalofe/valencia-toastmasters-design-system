import * as React from "react"

import { cn } from "@/lib/utils"

export type StatBlockAlign = "left" | "right"

export type StatBlockItem = {
  /** The figure as text: no counting animation and no automatic formatting. */
  value: string
  /** The caption under the figure. */
  label: string
}

export type StatBlockProps = Omit<React.ComponentProps<"div">, "children"> & {
  items: StatBlockItem[]
  /** Which grid edge the figure and its label follow. Defaults to "left". */
  align?: StatBlockAlign
}

const alignClasses: Record<StatBlockAlign, string> = {
  left: "text-left",
  right: "text-right",
}

export const statValueClasses =
  "block font-[family-name:var(--font-display)] text-[length:var(--text-7xl)] leading-none"

export const statLabelClasses =
  "mt-[var(--space-control-y)] block text-sm tracking-wide break-words"

/** Cell shape shared by the artboard and the block: top rule in --primary. */
export const statCellClasses =
  "min-w-0 border-t border-[var(--primary)] pt-[var(--space-card-stack)]"

export function StatBlock({ items, align = "left", className, ...props }: StatBlockProps) {
  return (
    <div
      data-slot="stat-block"
      data-align={align}
      className={cn(
        "grid grid-cols-1 gap-[var(--space-grid-gutter)] md:grid-cols-2 lg:grid-cols-3",
        className,
      )}
      {...props}
    >
      {items.map((item, index) => (
        <div
          key={`${item.value}-${index}`}
          data-slot="stat"
          className={cn(statCellClasses, alignClasses[align])}
        >
          <span data-slot="stat-value" className={statValueClasses}>
            {item.value}
          </span>
          <span data-slot="stat-label" className={statLabelClasses}>
            {item.label}
          </span>
        </div>
      ))}
    </div>
  )
}
