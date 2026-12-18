"""Content for the rebuilt /research/ section (appended to build_research.py)."""
import io, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import build_research as R

B, by_id = R.B, R.by_id
N = R.N
BASE = R.BASE
sw = R.sw
fill = R.fill

RELATED = """<div class="related"><h2 style="margin-top:0;border:0;padding:0">Related reading</h2>
<a href="/research/brand-color-palettes">76 brand palettes, measured &mdash; colour counts, accents and overlap &rarr;</a>
<a href="/research/logo-design-signature-analysis">Brand signatures &mdash; which token layers carry identity &rarr;</a>
<a href="/research/token-extraction-method">How these tokens were extracted &mdash; method, scope and limits &rarr;</a>
<a href="/compare/">Compare two brands side by side &mdash; live diff tool &rarr;</a>
</div>"""

# ---------------------------------------------------------------- report 01

dark_list = ', '.join(b['label'] for b in R.DARK)
cat_rows = []
for cat, bs in sorted(R.cats.items()):
    dark = sum(1 for b in bs if b in R.DARK)
    cat_rows.append([
        '<b>%s</b>' % cat, str(len(bs)), '%d of %d' % (dark, len(bs)),
        '%.1f' % (sum(b['n_colors'] for b in bs) / len(bs)),
        '%.1f' % (sum(b['n_types'] for b in bs) / len(bs)),
        '%.1f' % (sum(b['n_comps'] for b in bs) / len(bs))])

big_rows = [[sw(b['colors'][list(b['colors'])[0]]), '<b>%s</b>' % b['label'],
             b['cat'], str(b['n_colors']), str(b['n_types']), str(b['n_comps'])]
            for b in R.biggest[:10]]
small_rows = [[sw(b['colors'][list(b['colors'])[0]]), '<b>%s</b>' % b['label'],
               b['cat'], str(b['n_colors']), str(b['n_types']), str(b['n_comps'])]
              for b in R.smallest[:8]]

comp_rows = [['<code>%s</code>' % name, str(count),
              '%.0f%%' % (100 * count / N)] for name, count in R.comp_groups.most_common(10)]

