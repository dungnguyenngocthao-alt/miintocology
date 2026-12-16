# UTSync: content notes

Source for `project-utsync.html`. Update here first, then the page.

## Source
- Figma: "[Dung] Self-branding (Copy)", frame 9 (node 55:6699): design system sheet, 10 wireframes, logo text, two UI mockups. The hero line comes from the UTSync cover, which sits hidden under the PBMS cover in that frame
- App Store: https://apps.apple.com/vn/app/utsync/id6742807120 (features, screens, first released 04/05/2025)
- "Everyone knows who is doing what" translates "ai làm gì cũng rõ ràng" from the App Store screenshots

## Design system
- Colours are read from the Figma sheet: primary has one name and two values, Người tạo (creator, orange) and Người xử lý (handler, cyan). The last four gradients and the status colours are close readings from pixels
- Type sizes and weights: Figma sheet (Montserrat)
- Icons (`assets/projects/utsync/system/icons/`): cut from the App Store screens as masks, so CSS can recolour them. The sheet holds about 173; the page shows 24
- Components are HTML, rebuilt from the app screens and the English mockups. Progress times and the notification text are sample content
- The Creator / Handler switch only changes `--p1` to `--p7` and the role's ticket content

## Images (`assets/projects/utsync/`)
- `cover.jpg`, `cover-m.jpg`, `app/overview.png`: the two Figma mockups; the cover gets a deep teal gradient from the cyan scale
- `app/`, `system/use-*.jpg`: cropped from the App Store screenshots
- `wire/`, `brand/`: the original Figma uploads, cropped

## To confirm
- Overview, Challenge, Approach and Result copy: first draft, written from the sources above
- The old portfolio says the system followed VLU's brand guideline; the page says "worked with developers" and leaves VLU out, since the app is for UTS
- Year (2025, from the App Store release) and Tools (Figma)
- No user flow section, on request
