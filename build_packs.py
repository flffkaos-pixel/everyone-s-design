"""Build downloadable design-token packs (Figma / Tailwind / React / CSS / DTCG / spec).

Usage:
    python build_packs.py                # rebuild the free sample packs
    python build_packs.py apple stripe   # rebuild specific brands
"""
import io
import json
import os
import re
import shutil
import zipfile
import hashlib
import datetime

ROOT = os.path.dirname(os.path.abspath(__file__))
TOKENS = os.path.join(ROOT, 'tokens')
PACKS = os.path.join(ROOT, 'packs')

# Brands published as a free sample pack. Extend this list to publish more.
FREE_SAMPLE = ['apple', 'stripe', 'spotify', 'starbucks']

TODAY = datetime.date.today().isoformat()


# --------------------------------------------------------------------------- helpers
def slugify(name):
    s = re.sub(r'[^a-z0-9]+', '-', name.lower()).strip('-')
    return s


def hex_to_rgb(value):
    v = value.strip()
    if v.startswith('#'):
        v = v[1:]
    if len(v) == 3:
        v = ''.join(c * 2 for c in v)
    if len(v) == 8:
        v = v[:6]
    try:
        return tuple(int(v[i:i + 2], 16) / 255.0 for i in (0, 2, 4))
    except ValueError:
        return (0.0, 0.0, 0.0)


def hex_to_rgb255(value):
    v = value.strip().lstrip('#')
    if len(v) == 3:
        v = ''.join(c * 2 for c in v)
    if len(v) == 8:
        v = v[:6]
    try:
        return [int(v[i:i + 2], 16) for i in (0, 2, 4)]
    except ValueError:
        return [0, 0, 0]


def to_dimension(value):
    """'56px' / '56' -> {'value': 56, 'unit': 'px'}"""
    if isinstance(value, (int, float)):
        return {'value': value, 'unit': 'px'}
    m = re.match(r'^\s*(-?\d+(?:\.\d+)?)\s*(px|rem|em|%|pt)?\s*$', str(value))
    if not m:
        return {'value': 0, 'unit': 'px'}
    unit = m.group(2) or 'px'
    return {'value': float(m.group(1)), 'unit': unit}


def dimension_px(value):
    d = to_dimension(value)
    v = d['value']
    if d['unit'] == 'px':
        return v
    if d['unit'] in ('rem', 'em'):
        return v * 16
    if d['unit'] == 'pt':
        return v * 4 / 3
    return v


def relative_luminance(rgb255):
    out = []
    for c in rgb255:
        s = c / 255.0
        out.append(s / 12.92 if s <= 0.03928 else ((s + 0.055) / 1.055) ** 2.4)
    r, g, b = out
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast_ratio(fg, bg):
    l1 = relative_luminance(hex_to_rgb255(fg))
    l2 = relative_luminance(hex_to_rgb255(bg))
    if l1 < l2:
        l1, l2 = l2, l1
    return (l1 + 0.05) / (l2 + 0.05)


def css_escape(value):
    return str(value).replace('\\', '\\\\').replace('"', '\\"')


def js_key(name):
    """Convert a token name into a JS/Tailwind-safe object key."""
    if re.match(r'^[A-Za-z_$][A-Za-z0-9_$]*$', name):
        return name
    return "'%s'" % name.replace("'", "\\'")


def tailwind_key(name):
    """Tailwind keys are kebab-case; strip the numeric suffix duplicated in the token name."""
    return name


# --------------------------------------------------------------------------- load
def load_brand(brand_id):
    p = os.path.join(TOKENS, brand_id + '.json')
    with io.open(p, encoding='utf-8') as f:
        return json.load(f)