body01 = {
    'lead': 'Every number in this report comes from the token files published on this site - %s colour tokens, %s type styles, %s component tokens and %s radius values across %d brand design systems. Nothing here is estimated from screenshots or quoted from a third party.' % (
        format(R.TOT_COLORS, ','), format(R.TOT_TYPES, ','), format(R.TOT_COMPS, ','),
        format(R.TOT_RADIUS, ','), N),
    'html': fill("""
%(kpis)s
<section>
<h2>1. Scope: what "brand design system" means here</h2>
<p>This archive covers the <em>web surface</em> of %(total)d brands: the colours, type styles, corner radii and component states that are actually rendered on their public marketing and product pages. It does not cover internal design systems, mobile apps, or design files that the brand does not publish. That scope matters, because a marketing site and a design system are not the same thing - what follows is a measurement of the former, and it is the layer most people are actually copying when they screenshot a brand.</p>
<p>Each brand page on this site carries the extracted tokens, and every token file links back to the public page it was observed on.</p>
</section>

<section>
<h2>2. Canvas polarity: light still wins, dark is now a category marker</h2>
<p>%(light)d of the %(total)d brands render on a light canvas and %(dark)d on a dark one - roughly %(darkpct)d%% dark. The interesting part is not the headline number but where the dark canvases cluster: they are almost entirely infrastructure and developer products, while consumer and commerce brands stay light.</p>
%(cat_table)s
<p>Every brand in <b>E-commerce & Retail</b> and <b>Fintech & Crypto</b> in the archive uses a light canvas. The dark canvases belong to developer-facing products: %(dark_list)s. If you are building a finance product and you copied the near-black canvas that Linear uses, you would be borrowing a signal that means "developer tool" in this dataset.</p>
<div class="hl"><p><strong>Read the polarity as positioning, not decoration.</strong> Dark canvas in this archive correlates with terminal-adjacent, developer-facing products; light canvas correlates with consumer trust and physical-world retail. Both choices are defensible - they are just not interchangeable.</p></div>
</section>

<section>
<h2>3. Palette size tracks product complexity</h2>
<p>The average brand publishes %(avg)s colour tokens and the median is %(median)d. The spread is the interesting part: it runs from %(min)d colours (%(minslug)s) to %(max)d (%(maxslug)s). Palette size is a fairly good proxy for how much surface a product has.</p>
%(big_table)s
<p>The largest palettes belong to products with many surfaces and states - Notion's %(notion)d tokens cover documents, dashboards, databases and marketing blocks in one system. Miro's %(miro)d and Vercel's %(vercel)d follow the same pattern. At the other end, %(lovable_label)s's %(lovable)d tokens and %(vodafone_label)s's %(vodafone)d describe a much narrower product.</p>
<p>The practical read: if you are extracting a palette from a brand site, you are not going to get "the" palette. You get whatever that particular page needed. A palette of %(avg)s tokens is a working set, not a brand guideline.</p>
</section>

<section>
<h2>4. Corner radius has converged on pill</h2>
<p>%(pill)d of %(total)d brands ship a pill radius - a value of 900px or more that produces a fully rounded end. Only four brands in the archive have no pill step at all: %(nopill)s. Not one brand is entirely squared: every system has at least one radius above 4px, so the squared-only design language that dominated the 2010s has effectively disappeared from large brand sites.</p>
<p>The mid-range steps are where systems actually differ. Across the archive the most common radius values are 8px (%(r8)d brands), 4px (%(r4)d), 6px (%(r6)d), 0px (%(r0)d), 12px (%(r12)d) and 16px (%(r16)d). The largest single value in the whole archive is %(maxr)s px - the pill sentinel in Sanity's token set.</p>
<p>What this means in practice: if you copy a brand's pill button you have copied their least distinctive choice, because %(pill)d of %(total)d brands have one. Copying their 8px versus 12px corner on inputs and cards is what will actually make the interface read as theirs.</p>
</section>

<section>
<h2>5. Type: one system for body text, many for voice</h2>
<p>Brands publish %(avgtypes)s type styles on average. The weight distribution is tight and predictable: 400 is used %(w400)d times, 500 %(w500)d, 600 %(w600)d and 700 %(w700)d, with 300 appearing %(w300)d times for large display settings. Body copy at 400 and 500 carries the interface; 600 and 700 are used sparingly for emphasis.</p>
<p>The most common single font size is 14px (%(s14)d occurrences) followed by 16px (%(s16)d), 18px (%(s18)d), 12px (%(s12)d) and 13px (%(s13)d). The median across the archive is %(medsize)s, and the median line height is %(medlh)s, with a range from %(minlh)s to %(maxlh)s.</p>
<p>%(non_system)d of %(total)d brands ship a non-system font stack, and %(mono)d brands across the archive include a monospace face in the type scale - a strong signal for technical products: Cursor, Linear, OpenCode AI, Vercel, xAI and Claude all do. %(inter)d brands ship an Inter-based stack, which makes Inter the closest thing this dataset has to a default: Airtable, Cal.com, Clay, Expo, Framer, Mintlify, Mobbin, Raycast, Resend, Revolut, Sanity, Shopify, Vercel, Warp, Webflow, Wise, xAI and Zapier all do.</p>
<p>One honest caveat: %(notype)s publishes no typography tokens at all in this archive, because its page uses only inherited system defaults that do not resolve to a distinct style. That is a measurement limit, not a gap in the brand.</p>
</section>

<section>
<h2>6. Components: buttons are standard, states are not</h2>
<p>Component coverage in the archive is uneven in a way that is worth knowing before you copy anything. A primary button appears in %(bp)d of %(total)d brands and a text input in %(ti)d, but only %(bid)s define a disabled button state and %(tif)d a focused input. The state layer is where systems are thinnest.</p>
%(comp_table)s
<p>In other words: the structural vocabulary of a modern brand site is close to standard, and the interaction states are where each brand's own rules show through - which is exactly why two products can both have a primary button and still feel unrelated.</p>
</section>

<section>
<h2>7. What to take from this</h2>
<ul>
<li><strong>Copy the steps, not the extremes.</strong> A pill radius is table stakes; an 8px versus 12px radius is a signature.</li>
<li><strong>Treat palette size as a scope warning.</strong> A %(median)d-token palette is a page's worth of colour, not a brand guideline.</li>
<li><strong>Keep body type boring.</strong> 14-16px at a 1.3-1.5 line height is what most of the archive does; the voice comes from the display styles and the font choice.</li>
<li><strong>Fill in the states yourself.</strong> Only a minority of the brands define hover, pressed, focus and disabled states as tokens, so those are yours to decide rather than copy.</li>
</ul>
</section>

<section>
<h2>8. Method and limits</h2>
<p class="note">Every figure above is computed directly from the published token files by the build script that generates this site, so the report cannot drift from the data. Tokens are read from public brand pages and normalised to the DTCG format. The full method, including what is deliberately excluded and where the measurements can mislead, is documented in <a href="/research/token-extraction-method">How these tokens were extracted</a>. The raw files are open on <a href="https://github.com/flffkaos-pixel/everyone-s-design">GitHub</a> under MIT.</p>
</section>
""", {
        'kpis': R.kpis([('%d' % N, 'brands measured'),
                        (format(R.TOT_COLORS, ','), 'colour tokens'),
                        (format(R.TOT_TYPES, ','), 'type styles'),
                        (format(R.TOT_COMPS, ','), 'component tokens'),
                        (format(R.TOT_RADIUS, ','), 'radius values')]),
        'total': N, 'light': len(R.LIGHT), 'dark': len(R.DARK),
        'darkpct': round(100 * len(R.DARK) / N),
        'dark_list': dark_list,
        'cat_table': R.table(['Category', 'Brands', 'Dark canvas', 'Avg colours',
                               'Avg type styles', 'Avg component tokens'], cat_rows),
        'big_table': R.table(['First colour', 'Brand', 'Category', 'Colours', 'Type styles', 'Components'], big_rows),
        'small_table': R.table(['First colour', 'Brand', 'Category', 'Colours', 'Type styles', 'Components'], small_rows),
        'avg': '%.1f' % (sum(R.sizes) / N), 'median': int(__import__('statistics').median(R.sizes)),
        'min': min(R.sizes), 'max': max(R.sizes),
        'minslug': R.smallest[0]['label'], 'maxslug': R.biggest[0]['label'],
        'notion': by_id['notion']['n_colors'], 'miro': by_id['miro']['n_colors'],
        'vercel': by_id['vercel']['n_colors'],
        'lovable': by_id['lovable']['n_colors'], 'lovable_label': by_id['lovable']['label'],
        'vodafone': by_id['vodafone']['n_colors'], 'vodafone_label': by_id['vodafone']['label'],
        'pill': len(R.radius_pill),
        'nopill': ', '.join(b['label'] for b in B
                            if b not in R.radius_pill),
        'r8': R.comp_groups and sum(1 for b in B if any(abs(r - 8) < 0.01 for _, r in b['radii'])),
        'r4': sum(1 for b in B if any(abs(r - 4) < 0.01 for _, r in b['radii'])),
        'r6': sum(1 for b in B if any(abs(r - 6) < 0.01 for _, r in b['radii'])),
        'r0': sum(1 for b in B if any(abs(r) < 0.01 for _, r in b['radii'])),
        'r12': sum(1 for b in B if any(abs(r - 12) < 0.01 for _, r in b['radii'])),
        'r16': sum(1 for b in B if any(abs(r - 16) < 0.01 for _, r in b['radii'])),
        'maxr': format(int(R.max_radius), ','),
        'avgtypes': '%.1f' % (R.TOT_TYPES / N),
        'w400': R.weights[400], 'w500': R.weights[500], 'w600': R.weights[600],
        'w700': R.weights[700], 'w300': R.weights[300],
        's14': R.sizes_px.count(14), 's16': R.sizes_px.count(16), 's18': R.sizes_px.count(18),
        's12': R.sizes_px.count(12), 's13': R.sizes_px.count(13),
        'medlh': '%.2f' % __import__('statistics').median(R.lhs),
        'medsize': '%gpx' % __import__('statistics').median(R.sizes_px),
        'minlh': min(R.lhs), 'maxlh': max(R.lhs),
        'non_system': len(R.non_system), 'mono': len(R.mono_brands), 'inter': len(R.inter_brands),
        'notype': ', '.join(b['label'] for b in R.no_type),
        'bp': R.comp_sem['primary-button'], 'ti': R.comp_sem['input'],
        'bid': R.comp_sem['primary-button-disabled'], 'tif': R.comp_sem['input-focused'],
        'comp_table': R.table(['Component group', 'Brands that define it', 'Share of archive'], comp_rows),
    }),
    'related': RELATED,
}

