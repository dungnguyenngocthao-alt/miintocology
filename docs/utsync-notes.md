# UTSync: content notes

Source for `project-utsync.html`. Update here first, then the page.

## Source
- Figma: "[Dung] Self-branding (Copy)", frame 9 (node 55:6699): design system sheet, 10 wireframes, two UI mockups. The UTSync cover sits hidden under the PBMS cover in that frame
- App Store: https://apps.apple.com/vn/app/utsync/id6742807120 (features, screens, first released 04/05/2025)
- All section copy: supplied by Dung, 2026-12-17. Labels inside the design system cards and the Switch the role line are ours

## Design system
- Colours are read from the Figma sheet: primary has one name and two values, Người tạo (creator, orange) and Người xử lý (handler, cyan). The last four gradients and the status colours are close readings from pixels
- Type sizes and weights: Figma sheet (Montserrat)
- Icons (`assets/projects/utsync/system/icons/`): cut from the App Store screens as masks, so CSS can recolour them. The sheet holds about 173; the page shows 24
- Components are HTML, rebuilt from the app screens and the English mockups. Progress times and the notification text are sample content
- The Creator / Handler switch only changes `--p1` to `--p7` and the role's ticket content

## Images (`assets/projects/utsync/`)
- `cover.jpg`, `cover-m.jpg`, `app/overview.png`: the two Figma mockups; the cover gets an orange gradient (#FF8302 to #FFC65C), and so does the showcase board (in CSS)
- `app/`, `system/use-*.jpg`: cropped from the App Store screenshots
- `wire/`, `brand/`: the original Figma uploads, cropped

## To confirm
- Year (2025, from the App Store release) and Tools (Figma)
- No user flow section, on request
