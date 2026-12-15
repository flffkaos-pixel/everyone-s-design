"""Build a shadcn/ui-compatible registry from the published brand design tokens.

Outputs:
    registry/registry.json          index (shadcn registry schema)
    registry/<brand>-theme.json     per-item registry-item documents
    registry/<brand>-theme.css      standalone token sheets
    registry/index.html             landing page with install commands

Usage:
    python build_registry.py
"""
import io
import json
import os
import re
import datetime

ROOT = os.path.dirname(os.path.abspath(__file__))
TOKENS = os.path.join(ROOT, 'tokens')
OUT = os.path.join(ROOT, 'registry')

BASE = 'https://everyonesdesign.pages.dev'
TODAY = datetime.date.today().isoformat()

BRANDS = [
    ('apple', 'Apple'),
    ('stripe', 'Stripe'),
    ('spotify', 'Spotify'),
    ('starbucks', 'Starbucks'),
]

# ---------------------------------------------------------------- token helpers

def load_tokens(brand):
    return json.load(io.open(os.path.join(TOKENS, brand + '.json'), encoding='utf-8'))


def css_ident(key):
    return re.sub(r'[^a-z0-9]+', '-', key.lower()).strip('-')


def norm_dim(value):
    """'12.0px' -> '12px', '50%' -> '50%'."""
    s = str(value).strip()
    m = re.match(r'^(-?\d+(?:\.\d+)?)(px|rem|em|%|pt)?$', s)
    if not m:
        return s
    num, unit = m.group(1), m.group(2) or 'px'
    if unit == 'px':
        try:
            f = float(num)
            num = str(int(f)) if f == int(f) else ('%g' % f)
        except ValueError:
            pass
    return num + unit


def css_prop_name(prop):
    return re.sub(r'[^a-zA-Z0-9]+', '-', prop).strip('-').lower()


def build_token_css(brand, name, tok):
    """Return (css_text, css_vars_dict, tailwind_theme_dict)."""
    colors = tok.get('color', {})
    typo = tok.get('typography', {})
    radius = tok.get('radius', {})
    comp = tok.get('component', {})

    lines = []
    vars_ = {}

    lines.append('/*')
    lines.append(' * %s design tokens - Everyone\'s Design' % name)
    lines.append(' * Independently observed from public pages. Not affiliated with %s.' % name)
    lines.append(' * Format: CSS custom properties (flat, semantic).')
    lines.append(' * Source: %s/companies/%s' % (BASE, brand))
    lines.append(' */')
    lines.append('')
    lines.append(':root {')
    for key in sorted(colors):
        val = colors[key].get('$value')
        if not isinstance(val, str):
            continue
        css_key = css_ident(key)
        lines.append('  --ed-color-%s: %s;' % (css_key, val))
        vars_['--ed-color-%s' % css_key] = val
    for key in sorted(typo):
        val = typo[key].get('$value') or {}
        if not isinstance(val, dict):
            continue
        css_key = css_ident(key)
        fam = val.get('fontFamily', '')
        if fam:
            lines.append('  --ed-font-%s-family: %s;' % (css_key, fam))
            vars_['--ed-font-%s-family' % css_key] = fam
        size = val.get('fontSize', '')
        if size:
            lines.append('  --ed-font-%s-size: %s;' % (css_key, size))
            vars_['--ed-font-%s-size' % css_key] = size
        weight = val.get('fontWeight', '')
        if weight != '':
            lines.append('  --ed-font-%s-weight: %s;' % (css_key, weight))
            vars_['--ed-font-%s-weight' % css_key] = str(weight)
        lh = val.get('lineHeight', '')
        if lh:
            lines.append('  --ed-font-%s-leading: %s;' % (css_key, lh))
            vars_['--ed-font-%s-leading' % css_key] = lh
        ls = val.get('letterSpacing', '')
        if ls:
            lines.append('  --ed-font-%s-tracking: %s;' % (css_key, ls))
            vars_['--ed-font-%s-tracking' % css_key] = ls
    for key in sorted(radius):
        val = radius[key].get('$value')
        if not isinstance(val, str):
            continue
        css_key = css_ident(key)
        dim = norm_dim(val)
        lines.append('  --ed-radius-%s: %s;' % (css_key, dim))
        vars_['--ed-radius-%s' % css_key] = dim
    for key in sorted(comp):
        val = comp[key].get('$value') or {}
        if not isinstance(val, dict):
            continue
        css_key = css_ident(key)
        for prop, pval in val.items():
            if not isinstance(pval, (str, int, float)):
                continue
            pname = css_prop_name(prop)
            lines.append('  --ed-component-%s-%s: %s;' % (css_key, pname, pval))
            vars_['--ed-component-%s-%s' % (css_key, pname)] = str(pval)
    lines.append('}')
    lines.append('')
    css_text = '\n'.join(lines)

    # Tailwind v4 @theme tokens
    theme = {}
    for key in sorted(colors):
        val = colors[key].get('$value')
        if isinstance(val, str):
            theme['--color-%s-%s' % (brand, css_ident(key))] = val
    for key in sorted(typo):
        val = typo[key].get('$value') or {}
        if isinstance(val, dict) and val.get('fontFamily'):
            theme['--font-%s-%s' % (brand, css_ident(key))] = val['fontFamily']
    for key in sorted(radius):
        val = radius[key].get('$value')
        if isinstance(val, str):
            theme['--radius-%s-%s' % (brand, css_ident(key))] = norm_dim(val)

    return css_text, vars_, theme


