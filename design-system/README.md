# Miintocology

A grass-green personal brand on cream paper: calm, editorial and friendly. Space Grotesk headlines, mono labels, flat bright colour and a barely-there dot texture.

This system is rebuilt from the Figma file **"[Dung] Self-branding (Copy)"**, page *Design system* (frames Colors, Gradients, Typography, Shadows, Spacing, Grid layouts and the brand palette board) and page *Buttons*. Token usage notes and component guides paraphrase that file. The doc frames in Figma still use the Untitled UI template chrome (Inter headers, "untitledui.com" footers); that chrome is not part of the brand and is not reproduced.

## Content fundamentals
- Voice: personal, direct, warm. Write as "I" for the portfolio owner; address the reader as "you".
- Sentence case for headings and buttons ("View project", not "View Project").
- Short labels on buttons: a verb plus an object, at most three words.

## Visual foundations

### Colour — mix and match
The palette mixes three references: the cream paper and dot-screen texture of a report page, the warm cream and playful colour cards of a social agency site, and the grass green, charcoal and flat bright friends of a research brand. Token names are kept so code does not change; their values are new.

- **Proportion: 50 / 40 / 10.** Half green, two fifths cream neutral, one tenth coral. Count by area.
- **Brand: grass green** `green-500` #8ED462 (alias `brand`). Primary buttons, big brand blocks. Deep green `green-700` #3F7A25 for brand text and links on cream (4.6:1).
- **Neutral: cream paper** `paper-50` #F6F1E7 is the page; `paper-100` #EDE5D6 for panels and default fills; `paper-200` #DDD2BF for hairlines. White only for raised cards and the floating nav.
- **Ink: warm charcoal** `charcoal` #2C2E2A (alias `ink`) for all text and button labels, never pure black.
- **Accent: coral** `orange-500` #FF6B4A (alias `accent`), one thing per view: the current item, a badge, one call to action. Charcoal on it is 4.9:1.
- **Secondaries, flat and bright:** lilac `purple-300` #EBC1FF, sky `cyan-400` #2BA0FF, sun `yellow-400` #F5E211. For colour cards and illustration, never for UI states. Red still means error or "don't".
- **Text on colour is always charcoal:** 7.7:1 on green, 4.9:1 on coral, 5.0:1 on sky, 8.9:1 on lilac, 10:1 on sun. White text only on charcoal blocks (13.7:1).

### Texture
- **Soft dot screen** (`texture-dots`, pitch `texture-dots-size` 12px): tiny 1px charcoal dots, sparse, at about 4% over cream, so faint it reads as paper grain rather than a pattern. Use it on the page background and on large colour blocks only; keep cards, panels and anything with text on a plain fill.
- On charcoal blocks use `texture-dots-light` (white dots at 8%).
- In CSS: `background-image: var(--texture-dots); background-size: var(--texture-dots-size);`

### Typography
- Three families: **Space Grotesk** for display, **Manrope** for text and UI, **IBM Plex Mono** for micro-labels. All load from Google Fonts and cover Vietnamese.
- **Display** (Space Grotesk Bold 700, −4% tracking): 72 / 60 / 48 / 36 / 30 / 24 px. Big, tight and confident; headlines can run very large on hero blocks.
- **Text** (Manrope 400–700): 20 / 18 / 16 / 14 / 12 px. Body is `text-md`; buttons use 15px Bold.
- **Label** (IBM Plex Mono 500, uppercase, +6–8% tracking): `label-md` 13px and `label-sm` 11px for section kickers, dates, metadata and chapter tags. Never for sentences.
- Earlier display faces tried: VT323, Pixelify Sans, Tiny5 Duo, Tiny5. To swap, change the `display` family token and the logo files.

### Spacing and layout
- A 4px base: `space-1` (4) to `space-64` (256), following Tailwind's scale.
- Containers: `container-sm` 640, `md` 768, `lg` 1024, `xl` 1280.
- Grid: desktop 12 columns in a 1280 container with 32px gutters and padding (1440 frame, 80px margins); tablet 6 columns, 32px; mobile 4 columns, 16px. Container layouts in the file: 12, 6, 5, 3 and 2 columns.

### Shape, depth and gradients
- Radii: `radius-sm` 6, `radius-md` 12, `radius-lg` 24 (cards), `radius-xl` 40 (feature cards), `radius-pill` 999 (buttons, nav, tags).
- Flat and calm: no strokes on surfaces, no drop shadows on UI, no 3D bases. Depth comes only from fills: white cards on cream, colour cards that may tilt 2–3° in hero moments.
- The floating nav is a white pill on cream.
- Shadows `shadow-xs` → `shadow-3xl` stay for overlays only (menus, dialogs). Gradients: six neutral gradients for image overlays; no brand-hue gradients.

## Voice and naming
Plain and human. Sections are named for what they are ("About", "Experience", "Work", "Contact"), buttons say what happens ("View work", "Copy email"). No game vocabulary.

## Iconography
Buttons carry a 12px line arrow inside a round chip. The file's *Icons* page has not been imported yet; until then, use 2px-stroke rounded outline icons at 14–24px, coloured with the text they sit beside.

## Logo
The logo is the word **miintocology.** in lowercase, set in Space Grotesk Bold and outlined to vector paths so it does not depend on the font (Logos group). The full stop is not the font's solid dot: it is a hollow circle drawn as a stroke (three pixels across, a thin ring), sitting on the baseline one pixel after the y. Three single-ink versions: `logo-white.svg` on green-500, charcoal or photos; `logo-green.svg` (deep green green-700) and `logo-ink.svg` (charcoal) on cream, white and light tints. Keep the font's own letter spacing; never capitalise it, stretch it, fill the ring, turn it into a square or set it in another face. Clear space: at least the logo's height on every side. The rounded "miinnto" wordmark from the Figma file is retired.

## Not synced
- The *Icons*, *Portfolio* and *Thumbnails Design* pages, and an empty-named page.
- Brand gradients: the Gradients frame's "Brand" row still holds the template's purple values.
- The 950 swatches shown on the brand rows of the Colors frame (they are not bound to variables).
- Font files: Space Grotesk and Manrope load from Google Fonts; drop .woff2 files on the page to self-host. Space Grotesk is an addition, not in the Figma file.
- Dark theme: the file defines one colour mode only.
- Button variant "Icon = Rign Icon + Left Text".
