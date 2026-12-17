# Valencia Toastmasters — design system

Tokens for the new Valencia Toastmasters site. Source of truth: `preset/tokens.css`, the sheet that ships; `design/tokens.css` only imports it.
Reference identity: `https://www.toastmasters.org` (Toastmasters International, the parent organisation).
Target stack: Tailwind CSS v4 + shadcn/ui over Radix. Full evidence, evidence classes and open gates: `docs/design-system-brief.md`. Bootstrap 3 → shadcn component mapping: `docs/bootstrap-to-shadcn.md`.

Evidence classes: **E1** declared in the reference CSS, **E2** observed in served markup, **E3** arithmetic or inferred, **D** derived to satisfy WCAG AA (the ratio is shown).

## Brand colors

Values inherited from the parent brand. `toastmasters.org` is the only source; no local club identity was captured, so treat these as `inherited` (see gate G1).

| Token | Value | Usage | Evidence |
| --- | --- | --- | --- |
| `--brand-maroon-500` | `#772432` | Primary brand colour: primary actions, headings accents, rules | E1 `Site.css .btn-primary{background-color}` |
| `--brand-maroon-800` | `#52141d` | Primary hover and focus | E1 `Site.css .btn-primary:hover` |
| `--brand-maroon-700` | `#69212d` | Header gradient dark stop | E1 `Site.css .mainHeader{background}` |
| `--brand-maroon-600` | `#722431` | Header top bar, editorial rules | E1 `Site.css .mainHeader{border-top:42px solid}` |
| `--brand-maroon-400` | `#892c3b` | Header gradient light stop | E1 `Site.css .mainHeader{background}` |
| `--brand-maroon-900` | `#49141c` | Gradient end for primary buttons | E1 `Site.css .btn-primary.btn-gradient` |
| `--brand-navy-700` | `#004165` | Secondary brand colour: informational surfaces, dark panels | E1 `Site.css .blueBox{background}` |
| `--brand-navy-800` | `#012a42` | Navy hover | E1 `Site.css .btn-info:hover` |
| `--brand-navy-600` | `#006094` | Light navy for gradients and hover text on dark | E1 `common.css :root{--secondary:#006094}` |
| `--brand-navy-900` | `#022a3a` | Deep navy gradient stop, dark-theme background | E1 `main.css .bg-graidient-blue` |
| `--brand-yellow-400` | `#f2df74` | Attention accent: highlight chips, badges, dark-theme primary | E1 `Site.css .btn-secondary:hover`, `.memberNav a` |
| `--brand-gold-400` | `#dcb33b` | Strong accent surface; always pairs with ink, never white | E1 `Site.css .btn-secondary{background}` |
| `--brand-blue-700` | `#0248c2` | Link text and pagination | E1 `Site.css .pagination>li>a` |
| `--brand-blue-600` | `#035fc2` | Focus ring | E1 `main.css a:focus-visible{outline:3px solid}` |
| `--brand-blue-500` | `#005dc9` | Visited link | E1 `Site.css .login-container footer a:visited` |
| `--brand-ink-900` | `#1d252c` | Default body text | E1 `Site.css .siteWrap{color}` |
| `--brand-ink-800` | `#333333` | Heading text | E1 `Site.css h4{color:#333}`, `common.css --csptext` |
| `--brand-ink-700` | `#414346` | h5 and dense label text | E1 `Site.css h5{color:#414346}` |
| `--brand-ink-600` | `#5f6a72` | Muted and secondary text | E1 `Site.css .itemList.barStyle ul a` |
| `--brand-ink-500` | `#6c6d6a` | Footer metadata, back-to-top surface | E1 `Site.css .menuTools .btn-default` |
| `--brand-neutral-divider` | `#a9b2b1` | Structural dividers between menu rows | E1 `Site.css .secondaryNav .mainMenu li{border-top}` |
| `--brand-neutral-border` | `#d1d2d4` | Decorative borders and card outlines | E1 `Site.css .menuWrap` |
| `--brand-surface-0` | `#ffffff` | Page surface | E1 `main.css body{background-color}` |
| `--brand-surface-50` | `#fbfbfb` | Modal header, quiet panel | E1 `Modal.css .modal-header` |
| `--brand-surface-100` | `#f7f7f7` | Alternating section bands | E1 `Site.css .filters li` |
| `--brand-surface-200` | `#f5f5f5` | Wells, tab panes, input wells | E1 `bootstrap.css .well` |
| `--brand-surface-300` | `#eeeeed` | Content boxes | E1 `Site.css .contentBox` |
| `--brand-surface-400` | `#e8e8e8` | Control default surface | E1 `Site.css .btn-default` |
| `--brand-surface-500` | `#e0e0e0` | Disabled and inert surfaces | E1 `Site.css .filters li` |
| `--brand-scrim` | `rgb(0 0 0 / 0.5)` | Hero image scrim, modal backdrop | E1 `Site.css .heroBanners .slide:after` |
| `--brand-danger` | `#a94442` | Source of `--destructive` | E1 `login.min.css .text-danger` |
| `--brand-success-source` | `#5cb85c` | Reference-only: Bootstrap green kept as the provenance of the success derivation | E1 `bootstrap.css .btn-success` |
| `--brand-success-surface` | `#dff0d8` | Source of `--success-surface` | E1 `bootstrap.css .alert-success` |
| `--brand-warning-surface` | `#fffaba` | Source of `--warning` | E1 `Site.css .alert-warning` |
| `--brand-warning-ink` | `#5e6b74` | Source of `--warning-foreground` | E1 `Site.css .alert-warning{color}` |
| `--brand-info-surface` | `#d9edf7` | Source of `--info-surface` | E1 `bootstrap.css .alert-info` |

