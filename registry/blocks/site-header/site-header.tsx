"use client"

import * as React from "react"
import { ChevronDown, Menu, Search, X } from "lucide-react"

import { cn } from "@/lib/utils"
import { Button } from "@/registry/ui/button"
import { Input } from "@/registry/ui/input"
import { Label } from "@/registry/ui/label"

/**
 * The club's site header. A solid `--brand-maroon-600` bar over the brand
 * gradient, the navigation inside `--container-nav`, sticky with `--z-sticky`.
 *
 * Navigation opens on click, `Enter`, `Space` and the arrow keys, never on
 * hover: a menu that appears under the pointer covers the link the reader was
 * aiming for and leaves keyboard users a different path. The mobile disclosure
 * is the block's own, not a Sheet: it carries `aria-expanded`, keeps focus
 * inside while open, closes on `Esc` and returns focus to the button that
 * opened it.
 */

export type SiteNavLink = {
  label: string
  href: string
}

export type SiteNavItem = SiteNavLink & {
  children?: SiteNavLink[]
}

export type SiteHeaderProps = Omit<React.ComponentProps<"header">, "children"> & {
  items: SiteNavItem[]
  brand?: SiteNavLink
  searchLabel?: string
}

const DEFAULT_BRAND: SiteNavLink = {
  label: "Valencia Toastmasters",
  href: "/",
}

const FOCUSABLE =
  'a[href], button:not([disabled]), input:not([disabled])'

const ringClasses =
  "focus-visible:outline-none focus-visible:ring-[3px] focus-visible:ring-[var(--brand-surface-0)] focus-visible:ring-offset-2 focus-visible:ring-offset-[var(--brand-maroon-700)]"

const headerItemClasses = cn(
  "inline-flex h-11 scroll-mt-[var(--site-header-height)] items-center gap-1 rounded-md px-3 text-sm font-medium text-[var(--brand-surface-0)] transition-[background-color] hover:bg-[color-mix(in_srgb,var(--brand-surface-0)_14%,transparent)]",
  ringClasses,
)

function focusables(root: HTMLElement | null): HTMLElement[] {
  if (!root) return []
  return Array.from(root.querySelectorAll<HTMLElement>(FOCUSABLE)).filter(
    (element) => element.closest("[hidden]") === null,
  )
}

function SiteSearch({
  id,
  label = "Buscar en el sitio",
  className,
}: {
  id: string
  label?: string
  className?: string
}) {
  return <search className={cn("items-center gap-2", className)}>
    <form
      className="flex w-full items-center gap-2"
      onSubmit={(event) => event.preventDefault()}
    >
      <Label htmlFor={id} className="sr-only">
        {label}
      </Label>
      <Input
        id={id}
        name="q"
        type="search"
        placeholder="Buscar"
        className="h-11 w-44 scroll-mt-[var(--site-header-height)]"
      />
      <Button
        type="submit"
        size="sm"
        variant="highlight"
        aria-label="Buscar"
        className="scroll-mt-[var(--site-header-height)]"
      >
        <Search aria-hidden="true" className="size-4" />
      </Button>
    </form>
  </search>
}