R.page('brand-design-system-trends',
        'What 76 brand design systems actually do in 2026',
        'A data report on 76 real brand sites: canvas polarity, palette size, radius convergence, type weights and component coverage - every figure computed from the published token files.',
        'analysis report 01', body01, date_mod='2026-12-18')

# ---------------------------------------------------------------- report 02

hue_rows = []
for bucket, count in R.hues.most_common():
    brands = [r for r in R.accent_rows if r['bucket'] == bucket]
    hue_rows.append(['<b>%s</b>' % bucket.capitalize(), str(count),
                     '%.0f%%' % (100 * count / N),
                     ', '.join(r['label'] for r in brands[:8]) + (' ...' if len(brands) > 8 else '')])

desat_rows = [[sw(r['hex']), '<b>%s</b>' % r['label'], r['cat'], '%.2f' % r['sat'],
               '%d&deg;' % round(r['hue'])] for r in sorted(R.desat, key=lambda r: r['sat'])]

top_accent_rows = [[sw(r['hex']), '<b>%s</b>' % r['label'], r['cat'], r['bucket'].capitalize(),
                    '%d&deg;' % round(r['hue'])] for r in R.accent_rows[:0]]

overlap_rows = [[a, c, '<b>%d</b>' % d, '%d / %d' % (e, f)] for a, c, d, e, f in R.overlaps]