## Semantic colors

The shadcn contract. Components consume these names only; they resolve into the brand layer above.

| Token | Value | Usage | Evidence |
| --- | --- | --- | --- |
| `--background` | `var(--brand-surface-0)` | Page background | E1 |
| `--foreground` | `var(--brand-ink-900)` | Default text (15.52:1) | E1 |
| `--card` | `var(--brand-surface-0)` | Card surface | E1 |
| `--card-foreground` | `var(--brand-ink-900)` | Card text | E1 |
| `--popover` | `var(--brand-surface-0)` | Overlay surface | E1 |
| `--popover-foreground` | `var(--brand-ink-900)` | Overlay text | E1 |
| `--primary` | `var(--brand-maroon-500)` | Primary action (10.08:1 with white) | E1 |
| `--primary-foreground` | `#ffffff` | Label on primary | E1 |
| `--primary-hover` | `var(--brand-maroon-800)` | Primary hover | E1 |
| `--secondary` | `var(--brand-surface-200)` | Quiet action surface. Not the brand navy see A3 | E1 |
| `--secondary-foreground` | `var(--brand-ink-900)` | Label on secondary | E1 |
| `--tertiary` | `var(--brand-surface-0)` | Outlined call to action: white fill | E1 `main.css .button-secondary{background-color}` |
| `--tertiary-foreground` | `var(--brand-maroon-500)` | Outline label (10.08:1) | E1 |
| `--tertiary-border` | `var(--brand-maroon-500)` | Outline border (10.08:1) | E1 `main.css .button-secondary{border}` |
| `--muted` | `var(--brand-surface-200)` | Muted surface | E1 |
| `--muted-foreground` | `var(--brand-ink-600)` | Muted text (5.54:1) | E1 |
| `--accent` | `var(--brand-surface-200)` | Menubar and list hover surface | E1 |
| `--accent-foreground` | `var(--brand-maroon-500)` | Hover label | E1 |
| `--destructive` | `#a94442` | Destructive action (5.85:1 with white) | E1 `login.min.css .text-danger` |
| `--destructive-foreground` | `#ffffff` | Label on destructive | E1 |
| `--success` | `#428442` | Success action (4.55:1 with white) | D from E1 `#5cb85c`, which fails at 2.48:1 |
| `--success-foreground` | `#ffffff` | Label on success | E1 |
| `--success-surface` | `#dff0d8` | Success alert surface | E1 `bootstrap.css .alert-success` |
| `--success-surface-foreground` | `#2d5c30` | Success alert text (6.55:1) | D |
| `--warning` | `#fffaba` | Warning alert surface | E1 `Site.css .alert-warning` |
| `--warning-foreground` | `#5e6b74` | Warning alert text (5.13:1) | E1 `Site.css .alert-warning{color}` |
| `--info` | `var(--brand-navy-700)` | Informational action (10.80:1 with white) | E1 `Site.css .btn-info{background:#014165}` |
| `--info-foreground` | `#ffffff` | Label on info | E1 |
| `--info-surface` | `#d9edf7` | Info alert surface | E1 `bootstrap.css .alert-info` |
| `--info-surface-foreground` | `#31708f` | Info alert text (4.53:1) | E1 |
| `--highlight` | `var(--brand-yellow-400)` | Attention chip (11.52:1 with ink) | E1 |
| `--highlight-foreground` | `var(--brand-ink-900)` | Label on highlight | E1 |
| `--highlight-strong` | `var(--brand-gold-400)` | Emphasis surface (7.80:1 with ink) | E1 |
| `--border` | `var(--brand-neutral-border)` | Decorative borders only, 1.51:1 | E1 |
| `--input` | `#7f8b89` | Control boundary, 3.53:1 on white, 3.23:1 on `#f5f5f5` | D |
| `--ring` | `var(--brand-blue-600)` | Focus ring, 6.14:1 on white, 5.63:1 on `#f5f5f5` | E1 `main.css a:focus-visible` |
| `--link` | `var(--brand-blue-700)` | Link text (7.75:1) | E1 |
| `--link-hover` | `#742330` | Link hover (10.37:1) | E1 `Site.css .siteWrap a:hover` |
| `--link-visited` | `var(--brand-blue-500)` | Visited link (6.16:1 on white, 5.65:1 on `#f5f5f5`) | E1 `Site.css .login-container footer a:visited` |
| `--chart-1` | `var(--brand-maroon-500)` | Series 1 | E1 |
| `--chart-2` | `var(--brand-navy-700)` | Series 2 | E1 |
| `--chart-3` | `var(--brand-gold-400)` | Series 3 | E1 |
| `--chart-4` | `var(--brand-blue-700)` | Series 4 | E1 |
| `--chart-5` | `var(--brand-ink-600)` | Series 5 | E1 |
| `--sidebar` | `var(--brand-surface-50)` | Sidebar surface | E1 |
| `--sidebar-foreground` | `var(--brand-ink-900)` | Sidebar text | E1 |
| `--sidebar-primary` | `var(--brand-maroon-500)` | Sidebar active item | E1 |
| `--sidebar-primary-foreground` | `#ffffff` | Sidebar active label | E1 |
| `--sidebar-accent` | `var(--brand-surface-200)` | Sidebar hover | E1 |
| `--sidebar-accent-foreground` | `var(--brand-maroon-500)` | Sidebar hover label | E1 |
| `--sidebar-border` | `var(--brand-neutral-border)` | Sidebar divider | E1 |
| `--sidebar-ring` | `var(--brand-blue-700)` | Sidebar focus ring | E1 |

