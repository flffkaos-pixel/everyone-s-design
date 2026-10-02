import os

COMPANIES_DIR = os.path.join(os.path.dirname(__file__), "companies")
COUNT = "76"

def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&#x27;").replace("'", "&#x27;")

def short_desc(text, maxlen=160):
    t = text.replace("**", "").replace("`", "").replace("\n", " ")
    while "  " in t: t = t.replace("  ", " ")
    return t[:maxlen].strip()

COMPANIES = [
  {
    "id": "hp", "name": "HP",
    "url": "https://hp.com",
    "desc": "HP's design language is a white-paper enterprise-consumer system anchored by HP Electric Blue (#024ad8) as the lone signal CTA, near-black ink (#1a1a1a) headlines, Forma DJR Micro sans throughout, and angular blue-chevron decorations echoing the HP wordmark's slashes. Cards round at 8-16px, buttons stay sharp at 4px, and dark navy slabs anchor the closing bands.",
    "canvas": "#ffffff", "ink": "#1a1a1a", "primary": "#024ad8",
    "colors": [
      ["HP Electric Blue", "#024ad8"], ["Bright Blue", "#296ef9"], ["Deep Navy", "#0e3191"],
      ["Soft Blue", "#c9e0fc"], ["Ink", "#1a1a1a"], ["Ink Deep", "#000000"], ["Ink Soft", "#292929"],
      ["Canvas", "#ffffff"], ["Cloud", "#f7f7f7"], ["Fog", "#e8e8e8"], ["Steel", "#c2c2c2"],
      ["Graphite", "#636363"], ["Charcoal", "#3d3d3d"], ["Bloom Coral", "#ff5050"], ["Storm Mist", "#4f7d8c"],
      ["Storm Deep", "#356373"]
    ],
    "typography": [
      ["display-xxl", "Forma DJR Micro,Arial", "72px", "500", "1.00", "0"],
      ["display-xl", "Forma DJR Micro,Arial", "56px", "500", "1.00", "0"],
      ["display-lg", "Forma DJR Micro,Arial", "44px", "500", "1.00", "0"],
      ["display-md", "Forma DJR Micro,Arial", "32px", "500", "1.00", "0"],
      ["display-sm", "Forma DJR Micro,Arial", "24px", "500", "1.17", "0"],
      ["display-xs", "Forma DJR Micro,Arial", "20px", "500", "1.00", "0"],
      ["body-lg", "Forma DJR Micro,Arial", "18px", "400", "1.33", "0"],
      ["body-md", "Forma DJR Micro,Arial", "16px", "400", "1.38", "0"],
      ["body-emphasis", "Forma DJR Micro,Arial", "16px", "500", "1.38", "0"],
      ["caption-bold", "Forma DJR Micro,Arial", "14px", "700", "1.30", "0"],
      ["button-md", "Forma DJR Micro,Arial", "14px", "600", "1.40", "0.7px"],
      ["price-md", "Forma DJR Micro,Arial", "24px", "500", "1.17", "0"]
    ],
    "components": [
      ["button-primary", "#024ad8", "#ffffff", 4], ["button-ink", "#1a1a1a", "#ffffff", 4],
      ["button-outline", "#ffffff", "#024ad8", 4], ["button-outline-ink", "#ffffff", "#1a1a1a", 4],
      ["badge-pill-ink", "#1a1a1a", "#ffffff", 8], ["badge-sale-coral", "#ff5050", "#ffffff", 4],
      ["card-product", "#f7f7f7", "#1a1a1a", 16], ["card-featured", "#ffffff", "#1a1a1a", 16],
      ["category-tab", "#1a1a1a", "#ffffff", 9999]
    ],
    "radius": [0, 2, 3, 4, 8, 16, 9999]
  },
  {
    "id": "dell-1996", "name": "Dell (1996)",
    "url": "https://dell.com",
    "desc": "A catalog-era enterprise web design built around a literal black page frame, vivid flat color-block ribbon cards tinted in sage, salmon, periwinkle, sky, peach and lime, chunky Arial-Black display titles, Times Roman body copy, and an entire visual vocabulary of pre-Photoshop hand-cut GIF stickers (NEW! bursts, award seals, beveled product photos).",
    "canvas": "#ffffff", "ink": "#000000", "primary": "#e91d2a",
    "colors": [
      ["Dell Red", "#e91d2a"], ["Frame Ink", "#000000"], ["Canvas", "#ffffff"],
      ["Dell Yellow", "#fcc20f"], ["Purple Stripe", "#6a26a4"], ["Link Blue", "#0000ee"],
      ["Tint Olive", "#8e8a25"], ["Tint Sage", "#b3bd95"], ["Tint Salmon", "#d77a7a"],
      ["Tint Peach", "#e6915d"], ["Tint Lime", "#c0d4a7"], ["Tint Sky", "#9ab6c8"],
      ["Tint Steel", "#a5b8c0"], ["Tint Periwinkle", "#8c9ae0"]
    ],
    "typography": [
      ["display", "Arial Black,Helvetica", "36px", "900", "1.00", "0"],
      ["heading-1", "Arial Black,Helvetica", "24px", "900", "1.05", "0"],
      ["heading-2", "Helvetica,Arial", "16px", "700", "1.20", "0"],
      ["heading-3", "Helvetica,Arial", "14px", "700", "1.20", "0"],
      ["body", "Times New Roman,Times", "14px", "400", "1.40", "0"],
      ["body-sm", "Times New Roman,Times", "12px", "400", "1.40", "0"],
      ["caption", "Times New Roman,Times", "11px", "400", "1.35", "0"],
      ["button", "Helvetica,Arial", "12px", "700", "1.00", "0"],
      ["ui-label", "Helvetica,Arial", "12px", "700", "1.00", "0"]
    ],
    "components": [
      ["cta-block-red", "#e91d2a", "#ffffff", 0], ["button-primary", "#000000", "#ffffff", 0],
      ["button-secondary", "#ffffff", "#000000", 0], ["ribbon-sage", "#b3bd95", "#000000", 0],
      ["ribbon-salmon", "#d77a7a", "#000000", 0], ["ribbon-peach", "#e6915d", "#000000", 0],
      ["ribbon-lime", "#c0d4a7", "#000000", 0], ["ribbon-sky", "#9ab6c8", "#000000", 0],
      ["ribbon-steel", "#a5b8c0", "#000000", 0], ["ribbon-periwinkle", "#8c9ae0", "#000000", 0],
      ["buy-a-dell", "#f8c300", "#000000", 0], ["new-badge", "#f3c300", "#000000", 0],
      ["cert-seal", "#e91d2a", "#ffffff", 9999]
    ],
    "radius": [0, 9999]
  },
  {
    "id": "nintendo-2001", "name": "Nintendo (2001)",
    "url": "https://nintendo.com",
    "desc": "A Y2K hardware aesthetic that treats the web page like the faceplate of a game system. Brushed-periwinkle beveled metal plates, amber-glow navigation over a halftone-dotted carbon bar, and bold outlined display type on circuit-board hero fields. Warm gold/amber/orange is rationed as directional signal only.",
    "canvas": "#7a8aba", "ink": "#21242e", "primary": "#e60012",
    "colors": [
      ["Nintendo Red", "#e60012"], ["Signal Orange", "#f68d1f"], ["Amber", "#ecab37"],
      ["Nav Gold", "#e48600"], ["Canvas", "#7a8aba"], ["Lavender", "#acace7"],
      ["Ice", "#c0d5e6"], ["Periwinkle", "#8ba1d4"], ["Chrome-The", "#3d4f97"],
      ["Muted Indigo", "#60619c"], ["Sky", "#9fbee7"], ["Platinum", "#dedede"],
      ["Carbon", "#21242e"], ["On-primary", "#ffffff"], ["Systems Teal", "#206479"],
      ["Games Red", "#a7282b"]
    ],
    "typography": [
      ["display", "Arial Black,Arial", "32px", "900", "1.00", "0"],
      ["hero-tagline", "Arial", "15px", "700", "1.30", "0"],
      ["nav-link", "Arial", "13px", "700", "1.00", "0.5px"],
      ["ui-label", "Arial", "11px", "700", "1.10", "0.5px"],
      ["link", "Arial", "12px", "700", "1.40", "0"],
      ["body", "Arial", "12px", "400", "1.40", "0"],
      ["micro", "Arial", "10px", "400", "1.30", "0"]
    ],
    "components": [
      ["nav-bar", "#21242e", "#e48600", 0], ["logo-pill", "#ffffff", "#e60012", 9999],
      ["button-primary", "#ecab37", "#21242e", 2], ["button-submit", "#f68d1f", "#ffffff", 2],
      ["button-secondary", "#21242e", "#ffffff", 0], ["hero-panel", "#acace7", "#ffffff", 6],
      ["form-panel", "#dedede", "#21242e", 6], ["poll-panel", "#8ba1d4", "#21242e", 6],
      ["footer-bar", "#21242e", "#9fbee7", 0], ["code-bank-chip", "#ecab37", "#21242e", 2]
    ],
    "radius": [0, 2, 4, 6, 10, 9999]
  },
  {
    "id": "discord", "name": "Discord",
    "url": "https://discord.com",
    "desc": "Discord's marketing system sits on a deep-indigo canvas (#0a0d3a) washed by an animated Blurple-to-magenta gradient mesh, shouts its headlines in heavy all-caps ABC Ginto Nord, and keeps geometry soft with 40px media corners. Blurple (#5865f2) owns every action, electric green (#35ed7e) is reserved for the single highest-intent CTA, and vibrant magenta (#ec48bd) fills the gradient feature panels and step cards.",
    "canvas": "#0a0d3a", "ink": "#ffffff", "primary": "#5865f2",
    "colors": [
      ["Blurple", "#5865f2"], ["On-primary", "#ffffff"], ["Electric Green", "#35ed7e"],
      ["Vibrant Magenta", "#ec48bd"], ["Link Cyan", "#00b0f4"], ["Indigo Canvas", "#0a0d3a"],
      ["Raised Indigo", "#1e2353"], ["Onyx", "#23272a"], ["Surface Black", "#000000"],
      ["Ink", "#ffffff"], ["Ink Dark", "#000000"], ["Muted Ink", "#333333"], ["Hairline", "#23272a"]
    ],
    "typography": [
      ["display-xl", "ABC Ginto Nord,Arial", "82px", "800", "1.0", "0"],
      ["display-lg", "ABC Ginto Nord,Arial", "62px", "800", "1.05", "0"],
      ["display-md", "ABC Ginto Nord,Arial", "56px", "700", "1.05", "0"],
      ["heading-lg", "ABC Ginto Nord,Arial", "48px", "700", "1.1", "0"],
      ["heading-sm", "ABC Ginto Nord,Arial", "22px", "700", "1.2", "0"],
      ["body-lg", "ABC Ginto,Arial", "20px", "500", "1.4", "0"],
      ["link-lg", "ABC Ginto,Arial", "18px", "500", "1.4", "0"],
      ["body", "ggsans,Segoe UI,Arial", "16px", "400", "1.5", "0"],
      ["link", "ABC Ginto,Arial", "16px", "500", "1.4", "0"],
      ["link-sm", "ABC Ginto,Arial", "14px", "500", "1.4", "0"]
    ],
    "components": [
      ["nav-bar", "#0a0d3a", "#ffffff", 0], ["button-primary", "#5865f2", "#ffffff", 12],
      ["button-green", "#35ed7e", "#000000", 12], ["button-white", "#ffffff", "#000000", 16],
      ["button-ghost", "#1e2353", "#ffffff", 16], ["button-ghost-sm", "#1e2353", "#ffffff", 6],
      ["feature-card-gradient", "#ec48bd", "#ffffff", 40], ["feature-card-dark", "#1e2353", "#ffffff", 40],
      ["showcase-band-black", "#000000", "#ffffff", 40], ["stat-card", "#5865f2", "#ffffff", 40],
      ["step-card", "#ec48bd", "#ffffff", 16], ["cta-band", "#5865f2", "#ffffff", 40],
      ["marquee-band", "#5865f2", "#ffffff", 0], ["pricing-table", "#1e2353", "#ffffff", 16],
      ["badge", "#ec48bd", "#ffffff", 16], ["footer", "#0a0d3a", "#ffffff", 0]
    ],
    "radius": [6, 12, 14, 16, 40, 120, 9999]
  },
  {
    "id": "mobbin", "name": "Mobbin",
    "url": "https://mobbin.com",
    "desc": "Mobbin's own interface is engineered to disappear behind the content it curates: near-black ink (#141414) on a pure white canvas, structure carried by a ladder of barely-there neutral tints instead of shadows, stadium-pill controls on every interactive element, 24px card geometry and iOS-style squircle icon tiles. The Saans typeface runs at unusual variable weights (652 display, 456 text, 300 light) and a single electric blue (#0066ff) is reserved for commercial signals.",
    "canvas": "#ffffff", "ink": "#141414", "primary": "#141414",
    "colors": [
      ["Ink Black", "#141414"], ["Soft Ink", "#262626"], ["Text Muted", "#707070"],
      ["Text Faint", "#adadad"], ["Canvas", "#ffffff"], ["Soft Canvas", "#f3f3f3"],
      ["Field", "#f0f0f0"], ["Hairline Soft", "#f0f0f0"], ["Hairline", "#e0e0e0"],
      ["Electric Blue", "#0066ff"], ["On-primary", "#ffffff"]
    ],
    "typography": [
      ["display", "Saans,Inter", "80px", "652", "1.0", "0"],
      ["heading-1", "Saans,Inter", "56px", "652", "1.0", "0"],
      ["heading-2", "Saans,Inter", "44px", "652", "1.13", "0"],
      ["heading-3", "Saans,Inter", "32px", "652", "1.13", "0"],
      ["heading-4", "Saans,Inter", "24px", "652", "1.25", "0"],
      ["title", "Saans,Inter", "20px", "600", "1.3", "0"],
      ["body-lg", "Saans,Inter", "20px", "300", "1.38", "0"],
      ["body", "Saans,Inter", "16px", "456", "1.38", "0"],
      ["body-sm", "Saans,Inter", "14px", "456", "1.43", "0"],
      ["link", "Saans,Inter", "16px", "600", "1.38", "0"],
      ["label", "Saans,Inter", "12px", "600", "1.33", "0"],
      ["caption", "Saans,Inter", "12px", "456", "1.33", "0"]
    ],
    "components": [
      ["nav-pill", "#f3f3f3", "#141414", 9999], ["button-primary", "#141414", "#ffffff", 9999],
      ["button-outline", "#ffffff", "#141414", 9999], ["button-pill-soft", "#f3f3f3", "#141414", 9999],
      ["text-input", "#f0f0f0", "#141414", 16], ["badge-popular", "#0066ff", "#ffffff", 9999],
      ["badge-overlay", "rgba(115, 115, 115, 0.56)", "#ffffff", 9999],
      ["pricing-card", "#ffffff", "#141414", 24], ["pricing-card-featured", "#f3f3f3", "#141414", 24],
      ["segmented-control", "#f3f3f3", "#707070", 9999], ["testimonial-card", "#ffffff", "#141414", 16],
      ["faq-row", "#f3f3f3", "#141414", 16], ["app-icon-squircle", "#f3f3f3", "#141414", 50],
      ["footer", "#141414", "#ffffff", 24]
    ],
    "radius": [0, 16, 24, 9999]
  }
]

