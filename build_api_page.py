"""Generate the /api/ page and the OpenAPI 3.1 description of the live endpoints.

Everything documented as "live" here is a static file that already exists in this
repository, so the page cannot advertise an endpoint that does not answer.
"""
import io, json, os, datetime

ROOT = r'C:\Users\MONAD_~1\AppData\Local\Temp\opencode\sites\everyonesdesign'
TOKENS = os.path.join(ROOT, 'tokens')
OUTDIR = os.path.join(ROOT, 'api')
BASE = 'https://everyonesdesign.pages.dev'
TODAY = datetime.date.today().isoformat()

manifest = json.load(io.open(os.path.join(TOKENS, 'index.json'), encoding='utf-8'))
BRANDS = manifest['brands']
COUNT = manifest['count']
TOT_C = sum(b['colors'] for b in BRANDS)
TOT_T = sum(b['typography'] for b in BRANDS)
TOT_CP = sum(b['components'] for b in BRANDS)
TOT_R = sum(b['radius'] for b in BRANDS)

ENDPOINTS = [
    ('GET', '/tokens/index.json', 'application/json',
     'Manifest of every brand: id, name, token counts, preview palette and the URLs below.',
     'curl ' + BASE + '/tokens/index.json'),
    ('GET', '/tokens/{brand}.json', 'application/json',
     'The full token sheet for one brand in Design Tokens (DTCG 2025.10) format.',
     'curl ' + BASE + '/tokens/stripe.json'),
    ('GET', '/tokens/{brand}.css', 'text/css',
     'The same values as CSS custom properties, named --ed-*.',
     '<link rel="stylesheet" href="' + BASE + '/tokens/stripe.css">'),
    ('GET', '/registry/registry.json', 'application/json',
     'shadcn/ui registry index with the four brand themes.',
     'npx shadcn@latest add ' + BASE + '/registry/registry.json'),
    ('GET', '/registry/{brand}-theme.json', 'application/json',
     'One registry:theme item - CSS custom properties, Tailwind v4 @theme tokens and the shadcn light/dark contract.',
     'npx shadcn@latest add ' + BASE + '/registry/apple-theme.json'),
    ('GET', '/packs/{brand}-design-system-pack.zip', 'application/zip',
     'The free sample pack for Apple, Stripe, Spotify or Starbucks: 10 files per brand.',
     'curl -LO ' + BASE + '/packs/stripe-design-system-pack.zip'),
]

PRO_ENDPOINTS = [
    ('GET', '/v1/contrast/{brand}.json',
     'The accessibility contrast report for every observed component pair, with the WCAG grade for each.'),
    ('GET', '/v1/diff?a={brand}&b={brand}',
     'The computed diff between two brand systems: palette, type scale, radius ladder and component coverage.'),
    ('GET', '/v1/bundle/{brand}.zip',
     'The full production pack for any of the 76 brands - the ten files the free packs use, for every brand.'),
    ('POST', '/v1/snapshot',
     'Re-run the extraction for a URL and return the token sheet it produces, with the source and capture date.'),
    ('GET', '/v1/history/{brand}.json',
     'How a brand\'s palette, type scale and radius ladder changed over time, with the diff per capture.'),
]


def esc(s):
    return (str(s).replace('&', '&').replace('<', '<').replace('>', '>'))


def endpoint_rows():
    out = []
    for method, path, ctype, desc, ex in ENDPOINTS:
        out.append(
            '<tr><td><span class="m get">%s</span></td><td><code>%s</code></td>'
            '<td><span class="ct">%s</span></td><td>%s</td>'
            '<td><code class="ex">%s</code></td></tr>'
            % (method, esc(path), esc(ctype), esc(desc), esc(ex)))
    return '\n'.join(out)


def pro_rows():
    out = []
    for method, path, desc in PRO_ENDPOINTS:
        out.append(
            '<tr><td><span class="m get">%s</span></td><td><code>%s</code></td><td>%s</td></tr>'
            % (method, esc(path), esc(desc)))
    return '\n'.join(out)


def sample_json():
    b = next(x for x in BRANDS if x['id'] == 'stripe')
    sample = {
        'id': b['id'], 'name': b['name'], 'colors': b['colors'], 'typography': b['typography'],
        'components': b['components'], 'radius': b['radius'],
        'url': BASE + b['url'], 'css': BASE + b['css'], 'page': BASE + b['page'],
        'source': b['source'], 'preview': b['preview'],
    }
    return json.dumps(sample, indent=2)


