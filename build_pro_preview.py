"""Generate /pro/preview/ - a real sample of what a Pro pack contains.

The contrast numbers, the JSON shapes and the CSS classes are taken from the
published token data for the brands shown, so the preview cannot promise
anything the files do not deliver.
"""
import io, json, os, sys, datetime, html

ROOT = r'C:\Users\MONAD_~1\AppData\Local\Temp\opencode\sites\everyonesdesign'
sys.path.insert(0, ROOT)
from build_packs import contrast_ratio  # noqa: E402

TOKENS = os.path.join(ROOT, 'tokens')
OUTDIR = os.path.join(ROOT, 'pro', 'preview')
BASE = 'https://everyonesdesign.pages.dev'
TODAY = datetime.date.today().isoformat()

SHOW = [
    ('linear.app', 'Linear'),
    ('vercel', 'Vercel'),
    ('notion', 'Notion'),
]


def load(bid):
    return json.load(io.open(os.path.join(TOKENS, bid + '.json'), encoding='utf-8'))


def is_hex(v):
    return isinstance(v, str) and len(v) == 7 and v.startswith('#')


def contrast_rows(data):
    rows = []
    for cname, v in data.get('component', {}).items():
        val = v.get('$value') or {}
        bg = val.get('background')
        fg = val.get('color')
        if not (is_hex(bg) and is_hex(fg)):
            continue
        ratio = contrast_ratio(fg, bg)
        grade = 'AAA' if ratio >= 7 else ('AA' if ratio >= 4.5 else 'AA large only')
        rows.append((cname, bg, fg, ratio, grade))
    rows.sort(key=lambda r: r[3])
    return rows


def grade_class(grade):
    return 'pass' if grade in ('AA', 'AAA') else 'fail'


def contrast_table(rows, limit=14):
    out = []
    for cname, bg, fg, ratio, grade in rows[:limit]:
        out.append(
            '<tr><td><code>%s</code></td>'
            '<td><span class="dot" style="background:%s"></span>%s</td>'
            '<td><span class="dot" style="background:%s"></span>%s</td>'
            '<td>%.2f:1</td><td><span class="grade %s">%s</span></td></tr>'
            % (html.escape(cname), bg, html.escape(bg), fg, html.escape(fg),
               ratio, grade_class(grade), html.escape(grade)))
    return '\n'.join(out)


def summary(rows):
    total = len(rows)
    aa = sum(1 for r in rows if r[4] in ('AA', 'AAA'))
    aaa = sum(1 for r in rows if r[4] == 'AAA')
    return total, aa, aaa


def all_pairs():
    """Every captured component pair across the whole library."""
    manifest = json.load(io.open(os.path.join(TOKENS, 'index.json'), encoding='utf-8'))
    out = []
    for b in manifest['brands']:
        data = load(b['id'])
        for cname, v in data.get('component', {}).items():
            val = v.get('$value') or {}
            bg, fg = val.get('background'), val.get('color')
            if not (is_hex(bg) and is_hex(fg)):
                continue
            ratio = contrast_ratio(fg, bg)
            grade = 'AAA' if ratio >= 7 else ('AA' if ratio >= 4.5 else 'AA large only')
            out.append((ratio, b['name'], cname, bg, fg, grade))
    out.sort(key=lambda r: r[0])
    return out


def global_table(pairs, limit=12):
    rows = []
    for ratio, brand, cname, bg, fg, grade in pairs[:limit]:
        rows.append(
            '<tr><td>%s</td><td><code>%s</code></td>'
            '<td><span class="dot" style="background:%s"></span>%s</td>'
            '<td><span class="dot" style="background:%s"></span>%s</td>'
            '<td>%.2f:1</td><td><span class="grade %s">%s</span></td></tr>'
            % (html.escape(brand), html.escape(cname), bg, html.escape(bg), fg,
               html.escape(fg), ratio, grade_class(grade), html.escape(grade)))
    return '\n'.join(rows)


def figma_sample(data, n=8):
    """A trimmed version of the Figma variables payload the packs ship."""
    items = []
    for i, (k, v) in enumerate(data.get('color', {}).items()):
        if i >= n:
            break
        val = v.get('$value')
        if not is_hex(val):
            continue
        items.append('      "%s": {\n        "type": "COLOR",\n        "value": "%s"\n      }' % (k, val))
    return '{\n  "collection": "Brand",\n  "modes": ["Light", "Dark"],\n  "variables": {\n%s\n  }\n}' % ',\n'.join(items)