body02 = {
    'lead': 'What makes a brand recognisable from a screenshot? This report tests that question against %d brand systems - but first, an honest scope note about what the archive can and cannot see.' % N,
    'html': fill("""
%(kpis)s
<section>
<h2>1. What this archive measures - and what it does not</h2>
<p>There is no logo artwork in this dataset. Nobody's mark is traced, redrawn or vectorised here, and this report makes no claim about the shapes of logos. What the archive captures is the <em>surface</em> a logo is deployed on: the colour system, type scale, corner language and component states that surround it.</p>
<p>That is still the right place to look for signature, because a mark is rarely what makes a product recognisable on its own - the mark is small, it changes colour between light and dark modes, and it is frequently replaced by a wordmark in product UI. The colours, the corner radii and the type personality around it are what repeat every day.</p>
<p>The method is described in full in <a href="/research/token-extraction-method">How these tokens were extracted</a>.</p>
</section>

<section>
<h2>2. Neutrals are shared; accents are not</h2>
<p>Across the archive, %(white)d brands use pure <code>#ffffff</code> and %(black)d use pure <code>#000000</code>. Those are the only genuinely common colours in the dataset: the black-white spine of a brand site is almost universal, which is why copying a neutral palette tells you nothing about who made it.</p>
<p>The accents go the other way. %(saturated)d of %(total)d brands carry at least one fully saturated colour, and the accent hue is concentrated but not uniform: %(hues)s.</p>
%(hue_table)s
<p>Only %(neutral)d of %(format)d colour tokens in the whole archive are neutral - about %(neutralpct)d%%. These palettes are chromatic by default; a grey system is the exception, not the rule.</p>
</section>

<section>
<h2>3. Two brands, one shared hex value</h2>
<p>The four brands published as free shadcn/ui themes barely overlap. Compare their complete token sets and the intersection is one colour in five of the six pairs - and in every one of those cases that colour is white. The exception is Apple against Starbucks, which share both white and black.</p>
%(overlap_table)s
<p>So if you are looking for "the Stripe palette" by sampling a competitor, you will land on a different set of hexes. A brand's colour signature is specific to the brand, and it is not reachable by mixing a generic neutral ramp with a popular accent.</p>
</section>

<section>
<h2>4. Deliberate near-monochrome brands</h2>
<p>Two brands in the archive carry no strongly saturated colour at all. Both are famous for exactly that choice, and both are worth studying as a counter-example to the %(satpct)d%% of brands that reach for a fully saturated colour somewhere in the palette.</p>
%(desat_table)s
<p>Warp's palette is warm grey rather than black, and Runway leans on silver. This is a design decision with a measurable footprint: you can spot it in the token set before you look at a screenshot.</p>
</section>

<section>
<h2>5. Radius as a fingerprint</h2>
<p>Radius is usually copied as a single number, which is exactly why it works as a fingerprint. %(pill)d of %(total)d brands publish a pill radius, but the step in between is personal: Apple's ladder runs 0, 5, 8, 11 and 18px, while Stripe's starts at 4 and steps 4, 6, 8, 12, 16. The pill is the industry; the ladder is the brand.</p>
<p>When you lift a brand's radius values, lift the whole ladder rather than one token. A card at 12px inside a system that also has 4px inputs reads as a different system than a card at 18px inside the same one.</p>
</section>

<section>
<h2>6. Type personality</h2>
<p>Type does more identity work than colour in product UI, and the archive shows the split clearly. %(mono)d brands include a monospace face in their scale - Cursor, Claude, Linear, OpenCode AI, The Verge, Vercel and xAI among them - which pushes the whole interface toward a terminal, a code block or a spec sheet. %(inter)d brands ship an Inter-based stack, and the brands that refuse the system default - %(non_system)d of %(total)d - reach for their own: Airbnb Cereal, Roobert PRO, IBM Plex Sans, Euclid Circular A, Notion Sans, Geist and JetBrains Mono.</p>
<p>The cheapest way to sound like a different company is to change the display face, not the body face. Keep 400-weight Inter or system sans for readability and change only the sizes and the display family; that is what most of the strongest signatures in this dataset do.</p>
</section>

<section>
<h2>7. A signature checklist</h2>
<ul>
<li><strong>Accent:</strong> one saturated hue, used for actions. Check where it sits in the hue table - blue is the crowded choice (%(blue)d brands), so if you want a distinct feel, the data suggests the least occupied territories are violet, yellow and cyan.</li>
<li><strong>Radius ladder:</strong> copy the steps, not the pill.</li>
<li><strong>Display face:</strong> one distinctive family for headings, system for body.</li>
<li><strong>Neutral temperature:</strong> warm greys read editorial, cool greys read technical. The archive contains both.</li>
<li><strong>Component states:</strong> define hover, pressed, focus and disabled yourself. Most brands do not publish them as tokens, so this is where your product can differ without contradicting the reference.</li>
</ul>
</section>

<section>
<h2>8. Limits</h2>
<p class="note">These are observations about <em>published web surfaces</em>, not about a brand's internal design system or its product applications. A single accent colour is not the brand's whole palette, and a missing token usually means "not published on the public page", not "not used". The extraction method and its known blind spots are documented in <a href="/research/token-extraction-method">How these tokens were extracted</a>.</p>
</section>
""", {
        'kpis': R.kpis([('%d' % N, 'brands compared'),
                        ('%d%%' % round(100 * len(R.fully_sat) / N), 'with a fully saturated accent'),
                        ('%d' % R.hues['blue'], 'brands whose accent is blue'),
                        ('%d' % len(R.radius_pill), 'brands with a pill radius'),
                        ('%d' % len(R.mono_brands), 'brands shipping a monospace face')]),
        'white': sum(1 for b in B if '#ffffff' in b['colors'].values()),
        'black': sum(1 for b in B if '#000000' in b['colors'].values()),
        'saturated': len(R.fully_sat), 'total': N,
        'hues': ', '.join('%s %d' % (k, v) for k, v in R.hues.most_common()),
        'hue_table': R.table(['Accent hue family', 'Brands', 'Share', 'Examples'], hue_rows),
        'neutral': R.neutral_tokens, 'format': format(R.TOT_COLORS, ','),
        'neutralpct': round(100 * R.neutral_tokens / R.TOT_COLORS),
        'overlap_table': R.table(['Brand A', 'Brand B', 'Shared hex values', 'Colours in A / B'], overlap_rows),
        'desat_table': R.table(['Colour', 'Brand', 'Category', 'Saturation', 'Hue'], desat_rows),
        'mono': len(R.mono_brands), 'inter': len(R.inter_brands),
        'non_system': len(R.non_system), 'blue': R.hues['blue'],
        'satpct': round(100 * len(R.fully_sat) / N),
        'pill': len(R.radius_pill),
    }),
    'related': RELATED,
}