# --------------------------------------------------------------------------- DTCG
def build_dtcg(data):
    """Design Tokens Format Module 2025.10 — group level $type, composite values."""
    colors = {}
    for name, tok in data.get('color', {}).items():
        val = tok['$value']
        if not isinstance(val, str) or not val.startswith('#'):
            continue
        r, g, b = hex_to_rgb255(val)
        colors[name] = {
            '$type': 'color',
            '$value': {
                'colorSpace': 'srgb',
                'components': [r / 255.0, g / 255.0, b / 255.0],
                'alpha': 1,
                'hex': val.lower(),
            },
        }

    typography = {}
    for name, tok in data.get('typography', {}).items():
        v = tok.get('$value', {})
        item = {}
        if 'fontFamily' in v:
            item['fontFamily'] = v['fontFamily']
        if 'fontSize' in v:
            item['fontSize'] = to_dimension(v['fontSize'])
        if 'fontWeight' in v:
            item['fontWeight'] = v['fontWeight']
        if 'lineHeight' in v:
            lh = v['lineHeight']
            item['lineHeight'] = float(lh) if re.match(r'^\d*\.?\d+$', str(lh)) else lh
        if 'letterSpacing' in v:
            ls = v['letterSpacing']
            item['letterSpacing'] = to_dimension(ls) if str(ls).strip() not in ('0', '0px') else {'value': 0, 'unit': 'px'}
        typography[name] = {'$type': 'typography', '$value': item}

    radius = {}
    for name, tok in data.get('radius', {}).items():
        radius[name] = {'$type': 'dimension', '$value': to_dimension(tok['$value'])}

    out = {
        '$schema': 'https://design-tokens.org/schema.json',
        '$description': "%s design tokens in the Design Tokens Format Module 2025.10 layout "
                        "(a W3C Community Group report). Independently observed from public "
                        "web pages by Everyone's Design. Not affiliated with %s." % (data['name'], data['name']),
        'color': {'$type': 'color', **colors},
    }
    if typography:
        out['typography'] = typography
    out['radius'] = radius
    return out


# --------------------------------------------------------------------------- Figma
def build_tokens_studio(data):
    """Tokens Studio format — the practical way to get tokens into Figma."""
    out = {}
    color = {}
    for name, tok in data.get('color', {}).items():
        color[name] = {'$type': 'color', '$value': tok['$value']}
    if color:
        out['color'] = color

    fam, size, weight, lh, ls = {}, {}, {}, {}, {}
    for name, tok in data.get('typography', {}).items():
        v = tok.get('$value', {})
        if 'fontFamily' in v:
            fam[name] = {'$type': 'fontFamily', '$value': v['fontFamily']}
        if 'fontSize' in v:
            size[name] = {'$type': 'dimension', '$value': v['fontSize']}
        if 'fontWeight' in v:
            weight[name] = {'$type': 'fontWeight', '$value': v['fontWeight']}
        if 'lineHeight' in v:
            lh[name] = {'$type': 'number', '$value': v['lineHeight']}
        if 'letterSpacing' in v:
            ls[name] = {'$type': 'dimension', '$value': v['letterSpacing']}
    for key, bucket in [('fontFamily', fam), ('fontSize', size), ('fontWeight', weight),
                        ('lineHeight', lh), ('letterSpacing', ls)]:
        if bucket:
            out[key] = bucket

    radius = {}
    for name, tok in data.get('radius', {}).items():
        radius[name] = {'$type': 'dimension', '$value': tok['$value']}
    if radius:
        out['borderRadius'] = radius

    return out


def build_figma_collections(data):
    """Figma local variables payload (importable through the Figma REST API)."""
    variables = []
    modes = [{'modeId': '1:0', 'name': 'Default'}]

    def add(name, resolved_type, value, description=''):
        key = hashlib.sha1(('%s/%s' % (data['name'], name)).encode('utf-8')).hexdigest()
        variables.append({
            'id': 'VariableID:%d:%d' % (len(variables) + 1, len(variables) + 1),
            'name': name,
            'key': key,
            'variableCollectionId': 'VariableCollectionId:1:0',
            'resolvedType': resolved_type,
            'valuesByMode': {'1:0': value},
            'description': description,
            'hiddenFromPublishing': False,
            'scopes': ['ALL_SCOPES'],
            'codeSyntax': {},
        })

    for name, tok in data.get('color', {}).items():
        r, g, b = hex_to_rgb255(tok['$value'])
        add('color/' + name, 'COLOR', {'r': r / 255.0, 'g': g / 255.0, 'b': b / 255.0, 'a': 1})
    for name, tok in data.get('typography', {}).items():
        v = tok.get('$value', {})
        if 'fontFamily' in v:
            add('font/' + name, 'STRING', v['fontFamily'])
        if 'fontSize' in v:
            add('fontSize/' + name, 'FLOAT', dimension_px(v['fontSize']))
        if 'fontWeight' in v:
            add('fontWeight/' + name, 'FLOAT', float(v['fontWeight']))
        if 'lineHeight' in v:
            add('lineHeight/' + name, 'FLOAT', float(v['lineHeight']))
        if 'letterSpacing' in v:
            add('letterSpacing/' + name, 'FLOAT', dimension_px(v['letterSpacing']))
    for name, tok in data.get('radius', {}).items():
        add('borderRadius/' + name, 'FLOAT', dimension_px(tok['$value']))

    return {
        'name': data['name'],
        'modes': modes,
        'variableCollections': [{
            'id': 'VariableCollectionId:1:0',
            'name': data['name'],
            'key': hashlib.sha1((data['name'] + '/collection').encode('utf-8')).hexdigest(),
            'modes': modes,
            'defaultModeId': '1:0',
            'remote': False,
            'hiddenFromPublishing': False,
            'variableIds': [v['id'] for v in variables],
        }],
        'variables': variables,
    }