DESIGN_BODIES = {}
DESIGN_BODIES["hp"] = """<h3 class="md-h3">Overview</h3>
<p>HP reads like a long-running consumer-electronics catalog crossed with an enterprise-software product page. The whole system sits on pure white with thin gray panels (cloud <code>#f7f7f7</code> / fog <code>#e8e8e8</code>) alternating for section rhythm. There is one chromatic action color — HP Electric Blue (#024ad8) — and one ink (#1a1a1a), together doing ninety percent of the work. Type is a single family, Forma DJR Micro, set at weight 500 for headlines and 400 for body.</p>
<h3 class="md-h3">Key Characteristics</h3>
<ul>
<li>Pure-white canvas with deep-ink body; light fog bands alternate for section rhythm</li>
<li>HP Electric Blue (#024ad8) is the lone CTA fill and link color, used at most twice per viewport</li>
<li>Angular blue-chevron decorations (0-radius slashes) echo the HP wordmark on hero bands</li>
<li>Cards round at 8-16px; buttons stay sharp at 4px — a clean two-tier split</li>
<li>Dark-navy ink slabs close every page rhythm — testimonial bands and the footer</li>
</ul>
<h3 class="md-h3">Do's and Don'ts</h3>
<p>Reserve Electric Blue for the primary CTA, links, and chevron decoration. Use 16px radius for cards and 4px for buttons. Close every page with a dark-navy slab. Don't introduce secondary saturated colors and don't round buttons above 4px.</p>"""