function NavSubmenu({ item }: { item: SiteNavItem }) {
  const [open, setOpen] = React.useState(false)
  const triggerRef = React.useRef<HTMLButtonElement>(null)
  const panelRef = React.useRef<HTMLUListElement>(null)
  const panelId = `${React.useId()}-panel`
  const links = item.children ?? []

  const close = (returnFocus: boolean) => {
    setOpen(false)
    if (returnFocus) triggerRef.current?.focus()
  }

  const openWith = (edge: "first" | "last") => {
    setOpen(true)
    window.requestAnimationFrame(() => {
      const items = focusables(panelRef.current)
      const target = edge === "first" ? items[0] : items[items.length - 1]
      target?.focus()
    })
  }

  const onTriggerKeyDown = (event: React.KeyboardEvent<HTMLButtonElement>) => {
    if (event.key === "ArrowDown") {
      event.preventDefault()
      openWith("first")
    } else if (event.key === "ArrowUp") {
      event.preventDefault()
      openWith("last")
    } else if (event.key === "Escape") {
      close(true)
    }
  }

  const onPanelKeyDown = (event: React.KeyboardEvent<HTMLUListElement>) => {
    if (event.key === "Escape") {
      event.preventDefault()
      event.stopPropagation()
      close(true)
      return
    }
    if (event.key !== "ArrowDown" && event.key !== "ArrowUp") return
    const items = focusables(panelRef.current)
    if (items.length === 0) return
    const current = items.indexOf(document.activeElement as HTMLElement)
    const delta = event.key === "ArrowDown" ? 1 : -1
    const next = items[(current + delta + items.length) % items.length]
    event.preventDefault()
    next?.focus()
  }

  return (
    <li
      className="relative"
      onBlur={(event) => {
        const next = event.relatedTarget as Node | null
        if (next && !event.currentTarget.contains(next)) setOpen(false)
      }}
    >
      <button
        ref={triggerRef}
        type="button"
        aria-expanded={open}
        aria-controls={panelId}
        onClick={() => setOpen((value) => !value)}
        onKeyDown={onTriggerKeyDown}
        className={headerItemClasses}
      >
        {item.label}
        <ChevronDown aria-hidden="true" className="size-4" />
      </button>
      <ul
        ref={panelRef}
        id={panelId}
        hidden={!open}
        onKeyDown={onPanelKeyDown}
        className="absolute left-0 top-full z-[var(--z-sticky)] mt-1 min-w-48 rounded-md border border-[var(--border)] bg-[var(--popover)] p-1 text-[var(--popover-foreground)] shadow-[var(--shadow-tooltip)]"
      >
        {links.map((link) =>
          <li key={link.href}>
            <a
              href={link.href}
              className={cn(
                "block scroll-mt-[var(--site-header-height)] rounded-sm px-3 py-2 text-sm text-[var(--popover-foreground)] hover:bg-[var(--accent)] hover:text-[var(--accent-foreground)]",
                ringClasses,
              )}
            >
              {link.label}
            </a>
          </li>
        )}
      </ul>
    </li>
  )
}