Gate G4 closed: the palette ships as two themes. `.dark` is part of the v0.1 contract and answers to the same contrast thresholds as the light layer, so no component is accepted with only one theme verified. It stays a design decision and not brand evidence, because the reference site has no dark theme.

## Typography

Gate G3 closed: the club holds no licence for Gotham A/B or Chaparral Pro, so Inter and Source Serif 4 are the canonical faces and not substitutes waiting for a licence. The licensed names appear only as a nominal local fallback in the stacks; no kit is loaded, no webfont is served and no binary is vendored.

| Token | Value | Usage | Evidence |
| --- | --- | --- | --- |
| `--font-sans` | `"Inter", ui-sans-serif, system-ui, ...` | Body, UI, navigation | E1 `Base/Typography.css`, `Site.css .siteWrap{font-family}` |
| `--font-display` | `"Inter", ui-sans-serif, system-ui, ...` | Headings and hero. Replaces Gotham A/B | E1 `homepage.css .logo-text` referenced Gotham; G3 closed |
| `--font-editorial` | `"Source Serif 4", "Chaparral Pro", Georgia, serif` | Long-form articles only. Replaces licensed chaparral-pro | E1 `Magazine.css .article-body`; G3 closed |
| `--font-mono` | `ui-monospace, "SFMono-Regular", ...` | Code and data | not in source |
| `--text-caption` | `0.75rem` | Captions and image credits | E1 `homepage.css p.caption` |
| `--text-sm` | `0.875rem` | Dense UI, footer, table cells | E1 `bootstrap.css @font-size-base` |
| `--text-base` | `1rem` | Body and controls | E1 `Site.css .form-control{font-size:16px}` |
| `--text-lg` | `1.125rem` | Article body, lead paragraphs | E1 `Magazine.css .article-body` |
| `--text-xl` | `1.25rem` | h5, modal titles | E1 `Modal.css .modal-header` |
| `--text-2xl` | `1.5rem` | h4, card titles | E1 `common.css .mainhead h3`, `homepage.css .card-h2` |
| `--text-3xl` | `1.75rem` | h3 | E1 `common.css h3{24px/28px}` |
| `--text-4xl` | `2.125rem` | h2 | E3 `Site.css h2 2.111em` at 16px |
| `--text-5xl` | `2.625rem` | h1 at desktop | E1 `Site.css h1{2.625em}` |
| `--text-6xl` | `3rem` | h1 at large desktop | E3 `Site.css h1 2.68em` at 18px |
| `--text-7xl` | `3.75rem` | Hero headline | E1 `Site.css .heroBanners .header h1` |
| `--leading-tight` | `1.1` | Headings | E1 `Site.css h1..h2` |
| `--leading-snug` | `1.25` | Buttons, labels | E1 `bootstrap.css .btn{line-height:1.42857}` rounded for controls |
| `--leading-normal` | `1.4` | Body | E1 `Site.css .siteWrap{line-height:1.4}` |
| `--leading-relaxed` | `1.5` | Fine print | E1 `homepage.css .fine-print` |
| `--leading-loose` | `2` | Editorial article body (18/36) | E1 `Magazine.css .article-body{line-height:36px}` |
| `--tracking-tight` | `-0.02em` | Large display sizes | E3 no declared tracking |
| `--tracking-normal` | `0em` | Default | E3 |
| `--tracking-wide` | `0.02em` | Small caps labels | E3 |
| `--tracking-caps` | `0.08em` | Uppercase eyebrows and table heads | E3 `Site.css .titleBar` uppercase, no declared spacing |

## Spacing