DESIGN_BODIES["dell-1996"] = """<h3 class="md-h3">Overview</h3>
<p>Dell's 1996 home page is a perfectly preserved fossil of catalog-era enterprise web design. Every page sits inside a literal black HTML-table frame, and each product line gets a flat color-block "ribbon card" tinted in one of eight catalog colors (sage, salmon, peach, lime, sky, steel, periwinkle, olive). Display headlines run chunky Arial Black 36px weight 900; body copy is Times Roman 14.</p>
<h3 class="md-h3">Key Characteristics</h3>
<ul>
<li>Literal black page frame — the browser window treated as a printed picture frame</li>
<li>Eight tinted ribbon-card colors, one per product family, no gradients or shadows</li>
<li>Times Roman serif body — the era's signature against sans-serif UI</li>
<li>Dell Red (#e91d2a) reserved only for the CTA panel and top-right phone number</li>
<li>Hand-cut GIF stickers: yellow BUY-a-DELL tag, NEW! bursts, round award seals</li>
</ul>
<h3 class="md-h3">Do's and Don'ts</h3>
<p>Keep the literal black page frame on every page. Reserve Dell red for the CTA panel and phone number. Use the eight ribbon tints as a family — pick one per product line. Never soften a corner or add soft shadows; the era is hard borders and flat fills.</p>"""

