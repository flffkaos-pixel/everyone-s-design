import os

COMPANIES_DIR = os.path.join(os.path.dirname(__file__), "companies")

def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&#x27;").replace("'", "&#x27;")

def short_desc(text, maxlen=160):
    t = text.replace("**", "").replace("`", "").replace("\n", " ")
    while "  " in t: t = t.replace("  ", " ")
    return t[:maxlen].strip()

COMPANIES = [
  {
    "id": "kraken", "name": "Kraken",
    "url": "https://kraken.com",
    "desc": "Kraken's website is a clean, trustworthy crypto exchange that uses purple as its commanding brand color. The design operates on white backgrounds with Kraken Purple (#7132f5) creating a distinctive, professional crypto identity.",
    "canvas": "#ffffff", "ink": "#101114", "primary": "#7132f5",
    "colors": [
      ["primary", "#7132f5"], ["purple-dark", "#5741d8"], ["purple-deep", "#5b1ecf"],
      ["purple-subtle", "rgba(133,91,251,0.16)"], ["near-black", "#101114"], ["cool-gray", "#686b82"],
      ["silver-blue", "#9497a9"], ["white", "#ffffff"], ["border-gray", "#dedee5"],
      ["green", "#149e61"], ["green-dark", "#026b3f"]
    ],
    "typography": [
      ["display-hero", "Kraken-Brand,IBM Plex Sans", "48px", "700", "1.17", "-1px"],
      ["section-heading", "Kraken-Brand,IBM Plex Sans", "36px", "700", "1.22", "-0.5px"],
      ["sub-heading", "Kraken-Brand,IBM Plex Sans", "28px", "700", "1.29", "-0.5px"],
      ["feature-title", "Kraken-Product,Helvetica Neue", "22px", "600", "1.20", "normal"],
      ["body", "Kraken-Product,Helvetica Neue", "16px", "400", "1.38", "normal"],
      ["body-medium", "Kraken-Product,Helvetica Neue", "16px", "500", "1.38", "normal"],
      ["button", "Kraken-Product,Helvetica Neue", "16px", "500", "1.38", "normal"],
      ["caption", "Kraken-Product,Helvetica Neue", "14px", "400", "1.43", "normal"],
      ["small", "Kraken-Product,Helvetica Neue", "12px", "400", "1.33", "normal"],
      ["micro", "Kraken-Product,Helvetica Neue", "7px", "500", "1.00", "normal"]
    ],
    "components": [
      ["button-primary", "#7132f5", "#ffffff", 12], ["button-outlined", "transparent", "#5741d8", 12],
      ["button-subtle", "rgba(133,91,251,0.16)", "#7132f5", 12],
      ["button-white", "#ffffff", "#101114", 10], ["button-secondary", "rgba(148,151,169,0.08)", "#101114", 12]
    ],
    "radius": [3, 6, 8, 10, 12, 16, 9999]
  },
  {
    "id": "lamborghini", "name": "Lamborghini",
    "url": "https://lamborghini.com",
    "desc": "Lamborghini's website is a cathedral of darkness — a digital stage where jet-black surfaces stretch infinitely and every element emerges from the void like a machine under a spotlight. Lamborghini Gold (#FFC000) and white are deployed with surgical precision against true black (#000000).",
    "canvas": "#000000", "ink": "#ffffff", "primary": "#FFC000",
    "colors": [
      ["lamborghini-gold", "#FFC000"], ["pure-white", "#ffffff"], ["dark-gold", "#917300"],
      ["gold-text", "#FFCE3E"], ["cyan-pulse", "#29ABE2"], ["link-blue", "#3860BE"],
      ["absolute-black", "#000000"], ["charcoal", "#202020"], ["dark-iron", "#181818"],
      ["near-white", "#F8F8F8"], ["mist", "#E6E6E6"], ["smoke", "#F5F5F5"],
      ["graphite", "#494949"], ["ash", "#7D7D7D"], ["steel", "#969696"],
      ["slate", "#666666"], ["iron", "#555555"], ["shadow", "#313131"],
      ["teal-action", "#1EAEDB"]
    ],
    "typography": [
      ["hero-display", "LamboType,Roboto,Helvetica Neue", "120px", "400", "0.92", "normal"],
      ["display-2", "LamboType,Roboto,Helvetica Neue", "80px", "400", "1.13", "normal"],
      ["section-title", "LamboType,Roboto,Helvetica Neue", "54px", "400", "1.19", "normal"],
      ["sub-section", "LamboType,Roboto,Helvetica Neue", "40px", "400", "1.15", "normal"],
      ["feature-heading", "LamboType,Roboto,Helvetica Neue", "27px", "400", "1.37", "normal"],
      ["card-title", "LamboType,Roboto,Helvetica Neue", "24px", "400", "1.37", "normal"],
      ["body-large", "LamboType,Roboto,Helvetica Neue", "18px", "400", "1.56", "normal"],
      ["body-ui", "LamboType,Roboto,Helvetica Neue", "16px", "400", "1.50", "normal"],
      ["button-standard", "LamboType,Roboto,Helvetica Neue", "14.4px", "300", "1.00", "0.14px"],
      ["caption", "LamboType,Roboto,Helvetica Neue", "14px", "600", "1.14", "-0.42px"],
      ["label", "LamboType,Roboto,Helvetica Neue", "12px", "400", "1.83", "0.96px"],
      ["micro", "LamboType,Roboto,Helvetica Neue", "10px", "400", "1.00", "0.225px"]
    ],
    "components": [
      ["gold-accent-cta", "#FFC000", "#000000", 0], ["transparent-ghost", "transparent", "#ffffff", 0],
      ["white-filled", "#ffffff", "#202020", 0], ["black-filled", "#000000", "#202020", 0],
      ["gray-neutral", "#969696", "#202020", 0]
    ],
    "radius": [0, 1, 2, 20]
  },
  {
    "id": "lovable", "name": "Lovable",
    "url": "https://lovable.dev",
    "desc": "Lovable's website radiates warmth through restraint. The entire page sits on a creamy, parchment-toned background (#f7f4ed) with near-black text (#1c1c1c) and Camera Plain Variable typeface.",
    "canvas": "#f7f4ed", "ink": "#1c1c1c", "primary": "#1c1c1c",
    "colors": [
      ["cream", "#f7f4ed"], ["charcoal", "#1c1c1c"], ["off-white", "#fcfbf8"],
      ["muted-gray", "#5f5f5d"], ["light-cream", "#eceae4"], ["ring-blue", "#3b82f6"]
    ],
    "typography": [
      ["display-hero", "Camera Plain Variable,ui-sans-serif", "60px", "600", "1.00", "-1.5px"],
      ["section-heading", "Camera Plain Variable,ui-sans-serif", "48px", "600", "1.00", "-1.2px"],
      ["sub-heading", "Camera Plain Variable,ui-sans-serif", "36px", "600", "1.10", "-0.9px"],
      ["card-title", "Camera Plain Variable,ui-sans-serif", "20px", "400", "1.25", "normal"],
      ["body-large", "Camera Plain Variable,ui-sans-serif", "18px", "400", "1.38", "normal"],
      ["body", "Camera Plain Variable,ui-sans-serif", "16px", "400", "1.50", "normal"],
      ["button", "Camera Plain Variable,ui-sans-serif", "16px", "400", "1.50", "normal"],
      ["caption", "Camera Plain Variable,ui-sans-serif", "14px", "400", "1.50", "normal"]
    ],
    "components": [
      ["button-primary-dark", "#1c1c1c", "#fcfbf8", 6], ["button-ghost", "transparent", "#1c1c1c", 6],
      ["button-cream", "#f7f4ed", "#1c1c1c", 6], ["button-pill", "#f7f4ed", "#1c1c1c", 9999]
    ],
    "radius": [4, 6, 8, 12, 16, 9999]
  },
  {
    "id": "mastercard", "name": "Mastercard",
    "url": "https://mastercard.com",
    "desc": "Mastercard's experience reads like a warm, editorial magazine built from soft stone and signal orange. The canvas is a muted putty-cream (#F3F0EE) with ink-black (#141413) CTAs and Signal Orange (#CF4500) accents.",
    "canvas": "#F3F0EE", "ink": "#141413", "primary": "#141413",
    "colors": [
      ["mastercard-red", "#EB001B"], ["mastercard-yellow", "#F79E1B"], ["ink-black", "#141413"],
      ["signal-orange", "#CF4500"], ["light-signal-orange", "#F37338"], ["clay-brown", "#9A3A0A"],
      ["canvas-cream", "#F3F0EE"], ["lifted-cream", "#FCFBFA"], ["white", "#ffffff"],
      ["soft-bone", "#F4F4F4"], ["charcoal", "#262627"], ["slate-gray", "#696969"],
      ["dust-taupe", "#D1CDC7"], ["link-blue", "#3860BE"]
    ],
    "typography": [
      ["h1-hero", "MarkForMC,SofiaSans,Arial", "64px", "500", "1.0", "-1.28px"],
      ["h2-section", "MarkForMC,SofiaSans,Arial", "36px", "500", "1.22", "-0.72px"],
      ["h3-card-title", "MarkForMC,SofiaSans,Arial", "24px", "500", "1.2", "-0.48px"],
      ["eyebrow-h5", "MarkForMC,SofiaSans,Arial", "14px", "700", "1.3", "0.56px"],
      ["body-paragraph", "MarkForMC,SofiaSans,Arial", "16px", "450", "1.4", "normal"],
      ["nav-button", "MarkForMC,SofiaSans,Arial", "16px", "500", "1.0", "-0.48px"],
      ["footer-link", "MarkForMC,SofiaSans,Arial", "14px", "450", "1.43", "normal"]
    ],
    "components": [
      ["button-primary-ink", "#141413", "#F3F0EE", 20], ["button-secondary-outlined", "#ffffff", "#141413", 20],
      ["button-consent-orange", "#CF4500", "#ffffff", 24],
      ["button-satellite", "#ffffff", "#141413", 50], ["button-icon-circle", "transparent", "#141413", 50]
    ],
    "radius": [6, 20, 24, 40, 9999]
  },
  {
    "id": "raycast", "name": "Raycast",
    "url": "https://raycast.com",
    "desc": "Raycast's marketing system reads like an extended product screenshot. Pure-near-black canvas (#07080a), hairline 1px borders, command-palette-style cards, Inter typography with ss03 stylistic set, white CTA pill.",
    "canvas": "#07080a", "ink": "#f4f4f6", "primary": "#ffffff",
    "colors": [
      ["white", "#ffffff"], ["white-pressed", "#e8e8e8"], ["on-primary", "#000000"],
      ["ink", "#f4f4f6"], ["body", "#cdcdcd"], ["charcoal", "#d3d3d4"],
      ["mute", "#9c9c9d"], ["ash", "#6a6b6c"], ["canvas", "#07080a"],
      ["surface", "#0d0d0d"], ["surface-elevated", "#101111"], ["surface-card", "#121212"],
      ["hairline", "#242728"], ["accent-blue", "#57c1ff"], ["accent-red", "#ff6161"],
      ["accent-green", "#59d499"], ["accent-yellow", "#ffc533"]
    ],
    "typography": [
      ["display-xl", "Inter,system-ui", "64px", "600", "1.1", "0"],
      ["display-lg", "Inter,system-ui", "56px", "500", "1.17", "0.2px"],
      ["heading-xl", "Inter,system-ui", "24px", "500", "1.6", "0.2px"],
      ["heading-md", "Inter,system-ui", "20px", "500", "1.4", "0.2px"],
      ["body-lg", "Inter,system-ui", "18px", "400", "1.6", "0"],
      ["body-md", "Inter,system-ui", "16px", "400", "1.6", "0"],
      ["body-sm", "Inter,system-ui", "14px", "400", "1.6", "0"],
      ["caption-md", "Inter,system-ui", "13px", "400", "1.4", "0.1px"],
      ["button-md", "Inter,system-ui", "14px", "500", "1.6", "0.2px"]
    ],
    "components": [
      ["button-primary", "#ffffff", "#000000", 8], ["button-secondary", "transparent", "#ffffff", 8],
      ["button-tertiary", "#101111", "#ffffff", 8], ["pill-tab", "transparent", "#cdcdcd", 9999],
      ["pill-tab-active", "#101111", "#ffffff", 9999]
    ],
    "radius": [0, 4, 6, 8, 10, 16, 9999]
  },
  {
    "id": "runwayml", "name": "Runway",
    "url": "https://runwayml.com",
    "desc": "Runway's interface is a cinematic reel — dark, editorial, film-production-grade design where full-bleed photography and video ARE the primary UI elements. Single typeface abcNormal handles everything.",
    "canvas": "#000000", "ink": "#ffffff", "primary": "#ffffff",
    "colors": [
      ["runway-black", "#000000"], ["deep-black", "#030303"], ["dark-surface", "#1a1a1a"],
      ["pure-white", "#ffffff"], ["near-white", "#fefefe"], ["cool-cloud", "#e9ecf2"],
      ["border-dark", "#27272a"], ["charcoal", "#404040"], ["cool-slate", "#767d88"],
      ["mid-slate", "#7d848e"], ["muted-gray", "#a7a7a7"], ["cool-silver", "#c9ccd1"]
    ],
    "typography": [
      ["display-hero", "abcNormal,sans-serif", "48px", "400", "1.00", "-1.2px"],
      ["section-heading", "abcNormal,sans-serif", "40px", "400", "1.00", "-1px"],
      ["sub-heading", "abcNormal,sans-serif", "36px", "400", "1.00", "-0.9px"],
      ["card-title", "abcNormal,sans-serif", "24px", "400", "1.00", "normal"],
      ["feature-title", "abcNormal,sans-serif", "20px", "400", "1.00", "normal"],
      ["body", "abcNormal,sans-serif", "16px", "400", "1.30", "-0.16px"],
      ["caption", "abcNormal,sans-serif", "14px", "500", "1.25", "0.35px"],
      ["micro", "abcNormal,sans-serif", "11px", "450", "1.30", "normal"]
    ],
    "components": [
      ["button-primary", "#1a1a1a", "#ffffff", 4], ["button-secondary", "transparent", "#ffffff", 4],
      ["card-dark", "#1a1a1a", "#ffffff", 8], ["nav-link", "transparent", "#ffffff", 4]
    ],
    "radius": [4, 6, 8, 16]
  },
  {
    "id": "sanity", "name": "Sanity",
    "url": "https://sanity.io",
    "desc": "Sanity's website is a developer-content platform rendered as a nocturnal command center — dark, precise, and deeply structured. Near-black canvas (#0b0b0b) with waldenburgNormal typeface and vivid accent punctuation.",
    "canvas": "#0b0b0b", "ink": "#ffffff", "primary": "#f36458",
    "colors": [
      ["sanity-black", "#0b0b0b"], ["pure-black", "#000000"], ["sanity-red", "#f36458"],
      ["electric-blue", "#0052ef"], ["light-blue", "#55beff"], ["neon-green", "#19d600"],
      ["dark-gray", "#212121"], ["medium-dark", "#353535"], ["pure-white", "#ffffff"],
      ["light-gray", "#ededed"], ["silver", "#b9b9b9"], ["medium-gray", "#797979"],
      ["error-red", "#dd0000"]
    ],
    "typography": [
      ["display-hero", "waldenburgNormal,Inter,sans-serif", "112px", "400", "1.00", "-4.48px"],
      ["hero-secondary", "waldenburgNormal,Inter,sans-serif", "72px", "400", "1.05", "-2.88px"],
      ["section-heading", "waldenburgNormal,Inter,sans-serif", "48px", "400", "1.08", "-1.68px"],
      ["heading-large", "waldenburgNormal,Inter,sans-serif", "38px", "400", "1.10", "-1.14px"],
      ["heading-medium", "waldenburgNormal,Inter,sans-serif", "32px", "425", "1.24", "-0.32px"],
      ["heading-small", "waldenburgNormal,Inter,sans-serif", "24px", "425", "1.24", "-0.24px"],
      ["body-large", "waldenburgNormal,Inter,sans-serif", "18px", "400", "1.50", "-0.18px"],
      ["body", "waldenburgNormal,Inter,sans-serif", "16px", "400", "1.50", "normal"],
      ["code", "IBM Plex Mono,monospace", "15px", "400", "1.50", "normal"]
    ],
    "components": [
      ["button-primary-pill", "#f36458", "#ffffff", 99999], ["button-secondary-pill", "#0b0b0b", "#b9b9b9", 99999],
      ["button-outlined-pill", "#ffffff", "#0b0b0b", 99999], ["button-ghost", "#212121", "#b9b9b9", 5],
      ["card-dark", "#212121", "#ffffff", 6], ["badge-neutral", "#ffffff", "#0b0b0b", 99999]
    ],
    "radius": [3, 5, 6, 12, 99999]
  },
  {
    "id": "spotify", "name": "Spotify",
    "url": "https://spotify.com",
    "desc": "Spotify's web interface is a dark, immersive music player wrapped in a near-black cocoon (#121212, #181818) where album art becomes the primary source of color. Spotify Green (#1ed760) as singular brand accent.",
    "canvas": "#121212", "ink": "#ffffff", "primary": "#1ed760",
    "colors": [
      ["spotify-green", "#1ed760"], ["near-black", "#121212"], ["dark-surface", "#181818"],
      ["mid-dark", "#1f1f1f"], ["white", "#ffffff"], ["silver", "#b3b3b3"],
      ["negative-red", "#f3727f"], ["warning-orange", "#ffa42b"],
      ["announcement-blue", "#539df5"], ["border-gray", "#4d4d4d"],
      ["light-border", "#7c7c7c"]
    ],
    "typography": [
      ["section-title", "SpotifyMixUITitle,Helvetica,Arial", "24px", "700", "1.3", "normal"],
      ["feature-heading", "SpotifyMixUI,Helvetica,Arial", "18px", "600", "1.30", "normal"],
      ["body", "SpotifyMixUI,Helvetica,Arial", "16px", "400", "1.4", "normal"],
      ["button-uppercase", "SpotifyMixUI,Helvetica,Arial", "14px", "600", "1.00", "1.4px"],
      ["nav-link", "SpotifyMixUI,Helvetica,Arial", "14px", "700", "1.2", "normal"],
      ["caption", "SpotifyMixUI,Helvetica,Arial", "14px", "400", "1.5", "normal"]
    ],
    "components": [
      ["button-dark-pill", "#1f1f1f", "#ffffff", 9999], ["button-light-pill", "#eeeeee", "#181818", 500],
      ["button-outlined-pill", "transparent", "#ffffff", 9999],
      ["button-circular-play", "#1f1f1f", "#ffffff", 50], ["search-input", "#1f1f1f", "#ffffff", 500]
    ],
    "radius": [2, 4, 6, 8, 100, 500, 9999]
  },
  {
    "id": "starbucks", "name": "Starbucks",
    "url": "https://starbucks.com",
    "desc": "Starbucks' design system is a warm, confident retail flagship featuring four-tier green brand system (#006241, #00754A, #1E3932, #2b5148), warm cream canvas (#f2f0eb), and proprietary SoDoSans typeface.",
    "canvas": "#f2f0eb", "ink": "rgba(0,0,0,0.87)", "primary": "#00754A",
    "colors": [
      ["starbucks-green", "#006241"], ["green-accent", "#00754A"], ["house-green", "#1E3932"],
      ["green-uplift", "#2b5148"], ["green-light", "#d4e9e2"], ["gold", "#cba258"],
      ["white", "#ffffff"], ["neutral-warm", "#f2f0eb"], ["ceramic", "#edebe9"],
      ["black", "#000000"], ["red", "#c82014"]
    ],
    "typography": [
      ["display-10", "SoDoSans,Helvetica Neue,Arial", "80px", "400", "1.2", "-0.16px"],
      ["jumbo-9", "SoDoSans,Helvetica Neue,Arial", "58px", "400", "1.2", "-0.16px"],
      ["hero-large-8", "SoDoSans,Helvetica Neue,Arial", "45px", "400", "1.2", "-0.16px"],
      ["h1", "SoDoSans,Helvetica Neue,Arial", "24px", "600", "1.5", "-0.16px"],
      ["body-large", "SoDoSans,Helvetica Neue,Arial", "19px", "400", "1.75", "-0.16px"],
      ["body", "SoDoSans,Helvetica Neue,Arial", "16px", "400", "1.5", "-0.01em"],
      ["small", "SoDoSans,Helvetica Neue,Arial", "14px", "400", "1.5", "-0.01em"]
    ],
    "components": [
      ["button-primary-filled", "#00754A", "#ffffff", 50], ["button-primary-outlined", "transparent", "#00754A", 50],
      ["button-black-filled", "#000000", "#ffffff", 50], ["button-dark-outlined", "transparent", "rgba(0,0,0,0.87)", 50],
      ["button-frap", "#00754A", "#ffffff", 50]
    ],
    "radius": [12, 50, 9999]
  },
  {
    "id": "tesla", "name": "Tesla",
    "url": "https://tesla.com",
    "desc": "Tesla's website is an exercise in radical subtraction — a digital showroom where the product is everything and the interface is almost nothing. Electric Blue (#3E6AE1) for primary CTAs, Universal Sans typography.",
    "canvas": "#ffffff", "ink": "#171A20", "primary": "#3E6AE1",
    "colors": [
      ["electric-blue", "#3E6AE1"], ["pure-white", "#ffffff"], ["light-ash", "#F4F4F4"],
      ["carbon-dark", "#171A20"], ["graphite", "#393C41"], ["pewter", "#5C5E62"],
      ["silver-fog", "#8E8E8E"], ["cloud-gray", "#EEEEEE"], ["pale-silver", "#D0D1D2"]
    ],
    "typography": [
      ["hero-title", "Universal Sans Display,Arial,sans-serif", "40px", "500", "1.20", "normal"],
      ["product-name", "Universal Sans Text,Arial,sans-serif", "17px", "500", "1.18", "normal"],
      ["nav-item", "Universal Sans Text,Arial,sans-serif", "14px", "500", "1.20", "normal"],
      ["body-text", "Universal Sans Text,Arial,sans-serif", "14px", "400", "1.43", "normal"],
      ["button-label", "Universal Sans Text,Arial,sans-serif", "14px", "500", "1.20", "normal"]
    ],
    "components": [
      ["button-primary-cta", "#3E6AE1", "#ffffff", 4], ["button-secondary-cta", "#ffffff", "#393C41", 4],
      ["nav-button", "transparent", "#171A20", 4], ["card-category", "transparent", "#ffffff", 12]
    ],
    "radius": [0, 4, 12]
  },
  {
    "id": "theverge", "name": "The Verge",
    "url": "https://theverge.com",
    "desc": "The Verge's 2024 redesign — near-black canvas (#131313), 107px Manuka display headlines, acid-mint (#3cffd0) and ultraviolet (#5200ff) hazard accents, StoryStream timeline feed with pill-cornered color-block tiles.",
    "canvas": "#131313", "ink": "#ffffff", "primary": "#3cffd0",
    "colors": [
      ["jelly-mint", "#3cffd0"], ["verge-ultraviolet", "#5200ff"], ["console-mint", "#309875"],
      ["deep-link-blue", "#3860be"], ["focus-cyan", "#1eaedb"], ["purple-rule", "#3d00bf"],
      ["canvas-black", "#131313"], ["surface-slate", "#2d2d2d"], ["hazard-white", "#ffffff"],
      ["secondary-text", "#949494"], ["muted-text", "#e9e9e9"]
    ],
    "typography": [
      ["hero-wordmark", "Manuka,Impact,Helvetica", "107px", "900", "0.80", "1.07px"],
      ["secondary-display", "Manuka,Impact,Helvetica", "90px", "900", "0.80", "normal"],
      ["tertiary-display", "Manuka,Impact,Helvetica", "60px", "900", "0.80", "normal"],
      ["large-headline", "PolySans,Helvetica,Arial", "34px", "700", "1.00", "normal"],
      ["heading-medium", "PolySans,Helvetica,Arial", "24px", "700", "1.00", "normal"],
      ["body", "PolySans,Helvetica,Arial", "16px", "500", "1.60", "normal"],
      ["eyebrow-allcaps", "PolySans,Helvetica,Arial", "12px", "400", "1.30", "1.8px"],
      ["micro-timestamp", "PolySans Mono,Courier New", "11px", "500", "1.20", "1.1px"]
    ],
    "components": [
      ["button-primary-mint", "#3cffd0", "#000000", 24], ["button-secondary-slate", "#2d2d2d", "#e9e9e9", 24],
      ["button-outlined-mint", "transparent", "#3cffd0", 40],
      ["button-outlined-uv", "transparent", "#5200ff", 30], ["pill-tag-accent", "#3cffd0", "#000000", 20]
    ],
    "radius": [2, 3, 4, 20, 24, 30, 40, 9999]
  }
]