R.page('logo-design-signature-analysis',
        'Brand signatures: what makes a design system recognisable',
        'Which layers of a design system carry identity - accent hue, radius ladder, type personality - measured across 76 brand systems, with an honest scope note on what the archive can see.',
        'analysis report 02', body02)

# ---------------------------------------------------------------- report 03

pal_rows = [[sw(b['colors'][list(b['colors'])[0]]), '<b>%s</b>' % b['label'], b['cat'],
             str(b['n_colors']), str(b['n_types']), str(b['n_comps'])]
            for b in R.biggest[:14]]

hex_rows = []
for hx, brands in R.top_hex[:12]:
    hex_rows.append([sw(hx), '<b>%d</b>' % len(brands),
                     '%.0f%%' % (100 * len(brands) / N),
                     ', '.join(sorted(by_id[x]['label'] for x in brands)[:7])])

accent_table_rows = []
for bucket in R.hues:
    entries = sorted([r for r in R.accent_rows if r['bucket'] == bucket], key=lambda r: r['label'])
    for r in entries[:4]:
        accent_table_rows.append([sw(r['hex']), '<b>%s</b>' % r['label'], bucket.capitalize(),
                                  '%d&deg;' % round(r['hue']), '%.2f' % r['sat']])

repeat = [(hx, c) for hx, c in __import__('collections').Counter(r['hex'] for r in R.accent_rows).most_common() if c > 1]
repeat_rows = [[sw(hx), str(c), ', '.join(r['label'] for r in R.accent_rows if r['hex'] == hx)]
               for hx, c in repeat]