DESIGN_BODIES["nintendo-2001"] = """<h3 class="md-h3">Overview</h3>
<p>Nintendo.com circa 2001 is the web rendered as console hardware. Every region is a beveled periwinkle metal plate, edge-lit with a brighter top highlight and a Chrome-Indigo shadow line beneath, as if stamped from the same injection-molded plastic as a Game Boy. The page reads as one machine faceplate with characters chamfered corners on the largest panels.</p>
<h3 class="md-h3">Key Characteristics</h3>
<ul>
<li>Beveled metal plates in periwinkle chrome, assembled rather than laid out</li>
<li>A carbon-navy command layer with a halftone-dot texture carries the top nav, rail buttons, and footer</li>
<li>Warmth is rationed as directional signal: nav gold for menu words, amber for utility chips/badges, signal orange for forward cues</li>
<li>Photographic hero fields cycle lavender, teal, and red page accents under outlined box-art wordmarks</li>
<li>Sharp, chamfered panel geometry with roundness reserved for the logo pill, radio dots, and arrow badges</li>
</ul>
<h3 class="md-h3">Do's and Don'ts</h3>
<p>Build every region as a beveled plate with a brighter top edge and Chrome-Indigo shadow line. Reserve warm colors for wayfinding only. Keep structural labels uppercase Arial Bold with 0.5px tracking. Don't soften every corner or add soft blurred drop-shadows — depth here is hard bevels.</p>"""

DESIGN_BODIES["discord"] = """<h3 class="md-h3">Overview</h3>
<p>Discord's marketing design is loud on purpose. The pages live on a deep-indigo canvas (<code>#0a0d3a</code>) that is rarely still: it is washed by an animated mesh of Blurple, violet and vibrant magenta, then punctuated by full-bleed gradient bands and oversized rounded media. Where most product sites whisper in restrained neutrals, Discord shouts in heavy all-caps ABC Ginto Nord, stacks playful 3D character art, and lets a single electric green CTA pop against the cool indigo. The whole system reads like an arcade cabinet: energetic, saturated, unmistakably gaming-native.</p>
<h3 class="md-h3">Key Characteristics</h3>
<ul>
<li>Deep-indigo canvas (<code>#0a0d3a</code>) lit by an animated Blurple-to-magenta gradient mesh — never a flat or neutral background</li>
<li>Blurple (<code>#5865f2</code>) owns CTAs, marquee bands, stat cards and the brand mark; electric green (<code>#35ed7e</code>) is reserved for the single highest-intent action</li>
<li>Vibrant magenta (<code>#ec48bd</code>) fills the gradient feature panels, step cards and badges — the playful counterweight to the cool indigo</li>
<li>Heavy all-caps display type in ABC Ginto Nord 800 (82px hero) shouting over body copy that drops to 16px / 400</li>
<li>Soft, toy-like geometry: 12-16px on controls, 40px on media and feature panels, up to 120px on signature shapes</li>
<li>Page rhythm: dark-indigo hero, gradient and dark feature cards, black showcase band, Blurple marquee/CTA band, giant wordmark footer</li>
</ul>
<h3 class="md-h3">Do's and Don'ts</h3>
<p>Lead with the indigo canvas and let the animated gradient carry atmosphere. Reserve green for the one highest-intent CTA and use Blurple for everything else action-related. Round generously — 40px+ on media and feature panels. Don't flatten the canvas to neutral grey or pure black, don't set headlines in a timid mid-weight, don't lean on drop shadows for depth, and don't introduce a fourth loud accent: Blurple, green and magenta are the full chord.</p>"""

DESIGN_BODIES["mobbin"] = """<h3 class="md-h3">Overview</h3>
<p>Mobbin is a reference library of real product interfaces, and its own interface is engineered to get out of the way. The system is strictly monochrome: near-black ink (<code>#141414</code>) on a pure white canvas (<code>#ffffff</code>), with structure carried by a ladder of barely-perceptible neutral tints rather than by shadows or colour. The thousands of app screenshots, icon tiles and brand logos the site exists to show are the only saturated elements on any page — the chrome frames them the way a gallery wall frames paintings.</p>
<h3 class="md-h3">Key Characteristics</h3>
<ul>
<li>Gallery-white monochrome palette — ink on canvas, zero brand chroma outside the single electric blue (<code>#0066ff</code>) accent</li>
<li>Stadium-pill interaction language: floating nav bar, every button, the segmented toggle and all badges sit at full pill radius</li>
<li>Shadow-free elevation — hierarchy built from a neutral tint ladder (<code>#f3f3f3</code>, <code>#f0f0f0</code>, <code>#e0e0e0</code>) and 1px hairlines</li>
<li>Saans at signature variable weights: 652 headings with tight 1.0-1.13 line-height, 456 body, 300 light subtitles, zero letter-spacing</li>
<li>iOS-style squircle icon tiles (30% radius) recur across library counters and brand marquees</li>
<li>Content supplies the colour: app screenshots, brand icons and grayscale curator portraits carry all visual richness</li>
<li>A full-bleed near-black footer with 24px top corners closes every page in polarity inversion</li>
</ul>
<h3 class="md-h3">Do's and Don'ts</h3>
<p>Keep the canvas white and let imported content supply all saturation. Use full pills for every interactive element — a rectangular button does not exist in this system. Build emphasis with the tint ladder instead of shadows, and reserve the blue accent for commercial signals only: one or two blue elements per page at most. Don't add drop shadows, don't apply letter-spacing or all-caps styling, and don't let full-colour portraits into the curator grids — they stay strictly black-and-white.</p>"""

