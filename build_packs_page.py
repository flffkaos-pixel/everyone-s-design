"""Generate the /packs/ download page from the real token data."""
import io, json, os, re, datetime

ROOT = r'C:\Users\MONAD_~1\AppData\Local\Temp\opencode\sites\everyonesdesign'
TOKENS = os.path.join(ROOT, 'tokens')
OUT = os.path.join(ROOT, 'packs', 'index.html')
BASE = 'https://everyonesdesign.pages.dev'
TODAY = datetime.date.today().isoformat()

BRANDS = [
    ('apple', 'Apple'),
    ('stripe', 'Stripe'),
    ('spotify', 'Spotify'),
    ('starbucks', 'Starbucks'),
]

CATS = [('ai-llm-platforms', 'AI & LLM Platforms'),
        ('developer-tools-ides', 'Developer Tools & IDEs'),
        ('backend-database-devops', 'Backend, Database & DevOps'),
        ('productivity-saas', 'Productivity & SaaS'),
        ('design-creative-tools', 'Design & Creative Tools'),
        ('fintech-crypto', 'Fintech & Crypto'),
        ('e-commerce-retail', 'E-commerce & Retail'),
        ('media-consumer-tech', 'Media & Consumer Tech'),
        ('automotive', 'Automotive')]

FILES = [
    ('tokens.json', 'Design Tokens (DTCG 2025.10)', 'json'),
    ('figma-variables.json', 'Figma / Tokens Studio', 'figma'),
    ('figma-variable-collections.json', 'Figma Variables API', 'figma'),
    ('tailwind-preset.js', 'Tailwind preset', 'js'),
    ('theme.ts', 'React + TS theme', 'ts'),
    ('tokens.css', 'CSS custom properties', 'css'),
    ('components.css', 'Component CSS', 'css'),
    ('style-dictionary.config.json', 'Style Dictionary config', 'json'),
    ('spec.md', 'Usage spec + a11y notes', 'md'),
    ('README.md', 'Readme', 'md'),
]


def load(bid):
    return json.load(io.open(os.path.join(TOKENS, bid + '.json'), encoding='utf-8'))


def swatches(data, n=9):
    cols = [t['$value'] for t in data.get('color', {}).values() if isinstance(t.get('$value'), str)]
    out = []
    for i in range(n):
        out.append(cols[i % len(cols)] if cols else '#222')
    return out


def counts(data):
    return (len(data.get('color', {})), len(data.get('typography', {})),
            len(data.get('component', {})), len(data.get('radius', {})))


def build():
    cards = []
    tot_c = tot_t = tot_comp = tot_r = 0
    for bid, name in BRANDS:
        d = load(bid)
        c, t, comp, r = counts(d)
        tot_c += c; tot_t += t; tot_comp += comp; tot_r += r
        strip = ''.join('<i style="background:%s"></i>' % s for s in swatches(d))
        rows = []
        for fn, label, kind in FILES:
            rows.append(
                '<li><a class="file" href="/packs/%s/%s" download><span class="dot %s"></span>'
                '<span class="fname">%s</span><span class="flabel">%s</span></a></li>'
                % (bid, fn, kind, fn, label))
        cards.append("""      <article class="pack" data-brand="%s">
        <div class="strip">%s</div>
        <div class="pbody">
          <div class="phead">
            <h3>%s</h3>
            <a class="zip" href="/packs/%s-design-system-pack.zip" download>Download ZIP</a>
          </div>
          <p class="pmeta">%d colors &middot; %d type styles &middot; %d components &middot; %d radius steps</p>
          <ul class="files">%s</ul>
          <p class="pnote"><a href="/packs/%s/">Pack details, palette and contrast results</a> &middot; also available as a single archive with every sample brand: <a href="/packs/free-sample-pack.zip" download>free-sample-pack.zip</a>.</p>
        </div>
      </article>""" % (bid, strip, name, bid, c, t, comp, r, '\n'.join(rows), bid))

    catnav = ('<nav class="cat-nav" aria-label="Browse by category"><b>Browse by category</b>'
              '<span>Find a brand design system by category.</span><div>'
              + ''.join('<a class="cat-chip" href="/category/%s/">%s</a>' % (s, l) for s, l in CATS)
              + '</div></nav>')

    html = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Free Design Token Packs &mdash; Figma, Tailwind & React | Everyone's Design</title>