def pick_color(colors, candidates, fallback=None):
    for c in candidates:
        if c in colors and isinstance(colors[c].get('$value'), str):
            return colors[c]['$value']
    return fallback


def shadcn_theme_vars(brand, tok):
    """Map brand tokens onto the shadcn/ui variable contract (light + dark)."""
    colors = tok.get('color', {})
    primary = pick_color(colors, ['primary', 'starbucks-green', 'spotify-green',
                                  'house-green', 'green', 'brand-primary'], '#000000')
    on_primary = pick_color(colors, ['on-primary', 'white', 'body-on-dark'], '#ffffff')
    fg = pick_color(colors, ['ink', 'body', 'near-black', 'black', 'neutral-warm',
                              'ink-secondary'], '#111111')
    bg = pick_color(colors, ['canvas', 'white', 'canvas-parchment', 'canvas-cream',
                              'canvas-soft'], '#ffffff')
    border = pick_color(colors, ['hairline', 'border-gray', 'light-border',
                                  'hairline-input', 'divider-soft'], '#e5e7eb')
    muted = pick_color(colors, ['surface-tile-1', 'dark-surface', 'mid-dark',
                                'surface-pearl', 'canvas-soft'], '#f3f4f6')
    muted_fg = pick_color(colors, ['ink-muted-48', 'body-muted', 'silver',
                                    'ink-mute', 'ink-mute-2'], '#6b7280')
    accent = pick_color(colors, ['primary-focus', 'green-accent', 'green-light',
                                 'announcement-blue', 'primary-soft'], primary)
    card = pick_color(colors, ['surface-pearl', 'canvas-parchment', 'surface-tile-2',
                               'white', 'canvas-cream'], bg)
    dark_bg = pick_color(colors, ['surface-black', 'near-black', 'black',
                                  'surface-tile-1', 'mid-dark', 'dark-surface'], '#0a0a0a')
    dark_fg = pick_color(colors, ['body-on-dark', 'white'], '#f5f5f7')
    dark_muted = pick_color(colors, ['surface-tile-2', 'mid-dark', 'dark-surface',
                                     'surface-tile-1'], '#171717')
    dark_border = pick_color(colors, ['surface-tile-3', 'hairline-input', 'border-gray'],
                              '#2a2a2a')
    primary_dark = pick_color(colors, ['primary-on-dark', 'green-light', 'primary-focus'],
                              primary)
    radius = tok.get('radius', {})
    radius_value = '0.5rem'
    if radius:
        first = list(radius.values())[0].get('$value')
        if isinstance(first, str):
            radius_value = norm_dim(first)

    light = {
        '--primary': primary,
        '--primary-foreground': on_primary,
        '--secondary': muted,
        '--secondary-foreground': fg,
        '--muted': muted,
        '--muted-foreground': muted_fg,
        '--accent': accent,
        '--accent-foreground': fg,
        '--destructive': pick_color(colors, ['negative-red', 'red'], '#dc2626'),
        '--background': bg,
        '--foreground': fg,
        '--card': card,
        '--card-foreground': fg,
        '--popover': bg,
        '--popover-foreground': fg,
        '--border': border,
        '--input': border,
        '--ring': primary,
        '--radius': radius_value,
    }
    dark = {
        '--primary': primary_dark,
        '--primary-foreground': pick_color(colors, ['surface-black', 'near-black', 'black'],
                                          '#0a0a0a'),
        '--secondary': dark_muted,
        '--secondary-foreground': dark_fg,
        '--muted': dark_muted,
        '--muted-foreground': pick_color(colors, ['body-muted', 'silver'], '#a1a1aa'),
        '--accent': primary_dark,
        '--accent-foreground': dark_fg,
        '--destructive': pick_color(colors, ['negative-red', 'red'], '#ef4444'),
        '--background': dark_bg,
        '--foreground': dark_fg,
        '--card': dark_muted,
        '--card-foreground': dark_fg,
        '--popover': dark_bg,
        '--popover-foreground': dark_fg,
        '--border': dark_border,
        '--input': dark_border,
        '--ring': primary_dark,
        '--radius': radius_value,
    }
    return light, dark