DESIGN_BODIES_KO = {}
DESIGN_BODIES_KO["discord"] = """<h3 class="md-h3">개요</h3>
<p>디스코드의 마케팅 디자인은 의도적으로 요란합니다. 페이지는 딥 인디고 캔버스(<code>#0a0d3a</code>) 위에 놓이며, 그 위에는 블러플(Blurple), 바이올렛, 비비드 마젠타로 구성된 애니메이션 메시 그라디언트가 흐릅니다. 대부분의 제품 사이트가 절제된 뉴트럴로 속삭일 때 디스코드는 무거운 대문자 ABC Ginto Nord로 소리치고, 장난스러운 3D 캐릭터 아트를 겹쳐 놓으며, 하나의 일렉트릭 그린 CTA가 서늘한 인디고 위에서 튀어나오게 합니다. 전체 시스템은 오락실 캐비닛처럼 읽힙니다. 에너지 넘치고, 채도 높고, 게임 네이티브 그 자체입니다.</p>
<h3 class="md-h3">핵심 특징</h3>
<ul>
<li>애니메이션 블러플-투-마젠타 그라디언트 메시로 조명되는 딥 인디고 캔버스(<code>#0a0d3a</code>) — 평평하거나 뉴트럴한 배경은 절대 사용하지 않음</li>
<li>블러플(<code>#5865f2</code>)이 CTA, 마퀴 밴드, 스탯 카드, 브랜드 마크를 담당하고 일렉트릭 그린(<code>#35ed7e</code>)은 최고 의도의 단 하나의 액션에만 사용</li>
<li>비비드 마젠타(<code>#ec48bd</code>)가 그라디언트 피처 패널, 스텝 카드, 배지를 채우며 서늘한 인디고의 장난스러운 균형을 잡음</li>
<li>ABC Ginto Nord 800(히어로 82px)의 무거운 대문자 디스플레이 타입이 16px / 400 본문 위에서 소리침</li>
<li>부드럽고 장난감 같은 기하: 컨트롤 12-16px, 미디어와 피처 패널 40px, 시그니처 도형은 최대 120px</li>
<li>페이지 리듬: 다크 인디고 히어로, 그라디언트와 다크 피처 카드, 블랙 쇼케이스 밴드, 블러플 마퀴/CTA 밴드, 거대 워드마크 푸터</li>
</ul>
<h3 class="md-h3">Do's and Don'ts</h3>
<p>인디고 캔버스로 시작하고 애니메이션 그라디언트가 분위기를 담당하게 하세요. 그린은 최고 의도의 CTA 하나에만, 블러플은 그 외 모든 액션에 사용합니다. 미디어와 피처 패널은 40px 이상으로 넉넉하게 둥글리세요. 캔버스를 뉴트럴 그레이나 순수 블랙으로 평평하게 만들지 말고, 헤드라인을 소심한 중간 굵기로 두지 말며, 깊이를 위해 드롭 섀도에 의존하지 마세요. 네 번째로 큰 액센트 색을 도입하지 않는 것이 중요합니다 — 블러플, 그린, 마젠타가 완전한 코드입니다.</p>"""

DESIGN_BODIES_KO["mobbin"] = """<h3 class="md-h3">개요</h3>
<p>몹빈은 실제 제품 인터페이스의 레퍼런스 라이브러리이며, 자체 인터페이스는 그 앞을 가리지 않도록 설계되었습니다. 시스템은 철저히 모노크롬입니다. 근접 블랙 잉크(<code>#141414</code>)가 순백 캔버스(<code>#ffffff</code>) 위에 놓이고, 구조는 그림자나 색이 아니라 거의 느껴지지 않는 뉴트럴 틴트 사다리로 표현됩니다. 사이트가 보여주기 위해 존재하는 수천 개의 앱 스크린샷, 아이콘 타일, 브랜드 로고만이 유일하게 채도를 가진 요소입니다 — 크롬은 갤러리 벽이 그림을 프레임하듯 그들을 프레임합니다.</p>
<h3 class="md-h3">핵심 특징</h3>
<ul>
<li>갤러리 화이트 모노크롬 팔레트 — 잉크 온 캔버스, 단 하나의 일렉트릭 블루(<code>#0066ff</code>) 액센트 외에는 브랜드 색상이 없음</li>
<li>스타디움 필 인터랙션 언어: 플로팅 내비 바, 모든 버튼, 세그먼트 토글, 모든 배지가 풀 필 반경</li>
<li>섀도우 프리 엘리베이션 — 뉴트럴 틴트 사다리(<code>#f3f3f3</code>, <code>#f0f0f0</code>, <code>#e0e0e0</code>)와 1px 헤어라인으로 위계 구성</li>
<li>사인처 가변 굵기의 Saans: 1.0-1.13의 타이트한 행간의 652 헤드라인, 456 본문, 300 라이트 서브타이틀, 자간은 제로</li>
<li>iOS 스타일 스퀘어클 아이콘 타일(30% 반경)이 라이브러리 카운터와 브랜드 마퀴에 반복 등장</li>
<li>콘텐츠가 색을 공급: 앱 스크린샷, 브랜드 아이콘, 그레이스케일 큐레이터 초상이 모든 시각적 풍부함을 담당</li>
<li>24px 상단 모서리를 가진 풀블리드 니어 블랙 푸터가 극성 반전으로 페이지를 마무리</li>
</ul>
<h3 class="md-h3">Do's and Don'ts</h3>
<p>캔버스는 화이트로 유지하고 가져온 콘텐츠가 모든 채도를 공급하게 하세요. 모든 인터랙티브 요소에 풀 필을 사용합니다 — 이 시스템에는 직사각형 버튼이 존재하지 않습니다. 강조는 섀도우가 아닌 틴트 사다리로 만들고, 블루 액센트는 상업적 신호에만, 페이지당 최대 하나 둘만 사용하세요. 드롭 섀도우를 추가하지 말고, 자간이나 대문자 스타일을 적용하지 마세요. 컐러 인물 사진은 큐레이터 그리드에 넣지 않고 흑백으로 유지합니다.</p>"""