DESIGN_BODIES = {}
DESIGN_BODIES["kraken"] = """<h3 class="md-h3">Overview</h3>
<p>Kraken&#x27;s website is a clean, trustworthy crypto exchange that uses purple as its commanding brand color. The design operates on white backgrounds with Kraken Purple (#7132f5) creating a distinctive, professional crypto identity.</p>
<h3 class="md-h3">Colors</h3>
<h4 class="md-h4">Primary</h4>
<ul>
<li>**Kraken Purple** (#7132f5): Primary CTA, brand accent, links</li>
<li>**Purple Dark** (#5741d8): Button borders, outlined variants</li>
<li>**Near Black** (#101114): Primary text</li>
</ul>
<h4 class="md-h4">Neutral</h4>
<ul>
<li>**Cool Gray** (#686b82): Primary neutral</li>
<li>**Silver Blue** (#9497a9): Secondary text</li>
<li>**White** (#ffffff): Primary surface</li>
</ul>
<h3 class="md-h3">Typography</h3>
<p>**Kraken-Brand** for display headings with bold (700) weight and negative tracking. **Kraken-Product** (with IBM Plex Sans fallback) serves as the UI workhorse.</p>
<p>| Token | Size | Weight | Line Height | Letter Spacing |</p>
<p>|---|---|---|---|---|</p>
<p>| Display Hero | 48px | 700 | 1.17 | -1px |</p>
<p>| Section Heading | 36px | 700 | 1.22 | -0.5px |</p>
<p>| Body | 16px | 400 | 1.38 | normal |</p>
<h3 class="md-h3">Components</h3>
<p>Buttons use 12px radius (rounded but not pill). Subtle shadows (`rgba(0,0,0,0.03) 0px 4px 24px`) and green accent (#149e61) for positive states.</p>
<h3 class="md-h3">Do&#x27;s and Don&#x27;ts</h3>
<p>Use Kraken Purple (#7132f5) for CTAs and links. Apply 12px radius on all buttons. Don&#x27;t use pill buttons — 12px is the max radius for buttons.</p>"""

