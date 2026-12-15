# Spotify design system - usage specification

> Independently observed from publicly accessible pages by Everyone's Design. 
> Not affiliated with, endorsed by, or reviewed by Spotify. Confirm every value against 
> the official brand guidelines before shipping to production.

- Pack: `Spotify` free sample pack
- Generated: 2026-12-15
- Source: Spotify design tokens extracted from Spotify. https://spotify.com
- Token counts: 11 colors, 6 type styles, 5 components, 7 radius steps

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
| `spotify-green` | `#1ed760` | observed |
| `near-black` | `#121212` | observed |
| `dark-surface` | `#181818` | observed |
| `mid-dark` | `#1f1f1f` | observed |
| `white` | `#ffffff` | observed |
| `silver` | `#b3b3b3` | observed |
| `negative-red` | `#f3727f` | observed |
| `warning-orange` | `#ffa42b` | observed |
| `announcement-blue` | `#539df5` | observed |
| `border-gray` | `#4d4d4d` | observed |
| `light-border` | `#7c7c7c` | observed |

- Do not derive new brand colours from these values. If you need a tint or shade, 
  generate it in your build step and keep the documented values untouched.

## Typography

| Style | Family | Size | Weight | Line height | Letter spacing |
|---|---|---|---|---|---|
| `section-title` | 'SpotifyMixUITitle,Helvetica,Arial' | 24px | 700 | 1.3 | normal |
| `feature-heading` | 'SpotifyMixUI,Helvetica,Arial' | 18px | 600 | 1.30 | normal |
| `body` | 'SpotifyMixUI,Helvetica,Arial' | 16px | 400 | 1.4 | normal |
| `button-uppercase` | 'SpotifyMixUI,Helvetica,Arial' | 14px | 600 | 1.00 | 1.4px |
| `nav-link` | 'SpotifyMixUI,Helvetica,Arial' | 14px | 700 | 1.2 | normal |
| `caption` | 'SpotifyMixUI,Helvetica,Arial' | 14px | 400 | 1.5 | normal |

- Type stacks are recorded exactly as observed. Some families are proprietary 
  (for example SF Pro, sohne). You need a licence for those; the free fallbacks in 
  the stack are what a visitor without the licensed font will see.

## Radius

| Token | Value |
|---|---|
| `2-2px` | 2.0 |
| `4-4px` | 4.0 |
| `6-6px` | 6.0 |
| `8-8px` | 8.0 |
| `100-100px` | 100.0 |
| `500-500px` | 500.0 |
| `pill-9999px` | 9999.0 |

## Components

5 component styles were observed. Each one is emitted as a standalone class in 
`components.css` so you can adopt one at a time instead of taking the whole library.

## Accessibility notes

Contrast was computed from the observed foreground/background pairs of each component. 
| Component | Background | Foreground | Ratio | WCAG AA (4.5:1) |
|---|---|---|---|---|
| `button-light-pill` | `#eeeeee` | `#181818` | 15.30:1 | AAA |
| `button-dark-pill` | `#1f1f1f` | `#ffffff` | 16.48:1 | AAA |
| `button-circular-play` | `#1f1f1f` | `#ffffff` | 16.48:1 | AAA |
| `search-input` | `#1f1f1f` | `#ffffff` | 16.48:1 | AAA |
| `button-outlined-pill` | `transparent` | `#ffffff` | 21.00:1 | AAA |

All observed component pairs meet WCAG AA (4.5:1) for normal text.

## Do / Don't

**Do**

- Import `tokens.json` into your design-token pipeline and treat it as read-only input.
- Keep the documented token names. They are stable and are what the JSON/CSS/Tailwind
  outputs are keyed on, so renaming breaks every downstream consumer.
- Pair the observed foreground and background tokens as documented in `components.css`.
- Re-check this pack when Spotify ships a redesign; observed values drift.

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
