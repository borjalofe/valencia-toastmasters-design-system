import * as React from "react"

import { cn } from "@/lib/utils"
import { Button } from "@/registry/ui/button"

/**
 * The homepage hero: one slide, one call to action, no carousel. A single
 * banner is a statement; slides, dots and autoplay are `carousel`, which
 * arrives in v0.6 and is decided in the site backlog, not here.
 *
 * With an image the banner paints the photo and covers it with
 * `--brand-scrim` so the headline stays readable over the lightest region;
 * the text over the scrim is `--brand-surface-0`, which clears 4.5:1 over the
 * placeholder's worst stop and over any photo no brighter than it. Without an
 * image the banner is a solid `--primary` surface with `--primary-foreground`.
 * The block ships no image binaries and no external resources: the caller
 * passes the source.
 */

export type HeroBannerImage = {
  src: string
  alt?: string
}

export type HeroBannerCta = {
  label: string
  href: string
}

export type HeroBannerProps = Omit<React.ComponentProps<"section">, "children"> & {
  title: string
  cta: HeroBannerCta
  description?: string
  image?: HeroBannerImage
}

const heroTitleClasses =
  "m-0 text-[length:var(--text-7xl)] leading-[var(--leading-tight)] font-bold"

const heroDescriptionClasses = "m-0 text-[length:var(--text-lg)]"

const heroCtaClasses =
  "rounded-[var(--radius-pill)] text-[length:var(--text-lg)] whitespace-nowrap"

function HeroBanner({
  title,
  cta,
  description,
  image,
  className,
  ...props
}: HeroBannerProps) {
  const hasImage = Boolean(image)
  const tone = hasImage
    ? "text-[var(--brand-surface-0)]"
    : "text-[var(--primary-foreground)]"

  return (
    <section
      data-slot="hero-banner"
      data-variant={hasImage ? "image" : "plain"}
      className={cn(
        "relative isolate overflow-hidden",
        hasImage ? "bg-[var(--brand-maroon-700)]" : "bg-[var(--primary)]",
        tone,
        className,
      )}
      {...props}
    >
      {image ? (
        <>
          <img
            src={image.src}
            alt={image.alt ?? ""}
            aria-hidden={image.alt ? undefined : true}
            data-slot="hero-image"
            className="absolute inset-0 -z-10 size-full object-cover"
          />
          <div
            data-slot="hero-scrim"
            aria-hidden="true"
            className="absolute inset-0 -z-10 bg-[var(--brand-scrim)]"
          />
        </>
      ) : null}
      <div
        data-slot="hero-inner"
        className="mx-auto flex w-full max-w-[var(--container-nav)] flex-col items-start gap-4 p-[var(--space-hero-pad)]"
      >
        <h1 data-slot="hero-title" className={cn(heroTitleClasses, tone)}>
          {title}
        </h1>
        {description ? (
          <p
            data-slot="hero-description"
            className={cn(heroDescriptionClasses, tone)}
          >
            {description}
          </p>
        ) : null}
        <Button asChild variant="tertiary" className={heroCtaClasses}>
          <a href={cta.href}>{cta.label}</a>
        </Button>
      </div>
    </section>
  )
}

export {
  HeroBanner,
  heroCtaClasses,
  heroDescriptionClasses,
  heroTitleClasses,
}