DESIGN_BODIES["lamborghini"] = """<h3 class="md-h3">Overview</h3>
<p>Lamborghini&#x27;s website is a cathedral of darkness — a digital stage where jet-black surfaces stretch infinitely and every element emerges from the void like a machine under a spotlight. The page is almost entirely black.</p>
<p>Typography is the voice of this darkness. LamboType — a custom Neo-Grotesk typeface with 12° angled terminals inspired by aerodynamic car lines — is used for everything from 120px uppercase display headlines to 10px micro labels.</p>
<h3 class="md-h3">Key Characteristics</h3>
<ul>
<li>True black (#000000) dominant surfaces with white and gold (#FFC000) as the only relief colors</li>
<li>LamboType custom Neo-Grotesk font</li>
<li>Lamborghini Gold (#FFC000) as the sole accent color</li>
<li>All-uppercase display typography at extreme scales (120px, 80px, 54px)</li>
<li>Zero border-radius on buttons — sharp, angular rectangles</li>
</ul>
<h3 class="md-h3">Do&#x27;s and Don&#x27;ts</h3>
<p>Use absolute black (#000000) as the primary background. Apply Lamborghini Gold (#FFC000) exclusively for primary CTA buttons. Set all display headings in uppercase. Use zero border-radius on buttons and cards.</p>"""