DESIGN_BODIES_JA = {}
DESIGN_BODIES_JA["discord"] = """<h3 class="md-h3">概要</h3>
<p>Discord のマーケティングデザインは意図的に騒がしい。ページはディープ・インディゴのキャンバス(<code>#0a0d3a</code>)の上にあり、ブループル、バイオレット、鮮やかなマゼンタによるアニメーションのメッシュグラデーションが流れる。ほとんどのプロダクトサイトが抑制されたニュートラルで囁く中、Discord は重い全大文字の ABC Ginto Nord で叫び、遊び心のある 3D キャラクターアートを重ね、一つのエレクトリックグリーンの CTA を涼しいインディゴの上に際立たせる。全体はアーケード筐体のようだ — 充電し、彩度が高く、確かにゲーミング・ネイティブ。</p>
<h3 class="md-h3">主要な特徴</h3>
<ul>
<li>ブループルからマゼンタへ動くアニメーショングラデーションメッシュに照らされたディープ・インディゴのキャンバス(<code>#0a0d3a</code>) — 平坦な背景やニュートラル背景は使わない</li>
<li>ブループル(<code>#5865f2</code>)が CTA・マーキーバンド・統計カード・ブランドマークを担い、エレクトリックグリーン(<code>#35ed7e</code>)は最も意図の強い唯一のアクション専用</li>
<li>ビビッドマゼンタ(<code>#ec48bd</code>)がグラデーションのフィーチャーパネル、ステップカード、バッジを満たす</li>
<li>ABC Ginto Nord 800(ヒーロー 82px)の重い大文字ディスプレイ書体が 16px / 400 の本文の上で叫ぶ</li>
<li>柔らかく玩具的なジオメトリ: コントロールは 12-16px、メディアとフィーチャーパネルは 40px、象徴的な形は最大 120px</li>
<li>ページのリズム: ダークインディゴのヒーロー、グラデーションとダークのフィーチャーカード、ブラックのショーケースバンド、ブループルのマーキー / CTA バンド、巨大ワードマークのフッター</li>
</ul>
<h3 class="md-h3">Do's and Don'ts</h3>
<p>インディゴのキャンバスから始め、動くグラデーションに空気感を担わせる。グリーンは最も意図の強い CTA 一つに、ブループルはそれ以外のアクション全般に使う。メディアとフィーチャーパネルは 40px 以上と大胆に丸める。キャンバスをニュートラルグレーまたは純黒で平坦にせず、見出しを控えめな中間の太さにせず、奥行きのためにドロップシャドウに頼らず、4 番目に大きなアクセントカラーを持ち込まないこと — ブループル、グリーン、マゼンタで完結する。</p>"""

DESIGN_BODIES_JA["mobbin"] = """<h3 class="md-h3">概要</h3>
<p>Mobbin は実際のプロダクト・インターフェースのリファレンスライブラリであり、その自社インターフェースは前を塞がないように設計されている。システムは厳格なモノクローム: ニアブラックのインク(<code>#141414</code>)が純白のキャンバス(<code>#ffffff</code>)の上にあり、構造は影や色ではなく、ほとんど感じられないニュートラルなティントの階段で示される。サイトが見せるために存在する数千のアプリスクリーンショット、アイコンタイル、ブランドロゴだけが、いかなるページでも唯一の彩度を持つ要素だ — クロムはギャラリーの壁が絵画を額装するようにそれらを額装する。</p>
<h3 class="md-h3">主要な特徴</h3>
<ul>
<li>ギャラリー・ホワイトのモノクロームパレット — インク・オン・キャンバス、単一のエレクトリックブルー(<code>#0066ff</code>)アクセント以外にブランドカラーは存在しない</li>
<li>スタジアムピルのインタラクション言語: フローティングナビ、すべてのボタン、セグメントトグル、すべてのバッジがフルピル半径</li>
<li>シャドウフリーの階層 — ニュートラルなティントの階段(<code>#f3f3f3</code>, <code>#f0f0f0</code>, <code>#e0e0e0</code>)と 1px のヘアラインで構成</li>
<li>セイチャーな可変ウェイトの Saans: 行間 1.0-1.13 の 652 見出し、456 本文、300 のライトサブタイトル、字間はゼロ</li>
<li>iOS スタイルのスクォークルアイコンタイル(30% 半径)がライブラリカウンターやブランドマーキーに反復登場</li>
<li>コンテンツが色を供給: アプリのスクリーンショット、ブランドアイコン、グレースケールのキュレーター肖像が視覚的な豊かさを担う</li>
<li>24px の上部角を持つフルブリードのニアブラックフッターが極性反転でページを締める</li>
</ul>
<h3 class="md-h3">Do's and Don'ts</h3>
<p>キャンバスはホワイトに保ち、取り込まれたコンテンツにすべての彩度を供給させる。すべてのインタラクティブ要素にフルピルを使う — このシステムに直角のボタンは存在しない。強調は影ではなくティントの階段で作り、ブルーアクセントは商用シグナル専用、ページあたり最大一つまたは二つだけに。ドロップシャドウを足さず、字間や全大文字の書体を適用せず、フルカラーの人物写真をキュレーターグリッドに入れない — それは常にモノクロで保たれる。</p>"""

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
            label = "pill"; r_str = "9999px"
        elif r == 50:
            label = "50%"; r_str = "50%"
        else:
            label = str(r); r_str = f"{r}px"
        parts.append(f'<div class="radius-item"><div class="radius-sample" style="border-radius:{r_str};width:48px;height:48px;background:{pr}"></div><span class="radius-label">{label} ({r}px)</span></div>')
    return "".join(parts)

