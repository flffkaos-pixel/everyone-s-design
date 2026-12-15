"""Build /tokens/index.json - a machine-readable manifest of every brand token file.

Output:
  tokens/index.json  -> {version, updated, count, brands:[{name,label,tokens,css,page,counts}]}
"""
import io, json, os, re, datetime

ROOT = r'C:\Users\MONAD_~1\AppData\Local\Temp\opencode\sites\everyonesdesign'
TOK = os.path.join(ROOT, 'tokens')
OUT = os.path.join(TOK, 'index.json')


def count_group(data, group):
    g = data.get(group)
    if not isinstance(g, dict):
        return 0
    return sum(1 for v in g.values() if isinstance(v, dict))


def count_colors(data):
    n = 0
    for name, g in data.items():
        if not isinstance(g, dict):
            continue
        if name == 'color':
            n += sum(1 for v in g.values() if isinstance(v, dict))
        else:
            # nested groups like component.*.color
            for v in g.values():
                if isinstance(v, dict) and isinstance(v.get('color'), dict):
                    n += sum(1 for c in v['color'].values() if isinstance(c, dict))
    return n


def count_typography(data):
    n = 0
    for g in data.values():
        if not isinstance(g, dict):
            continue
        if g.get('$type') == 'typography' or 'fontFamily' in g or 'fontSize' in g:
            n += 1
        else:
            for v in g.values():
                if isinstance(v, dict) and (v.get('$type') == 'typography'
                                           or 'fontFamily' in v or 'fontSize' in v):
                    n += 1
    return n


def count_radius(data):
    n = 0
    r = data.get('radius')
    if isinstance(r, dict):
        n += sum(1 for v in r.values() if isinstance(v, dict))
    for g in data.values():
        if not isinstance(g, dict):
            continue
        for v in g.values():
            if isinstance(v, dict) and isinstance(v.get('radius'), dict):
                n += sum(1 for c in v['radius'].values() if isinstance(c, dict))
    return n


def count_components(data):
    n = 0
    c = data.get('component')
    if isinstance(c, dict):
        n += sum(1 for v in c.values() if isinstance(v, dict))
    return n


def preview_colors(data, limit=3):
    """First few distinct colour values, used as tiny palette dots in UIs."""
    out = []
    g = data.get('color')
    if not isinstance(g, dict):
        return out
    preferred = ['primary', 'brand', 'accent', 'ink', 'body', 'canvas']
    ordered = []
    for p in preferred:
        if p in g:
            ordered.append(p)
    for k in g.keys():
        if k not in ordered:
            ordered.append(k)
    for k in ordered:
        node = g[k]
        if not isinstance(node, dict):
            continue
        v = node.get('$value')
        hexv = v if isinstance(v, str) else None
        if not hexv and isinstance(v, dict):
            hexv = v.get('value') if isinstance(v.get('value'), str) else None
        if isinstance(hexv, str) and hexv.startswith('#') and hexv.lower() not in out:
            out.append(hexv.lower())
        if len(out) >= limit:
            break
    return out


brands = []
for fn in sorted(os.listdir(TOK)):
    if not fn.endswith('.json') or fn == 'index.json':
        continue
    slug = fn[:-5]
    path = os.path.join(TOK, fn)
    try:
        data = json.load(io.open(path, encoding='utf-8'))
    except Exception as exc:
        print('skip', fn, exc)
        continue
    label = data.get('name') or slug
    desc = data.get('description') or ''
    m = re.search(r'Source:\s*(\S+)', desc)
    source = m.group(1) if m else ''
    brands.append({
        'id': slug,
        'name': label,
        'colors': count_colors(data),
        'typography': count_typography(data),
        'components': count_components(data),
        'radius': count_radius(data),
        'url': '/tokens/%s.json' % slug,
        'css': '/tokens/%s.css' % slug,
        'page': '/companies/%s' % slug,
        'source': source,
        'preview': preview_colors(data),
    })

tot_c = sum(b['colors'] for b in brands)
tot_t = sum(b['typography'] for b in brands)
tot_r = sum(b['radius'] for b in brands)
tot_k = sum(b['components'] for b in brands)

manifest = {
    'count': len(brands),
    'brands': brands,
    'updated': datetime.date.today().isoformat(),
    'license': 'MIT',
    'base_url': 'https://everyonesdesign.pages.dev',
    'description': ('Design tokens for 76 brands, published as CSS custom properties and '
                    'DTCG JSON. No sign-up, no API key, MIT licensed.'),
    'totals': {
        'colors': tot_c,
        'typography': tot_t,
        'components': tot_k,
        'radius': tot_r,
    },
    'usage': {
        'css': 'https://everyonesdesign.pages.dev/tokens/<id>.css',
        'json': 'https://everyonesdesign.pages.dev/tokens/<id>.json',
        'cdn': 'https://cdn.jsdelivr.net/gh/flffkaos-pixel/everyone-s-design@master/tokens/<id>.css',
        'note': 'Every brand slug is listed in the brands array above.',
    },
}

io.open(OUT, 'w', encoding='utf-8', newline='\n').write(
    json.dumps(manifest, ensure_ascii=False, indent=2) + '\n')
print('wrote', OUT, len(brands), 'brands',
      os.path.getsize(OUT), 'bytes')
print('totals colors=%d typography=%d radius=%d components=%d' % (tot_c, tot_t, tot_r, tot_k))