DESIGN_BODIES["lovable"] = """<h3 class="md-h3">Overview</h3>
<p>Lovable&#x27;s website radiates warmth through restraint. The entire page sits on a creamy, parchment-toned background (#f7f4ed) that immediately separates it from the cold-white conventions of most developer tool sites.</p>
<p>The custom Camera Plain Variable typeface is the system&#x27;s secret weapon. Unlike geometric sans-serifs that signal &quot;tech company,&quot; Camera Plain has a humanist warmth — slightly rounded terminals, organic curves, and a comfortable reading rhythm.</p>
<h3 class="md-h3">Key Characteristics</h3>
<ul>
<li>Warm parchment background (#f7f4ed)</li>
<li>Camera Plain Variable typeface with humanist warmth</li>
<li>Opacity-driven color system: all grays derived from #1c1c1c at varying transparency levels</li>
<li>Inset shadow technique on buttons</li>
<li>Full-pill radius (9999px) used extensively for action buttons</li>
</ul>
<h3 class="md-h3">Do&#x27;s and Don&#x27;ts</h3>
<p>Use the warm cream background (#f7f4ed) as the page foundation. Use Camera Plain Variable at display sizes with negative letter-spacing. Derive all grays from #1c1c1c at varying opacity levels.</p>"""

DESIGN_BODIES["mastercard"] = """<h3 class="md-h3">Overview</h3>
<p>Mastercard&#x27;s experience reads like a warm, editorial magazine built from soft stone and signal orange. The canvas is a muted putty-cream (#F3F0EE) — not white, not gray, but a color that feels like the paper of a premium annual report.</p>
<p>The dominant visual gesture is the oversized radius: heroes carry 40-point corners, cards go fully pill-shaped, service images are cropped into circular orbits.</p>
<h3 class="md-h3">Key Characteristics</h3>
<ul>
<li>Warm cream canvas (#F3F0EE) replaces traditional white</li>
<li>Extreme border-radius as design language: 40px, 99px, 1000px dominate</li>
<li>Circular image portraits with attached white satellite-CTAs</li>
<li>Black primary CTAs with 20px radius</li>
<li>Floating pill-shaped navigation</li>
</ul>
<h3 class="md-h3">Do&#x27;s and Don&#x27;ts</h3>
<p>Use Canvas Cream (#F3F0EE) as the default body background. Mask service imagery as perfect circles. Keep primary CTAs as Ink Black pills (20px radius). Don&#x27;t use pure white as a page background.</p>"""

DESIGN_BODIES["raycast"] = """<h3 class="md-h3">Overview</h3>
<p>Raycast&#x27;s marketing site reads like an extended product screenshot. The chrome IS the in-product command palette at marketing scale: pure near-black canvas (#07080a), hairline 1px borders, command-palette-style cards, Inter typography with the ss03 stylistic set enabled site-wide, a single white CTA pill.</p>
<h3 class="md-h3">Key Characteristics</h3>
<ul>
<li>Single dark surface mode with a 4-step surface ladder: #07080a → #0d0d0d → #101111 → #121212</li>
<li>White CTA pill (#ffffff) is the universal primary action</li>
<li>Inter typography with font-feature-settings: &quot;calt&quot;, &quot;kern&quot;, &quot;liga&quot;, &quot;ss03&quot;</li>
<li>Hairline 1px borders carry every card edge</li>
<li>Saturated category accents reserved for extension tile imagery</li>
</ul>
<h3 class="md-h3">Do&#x27;s and Don&#x27;ts</h3>
<p>Render the entire site in one continuous dark mode. Use white pill for every primary CTA. Build elevation from the surface-color ladder. Enable ss03 stylistic set on Inter. Never use drop shadows on cards.</p>"""

DESIGN_BODIES["runwayml"] = """<h3 class="md-h3">Overview</h3>
<p>Runway&#x27;s interface is a cinematic reel brought to life as a website — a dark, editorial, film-production-grade design where full-bleed photography and video ARE the primary UI elements.</p>
<p>The design language is built on a single typeface — abcNormal — a clean, geometric sans-serif that handles everything from 48px display headlines to 11px uppercase labels.</p>
<h3 class="md-h3">Key Characteristics</h3>
<ul>
<li>Cinematic full-bleed photography and video as primary UI elements</li>
<li>Single typeface system: abcNormal for everything</li>
<li>Dark-dominant palette with cool-toned neutrals</li>
<li>Zero shadows, minimal borders</li>
<li>Tight display typography (line-height 1.0) with negative tracking</li>
</ul>
<h3 class="md-h3">Do&#x27;s and Don&#x27;ts</h3>
<p>Use full-bleed cinematic photography as the primary visual element. Use abcNormal for all text. Keep display line-heights at 1.0 with negative letter-spacing. Maintain zero shadows.</p>"""

DESIGN_BODIES["sanity"] = """<h3 class="md-h3">Overview</h3>
<p>Sanity&#x27;s website is a developer-content platform rendered as a nocturnal command center — dark, precise, and deeply structured. The entire experience sits on a near-black canvas (#0b0b0b).</p>
<p>The signature typographic voice is waldenburgNormal — a distinctive, slightly geometric sans-serif with tight negative letter-spacing (-0.32px to -4.48px at display sizes). IBM Plex Mono handles code and technical labels.</p>
<h3 class="md-h3">Key Characteristics</h3>
<ul>
<li>Near-black canvas (#0b0b0b) as the default, natural environment</li>
<li>waldenburgNormal with extreme negative tracking at display sizes</li>
<li>Pure achromatic gray scale</li>
<li>Vivid accent punctuation: neon green, electric blue (#0052ef), coral-red (#f36458)</li>
<li>Pill-shaped primary buttons (99999px radius)</li>
</ul>
<h3 class="md-h3">Do&#x27;s and Don&#x27;ts</h3>
<p>Use the achromatic gray scale as the foundation. Apply Electric Blue (#0052ef) as the universal hover state. Keep primary CTAs as full-pill shapes with coral-red (#f36458).</p>"""

DESIGN_BODIES["spotify"] = """<h3 class="md-h3">Overview</h3>
<p>Spotify&#x27;s web interface is a dark, immersive music player that wraps listeners in a near-black cocoon (#121212, #181818, #1f1f1f) where album art and content become the primary source of color.</p>
<p>The typography uses SpotifyMixUI and SpotifyMixUITitle — proprietary fonts from the CircularSp family. Buttons use uppercase with positive letter-spacing (1.4px–2px).</p>
<h3 class="md-h3">Key Characteristics</h3>
<ul>
<li>Near-black immersive dark theme — UI disappears behind content</li>
<li>Spotify Green (#1ed760) as singular brand accent</li>
<li>Pill buttons (500px–9999px) and circular controls (50%)</li>
<li>Uppercase button labels with wide letter-spacing</li>
<li>Heavy shadows on elevated elements</li>
</ul>
<h3 class="md-h3">Do&#x27;s and Don&#x27;ts</h3>
<p>Use near-black backgrounds. Apply Spotify Green only for play controls and active states. Use pill shape for all buttons. Apply uppercase + wide letter-spacing on button labels.</p>"""

DESIGN_BODIES["starbucks"] = """<h3 class="md-h3">Overview</h3>
<p>Starbucks&#x27; design system is a warm, confident retail flagship wearing the green of their storefront apron across every surface. The canvas alternates between neutral-warm cream (#f2f0eb) and ceramic off-white (#edebe9).</p>
<p>The proprietary SoDoSans typeface sits across nearly every surface. Greens come in four calibrated shades (Starbucks, Accent, House, Uplift) each mapped to a specific surface role.</p>
<h3 class="md-h3">Key Characteristics</h3>
<ul>
<li>Four-tier green brand system (Starbucks / Accent / House / Uplift)</li>
<li>Gold reserved for Rewards-status moments only</li>
<li>Warm-neutral canvas (#f2f0eb / #edebe9) instead of cold white</li>
<li>Full-pill buttons (50px radius) universal</li>
<li>Floating &quot;Frap&quot; circular CTA (56px, Green Accent fill)</li>
</ul>
<h3 class="md-h3">Do&#x27;s and Don&#x27;ts</h3>
<p>Use Neutral Warm (#f2f0eb) as page canvas. Map green tiers to their intended role. Keep tracking tight at -0.01em. Use 50px full-pill radius on every button.</p>"""