def make_preview(c):
    pid = c["id"]; cn = c["name"]; bg = c["canvas"]; fg = c["ink"]; pr = c["primary"]
    if pid == "hp":
        return f"""<div class="preview-platform" style="background:{bg};color:{fg}">
  <div class="pu-header" style="display:flex;align-items:center;justify-content:space-between;padding:12px 20px;border-bottom:1px solid #e8e8e8">
    <strong style="font-size:15px;color:{fg}">{cn}</strong>
    <div style="display:flex;opacity:0.9;font-size:11px;color:#636363">pc &middot; prt &middot; office</div>
  </div>
  <div style="position:relative;padding:0;overflow:hidden">
    <div style="background:{pr};height:100px;clip-path:polygon(0 0,55% 0,35% 100%,0 100%);opacity:0.12;position:absolute;left:0;top:0"></div>
    <div style="padding:20px 20px 16px;position:relative">
      <div style="font-size:24px;font-weight:500;color:{fg}">Built to turn big ideas&hellip;</div>
      <div style="font-size:13px;color:#636363;margin:4px 0 12px">into big impact.</div>
      <div style="background:#f7f7f7;border:1px solid #e8e8e8;border-radius:16px;padding:16px;display:flex;align-items:center;justify-content:space-between;gap:12px">
        <div><div style="font-size:13px;font-weight:600;color:{fg}">Envy Notebook</div><div style="font-size:11px;color:#636">From $1,199</div></div>
        <div style="background:{pr};border-radius:4px;padding:6px 14px"><span style="color:#ffffff;font-size:12px;text-transform:uppercase;letter-spacing:0.7px">Shop now</span></div>
      </div>
    </div>
  </div>
  <div style="background:{fg};padding:14px 20px;text-align:center;font-size:10px;color:#ffffff">&copy; HP &mdash; dark-navy slab</div>
</div>"""
    elif pid == "discord":
        return f"""<div class="preview-platform" style="background:{bg};color:{fg};position:relative;overflow:hidden">
  <div style="position:absolute;inset:0;background:radial-gradient(circle at 18% -10%, {pr} 0%, transparent 55%),radial-gradient(circle at 88% 30%, #ec48bd 0%, transparent 52%);opacity:0.6"></div>
  <div style="position:relative">
    <div style="display:flex;align-items:center;justify-content:space-between;padding:12px 20px;border-bottom:1px solid #23272a">
      <strong style="font-size:15px;letter-spacing:0.4px">Discord</strong>
      <div style="display:flex;gap:12px;align-items:center;font-size:11px">
        <span>Download</span>
        <span style="background:{pr};border-radius:12px;padding:5px 14px;color:#ffffff;font-weight:600">Open Discord</span>
      </div>
    </div>
    <div style="padding:24px 20px 16px;text-align:center">
      <div style="font-size:26px;font-weight:800;line-height:1.05;text-transform:uppercase;font-family:'Arial Black',Arial,sans-serif">YOUR PLACE<br>TO TALK</div>
      <div style="font-size:12px;color:#cfd2ff;margin:8px 0 14px">Voice, video and text conversations for communities.</div>
      <div style="display:flex;gap:8px;justify-content:center;flex-wrap:wrap">
        <span style="background:#35ed7e;color:#000000;border-radius:12px;padding:8px 16px;font-size:12px;font-weight:700">Download for Linux</span>
        <span style="background:{pr};color:#ffffff;border-radius:12px;padding:8px 16px;font-size:12px;font-weight:600">Open in Browser</span>
      </div>
    </div>
    <div style="margin:2px 16px 16px;background:linear-gradient(115deg,#ec48bd,{pr});border-radius:40px;padding:16px;text-align:center;font-size:12px;font-weight:800;letter-spacing:1px">PLAY &middot; CHAT &middot; HANG OUT</div>
  </div>
</div>"""
    elif pid == "mobbin":
        return f"""<div class="preview-platform" style="background:{bg};color:{fg}">
  <div style="padding:14px 16px 0;display:flex;justify-content:center">
    <div style="background:#f3f3f3;border-radius:9999px;padding:8px 14px;display:flex;align-items:center;justify-content:space-between;width:100%">
      <strong style="font-size:14px">Mobbin</strong>
      <div style="display:flex;gap:12px;align-items:center;font-size:11px;color:#707070">
        <span>Pricing</span><span>Awards</span><span>Log in</span>
        <span style="background:{pr};color:#ffffff;border-radius:9999px;padding:6px 14px;font-weight:600">Join for free</span>
      </div>
    </div>
  </div>
  <div style="text-align:center;padding:24px 20px 10px">
    <div style="font-size:26px;font-weight:650;line-height:1.05">Discover real-world<br>design inspiration.</div>
    <div style="font-size:12px;font-weight:300;color:#707070;margin-top:8px">Real product interfaces, ready to reference.</div>
  </div>
  <div style="display:flex;gap:8px;justify-content:center;padding:4px 16px 14px;flex-wrap:wrap">
    <span style="background:#f3f3f3;border:1px solid #e0e0e0;border-radius:9999px;padding:6px 16px;font-size:11px">iOS</span>
    <span style="background:{pr};color:#ffffff;border-radius:9999px;padding:6px 16px;font-size:11px">Web</span>
    <span style="background:#0066ff;color:#ffffff;border-radius:9999px;padding:6px 16px;font-size:11px">Popular</span>
  </div>
  <div style="margin:0 16px 14px;border:1px solid #f0f0f0;border-radius:24px;padding:14px;display:flex;gap:10px;align-items:center">
    <div style="width:34px;height:34px;border-radius:30%;background:#f3f3f3;border:1px solid #e0e0e0;flex-shrink:0"></div>
    <div style="flex:1"><div style="font-size:12px;font-weight:600">Screen library</div><div style="font-size:11px;color:#707070">1,150 apps &middot; 592,400 screens</div></div>
    <span style="background:#f3f3f3;border-radius:9999px;padding:5px 14px;font-size:11px">Explore</span>
  </div>
  <div style="background:{pr};color:#adadad;border-radius:24px 24px 0 0;padding:14px 20px;font-size:10px;text-align:center">&copy; Mobbin &mdash; inverse footer</div>
</div>"""
    elif pid == "dell-1996":
        return f"""<div class="preview-platform" style="background:{pr};color:#ffffff;border:6px solid #000000">
  <div style="background:#000000;color:#ffffff;padding:10px 16px;display:flex;justify-content:space-between;align-items:center">
    <span style="font-size:15px;font-weight:700">BUILD YOUR OWN COMPUTER. ONLINE.</span>
    <span style="background:{bg};color:#f00000;padding:2px 8px;font-size:12px;border:1px solid #000000">1-800-213-DELL</span>
  </div>
  <div style="padding:16px;text-align:center;background:#5f5f5f">
    <div style="display:flex;gap:8px;justify-content:center;flex-wrap:wrap">
      <div style="background:#b3bd95;border:1px solid #000;padding:18px 24px"><div style="font-size:16px;color:#000">Latitude</div><div style="font-size:12px;color:#000">notebooks from $999</div></div>
      <div style="background:#e6915d;border:1px solid #000;padding:18px 24px"><div style="font-size:16px;color:#000">PowerEdge</div><div style="font-size:12px;color:#000">servers &amp; workstations</div></div>
    </div>
    <div style="background:#ffffff;color:{fg};border:1px solid #000;padding:8px;margin-top:10px">
      <div style="font-size:14px;line-height:1.4">At Dell.com, we&apos;ll help you find the right system, configure it, price it, and order it&hellip;</div>
    </div>
    <div style="background:{bg};color:#d00000;border:1px solid #000;padding:4px 8px;font-size:12px;margin-top:8px;display:inline-block">&copy; Dell &middot; classic Netscape chrome</div>
  </div>
</div>"""
    elif pid == "nintendo-2001":
        return f"""<div class="preview-platform" style="background:{bg};color:{fg};border-radius:12px;border:2px solid #3d4f97">
  <div style="background:#21242e;color:#e48600;padding:10px 16px;font-size:14px;font-weight:700;display:flex;gap:16px;align-items:center">
    <span style="background:#ffffff;color:#e60012;border-radius:999px;padding:2px 10px">Nintendo</span>
    <span style="font-size:12px">Games</span><span style="font-size:12px">Systems</span><span style="font-size:12px">News</span>
  </div>
  <div style="padding:16px">
    <div style="background:#b3c6e6;border-radius:8px;padding:24px;text-align:center;border:2px solid #3d4f97;color:#ffffff;font-family:Arial Black">
      <div style="font-size:24px;text-shadow:2px 2px 0 #21242e;color:#ffffff">Super Mario&reg;</div>
      <div style="background:#f68d1f;border-radius:999px;width:22px;height:22px;margin:8px auto 0"></div>
    </div>
    <div style="margin-top:12px;display:flex;gap:8px">
      <div style="background:#c9e0fc;border:1px solid #3d4f97;flex:1;padding:8px;border-radius:5px"><div style="font-size:12px">Tools</div><div style="font-size:10px">code bank</div></div>
      <div style="background:#c9e0fc;border:1px solid #3d4f97;flex:1;padding:8px;border-radius:5px"><div style="font-size:12px">Games</div><div style="font-size:10px">find a fit</div></div>
    </div>
  </div>
  <div style="background:#21242e;color:#9ab6c8;padding:12px;text-align:center;font-size:10px">&copy;1997-2001 Nintendo</div>
</div>"""
    return f"""<div class="preview-platform" style="background:{bg};color:{fg}">
  <div class="pu-header" style="display:flex;align-items:center;justify-content:space-between;padding:12px 20px;border-bottom:1px solid #333">
    <strong style="font-size:15px;color:{fg}">{cn}</strong>
    <div style="display:flex;gap:12px;font-size:11px">Explore</div>
  </div>
  <div style="padding:16px 20px;border:2px solid {pr};border-radius:12px">
    <div style="font-size:18px;font-weight:600;color:{fg};margin-bottom:4px">{cn}</div>
    <div style="font-size:11px;color:#888">Design System Preview</div>
  </div>
  <div style="border-top:1px solid #333;padding:12px 20px;text-align:center;font-size:10px;color:#888">&copy; {cn}</div>
</div>"""