| Token | Value | Usage | Evidence |
| --- | --- | --- | --- |
| `--spacing` | `0.25rem` | Component-internal steps on a 4px grid | E3 snap of a 5/10/15/20 source rhythm |
| `--space-section-y` | `3.75rem` | Section rhythm at desktop | E1 `homepage.css .pad-60-0-60-0` |
| `--space-section-y-compact` | `1.875rem` | Section rhythm under 794px | E1 `homepage.css` |
| `--space-card-inset` | `1.875rem` | Card padding | E1 `homepage.css .card-white-pad-30` |
| `--space-card-stack` | `0.9375rem` | Vertical gap between cards | E1 `homepage.css .card-white-pad-0{margin:15px 0}` |
| `--space-grid-gutter` | `1.875rem` | Column gutter | E1 `bootstrap.css .row{margin:0 -15px}` |
| `--space-hero-pad` | `2.5rem` | Hero content padding | E1 `main.css` hero padding 40px |
| `--space-control-y` | `0.375rem` | Control vertical padding | E1 `bootstrap.css @padding-base-vertical` |
| `--space-control-x` | `0.75rem` | Control horizontal padding | E1 `bootstrap.css @padding-base-horizontal` |
| `--container-brand` | `73.125rem` | Main content max width | E1 `bootstrap.css @container-lg` |
| `--container-nav` | `74.625rem` | Header and nav max width | E1 `Site.css .mainNav` |

## Radius

| Token | Value | Usage | Evidence |
| --- | --- | --- | --- |
| `--radius` | `0.25rem` | Base radius all shadcn radii derive from | E1 `bootstrap.css @border-radius-base` |
| `--radius-sm` | `calc(var(--radius) * 0.6)` | Chips, badges | D shadcn v4 scale |
| `--radius-md` | `calc(var(--radius) * 0.8)` | Inputs, buttons | D shadcn v4 scale |
| `--radius-lg` | `calc(var(--radius) * 1.4)` | Cards, popovers | D shadcn v4 scale |
| `--radius-xl` | `calc(var(--radius) * 2.2)` | Dialogs | D shadcn v4 scale |
| `--radius-pill` | `9999px` | Homepage CTA style | E1 `homepage.css .btn{border-radius:20px/50px}` |
| `--radius-square` | `0px` | Panels, pagination, alerts, tabs | E1 `Site.css .panel`, `.pagination`, `.alert-warning` |

## Shadows

| Token | Value | Usage | Evidence |
| --- | --- | --- | --- |
| `--shadow-card` | `0 3px 6px rgb(0 0 0 / 0.16), 0 3px 6px rgb(0 0 0 / 0.23)` | Card hover elevation | E1 `homepage.css .card-white-pad-0` |
| `--shadow-list` | `2px 2px 5px rgb(0 0 0 / 0.1)` | Resting list row | E1 `Site.css .itemList.barStyle a` |
| `--shadow-list-hover` | `2px 4px 7px rgb(0 0 0 / 0.3)` | List row hover | E1 `Site.css .itemList.barStyle a:hover` |
| `--shadow-table` | `0 2px 4px rgb(0 0 0 / 0.2)` | Stacked table on mobile | E1 `Site.css .contentBox .table` |
| `--shadow-tooltip` | `0 6px 9px rgb(0 0 0 / 0.16)` | Tooltips and header menus | E1 `topnavigation.css .i_m_tooltip .hover_contant` |
| `--shadow-shell` | `0 0 8px rgb(0 0 0 / 0.6)` | Off-canvas drawer edge | E1 `Site.css .siteWrap` |

## Motion

| Token | Value | Usage | Evidence |
| --- | --- | --- | --- |
| `--ease-out` | `cubic-bezier(0, 0, 0.58, 1)` | Default easing, the reference site's `ease-out` | E1 `Site.css transition: all .3s ease-out` |
| `--ease-in-out` | `cubic-bezier(0.42, 0, 0.58, 1)` | Card hover, drawer | E1 `Site.css .4s ease-in-out` |
| `--duration-fast` | `150ms` | Control state changes | E1 `bootstrap.css .15s` |
| `--duration-base` | `300ms` | Default transition | E1 `Site.css all .3s` |
| `--duration-slow` | `500ms` | Large surface changes | E1 `Site.css all .5s` |
| `--duration-shell` | `600ms` | Off-canvas drawer | E1 `Site.css .6s ease-out` |

## Layering

| Token | Value | Usage | Evidence |
| --- | --- | --- | --- |
| `--z-sticky` | `500` | Sticky header and search | E1 `Site.css .mainHeader .siteSearch` |
| `--z-dropdown` | `1000` | Menus and popovers | E1 `bootstrap.css .dropdown-menu` |
| `--z-overlay` | `1030` | Tooltips and hover cards | E1 `bootstrap.css .tooltip` |
| `--z-sheet` | `1040` | Mobile drawer | E1 `Site.css .menuWrap` was 9999, above modals; corrected |
| `--z-modal` | `1050` | Dialogs | E1 `bootstrap.css .modal` |
| `--z-toast` | `1070` | Toasts | D |
| `--z-consent` | `9050` | Cookie banner | E1 `Footer.css .privacy-warning` |

## Breakpoints

Tailwind v4 defaults are kept so shadcn components behave as documented. The mapping shows where they land against the reference site's Bootstrap 3 breakpoints.