DESIGN_BODIES["tesla"] = """<h3 class="md-h3">Overview</h3>
<p>Tesla&#x27;s website is an exercise in radical subtraction — a digital showroom where the product is everything and the interface is almost nothing.</p>
<p>The color philosophy is almost ascetic: a single blue (#3E6AE1) for primary calls to action, three shades of dark gray for text hierarchy, and white for everything else.</p>
<h3 class="md-h3">Key Characteristics</h3>
<ul>
<li>Full-viewport hero sections dominated by cinematic car photography</li>
<li>Near-zero UI decoration: no shadows, no gradients, no borders</li>
<li>Single accent color — Electric Blue (#3E6AE1)</li>
<li>Universal Sans font family (Display + Text)</li>
<li>Photography-first presentation</li>
</ul>
<h3 class="md-h3">Do&#x27;s and Don&#x27;ts</h3>
<p>Let photography dominate every screen. Use Electric Blue (#3E6AE1) exclusively for primary CTAs. Maintain viewport-height sections. Keep typography at weight 400-500 only.</p>"""

DESIGN_BODIES["theverge"] = """<h3 class="md-h3">Overview</h3>
<p>The Verge&#x27;s 2024 redesign feels like somebody wired a Condé Nast magazine to a chiptune soundboard. The canvas is almost-black (#131313), headlines are built from Manuka at up to 107px, and the whole page is peppered with acid-mint #3cffd0 and ultraviolet #5200ff.</p>
<h3 class="md-h3">Key Characteristics</h3>
<ul>
<li>Near-black editorial canvas (#131313) — no light mode</li>
<li>Acid-mint #3cffd0 + ultraviolet #5200ff as hazard-tape accents</li>
<li>Massive Manuka display headlines up to 107px</li>
<li>Fully saturated color-block story tiles on a dark page</li>
<li>Timeline &quot;StoryStream&quot; feed with mono uppercase timestamps</li>
</ul>
<h3 class="md-h3">Do&#x27;s and Don&#x27;ts</h3>
<p>Use #131313 as the canvas for every view. Use Manuka exclusively at 60px+ for hero headlines. Round everything: 20px for cards, 24px for feature cards. Use PolySans Mono for UPPERCASE labels.</p>"""