def generate_file(c):
    pid = c["id"]; cn = c["name"]; cu = c["url"]
    desc = esc(c["desc"]); desc_short = short_desc(c["desc"])
    pal = make_palette_html(c["colors"])
    typ = make_typo_html(c["typography"])
    comp = make_comp_html(c["components"])
    rad = make_radius_html(c["radius"], c["primary"])
    prev = make_preview(c)
    body_en = DESIGN_BODIES.get(pid, "<p>Design system details</p>")
    body_ko = DESIGN_BODIES_KO.get(pid, "")
    body_ja = DESIGN_BODIES_JA.get(pid, "")
    total_colors = len(c["colors"]); total_typo = len(c["typography"]); total_comp = len(c["components"])

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{cn} Design System &mdash; Everyone's Design</title>
<meta name="description" content="{desc_short}">
<meta name="keywords" content="{esc(c['name'])}, design system, UI design, design tokens, color palette, typography, brand design">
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
:root{{--bg:#0a0a0a;--text:#f5f5f7;--card:#141414;--card-border:#222;--muted:#555;--soft:#868687;--lang-bar-bg:rgba(10,10,10,0.95);--lang-bar-border:#222;--btn-border:#333;--btn-color:#666;--btn-active-bg:#ffffff;--btn-active-color:#000000;--footer-border:#222;--h2-border:#222;--body-section-bg:#141414}}
body.light{{--bg:#ffffff;--text:#1d1d1f;--card:#f5f5f7;--card-border:#e5e5e5;--muted:#999;--soft:#6e6e73;--lang-bar-bg:rgba(255,255,255,0.95);--lang-bar-border:#e5e5e5;--btn-border:#d2d2d7;--btn-color:#868687;--btn-active-bg:#0071e3;--btn-active-color:#ffffff;--footer-border:#e5e5e5;--h2-border:#e5e5e5;--body-section-bg:#f5f5f7}}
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
.comp-preview{{text-align:center;margin-bottom:4px;font-size:12px;font-weight:500;color:inherit}}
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
.body-section code{{background:var(--card);padding:1px 4px;border-radius:4px;font-size:12px}}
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
    <div data-lang-body-ko style="display:none">{body_ko}</div>
    <div data-lang-body-ja style="display:none">{body_ja}</div>
  </div>
</section>

<footer>
  <span data-lang="footer">Built from awesome-design-md &mdash; {COUNT} design systems</span> &middot; <a href="../privacy.html">Privacy</a> &middot; <a href="https://github.com/flffkaos-pixel/everyone-s-design">GitHub</a>
</footer>

<script>
const L10N = {{
  en: {{"back":"&larr; Back to all designs","color_palette":"Color Palette","typography":"Typography","components":"Components","border_radius":"Border Radius","design_philosophy":"Design Philosophy","homepage_example":"Homepage Example","footer":"Built from awesome-design-md &mdash; {{count}} designs"}},
  ko: {{"back":"&larr; 모든 디자인으로 돌아가기","color_palette":"컬러 팔레트","typography":"타이포그래피","components":"컴포넌트","border_radius":"모서리 반경","design_philosophy":"디자인 철학","homepage_example":"홈페이지 예시","footer":"awesome-design-md 기반 &mdash; {{count}}개 디자인 시스템"}},
  ja: {{"back":"&larr; すべてのデザインに戻る","color_palette":"カラーパレット","typography":"タイポグラフィ","components":"コンポーネント","border_radius":"ボーダー半径","design_philosophy":"デザイン哲学","homepage_example":"ホームページ例","footer":"awesome-design-md ベース &mdash; {{count}}のデザインシステム"}}
}};
function setLang(lang){{
  document.querySelectorAll("[data-lang-btn]").forEach(b => b.classList.toggle("active", b.dataset.langBtn === lang));
  document.documentElement.lang = lang;
  document.querySelectorAll("[data-lang]").forEach(el => {{
    const key = el.dataset.lang;
    if (L10N[key] && L10N[key][lang]) el.innerHTML = L10N[key][lang].replace("{{count}}", "{COUNT}");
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