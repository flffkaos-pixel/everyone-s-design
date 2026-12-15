# Starbucks design system pack

Free sample pack from [Everyone's Design](https://everyonesdesign.pages.dev/) - 76 brand
design systems documented as machine-readable tokens.

Independently observed from publicly accessible pages. **Not affiliated with Starbucks.**

## Files

- `tokens.json` - Design Tokens Format Module 2025.10 (DTCG Community Group report)
- `figma-variables.json` - Tokens Studio format for Figma import
- `figma-variable-collections.json` - Figma local variables API payload
- `tailwind-preset.js` - Tailwind CSS preset
- `theme.ts` - Typed React / TypeScript theme object
- `tokens.css` - CSS custom properties
- `components.css` - Observed component styles
- `style-dictionary.config.json` - Style Dictionary build pipeline
- `spec.md` - Usage specification and accessibility notes
- `README.md` - Pack readme and quick start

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
respective owners. Not affiliated with Starbucks.