def make_preview(c):
    """Generate a preview dashboard section matching the brand style."""
    pid = c["id"]
    cn = c["name"]
    cu = c["url"]
    bg = c["canvas"]
    fg = c["ink"]
    pr = c["primary"]
    
    if pid == "kraken":
        return f"""<div class="preview-platform" style="background:{bg};color:{fg}">
  <div class="pu-header" style="display:flex;align-items:center;justify-content:space-between;padding:12px 20px;border-bottom:1px solid #dedee5">
    <strong style="font-size:15px;color:{fg}">{cn}</strong>
    <div style="display:flex;gap:12px;font-size:11px;color:#686b82">
      <span data-lang="explore">Explore</span><span data-lang="learn_more">Learn More</span><span>API</span>
    </div>
  </div>
  <div style="padding:16px 20px">
    <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-bottom:12px">
      <div style="background:#ffffff;border-radius:12px;padding:12px;border:1px solid #dedee5;text-align:center"><div style="font-size:10px;color:#686b82;margin-bottom:2px">BTC/USD</div><div style="font-size:18px;font-weight:700;color:{fg}">$67,432</div></div>
      <div style="background:#ffffff;border-radius:12px;padding:12px;border:1px solid #dedee5;text-align:center"><div style="font-size:10px;color:#686b82;margin-bottom:2px">ETH/USD</div><div style="font-size:18px;font-weight:700;color:{fg}">$3,521</div></div>
      <div style="background:#ffffff;border-radius:12px;padding:12px;border:1px solid #dedee5;text-align:center"><div style="font-size:10px;color:#686b82;margin-bottom:2px">Volume</div><div style="font-size:18px;font-weight:700;color:{fg}">$2.4B</div></div>
    </div>
    <div style="background:{pr};border-radius:12px;padding:14px;text-align:center">
      <div style="font-size:13px;font-weight:600;color:#ffffff" data-lang="get_started">Get Started with Kraken</div>
    </div>
  </div>
  <div style="border-top:1px solid #dedee5;padding:12px 20px;text-align:center;font-size:10px;color:#686b82">&copy; Kraken</div>
</div>"""
    elif pid == "lamborghini":
        return f"""<div class="preview-media" style="background:#000000;color:#ffffff">
  <div style="padding:16px 20px;text-align:center;border-bottom:1px solid #202020">
    <span style="font-size:10px;color:#7D7D7D;text-transform:uppercase;letter-spacing:2px">Lamborghini</span>
  </div>
  <div style="background:#000000;padding:48px 20px;text-align:center">
    <div style="font-size:11px;color:#ffffff;text-transform:uppercase;letter-spacing:1px">The New</div>
    <div style="border:1px solid {pr};display:inline-block;padding:14px 28px;margin-top:12px">
      <span style="color:{pr};font-size:14px;text-transform:uppercase;letter-spacing:2px">Discover More</span>
    </div>
  </div>
  <div style="border-top:1px solid #202020;padding:12px 20px;text-align:center;font-size:10px;color:#7D7D7D">&copy; Lamborghini</div>
</div>"""
    elif pid == "lovable":
        return f"""<div class="preview-platform" style="background:{bg};color:{fg}">
  <div class="pu-header" style="display:flex;align-items:center;justify-content:space-between;padding:12px 20px;border-bottom:1px solid #eceae4">
    <strong style="font-size:15px;color:{fg}">{cn}</strong>
    <div style="display:flex;gap:12px;font-size:11px;color:#5f5f5d">
      <span data-lang="features">Features</span><span>Docs</span><span data-lang="get_started">Get Started</span>
    </div>
  </div>
  <div style="padding:16px 20px">
    <div style="background:#ffffff;border:1px solid #eceae4;border-radius:12px;padding:16px;margin-bottom:8px">
      <div style="font-size:16px;font-weight:600;color:{fg};margin-bottom:4px" data-lang="hero_title">Build with Lovable</div>
      <div style="font-size:13px;color:#5f5f5d" data-lang="hero_desc">AI-powered full-stack development</div>
    </div>
    <div style="display:grid;grid-template-columns:repeat(2,1fr);gap:8px">
      <div style="background:#ffffff;border:1px solid #eceae4;border-radius:8px;padding:12px;text-align:center">
        <div style="font-size:20px;font-weight:600;color:{fg}">10M+</div>
        <div style="font-size:11px;color:#5f5f5d" data-lang="stats_users">Active Users</div>
      </div>
      <div style="background:#ffffff;border:1px solid #eceae4;border-radius:8px;padding:12px;text-align:center">
        <div style="font-size:20px;font-weight:600;color:{fg}">99.9%</div>
        <div style="font-size:11px;color:#5f5f5d" data-lang="stats_uptime">Uptime</div>
      </div>
    </div>
  </div>
  <div style="border-top:1px solid #eceae4;padding:12px 20px;text-align:center;font-size:10px;color:#5f5f5d">&copy; Lovable</div>
</div>"""
    elif pid == "mastercard":
        return f"""<div class="preview-platform" style="background:{bg};color:{fg}">
  <div class="pu-header" style="display:flex;align-items:center;justify-content:space-between;padding:12px 20px;border-bottom:1px solid #D1CDC7">
    <strong style="font-size:15px;color:{fg}">{cn}</strong>
    <div style="display:flex;gap:12px;font-size:11px;color:#696969">
      <span>Personal</span><span>Business</span><span>Wealth</span>
    </div>
  </div>
  <div style="padding:20px">
    <div style="text-align:center;margin-bottom:16px">
      <div style="width:80px;height:80px;border-radius:50%;background:{pr};margin:0 auto 8px"></div>
      <div style="font-size:13px;font-weight:600;color:{fg}">Priceless</div>
    </div>
    <div style="background:#ffffff;border-radius:20px;padding:14px;text-align:center">
      <div style="font-size:12px;color:#696969">World-Class Experiences</div>
      <div style="background:{pr};border-radius:20px;padding:8px 24px;display:inline-block;margin-top:8px">
        <span style="color:{bg};font-size:12px">Explore</span>
      </div>
    </div>
  </div>
  <div style="border-top:1px solid #D1CDC7;padding:12px 20px;text-align:center;font-size:10px;color:#696969;background:{pr}">
    <span style="color:#ffffff">&copy; Mastercard</span>
  </div>
</div>"""
    elif pid == "raycast":
        return f"""<div class="preview-platform" style="background:#07080a;color:#ffffff">
  <div class="pu-header" style="display:flex;align-items:center;justify-content:space-between;padding:12px 20px;border-bottom:1px solid #242728">
    <strong style="font-size:15px;color:#f4f4f6">{cn}</strong>
    <div style="display:flex;gap:12px;font-size:11px;color:#cdcdcd">
      <span>Store</span><span>AI</span><span>Pricing</span>
    </div>
  </div>
  <div style="padding:16px 20px">
    <div style="background:#0d0d0d;border:1px solid #242728;border-radius:10px;padding:0;margin-bottom:8px">
      <div style="display:flex;align-items:center;padding:8px 12px;border-bottom:1px solid #242728">
        <span style="color:#9c9c9d;font-size:12px">⌘</span>
        <span style="color:#cdcdcd;font-size:13px;margin-left:8px">Search Raycast...</span>
      </div>
      <div style="padding:6px 12px;background:#121212;border-radius:6px;margin:4px 8px">
        <span style="color:#ffffff;font-size:13px">→ Install Extension</span>
      </div>
    </div>
    <div style="background:{pr};border-radius:8px;padding:8px 16px;text-align:center">
      <span style="color:#000000;font-size:12px;font-weight:500">Download</span>
    </div>
  </div>
  <div style="border-top:1px solid #242728;padding:12px 20px;text-align:center;font-size:10px;color:#9c9c9d">&copy; Raycast</div>
</div>"""
    elif pid == "runwayml":
        return f"""<div class="preview-media" style="background:#000000;color:#ffffff">
  <div style="display:flex;align-items:center;justify-content:space-between;padding:12px 20px;border-bottom:1px solid #27272a">
    <strong style="font-size:15px;color:#ffffff">{cn}</strong>
    <div style="display:flex;gap:14px;font-size:11px;color:#767d88">
      <span>Research</span><span>Product</span><span>Company</span>
    </div>
  </div>
  <div style="background:linear-gradient(180deg,#1a1a1a 0%,#000000 100%);padding:36px 20px;text-align:center">
    <div style="font-size:28px;font-weight:400;color:#ffffff;margin-bottom:4px">Runway</div>
    <div style="font-size:12px;color:#767d88">Research &amp; Deployment</div>
  </div>
  <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:4px;padding:8px">
    <div style="background:#1a1a1a;aspect-ratio:1;border-radius:4px"></div>
    <div style="background:#1a1a1a;aspect-ratio:1;border-radius:4px"></div>
    <div style="background:#1a1a1a;aspect-ratio:1;border-radius:4px"></div>
  </div>
  <div style="border-top:1px solid #27272a;padding:12px 20px;text-align:center;font-size:10px;color:#767d88">&copy; Runway</div>
</div>"""
    elif pid == "sanity":
        return f"""<div class="preview-platform" style="background:#0b0b0b;color:#ffffff">
  <div class="pu-header" style="display:flex;align-items:center;justify-content:space-between;padding:12px 20px;border-bottom:1px solid #212121">
    <strong style="font-size:15px;color:#ffffff">{cn}</strong>
    <div style="display:flex;gap:12px;font-size:11px;color:#b9b9b9">
      <span>Platform</span><span>Pricing</span><span>Docs</span>
    </div>
  </div>
  <div style="padding:16px 20px">
    <div style="background:#212121;border:1px solid #353535;border-radius:6px;padding:16px;margin-bottom:8px">
      <div style="font-size:24px;font-weight:400;color:#ffffff;letter-spacing:-0.96px;margin-bottom:4px">Structured Content</div>
      <div style="font-size:13px;color:#b9b9b9">Headless CMS Platform</div>
    </div>
    <div style="background:{pr};border-radius:99999px;padding:8px 16px;text-align:center">
      <span style="color:#ffffff;font-size:14px">Get Started</span>
    </div>
  </div>
  <div style="border-top:1px solid #212121;padding:12px 20px;text-align:center;font-size:10px;color:#b9b9b9">&copy; Sanity</div>
</div>"""
    elif pid == "spotify":
        return f"""<div class="preview-platform" style="background:#121212;color:#ffffff">
  <div class="pu-header" style="display:flex;align-items:center;justify-content:space-between;padding:12px 20px;border-bottom:1px solid #1f1f1f">
    <strong style="font-size:15px;color:#ffffff">{cn}</strong>
    <div style="display:flex;gap:12px;font-size:11px;color:#b3b3b3">
      <span>Home</span><span>Search</span><span>Library</span>
    </div>
  </div>
  <div style="padding:16px 20px">
    <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-bottom:8px">
      <div style="background:#282828;border-radius:6px;padding:12px"><div style="width:100%;aspect-ratio:1;background:#333;border-radius:4px;margin-bottom:6px"></div><div style="font-size:11px;font-weight:600;color:#ffffff">Playlist 1</div></div>
      <div style="background:#282828;border-radius:6px;padding:12px"><div style="width:100%;aspect-ratio:1;background:#333;border-radius:4px;margin-bottom:6px"></div><div style="font-size:11px;font-weight:600;color:#ffffff">Playlist 2</div></div>
      <div style="background:#282828;border-radius:6px;padding:12px"><div style="width:100%;aspect-ratio:1;background:#333;border-radius:4px;margin-bottom:6px"></div><div style="font-size:11px;font-weight:600;color:#ffffff">Playlist 3</div></div>
    </div>
    <div style="background:{pr};border-radius:500px;padding:8px 32px;text-align:center;display:inline-block;width:100%">
      <span style="color:#000000;font-size:13px;font-weight:700;text-transform:uppercase;letter-spacing:1.4px">Play</span>
    </div>
  </div>
  <div style="border-top:1px solid #1f1f1f;padding:12px 20px;text-align:center;font-size:10px;color:#b3b3b3">&copy; Spotify</div>
</div>"""
    elif pid == "starbucks":
        return f"""<div class="preview-platform" style="background:{bg};color:{fg}">
  <div class="pu-header" style="display:flex;align-items:center;justify-content:space-between;padding:12px 20px;border-bottom:1px solid #d4e9e2">
    <strong style="font-size:15px;color:#006241">{cn}</strong>
    <div style="display:flex;gap:12px;font-size:11px;color:#006241">
      <span>Menu</span><span>Rewards</span><span>Gift Cards</span>
    </div>
  </div>
  <div style="padding:16px 20px">
    <div style="background:#1E3932;border-radius:12px;padding:16px;margin-bottom:8px;text-align:center">
      <div style="font-size:16px;font-weight:600;color:#ffffff;margin-bottom:2px">Rewards</div>
      <div style="font-size:11px;color:rgba(255,255,255,0.7)">Free coffee is just the beginning</div>
    </div>
    <div style="background:{pr};border-radius:50px;padding:7px 16px;text-align:center">
      <span style="color:#ffffff;font-size:14px;font-weight:600">Join now</span>
    </div>
  </div>
  <div style="border-top:1px solid #d4e9e2;padding:12px 20px;text-align:center;font-size:10px;color:rgba(0,0,0,0.58)">&copy; Starbucks</div>
</div>"""
    elif pid == "tesla":
        return f"""<div class="preview-media" style="background:#ffffff;color:#171A20">
  <div style="display:flex;align-items:center;justify-content:space-between;padding:12px 20px">
    <strong style="font-size:14px;letter-spacing:2px;text-transform:uppercase">{cn}</strong>
    <div style="display:flex;gap:16px;font-size:12px;color:#5C5E62">
      <span>Vehicles</span><span>Energy</span><span>Charging</span>
    </div>
  </div>
  <div style="background:#F4F4F4;padding:40px 20px;text-align:center">
    <div style="font-size:28px;font-weight:500;color:#171A20;margin-bottom:2px">Model Y</div>
    <div style="font-size:14px;color:#393C41;margin-bottom:16px">From $41,490</div>
    <div style="display:flex;gap:12px;justify-content:center">
      <div style="background:{pr};border-radius:4px;padding:8px 24px"><span style="color:#ffffff;font-size:13px">Order Now</span></div>
      <div style="background:#ffffff;border:1px solid #393C41;border-radius:4px;padding:8px 24px"><span style="color:#393C41;font-size:13px">View Inventory</span></div>
    </div>
  </div>
  <div style="border-top:1px solid #EEEEEE;padding:12px 20px;text-align:center;font-size:10px;color:#5C5E62">&copy; Tesla</div>
</div>"""
    elif pid == "theverge":
        return f"""<div class="preview-platform" style="background:#131313;color:#ffffff">
  <div class="pu-header" style="display:flex;align-items:center;justify-content:space-between;padding:12px 20px;border-bottom:1px solid #2d2d2d">
    <strong style="font-size:28px;font-weight:900;color:#ffffff;font-family:Impact,sans-serif">{cn}</strong>
    <div style="display:flex;gap:12px;font-size:10px;color:#949494;text-transform:uppercase;letter-spacing:1.5px">
      <span>Tech</span><span>Science</span><span>Culture</span>
    </div>
  </div>
  <div style="padding:12px;display:grid;grid-template-columns:repeat(2,1fr);gap:8px">
    <div style="background:{pr};border-radius:20px;padding:20px;color:#000000">
      <div style="font-size:10px;text-transform:uppercase;letter-spacing:1px;margin-bottom:4px">Latest</div>
      <div style="font-size:16px;font-weight:700">Review: New Tech</div>
    </div>
    <div style="background:#5200ff;border-radius:20px;padding:20px;color:#ffffff">
      <div style="font-size:10px;text-transform:uppercase;letter-spacing:1px;margin-bottom:4px">Science</div>
      <div style="font-size:16px;font-weight:700">Deep Dive</div>
    </div>
  </div>
  <div style="border-top:1px solid #2d2d2d;padding:12px 20px;text-align:center;font-size:10px;color:#949494">&copy; The Verge</div>
</div>"""
    return f"""<div class="preview-platform" style="background:{bg};color:{fg}">
  <div class="pu-header" style="display:flex;align-items:center;justify-content:space-between;padding:12px 20px;border-bottom:1px solid #333">
    <strong style="font-size:15px;color:{fg}">{cn}</strong>
    <div style="display:flex;gap:12px;font-size:11px">Explore</div>
  </div>
  <div style="padding:16px 20px;text-align:center">
    <div style="border:2px solid {pr};border-radius:12px;padding:24px;margin-bottom:8px">
      <div style="font-size:18px;font-weight:600;color:{fg};margin-bottom:4px">{cn}</div>
      <div style="font-size:11px;color:#888">Design System Preview</div>
    </div>
  </div>
  <div style="border-top:1px solid #333;padding:12px 20px;text-align:center;font-size:10px;color:#888">&copy; {cn}</div>
</div>"""