<meta name="description" content="Free download packs for the Apple, Stripe, Spotify and Starbucks design systems. Figma variables, Tailwind preset, React theme, CSS custom properties, DTCG 2025.10 tokens and component CSS. No signup.">
<meta name="keywords" content="figma variables, tailwind preset, design tokens json, style dictionary, react theme, css variables, apple design system, stripe design system, spotify design system, starbucks design system">
<meta name="robots" content="index, follow">
<meta name="google-site-verification" content="90ObN9YY1jH6ZHRfL3tGx5HvKoHC8boT6jdFhbSe80s">
<meta name="naver-site-verification" content="67009018b9cb68ec475b6a00b2e74042cf8d007b">
<link rel="canonical" href="https://everyonesdesign.pages.dev/packs/">
<link rel="alternate" hreflang="en" href="https://everyonesdesign.pages.dev/packs/">
<link rel="alternate" hreflang="x-default" href="https://everyonesdesign.pages.dev/packs/">
<meta property="og:type" content="website">
<meta property="og:title" content="Free Design Token Packs &mdash; Figma, Tailwind & React">
<meta property="og:description" content="Complete brand design systems as importable files. No signup, no email.">
<meta property="og:url" content="https://everyonesdesign.pages.dev/packs/">
<meta property="og:site_name" content="Everyone's Design">
<meta property="og:image" content="https://everyonesdesign.pages.dev/og-image.png">
<meta name="twitter:card" content="summary_large_image">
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
.hero{padding:54px 0 26px;border-bottom:1px solid var(--card-border)}
.eyebrow{display:inline-block;font-family:var(--mono);font-size:11px;letter-spacing:.1em;text-transform:uppercase;color:var(--accent);border:1px solid var(--accent);border-radius:999px;padding:4px 10px;margin-bottom:16px}
h1{font-size:clamp(30px,5vw,44px);font-weight:700;letter-spacing:-1px;line-height:1.1}
.lede{margin-top:14px;font-size:16px;color:var(--soft);max-width:720px;line-height:1.65}
.stats{display:flex;flex-wrap:wrap;gap:30px;margin-top:28px}
.stat b{display:block;font-size:26px;font-weight:700;letter-spacing:-.5px}
.stat span{font-size:12px;color:var(--muted)}
.packs{margin:40px 0 8px;display:flex;flex-direction:column;gap:18px}
.pack{display:grid;grid-template-columns:8px 1fr;background:var(--card);border:1px solid var(--card-border);border-radius:16px;overflow:hidden}
.pack>.strip{display:flex;flex-direction:column;height:100%}
.pack>.strip i{flex:1}
.pbody{padding:22px 24px 24px}
.phead{display:flex;align-items:center;justify-content:space-between;gap:14px;flex-wrap:wrap}
.phead h3{font-size:20px;font-weight:650;letter-spacing:-.3px}
.zip{font-family:var(--mono);font-size:12px;text-decoration:none;color:#0a0a0a;background:var(--text);padding:8px 14px;border-radius:7px;font-weight:600}
.zip:hover{opacity:.86}
.pmeta{font-family:var(--mono);font-size:12px;color:var(--muted);margin-top:6px}
.files{list-style:none;margin-top:16px;border-top:1px solid var(--card-border)}
.files li{border-bottom:1px solid var(--card-border)}
.file{display:flex;align-items:center;gap:12px;padding:9px 2px;text-decoration:none;color:var(--text);font-size:13px}
.file:hover .fname{color:var(--accent)}
.fname{font-family:var(--mono);font-size:12.5px}
.flabel{color:var(--muted);font-size:12px;margin-left:auto;text-align:right}
.dot{width:7px;height:7px;border-radius:2px;background:var(--muted);flex:none}
.dot.json{background:#f0b429}.dot.figma{background:#a259ff}.dot.js{background:#f7df1e}.dot.ts{background:#3178c6}.dot.css{background:#38b2ac}.dot.md{background:#8f8f8f}
.pnote{font-size:12px;color:var(--muted);margin-top:14px;line-height:1.6}
.pnote a{color:var(--soft)}
.usage{margin:52px 0 8px}
.usage h2{font-size:20px;font-weight:650;letter-spacing:-.3px;margin-bottom:8px}
.usage>p{color:var(--soft);font-size:14px;line-height:1.7;max-width:760px}
.tabs{display:flex;flex-wrap:wrap;gap:6px;margin:18px 0 0;border-bottom:1px solid var(--card-border)}
.tab{font-family:var(--mono);font-size:12px;background:transparent;border:1px solid transparent;border-bottom:none;color:var(--muted);padding:8px 14px;border-radius:8px 8px 0 0;cursor:pointer;font-family:var(--mono)}
.tab[aria-selected=true]{color:var(--text);background:var(--card);border-color:var(--card-border)}
.code{background:var(--card);border:1px solid var(--card-border);border-top-left-radius:0;border-radius:0 12px 12px 12px;padding:18px 20px;overflow:auto;font-family:var(--mono);font-size:12.5px;line-height:1.75;color:#d6d9e0;margin-bottom:0}
.code .k{color:#ff7ab2}.code .s{color:#a8e06a}.code .c{color:#6c7481}.code .f{color:#79c0ff}
.pane{display:none}.pane.on{display:block}
.upsell{margin:56px 0 8px;background:linear-gradient(135deg,#111318,#181b22);border:1px solid #232733;border-radius:16px;padding:32px 30px;display:flex;gap:26px;flex-wrap:wrap;align-items:center;justify-content:space-between}
body.light .upsell{background:linear-gradient(135deg,#f4f5f8,#fff)}
.upsell h2{font-size:22px;font-weight:700;letter-spacing:-.4px;margin-bottom:8px}
.upsell p{color:var(--soft);font-size:14px;line-height:1.7;max-width:620px}
.cta{display:inline-flex;align-items:center;gap:8px;background:var(--accent);color:#fff;text-decoration:none;font-size:14px;font-weight:600;padding:12px 22px;border-radius:8px;border:0;cursor:pointer;font-family:inherit;white-space:nowrap}
.cta:hover{filter:brightness(1.12)}
.cta.ghost{background:transparent;color:var(--soft);border:1px solid var(--card-border)}
.faq{margin:48px 0;max-width:820px}
.faq h2{font-size:18px;font-weight:600;margin-bottom:14px}
.faq details{border:1px solid var(--card-border);border-radius:10px;padding:14px 16px;margin-bottom:8px;background:var(--card)}
.faq summary{cursor:pointer;font-size:14px;font-weight:600}
.faq p{margin-top:10px;font-size:13px;color:var(--soft);line-height:1.7}
footer{text-align:center;padding:26px;color:var(--muted);font-size:12px;border-top:1px solid var(--card-border);margin-top:40px}
footer a{color:#c7c7cf;text-decoration:underline;text-underline-offset:2px}
.cat-nav{margin:26px 0 8px;padding:16px 18px;border:1px solid rgba(127,127,127,.25);border-radius:14px;background:rgba(127,127,127,.06)}
.cat-nav b{display:block;font-size:14px;font-weight:650;margin-bottom:2px}
.cat-nav>span{display:block;font-size:12px;color:#8b8f99;margin-bottom:11px}
.cat-nav>div{display:flex;flex-wrap:wrap;gap:7px}
.cat-chip{display:inline-block;font-size:12px;color:#b9bec9;text-decoration:none;border:1px solid rgba(127,127,127,.3);border-radius:999px;padding:5px 12px}
.cat-chip:hover{color:#fff;border-color:#5865f2;background:rgba(88,101,242,.12)}
@media(max-width:640px){.stats{gap:18px}.stat b{font-size:21px}.pack{grid-template-columns:1fr}.pack>.strip{flex-direction:row;height:8px}.flabel{display:none}}
</style>
<meta name="google-adsense-account" content="ca-pub-1955893232253258">
</head>
<body>
<div class="topbar">
  <a href="/">&larr; Everyone's Design</a>
  <div class="rlinks">
    <a href="/tokens/">Token library</a>
    <a href="/registry/">shadcn themes</a>
    <a href="/api/">API</a>
    <a href="/pro/">Pro packs</a>
    <a href="/research/">Research</a>
    <a href="/about">About</a>
  </div>
</div>

__CATNAV__<div class="wrap">
  <header class="hero">
    <span class="eyebrow">Free sample packs &middot; updated __TODAY__</span>
    <h1>Download a design system</h1>
    <p class="lede">Complete brand design systems, packaged as the files a front-end team actually needs: Figma variables, a Tailwind preset, a typed React theme, CSS custom properties and a Design Tokens (DTCG 2025.10) JSON file. Every file is downloadable directly from this page. No signup, no email, no paywall.</p>
    <div class="stats">
      <div class="stat"><b>__N_BRANDS__</b><span>free sample brands</span></div>
      <div class="stat"><b>10</b><span>files per pack</span></div>
      <div class="stat"><b>__TOT_C__</b><span>colors in the samples</span></div>
      <div class="stat"><b>__TOT_COMP__</b><span>component styles</span></div>
      <div class="stat"><b>__TOT_T__</b><span>type styles</span></div>
      <div class="stat"><b>MIT</b><span>licence on the files</span></div>
    </div>
    <p class="pnote" style="margin-top:14px">Prefer GitHub? The same archive is attached to the <a href="https://github.com/flffkaos-pixel/everyone-s-design/releases/tag/v1.0.0" target="_blank" rel="noopener">v1.0.0 release</a>, every brand ships as a <a href="/registry/">shadcn/ui theme</a>, and every file is mirrored on a <a href="#cdn">public CDN</a>.</p>
  </header>

  <aside class="ad-slot" aria-label="advertisement" style="margin:30px 0;min-height:90px">
  <ins class="adsbygoogle" style="display:block" data-ad-client="ca-pub-1955893232253258" data-ad-slot="5567017715" data-ad-format="auto" data-full-width-responsive="true"></ins>
  <script>(adsbygoogle = window.adsbygoogle || []).push({});</script>
</aside>

  <div class="packs">
__CARDS__
  </div>

  <section class="usage">
    <h2>Drop a pack into your stack</h2>
    <p>Each pack ships in every mainstream format, so there is no conversion step between the download and your editor.</p>
    <div class="tabs" role="tablist">
      <button class="tab" role="tab" aria-selected="true" data-t="0">tailwind.config.js</button>
      <button class="tab" role="tab" aria-selected="false" data-t="1">tokens.css</button>
      <button class="tab" role="tab" aria-selected="false" data-t="2">theme.ts</button>
      <button class="tab" role="tab" aria-selected="false" data-t="3">Figma / Tokens Studio</button>
    </div>
    <div class="pane on" data-p="0">
<pre class="code"><span class="c">// tailwind.config.js</span>
<span class="k">const</span> apple = <span class="k">require</span>(<span class="s">'./packs/apple/tailwind-preset.js'</span>);

<span class="k">module</span>.exports = {
  <span class="f">presets</span>: [apple],
  <span class="f">content</span>: [<span class="s">'./src'</span>],
};</pre>
    </div>
    <div class="pane" data-p="1">
<pre class="code"><span class="c">/* app.css */</span>
<span class="k">@import</span> <span class="s">'./packs/apple/tokens.css'</span>;

.button {
  <span class="f">background</span>: <span class="s">var(--ed-color-primary)</span>;
  <span class="f">color</span>: <span class="s">var(--ed-color-on-primary)</span>;
  <span class="f">border-radius</span>: <span class="s">var(--ed-radius-pill-9999px)</span>;
  <span class="f">font-size</span>: <span class="s">var(--ed-font-size-body-strong)</span>;
}</pre>
    </div>
    <div class="pane" data-p="2">
<pre class="code"><span class="k">import</span> theme, { <span class="k">type</span> appleTheme } <span class="k">from</span> <span class="s">'./packs/apple/theme'</span>;

<span class="k">const</span> Card = () => (
  <<span class="f">div</span> style={{ <span class="f">background</span>: theme.color[<span class="s">'canvas-parchment'</span>],
                      <span class="f">color</span>: theme.color.ink }}>
    Ship it.
  </<span class="f">div</span>>
);</pre>
    </div>
    <div class="pane" data-p="3">
<pre class="code"><span class="c">1. Install the Tokens Studio plugin in Figma</span>
<span class="c">2. Open the plugin, choose "Import" -> "Tokens Studio"</span>
<span class="c">3. Upload packs/apple/figma-variables.json</span>
<span class="c">4. Push to a new set named "Apple"</span>

<span class="c">// Or push it straight through the Figma REST API:</span>
<span class="k">const</span> res = <span class="k">await</span> <span class="f">fetch</span>(
  <span class="s">`https://api.figma.com/v1/files/${fileKey}/variables/local`</span>,
  { <span class="f">method</span>: <span class="s">'POST'</span>,
    <span class="f">headers</span>: { <span class="f">'X-Figma-Token'</span>: token,
                 <span class="f">'Content-Type'</span>: <span class="s">'application/json'</span> },
    <span class="f">body</span>: <span class="k">JSON</span>.stringify(pack) });</pre>
    </div>
  </section>

  <section class="usage" id="cdn">
    <h2>Pull it from a CDN</h2>
    <p>Every file is also published on GitHub, so jsDelivr can serve it from a version-pinned URL. No npm account, no install step, no account of any kind:</p>
    <div class="code"><span class="c"># the whole free sample pack</span>
<span class="k">$</span> curl -LO https://cdn.jsdelivr.net/gh/flffkaos-pixel/everyone-s-design@v1.0.0/packs/free-sample-pack.zip</div>
    <div class="code"><span class="c"># or a single token sheet, straight in the page</span>
<span class="k"><</span><span class="f">link</span> rel=<span class="s">"stylesheet"</span> href=<span class="s">"https://cdn.jsdelivr.net/gh/flffkaos-pixel/everyone-s-design@v1.0.0/tokens/stripe.css"</span><span class="k">></span></div>
    <p class="pnote">The same files are served from this site, so you can move between them freely: <a href="/tokens/stripe.css">/tokens/stripe.css</a>, <a href="/tokens/apple.json">/tokens/apple.json</a>. A version-pinned URL such as <code>@v1.0.0</code> never changes under you; <code>@master</code> follows the latest commit.</p>
    <p class="pnote">Using a pack in your project? Link back with the badge: <code><a href="https://everyonesdesign.pages.dev/"><img src="https://everyonesdesign.pages.dev/badge.svg" alt="Everyone's Design" height="20"></a></code></p>
  </section>

  <section class="upsell">
    <div>
      <h2>Want the other __N_OTHER__ brands?</h2>
      <p>The Pro pack contains every one of the 76 documented brand systems in exactly these formats, plus the full component inventory, the accessibility contrast report and a commercial licence. A single-brand pack is $19, the complete set is $99.</p>
    </div>
    <div style="display:flex;gap:10px;flex-wrap:wrap">
      <a class="cta" href="/pro/">See Pro packs</a>
      <a class="cta ghost" href="/pro/preview/">Preview the files</a>
      <a class="cta ghost" href="/contact?intent=pro-all">Pre-order all brands</a>
      <a class="cta ghost" href="https://docs.google.com/forms/d/e/1FAIpQLSdDLaPtGWZFCHCUdz79c7QssH13MDPBz12n4Wupq7Jc_T_8bw/viewform" target="_blank" rel="noopener">Join the early-access list</a>
    </div>
  </section>

  <section class="faq">
    <h2>Questions about these packs</h2>
    <details><summary>Are these the official brand values?</summary><p>No. Every value was observed independently from publicly accessible pages by Everyone's Design. No brand has reviewed or approved these packs. Confirm against the official guidelines before shipping anything to production.</p></details>
    <details><summary>Can I use them in a commercial project?</summary><p>Yes. The pack files are MIT licensed, including the four free samples. The brand names, logos and visual identities remain the property of their respective owners and are not included in the files.</p></details>
    <details><summary>Which fonts do I need?</summary><p>The type stacks reference the fonts the source site actually loads. Several of those are licensed (SF Pro, sohne). You need your own licence for those fonts; the free fallbacks in each stack are what a visitor without them sees. The font files themselves are not redistributed.</p></details>
    <details><summary>What is the difference between the free library and these packs?</summary><p>The <a href="/tokens/">token library</a> gives you the colour, type and radius values as CSS and JSON for all 76 brands. These packs add the file formats you need to actually use them: Figma variables, a Tailwind preset, a typed React theme, component CSS and a written specification with contrast results.</p></details>
    <details><summary>How often are the packs rebuilt?</summary><p>They are regenerated from the token data set by a script in the public repository, so the files and the site never drift apart. Each pack carries a generation date in its spec.md.</p></details>
  </section>
</div>

<footer>
  <a href="/">Home</a> &middot; <a href="/contact?intent=pro-single">Pro pre-order</a> &middot; <a href="/tokens/">Token library</a> &middot; <a href="/registry/">shadcn themes</a> &middot; <a href="/pro/">Pro packs</a> &middot; <a href="/pro/preview/">Pack preview</a> &middot; <a href="/research/">Research</a> &middot; <a href="/about">About</a> &middot; <a href="/contact">Contact</a> &middot; <a href="/privacy">Privacy</a> &middot; <a href="/advertise/">Advertise</a>
</footer>
<script>
(function(){
  var tabs = document.querySelectorAll('.tab');
  var panes = document.querySelectorAll('.pane');
  Array.prototype.forEach.call(tabs, function(t){
    t.addEventListener('click', function(){
      Array.prototype.forEach.call(tabs, function(x){ x.setAttribute('aria-selected', String(x === t)); });
      Array.prototype.forEach.call(panes, function(p){ p.classList.toggle('on', p.getAttribute('data-p') === t.getAttribute('data-t')); });
    });
  });
})();
</script>
</body>
</html>
"""
    html = html.replace('__CATNAV__', catnav) \
               .replace('__TODAY__', TODAY) \
               .replace('__N_BRANDS__', str(len(BRANDS))) \
               .replace('__N_OTHER__', str(76 - len(BRANDS))) \
               .replace('__TOT_C__', str(tot_c)) \
               .replace('__TOT_COMP__', str(tot_comp)) \
               .replace('__TOT_T__', str(tot_t)) \
               .replace('__CARDS__', '\n'.join(cards))

    io.open(OUT, 'w', encoding='utf-8', newline='\n').write(html)
    print('wrote %s (%d bytes)' % (OUT, len(html.encode('utf-8'))))
    print('cards: %d' % len(cards))


if __name__ == '__main__':
    build()
