# Apple design system - usage specification

> Independently observed from publicly accessible pages by Everyone's Design. 
> Not affiliated with, endorsed by, or reviewed by Apple. Confirm every value against 
> the official brand guidelines before shipping to production.

- Pack: `Apple` free sample pack
- Generated: 2026-12-15
- Source: Apple design tokens extracted from Apple. https://apple.com
- Token counts: 21 colors, 16 type styles, 24 components, 7 radius steps

## Contents

| File | What it is | How to use it |
|---|---|---|
| `tokens.json` | Design Tokens Format Module 2025.10 | Style Dictionary, Tokens Studio, any DTCG-aware tool |
| `figma-variables.json` | Tokens Studio format | Import into Figma with the Tokens Studio plugin |
| `figma-variable-collections.json` | Figma local variables payload | `POST /v1/files/:key/variables/local` |
| `tailwind-preset.js` | Tailwind CSS preset | `presets: [preset]` in `tailwind.config.js` |
| `theme.ts` | Typed React/TS theme | `import theme from "./theme"` |
| `tokens.css` | CSS custom properties | `@import "./tokens.css"` |
| `components.css` | Observed component styles | Import and use `.ed-<component>` classes |
| `style-dictionary.config.json` | Build pipeline | `npx style-dictionary build` |

## Color

| Token | Value | Role |
|---|---|---|
| `primary` | `#0066cc` | observed |
| `primary-focus` | `#0071e3` | observed |
| `primary-on-dark` | `#2997ff` | observed |
| `ink` | `#1d1d1f` | observed |
| `body` | `#1d1d1f` | observed |
| `body-on-dark` | `#ffffff` | observed |
| `body-muted` | `#cccccc` | observed |
| `ink-muted-80` | `#333333` | observed |
| `ink-muted-48` | `#7a7a7a` | observed |
| `divider-soft` | `#f0f0f0` | observed |
| `hairline` | `#e0e0e0` | observed |
| `canvas` | `#ffffff` | observed |
| `canvas-parchment` | `#f5f5f7` | observed |
| `surface-pearl` | `#fafafc` | observed |
| `surface-tile-1` | `#272729` | observed |
| `surface-tile-2` | `#2a2a2c` | observed |
| `surface-tile-3` | `#252527` | observed |
| `surface-black` | `#000000` | observed |
| `surface-chip-translucent` | `#d2d2d7` | observed |
| `on-primary` | `#ffffff` | observed |
| `on-dark` | `#ffffff` | observed |

- **Primary action color**: `#0066cc`.
- **Text on primary**: `#ffffff`.
- Do not derive new brand colours from these values. If you need a tint or shade, 
  generate it in your build step and keep the documented values untouched.

## Typography

| Style | Family | Size | Weight | Line height | Letter spacing |
|---|---|---|---|---|---|
| `hero-display` | SF Pro Display, system-ui, -apple-system, sans-serif | 56px | 600 | 1.07 | -0.28px |
| `display-lg` | SF Pro Display, system-ui, -apple-system, sans-serif | 40px | 600 | 1.1 | 0 |
| `display-md` | SF Pro Text, system-ui, -apple-system, sans-serif | 34px | 600 | 1.47 | -0.374px |
| `lead` | SF Pro Display, system-ui, -apple-system, sans-serif | 28px | 400 | 1.14 | 0.196px |
| `lead-airy` | SF Pro Text, system-ui, -apple-system, sans-serif | 24px | 300 | 1.5 | 0 |
| `tagline` | SF Pro Display, system-ui, -apple-system, sans-serif | 21px | 600 | 1.19 | 0.231px |
| `body-strong` | SF Pro Text, system-ui, -apple-system, sans-serif | 17px | 600 | 1.24 | -0.374px |
| `body` | SF Pro Text, system-ui, -apple-system, sans-serif | 17px | 400 | 1.47 | -0.374px |
| `dense-link` | SF Pro Text, system-ui, -apple-system, sans-serif | 17px | 400 | 2.41 | 0 |
| `caption` | SF Pro Text, system-ui, -apple-system, sans-serif | 14px | 400 | 1.43 | -0.224px |
| `caption-strong` | SF Pro Text, system-ui, -apple-system, sans-serif | 14px | 600 | 1.29 | -0.224px |
| `button-large` | SF Pro Text, system-ui, -apple-system, sans-serif | 18px | 300 | 1.0 | 0 |
| `button-utility` | SF Pro Text, system-ui, -apple-system, sans-serif | 14px | 400 | 1.29 | -0.224px |
| `fine-print` | SF Pro Text, system-ui, -apple-system, sans-serif | 12px | 400 | 1.0 | -0.12px |
| `micro-legal` | SF Pro Text, system-ui, -apple-system, sans-serif | 10px | 400 | 1.3 | -0.08px |
| `nav-link` | SF Pro Text, system-ui, -apple-system, sans-serif | 12px | 400 | 1.0 | -0.12px |