# --------------------------------------------------------------------------- Tailwind / TS / CSS
def build_tailwind(data):
    colors = {}
    for name, tok in data.get('color', {}).items():
        colors[tailwind_key(name)] = tok['$value']
    fams, sizes, weights, lh, ls = {}, {}, {}, {}, {}
    for name, tok in data.get('typography', {}).items():
        v = tok.get('$value', {})
        if 'fontFamily' in v:
            fams[tailwind_key(name)] = v['fontFamily']
        if 'fontSize' in v:
            sizes[tailwind_key(name)] = [v['fontSize']]
        if 'fontWeight' in v:
            weights[tailwind_key(name)] = str(v['fontWeight'])
        if 'lineHeight' in v:
            lh[tailwind_key(name)] = str(v['lineHeight'])
        if 'letterSpacing' in v:
            ls[tailwind_key(name)] = v['letterSpacing']
    radius = {}
    for name, tok in data.get('radius', {}).items():
        radius[tailwind_key(name)] = dimension_px(tok['$value'])

    def obj(d, indent='        '):
        if not d:
            return '{}'
        lines = []
        for k, v in d.items():
            if isinstance(v, str):
                lines.append("%s%s: '%s'," % (indent, js_key(k), v.replace("'", "\\'")))
            else:
                lines.append('%s%s: %s,' % (indent, js_key(k), json.dumps(v)))
        return '{\n' + '\n'.join(lines) + '\n      }'

    return """/**
 * %s design system - Tailwind CSS preset
 * Everyone's Design (https://everyonesdesign.pages.dev/)
 * Independently observed from public pages. Not affiliated with %s.
 *
 * Usage:
 *   // tailwind.config.js
 *   const preset = require('./%s/tailwind-preset.js');
 *   module.exports = { presets: [preset], content: ['./src'] };
 */

module.exports = {
  theme: {
    extend: {
      colors: %s,
      fontFamily: %s,
      fontSize: %s,
      fontWeight: %s,
      lineHeight: %s,
      letterSpacing: %s,
      borderRadius: %s,
    },
  },
};
""" % (data['name'], data['name'], slugify(data['name']),
       obj(colors), obj(fams), obj(sizes), obj(weights), obj(lh), obj(ls), obj(radius))


