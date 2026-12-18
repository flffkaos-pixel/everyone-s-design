"""Generate the /research/ section from the real token data.

Every figure in the reports is computed from tokens/*.json, so the copy can
never drift away from the published data set.
"""
import collections, io, json, os, re, statistics

ROOT = r'C:\Users\MONAD_~1\AppData\Local\Temp\opencode\sites\everyonesdesign'
TOK = os.path.join(ROOT, 'tokens')
OUT = os.path.join(ROOT, 'research')
BASE = 'https://everyonesdesign.pages.dev'

# ---------------------------------------------------------------- data layer

home = io.open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
cat_map, cur = {}, None
for m in re.finditer(r'<h2[^>]*>([^<]+)</h2>|<a class="card" href="companies/([^"]+)"', home):
    if m.group(1):
        cur = m.group(1).strip()
    elif m.group(2):
        cat_map[m.group(2)] = cur


def hex_of(node):
    v = node.get('$value')
    if isinstance(v, str):
        return v
    if isinstance(v, dict) and isinstance(v.get('value'), str):
        return v['value']
    return None


def hsl(h):
    s = h.lstrip('#')
    if len(s) == 3:
        s = ''.join(c * 2 for c in s)
    r, g, b = [int(s[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    mx, mn = max(r, g, b), min(r, g, b)
    l = (mx + mn) / 2
    if mx == mn:
        return 0.0, 0.0, l
    d = mx - mn
    sat = d / (2 - mx - mn) if l > 0.5 else d / (mx + mn)
    if mx == r:
        hd = ((g - b) / d) % 6
    elif mx == g:
        hd = (b - r) / d + 2
    else:
        hd = (r - g) / d + 4
    return hd * 60, sat, l


def hue_bucket(h):
    if h < 20 or h >= 330:
        return 'red'
    if h < 50:
        return 'orange'
    if h < 75:
        return 'yellow'
    if h < 165:
        return 'green'
    if h < 200:
        return 'cyan'
    if h < 255:
        return 'blue'
    if h < 290:
        return 'violet'
    return 'pink'


B = []
for fn in sorted(os.listdir(TOK)):
    if not fn.endswith('.json') or fn == 'index.json':
        continue
    slug = fn[:-5]
    d = json.load(io.open(os.path.join(TOK, fn), encoding='utf-8'))
    colors = {}
    for name, node in (d.get('color') or {}).items():
        if isinstance(node, dict):
            hx = hex_of(node)
            if isinstance(hx, str) and re.match(r'^#[0-9a-f]{3,8}$', hx, re.I):
                colors[name] = hx.lower()
    radii = []
    for name, node in (d.get('radius') or {}).items():
        if isinstance(node, dict) and isinstance(node.get('$value'), str):
            m = re.match(r'([\d.]+)px', node['$value'])
            if m:
                radii.append((name, float(m.group(1))))
    types = [n['$value'] for n in (d.get('typography') or {}).values()
             if isinstance(n, dict) and isinstance(n.get('$value'), dict)]
    B.append({'id': slug, 'label': d.get('name', slug), 'cat': cat_map.get(slug, 'Other'),
              'colors': colors, 'radii': radii, 'types': types,
              'n_colors': len(colors), 'n_types': len(types),
              'n_comps': len(d.get('component') or {}), 'n_radius': len(radii)})

by_id = {b['id']: b for b in B}
N = len(B)
TOT_COLORS = sum(b['n_colors'] for b in B)
TOT_TYPES = sum(b['n_types'] for b in B)
TOT_COMPS = sum(b['n_comps'] for b in B)
TOT_RADIUS = sum(b['n_radius'] for b in B)

hex_brands = collections.defaultdict(set)
for b in B:
    for hx in set(b['colors'].values()):
        hex_brands[hx].add(b['id'])
top_hex = sorted(hex_brands.items(), key=lambda kv: (-len(kv[1]), kv[0]))

sizes = [b['n_colors'] for b in B]
biggest = sorted(B, key=lambda b: -b['n_colors'])
smallest = sorted(B, key=lambda b: b['n_colors'])

DARK = []
for b in B:
    canvas = None
    for key in ('canvas', 'background', 'bg', 'surface'):
        for n, hx in b['colors'].items():
            if n == key or n.endswith('-' + key):
                canvas = hx
                break
        if canvas:
            break
    if canvas is None:
        canvas = '#ffffff'
    if hsl(canvas)[2] <= 0.5:
        DARK.append(b)
LIGHT = [b for b in B if b not in DARK]

accent_rows = []
for b in B:
    best, s_best = None, -1
    for name, hx in b['colors'].items():
        h, s, l = hsl(hx)
        if 0.08 < l < 0.92 and s > s_best:
            best, s_best = hx, s
    if best:
        h, s, l = hsl(best)
        accent_rows.append({'label': b['label'], 'id': b['id'], 'hex': best,
                            'sat': s, 'hue': h, 'bucket': hue_bucket(h), 'cat': b['cat']})
hues = collections.Counter(r['bucket'] for r in accent_rows)
fully_sat = [r for r in accent_rows if r['sat'] >= 0.995]
desat = [r for r in accent_rows if r['sat'] < 0.3]

neutral_tokens = sum(1 for b in B for hx in b['colors'].values() if hsl(hx)[1] < 0.12)

radius_pill = [b for b in B if any(r >= 900 for _, r in b['radii'])]
radius_flat = [b for b in B if not any(r > 4 for _, r in b['radii'])]
max_radius = max((max([r for _, r in b['radii']] or [0]) for b in B))

fams = collections.Counter()
for b in B:
    for t in b['types']:
        f = str(t.get('fontFamily', ''))
        if f:
            fams[f] += 1
inter_brands = [b for b in B if any('inter' in str(t.get('fontFamily', '')).lower() for t in b['types'])]
mono_brands = [b for b in B if any('mono' in str(t.get('fontFamily', '')).lower() for t in b['types'])]
non_system = [b for b in B if b['types'] and not all(
    re.search(r'sans-serif|system-ui|-apple-system', str(t.get('fontFamily', '')))
    for t in b['types'])]
no_type = [b for b in B if b['n_types'] == 0]

weights = collections.Counter()
sizes_px = []
lhs = []
for b in B:
    for t in b['types']:
        try:
            weights[int(t['fontWeight'])] += 1
        except Exception:
            pass
        m = re.match(r'([\d.]+)px', str(t.get('fontSize', '')))
        if m:
            sizes_px.append(float(m.group(1)))
        try:
            lhs.append(float(t.get('lineHeight')))
        except Exception:
            pass

comp_groups = collections.Counter()
comp_sem = collections.Counter()
for b in B:
    keys = list((json.load(io.open(os.path.join(TOK, b['id'] + '.json'), encoding='utf-8'))
                 .get('component') or {}).keys())
    for name in keys:
        comp_groups[name] += 1
    # Brand level coverage, counted on the component itself and not on one
    # exact token name: a brand whose primary button is called
    # button-primary-pill still ships a primary button.
    if any('button' in k and 'primary' in k for k in keys):
        comp_sem['primary-button'] += 1
    if any('input' in k or 'field' in k for k in keys):
        comp_sem['input'] += 1
    if any('button' in k and 'disabled' in k for k in keys):
        comp_sem['primary-button-disabled'] += 1
    if any('input' in k and 'focus' in k for k in keys):
        comp_sem['input-focused'] += 1

cats = collections.defaultdict(list)
for b in B:
    cats[b['cat']].append(b)

# overlap between the four free registry brands
def palette(bid):
    return set(by_id[bid]['colors'].values())


reg = ['apple', 'stripe', 'spotify', 'starbucks']
overlaps = []
for i in range(len(reg)):
    for j in range(i + 1, len(reg)):
        A, Bset = palette(reg[i]), palette(reg[j])
        overlaps.append((by_id[reg[i]]['label'], by_id[reg[j]]['label'], len(A & Bset), len(A), len(Bset)))

# ------------------------------------------------------------------- helpers


def sw(hexv):
    return '<span class="sw"><i style="background:%s"></i><code>%s</code></span>' % (hexv, hexv)


def table(headers, rows, cls=''):
    h = ''.join('<th>%s</th>' % x for x in headers)
    body = ''
    for r in rows:
        body += '<tr>' + ''.join('<td>%s</td>' % c for c in r) + '</tr>'
    return '<div class="tablewrap"><table class="%s"><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (cls, h, body)


CSS = """
:root{color-scheme:dark;--bg:#0a0a0a;--text:#f5f5f7;--card:#141414;--card-border:#222;--muted:#555;--soft:#86868b;--btn-border:#333;--btn-active-bg:#ffffff;--btn-active-color:#000000;--footer-border:#222;--h2-border:#222;--surface:#141414;--accent:#0071e3;--mono:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace}
body.light{color-scheme:light;--bg:#ffffff;--text:#1d1d1f;--card:#f5f5f7;--card-border:#e5e5e5;--muted:#999;--soft:#6e6e73;--btn-border:#d2d2d7;--btn-active-bg:#0071e3;--btn-active-color:#ffffff;--footer-border:#e5e5e5;--h2-border:#e5e5e5;--surface:#f5f5f7}
*{margin:0;padding:0;box-sizing:border-box}
body{font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif;background:var(--bg);color:var(--text);line-height:1.7;transition:background .2s,color .2s}
.topbar{position:sticky;top:0;z-index:100;background:var(--bg);border-bottom:1px solid var(--footer-border);padding:0 24px;height:48px;display:flex;align-items:center;justify-content:space-between}
.topbar a{color:var(--soft);text-decoration:none;font-size:13px}
.topbar a:hover{color:var(--text)}
.topnav{display:flex;gap:16px;font-size:13px}
.theme-btn{background:transparent;border:1px solid var(--btn-border);color:var(--soft);border-radius:6px;padding:4px 10px;font-size:12px;cursor:pointer;font-family:inherit}
.container{max-width:780px;margin:0 auto;padding:3rem 24px}
.badge{background:var(--card);border:1px solid var(--card-border);color:var(--soft);padding:4px 12px;border-radius:20px;font-size:.75rem;display:inline-block;margin-bottom:1rem;font-family:var(--mono)}
h1{font-size:2.05rem;font-weight:700;letter-spacing:-.7px;margin-bottom:.6rem;line-height:1.2}
.lead{color:var(--soft);margin-bottom:1.6rem;font-size:16px}
.meta{color:var(--muted);font-size:13px;margin-bottom:2rem;font-family:var(--mono)}
h2{font-size:1.22rem;font-weight:650;margin:2.4rem 0 .8rem;padding-bottom:.5rem;border-bottom:1px solid var(--h2-border);letter-spacing:-.2px}
h3{font-size:1rem;font-weight:650;margin:1.6rem 0 .5rem;color:var(--text)}
p{margin-bottom:1rem;font-size:15.5px;color:var(--soft)}
strong{color:var(--text)}
a{color:var(--soft)}
section{margin-bottom:1.2rem}
.hl{background:var(--surface);padding:1.3rem 1.5rem;border-radius:12px;border-left:3px solid var(--accent);margin:1.6rem 0}
.hl p{margin-bottom:.6rem}
.hl p:last-child{margin-bottom:0}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:10px;margin:1.8rem 0}
.kpi{background:var(--card);border:1px solid var(--card-border);border-radius:12px;padding:14px 16px}
.kpi b{display:block;font-size:1.55rem;font-weight:700;letter-spacing:-.5px}
.kpi span{font-size:12px;color:var(--muted);font-family:var(--mono)}
.tablewrap{overflow-x:auto;margin:1.4rem 0}
table{width:100%;border-collapse:collapse;background:var(--card);border:1px solid var(--card-border);border-radius:12px;overflow:hidden}
th,td{border-bottom:1px solid var(--card-border);padding:9px 12px;text-align:left;font-size:.88rem;vertical-align:top}
th{background:var(--surface);color:var(--text);font-weight:600;font-size:.78rem;letter-spacing:.03em}
td{color:var(--soft)}
tbody tr:last-child td{border-bottom:0}
td b{color:var(--text)}
.sw{display:inline-flex;align-items:center;gap:7px;font-family:var(--mono);font-size:.78rem}
.sw i{width:13px;height:13px;border-radius:4px;display:inline-block;border:1px solid rgba(127,127,127,.35);flex:none}
code{font-family:var(--mono);font-size:.82em;color:var(--text)}
ul{margin:0 0 1rem 1.1rem;color:var(--soft);font-size:15.5px}
li{margin-bottom:.45rem}
.note{font-size:13.5px;color:var(--muted)}
.btn{display:inline-block;padding:9px 20px;background:var(--btn-active-bg);color:var(--btn-active-color);text-decoration:none;border-radius:8px;margin:1.5rem 8px 0 0;font-weight:600;font-size:13px;border:1px solid var(--btn-active-bg)}
.related{border-top:1px solid var(--h2-border);margin-top:2.5rem;padding-top:1.2rem}
.related a{display:block;padding:10px 0;border-bottom:1px solid var(--h2-border);text-decoration:none;font-size:14px;color:var(--soft)}
.related a:hover{color:var(--text)}
nav.back{margin-top:2rem;font-size:14px}
nav.back a{color:var(--soft);text-decoration:none;margin-right:14px}
nav.back a:hover{color:var(--text)}
footer{text-align:center;padding:24px;color:var(--muted);font-size:12px;border-top:1px solid var(--footer-border);margin-top:2rem}
footer a{color:var(--soft)}
footer a:hover{color:var(--text)}
@media(max-width:640px){h1{font-size:1.6rem}.container{padding:2rem 18px}}
"""


def fill(tpl, mapping):
    """Fill %(key)s / %(key)d placeholders without choking on literal % in prose."""
    tpl = re.sub(r'%\((\w+)\)[sd]', lambda m: '${%s}' % m.group(1), tpl)
    tpl = re.sub(r'\$\{(\w+)\}', lambda m: str(mapping[m.group(1)]), tpl)
    return tpl.replace('%%', '%')


def kpis(items):
    out = '<div class="kpis">'
    for v, l in items:
        out += '<div class="kpi"><b>%s</b><span>%s</span></div>' % (v, l)
    return out + '</div>'


def article_jsonld(title, desc, url, date_pub, date_mod):
    return """<script type="application/ld+json">
{
 "@context": "https://schema.org",
 "@type": "Article",
 "headline": "%s",
 "description": "%s",
 "url": "%s",
 "image": "%s/og-image.png",
 "inLanguage": "en",
 "datePublished": "%s",
 "dateModified": "%s",
 "wordCount": %d,
 "author": {"@type": "Organization", "name": "Everyone's Design", "url": "%s/"},
 "publisher": {"@type": "Organization", "name": "Everyone's Design", "url": "%s/",
   "logo": {"@type": "ImageObject", "url": "%s/icon.png"}},
 "mainEntityOfPage": {"@type": "WebPage", "@id": "%s"},
 "isPartOf": {"@type": "WebSite", "name": "Everyone's Design", "url": "%s/"}
}
</script>""" % (title, desc, url, BASE, date_pub, date_mod, 0, BASE, BASE, BASE, url, BASE)


def breadcrumb_jsonld(name, url):
    return """<script type="application/ld+json">
{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
 {"@type":"ListItem","position":1,"name":"Everyone's Design","item":"%s/"},
 {"@type":"ListItem","position":2,"name":"Research","item":"%s/research/"},
 {"@type":"ListItem","position":3,"name":"%s","item":"%s"}]}
</script>""" % (BASE, BASE, name, url)


def page(slug, title, desc, badge, body, date_pub='2026-08-10', date_mod='2026-12-15',
         extra_head='', related=''):
    url = '%s/research/%s' % (BASE, slug)
    jl = article_jsonld(title, desc.replace('"', "'"), url, date_pub, date_mod)
    jl = jl.replace('"wordCount": 0,', '')
    html = fill("""<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>%(title)s | Everyone's Design</title>
<meta name="description" content="%(desc)s">
<meta name="robots" content="index,follow,max-snippet:-1">
<link rel="canonical" href="%(url)s">
<meta property="og:type" content="article">
<meta property="og:title" content="%(title)s">
<meta property="og:description" content="%(desc)s">
<meta property="og:url" content="%(url)s">
<meta property="og:site_name" content="Everyone's Design">
<meta property="og:locale" content="en_US">
<meta property="og:image" content="%(base)s/og-image.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="%(title)s">
<meta name="twitter:description" content="%(desc)s">
<meta name="theme-color" content="#0a0a0a">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png">
<link rel="icon" type="image/png" sizes="192x192" href="/favicon-192.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-1955893232253258" crossorigin="anonymous"></script>
<meta name="google-adsense-account" content="ca-pub-1955893232253258">
<style>%(css)s</style>
%(jl)s
%(crumb)s
%(extra_head)s
</head><body>
<nav class="topbar"><a href="/">&larr; Everyone's Design</a><div class="topnav"><a href="/research/">Research</a><a href="/tokens/">Tokens</a><a href="/compare/">Compare</a></div><button class="theme-btn" id="themeToggle" aria-label="Toggle theme">&#127769;</button></nav>
<main class="container"><article>
<span class="badge">%(badge)s</span>
<h1>%(title)s</h1>
<p class="lead">%(lead)s</p>
%(body)s
%(related)s
<p style="margin-top:1.6rem"><a href="/" class="btn" style="margin-right:8px">Main site</a><a href="/research/" class="btn" style="margin-right:8px">All reports</a></p>
</article>
<aside class="ad-slot" aria-label="advertisement" style="margin:30px 0;min-height:90px">
  <ins class="adsbygoogle" style="display:block" data-ad-client="ca-pub-1955893232253258" data-ad-slot="5567017715" data-ad-format="auto" data-full-width-responsive="true"></ins>
  <script>(adsbygoogle = window.adsbygoogle || []).push({});</script>
</aside>
</main>
<footer>&copy; 2026 Everyone's Design &middot; <a href="/">Home</a> &middot; <a href="/tokens/">Token library</a> &middot; <a href="/compare/">Compare brands</a> &middot; <a href="/research/">Research</a> &middot; <a href="/about">About</a> &middot; <a href="/contact">Contact</a> &middot; <a href="/privacy">Privacy</a></footer>
<script>(function(){var t=localStorage.getItem('theme')||'dark';if(t==='light')document.body.classList.add('light');var b=document.getElementById('themeToggle');if(b){b.textContent=t==='light'?'&#9728;':'&#127769;';b.addEventListener('click',function(){var l=document.body.classList.toggle('light');localStorage.setItem('theme',l?'light':'dark');b.textContent=l?'&#9728;':'&#127769;';});}})();</script>
</body></html>""", {
        'title': title, 'desc': desc, 'url': url, 'base': BASE, 'css': CSS,
        'jl': jl, 'crumb': breadcrumb_jsonld(title.replace(' | Everyone\'s Design', ''), url),
        'badge': badge, 'lead': body['lead'], 'body': body['html'],
        'related': body.get('related', ''), 'extra_head': extra_head,
    })
    path = os.path.join(OUT, slug + '.html') if slug != 'index' else os.path.join(OUT, 'index.html')
    io.open(path, 'w', encoding='utf-8', newline='\n').write(html)
    words = len(re.sub(r'<[^>]+>', ' ', body['html']).split())
    print('wrote %-36s %6d words  %6d bytes' % (os.path.basename(path), words, len(html)))
    return words
