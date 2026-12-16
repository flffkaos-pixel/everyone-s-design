# Everyone's Design

A free, searchable reference archive of **76 public brand design systems**, with documented
color, typography, component, and radius tokens plus free CSS and JSON downloads.

**Live site:** https://everyonesdesign.pages.dev

[![Everyone's Design](https://everyonesdesign.pages.dev/badge.svg)](https://everyonesdesign.pages.dev/)

| | |
|---|---|
| Brands | 76 |
| Color tokens | 1,604 |
| Type styles | 988 |
| Component styles | 1,701 |
| Radius values | 479 |
| Languages | English, Korean (`/ko/`), Japanese (`/ja/`) |

## What is inside

- `/companies/<brand>` — one page per brand system with palettes, type scales, component
  styles, radius scales, source links, and capture information.
- `/tokens/<brand>.json` and `/tokens/<brand>.css` — free downloads, no sign-up required.
- `/tokens/index.json` — a machine-readable manifest of the whole library.
- `/tokens/` — the full token library.
- `/packs/` — free downloadable packs (Apple, Stripe, Spotify, Starbucks) with 10 files each:
  DTCG 2025.10 tokens, Figma variables (Tokens Studio + Figma API payload), a Tailwind
  preset, a typed React theme, CSS custom properties, component CSS, a Style Dictionary
  config and a written spec with computed contrast results.
- `/registry/` — the same four brands as installable shadcn/ui themes.
- `/api/` — the whole dataset as a key-free HTTP API, with an OpenAPI 3.1 description at
  `/api/openapi.json` (JSON, CSS, registry and ZIP endpoints; no account, no rate limit).
- `/compare/` — put any two brand systems side by side and compute the diff.
- `/research/` — analysis reports written from the published token data, so the figures
  and the data cannot drift apart.
- `/category/<category>/` — browse by category (AI, DevTools, DevOps, SaaS, Design, Fintech,
  E-commerce, Media, Automotive).
- `/pro/` — the complete set of 76 brand systems in the same formats, plus the full component
  inventory, an accessibility contrast report and a commercial licence.
- `/pro/preview/` — a real sample of a Pro pack: the computed WCAG contrast report, the Figma
  variables payload, the Tailwind preset and the component CSS, generated from the token data.
- `/advertise/` — sponsorship and placement details.
- `/llms.txt` and `/llms-full.txt` — machine-readable index and full data dump.

## Releases

The free packs are also published as a GitHub release, with the archive attached:

https://github.com/flffkaos-pixel/everyone-s-design/releases/tag/v1.0.0

## Distribution

Every published file is reachable three ways, none of which need an account:

| | |
|---|---|
| This site | `https://everyonesdesign.pages.dev/packs/apple-design-system-pack.zip` |
| GitHub release | `https://github.com/flffkaos-pixel/everyone-s-design/releases/tag/v1.0.0` |
| jsDelivr CDN | `https://cdn.jsdelivr.net/gh/flffkaos-pixel/everyone-s-design@v1.0.0/packs/free-sample-pack.zip` |

The CDN URLs are version-pinned (`@v1.0.0`) or track the latest commit (`@master`).

## Source and scope

The static site, token-generation scripts, and data-cleaning notes are open source at:
https://github.com/flffkaos-pixel/everyone-s-design

Everyone's Design records publicly observable design values from 76 brand design systems.
Original source values and normalized values are kept distinguishable wherever possible.
Each brand page includes its source links and capture information.

This project is independent and is not affiliated with or endorsed by any brand shown.
Brand names and visual identities remain the property of their respective owners.

> Token values are observations from publicly available stylesheets and documentation at the
> recorded capture date. They may be incomplete or outdated, and they do not represent an
> official brand specification.

## How it is built

The site is plain static HTML/CSS with no runtime framework, hosted on Cloudflare Pages and
deployed from this repository. Generation and maintenance scripts live at the repository root:

| Script | Purpose |
|---|---|
| `generate_new_companies.py` | Brand data and page generation for the catalogue |
| `generate_more_companies.py` | Extended brand dataset and page generation |
| `translate_body.py` | Localizes existing page bodies into Korean and Japanese |
| `build_packs.py` | Generates the downloadable packs (DTCG, Figma, Tailwind, TS, CSS, spec) |
| `build_packs_page.py` | Generates the `/packs/` download page from the token data |
| `build_pack_pages.py` | Generates one detail page per free pack under `/packs/<brand>/` |
| `build_api_page.py` | Generates `/api/` and the OpenAPI 3.1 description at `/api/openapi.json` |
| `build_pro_preview.py` | Generates `/pro/preview/` - the sample pack, computed from the token data |
| `build_registry.py` | Generates the shadcn/ui registry items under `registry/` |
| `build_research.py` | Generates the research reports from the token data |
| `build_llms_full.py` | Regenerates `llms.txt` and `llms-full.txt` from the token data |
| `add_ga.py`, `add_links.py`, `fix_urls.py` | Maintenance helpers for analytics, internal links, and URL repair |
| `check_urls.py` | Link and status checker for the published site |

Localized versions are static routes (`/ko/`, `/ja/`) so that canonical and `hreflang`
annotations stay consistent, with reciprocal alternates in `sitemap.xml`.

## License

Code is MIT licensed — see [LICENSE](LICENSE). Brand names, logos, and visual identities are
the property of their respective owners and are not licensed by this project. Recorded token
values are observations of publicly published values and are provided for reference purposes.

### shadcn/ui registry

`build_registry.py` turns the published brand tokens into a shadcn/ui registry:

- `registry/registry.json` - registry index (schema: https://ui.shadcn.com/schema/registry.json)
- `registry/<brand>-theme.json` - one `registry:theme` item per brand (CSS custom properties + Tailwind v4 `@theme` tokens + light/dark shadcn variables)
- `registry/<brand>-theme.css` - standalone token sheet
- `registry/index.html` - landing page with the install commands

Install a brand theme with:

```bash
npx shadcn@latest add https://everyonesdesign.pages.dev/registry/apple-theme.json
```
