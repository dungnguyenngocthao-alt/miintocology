# Template: case study page

Live example: `project-tcp-portal.html`. Styles: `assets/css/site.css` (shared) + `assets/css/project.css` (case study).
The styleguide shows the same map under **08 · Templates**.

## Page order
1. **Hero** (dark panel): All projects button, project name + year, one-line summary with one orange highlight, 3 tags.
2. **Cover**: desktop browser window + phone (real mobile view) on the product's colour. Phones show only the phone.
3. **01 Overview**: sticky left column (heading, 2 short paragraphs, Platform / Responsive design / Tools) and the story on the right: The challenge → The approach (3 role cards) → Design principle quote → The result + 4 bullets. No mockups here.
4. **02 Showcase**: bento 3×3 (`a a b / a a c / d e f`), one desktop screen per module in a browser frame. On phones it becomes a swipe carousel of the mobile screens in phone frames (next screen peeks in, orange dot marks the current one); tablet keeps the desktop screens.
5. **03 Design system**: 4 product swatches + type card, white panel.
6. **04 More work**: 2 next-project cards.
7. **05 Contact + footer**: identical to the homepage.

## Rules
- Spacing: story blocks and role cards all `--stk` apart (24 / 20 / 16px). Inside a block 12px; Overview column 20px (16px stacked).
- Radii: blocks follow the hero (`--r1` 40px, 24px on phones); cards inside use `--r2` (24px, 12px on phones).
- Colour: only mockup backdrops and the Design system swatches use the product palette. Everything else keeps site colours (role cards orange / purple / yellow 100, quote green-500, Overview eyebrows orange).
- Images: capture design files with headless Chrome (desktop 1440px; mobile 390px inside an iframe so the responsive layout renders), save PNG at about 2× display size. Swap real people's names and emails for sample data on a copy before capturing.
- Interaction: click a mockup to open the lightbox (prev / next, arrow keys, swipe, Esc). Mockups do not move on hover. Scroll reveals stagger groups by 80ms; the cover opens like a curtain. All motion is off with reduced motion.
- Copy: short headings ending with a full stop; sections numbered 01 → 05.
- Section titles, including 01 Overview, share one style: 48 / 40 / 32px, words rise in on scroll, orange on hover.

## New project checklist
1. Copy `project-tcp-portal.html` to `project-<name>.html`; replace copy and images (`assets/projects/<name>/`).
2. Change the mockup palette in the "TCP Portal theme" block at the end of `assets/css/project.css` (make it per project if colours differ).
3. Homepage: add the project index to `PAGE` and `COVER` in `index.html` so its row links to the page and uses the real cover.