- Type stacks are recorded exactly as observed. Some families are proprietary 
  (for example SF Pro, sohne). You need a licence for those; the free fallbacks in 
  the stack are what a visitor without the licensed font will see.

## Radius

| Token | Value |
|---|---|
| `none-0px` | 0.0 |
| `xs-5px` | 5.0 |
| `sm-8px` | 8.0 |
| `md-11px` | 11.0 |
| `lg-18px` | 18.0 |
| `pill-9999px` | 9999.0 |
| `full-9999px` | 9999.0 |

## Components

24 component styles were observed. Each one is emitted as a standalone class in 
`components.css` so you can adopt one at a time instead of taking the whole library.

## Accessibility notes

Contrast was computed from the observed foreground/background pairs of each component. 
| Component | Background | Foreground | Ratio | WCAG AA (4.5:1) |
|---|---|---|---|---|
| `button-primary` | `#0066cc` | `#ffffff` | 5.57:1 | AA |
| `button-primary-focus` | `#0066cc` | `#ffffff` | 5.57:1 | AA |
| `button-primary-active` | `#0066cc` | `#ffffff` | 5.57:1 | AA |
| `button-store-hero` | `#0066cc` | `#ffffff` | 5.57:1 | AA |
| `button-icon-circular` | `#d2d2d7` | `#000000` | 13.94:1 | AAA |
| `product-tile-dark-2` | `#2a2a2c` | `#ffffff` | 14.32:1 | AAA |
| `product-tile-dark` | `#272729` | `#ffffff` | 14.91:1 | AAA |
| `environment-quote-card` | `#272729` | `#ffffff` | 14.91:1 | AAA |
| `product-tile-dark-3` | `#252527` | `#ffffff` | 15.30:1 | AAA |
| `button-dark-utility` | `#1d1d1f` | `#ffffff` | 16.83:1 | AAA |
| `text-link` | `transparent` | `#f5f5f7` | 19.29:1 | AAA |
| `text-link-on-dark` | `transparent` | `#f5f5f7` | 19.29:1 | AAA |
| `sub-nav-frosted` | `#f5f5f7` | `#000000` | 19.29:1 | AAA |
| `product-tile-parchment` | `#f5f5f7` | `#000000` | 19.29:1 | AAA |
| `floating-sticky-bar` | `#f5f5f7` | `#000000` | 19.29:1 | AAA |
| `footer` | `#f5f5f7` | `#000000` | 19.29:1 | AAA |
| `button-pearl-capsule` | `#fafafc` | `#000000` | 20.14:1 | AAA |
| `button-secondary-pill` | `#ffffff` | `#000000` | 21.00:1 | AAA |
| `global-nav` | `#000000` | `#ffffff` | 21.00:1 | AAA |
| `product-tile-light` | `#ffffff` | `#000000` | 21.00:1 | AAA |
| `store-utility-card` | `#ffffff` | `#000000` | 21.00:1 | AAA |
| `configurator-option-chip` | `#ffffff` | `#000000` | 21.00:1 | AAA |
| `configurator-option-chip-selected` | `#ffffff` | `#000000` | 21.00:1 | AAA |
| `search-input` | `#ffffff` | `#000000` | 21.00:1 | AAA |

All observed component pairs meet WCAG AA (4.5:1) for normal text.

## Do / Don't

**Do**

- Import `tokens.json` into your design-token pipeline and treat it as read-only input.
- Keep the documented token names. They are stable and are what the JSON/CSS/Tailwind
  outputs are keyed on, so renaming breaks every downstream consumer.
- Pair the observed foreground and background tokens as documented in `components.css`.
- Re-check this pack when Apple ships a redesign; observed values drift.

**Don't**

- Do not ship a licensed font you do not have a licence for. The observed stack lists 
  the proprietary family first and a system fallback after it.
- Do not present these values as official brand guidelines. They are observations.
- Do not redistribute the font files themselves. Only the reference stack is included.
- Do not assume a component is complete. Only the properties visible in the source 
  were captured, so padding, motion and copy are intentionally absent.

## Licence

The pack files are released under the MIT licence together with the rest of the 
Everyone's Design data set. The observed brand values themselves are facts about 
publicly visible design and remain the property of their respective owners. No 
endorsement is implied.
