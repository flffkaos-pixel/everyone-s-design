"""Generate a detail page per free sample pack: /packs/<brand>/.

Content is derived from the published token data (tokens/<brand>.json) and the
pack files themselves, so the page cannot drift away from the files it links to.
"""
import io, json, os, re, datetime, html

ROOT = r'C:\Users\MONAD_~1\AppData\Local\Temp\opencode\sites\everyonesdesign'
TOKENS = os.path.join(ROOT, 'tokens')
PACKS = os.path.join(ROOT, 'packs')
BASE = 'https://everyonesdesign.pages.dev'
TODAY = datetime.date.today().isoformat()

BRANDS = [
    ('apple', 'Apple', 'apple.com'),
    ('stripe', 'Stripe', 'stripe.com'),
    ('spotify', 'Spotify', 'spotify.com'),
    ('starbucks', 'Starbucks', 'starbucks.com'),
]

FILES = [
    ('tokens.json', 'Design Tokens (DTCG 2025.10)', 'json', 'The full token set in the Design Tokens Community Group format. Feed it to Style Dictionary, Tokens Studio or any DTCG-aware tool.'),
    ('tokens.css', 'CSS custom properties', 'css', 'The same values as `--ed-*` custom properties, ready to link or import.'),
    ('figma-variables.json', 'Figma / Tokens Studio', 'figma', 'Import format for the Tokens Studio plugin, with modes for light and dark.'),
    ('figma-variable-collections.json', 'Figma Variables API', 'figma', 'A payload for `POST /v1/files/:key/variables/local`, so the tokens can be pushed into a Figma file directly.'),
    ('tailwind-preset.js', 'Tailwind preset', 'js', 'A Tailwind CSS preset that maps the palette, type scale and radius steps onto utility names.'),
    ('theme.ts', 'Typed React theme', 'ts', 'A TypeScript theme object with literal types, for use in React components.'),
    ('components.css', 'Component CSS', 'css', 'One class per observed component style, so you can adopt a single component instead of the whole library.'),
    ('style-dictionary.config.json', 'Style Dictionary config', 'json', 'A build config that turns the tokens into CSS, JS and platform output.'),
    ('spec.md', 'Usage spec + a11y notes', 'md', 'The written specification: colour, typography, radius, the contrast results and the do/don\'t rules.'),
    ('README.md', 'Readme', 'md', 'Short usage notes for this brand.'),
]


def esc(s):
    return html.escape(str(s), quote=True)


def load(bid):
    return json.load(io.open(os.path.join(TOKENS, bid + '.json'), encoding='utf-8'))


def spec_tables(path):
    """Pull the markdown tables out of spec.md."""
    txt = io.open(path, encoding='utf-8').read()
    out = {}
    cur = None
    for line in txt.split('\n'):
        if line.startswith('## '):
            cur = line[3:].strip().lower()
            out.setdefault(cur, [])
        elif cur and line.startswith('|'):
            out[cur].append(line)
    return out, txt


def md_table(rows):
    """Convert a markdown table (list of lines) to an HTML table."""
    if not rows:
        return ''
    cells = []
    for r in rows:
        parts = [c.strip() for c in r.strip().strip('|').split('|')]
        cells.append(parts)
    if len(cells) < 2:
        return ''
    head = cells[0]
    body = [c for c in cells[2:] if c]
    th = ''.join('<th>%s</th>' % esc(c) for c in head)
    trs = []
    for r in body:
        tds = ''.join('<td>%s</td>' % esc(c) for c in r)
        trs.append('<tr>%s</tr>' % tds)
    return '<table><thead><tr>%s</tr></thead><tbody>%s</tbody></table>' % (th, ''.join(trs))


def file_rows(bid):
    out = []
    for fn, label, kind, desc in FILES:
        p = os.path.join(PACKS, bid, fn)
        size = os.path.getsize(p) if os.path.isfile(p) else 0
        out.append((fn, label, kind, desc, size))
    return out


def swatch_grid(colors):
    out = []
    for name, val in colors:
        out.append(
            '<li><span class="sw" style="background:%s"></span>'
            '<span class="sname">%s</span><span class="sval">%s</span></li>'
            % (esc(val), esc(name), esc(val)))
    return '\n'.join(out)