def build_theme_ts(data):
    colors = {k: v['$value'] for k, v in data.get('color', {}).items()}
    radius = {k: dimension_px(v['$value']) for k, v in data.get('radius', {}).items()}
    typo = {}
    for k, v in data.get('typography', {}).items():
        val = dict(v.get('$value', {}))
        if 'fontSize' in val:
            val['fontSize'] = dimension_px(val['fontSize'])
        if 'letterSpacing' in val:
            val['letterSpacing'] = dimension_px(val['letterSpacing'])
        typo[k] = val
    comps = {k: dict(v.get('$value', {})) for k, v in data.get('component', {}).items()}

    def dump(obj, indent=2):
        pad = ' ' * indent
        lines = []
        for k, v in obj.items():
            key = k if re.match(r'^[A-Za-z_$][A-Za-z0-9_$]*$', k) else "'%s'" % k
            if isinstance(v, dict):
                lines.append('%s%s: {' % (pad, key))
                lines.append(dump(v, indent + 2))
                lines.append('%s},' % pad)
            else:
                lines.append('%s%s: %s,' % (pad, key, json.dumps(v)))
        return '\n'.join(lines)

    ident = slugify(data['name']).replace('-', '_')
    return """/**
 * %s design system - typed theme object
 * Everyone's Design (https://everyonesdesign.pages.dev/)
 * Independently observed from public pages. Not affiliated with %s.
 *
 * Usage:
 *   import theme, { type %sTheme } from './theme';
 *   const style = { background: theme.color.canvas };
 */

export const theme = {
  name: '%s',
  color: {
%s
  },
  typography: {
%s
  },
  radius: {
%s
  },
  component: {
%s
  },
} as const;

export type %sTheme = typeof theme;
export type %sColor = keyof typeof theme.color;
export type %sRadius = keyof typeof theme.radius;
export default theme;
""" % (data['name'], data['name'], ident, data['name'],
       dump(colors, 4), dump(typo, 4), dump(radius, 4), dump(comps, 4),
       ident, ident, ident)


def build_tokens_css(data):
    lines = ['/*', ' * %s design tokens - Everyone\'s Design' % data['name'],
             ' * Source: %s' % data.get('description', '').replace('Source: ', ''),
             ' * Independently observed from public pages. Not affiliated with %s.' % data['name'],
             ' * Format: CSS custom properties (flat, semantic).',
             ' */', '', ':root {']
    for name, tok in data.get('color', {}).items():
        lines.append('  --ed-color-%s: %s;' % (name, tok['$value']))
    for name, tok in data.get('typography', {}).items():
        v = tok.get('$value', {})
        if 'fontFamily' in v:
            lines.append('  --ed-font-family-%s: %s;' % (name, v['fontFamily']))
        if 'fontSize' in v:
            lines.append('  --ed-font-size-%s: %s;' % (name, v['fontSize']))
        if 'fontWeight' in v:
            lines.append('  --ed-font-weight-%s: %s;' % (name, v['fontWeight']))
        if 'lineHeight' in v:
            lines.append('  --ed-line-height-%s: %s;' % (name, v['lineHeight']))
        if 'letterSpacing' in v:
            lines.append('  --ed-letter-spacing-%s: %s;' % (name, v['letterSpacing']))
    for name, tok in data.get('radius', {}).items():
        lines.append('  --ed-radius-%s: %s;' % (name, dimension_px(tok['$value'])))
    lines.append('}')
    return '\n'.join(lines) + '\n'


def build_components_css(data):
    name = data['name']
    lines = ['/*', ' * %s component styles - Everyone\'s Design' % name,
             ' * Independently observed from public pages. Not affiliated with %s.' % name,
             ' *', ' * Only the properties that were observable in the source are emitted.',
             ' * States are separate classes so you can apply them with data attributes.',
             ' */', '', '.ed-%s {' % slugify(name)]
    lines.append('  /* component tokens */')
    lines.append('}')
    lines.append('')
    for cname, tok in data.get('component', {}).items():
        v = tok.get('$value', {})
        cls = '.ed-' + cname
        lines.append('%s {' % cls)
        if 'background' in v:
            lines.append('  background-color: %s;' % v['background'])
        if 'color' in v:
            lines.append('  color: %s;' % v['color'])
        if 'borderRadius' in v:
            lines.append('  border-radius: %s;' % v['borderRadius'])
        lines.append('}')
        lines.append('')
    return '\n'.join(lines)


def build_style_dictionary(data):
    return {
        "source": ["tokens.json"],
        "platforms": {
            "css": {
                "transformGroup": "css",
                "buildPath": "build/css/",
                "files": [{"destination": "tokens.css", "format": "css/variables"}],
            },
            "js": {
                "transformGroup": "js",
                "buildPath": "build/js/",
                "files": [{"destination": "theme.js", "format": "javascript/es6"}],
            },
            "android": {
                "transformGroup": "android",
                "buildPath": "build/android/",
                "files": [{"destination": "colors.xml", "format": "android/colors"}],
            },
            "ios": {
                "transformGroup": "ios",
                "buildPath": "build/ios/",
                "files": [{"destination": "Tokens.h", "format": "ios/macros"}],
            },
        },
    }