| Token | Value | Maps to | Evidence |
| --- | --- | --- | --- |
| `--breakpoint-sm` | `40rem` | Between Bootstrap xs and sm | E1 Tailwind default |
| `--breakpoint-md` | `48rem` | Bootstrap `@screen-sm` 768px, exact | E1 `bootstrap.css` |
| `--breakpoint-lg` | `64rem` | Bootstrap `@screen-md` 992px, shifted to 1024px | E1, 3.2% shift |
| `--breakpoint-xl` | `80rem` | Bootstrap `@screen-lg` 1200px, shifted to 1280px | E1, 6.7% shift |
| `--breakpoint-2xl` | `96rem` | Above the reference site's largest container | E1 Tailwind default |

## Component rules

- Buttons: eight variants, `min-height: 44px` for touch, one focus ring. The label sits on its surface at 4.5:1 or better; the hover column is the state that changes the pairing, so both are listed.

| Variant | Surface | Label | Light | Dark | Evidence |
| --- | --- | --- | --- | --- | --- |
| `default` | `--primary` | `--primary-foreground` | `10.08:1` | `11.52:1` | Maroon identity button |
| `secondary` | `--secondary` | `--secondary-foreground` | `14.23:1` | `10.21:1` | Pale neutral surface |
| `tertiary` | `--tertiary` on `--tertiary-border` | `--tertiary-foreground` | `10.08:1` | `11.17:1` | E1 `main.css .button-secondary` |
| `info` | `--info` | `--info-foreground` | `10.80:1` | `6.77:1` | Navy informational |
| `highlight` | `--highlight` | `--highlight-foreground` | `11.52:1` | `11.52:1` | Gold with ink label, hover `--highlight-strong` at `7.80:1` |
| `destructive` | `--destructive` | `--destructive-foreground` | `5.85:1` | `4.96:1` | Action that removes data |
| `outline` | `--background` on `--input` | `--foreground` | `15.52:1` | `13.63:1` | Neutral outline, hover `--muted` at `14.23:1` |
| `ghost` | transparent | `--foreground` | `15.52:1` | `13.63:1` | Inline and toolbar actions, hover `--muted` |

`scripts/verify_tokens.py` is the source of truth for every ratio above: it resolves the pairs from the sheet instead of trusting this table. Three consequences follow.

- Never white text on `--highlight-strong`: the pair is `1.99:1` and no size or weight rescues it.
- `size="lg"` is the default on mobile-first pages, but it is not what makes the button reachable: the 44 px floor holds for `sm` as well.
- A focused control never sits on a `--primary` surface. `--ring` is `1.64:1` against light `--primary` and `1.00:1` against dark `--primary`, so the ring is measured where it lands: the page surface, at 6.14:1 light and 11.17:1 dark, and off the border box because the offset is 2 px.
- Links carry three states: `--link` unvisited, `--link-visited` once visited, `--link-hover` on hover and focus. The reference site declares exactly one `:visited` rule in its whole CSS, scoped to the login footer, value `#005dc9`; the token generalises it to the whole site.
- Inputs: the boundary uses `--input`, not `--border`. `--border` is decorative and does not reach the 3:1 non-text contrast minimum, so a field drawn with it has no visible edge at that size. The field never fixes a height: 44px is a floor, so a long value grows the control instead of being clipped. `aria-invalid` moves the border to `--destructive` and leaves the focus ring alone, because an invalid field that loses its ring is the state a keyboard user needs most.

| State | Boundary | Surface | Measured |
| --- | --- | --- | --- |
| Rest | `--input` | `--background` | `3.53:1` light, `4.60:1` dark |
| Rest on `--muted` | `--input` | `--muted` | `3.23:1` light, `3.44:1` dark |
| Focus | `--ring` ring, offset 2px | `--background` | `6.14:1` light, `11.17:1` dark |
| Invalid | `--destructive` | `--background` | `5.85:1` light, `4.82:1` dark |
| Disabled | `--input` | `--muted` | text `5.08:1` light, `5.20:1` dark |
- Textareas: the multi-line field shares the single-line field's whole boundary layer — `--input` for the edge, `--ring` for focus, `--destructive` for the invalid border, `--muted` for the disabled pair — because a form where the two shapes draw different edges is a form with two contracts. The floor is three lines and it is derived, not chosen: `--text-base` at 1rem with `--leading-normal` at 1.4 is 22.4 px per line, so 67.2 px of text plus 16 px of vertical padding and 2 px of border is 85.2 px, and the control asks for 88 px. The resize axis is vertical only: pulling the edge sideways takes the field out of its column and the page cannot reflow around it.

| Rule | Declared | Measured |
| --- | --- | --- |
| Floor | `min-h-22` (88 px) | three lines of 22.4 px plus padding and border, 85.2 px |
| Resize | `resize-y`, no `resize-x`, no bare `resize` | vertical only |
| Internal scroll | no fixed height, no `overflow-hidden` | a long value scrolls inside the field |
| Boundary | same layer as `input` | `3.53:1` light, `4.60:1` dark on `--background` |

- Labels and the explicit association between a label and its control: the label names the control by `htmlFor` and the control by `id`, never by proximity. In `registry/ui/label.tsx` that is not a convention but a type: `htmlFor` is a required prop, so a label that names nothing does not compile. The required marker never rests on colour: a visible `*` hidden from assistive technology plus `sr-only` text, which is what a screen reader announces after the control's name. The row variant exists for a control that sits beside its text, and it keeps the explicit pair. No floating labels and no label animation.