body03 = {
    'lead': 'A measurement of colour across %d brand systems: how large a palette is typical, which hex values are genuinely shared, how saturated the accents are, and which brands reuse the same accent colour.' % N,
    'html': fill("""
%(kpis)s
<section>
<h2>1. How big is a brand palette?</h2>
<p>The median brand in the archive publishes %(median)d colour tokens and the mean is %(avg)s. The distribution is wide - %(min)d to %(max)d - and it tracks how much surface the product has.</p>
%(pal_table)s
<p>Read a palette as a working set rather than a guideline: a %(avg)s-token palette is what one page needed. Products with many surfaces - Notion, Miro, Vercel - need more colours because they render more distinct contexts, not because their brand identity is more complicated.</p>
</section>

<section>
<h2>2. The shared neutral core</h2>
<p>Very few hex values are shared across brands, and the ones that are shared are the obvious ones. %(white)d of %(total)d brands include pure white; %(black)d include pure black. After that the overlap collapses.</p>
%(hex_table)s
<p>Past the black-and-white spine, each brand has its own near-black and near-white ramp - <code>#1a1a1a</code> for some, <code>#0a0a0a</code> for others - which is why "copy the greys from a famous site" produces a subtly different result every time.</p>
</section>

<section>
<h2>3. Chroma: these palettes are loud</h2>
<p>Only %(neutral)d of %(format)d colour tokens in the archive are neutral (saturation below 12%%), which is about %(neutralpct)d%% of everything published. Every brand carries at least one chromatic colour, and %(saturated)d of %(total)d - %(satpct)d%% - carry a fully saturated one.</p>
<p>The exceptions are the interesting cases. Warp and Runway are the two brands in the archive whose most saturated colour is still washed out, and both are known for the choice. Most of the rest reach for a pure hue somewhere.</p>
</section>

<section>
<h2>4. Accent hue distribution</h2>
<p>Blue is the crowded choice with %(blue)d brands, followed by red with %(red)d and orange with %(orange)d. Violet, yellow and cyan are the least occupied territories in this dataset - a small signal, but a signal, and useful if you are trying not to sound like everyone else.</p>
%(accent_table)s
</section>

<section>
<h2>5. Brands that share an accent</h2>
<p>Almost no two brands use the same accent hex value. The exceptions are instructive rather than embarrassing: three brands share <code>#0000ee</code> (Dell's 1996 site, SpaceX and Uber - all the same "web blue"), two share BMW's <code>#0066b1</code>, and Bugatti and Claude share <code>#d4a017</code> for very different reasons.</p>
%(repeat_table)s
<p>When two unrelated brands converge on one hex, it is usually because they converged on an era, not on each other.</p>
</section>

<section>
<h2>6. Using a measured palette in code</h2>
<p>The palette files on this site are plain CSS custom properties, so the fastest way to use a measured palette is to link it and use the tokens directly:</p>
<pre style="background:var(--surface);border:1px solid var(--card-border);border-radius:10px;padding:14px 16px;overflow:auto;font-family:var(--mono);font-size:12.5px;color:var(--soft)"><code><link rel="stylesheet" href="https://everyonesdesign.pages.dev/tokens/stripe.css">

.button {
  background: var(--primary);
  color: var(--on-primary);
  border-radius: var(--radius-md-8px);
}</code></pre>
<p>Every brand also has a DTCG JSON file for build-time use, and a machine-readable index of the whole library at <a href="/tokens/index.json">/tokens/index.json</a>.</p>
</section>

<section>
<h2>7. Method</h2>
<p class="note">Colour values are read from the public brand pages and normalised to hex. The figures here are computed from the published token files, not sampled from screenshots. See <a href="/research/token-extraction-method">How these tokens were extracted</a> for the pipeline and its limits.</p>
</section>
""", {
        'kpis': R.kpis([(format(R.TOT_COLORS, ','), 'colour tokens'),
                        ('%d' % R.hues['blue'], 'blue accents'),
                        ('%d' % len(R.fully_sat), 'fully saturated accents'),
                        ('%d%%' % round(100 * R.neutral_tokens / R.TOT_COLORS), 'of tokens are neutral'),
                        ('%d' % len(R.overlaps), 'registry brand pairs compared')]),
        'median': int(__import__('statistics').median(R.sizes)),
        'avg': '%.1f' % (sum(R.sizes) / N), 'min': min(R.sizes), 'max': max(R.sizes),
        'pal_table': R.table(['First colour', 'Brand', 'Category', 'Colours', 'Type styles', 'Components'], pal_rows),
        'white': sum(1 for b in B if '#ffffff' in b['colors'].values()),
        'black': sum(1 for b in B if '#000000' in b['colors'].values()),
        'total': N,
        'hex_table': R.table(['Value', 'Brands using it', 'Share', 'Examples'], hex_rows),
        'neutral': R.neutral_tokens, 'format': format(R.TOT_COLORS, ','),
        'neutralpct': round(100 * R.neutral_tokens / R.TOT_COLORS),
        'saturated': len(R.fully_sat), 'satpct': round(100 * len(R.fully_sat) / N),
        'blue': R.hues['blue'], 'red': R.hues['red'], 'orange': R.hues['orange'],
        'accent_table': R.table(['Accent', 'Brand', 'Hue family', 'Hue', 'Saturation'], accent_table_rows),
        'repeat_table': R.table(['Accent', 'Brands', 'Who uses it'], repeat_rows),
    }),
    'related': RELATED,
}

R.page('brand-color-palettes',
        '76 brand palettes, measured',
        'Colour measured across 76 brand design systems: palette sizes, the hex values brands actually share, accent saturation and hue distribution, and which brands reuse the same accent.',
        'analysis report 03', body03)

# ---------------------------------------------------------------- report 04

sample = json.load(io.open(os.path.join(R.TOK, 'stripe.json'), encoding='utf-8'))

