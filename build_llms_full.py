"""Generate llms-full.txt: the complete machine-readable dump of the data set.

Also appends a "Free packs" section to llms.txt.
"""
import io, json, os, re, datetime, html

ROOT = r'C:\Users\MONAD_~1\AppData\Local\Temp\opencode\sites\everyonesdesign'
TOKENS = os.path.join(ROOT, 'tokens')
BASE = 'https://everyonesdesign.pages.dev'
TODAY = datetime.date.today().isoformat()

idx = json.load(io.open(os.path.join(TOKENS, 'index.json'), encoding='utf-8'))

# brand id -> (name, category, page description)
brand_meta = {}
for fn in os.listdir(os.path.join(ROOT, 'companies')):
    if not fn.endswith('.html'):
        continue
    bid = fn[:-5]
    x = io.open(os.path.join(ROOT, 'companies', fn), encoding='utf-8').read()
    m = re.search(r'<meta name="description" content="([^"]*)"', x)
    d = re.search(r'data-en="([^"]*)"', x)
    brand_meta[bid] = {
        'desc': html.unescape(m.group(1)) if m else '',
        'hero': html.unescape(d.group(1)) if d else '',
    }

cats = {}
for b in idx['brands']:
    if b.get('category'):
        cats[b['id']] = b['category']

out = []
A = out.append

A("# Everyone's Design - complete reference")
A("")
A("> Full machine-readable dump of the Everyone's Design data set: %d brand design systems with "
  "every observed colour, type style, component and radius value." % idx['count'])
A("")
A("Canonical URL: %s" % BASE)
A("Source repository (open source): https://github.com/flffkaos-pixel/everyone-s-design")
A("Generated: %s" % TODAY)
A("")
A("## Scope and licence")
A("")
A("- Everyone's Design is an independent reference project. It is not affiliated with or endorsed by "
  "any brand listed. Brand names, logos and visual identities remain the property of their respective owners.")
A("- Values are observations captured from publicly available stylesheets and documentation at the "
  "recorded capture date. They may be incomplete or outdated and do not represent an official brand specification.")
A("- The token data and build scripts are MIT licensed. Confirm every value against the official brand "
  "guidelines before shipping anything to production.")
A("- Corrections: %s/contact" % BASE)
A("")
A("## Data shape")
A("")
A("Each brand exposes four token groups:")
A("")
A("- `color` - named colours with hex values")
A("- `typography` - type styles with fontFamily, fontSize, fontWeight, lineHeight and letterSpacing")
A("- `radius` - border-radius scale in px")
A("- `component` - observed component styles with background, color and borderRadius")
A("")
A("Machine-readable endpoints per brand:")
A("")
A("- `%s/tokens/<brand>.json` - free tier JSON" % BASE)
A("- `%s/tokens/<brand>.css` - free tier CSS custom properties" % BASE)
A("- `%s/packs/<brand>/tokens.json` - Design Tokens Format Module 2025.10" % BASE)
A("- `%s/packs/<brand>/figma-variables.json` - Tokens Studio format for Figma" % BASE)
A("- `%s/packs/<brand>/figma-variable-collections.json` - Figma local variables payload" % BASE)
A("- `%s/packs/<brand>/tailwind-preset.js` - Tailwind CSS preset" % BASE)
A("- `%s/packs/<brand>/theme.ts` - typed React / TypeScript theme" % BASE)
A("- `%s/packs/<brand>/tokens.css` - CSS custom properties" % BASE)
A("- `%s/packs/<brand>/components.css` - component styles" % BASE)
A("- `%s/packs/<brand>/spec.md` - usage specification and accessibility notes" % BASE)
A("")
A("## Site map")
A("")
A("- `%s/` - hub" % BASE)
A("- `%s/tokens/` - free token library (all %d brands)" % (BASE, idx['count']))
A("- `%s/packs/` - free downloadable packs (Apple, Stripe, Spotify)" % BASE)
A("- `%s/pro/` - Pro packs (all %d brands, Figma/Tailwind/React, commercial licence)" % (BASE, idx['count']))
A("- `%s/research/` - research reports" % BASE)
A("- `%s/category/` - category index" % BASE)
A("- `%s/advertise/` - sponsorship" % BASE)
A("- `%s/about`, `%s/contact`, `%s/privacy` - editorial and legal" % (BASE, BASE, BASE))
A("- `%s/ko/`, `%s/ja/` - static Korean and Japanese versions of every page" % (BASE, BASE))
A("")
A("---")
A("")