def css_sample(data, n=3):
    out = []
    for i, (k, v) in enumerate(data.get('component', {}).items()):
        if i >= n:
            break
        val = v.get('$value') or {}
        bg = val.get('background')
        fg = val.get('color')
        if not (is_hex(bg) and is_hex(fg)):
            continue
        out.append('.ed-%s {\n  background: %s;\n  color: %s;\n  border-radius: %s;\n}'
                   % (k, bg, fg, val.get('borderRadius', '0px')))
    return '\n\n'.join(out)


def tailwind_sample(data):
    cols = [(k, v.get('$value')) for k, v in data.get('color', {}).items() if is_hex(v.get('$value'))]
    lines = []
    for k, v in cols[:6]:
        key = k if k.replace('-', '').isalnum() else '"%s"' % k
        lines.append("        '%s': '%s'," % (k, v))
    body = '\n'.join(lines)
    return ("const preset = {\n"
            "  theme: {\n"
            "    extend: {\n"
            "      colors: {\n%s\n      },\n"
            "    },\n"
            "  },\n"
            "};\n\n"
            "module.exports = preset;" % body)


PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Pro Pack Preview &mdash; What You Get for Every Brand | Everyone's Design</title>
<meta name="description" content="A real sample of a Pro design-system pack: the computed WCAG contrast report, the Figma variables payload, the Tailwind preset and the component CSS.">
<meta name="keywords" content="design system pack preview, figma variables, tailwind preset, react theme, wcag contrast report, design tokens pro">
<meta name="robots" content="index, follow">
<meta name="google-site-verification" content="90ObN9YY1jH6ZHRfL3tGx5HvKoHC8boT6jdFhbSe80s">
<meta name="naver-site-verification" content="67009018b9cb68ec475b6a00b2e74042cf8d007b">
<link rel="canonical" href="__BASE__/pro/preview/">
<link rel="alternate" hreflang="en" href="__BASE__/pro/preview/">
<link rel="alternate" hreflang="x-default" href="__BASE__/pro/preview/">
<meta property="og:type" content="website">
<meta property="og:title" content="Pro Pack Preview &mdash; What You Get for Every Brand">
<meta property="og:description" content="A real sample of a Pro design-system pack: the computed WCAG contrast report, the Figma variables payload, the Tailwind preset and the component CSS.">
<meta property="og:url" content="__BASE__/pro/preview/">
<meta property="og:site_name" content="Everyone's Design">
<meta property="og:image" content="__BASE__/og-image.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="Pro Pack Preview &mdash; What You Get for Every Brand">
<meta name="twitter:description" content="A real sample of a Pro design-system pack: the computed WCAG contrast report, the Figma variables payload, the Tailwind preset and the component CSS.">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-HR5F82LKBW"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}gtag('js',new Date());gtag('config','G-HR5F82LKBW');</script>
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-1955893232253258" crossorigin="anonymous"></script>
<style>
*{margin:0;padding:0;box-sizing:border-box}
:root{--bg:#0a0a0a;--text:#f5f5f7;--card:#141414;--card-border:#222;--muted:#8f8f8f;--soft:#86868b;--accent:#0071e3;--mono:ui-monospace,SFMono-Regular,"SF Mono",Menlo,Consolas,"Liberation Mono",monospace}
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
.lede{margin-top:14px;font-size:16px;color:var(--soft);max-width:780px;line-height:1.65}
.btns{display:flex;flex-wrap:wrap;gap:10px;margin-top:24px}
.cta{display:inline-flex;align-items:center;gap:8px;background:var(--accent);color:#fff;text-decoration:none;font-size:14px;font-weight:600;padding:12px 22px;border-radius:8px}
.cta:hover{filter:brightness(1.12)}
.cta.ghost{background:transparent;color:var(--soft);border:1px solid var(--card-border)}
.sec{margin:48px 0 8px}
.sec h2{font-size:21px;font-weight:650;letter-spacing:-.3px;margin-bottom:10px}
.sec>p{color:var(--soft);font-size:14px;line-height:1.7;max-width:800px}
.card{background:var(--card);border:1px solid var(--card-border);border-radius:16px;padding:24px 26px;margin-top:16px}
.card h3{font-size:17px;font-weight:650;margin-bottom:4px}
.card .cmeta{font-family:var(--mono);font-size:11.5px;color:var(--muted)}
table{width:100%;border-collapse:collapse;margin-top:16px;font-size:12.5px}
th,td{text-align:left;padding:8px 10px;border-bottom:1px solid var(--card-border);vertical-align:top}
th{color:var(--muted);font-weight:600;font-size:11.5px;text-transform:uppercase;letter-spacing:.06em}
td code{font-family:var(--mono);font-size:11.5px;color:var(--soft)}
.dot{display:inline-block;width:11px;height:11px;border-radius:3px;border:1px solid rgba(127,127,127,.35);margin-right:7px;vertical-align:-1px}
.grade{display:inline-block;font-size:11px;padding:2px 8px;border-radius:999px;border:1px solid}
.grade.pass{color:#7ee787;border-color:#2ea04326;background:#2ea0431a}
.grade.fail{color:#ff7b72;border-color:#f8514926;background:#f851491a}
.code{background:#0d0f12;border:1px solid var(--card-border);border-radius:12px;padding:18px 20px;overflow:auto;font-family:var(--mono);font-size:12px;line-height:1.7;color:#d6d9e0;margin-top:14px;white-space:pre}
.note{font-size:12px;color:var(--muted);margin-top:12px;line-height:1.6}
.note a{color:var(--soft)}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:16px;margin-top:18px}
footer{text-align:center;padding:26px;color:var(--muted);font-size:12px;border-top:1px solid var(--card-border);margin-top:40px}
footer a{color:#c7c7cf;text-decoration:underline;text-underline-offset:2px}
@media(max-width:640px){.topbar .rlinks{display:none}}
</style>
<meta name="google-adsense-account" content="ca-pub-1955893232253258">
</head>
<body>
<div class="topbar">
  <a href="/">&larr; Everyone's Design</a>
  <div class="rlinks">
    <a href="/packs/">Free packs</a>
    <a href="/tokens/">Token library</a>
    <a href="/api/">API</a>
    <a href="/pro/">Pro packs</a>
    <a href="/research/">Research</a>
    <a href="/about">About</a>
  </div>
</div>

<div class="wrap">
  <header class="hero">
    <span class="eyebrow">Pro pack preview &middot; updated __TODAY__</span>
    <h1>What a Pro pack actually contains</h1>
    <p class="lede">Not a description of a product - a sample of it. The tables and the code below are computed from the published token data of the brands shown, in the exact formats the Pro packs ship: the accessibility contrast report, the Figma variables payload, the Tailwind preset and the component CSS. Every one of the 76 brands gets the same treatment.</p>
    <div class="btns">
      <a class="cta" href="/contact?intent=pro-all">Pre-order the full set</a>
      <a class="cta ghost" href="/pro/">See what is included</a>
      <a class="cta ghost" href="/packs/">Four free samples first</a>
    </div>
  </header>

  <aside class="ad-slot" aria-label="advertisement" style="margin:30px 0;min-height:90px">
  <ins class="adsbygoogle" style="display:block" data-ad-client="ca-pub-1955893232253258" data-ad-slot="5567017715" data-ad-format="auto" data-full-width-responsive="true"></ins>
  <script>(adsbygoogle = window.adsbygoogle || []).push({});</script>
</aside>

  <section class="sec">
    <h2>1. The accessibility contrast report</h2>
    <p>The report is computed from the observed foreground and background of every captured component and graded against WCAG 2.1. It is the part of the research that has to be calculated, so it is the part a Pro pack adds. Across the whole library __PAIRS__ component pairs were computed; the tightest ones are listed first, because those are the ones that matter.</p>
    <div class="card">
      <h3>Tightest pairs across all 76 brands</h3>
      <p class="cmeta">__PAIRS__ pairs &middot; lowest __LOWEST__ &middot; __NPASS__ meet AA for normal text</p>
      <table><thead><tr><th>Brand</th><th>Component</th><th>Background</th><th>Foreground</th><th>Ratio</th><th>WCAG</th></tr></thead><tbody>__GLOBAL__</tbody></table>
    </div>
__CONTRAST_CARDS__
  </section>

  <section class="sec">
    <h2>2. The Figma variables payload</h2>
    <p>A Figma Variables API payload with one collection and a light and dark mode, ready to push into a file with <code>POST /v1/files/:key/variables/local</code>. The same file imports straight into the Tokens Studio plugin.</p>
    <div class="code">__FIGMA__</div>
  </section>

  <section class="sec">
    <h2>3. The Tailwind preset</h2>
    <p>A preset that extends the Tailwind theme with the brand palette, so <code>bg-primary</code> and <code>text-ink</code> resolve to the observed values instead of a hand-picked approximation.</p>
    <div class="code">__TAILWIND__</div>
  </section>

  <section class="sec">
    <h2>4. The component CSS</h2>
    <p>One class per captured component, so a team can take a single button or card instead of the whole library. The class names are the token names.</p>
    <div class="code">__CSS__</div>
  </section>

  <section class="sec">
    <h2>What else is in the pack</h2>
    <div class="grid">
      <div class="card"><h3>tokens.json</h3><p class="cmeta">Design Tokens (DTCG 2025.10)</p><p class="note">The full token set in the Community Group format, with the source and capture date recorded in the file.</p></div>
      <div class="card"><h3>tokens.css</h3><p class="cmeta">CSS custom properties</p><p class="note">The same values as <code>--ed-*</code> custom properties, ready to link.</p></div>
      <div class="card"><h3>theme.ts</h3><p class="cmeta">Typed React theme</p><p class="note">A TypeScript theme object with literal types, for use in React components.</p></div>
      <div class="card"><h3>style-dictionary.config.json</h3><p class="cmeta">Build pipeline</p><p class="note">A build config that turns the tokens into CSS, JS and platform output.</p></div>
      <div class="card"><h3>spec.md</h3><p class="cmeta">Written specification</p><p class="note">Colour, typography, radius, the full contrast report and the do/don't rules for that brand.</p></div>
      <div class="card"><h3>LICENSE.txt</h3><p class="cmeta">Commercial licence</p><p class="note">The files are MIT licensed; the Pro licence adds the commercial-use permission and the redistribution terms.</p></div>
    </div>
    <p class="note">The four free sample packs - <a href="/packs/apple/">Apple</a>, <a href="/packs/stripe/">Stripe</a>, <a href="/packs/spotify/">Spotify</a> and <a href="/packs/starbucks/">Starbucks</a> - have exactly these files, free and without an account. A Pro pack is the same ten files for any other brand.</p>
  </section>

  <section class="sec">
    <h2>Order it</h2>
    <p>One brand is $19, the complete set of 76 is $99. Checkout is open as a pre-order while the payment provider is being finalised: tell us the brand (or the full set) and we will send an invoice with the exact files and licence terms.</p>
    <div class="btns">
      <a class="cta" href="/contact?intent=pro-all">Pre-order the full set</a>
      <a class="cta ghost" href="/contact?intent=pro-single">Pre-order one brand</a>
      <a class="cta ghost" href="/advertise/">Sponsor the site</a>
    </div>
  </section>
</div>

<footer>
  <a href="/">Home</a> &middot; <a href="/packs/">Free packs</a> &middot; <a href="/tokens/">Token library</a> &middot; <a href="/api/">API</a> &middot; <a href="/pro/">Pro packs</a> &middot; <a href="/research/">Research</a> &middot; <a href="/about">About</a> &middot; <a href="/contact">Contact</a> &middot; <a href="/privacy">Privacy</a> &middot; <a href="/advertise/">Advertise</a>
</footer>
</body>
</html>
"""


def main():
    cards = []
    figma = None
    tailwind = None
    css = None
    pairs = all_pairs()
    npass = sum(1 for r in pairs if r[5] in ('AA', 'AAA'))
    for bid, name in SHOW:
        data = load(bid)
        rows = contrast_rows(data)
        total, aa, aaa = summary(rows)
        cards.append(
            '<div class="card"><h3>%s</h3>'
            '<p class="cmeta">%d component pairs &middot; %d meet AA &middot; %d meet AAA</p>'
            '<table><thead><tr><th>Component</th><th>Background</th><th>Foreground</th>'
            '<th>Ratio</th><th>WCAG</th></tr></thead><tbody>%s</tbody></table></div>'
            % (name, total, aa, aaa, contrast_table(rows)))
        if figma is None:
            figma = figma_sample(data)
            tailwind = tailwind_sample(data)
            css = css_sample(data)

    html_out = PAGE
    repl = {
        '__BASE__': BASE,
        '__TODAY__': TODAY,
        '__PAIRS__': '{:,}'.format(len(pairs)),
        '__LOWEST__': '%.2f:1' % pairs[0][0] if pairs else '-',
        '__NPASS__': str(npass),
        '__GLOBAL__': global_table(pairs),
        '__CONTRAST_CARDS__': '\n'.join(cards),
        '__FIGMA__': html.escape(figma),
        '__TAILWIND__': html.escape(tailwind),
        '__CSS__': html.escape(css),
    }
    for k, v in repl.items():
        html_out = html_out.replace(k, v)

    if not os.path.isdir(OUTDIR):
        os.makedirs(OUTDIR)
    out = os.path.join(OUTDIR, 'index.html')
    io.open(out, 'w', encoding='utf-8', newline='\n').write(html_out)
    print('wrote %s (%d bytes)' % (out, len(html_out.encode('utf-8'))))


if __name__ == '__main__':
    main()