| Marker channel | Visible | Announced | Why |
| --- | --- | --- | --- |
| Asterisk | `*` in `--destructive` | hidden with `aria-hidden` | A glyph alone is not a word |
| Alternate text | `sr-only` | "(obligatorio)" | The name the reader hears after the label |
| Control state | none | `aria-required` on the field | The control confirms the requirement |
- Selects are not native. The registry ships no `<select>`: the OS draws its list, so the popup cannot take `--popover`, the highlighted option cannot take `--accent` / `--accent-foreground`, and the keyboard contract depends on the platform instead of on the page. `registry/ui/select.tsx` wraps the Radix select, which keeps the listbox in the page and in the brand tokens, handles `aria-expanded`, typeahead and roving focus, and honours arrows, `Enter`, `Esc` and `Home`/`End` alike. `native-select` arrives in v0.2 for the case this one cannot serve: a form that must work with no JavaScript at all, where the OS list is the price of opening at all. The trigger is a field, so it carries the same boundary, ring, invalid border and 44 px floor as `input`, and opening changes its colour only — a trigger that resizes moves the form under the pointer. The popup is the one surface allowed to use `--border`: a panel edge groups, a field edge bounds.

| Surface | Pair | Measured light | Measured dark |
| --- | --- | --- | --- |
| Trigger boundary | `--input` on `--background` | `3.53:1` | `4.60:1` |
| Focus | `--ring` ring, offset 2px | `6.14:1` | `11.17:1` |
| Invalid trigger | `--destructive` | `5.85:1` | `4.82:1` |
| Popup | `--popover-foreground` on `--popover` | `15.52:1` | `9.78:1` |
| Active item | `--accent-foreground` on `--accent` | `9.25:1` | `8.37:1` |
| Disabled item | `--muted-foreground` on `--popover` | `5.54:1` | `4.98:1` |
- Checkboxes: the mark is smaller than the target and keeps three states. The Radix checkbox root is the 44 px target; the 18 px box sits inside it, so a thumb that misses the mark still hits the control, and enlarging the square never enlarges the target. The state belongs to Radix: `checked="indeterminate"` reaches the DOM as `aria-checked="mixed"`, which is announced as mixed and cannot be confused with checked, and the component writes no `aria-checked` of its own, because a second source of truth for one state eventually disagrees with the first. The mixed glyph is a dash, not a dimmed check mark: a mark that looks like the checked one reads as checked to anyone who never hears the announcement. The box is `--radius-sm` on the `--input` boundary, filled with `--primary` and a `--primary-foreground` glyph in both checked states, with the same single `--ring` focus ring as every field and the `--muted` / `--muted-foreground` pair when disabled — by specificity, never by opacity. The label is named by `htmlFor` and the control by `id`, with at least 8 px between box and text.

| Surface | Pair | Measured light | Measured dark |
| --- | --- | --- | --- |
| Box boundary | `--input` on `--background` | `3.53:1` | `4.60:1` |
| Focus | `--ring` ring, offset 2px | `6.14:1` | `11.17:1` |
| Checked fill | `--primary-foreground` on `--primary` | `10.08:1` | `11.52:1` |
| Indeterminate fill | `--primary-foreground` on `--primary` | `10.08:1` | `11.52:1` |
| Disabled box | `--muted-foreground` on `--muted` | `5.08:1` | `5.20:1` |

- Switch: the state reaches the ear, the eye, and the track. Radix `Switch` renders a `role="switch"` button whose `aria-checked` is announced as on or off, and the component writes no `aria-checked` of its own, for the same reason as the checkbox: one state, one source. The root is the 44 px target and the 40 × 24 px track sits inside it, so the pill never becomes the thumb-sized hit area. The off track is `--brand-surface-500` and the on track is `--primary`; the thumb travels 16 px and changes fill, `--brand-ink-900` off and `--primary-foreground` on, so position carries the state even when colour does not. Ink is the one primitive that stays dark in both themes, which is what keeps the off thumb above 3:1 on the light grey track in light and dark. Focus is one `--ring` ring and disabled is the `--muted` / `--muted-foreground` pair, never opacity. **Switch is not checkbox**: a switch applies its change the moment it moves and the result is visible at once, so it is never used for an action with consequences that need a visible confirmation; a checkbox is a form choice that waits for submit, so a switch never replaces it in a submit form.