for b in idx['brands']:
    bid = b['id']
    tpath = os.path.join(TOKENS, bid + '.json')
    if not os.path.exists(tpath):
        continue
    d = json.load(io.open(tpath, encoding='utf-8'))
    meta = brand_meta.get(bid, {})
    A("## %s" % b['name'])
    A("")
    A("- Page: %s/companies/%s" % (BASE, bid))
    if bid in cats:
        A("- Category: %s" % cats[bid])
    A("- Source: %s" % d.get('description', '').replace('Source: ', ''))
    if meta.get('hero'):
        A("- Design philosophy: %s" % meta['hero'])
    A("- Counts: %d colors, %d type styles, %d components, %d radius values"
      % (len(d.get('color', {})), len(d.get('typography', {})),
         len(d.get('component', {})), len(d.get('radius', {}))))
    A("")
    A("### Colors")
    A("")
    A("| Token | Hex |")
    A("|---|---|")
    for k, v in d.get('color', {}).items():
        A("| %s | %s |" % (k, v.get('$value', '')))
    A("")
    A("### Typography")
    A("")
    A("| Style | Family | Size | Weight | Line height | Letter spacing |")
    A("|---|---|---|---|---|---|")
    for k, v in d.get('typography', {}).items():
        t = v.get('$value', {})
        A("| %s | %s | %s | %s | %s | %s |" % (
            k, t.get('fontFamily', '-'), t.get('fontSize', '-'), t.get('fontWeight', '-'),
            t.get('lineHeight', '-'), t.get('letterSpacing', '-')))
    A("")
    A("### Radius")
    A("")
    A("| Token | Value |")
    A("|---|---|")
    for k, v in d.get('radius', {}).items():
        A("| %s | %s |" % (k, v.get('$value', '')))
    A("")
    A("### Components")
    A("")
    A("| Component | Background | Color | Radius |")
    A("|---|---|---|---|")
    for k, v in d.get('component', {}).items():
        cv = v.get('$value', {})
        A("| %s | %s | %s | %s |" % (k, cv.get('background', '-'), cv.get('color', '-'), cv.get('borderRadius', '-')))
    A("")
    A("---")
    A("")

A("## Categories")
A("")
cc = {}
for b in idx['brands']:
    c = cats.get(b['id'])
    if not c:
        continue
    cc.setdefault(c, []).append(b['name'])
for c in sorted(cc):
    A("- **%s** (%d): %s" % (c, len(cc[c]), ', '.join(sorted(cc[c]))))
A("")
A("## Free packs")
A("")
A("- `%s/packs/` - Apple, Stripe, Spotify and Starbucks packs, each with 10 files (DTCG JSON, Figma variables, "
  "Figma local variables payload, Tailwind preset, React theme, CSS custom properties, component CSS, "
  "Style Dictionary config, usage spec and readme)" % BASE)
A("- `%s/packs/free-sample-pack.zip` - all four sample brands in one archive" % BASE)
A("- Licence: MIT on the pack files. Brand marks and identities are not included.")
A("")
A("## shadcn/ui registry")
A("")
A("- `%s/registry/` - brand design tokens as shadcn/ui themes; one command installs a palette, type scale and radius steps" % BASE)
A("- `%s/registry/registry.json` - registry index (Apple, Stripe, Spotify, Starbucks)" % BASE)
A("- `%s/registry/<brand>-theme.json` - one `registry:theme` item per brand (CSS custom properties, Tailwind v4 `@theme` tokens, light and dark shadcn variables)" % BASE)
A("- `%s/registry/<brand>-theme.css` - standalone token sheet" % BASE)
A("- Install: `npx shadcn@latest add %s/registry/apple-theme.json`" % BASE)
A("")

io.open(os.path.join(ROOT, 'llms-full.txt'), 'w', encoding='utf-8', newline='\n').write('\n'.join(out))
print('llms-full.txt bytes=%d lines=%d brands=%d' % (len('\n'.join(out).encode('utf-8')), len(out), idx['count']))

# ---------------------------------------------------------------- llms.txt append
lp = os.path.join(ROOT, 'llms.txt')
lt = io.open(lp, encoding='utf-8').read()
if '## Free packs' not in lt:
    block = """
## Free packs (downloadable, no signup)
- https://everyonesdesign.pages.dev/packs/ : Free design-system packs for Apple, Stripe, Spotify and Starbucks - Figma variables, Tailwind preset, React theme, CSS custom properties, DTCG 2025.10 tokens, component CSS and a usage spec
- https://everyonesdesign.pages.dev/packs/free-sample-pack.zip : All 4 sample brands in one archive
- https://everyonesdesign.pages.dev/packs/<brand>/tokens.json : Design Tokens Format Module 2025.10 (a W3C Community Group report)
- https://everyonesdesign.pages.dev/packs/<brand>/figma-variables.json : Tokens Studio format for Figma import
- https://everyonesdesign.pages.dev/packs/<brand>/figma-variable-collections.json : Figma local variables API payload
- https://everyonesdesign.pages.dev/packs/<brand>/tailwind-preset.js : Tailwind CSS preset
- https://everyonesdesign.pages.dev/packs/<brand>/theme.ts : Typed React / TypeScript theme
- https://everyonesdesign.pages.dev/packs/<brand>/tokens.css : CSS custom properties
- https://everyonesdesign.pages.dev/packs/<brand>/components.css : Observed component styles
- https://everyonesdesign.pages.dev/packs/<brand>/spec.md : Usage specification and accessibility notes
- https://everyonesdesign.pages.dev/llms-full.txt : Complete machine-readable dump of every brand token

"""
    marker = '## Sponsorships'
    if marker in lt:
        lt = lt.replace(marker, block.lstrip('\n') + marker, 1)
    else:
        lt += block
    io.open(lp, 'w', encoding='utf-8', newline='\n').write(lt)
    print('llms.txt: Free packs section added')
else:
    print('llms.txt: Free packs section already present')