# --------------------------------------------------------------------------- spec
def build_spec(data, brand_id):
    name = data['name']
    colors = data.get('color', {})
    comps = data.get('component', {})
    radii = data.get('radius', {})
    typos = data.get('typography', {})

    # Contrast notes computed from the observed component foreground/background pairs.
    rows = []
    for cname, tok in comps.items():
        v = tok.get('$value', {})
        if 'background' in v and 'color' in v:
            try:
                ratio = contrast_ratio(v['color'], v['background'])
            except Exception:
                continue
            verdict = 'AAA' if ratio >= 7 else ('AA' if ratio >= 4.5 else 'AA large only')
            rows.append((cname, v['background'], v['color'], ratio, verdict))
    rows.sort(key=lambda r: r[3])
    fails = [r for r in rows if r[3] < 4.5]

    primary = None
    on_primary = None
    for k in ('primary', 'brand', 'accent'):
        if k in colors:
            primary = colors[k]['$value']
            break
    for k in ('on-primary', 'body-on-dark', 'on-dark'):
        if k in colors:
            on_primary = colors[k]['$value']
            break

    lines = []
    A = lines.append
    A('# %s design system - usage specification' % name)
    A('')
    A('> Independently observed from publicly accessible pages by Everyone\'s Design. ')
    A('> Not affiliated with, endorsed by, or reviewed by %s. Confirm every value against ' % name)
    A('> the official brand guidelines before shipping to production.')
    A('')
    A('- Pack: `%s` free sample pack' % name)
    A('- Generated: %s' % TODAY)
    A('- Source: %s' % data.get('description', '').replace('Source: ', '').strip())
    A('- Token counts: %d colors, %d type styles, %d components, %d radius steps'
      % (len(colors), len(typos), len(comps), len(radii)))
    A('')
    A('## Contents')
    A('')
    A('| File | What it is | How to use it |')
    A('|---|---|---|')
    A('| `tokens.json` | Design Tokens Format Module 2025.10 | Style Dictionary, Tokens Studio, any DTCG-aware tool |')
    A('| `figma-variables.json` | Tokens Studio format | Import into Figma with the Tokens Studio plugin |')
    A('| `figma-variable-collections.json` | Figma local variables payload | `POST /v1/files/:key/variables/local` |')
    A('| `tailwind-preset.js` | Tailwind CSS preset | `presets: [preset]` in `tailwind.config.js` |')
    A('| `theme.ts` | Typed React/TS theme | `import theme from "./theme"` |')
    A('| `tokens.css` | CSS custom properties | `@import "./tokens.css"` |')
    A('| `components.css` | Observed component styles | Import and use `.ed-<component>` classes |')
    A('| `style-dictionary.config.json` | Build pipeline | `npx style-dictionary build` |')
    A('')
    A('## Color')
    A('')
    A('| Token | Value | Role |')
    A('|---|---|---|')
    for k, v in list(colors.items())[:40]:
        A('| `%s` | `%s` | observed |' % (k, v['$value']))
    if len(colors) > 40:
        A('')
        A('_%d further color tokens are in `tokens.json` / `tokens.css`._' % (len(colors) - 40))
    A('')
    if primary:
        A('- **Primary action color**: `%s`.' % primary)
    if on_primary:
        A('- **Text on primary**: `%s`.' % on_primary)
    A('- Do not derive new brand colours from these values. If you need a tint or shade, ')
    A('  generate it in your build step and keep the documented values untouched.')
    A('')
    A('## Typography')
    A('')
    A('| Style | Family | Size | Weight | Line height | Letter spacing |')
    A('|---|---|---|---|---|---|')
    for k, v in list(typos.items())[:20]:
        t = v.get('$value', {})
        A('| `%s` | %s | %s | %s | %s | %s |' % (
            k, t.get('fontFamily', '-'), t.get('fontSize', '-'), t.get('fontWeight', '-'),
            t.get('lineHeight', '-'), t.get('letterSpacing', '-')))
    if len(typos) > 20:
        A('')
        A('_%d further type styles are in `tokens.json` / `tokens.css`._' % (len(typos) - 20))
    A('')
    A('- Type stacks are recorded exactly as observed. Some families are proprietary ')
    A('  (for example SF Pro, sohne). You need a licence for those; the free fallbacks in ')
    A('  the stack are what a visitor without the licensed font will see.')
    A('')
    A('## Radius')
    A('')
    A('| Token | Value |')
    A('|---|---|')
    for k, v in radii.items():
        A('| `%s` | %s |' % (k, dimension_px(v['$value'])))
    A('')
    A('## Components')
    A('')
    A('%d component styles were observed. Each one is emitted as a standalone class in ' % len(comps))
    A('`components.css` so you can adopt one at a time instead of taking the whole library.')
    A('')
    A('## Accessibility notes')
    A('')
    if rows:
        A('Contrast was computed from the observed foreground/background pairs of each component. ')
        A('| Component | Background | Foreground | Ratio | WCAG AA (4.5:1) |')
        A('|---|---|---|---|---|')
        for cname, bg, fg, ratio, verdict in rows[:25]:
            A('| `%s` | `%s` | `%s` | %.2f:1 | %s |' % (cname, bg, fg, ratio, verdict))
        if len(rows) > 25:
            A('')
            A('_%d further pairs are in `spec.md` source data._' % (len(rows) - 25))
        A('')
        if fails:
            A('**%d observed component pair(s) fall below 4.5:1** (%s). Those combinations are ')
            A('reproduced as-is because they are what the source site ships, but if you reuse ')
            A('them you are responsible for the accessibility outcome in your own product.')
            A('')
            A('Observed below-AA pairs: %s.' % ', '.join('`%s` (%.2f:1)' % (r[0], r[3]) for r in fails[:12]))
        else:
            A('All observed component pairs meet WCAG AA (4.5:1) for normal text.')
    else:
        A('No component foreground/background pairs were observed for this brand.')
    A('')
    A('## Do / Don\'t')
    A('')
    A('**Do**')
    A('')
    A('- Import `tokens.json` into your design-token pipeline and treat it as read-only input.')
    A('- Keep the documented token names. They are stable and are what the JSON/CSS/Tailwind')
    A('  outputs are keyed on, so renaming breaks every downstream consumer.')
    A('- Pair the observed foreground and background tokens as documented in `components.css`.')
    A('- Re-check this pack when %s ships a redesign; observed values drift.' % name)
    A('')
    A('**Don\'t**')
    A('')
    A('- Do not ship a licensed font you do not have a licence for. The observed stack lists ')
    A('  the proprietary family first and a system fallback after it.')
    A('- Do not present these values as official brand guidelines. They are observations.')
    A('- Do not redistribute the font files themselves. Only the reference stack is included.')
    A('- Do not assume a component is complete. Only the properties visible in the source ')
    A('  were captured, so padding, motion and copy are intentionally absent.')
    A('')
    A('## Licence')
    A('')
    A('The pack files are released under the MIT licence together with the rest of the ')
    A('Everyone\'s Design data set. The observed brand values themselves are facts about ')
    A('publicly visible design and remain the property of their respective owners. No ')
    A('endorsement is implied.')
    A('')
    return '\n'.join(lines)