| Surface | Pair | Measured light | Measured dark |
| --- | --- | --- | --- |
| On thumb | `--primary-foreground` on `--primary` | `10.08:1` | `11.52:1` |
| Off thumb | `--brand-ink-900` on `--brand-surface-500` | `11.76:1` | `11.76:1` |
| Focus | `--ring` ring, offset 2px | `6.14:1` | `11.17:1` |
| Disabled thumb | `--muted-foreground` on `--muted` | `5.08:1` | `5.20:1` |
- Alert: a persistent message inside the page, never a toast. It cannot be dismissed or timed out in v0.1, so nothing that matters is shown only briefly, and `sonner` is not used for it. There are four variants and no more, one per severity, each with its own token pair: `info` is `--info-surface-foreground` on `--info-surface`, `success` is `--success-surface-foreground` on `--success-surface`, `warning` keeps `#fffaba` with `#5e6b74` (`--warning-foreground` on `--warning`, 5.13:1) and `destructive` is the only outline: `--destructive` as border and as text on the page surface `--background`. `success` is derived, not raw: the Bootstrap green is too light to carry text, so the surface stays `#dff0d8` and the ink is `--success-surface-foreground`, `#2d5c30`, which reaches 6.55:1. Severity picks the live region: `destructive` mounts as `role="alert"` and the other three as `role="status"`, derived from the variant so a caller cannot announce a destructive message politely. The icon is optional from `lucide-react`, and when it is passed the type requires `iconLabel`, rendered as the accessible name of a `role="img"` wrapper, so the glyph never carries the severity alone.

| Variant | Surface token | Ink token | Role |
| --- | --- | --- | --- |
| `info` | `--info-surface` | `--info-surface-foreground` | `status` |
| `success` | `--success-surface` | `--success-surface-foreground` (derived from `#5cb85c` to `#2d5c30` for contrast) | `status` |
| `warning` | `--warning` (`#fffaba`) | `--warning-foreground` (`#5e6b74`) | `status` |
| `destructive` | `--background`, with `--destructive` as border | `--destructive` | `alert` |

| Pair | Measured light | Measured dark |
| --- | --- | --- |
| Alert info text | `4.53:1` | `9.35:1` |
| Alert success text | `6.55:1` | `9.78:1` |
| Alert warning text | `5.13:1` | `9.38:1` |
| Alert destructive text | `5.85:1` | `4.75:1` |
- Radio groups: un grupo de radios, un nombre. Un grupo sin nombre es un montón de círculos: el tipo exige `aria-label` o `aria-labelledby` y el ejemplo del artboard que no lo tenga no se publica. Radix `RadioGroup` es la raíz con `role="radiogroup"` y es dueño del recorrido: las flechas mueven la selección y el foco juntos, y `Tab` entra y sale del grupo en una sola parada, porque sólo la opción marcada (o la primera si no hay ninguna) lleva `tabindex="0"`. Ningún `onKeyDown` propio compite con esa lógica. Cada ítem es el área táctil de 44 px y el círculo de 18 px va adentro, en `--input` sobre `--background`, con `--primary` en el borde y en el punto cuando está elegido y el par `--muted` / `--muted-foreground` cuando está deshabilitado, nunca por opacidad. Un grupo de radios no se convierte en un grupo de checkboxes ni en tarjetas seleccionables en v0.1.
- Card: a bordered surface that lifts on hover. At rest the card carries no shadow at all: the edge is `--border` and the surface is `--background`, so a grid of cards reads as boxes instead of a stack of shadows. `--shadow-card` arrives on hover together with a 2 px rise, `translateY(-2px)`, over `--duration-base` and `--ease-in-out`; the transform moves what is painted and leaves layout alone, so no neighbour is pushed and no line of text is re-wrapped. The reference site's hard shadow at rest and `scale(1.03)` on hover are both left out: the deviation is declared in the fidelity plan, `docs/design-system-brief.md` section 7. `data-variant="navy"` paints the navy panel of the reference site: `--info` as the surface and `--info-foreground` as the text, the same pair as the `info` button, and its description keeps that pair instead of dropping to `--muted-foreground`, which would fall to `1.95:1` on navy.

| Variant | Surface | Ink | Light | Dark |
| --- | --- | --- | --- | --- |
| `default` | `--background` on `--border` | `--foreground` (description `--muted-foreground`) | `15.52:1` | `13.63:1` |
| `navy` | `--info` | `--info-foreground` | `10.80:1` | `6.77:1` |
- Badge: a compact label attached to content, not a control. It carries no height of its own, no click handler and no dismiss action; its root is a span. The compact size takes `--text-caption` and the shape takes `--radius-sm`, the radius the sheet reserves for chips and badges. `default` is the brand maroon chip, `highlight` is the attention chip, `outline` draws `--border` with `--foreground` on the surface behind it, and `label` is the uppercase label style. White on `--highlight-strong` is forbidden: it never reaches `4.5:1`.