def build_item(brand, name, tok):
    css_text, vars_, theme = build_token_css(brand, name, tok)
    light, dark = shadcn_theme_vars(brand, tok)
    item_name = '%s-theme' % brand
    css_file = '%s-theme.css' % brand

    item = {
        '$schema': 'https://ui.shadcn.com/schema/registry-item.json',
        'name': item_name,
        'type': 'registry:theme',
        'title': '%s theme' % name,
        'description': ('%s design tokens as a shadcn/ui theme: %d colors, %d type styles and '
                        '%d radius steps, installed as CSS custom properties and Tailwind v4 '
                        '@theme tokens.'
                        % (name, len(tok.get('color', {})), len(tok.get('typography', {})),
                           len(tok.get('radius', {})))),
        'author': 'flffkaos-pixel <https://github.com/flffkaos-pixel/everyone-s-design>',
        'categories': ['theme', 'brand', 'design-tokens'],
        'dependencies': [],
        'registryDependencies': [],
        'cssVars': {
            'theme': theme,
            'light': light,
            'dark': dark,
        },
        'css': {
            '@layer base': {
                ':root': vars_,
            },
        },
        'files': [
            {
                'path': css_file,
                'target': 'styles/%s' % css_file,
                'type': 'registry:theme',
                'content': css_text,
            },
        ],
        'docs': ('Installs the %s token sheet into your project CSS and exposes the brand palette '
                 'as shadcn/ui variables (--primary, --background, --foreground, --ring, ...) in '
                 'both light and dark mode.' % name),
        'meta': {
            'source': '%s/companies/%s' % (BASE, brand),
            'license': 'Free for personal and commercial use. Not affiliated with %s.' % name,
        },
    }
    return item, css_text


# ---------------------------------------------------------------- landing page