def build_readme(data, brand_id, files):
    name = data['name']
    return """# %s design system pack

Free sample pack from [Everyone's Design](https://everyonesdesign.pages.dev/) - %s brand
design systems documented as machine-readable tokens.

Independently observed from publicly accessible pages. **Not affiliated with %s.**

## Files

%s

## Quick start

```bash
# Tailwind
cp tailwind-preset.js ./src/tokens/
# tailwind.config.js
const preset = require('./src/tokens/tailwind-preset.js');
module.exports = { presets: [preset] };
```

```css
/* plain CSS */
@import "./tokens.css";
```

```tsx
// React + TypeScript
import theme from "./theme";
```

```bash
# Figma
# 1. Install the Tokens Studio plugin
# 2. Import figma-variables.json into a new set
```

```bash
# Design token pipeline
npm i -D style-dictionary
npx style-dictionary build --config style-dictionary.config.json
```

## Documentation

Read `spec.md` for the colour, type, radius and component reference plus the accessibility
notes computed from the observed values.

## Licence

MIT for the pack files. Brand marks and the observed values are the property of their
respective owners. Not affiliated with %s.
""" % (name, '76', name,
       '\n'.join('- `%s` - %s' % (f, d) for f, d in files),
       name)


# --------------------------------------------------------------------------- build
FILE_DESCRIPTIONS = [
    ('tokens.json', 'Design Tokens Format Module 2025.10 (DTCG Community Group report)'),
    ('figma-variables.json', 'Tokens Studio format for Figma import'),
    ('figma-variable-collections.json', 'Figma local variables API payload'),
    ('tailwind-preset.js', 'Tailwind CSS preset'),
    ('theme.ts', 'Typed React / TypeScript theme object'),
    ('tokens.css', 'CSS custom properties'),
    ('components.css', 'Observed component styles'),
    ('style-dictionary.config.json', 'Style Dictionary build pipeline'),
    ('spec.md', 'Usage specification and accessibility notes'),
    ('README.md', 'Pack readme and quick start'),
]


