# Stripe design system - usage specification

> Independently observed from publicly accessible pages by Everyone's Design. 
> Not affiliated with, endorsed by, or reviewed by Stripe. Confirm every value against 
> the official brand guidelines before shipping to production.

- Pack: `Stripe` free sample pack
- Generated: 2026-12-15
- Source: Stripe design tokens extracted from Stripe. https://stripe.com
- Token counts: 20 colors, 15 type styles, 15 components, 6 radius steps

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
| `primary` | `#533afd` | observed |
| `primary-deep` | `#4434d4` | observed |
| `primary-press` | `#2e2b8c` | observed |
| `primary-soft` | `#665efd` | observed |
| `primary-bg-subdued-hover` | `#b9b9f9` | observed |
| `brand-dark-900` | `#1c1e54` | observed |
| `ink` | `#0d253d` | observed |
| `ink-secondary` | `#273951` | observed |
| `ink-mute` | `#64748d` | observed |
| `ink-mute-2` | `#61718a` | observed |
| `on-primary` | `#ffffff` | observed |
| `canvas` | `#ffffff` | observed |
| `canvas-soft` | `#f6f9fc` | observed |
| `canvas-cream` | `#f5e9d4` | observed |
| `hairline` | `#e3e8ee` | observed |
| `hairline-input` | `#a8c3de` | observed |
| `ruby` | `#ea2261` | observed |
| `magenta` | `#f96bee` | observed |
| `lemon` | `#9b6829` | observed |
| `shadow-blue` | `#003770` | observed |

- **Primary action color**: `#533afd`.
- **Text on primary**: `#ffffff`.
- Do not derive new brand colours from these values. If you need a tint or shade, 
  generate it in your build step and keep the documented values untouched.

## Typography

| Style | Family | Size | Weight | Line height | Letter spacing |
|---|---|---|---|---|---|
| `display-xxl` | sohne-var, 'SF Pro Display', system-ui, -apple-system, sans-serif | 56px | 300 | 1.03 | -1.4px |
| `display-xl` | sohne-var, 'SF Pro Display', system-ui, -apple-system, sans-serif | 48px | 300 | 1.15 | -0.96px |
| `display-lg` | sohne-var, 'SF Pro Display', system-ui, -apple-system, sans-serif | 32px | 300 | 1.1 | -0.64px |
| `display-md` | sohne-var, 'SF Pro Display', system-ui, -apple-system, sans-serif | 26px | 300 | 1.12 | -0.26px |
| `heading-lg` | sohne-var, 'SF Pro Display', system-ui, -apple-system, sans-serif | 22px | 300 | 1.1 | -0.22px |
| `heading-md` | sohne-var, 'SF Pro Display', system-ui, -apple-system, sans-serif | 20px | 300 | 1.4 | -0.2px |
| `heading-sm` | sohne-var, 'SF Pro Display', system-ui, -apple-system, sans-serif | 18px | 300 | 1.4 | 0 |
| `body-lg` | sohne-var, 'SF Pro Display', system-ui, -apple-system, sans-serif | 16px | 300 | 1.4 | 0 |
| `body-md` | sohne-var, 'SF Pro Display', system-ui, -apple-system, sans-serif | 15px | 300 | 1.4 | 0 |
| `body-tabular` | sohne-var, 'SF Pro Display', system-ui, -apple-system, sans-serif | 14px | 300 | 1.4 | -0.42px |
| `button-md` | sohne-var, 'SF Pro Display', system-ui, -apple-system, sans-serif | 16px | 400 | 1.0 | 0 |
| `button-sm` | sohne-var, 'SF Pro Display', system-ui, -apple-system, sans-serif | 14px | 400 | 1.0 | 0 |
| `caption` | sohne-var, 'SF Pro Display', system-ui, -apple-system, sans-serif | 13px | 400 | 1.4 | -0.39px |
| `micro` | sohne-var, 'SF Pro Display', system-ui, -apple-system, sans-serif | 11px | 300 | 1.4 | 0 |
| `micro-cap` | sohne-var, 'SF Pro Display', system-ui, -apple-system, sans-serif | 10px | 400 | 1.15 | 0.1px |

- Type stacks are recorded exactly as observed. Some families are proprietary 
  (for example SF Pro, sohne). You need a licence for those; the free fallbacks in 
  the stack are what a visitor without the licensed font will see.

## Radius

| Token | Value |
|---|---|
| `xs-4px` | 4.0 |
| `sm-6px` | 6.0 |
| `md-8px` | 8.0 |
| `lg-12px` | 12.0 |
| `xl-16px` | 16.0 |
| `pill-9999px` | 9999.0 |

## Components

15 component styles were observed. Each one is emitted as a standalone class in 
`components.css` so you can adopt one at a time instead of taking the whole library.

## Accessibility notes

Contrast was computed from the observed foreground/background pairs of each component. 
| Component | Background | Foreground | Ratio | WCAG AA (4.5:1) |
|---|---|---|---|---|
| `button-primary-pill` | `#533afd` | `#ffffff` | 6.19:1 | AA |
| `pill-tag-soft` | `#b9b9f9` | `#000000` | 11.37:1 | AAA |
| `button-primary-pill-pressed` | `#2e2b8c` | `#ffffff` | 11.41:1 | AAA |
| `button-on-dark` | `#1c1e54` | `#ffffff` | 15.41:1 | AAA |
| `card-pricing-featured` | `#1c1e54` | `#ffffff` | 15.41:1 | AAA |
| `card-cream-band` | `#f5e9d4` | `#000000` | 17.49:1 | AAA |
| `button-secondary` | `#ffffff` | `#000000` | 21.00:1 | AAA |
| `text-input` | `#ffffff` | `#000000` | 21.00:1 | AAA |
| `text-input-focused` | `#ffffff` | `#000000` | 21.00:1 | AAA |
| `card-feature-light` | `#ffffff` | `#000000` | 21.00:1 | AAA |
| `card-pricing` | `#ffffff` | `#000000` | 21.00:1 | AAA |
| `card-dashboard-mockup` | `#ffffff` | `#000000` | 21.00:1 | AAA |
| `nav-bar-on-mesh` | `#ffffff` | `#000000` | 21.00:1 | AAA |
| `link-on-light` | `#ffffff` | `#000000` | 21.00:1 | AAA |
| `footer-light` | `#ffffff` | `#000000` | 21.00:1 | AAA |

All observed component pairs meet WCAG AA (4.5:1) for normal text.

## Do / Don't

**Do**

- Import `tokens.json` into your design-token pipeline and treat it as read-only input.
- Keep the documented token names. They are stable and are what the JSON/CSS/Tailwind
  outputs are keyed on, so renaming breaks every downstream consumer.
- Pair the observed foreground and background tokens as documented in `components.css`.
- Re-check this pack when Stripe ships a redesign; observed values drift.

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