PAGE_CSS = """
*{margin:0;padding:0;box-sizing:border-box}
:root{--bg:#0a0a0a;--text:#f5f5f7;--card:#141414;--card-border:#222;--muted:#8f8f8f;--soft:#86868b;--accent:#0071e3;--radius:10px;--mono:ui-monospace,SFMono-Regular,"SF Mono",Menlo,Consolas,"Liberation Mono",monospace}
body{font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif;background:var(--bg);color:var(--text);padding-bottom:60px}
.wrap{max-width:1100px;margin:0 auto;padding:0 24px}
.topbar{display:flex;align-items:center;justify-content:space-between;padding:16px 24px;border-bottom:1px solid var(--card-border)}
.topbar a{color:var(--soft);text-decoration:none;font-size:13px}
.topbar a:hover{color:var(--text)}
.topbar .rlinks{display:flex;gap:14px;align-items:center}
.hero{padding:54px 0 26px;border-bottom:1px solid var(--card-border)}
.eyebrow{display:inline-block;font-family:var(--mono);font-size:11px;letter-spacing:.1em;text-transform:uppercase;color:var(--accent);border:1px solid var(--accent);border-radius:999px;padding:4px 10px;margin-bottom:16px}
h1{font-size:clamp(30px,5vw,44px);font-weight:700;letter-spacing:-1px;line-height:1.1}
.lede{margin-top:14px;font-size:16px;color:var(--soft);max-width:760px;line-height:1.65}
.stats{display:flex;flex-wrap:wrap;gap:30px;margin-top:28px}
.stat b{display:block;font-size:26px;font-weight:700;letter-spacing:-.5px}
.stat span{font-size:12px;color:var(--muted)}
.cards{margin:40px 0 8px;display:flex;flex-direction:column;gap:18px}
.card{background:var(--card);border:1px solid var(--card-border);border-radius:16px;padding:24px}
.chead{display:flex;align-items:center;justify-content:space-between;gap:14px;flex-wrap:wrap}
.chead h3{font-size:20px;font-weight:650;letter-spacing:-.3px}
.swatches{display:flex;flex-wrap:wrap;gap:6px;margin-top:16px}
.swatches i{width:34px;height:34px;border-radius:8px;border:1px solid rgba(127,127,127,.25)}
.code{background:#0d0f14;border:1px solid var(--card-border);border-radius:12px;padding:16px 18px;overflow:auto;font-family:var(--mono);font-size:12.5px;line-height:1.7;color:#d6d9e0;margin-top:14px}
.code .c{color:#6c7481}.code .k{color:#ff7ab2}.code .s{color:#a8e06a}
.links{margin-top:14px;display:flex;flex-wrap:wrap;gap:8px}
.links a{font-size:12.5px;font-family:var(--mono);text-decoration:none;color:#c7c7cf;border:1px solid var(--card-border);border-radius:8px;padding:8px 13px}
.links a:hover{color:#fff;border-color:#5865f2}
.note{font-size:13px;color:var(--muted);line-height:1.7;margin-top:26px}
.note a{color:#c7c7cf}
.sec{margin:48px 0 8px}
.sec h2{font-size:20px;font-weight:650;letter-spacing:-.3px;margin-bottom:10px}
.sec>p{color:var(--soft);font-size:14px;line-height:1.7;max-width:760px}
pre.json{background:#0d0f14;border:1px solid var(--card-border);border-radius:12px;padding:18px;overflow:auto;font-family:var(--mono);font-size:12px;line-height:1.7;color:#d6d9e0}
footer{text-align:center;padding:26px;color:var(--muted);font-size:12px;border-top:1px solid var(--card-border);margin-top:48px}
footer a{color:#c7c7cf;text-decoration:underline;text-underline-offset:2px}
@media(max-width:640px){.stats{gap:18px}.stat b{font-size:21px}}
"""