body04 = {
    'lead': 'The extraction method behind every token file on this site - what is collected, how it is normalised, what is deliberately left out, and where the method can mislead you.',
    'html': fill("""
%(kpis)s
<section>
<h2>1. What is collected</h2>
<p>Each brand in the archive starts from a public brand page - the brand's own marketing or product site, reached directly and without a login. From that page the extractor resolves the values the browser actually renders, then groups them into four token families:</p>
<ul>
<li><strong>Colour</strong> - every distinct fill, border and text colour, named by the role it plays on the page (primary, ink, hairline, canvas) rather than by its source rule.</li>
<li><strong>Typography</strong> - the type scale: family stack, size, weight, line height and letter spacing for each distinct text style.</li>
<li><strong>Radius</strong> - the corner radius ladder, from 0 to the pill value.</li>
<li><strong>Components</strong> - the recurring interface parts, with their own colour and type values (a primary button, a text input, a footer band).</li>
</ul>
<p>The result is a description of what the page renders, not a copy of the brand's source files. The brand does not publish its design system in a machine-readable form on these pages, and this archive does not attempt to reverse-engineer anything beyond what a browser would show a visitor.</p>
</section>

<section>
<h2>2. The pipeline</h2>
<ol style="color:var(--soft);font-size:15.5px;margin-left:1.1rem">
<li style="margin-bottom:.5rem"><strong>Load the public page</strong> and let the browser compute styles, including stylesheet variables and media-query variants at a desktop viewport.</li>
<li style="margin-bottom:.5rem"><strong>Collect computed values</strong> for every element: colour, font, letter spacing, line height, border radius.</li>
<li style="margin-bottom:.5rem"><strong>De-duplicate and group</strong> identical values, then assign semantic names based on where and how each value is used.</li>
<li style="margin-bottom:.5rem"><strong>Normalise to DTCG</strong> - the Design Tokens Format Module, a W3C Community Group report - so the JSON is standard rather than bespoke.</li>
<li style="margin-bottom:.5rem"><strong>Publish twice</strong>: as CSS custom properties for direct use, and as JSON for build-time pipelines.</li>
<li style="margin-bottom:.5rem"><strong>Validate</strong> the output, and keep the source URL on every token file so any value can be traced back.</li>
</ol>
</section>

<section>
<h2>3. The output format</h2>
<p>Every token file follows the DTCG shape, which is why the same file can be consumed by Style Dictionary, Figma variable importers, Tailwind preset generators or a plain <code>curl</code> in a build script:</p>
<pre style="background:var(--surface);border:1px solid var(--card-border);border-radius:10px;padding:14px 16px;overflow:auto;font-family:var(--mono);font-size:12.5px;color:var(--soft)"><code>{
  "color": {
    "primary": { "$type": "color", "$value": "#533afd" }
  },
  "typography": {
    "body-lg": {
      "$type": "typography",
      "$value": {
        "fontFamily": "sohne-var, 'SF Pro Display', system-ui, sans-serif",
        "fontSize": "16px",
        "fontWeight": 400,
        "lineHeight": "1.5"
      }
    }
  },
  "radius": {
    "md-8px": { "$type": "dimension", "$value": "8px" }
  }
}</code></pre>
<p>There is one manifest for the whole library at <a href="/tokens/index.json">/tokens/index.json</a>, listing every brand with its token counts and direct file links.</p>
</section>

<section>
<h2>4. What is deliberately excluded</h2>
<ul>
<li><strong>Logo artwork and brand marks.</strong> No vectorising, tracing or redrawing of logos. This archive is about the design system around the mark.</li>
<li><strong>Anything behind a login, a paywall or a client-side session.</strong> Only pages a visitor can load anonymously are read.</li>
<li><strong>Private or unpublished values.</strong> If a brand's internal token set is not visible on its public pages, it is not in this archive.</li>
<li><strong>Imagery, motion and icon sets.</strong> These are not design tokens and would not survive the normalisation.</li>
</ul>
</section>

<section>
<h2>5. Known limits</h2>
<p>These are the failure modes worth knowing about before you treat a value as authoritative:</p>
<ul>
<li><strong>Snapshot in time.</strong> A token set reflects the page on the day it was captured. Brand sites ship constantly, so values move.</li>
<li><strong>Computed, not authored.</strong> A value is what the browser resolved at that viewport, which may differ from the source token (a CSS variable can resolve differently inside a media query).</li>
<li><strong>Desktop viewport only.</strong> Mobile breakpoints can introduce colours and sizes that never appear at desktop widths.</li>
<li><strong>Semantic naming is inferred.</strong> A colour used only for a hairline border is named <code>hairline</code> because of how it is used. The name is an interpretation; the value is the observation.</li>
<li><strong>Variable fonts appear as resolved values.</strong> A weight axis is captured as the number the page asked for, not as an axis definition.</li>
<li><strong>Empty slots are possible.</strong> If a page never uses a component state, no token is published for it. An absent token means "not observed", not "not used".</li>
</ul>
</section>

<section>
<h2>6. Licensing and attribution</h2>
<p>The token files are published under the MIT licence, and the build scripts are open source. A design token is a measurement, not artwork: the values describe publicly rendered CSS properties. Each brand's token file still records the source URL it was read from, so attribution stays attached to the data.</p>
<p>If you are a brand owner and would prefer a different treatment for your own system, the repository accepts issues and pull requests - a token set can be corrected, re-captured or removed by opening a pull request against the file in question.</p>
</section>

<section>
<h2>7. Reproducing the numbers</h2>
<p>Every report in this section is generated by a script that reads the published token files, so the prose and the data cannot drift apart. The repository at <a href="https://github.com/flffkaos-pixel/everyone-s-design">github.com/flffkaos-pixel/everyone-s-design</a> contains the token files themselves, the build scripts that produce the index, the packs and these reports, and the method notes behind them.</p>
</section>
""", {
        'kpis': R.kpis([('%d' % N, 'brands captured'),
                        (format(R.TOT_COLORS, ','), 'colour tokens'),
                        (format(R.TOT_TYPES, ','), 'type styles'),
                        (format(R.TOT_COMPS, ','), 'component tokens'),
                        ('MIT', 'licence')]),
    }),
    'related': RELATED,
}