function SiteHeader({
  items,
  brand = DEFAULT_BRAND,
  searchLabel = "Buscar en el sitio",
  className,
  ...props
}: SiteHeaderProps) {
  const [mobileOpen, setMobileOpen] = React.useState(false)
  const openerRef = React.useRef<HTMLButtonElement>(null)
  const panelRef = React.useRef<HTMLDivElement>(null)
  const headerRef = React.useRef<HTMLElement>(null)
  const baseId = React.useId()
  const mobileId = `${baseId}-mobile`

  React.useEffect(() => {
    if (!mobileOpen) return
    const first = focusables(panelRef.current)[0]
    first?.focus()
  }, [mobileOpen])

  const closeMobile = React.useCallback((returnFocus: boolean) => {
    setMobileOpen(false)
    if (returnFocus) openerRef.current?.focus()
  }, [])

  const onPanelKeyDown = React.useCallback((event: KeyboardEvent) => {
    if (event.key !== "Tab") return
    const found = focusables(panelRef.current)
    if (found.length === 0) return
    const first = found[0]
    const last = found[found.length - 1]
    if (event.shiftKey && document.activeElement === first) {
      event.preventDefault()
      last?.focus()
    } else if (!event.shiftKey && document.activeElement === last) {
      event.preventDefault()
      first?.focus()
    }
  }, [])

  const onHeaderKeyDown = React.useCallback(
    (event: KeyboardEvent) => {
      if (event.key === "Escape" && mobileOpen) {
        event.preventDefault()
        closeMobile(true)
      }
    },
    [mobileOpen, closeMobile],
  )

  React.useEffect(() => {
    const header = headerRef.current
    if (!header || !mobileOpen) return
    header.addEventListener("keydown", onHeaderKeyDown)
    return () => header.removeEventListener("keydown", onHeaderKeyDown)
  }, [mobileOpen, onHeaderKeyDown])

  React.useEffect(() => {
    const panel = panelRef.current
    if (!panel) return
    panel.addEventListener("keydown", onPanelKeyDown)
    return () => panel.removeEventListener("keydown", onPanelKeyDown)
  }, [onPanelKeyDown])

  return <header
      ref={headerRef}
      data-slot="site-header"
      className={cn(
        "[--site-header-height:9rem] sticky top-0 z-[var(--z-sticky)] w-full",
        className,
      )}
      {...props}
    >
      <div
        data-slot="site-header-bar"
        aria-hidden="true"
        className="h-[2.625rem] w-full bg-[var(--brand-maroon-600)]"
      />
      <div className="w-full bg-[linear-gradient(180deg,var(--brand-maroon-400),var(--brand-maroon-700))]">
        <div className="mx-auto flex w-full max-w-[var(--container-nav)] items-center gap-2 px-4 py-2">
          <a
            href={brand.href}
            className={cn(
              "mr-2 inline-flex h-11 scroll-mt-[var(--site-header-height)] items-center rounded-md px-2 text-sm font-bold tracking-caps text-[var(--brand-surface-0)] uppercase",
              ringClasses,
            )}
          >
            {brand.label}
          </a>

          <nav aria-label="Principal" className="hidden md:block">
            <ul className="flex items-center gap-1">
              {items.map((item) =>
                item.children && item.children.length > 0
                  ? <NavSubmenu key={item.href} item={item} />
                  : <li key={item.href}>
                      <a href={item.href} className={headerItemClasses}>
                        {item.label}
                      </a>
                    </li>,
              )}
            </ul>
          </nav>

          <SiteSearch
            id={`${baseId}-search-desktop`}
            label={searchLabel}
            className="ml-auto hidden md:flex"
          />

          <Button
            ref={openerRef}
            type="button"
            size="sm"
            variant="ghost"
            aria-expanded={mobileOpen}
            aria-controls={mobileId}
            aria-label={mobileOpen ? "Cerrar menú" : "Abrir menú"}
            onClick={() => setMobileOpen((value) => !value)}
            className={cn(
              "ml-auto scroll-mt-[var(--site-header-height)] text-[var(--brand-surface-0)] hover:bg-[color-mix(in_srgb,var(--brand-surface-0)_14%,transparent)] md:hidden",
              ringClasses,
            )}
          >
            {mobileOpen ? (
              <X aria-hidden="true" className="size-5" />
            ) : (
              <Menu aria-hidden="true" className="size-5" />
            )}
          </Button>
        </div>

        <div
          ref={panelRef}
          id={mobileId}
          hidden={!mobileOpen}
          className="mx-auto w-full max-w-[var(--container-nav)] px-4 pb-4 md:hidden"
        >
          <nav aria-label="Principal (móvil)">
            <ul className="flex flex-col gap-1">
              {items.flatMap((item) => [
                <li key={item.href}>
                  <a href={item.href} className={headerItemClasses}>
                    {item.label}
                  </a>
                </li>,
                ...(item.children ?? []).map((child) =>
                  <li key={`${item.href}-${child.href}`}>
                    <a
                      href={child.href}
                      className={cn(headerItemClasses, "pl-6 text-sm font-normal")}
                    >
                      {child.label}
                    </a>
                  </li>
                ),
              ])}
            </ul>
          </nav>
          <SiteSearch
            id={`${baseId}-search-mobile`}
            label={searchLabel}
            className="mt-3 flex"
          />
        </div>
      </div>
    </header>
}

export { SiteHeader, SiteSearch, NavSubmenu, headerItemClasses, ringClasses }