def build_page(items):
    rows = []
    for brand, name, item, colors, ncolors, ntypo, nrad in items:
        sw = ''.join('<i style="background:%s" title="%s"></i>' % (v, k)
                     for k, v in colors[:12])
        cmd = 'npx shadcn@latest add %s/registry/%s-theme.json' % (BASE, brand)
        rows.append(
            '    <div class="card">\n'
            '      <div class="chead"><h3>%(name)s</h3>'
            '<span style="font-family:var(--mono);font-size:12px;color:var(--muted)">'
            '%(ncolors)d colors &middot; %(ntypo)d type styles &middot; %(nrad)d radius steps</span></div>\n'
            '      <div class="swatches">%(sw)s</div>\n'
            '      <div class="code"><span class="c"># install this brand theme</span>\n'
            '<span class="k">$</span> %(cmd)s</div>\n'
            '      <div class="links">\n'
            '        <a href="/registry/%(brand)s-theme.json">item JSON</a>\n'
            '        <a href="/registry/%(brand)s-theme.css">token CSS</a>\n'
            '        <a href="/companies/%(brand)s">brand page</a>\n'
            '        <a href="/packs/%(brand)s-design-system-pack.zip" download>full pack (ZIP)</a>\n'
            '      </div>\n'
            '    </div>' % {
                'name': name, 'brand': brand, 'sw': sw, 'cmd': cmd,
                'ncolors': ncolors, 'ntypo': ntypo, 'nrad': nrad,
            })

    total_colors = sum(len([k for k in i['cssVars']['theme'] if k.startswith('--color-')])
                       for _, _, i, _, _, _, _ in items)
    html = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>shadcn/ui Brand Themes &mdash; Install Design Tokens with One Command | Everyone's Design</title>
<meta name="description" content="Install Apple's, Stripe's, Spotify's and Starbucks' design tokens as a shadcn/ui theme with one command. CSS custom properties, Tailwind v4 @theme tokens, light and dark mode. No signup.">
<meta name="keywords" content="shadcn registry, shadcn theme, design tokens css variables, tailwind theme, apple design system, stripe design system, spotify design system, starbucks design system">
<meta name="robots" content="index, follow">
<meta name="google-site-verification" content="90ObN9YY1jH6ZHRfL3tGx5HvKoHC8boT6jdFhbSe80s">
<meta name="naver-site-verification" content="67009018b9cb68ec475b6a00b2e74042cf8d007b">
<link rel="canonical" href="https://everyonesdesign.pages.dev/registry/">
<link rel="alternate" hreflang="en" href="https://everyonesdesign.pages.dev/registry/">
<link rel="alternate" hreflang="x-default" href="https://everyonesdesign.pages.dev/registry/">
<meta property="og:type" content="website">
<meta property="og:title" content="shadcn/ui Brand Themes &mdash; Install Design Tokens with One Command">
<meta property="og:description" content="Brand design tokens as installable shadcn/ui themes: CSS custom properties and Tailwind v4 @theme tokens, light and dark mode.">
<meta property="og:url" content="https://everyonesdesign.pages.dev/registry/">
<meta property="og:site_name" content="Everyone's Design">
<meta property="og:image" content="https://everyonesdesign.pages.dev/og-image.png">
<meta name="twitter:card" content="summary_large_image">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-HR5F82LKBW"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}gtag('js',new Date());gtag('config','G-HR5F82LKBW');</script>
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-1955893232253258" crossorigin="anonymous"></script>
<style>__CSS__</style>
<meta name="google-adsense-account" content="ca-pub-1955893232253258">
</head>
<body>
<div class="topbar">
  <a href="/">&larr; Everyone's Design</a>
  <div class="rlinks">
    <a href="/tokens/">Token library</a>
    <a href="/packs/">Free packs</a>
    <a href="/pro/">Pro packs</a>
    <a href="/about">About</a>
  </div>
</div>
<div class="wrap">
  <header class="hero">
    <span class="eyebrow">shadcn/ui registry &middot; updated __TODAY__</span>
    <h1>Brand themes for shadcn/ui</h1>
    <p class="lede">Every brand token sheet on this site is also a shadcn/ui registry item. One command installs the palette, type scale and radius steps as CSS custom properties and Tailwind v4 <code>@theme</code> tokens, mapped onto the shadcn variables (<code>--primary</code>, <code>--background</code>, <code>--foreground</code>, <code>--ring</code>, ...) for both light and dark mode. The registry is public and needs no account.</p>
    <div class="stats">
      <div class="stat"><b>__NBRANDS__</b><span>brand themes</span></div>
      <div class="stat"><b>__NCOLORS__</b><span>brand colors</span></div>
      <div class="stat"><b>1</b><span>command to install</span></div>
      <div class="stat"><b>0</b><span>accounts needed</span></div>
    </div>
  </header>

  <div class="cards">
