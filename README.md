# miintocology.

Personal brand and portfolio for a UI/UX designer in EdTech: grass green on cream paper, Space Grotesk headings, Manrope text, IBM Plex Mono labels.

| Path | What it is |
|---|---|
| `index.html` | Portfolio homepage. One static file, no build step. |
| `styleguide/index.html` | Visual styleguide: logo, colour ramps, type scale, spacing, radius, texture, components, do & don't. |
| `design-system/` | Design system source: `tokens.json`, `README.md` (guidelines), Button component (`components/`). |

## Homepage structure

Each section is a rounded panel (`radius-xl` 40px, 24px on phones) that sticks under the nav while the next one slides over it.

1. Hero (green): wordmark, intro, chapter cards
2. 01 About: summary, key numbers, company ticker
3. 02 Experience: accordion, one row open at a time
4. 03 Toolkit: design and data tools
5. 04 Work: bento of three featured projects, index list, filter
6. 05 Contact: email and links

Every section head uses the same hierarchy: mono kicker 13px → H2 48 / 36 / 30px → lead 18px. Panel padding 56 / 40 / 24px at 1440 / 1024 / 375.

## Run locally

```bash
python3 -m http.server 8000
```

Then open http://localhost:8000 and http://localhost:8000/styleguide/.

Project thumbnails are placeholder artwork until real images are added.