def make_palette_html(colors):
    parts = []
    for name, hexval in colors:
        if hexval.startswith("rgba") or hexval.startswith("rgb"):
            tc = "#ffffff"
        else:
            try:
                h = hexval.lstrip("#")
                tc = "#ffffff" if sum(int(h[i:i+2], 16) for i in (0, 2, 4)) < 384 else "#000000"
            except:
                tc = "#ffffff"
        parts.append(f'<div class="swatch-card" style="background:{hexval}"><div class="swatch-label" style="color:{tc}"><strong>{name}</strong><span>{hexval}</span></div></div>')
    return "".join(parts)

def make_typo_html(typos):
    parts = []
    for name, font, size, weight, lh, ls in typos:
        parts.append(f'<div class="type-card"><div class="type-sample" style="font-family:\'{font}\';font-size:{size};font-weight:{weight};line-height:{lh};letter-spacing:{ls}">{name}</div><div class="type-meta"><strong>{name}</strong><span>{size} &middot; weight {weight}</span></div></div>')
    return "".join(parts)

def make_comp_html(comps):
    parts = []
    for name, bg, tc, rad in comps:
        rad_str = f"{rad}px" if rad < 9999 else f"{rad}px"
        if rad == 50:
            rad_str = "50%"
        parts.append(f'<div class="comp-card"><div class="comp-preview" style="background:{bg};color:{tc};border-radius:{rad_str};padding:10px 18px">{name}</div><div class="comp-meta"><strong>{name}</strong></div></div>')
    return "".join(parts)

def make_radius_html(rads, pr):
    parts = []
    for r in rads:
        if r >= 9999:
            label = "pill"
            r_str = "9999px"
        elif r == 50:
            label = "50%"
            r_str = "50%"
        else:
            label = str(r)
            r_str = f"{r}px"
        parts.append(f'<div class="radius-item"><div class="radius-sample" style="border-radius:{r_str};width:48px;height:48px;background:{pr}"></div><span class="radius-label">{label} ({r}px)</span></div>')
    return "".join(parts)

def generate_file(c):
    pid = c["id"]
    cn = c["name"]
    cu = c["url"]
    desc = esc(c["desc"])
    desc_short = short_desc(c["desc"])
    
    pal = make_palette_html(c["colors"])
    typ = make_typo_html(c["typography"])
    comp = make_comp_html(c["components"])
    rad = make_radius_html(c["radius"], c["primary"])
    prev = make_preview(c)
    body_en = DESIGN_BODIES.get(pid, "<p>Design system details</p>")
    
    total_colors = len(c["colors"])
    total_typo = len(c["typography"])
    total_comp = len(c["components"])
    total_rad = len(c["radius"])
    
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{cn} Design System &mdash; Everyone's Design</title>
<meta name="description" content="{desc_short}">
<meta name="keywords" content="{cn}, design system, UI design, design tokens, color palette, typography, brand design">
<meta name="robots" content="index, follow">
<meta name="google-site-verification" content="90ObN9YY1jH6ZHRfL3tGx5HvKoHC8boT6jdFhbSe80s">
<meta name="naver-site-verification" content="67009018b9cb68ec475b6a10b2e74042cf8d007b">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-HR5F82LKBW"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
  gtag('config', 'G-HR5F82LKBW');
</script>

<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-1955893232253258" crossorigin="anonymous"></script>
<link rel="canonical" href="https://everyonesdesign.pages.dev/companies/{pid}.html">
<link rel="alternate" hreflang="en" href="https://everyonesdesign.pages.dev/companies/{pid}.html">
<link rel="alternate" hreflang="ko" href="https://everyonesdesign.pages.dev/companies/{pid}.html?lang=ko">
<link rel="alternate" hreflang="ja" href="https://everyonesdesign.pages.dev/companies/{pid}.html?lang=ja">
<link rel="alternate" hreflang="x-default" href="https://everyonesdesign.pages.dev/companies/{pid}.html">
<meta property="og:type" content="article">
<meta property="og:title" content="{cn} Design System &mdash; Everyone's Design">
<meta property="og:description" content="{desc_short}">
<meta property="og:url" content="https://everyonesdesign.pages.dev/companies/{pid}.html">
<meta property="og:site_name" content="Everyone's Design">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{cn} Design System &mdash; Everyone's Design">
<meta name="twitter:description" content="{desc_short}">
<script type="application/ld+json">{{
"@context":"https://schema.org",
"@type":"Article",
"headline":"{cn} Design System",
"description":"{desc_short}",
"url":"https://everyonesdesign.pages.dev/companies/{pid}.html",
"inLanguage":"en",
"about":{{"@type":"Thing","name":"{cn} Design System"}},
"publisher":{{"@type":"Organization","name":"{cn}","url":"{cu}"}},
"mainEntityOfPage":{{"@type":"WebPage","@id":"https://everyonesdesign.pages.dev/companies/{pid}.html"}}
}}</script>
<script type="application/ld+json">{{
"@context":"https://schema.org",
"@type":"BreadcrumbList",
"itemListElement":[
{{"@type":"ListItem","position":1,"name":"Everyone's Design","item":"https://everyonesdesign.pages.dev/"}},
{{"@type":"ListItem","position":2,"name":"{cn}","item":"https://everyonesdesign.pages.dev/companies/{pid}.html"}}
]}}</script>
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
:root{{--bg:#0a0a0a;--text:#f5f5f7;--card:#141414;--card-border:#222;--muted:#555;--soft:#86868b;--lang-bar-bg:rgba(10,10,10,0.95);--lang-bar-border:#222;--btn-border:#333;--btn-color:#666;--btn-active-bg:#ffffff;--btn-active-color:#000000;--footer-border:#222;--h2-border:#222;--body-section-bg:#141414}}
body.light{{--bg:#ffffff;--text:#1d1d1f;--card:#f5f5f7;--card-border:#e5e5e5;--muted:#999;--soft:#6e6e73;--lang-bar-bg:rgba(255,255,255,0.95);--lang-bar-border:#e5e5e5;--btn-border:#d2d2d7;--btn-color:#86868b;--btn-active-bg:#0071e3;--btn-active-color:#ffffff;--footer-border:#e5e5e5;--h2-border:#e5e5e5;--body-section-bg:#f5f5f7}}
body{{font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif;background:var(--bg);color:var(--text);transition:background .2s,color .2s}}
.lang-bar{{position:sticky;top:0;z-index:100;background:var(--lang-bar-bg);backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px);border-bottom:1px solid var(--lang-bar-border);padding:0 24px;height:48px;display:flex;align-items:center;justify-content:space-between}}
.lang-bar .lang-left a{{color:var(--soft);text-decoration:none;font-size:13px;transition:color .15s}}
.lang-bar .lang-left a:hover{{color:var(--text)}}
.lang-bar .lang-right{{display:flex;align-items:center;gap:8px}}
.lang-selector{{display:flex;gap:4px}}
.lang-btn{{background:transparent;border:1px solid var(--btn-border);color:var(--btn-color);border-radius:6px;padding:4px 10px;font-size:12px;cursor:pointer;transition:all .15s;font-weight:500;font-family:inherit}}
.lang-btn.active{{background:var(--btn-active-bg);color:var(--btn-active-color);border-color:var(--btn-active-bg)}}
.lang-btn:hover:not(.active){{color:var(--text);border-color:var(--soft)}}
.theme-btn{{background:transparent;border:1px solid var(--btn-border);color:var(--btn-color);border-radius:6px;padding:4px 10px;font-size:12px;cursor:pointer;transition:all .15s;font-weight:500;font-family:inherit}}
.theme-btn:hover{{color:var(--text);border-color:var(--soft)}}
.breadcrumb{{max-width:1200px;margin:0 auto;padding:16px 24px 0;font-size:12px;color:var(--muted)}}
.breadcrumb a{{color:var(--soft);text-decoration:none}}
.breadcrumb a:hover{{color:var(--text)}}
.hero{{max-width:1200px;margin:0 auto;padding:32px 24px 20px}}
.hero h1{{font-size:28px;font-weight:700;letter-spacing:-0.5px}}
.hero .desc-text{{font-size:13px;color:var(--soft);margin-top:6px;line-height:1.6;max-width:800px}}
.section{{max-width:1200px;margin:0 auto;padding:0 24px 32px}}
.section h2{{font-size:16px;font-weight:600;margin-bottom:12px;padding-bottom:5px;border-bottom:1px solid var(--h2-border)}}
.palette-grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(130px,1fr));gap:5px}}
.swatch-card{{border-radius:8px;padding:14px;min-height:64px;display:flex;align-items:flex-end;cursor:default}}
.swatch-card:hover{{transform:scale(1.03);transition:transform .15s}}
.swatch-label{{display:flex;flex-direction:column;gap:1px;font-size:11px}}
.swatch-label strong{{font-size:11px;font-weight:600}}
.types-grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:8px}}
.type-card{{background:var(--card);border-radius:10px;padding:14px;border:1px solid var(--card-border)}}
.type-sample{{white-space:nowrap;overflow:hidden;text-overflow:ellipsis;margin-bottom:8px;color:var(--text)}}
.type-meta{{font-size:11px;color:var(--muted)}}
.type-meta strong{{display:block;font-size:12px;color:var(--soft)}}
.comps-grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(160px,1fr));gap:8px}}
.comp-card{{background:var(--card);border-radius:10px;padding:14px;border:1px solid var(--card-border)}}
.comp-preview{{text-align:center;margin-bottom:8px;font-size:12px;font-weight:500}}
.comp-meta{{font-size:11px;color:var(--muted)}}
.comp-meta strong{{display:block;font-size:12px;color:var(--soft)}}
.radius-grid{{display:flex;flex-wrap:wrap;gap:14px;align-items:center}}
.radius-item{{display:flex;flex-direction:column;align-items:center;gap:4px}}
.radius-sample{{flex-shrink:0;border:2px solid var(--card-border)}}
.radius-label{{font-size:11px;color:var(--muted)}}
.body-section{{background:var(--body-section-bg);border-radius:12px;padding:24px;max-height:400px;overflow-y:auto;border:1px solid var(--card-border)}}
.body-section::-webkit-scrollbar{{width:6px}}
.body-section::-webkit-scrollbar-thumb{{background:var(--card-border);border-radius:3px}}
.body-section .md-h3{{font-size:15px;font-weight:600;margin:16px 0 7px;color:var(--text)}}
.body-section .md-h4{{font-size:12px;font-weight:600;margin:10px 0 5px;color:var(--soft)}}
.body-section p{{margin:4px 0;font-size:13px;line-height:1.6;color:var(--soft)}}
.body-section ul{{margin:4px 0;padding-left:16px}}
.body-section li{{margin:2px 0;font-size:13px;color:var(--soft)}}
.body-section strong{{color:var(--text)}}
.empty-state{{color:var(--muted);font-size:13px;padding:6px 0}}
.preview-wrap{{background:var(--body-section-bg);border-radius:14px;overflow:hidden;border:1px solid var(--card-border)}}
footer{{text-align:center;padding:24px;color:var(--muted);font-size:12px;border-top:1px solid var(--footer-border);margin-top:20px}}
footer a{{color:var(--soft);text-decoration:none}}
footer a:hover{{color:var(--text)}}
</style>
</head>
<body>