def contrast_rows(rows):
    """spec.md accessibility table -> rows with a pass/fail class."""
    out = []
    for r in rows:
        parts = [c.strip() for c in r.strip().strip('|').split('|')]
        if len(parts) < 5 or parts[0].startswith('-'):
            continue
        ratio = parts[3]
        grade = parts[4]
        cls = 'pass' if grade.upper().startswith('AA') else 'fail'
        out.append('<tr><td><code>%s</code></td><td>%s</td><td>%s</td><td>%s</td>'
                   '<td><span class="grade %s">%s</span></td></tr>'
                   % (esc(parts[0]), esc(parts[1]), esc(parts[2]), esc(ratio), cls, esc(grade)))
    return '\n'.join(out)


PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>__NAME__ Design System Pack: Figma Variables, Tailwind Preset & CSS</title>
<meta name="description" content="__NAME__ design system pack: Figma variables, Tailwind preset, React theme, CSS variables, DTCG tokens, component CSS and a written spec. Free.">
<meta name="keywords" content="__LOWER__ design system, __LOWER__ design tokens, __LOWER__ figma variables, __LOWER__ tailwind preset, __LOWER__ color palette, __LOWER__ css variables, design tokens json, style dictionary">
<meta name="robots" content="index, follow">
<meta name="google-site-verification" content="90ObN9YY1jH6ZHRfL3tGx5HvKoHC8boT6jdFhbSe80s">
<meta name="naver-site-verification" content="67009018b9cb68ec475b6a00b2e74042cf8d007b">
<link rel="canonical" href="__BASE__/packs/__BID__/">
<link rel="alternate" hreflang="en" href="__BASE__/packs/__BID__/">
<link rel="alternate" hreflang="x-default" href="__BASE__/packs/__BID__/">
<meta property="og:type" content="website">
<meta property="og:title" content="__NAME__ Design System Pack: Figma Variables, Tailwind Preset & CSS">
<meta property="og:description" content="__NAME__ design system pack: Figma variables, Tailwind preset, React theme, CSS variables, DTCG tokens, component CSS and a written spec. Free.">
<meta property="og:url" content="__BASE__/packs/__BID__/">
<meta property="og:site_name" content="Everyone's Design">
<meta property="og:image" content="__BASE__/og-image.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="__NAME__ Design System Pack: Figma Variables, Tailwind Preset & CSS">
<meta name="twitter:description" content="__NAME__ design system pack: Figma variables, Tailwind preset, React theme, CSS variables, DTCG tokens, component CSS and a written spec. Free.">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-HR5F82LKBW"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}gtag('js',new Date());gtag('config','G-HR5F82LKBW');</script>
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-1955893232253258" crossorigin="anonymous"></script>
<style>
*{margin:0;padding:0;box-sizing:border-box}
:root{--bg:#0a0a0a;--text:#f5f5f7;--card:#141414;--card-border:#222;--muted:#8f8f8f;--soft:#86868b;--accent:#0071e3;--radius:10px;--mono:ui-monospace,SFMono-Regular,"SF Mono",Menlo,Consolas,"Liberation Mono",monospace}
body.light{--bg:#fff;--text:#1d1d1f;--card:#f5f5f7;--card-border:#e5e5e5;--muted:#999;--soft:#6e6e73}
body{font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif;background:var(--bg);color:var(--text);transition:background .2s,color .2s;padding-bottom:60px}
.wrap{max-width:1100px;margin:0 auto;padding:0 24px}
.topbar{display:flex;align-items:center;justify-content:space-between;padding:16px 24px;border-bottom:1px solid var(--card-border)}
.topbar a{color:var(--soft);text-decoration:none;font-size:13px}
.topbar a:hover{color:var(--text)}
.topbar .rlinks{display:flex;gap:14px;align-items:center}
.hero{padding:46px 0 22px;border-bottom:1px solid var(--card-border)}
.eyebrow{display:inline-block;font-family:var(--mono);font-size:11px;letter-spacing:.1em;text-transform:uppercase;color:var(--accent);border:1px solid var(--accent);border-radius:999px;padding:4px 10px;margin-bottom:16px}
h1{font-size:clamp(28px,4.6vw,42px);font-weight:700;letter-spacing:-1px;line-height:1.12}
.lede{margin-top:14px;font-size:16px;color:var(--soft);max-width:720px;line-height:1.65}
.stats{display:flex;flex-wrap:wrap;gap:30px;margin-top:26px}
.stat b{display:block;font-size:26px;font-weight:700;letter-spacing:-.5px}
.stat span{font-size:12px;color:var(--muted)}
.btns{display:flex;flex-wrap:wrap;gap:10px;margin-top:24px}
.cta{display:inline-flex;align-items:center;gap:8px;background:var(--accent);color:#fff;text-decoration:none;font-size:14px;font-weight:600;padding:12px 22px;border-radius:8px}
.cta:hover{filter:brightness(1.12)}
.cta.ghost{background:transparent;color:var(--soft);border:1px solid var(--card-border)}
.strip{display:flex;height:10px;margin:26px 0 0;border-radius:999px;overflow:hidden}
.strip i{flex:1}
.sec{margin:48px 0 8px}
.sec h2{font-size:21px;font-weight:650;letter-spacing:-.3px;margin-bottom:10px}
.sec>p{color:var(--soft);font-size:14px;line-height:1.7;max-width:760px}
.files{list-style:none;margin-top:18px;border-top:1px solid var(--card-border)}
.files li{border-bottom:1px solid var(--card-border);padding:13px 2px}
.file{display:flex;align-items:center;gap:12px;text-decoration:none;color:var(--text);font-size:13px}
.file:hover .fname{color:var(--accent)}
.fname{font-family:var(--mono);font-size:12.5px}
.flabel{color:var(--muted);font-size:12px;margin-left:auto;text-align:right}
.dot{width:7px;height:7px;border-radius:2px;background:var(--muted);flex:none}
.dot.json{background:#f0b429}.dot.figma{background:#a259ff}.dot.js{background:#f7df1e}.dot.ts{background:#3178c6}.dot.css{background:#38b2ac}.dot.md{background:#8f8f8f}
.fdesc{color:var(--muted);font-size:12.5px;line-height:1.6;margin-top:5px}
.fsize{font-family:var(--mono);font-size:11px;color:var(--muted)}
.swatches{list-style:none;display:grid;grid-template-columns:repeat(auto-fill,minmax(172px,1fr));gap:10px;margin-top:18px}
.swatches li{background:var(--card);border:1px solid var(--card-border);border-radius:10px;padding:10px;display:flex;align-items:center;gap:9px}
.sw{width:26px;height:26px;border-radius:6px;border:1px solid rgba(127,127,127,.35);flex:none}
.sname{font-family:var(--mono);font-size:11.5px;color:var(--text);overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.sval{font-family:var(--mono);font-size:10.5px;color:var(--muted);margin-left:auto}
table{width:100%;border-collapse:collapse;margin-top:16px;font-size:12.5px}
th,td{text-align:left;padding:8px 10px;border-bottom:1px solid var(--card-border);vertical-align:top}
th{color:var(--muted);font-weight:600;font-size:11.5px;text-transform:uppercase;letter-spacing:.06em}
td code{font-family:var(--mono);font-size:11.5px;color:var(--soft)}
.grade{display:inline-block;font-size:11px;padding:2px 8px;border-radius:999px;border:1px solid}
.grade.pass{color:#7ee787;border-color:#2ea04326;background:#2ea0431a}
.grade.fail{color:#ff7b72;border-color:#f8514926;background:#f851491a}
.code{background:var(--card);border:1px solid var(--card-border);border-radius:12px;padding:18px 20px;overflow:auto;font-family:var(--mono);font-size:12.5px;line-height:1.75;color:#d6d9e0;margin-top:14px;white-space:pre}
.code .k{color:#ff7ab2}.code .s{color:#a8e06a}.code .c{color:#6c7481}.code .f{color:#79c0ff}
.note{font-size:12px;color:var(--muted);margin-top:12px;line-height:1.6}
.note a{color:var(--soft)}
.faq{margin:48px 0;max-width:820px}
.faq h2{font-size:18px;font-weight:600;margin-bottom:14px}
.faq details{border:1px solid var(--card-border);border-radius:10px;padding:14px 16px;margin-bottom:8px;background:var(--card)}
.faq summary{cursor:pointer;font-size:14px;font-weight:600}
.faq p{margin-top:10px;font-size:13px;color:var(--soft);line-height:1.7}
.related{display:flex;flex-wrap:wrap;gap:8px;margin-top:16px}
.related a{display:inline-block;font-size:12.5px;color:var(--soft);text-decoration:none;border:1px solid var(--card-border);border-radius:999px;padding:6px 13px}
.related a:hover{color:#fff;border-color:#5865f2;background:rgba(88,101,242,.12)}
footer{text-align:center;padding:26px;color:var(--muted);font-size:12px;border-top:1px solid var(--card-border);margin-top:40px}
footer a{color:#c7c7cf;text-decoration:underline;text-underline-offset:2px}
@media(max-width:640px){.stats{gap:18px}.stat b{font-size:21px}}
</style>
<meta name="google-adsense-account" content="ca-pub-1955893232253258">
</head>
<body>
<div class="topbar">
  <a href="/">&larr; Everyone's Design</a>
  <div class="rlinks">
    <a href="/packs/">All packs</a>
    <a href="/tokens/">Token library</a>
    <a href="/registry/">shadcn themes</a>
    <a href="/pro/">Pro packs</a>
    <a href="/research/">Research</a>
    <a href="/about">About</a>
  </div>
</div>

<div class="wrap">
  <header class="hero">
    <span class="eyebrow">Free sample pack &middot; updated __TODAY__</span>
    <h1>__NAME__ design system pack</h1>
    <p class="lede">The __NAME__ design system, packaged as the files a front-end team actually needs: __NC__ colours, __NT__ type styles, __NCP__ component styles and __NR__ radius steps, in ten formats that drop straight into Figma, Tailwind, React and plain CSS. No signup, no email, no paywall.</p>    <div class="stats">
      <div class="stat"><b>__NC__</b><span>colours</span></div>
      <div class="stat"><b>__NT__</b><span>type styles</span></div>
      <div class="stat"><b>__NCP__</b><span>component styles</span></div>
      <div class="stat"><b>__NR__</b><span>radius steps</span></div>
      <div class="stat"><b>10</b><span>files</span></div>
      <div class="stat"><b>MIT</b><span>licence</span></div>
    </div>
    <div class="btns">
      <a class="cta" href="/packs/__BID__-design-system-pack.zip" download>Download the ZIP</a>
      <a class="cta ghost" href="/packs/free-sample-pack.zip" download>All four samples</a>
      <a class="cta ghost" href="/companies/__BID__">Read the full system</a>
    </div>
    <div class="strip">__STRIP__</div>
  </header>

  <aside class="ad-slot" aria-label="advertisement" style="margin:30px 0;min-height:90px">
  <ins class="adsbygoogle" style="display:block" data-ad-client="ca-pub-1955893232253258" data-ad-slot="5567017715" data-ad-format="auto" data-full-width-responsive="true"></ins>
  <script>(adsbygoogle = window.adsbygoogle || []).push({});</script>
</aside>

  <section class="sec">
    <h2>What is in the pack</h2>
    <p>Ten files, each one a format a different part of your stack reads. Download them one at a time or take the whole archive.</p>
    <ul class="files">__FILE_ROWS__</ul>
    <p class="note">The whole pack is also attached to the <a href="https://github.com/flffkaos-pixel/everyone-s-design/releases/tag/v1.0.0" target="_blank" rel="noopener">v1.0.0 GitHub release</a>.</p>
  </section>

  <section class="sec">
    <h2>Colour palette</h2>
    <p>__NC__ colours observed on __NAME__'s public pages. Each one keeps its token name, so the JSON, the CSS, the Tailwind preset and the React theme all use the same key.</p>
    <ul class="swatches">__SWATCHES__</ul>
  </section>

  <section class="sec">
    <h2>Typography</h2>
    <p>The type styles recorded for __NAME__, with the family stack exactly as the site loads it. Proprietary families are listed first with a system fallback after them, so you need your own licence for those fonts.</p>
    __TYPE_TABLE__
  </section>

  <section class="sec">
    <h2>Radius steps</h2>
    <p>The corner radii observed across the site, from the square edges to the pill buttons.</p>
    __RADIUS_TABLE__
  </section>

  <section class="sec">
    <h2>Components and contrast</h2>
    <p>__NCP__ component styles were captured, each emitted as a standalone class in <code>components.css</code>. The contrast ratios below were computed from the observed foreground and background pairs.</p>
    __CONTRAST_TABLE__
  </section>

  <section class="sec">
    <h2>Install it</h2>
    <p>The pack is a set of static files, so every route into your project is a single command.</p>
    <div class="code"><span class="c"># shadcn/ui theme (light + dark, mapped onto the shadcn variables)</span>
<span class="k">$</span> npx shadcn@latest add __BASE__/registry/__BID__-theme.json</div>
    <div class="code"><span class="c"># CSS custom properties, straight from this site</span>
<span class="k"><</span><span class="f">link</span> rel=<span class="s">"stylesheet"</span> href=<span class="s">"__BASE__/tokens/__BID__.css"</span><span class="k">></span></div>
    <div class="code"><span class="c"># the same file from a CDN, version pinned</span>
<span class="k"><</span><span class="f">link</span> rel=<span class="s">"stylesheet"</span> href=<span class="s">"https://cdn.jsdelivr.net/gh/flffkaos-pixel/everyone-s-design@v1.0.0/tokens/__BID__.css"</span><span class="k">></span></div>
    <div class="code"><span class="c"># Tailwind preset</span>
<span class="k">const</span> __BID__ = <span class="k">require</span>(<span class="s">'./packs/__BID__/tailwind-preset.js'</span>);

<span class="k">module</span>.exports = {
  <span class="f">presets</span>: [__BID__],
  <span class="f">content</span>: [<span class="s">'./src'</span>],
};</div>
    <div class="code"><span class="c"># Figma: install the Tokens Studio plugin, then Import -> Tokens Studio</span>
<span class="c"># and upload packs/__BID__/figma-variables.json</span></div>
    <div class="code"><span class="c"># Style Dictionary build</span>
<span class="k">$</span> npx style-dictionary build</div>
    <p class="note">The React theme and the Tailwind preset are in the download; the CSS and JSON files are served from <code>/tokens/__BID__.css</code> and <code>/tokens/__BID__.json</code>.</p>
  </section>

  <section class="sec">
    <h2>Where the values come from</h2>
    <p>Every number on this page was observed from publicly accessible pages by Everyone's Design. Nothing here is official __NAME__ guidance, and no brand has reviewed or approved it. The token names, the recorded values and the capture date are kept on the brand page and in the <code>spec.md</code> inside the pack.</p>
    <div class="related">
      <a href="/companies/__BID__">__NAME__ design system</a>
      <a href="/tokens/__BID__.json">Raw tokens (JSON)</a>
      <a href="/tokens/__BID__.css">Raw tokens (CSS)</a>
      <a href="/registry/__BID__-theme.json">shadcn registry item</a>
      <a href="/compare/?a=__BID__">Compare with another brand</a>
      <a href="/research/logo-design-signature-analysis">How the logos were analysed</a>
      <a href="/research/token-extraction-method">How tokens were extracted</a>
      <a href="/pro/">Get the other 72 brands</a>
    </div>
  </section>

  <section class="faq">
    <h2>Questions about this pack</h2>
    <details><summary>Are these the official __NAME__ values?</summary><p>No. They were observed independently from publicly accessible pages by Everyone's Design. No brand has reviewed or approved them. Confirm against the official guidelines before shipping anything to production.</p></details>
    <details><summary>Can I use them in a commercial project?</summary><p>Yes. The pack files are MIT licensed. The brand names, logos and visual identities remain the property of their respective owners and are not included in the files.</p></details>
    <details><summary>Which fonts do I need?</summary><p>The type stacks reference the fonts the source site actually loads. Several of those are licensed (SF Pro, sohne). You need your own licence for those fonts; the free fallbacks in each stack are what a visitor without them sees. The font files themselves are not redistributed.</p></details>
    <details><summary>What is the difference between this pack and the free token library?</summary><p>The <a href="/tokens/">token library</a> gives you the colour, type and radius values as CSS and JSON for all 76 brands. This pack adds the formats you need to actually use them: Figma variables, a Tailwind preset, a typed React theme, component CSS and a written specification with contrast results.</p></details>
    <details><summary>How often is it rebuilt?</summary><p>It is regenerated from the token data set by a script in the public repository, so the files and the site never drift apart. Each pack carries a generation date in its spec.md.</p></details>
  </section>
</div>

<footer>
  <a href="/">Home</a> &middot; <a href="/packs/">Packs</a> &middot; <a href="/tokens/">Token library</a> &middot; <a href="/registry/">shadcn themes</a> &middot; <a href="/pro/">Pro packs</a> &middot; <a href="/research/">Research</a> &middot; <a href="/about">About</a> &middot; <a href="/contact">Contact</a> &middot; <a href="/privacy">Privacy</a> &middot; <a href="/advertise/">Advertise</a>
</footer>
</body>
</html>
"""


def build_brand(bid, name, domain):
    data = load(bid)
    colors = [(k, v.get('$value')) for k, v in data.get('color', {}).items()
              if isinstance(v.get('$value'), str)]
    ntype = len(data.get('typography', {}))
    ncomp = len(data.get('component', {}))
    nrad = len(data.get('radius', {}))

    tables, spec_txt = spec_tables(os.path.join(PACKS, bid, 'spec.md'))
    type_table = md_table(tables.get('typography', []))
    radius_table = md_table(tables.get('radius', []))
    contrast = contrast_rows(tables.get('accessibility notes', []))

    frows = []
    for fn, label, kind, desc, size in file_rows(bid):
        kb = '%.1f kB' % (size / 1024.0) if size else '-'
        frows.append(
            '<li><a class="file" href="/packs/%s/%s" download><span class="dot %s"></span>'
            '<span class="fname">%s</span><span class="flabel">%s</span></a>'
            '<p class="fdesc">%s</p><span class="fsize">%s</span></li>'
            % (bid, fn, kind, esc(fn), esc(label), esc(desc), kb))
    file_rows_html = '\n'.join(frows)

    strip = ''.join('<i style="background:%s"></i>' % esc(c[1]) for c in colors[:12])

    html_out = PAGE
    repl = {
        '__NAME__': name,
        '__BID__': bid,
        '__LOWER__': name.lower(),
        '__BASE__': BASE,
        '__TODAY__': TODAY,
        '__NC__': str(len(colors)),
        '__NT__': str(ntype),
        '__NCP__': str(ncomp),
        '__NR__': str(nrad),
        '__FILES__': 'ten',
        '__STRIP__': strip,
        '__FILE_ROWS__': file_rows_html,
        '__SWATCHES__': swatch_grid(colors),
        '__TYPE_TABLE__': type_table,
        '__RADIUS_TABLE__': radius_table,
        '__CONTRAST_TABLE__': ('<table><thead><tr><th>Component</th><th>Background</th>'
                               '<th>Foreground</th><th>Ratio</th><th>WCAG</th></tr></thead>'
                               '<tbody>%s</tbody></table>' % contrast) if contrast else '',
    }
    for k, v in repl.items():
        html_out = html_out.replace(k, v)

    # JSON-LD: the pack as a dataset plus the file list
    ld = {
        '@context': 'https://schema.org',
        '@type': 'Dataset',
        'name': '%s design system pack' % name,
        'description': 'The %s design system as Figma variables, a Tailwind preset, a typed React theme, CSS custom properties, DTCG tokens, component CSS and a written spec.' % name,
        'url': '%s/packs/%s/' % (BASE, bid),
        'license': 'https://opensource.org/licenses/MIT',
        'creator': {'@type': 'Organization', 'name': "Everyone's Design", 'url': BASE + '/'},
        'distribution': [
            {'@type': 'DataDownload', 'encodingFormat': 'application/zip',
             'contentUrl': '%s/packs/%s-design-system-pack.zip' % (BASE, bid)},
            {'@type': 'DataDownload', 'encodingFormat': 'application/json',
             'contentUrl': '%s/tokens/%s.json' % (BASE, bid)},
            {'@type': 'DataDownload', 'encodingFormat': 'text/css',
             'contentUrl': '%s/tokens/%s.css' % (BASE, bid)},
        ],
        'variableMeasured': ['%d colors' % len(colors), '%d type styles' % ntype,
                             '%d component styles' % ncomp, '%d radius steps' % nrad],
    }
    ld_json = json.dumps(ld, ensure_ascii=False, indent=2)
    html_out = html_out.replace('</head>',
                                '<script type="application/ld+json">%s</script>\n</head>' % ld_json)

    outdir = os.path.join(PACKS, bid)
    if not os.path.isdir(outdir):
        os.makedirs(outdir)
    out = os.path.join(outdir, 'index.html')
    io.open(out, 'w', encoding='utf-8', newline='\n').write(html_out)
    return out, len(html_out), len(colors), ntype, ncomp, nrad


def main():
    for bid, name, domain in BRANDS:
        out, size, nc, nt, ncp, nr = build_brand(bid, name, domain)
        print('wrote %s (%d bytes) colors=%d type=%d comp=%d radius=%d' % (out, size, nc, nt, ncp, nr))


if __name__ == '__main__':
    main()
