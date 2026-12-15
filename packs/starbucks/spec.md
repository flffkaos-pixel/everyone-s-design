# Starbucks design system - usage specification

> Independently observed from publicly accessible pages by Everyone's Design. 
> Not affiliated with, endorsed by, or reviewed by Starbucks. Confirm every value against 
> the official brand guidelines before shipping to production.

- Pack: `Starbucks` free sample pack
- Generated: 2026-12-15
- Source: Starbucks design tokens extracted from Starbucks. https://starbucks.com
- Token counts: 11 colors, 7 type styles, 5 components, 3 radius steps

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
| `starbucks-green` | `#006241` | observed |
| `green-accent` | `#00754A` | observed |
| `house-green` | `#1E3932` | observed |
| `green-uplift` | `#2b5148` | observed |
| `green-light` | `#d4e9e2` | observed |
| `gold` | `#cba258` | observed |
| `white` | `#ffffff` | observed |
| `neutral-warm` | `#f2f0eb` | observed |
| `ceramic` | `#edebe9` | observed |
| `black` | `#000000` | observed |
| `red` | `#c82014` | observed |

- Do not derive new brand colours from these values. If you need a tint or shade, 
  generate it in your build step and keep the documented values untouched.

## Typography

| Style | Family | Size | Weight | Line height | Letter spacing |
|---|---|---|---|---|---|
| `display-10` | 'SoDoSans,Helvetica Neue,Arial' | 80px | 400 | 1.2 | -0.16px |
| `jumbo-9` | 'SoDoSans,Helvetica Neue,Arial' | 58px | 400 | 1.2 | -0.16px |
| `hero-large-8` | 'SoDoSans,Helvetica Neue,Arial' | 45px | 400 | 1.2 | -0.16px |
| `h1` | 'SoDoSans,Helvetica Neue,Arial' | 24px | 600 | 1.5 | -0.16px |
| `body-large` | 'SoDoSans,Helvetica Neue,Arial' | 19px | 400 | 1.75 | -0.16px |
| `body` | 'SoDoSans,Helvetica Neue,Arial' | 16px | 400 | 1.5 | -0.01em |
| `small` | 'SoDoSans,Helvetica Neue,Arial' | 14px | 400 | 1.5 | -0.01em |

- Type stacks are recorded exactly as observed. Some families are proprietary 
  (for example SF Pro, sohne). You need a licence for those; the free fallbacks in 
  the stack are what a visitor without the licensed font will see.

## Radius

| Token | Value |
|---|---|
| `12-12px` | 12.0 |
| `50-50px` | 50.0 |
| `pill-9999px` | 9999.0 |

## Components

5 component styles were observed. Each one is emitted as a standalone class in 
`components.css` so you can adopt one at a time instead of taking the whole library.

## Accessibility notes

Contrast was computed from the observed foreground/background pairs of each component. 
| Component | Background | Foreground | Ratio | WCAG AA (4.5:1) |
|---|---|---|---|---|
| `button-primary-filled` | `#00754A` | `#ffffff` | 5.76:1 | AA |
| `button-frap` | `#00754A` | `#ffffff` | 5.76:1 | AA |
| `button-primary-outlined` | `transparent` | `#f5f5f7` | 19.29:1 | AAA |
| `button-dark-outlined` | `transparent` | `#f5f5f7` | 19.29:1 | AAA |
| `button-black-filled` | `#000000` | `#ffffff` | 21.00:1 | AAA |

All observed component pairs meet WCAG AA (4.5:1) for normal text.

## Do / Don't

**Do**

- Import `tokens.json` into your design-token pipeline and treat it as read-only input.
- Keep the documented token names. They are stable and are what the JSON/CSS/Tailwind
  outputs are keyed on, so renaming breaks every downstream consumer.
- Pair the observed foreground and background tokens as documented in `components.css`.
- Re-check this pack when Starbucks ships a redesign; observed values drift.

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