def build_brand(brand_id):
    data = load_brand(brand_id)
    name = data['name']
    outdir = os.path.join(PACKS, brand_id)
    if os.path.isdir(outdir):
        shutil.rmtree(outdir)
    os.makedirs(outdir)

    files = {}

    files['tokens.json'] = json.dumps(build_dtcg(data), ensure_ascii=False, indent=2) + '\n'
    files['figma-variables.json'] = json.dumps(build_tokens_studio(data), ensure_ascii=False, indent=2) + '\n'
    files['figma-variable-collections.json'] = json.dumps(build_figma_collections(data), ensure_ascii=False, indent=2) + '\n'
    files['tailwind-preset.js'] = build_tailwind(data)
    files['theme.ts'] = build_theme_ts(data)
    files['tokens.css'] = build_tokens_css(data)
    files['components.css'] = build_components_css(data)
    files['style-dictionary.config.json'] = json.dumps(build_style_dictionary(data), ensure_ascii=False, indent=2) + '\n'
    files['spec.md'] = build_spec(data, brand_id)
    files['README.md'] = build_readme(data, brand_id, FILE_DESCRIPTIONS)

    for fn, content in files.items():
        with io.open(os.path.join(outdir, fn), 'w', encoding='utf-8', newline='\n') as f:
            f.write(content)

    # zip
    zpath = os.path.join(PACKS, '%s-design-system-pack.zip' % brand_id)
    with zipfile.ZipFile(zpath, 'w', zipfile.ZIP_DEFLATED) as z:
        for fn in files:
            z.write(os.path.join(outdir, fn), '%s/%s' % (brand_id, fn))
        z.writestr('%s/LICENSE.txt' % brand_id, PACK_LICENSE)

    return outdir, zpath


PACK_LICENSE = """MIT License

Copyright (c) 2026 Everyone's Design

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

TRADEMARK NOTICE
The brand names, logos and visual identities referenced in this pack are the
property of their respective owners. Their appearance here is descriptive and
does not imply endorsement, sponsorship or affiliation.
"""


def main():
    targets = [a for a in __import__('sys').argv[1:] if not a.startswith('-')]
    if not targets:
        targets = FREE_SAMPLE
    os.makedirs(PACKS, exist_ok=True)
    built = []
    for b in targets:
        outdir, zpath = build_brand(b)
        built.append((b, outdir, zpath))
        print('built %-12s -> %s' % (b, os.path.relpath(outdir, ROOT)))

    # combined free sample zip
    combined = os.path.join(PACKS, 'free-sample-pack.zip')
    with zipfile.ZipFile(combined, 'w', zipfile.ZIP_DEFLATED) as z:
        for b, outdir, _ in built:
            for fn in sorted(os.listdir(outdir)):
                z.write(os.path.join(outdir, fn), '%s/%s' % (b, fn))
            z.writestr('%s/LICENSE.txt' % b, PACK_LICENSE)
    print('combined -> %s (%d bytes)' % (os.path.relpath(combined, ROOT), os.path.getsize(combined)))


if __name__ == '__main__':
    main()