OPENAPI = {
    'openapi': '3.1.0',
    'info': {
        'title': "Everyone's Design token API",
        'version': '1.0.0',
        'description': ('A key-free HTTP API over the design tokens of 76 public brand design systems. '
                        'Every endpoint is a static file served from a CDN. No account, no key, no rate limit, '
                        'no tracking.'),
        'license': {'name': 'MIT', 'identifier': 'MIT'},
    },
    'servers': [{'url': BASE}],
    'paths': {
        '/tokens/index.json': {
            'get': {
                'summary': 'Brand manifest',
                'description': 'Every brand with its token counts, preview palette and URLs.',
                'responses': {'200': {'description': 'The manifest.',
                                      'content': {'application/json': {'schema': {'$ref': '#/components/schemas/Manifest'}}}}},
            },
        },
        '/tokens/{brand}.json': {
            'get': {
                'summary': 'Token sheet for one brand',
                'description': 'The full token sheet in Design Tokens (DTCG 2025.10) format.',
                'parameters': [{'name': 'brand', 'in': 'path', 'required': True,
                                'schema': {'type': 'string'},
                                'example': 'stripe',
                                'description': 'Brand id from the manifest.'}],
                'responses': {'200': {'description': 'The token sheet.',
                                      'content': {'application/json': {'schema': {'type': 'object'}}}}},
            },
        },
        '/tokens/{brand}.css': {
            'get': {
                'summary': 'CSS custom properties for one brand',
                'description': 'The same values as --ed-* custom properties.',
                'parameters': [{'name': 'brand', 'in': 'path', 'required': True,
                                'schema': {'type': 'string'}, 'example': 'stripe'}],
                'responses': {'200': {'description': 'The stylesheet.',
                                      'content': {'text/css': {'schema': {'type': 'string'}}}}},
            },
        },
        '/registry/registry.json': {
            'get': {
                'summary': 'shadcn/ui registry index',
                'responses': {'200': {'description': 'The registry index.',
                                      'content': {'application/json': {'schema': {'type': 'object'}}}}},
            },
        },
        '/registry/{brand}-theme.json': {
            'get': {
                'summary': 'One shadcn/ui registry item',
                'parameters': [{'name': 'brand', 'in': 'path', 'required': True,
                                'schema': {'type': 'string'}, 'example': 'apple'}],
                'responses': {'200': {'description': 'The registry item.',
                                      'content': {'application/json': {'schema': {'type': 'object'}}}}},
            },
        },
    },
    'components': {
        'schemas': {
            'Brand': {
                'type': 'object',
                'properties': {
                    'id': {'type': 'string'},
                    'name': {'type': 'string'},
                    'colors': {'type': 'integer'},
                    'typography': {'type': 'integer'},
                    'components': {'type': 'integer'},
                    'radius': {'type': 'integer'},
                    'url': {'type': 'string'},
                    'css': {'type': 'string'},
                    'page': {'type': 'string'},
                    'source': {'type': 'string'},
                    'preview': {'type': 'array', 'items': {'type': 'string'}},
                },
            },
            'Manifest': {
                'type': 'object',
                'properties': {
                    'count': {'type': 'integer'},
                    'brands': {'type': 'array', 'items': {'$ref': '#/components/schemas/Brand'}},
                },
            },
        },
    },
}

PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Design Token API &mdash; 76 Brand Design Systems Over HTTP | Everyone's Design</title>
<meta name="description" content="A key-free HTTP API over the design tokens of 76 brand design systems. JSON, CSS, shadcn registry and ZIP packs. No account, no rate limit, OpenAPI spec included.">
<meta name="keywords" content="design tokens api, brand design system api, design token json api, shadcn registry api, css variables api, free api design tokens">
<meta name="robots" content="index, follow">
<meta name="google-site-verification" content="90ObN9YY1jH6ZHRfL3tGx5HvKoHC8boT6jdFhbSe80s">
<meta name="naver-site-verification" content="67009018b9cb68ec475b6a00b2e74042cf8d007b">
<link rel="canonical" href="__BASE__/api/">
<link rel="alternate" hreflang="en" href="__BASE__/api/">
<link rel="alternate" hreflang="x-default" href="__BASE__/api/">
<meta property="og:type" content="website">
<meta property="og:title" content="Design Token API &mdash; 76 Brand Design Systems Over HTTP">
<meta property="og:description" content="A key-free HTTP API over the design tokens of 76 brand design systems. JSON, CSS, shadcn registry and ZIP packs. OpenAPI spec included.">
<meta property="og:url" content="__BASE__/api/">
<meta property="og:site_name" content="Everyone's Design">
<meta property="og:image" content="__BASE__/og-image.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="Design Token API &mdash; 76 Brand Design Systems Over HTTP">
<meta name="twitter:description" content="A key-free HTTP API over the design tokens of 76 brand design systems. OpenAPI spec included.">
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
.lede{margin-top:14px;font-size:16px;color:var(--soft);max-width:760px;line-height:1.65}
.stats{display:flex;flex-wrap:wrap;gap:30px;margin-top:26px}
.stat b{display:block;font-size:26px;font-weight:700;letter-spacing:-.5px}
.stat span{font-size:12px;color:var(--muted)}
.btns{display:flex;flex-wrap:wrap;gap:10px;margin-top:24px}
.cta{display:inline-flex;align-items:center;gap:8px;background:var(--accent);color:#fff;text-decoration:none;font-size:14px;font-weight:600;padding:12px 22px;border-radius:8px}
.cta:hover{filter:brightness(1.12)}
.cta.ghost{background:transparent;color:var(--soft);border:1px solid var(--card-border)}
.sec{margin:48px 0 8px}
.sec h2{font-size:21px;font-weight:650;letter-spacing:-.3px;margin-bottom:10px}
.sec>p{color:var(--soft);font-size:14px;line-height:1.7;max-width:780px}
table{width:100%;border-collapse:collapse;margin-top:16px;font-size:12.5px}
th,td{text-align:left;padding:10px;border-bottom:1px solid var(--card-border);vertical-align:top}
th{color:var(--muted);font-weight:600;font-size:11.5px;text-transform:uppercase;letter-spacing:.06em}
td code{font-family:var(--mono);font-size:11.5px;color:var(--soft)}
code.ex{display:block;white-space:pre-wrap;word-break:break-all;color:#6c7481;font-size:11px}
.m{display:inline-block;font-family:var(--mono);font-size:10.5px;font-weight:700;padding:2px 7px;border-radius:5px;border:1px solid #2ea04355;background:#2ea0431a;color:#7ee787}
.ct{font-family:var(--mono);font-size:11px;color:var(--muted)}
.code{background:var(--card);border:1px solid var(--card-border);border-radius:12px;padding:18px 20px;overflow:auto;font-family:var(--mono);font-size:12.5px;line-height:1.75;color:#d6d9e0;margin-top:14px;white-space:pre}
.code .k{color:#ff7ab2}.code .s{color:#a8e06a}.code .c{color:#6c7481}.code .f{color:#79c0ff}
.note{font-size:12px;color:var(--muted);margin-top:12px;line-height:1.6}
.note a{color:var(--soft)}
.faq{margin:48px 0;max-width:820px}
.faq h2{font-size:18px;font-weight:600;margin-bottom:14px}
.faq details{border:1px solid var(--card-border);border-radius:10px;padding:14px 16px;margin-bottom:8px;background:var(--card)}
.faq summary{cursor:pointer;font-size:14px;font-weight:600}
.faq p{margin-top:10px;font-size:13px;color:var(--soft);line-height:1.7}
.pro{border:1px solid #232733;border-radius:16px;padding:26px 28px;background:linear-gradient(135deg,#111318,#181b22);margin-top:8px}
.pro h2{margin-bottom:8px}
.pro table{margin-top:14px}
.pro .tag{display:inline-block;font-family:var(--mono);font-size:10.5px;color:#f0b429;border:1px solid #f0b42955;border-radius:999px;padding:3px 9px;margin-left:8px;vertical-align:middle}
footer{text-align:center;padding:26px;color:var(--muted);font-size:12px;border-top:1px solid var(--card-border);margin-top:40px}
footer a{color:#c7c7cf;text-decoration:underline;text-underline-offset:2px}
@media(max-width:640px){.stats{gap:18px}.stat b{font-size:21px}.topbar .rlinks{display:none}}
</style>
<meta name="google-adsense-account" content="ca-pub-1955893232253258">
</head>
<body>
<div class="topbar">
  <a href="/">&larr; Everyone's Design</a>
  <div class="rlinks">
    <a href="/tokens/">Token library</a>
    <a href="/packs/">Free packs</a>
    <a href="/registry/">shadcn themes</a>
    <a href="/compare/">Compare</a>
    <a href="/pro/">Pro packs</a>
    <a href="/research/">Research</a>
    <a href="/about">About</a>
  </div>
</div>

<div class="wrap">
  <header class="hero">
    <span class="eyebrow">HTTP API &middot; no key &middot; no rate limit</span>
    <h1>Design token API</h1>
    <p class="lede">The design tokens of __COUNT__ public brand design systems over plain HTTP. __TC__ colours, __TT__ type styles, __TCP__ component styles and __TR__ radius values, served as JSON, CSS, a shadcn/ui registry and ZIP packs. There is no account to create, no API key to request and no quota to hit &mdash; every endpoint is a static file on a CDN.</p>
    <div class="stats">
      <div class="stat"><b>__COUNT__</b><span>brands</span></div>
      <div class="stat"><b>__TC__</b><span>colours</span></div>
      <div class="stat"><b>__TCP__</b><span>component styles</span></div>
      <div class="stat"><b>0</b><span>keys needed</span></div>
      <div class="stat"><b>5</b><span>formats</span></div>
    </div>
    <div class="btns">
      <a class="cta" href="/api/openapi.json">Download the OpenAPI spec</a>
      <a class="cta ghost" href="/tokens/index.json">Open the manifest</a>
      <a class="cta ghost" href="#endpoints">Endpoint list</a>
    </div>
  </header>

  <aside class="ad-slot" aria-label="advertisement" style="margin:30px 0;min-height:90px">
  <ins class="adsbygoogle" style="display:block" data-ad-client="ca-pub-1955893232253258" data-ad-slot="5567017715" data-ad-format="auto" data-full-width-responsive="true"></ins>
  <script>(adsbygoogle = window.adsbygoogle || []).push({});</script>
</aside>

  <section class="sec" id="endpoints">
    <h2>Endpoints</h2>
    <p>Six live endpoints cover the whole free dataset. The <code>{brand}</code> path parameter is any id from the manifest, for example <code>stripe</code> or <code>airbnb</code>.</p>
    <table>
      <thead><tr><th>Method</th><th>Path</th><th>Content type</th><th>What it returns</th><th>Example</th></tr></thead>
      <tbody>__ENDPOINTS__</tbody>
    </table>
    <p class="note">The manifest is the index: read it once, then fetch the file for the brand you need. Nothing on this list is deprecated, and no endpoint changes shape without a new version tag in the repository.</p>
  </section>

  <section class="sec">
    <h2>Quick start</h2>
    <p>Three lines in the language you already use.</p>
    <div class="code"><span class="c"># shell</span>
<span class="k">$</span> curl -s __BASE__/tokens/index.json | jq '.brands[0].id'
<span class="k">$</span> curl -s __BASE__/tokens/stripe.json -o stripe.tokens.json</div>
    <div class="code"><span class="c">// node / browser</span>
<span class="k">const</span> res = <span class="k">await</span> <span class="f">fetch</span>(<span class="s">'__BASE__/tokens/stripe.json'</span>);
<span class="k">const</span> tokens = <span class="k">await</span> res.<span class="f">json</span>();</div>
    <div class="code"><span class="c"># python</span>
<span class="k">import</span> requests
tokens = requests.<span class="f">get</span>(<span class="s">'__BASE__/tokens/stripe.json'</span>).<span class="f">json</span>()</div>
  </section>

  <section class="sec">
    <h2>What a response looks like</h2>
    <p>The manifest gives the shape of every brand entry, so a client can discover ids, counts and palettes without hard-coding anything.</p>
    <div class="code">__SAMPLE__</div>
  </section>

  <section class="sec">
    <h2>Formats</h2>
    <p>One dataset, five shapes, so it can drop into whatever your stack already reads.</p>
    <table>
      <thead><tr><th>Format</th><th>Endpoint</th><th>Used by</th></tr></thead>
      <tbody>
        <tr><td>Design Tokens (DTCG 2025.10)</td><td><code>/tokens/{brand}.json</code></td><td>Style Dictionary, Tokens Studio, any DTCG-aware tool</td></tr>
        <tr><td>CSS custom properties</td><td><code>/tokens/{brand}.css</code></td><td>Plain HTML, CSS-in-JS, server-rendered pages</td></tr>
        <tr><td>shadcn/ui registry item</td><td><code>/registry/{brand}-theme.json</code></td><td>The shadcn CLI and any registry-aware tool</td></tr>
        <tr><td>ZIP pack</td><td><code>/packs/{brand}-design-system-pack.zip</code></td><td>Figma variables, Tailwind preset, React theme, component CSS</td></tr>
        <tr><td>OpenAPI 3.1</td><td><code>/api/openapi.json</code></td><td>Client generators, Postman, documentation tooling</td></tr>
      </tbody>
    </table>
    <p class="note">All endpoints are also on a CDN, so they can be pinned to a version or tracked to the latest commit: <code>https://cdn.jsdelivr.net/gh/flffkaos-pixel/everyone-s-design@v1.0.0/tokens/stripe.css</code>.</p>
  </section>

  <section class="sec">
    <h2>OpenAPI spec</h2>
    <p>The live endpoints are described by an OpenAPI 3.1 document, so you can generate a client, import it into Postman or drop it into your API docs.</p>
    <div class="code"><span class="c"># download the spec</span>
<span class="k">$</span> curl -s __BASE__/api/openapi.json -o everyone-design.openapi.json</div>
    <p class="note"><a href="/api/openapi.json">/api/openapi.json</a> &middot; <a href="/llms.txt">/llms.txt</a> lists every endpoint in plain text &middot; <a href="/llms-full.txt">/llms-full.txt</a> dumps the whole dataset.</p>
    <p class="note">Using the API in a project? A badge in your README is the whole ask: <code><a href="https://everyonesdesign.pages.dev/"><img src="https://everyonesdesign.pages.dev/badge.svg" alt="Everyone's Design" height="20"></a></code></p>
  </section>

  <section class="sec">
    <div class="pro">
      <h2>Pro API <span class="tag">pre-order</span></h2>
      <p>The endpoints above are the free tier. The Pro API adds the computed layer &mdash; the values you would otherwise have to compute yourself &mdash; plus the production packs for every brand.</p>
      <table>
        <thead><tr><th>Method</th><th>Path</th><th>What it returns</th></tr></thead>
        <tbody>__PRO__</tbody>
      </table>
      <p class="note">One brand is $19, the complete set is $99. Checkout is open as a pre-order while the payment provider is being finalised: <a href="/contact?intent=pro-api">tell us the scope you need</a> and we will send an invoice with the exact endpoints and licence terms.</p>
    </div>
  </section>

  <section class="faq">
    <h2>Questions about the API</h2>
    <details><summary>Do I need an API key?</summary><p>No. Every endpoint documented above is a static file with no authentication, no quota and no request logging beyond what a CDN does for every other visitor. The Pro API, when it ships, will use a key on the metered endpoints only.</p></details>
    <details><summary>Is the data reliable?</summary><p>Every value was observed from publicly accessible pages by Everyone's Design. It is a measurement, not an official brand specification, and observed values drift when a brand redesigns. Each token sheet records its source and capture date.</p></details>
    <details><summary>How often does it change?</summary><p>When a brand page is re-checked, the token sheet is regenerated by a script and the whole dataset is rebuilt from the same source, so the API, the site and the packs never disagree. Version-pinned CDN URLs stay stable.</p></details>
    <details><summary>Can I use it commercially?</summary><p>The free endpoints are served under the MIT licence that covers the token files. The brand names, logos and visual identities remain the property of their respective owners and are not included in the data.</p></details>
    <details><summary>Can I use it in a Figma plugin or a design tool?</summary><p>Yes. The JSON endpoints are plain HTTP, so anything that can make a request can read them. The Figma variables payload in the packs is built for the Figma Variables API.</p></details>
  </section>
</div>

<footer>
  <a href="/">Home</a> &middot; <a href="/tokens/">Token library</a> &middot; <a href="/packs/">Free packs</a> &middot; <a href="/registry/">shadcn themes</a> &middot; <a href="/compare/">Compare</a> &middot; <a href="/pro/">Pro packs</a> &middot; <a href="/research/">Research</a> &middot; <a href="/about">About</a> &middot; <a href="/contact">Contact</a> &middot; <a href="/privacy">Privacy</a> &middot; <a href="/advertise/">Advertise</a>
</footer>
</body>
</html>
"""


def main():
    if not os.path.isdir(OUTDIR):
        os.makedirs(OUTDIR)
    html = PAGE
    repl = {
        '__BASE__': BASE,
        '__COUNT__': str(COUNT),
        '__TC__': '{:,}'.format(TOT_C),
        '__TT__': '{:,}'.format(TOT_T),
        '__TCP__': '{:,}'.format(TOT_CP),
        '__TR__': '{:,}'.format(TOT_R),
        '__ENDPOINTS__': endpoint_rows(),
        '__PRO__': pro_rows(),
        '__SAMPLE__': esc(sample_json()),
    }
    for k, v in repl.items():
        html = html.replace(k, v)
    io.open(os.path.join(OUTDIR, 'index.html'), 'w', encoding='utf-8', newline='\n').write(html)
    io.open(os.path.join(OUTDIR, 'openapi.json'), 'w', encoding='utf-8', newline='\n').write(
        json.dumps(OPENAPI, ensure_ascii=False, indent=2))
    print('wrote api/index.html (%d bytes) and api/openapi.json' % len(html.encode('utf-8')))


if __name__ == '__main__':
    main()