<nav class="lang-bar" aria-label="Language selector">
  <div class="lang-left"><a href="../index.html" data-lang="back">&larr; Back to all designs</a></div>
  <div class="lang-right">
    <div class="lang-selector">
      <button class="lang-btn" data-lang-btn="ko">한국어</button>
      <button class="lang-btn active" data-lang-btn="en">English</button>
      <button class="lang-btn" data-lang-btn="ja">日本語</button>
    </div>
    <button class="theme-btn" id="themeToggle" aria-label="Toggle theme">🌙</button>
  </div>
</nav>

<nav class="breadcrumb" aria-label="Breadcrumb">
  <a href="../index.html">Everyone's Design</a> <span>/</span> <span>{cn}</span>
</nav>

<header class="hero">
  <h1>{cn}</h1>
  <div class="desc-wrap">
    <p class="desc-text" data-lang-content data-en="{desc}" data-ko="" data-ja="">{desc}</p>
  </div>
</header>

<section class="section">
  <h2 data-lang="homepage_example">Homepage Example</h2>
  <a href="{cu}" target="_blank" rel="noopener noreferrer" style="display:block;border-radius:14px;text-decoration:none;color:inherit;transition:transform .15s,box-shadow .15s" onmouseover="this.style.transform='scale(1.01)';this.style.boxShadow='0 4px 24px rgba(0,0,0,0.12)'" onmouseout="this.style.transform='scale(1)';this.style.boxShadow='none'"><div class="preview-wrap">
    {prev}
  </div>
</a></section>

<section class="section">
  <h2 data-lang="color_palette">Color Palette <span style="font-weight:400;color:#555;font-size:13px">({total_colors})</span></h2>
  <div class="palette-grid">{pal}</div>
</section>

<section class="section">
  <h2 data-lang="typography">Typography <span style="font-weight:400;color:#555;font-size:13px">({total_typo})</span></h2>
  <div class="types-grid">{typ}</div>
</section>

<section class="section">
  <h2 data-lang="components">Components <span style="font-weight:400;color:#555;font-size:13px">({total_comp})</span></h2>
  <div class="comps-grid">{comp}</div>
</section>

<section class="section">
  <h2 data-lang="border_radius">Border Radius</h2>
  <div class="radius-grid">{rad}</div>
</section>

<section class="section">
  <h2 data-lang="design_philosophy">Design Philosophy</h2>
  <div class="body-section" data-lang-body>
    <div data-lang-body-en>{body_en}</div>
    <div data-lang-body-ko style="display:none"></div>
    <div data-lang-body-ja style="display:none"></div>
  </div>
</section>

<footer>
  <span data-lang="footer">Built from awesome-design-md &mdash; {{count}} design systems</span> &middot; <a href="../privacy.html">Privacy</a> &middot; <a href="https://github.com/flffkaos-pixel/everyone-s-design">GitHub</a>
</footer>

<script>
const L10N = {{
  en: {{"back":"&larr; Back to all designs","color_palette":"Color Palette","typography":"Typography","components":"Components","border_radius":"Border Radius","design_philosophy":"Design Philosophy","homepage_example":"Homepage Example","footer":"Built from awesome-design-md &mdash; {{count}} design systems","features":"Features","sign_up":"Sign Up Free","explore":"Explore","learn_more":"Learn More","get_started":"Get Started","stats_users":"Active Users","stats_uptime":"Uptime","products":"Products","articles":"Articles","read_more":"Read more","spotlight":"Spotlight"}},
  ko: {{"back":"&larr; 모든 디자인으로 돌아가기","color_palette":"컬러 팔레트","typography":"타이포그래피","components":"컴포넌트","border_radius":"모서리 반경","design_philosophy":"디자인 철학","homepage_example":"홈페이지 예시","footer":"awesome-design-md 기반 &mdash; {{count}}개 디자인 시스템","features":"기능","sign_up":"무료 가입","explore":"탐색","learn_more":"자세히 알아보기","get_started":"시작하기","stats_users":"활성 사용자","stats_uptime":"가동률","products":"제품","articles":"기사","read_more":"더 읽기","spotlight":"스포트라이트"}},
  ja: {{"back":"&larr; すべてのデザインに戻る","color_palette":"カラーパレット","typography":"タイポグラフィ","components":"コンポーネント","border_radius":"ボーダー半径","design_philosophy":"デザイン哲学","homepage_example":"ホームページ例","footer":"awesome-design-md ベース &mdash; {{count}}のデザインシステム","features":"機能","sign_up":"無料登録","explore":"探索","learn_more":"詳細を見る","get_started":"始める","stats_users":"アクティブユーザー","stats_uptime":"稼働時間","products":"製品","articles":"記事","read_more":"続きを読む","spotlight":"スポットライト"}}
}};
function setLang(lang){{
  document.querySelectorAll("[data-lang-btn]").forEach(b => b.classList.toggle("active", b.dataset.langBtn === lang));
  document.documentElement.lang = lang;
  document.querySelectorAll("[data-lang]").forEach(el => {{
    const key = el.dataset.lang;
    if (L10N[key] && L10N[key][lang]) el.innerHTML = L10N[key][lang].replace("{{count}}", "71");
  }});
  document.querySelectorAll("[data-lang-content]").forEach(el => {{
    const val = el.getAttribute("data-" + lang);
    if (val) el.textContent = val;
  }});
  document.querySelectorAll("[data-lang-body]").forEach(container => {{
    ["en","ko","ja"].forEach(l => {{
      container.querySelectorAll("[data-lang-body-" + l + "]").forEach(el => {{
        el.style.display = l === lang ? "block" : "none";
      }});
    }});
  }});
}}
document.querySelectorAll("[data-lang-btn]").forEach(btn => {{
  btn.addEventListener("click", () => setLang(btn.dataset.langBtn));
}});
const savedTheme = localStorage.getItem("theme") || "dark";
if (savedTheme === "light") document.body.classList.add("light");
const themeBtn = document.getElementById("themeToggle");
if (themeBtn) {{
  themeBtn.textContent = savedTheme === "light" ? "☀️" : "🌙";
  themeBtn.addEventListener("click", () => {{
    const isLight = document.body.classList.toggle("light");
    localStorage.setItem("theme", isLight ? "light" : "dark");
    themeBtn.textContent = isLight ? "☀️" : "🌙";
  }});
}}
</script>
</body>
</html>"""
    return html

for c in COMPANIES:
    pid = c["id"]
    html = generate_file(c)
    fpath = os.path.join(COMPANIES_DIR, f"{pid}.html")
    with open(fpath, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"Generated {pid}.html ({os.path.getsize(fpath) / 1024:.1f} KB)")