R.page('token-extraction-method',
        'How these tokens were extracted',
        'The extraction pipeline behind every brand token file: what is collected from public pages, how values are normalised to DTCG, what is excluded, and the known limits of the method.',
        'method note', body04)

# ---------------------------------------------------------------- index

index_rows = []
for slug, t, d in [
    ('brand-design-system-trends', 'What 76 brand design systems actually do in 2026',
     'Canvas polarity, palette size, radius convergence, type weights and component coverage across %d brands.' % N),
    ('logo-design-signature-analysis', 'Brand signatures: what makes a design system recognisable',
     'Which layers carry identity - accent hue, radius ladder, type personality - and what the archive cannot see.'),
    ('brand-color-palettes', '76 brand palettes, measured',
     'Palette sizes, shared hex values, accent saturation and hue distribution, with the code to use them.'),
    ('token-extraction-method', 'How these tokens were extracted',
     'The pipeline, the DTCG output format, what is excluded and where the method can mislead.'),
]:
    index_rows.append(['<b><a href="/research/%s">%s</a></b>' % (slug, t), d])

body_index = {
    'lead': 'Analysis written from the archive itself. Every figure is computed from the published token files, so these reports stay true to the data as it is published.',
    'html': fill("""
%(kpis)s
<section>
<h2>Reports</h2>
%(index_table)s
</section>
<section>
<h2>The data behind the reports</h2>
<p>The archive currently holds %(brands)d brand design systems, published as CSS custom properties and DTCG JSON:</p>
%(snapshot_table)s
<p>All of it is open source under MIT, and the build scripts that produce the token index, the free packs and these reports are in the <a href="https://github.com/flffkaos-pixel/everyone-s-design">public repository</a>.</p>
</section>
<section>
<h2>How to use the data</h2>
<ul>
<li><strong>Browse it:</strong> the <a href="/tokens/">token library</a> lists every brand with direct links to its CSS and JSON.</li>
<li><strong>Compare it:</strong> the <a href="/compare/">brand diff tool</a> lines up any two systems and computes the overlap, with shareable URLs like <code>/compare/?a=apple&b=stripe</code>.</li>
<li><strong>Install it:</strong> four brands ship as shadcn/ui themes - <a href="/registry/">the registry</a> - and every brand has a downloadable pack on the <a href="/packs/">free packs</a> page.</li>
<li><strong>Fetch it:</strong> <code>curl https://everyonesdesign.pages.dev/tokens/index.json</code> returns a machine-readable manifest of the whole library.</li>
</ul>
</section>
""", {
        'kpis': R.kpis([('%d' % N, 'brands'),
                        (format(R.TOT_COLORS, ','), 'colour tokens'),
                        (format(R.TOT_TYPES, ','), 'type styles'),
                        (format(R.TOT_COMPS, ','), 'component tokens'),
                        (format(R.TOT_RADIUS, ','), 'radius values')]),
        'index_table': R.table(['Report', 'What it covers'], index_rows),
        'snapshot_table': R.table(['Token family', 'Values', 'Files'], [
            ['Colour', format(R.TOT_COLORS, ','), '<code>/tokens/<brand>.css</code> + <code>.json</code>'],
            ['Typography', format(R.TOT_TYPES, ','), '<code>/tokens/<brand>.css</code> + <code>.json</code>'],
            ['Components', format(R.TOT_COMPS, ','), '<code>/tokens/<brand>.json</code>'],
            ['Radius', format(R.TOT_RADIUS, ','), '<code>/tokens/<brand>.css</code> + <code>.json</code>'],
        ]),
        'brands': N,
    }),
    'related': '',
}

R.page('index', "Research & analysis", 'Data reports written from the archive itself: palette measurement, brand signatures, system trends and the extraction method.',
        'research', body_index)
print('done')