__ROWS__
  </div>

  <div class="sec">
    <h2>Use the whole registry</h2>
    <p>Point the shadcn CLI at the index to browse and install every brand theme:</p>
    <div class="code"><span class="k">$</span> npx shadcn@latest add https://everyonesdesign.pages.dev/registry/registry.json</div>
    <div class="links">
      <a href="/registry/registry.json">registry.json</a>
      <a href="/registry/index.html">registry index</a>
    </div>
  </div>

  <div class="sec">
    <h2>What gets installed</h2>
    <p>Each item is a <code>registry:theme</code> document. It contributes the full token sheet as CSS custom properties (colors, type scale, radii, component styles), exposes the brand palette as Tailwind v4 <code>@theme</code> tokens, and maps the palette onto the shadcn/ui light and dark variable contract. The raw token sheet is also written as a standalone stylesheet, so the same values can be used outside a shadcn project.</p>
    <div class="links">
      <a href="/packs/">Download the full packs</a>
      <a href="/tokens/">Browse all 76 brands</a>
      <a href="/research/">How the tokens were extracted</a>
    </div>
  </div>

  <div class="sec">
    <h2>Registry format</h2>
    <p>The index follows the public shadcn registry schema, so any tool that reads a registry can read this one.</p>
  </div>
</div>
<footer>
  <a href="/">&larr; Everyone's Design</a> &middot; <a href="/about">About</a> &middot; <a href="/contact">Contact</a> &middot; <a href="/research/">Research</a> &middot; <a href="https://github.com/flffkaos-pixel/everyone-s-design">GitHub</a>
</footer>
</body>
</html>
"""
    html = html.replace('__CSS__', PAGE_CSS)
    html = html.replace('__TODAY__', TODAY)
    html = html.replace('__NBRANDS__', str(len(items)))
    html = html.replace('__NCOLORS__', str(total_colors))
    html = html.replace('__ROWS__', '\n'.join(rows))
    return html


# ---------------------------------------------------------------- main

def main():
    os.makedirs(OUT, exist_ok=True)
    items = []
    index_items = []
    for brand, name in BRANDS:
        tok = load_tokens(brand)
        item, css_text = build_item(brand, name, tok)
        io.open(os.path.join(OUT, '%s-theme.css' % brand), 'w',
                encoding='utf-8', newline='\n').write(css_text)
        io.open(os.path.join(OUT, '%s-theme.json' % brand), 'w',
                encoding='utf-8', newline='\n').write(
                    json.dumps(item, ensure_ascii=False, indent=2) + '\n')
        colors = [(k, v['$value']) for k, v in sorted(tok.get('color', {}).items())
                  if isinstance(v.get('$value'), str)]
        items.append((brand, name, item, colors, len(tok.get('color', {})),
                      len(tok.get('typography', {})), len(tok.get('radius', {}))))
        index_items.append(item)

    index = {
        '$schema': 'https://ui.shadcn.com/schema/registry.json',
        'name': "everyone's-design",
        'homepage': '%s/registry/' % BASE,
        'items': index_items,
    }
    io.open(os.path.join(OUT, 'registry.json'), 'w',
            encoding='utf-8', newline='\n').write(
                json.dumps(index, ensure_ascii=False, indent=2) + '\n')

    page = build_page(items)
    io.open(os.path.join(OUT, 'index.html'), 'w',
            encoding='utf-8', newline='\n').write(page)

    for brand, name, item, colors, ncolors, ntypo, nrad in items:
        print('%-12s colors=%-3d typo=%-3d radius=%-3d css=%dB' % (
            brand, ncolors, ntypo, nrad,
            len(item['files'][0]['content'].encode('utf-8'))))
    print('registry.json %d bytes' % os.path.getsize(os.path.join(OUT, 'registry.json')))
    print('index.html %d bytes' % os.path.getsize(os.path.join(OUT, 'index.html')))


if __name__ == '__main__':
    main()