| Variant | Surface | Ink | Light | Dark |
| --- | --- | --- | --- | --- |
| `default` | `--brand-maroon-500` | `--brand-surface-0` | `10.08:1` | `10.08:1` |
| `highlight` | `--highlight` | `--highlight-foreground` | `11.52:1` | `11.52:1` |
| `outline` | sin relleno on `--border` | `--foreground` | `15.52:1` | `13.63:1` |
- Separator: a decorative border is not a control border. A separator is a 1 px rule in `--border`, horizontal or vertical, wrapping the Radix primitive. It is decorative by default: Radix writes `role="none"` and the rule never reaches the accessibility tree. `decorative={false}` is the semantic variant: Radix writes `role="separator"` with `aria-orientation`, so a rule that divides two real sections is announced with the side it runs along. The component declares neither role nor orientation itself. Neither `registry/ui/separator.tsx` nor the `.separator` rule uses `--input`: `--border` groups content and `--input` bounds a control, and a separator is never the edge of a control. The inverse error — `--border` as a control boundary — is already settled in `input`. `--border` stays below the 3:1 non-text minimum on purpose; `scripts/verify_tokens.py` keeps that exception as a documented exception and fails if `--border` ever reaches 3:1, because the rule that a control boundary uses `--input` would then be stale.
- Breadcrumb: an ordered list of the route to the current page, with the item list supplied by the caller. The root is a `nav`, the list is an `ol`, earlier levels are links, and the last item is a `span` that is not a link and carries `aria-current="page"`: the current page has nowhere to go and is announced as where you are. Links use the three link states of the sheet: `--link` unvisited, `--link-visited` once visited, `--link-hover` on hover and focus; the visited colour is the same pair the token verifier measures on the page background and on the muted surface. The separator is an icon from `lucide-react` inside a decorative item (`role="presentation"`, `aria-hidden="true"`), so it is not announced. A collapsed trail replaces the middle levels with a visual ellipsis and opens nothing: there is no hidden-crumb menu in v0.1. `--link-visited` is a declared generalisation of the reference site's only `:visited` rule, which was scoped to the login footer.
- SiteHeader: the club's own header, a `--brand-maroon-600` top bar over the gradient from `--brand-maroon-400` to `--brand-maroon-700`, inside `--container-nav` and sticky with `--z-sticky`. Navigation opens on click, `Enter`, `Space` and the arrow keys, never on hover: a menu that appears under the pointer covers the link the reader was aiming at and gives keyboard users a different path. The search is an `Input` with a `Button`, visible from `md`. The mobile disclosure is the block's own, not a Sheet: it carries `aria-expanded`, keeps focus inside while open, closes on `Esc` and returns focus to the button that opened it. The header declares `--site-header-height` and the page pads scrolling with it so the sticky header never covers the focused element; on the brand gradient the focus ring is `--brand-surface-0` over `--brand-maroon-700`, because `--ring` falls below 3:1 there.
- HeroBanner: un solo slide, sin carrusel: `carousel` llega en v0.6 y el hero animado se decide en el backlog del sitio. Con imagen, el bloque pinta la foto y la cubre con `--brand-scrim` (`rgb(0 0 0 / 0.5)`), de modo que el titular `--text-7xl` con `--leading-tight` y el párrafo en `--text-lg` se leen en `--brand-surface-0`. El peor caso del placeholder de tokens es su parada más clara, `--brand-navy-600`: el blanco compuesto con el scrim queda en 13.80:1, y una foto real tiene que ser tan oscura como esa parada o más. Sin imagen, el hero es una superficie `--primary` con `--primary-foreground`, a 10.08:1 en claro y 11.52:1 en oscuro. El CTA es un `Button` `tertiary` en píldora (`--radius-pill`), de 44 px y con `whitespace-nowrap`, para que nunca se parta en dos líneas a `--text-lg`. El bloque no trae binarios de imagen ni recursos externos: la fuente la pasa quien lo usa.
- StatBlock: cifra en `--text-7xl` con `--font-display` y etiqueta en `--text-sm` con `--tracking-wide`, separadas por un filete superior en `--primary`. Las dos variantes del sitio de referencia se conservan: `stat-block-l` alinea la celda a la izquierda y `stat-block-r` a la derecha. La grilla va de una columna a `md:grid-cols-2` y `lg:grid-cols-3`; la celda lleva `min-w-0` y la etiqueta `break-words`, así `+12.000` no desborda en `md`. Sin animación de conteo ni formateo: el valor es texto, y el fondo navy completo es trabajo de `Card data-variant="navy"`.
- Callout: contenido de página, no un mensaje efímero: no lleva `role="alert"`, no se descarta y no se anuncia como región viva, a diferencia de `Alert`. Tiene una superficie clara, título, cuerpo y un CTA opcional (`Button` `tertiary`), y cuatro variantes que repiten la pareja de tokens de su `Alert` equivalente: `info` usa `--info-surface-foreground` sobre `--info-surface` con filete `--info`; `success` usa `--success-surface-foreground` sobre `--success-surface` con filete `--success-surface-foreground`; `warning` usa `--warning-foreground` sobre `--warning` con filete `--warning-foreground`; `highlight` usa `--highlight-foreground` sobre `--highlight` con filete `--highlight-strong` (nunca blanco sobre `--highlight-strong`). El filete izquierdo es de 4 px (`border-l-4`) y no reemplaza al borde de 1 px de la superficie.
- Focus: one ring, solid, 3px, offset 2px, `--ring`. This is the reference site's own live rule; the `4px dashed black` line above it in the same block is overridden by the next declaration.
- Uppercase is a label style with `--tracking-caps`, never body text, and only on short labels: a badge with `label` is one, a sentence is not. The reference site uppercases page titles, table heads, hero headlines and eyebrows.
- Editorial serif is reserved for long-form article bodies. UI never uses it.
