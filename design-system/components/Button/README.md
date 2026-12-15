# Button

The single action control of the system: a flat pill with a round arrow chip. Calm and clear, no 3D effects. Structure follows the "Button Style 1" set on the Figma Buttons page (four styles, four sizes, five states); the look follows the pill-and-chip buttons of the reference sites.

## When to use
- **Filled** (grass green, charcoal chip with a white arrow): the one primary action on a screen.
- **Outlined** (white pill, green chip; the Figma name is kept, there is no outline): secondary actions, and buttons on the floating nav.
- **Ghost** (cream pill, charcoal chip): quiet actions inside cards and panels.
- **Text** (underlined link with a small arrow): inline and low-emphasis actions.

Default radius is `radius-pill`. Use one shape per group of buttons.

## Anatomy and spec
- Label: Manrope Bold 15 / 20 (Small 14, Tiny 13), charcoal on every fill.
- Chip: a circle 40 / 34 / 28 / 22 px with a 12px line arrow, 12px from the label. On hover the arrow slides 3px to the right.
- Heights: Large 56 · Medium 48 · Small 40 · Tiny 32. With a chip the pill hugs it (8 / 7 / 6 / 5 px around the chip; 26 / 22 / 18 / 12 px on the label side).
- Flat: no strokes, no shadows, no base or press-down. Hover lightens the fill one step (Filled green-400, Outlined green-50, Ghost a darker cream); pressed darkens one step (Filled green-600, Outlined green-100, Ghost paper-200).
- Disabled: cream pill, muted label and chip.
- Loading: the label is replaced by a 16px spinning ring in the label colour.

## What the consumer provides
The label (children), `onClick`, and an `aria-label` when loading or icon-only.

## Accessibility
Labels are charcoal #2C2E2A: 7.7:1 on green, 13.7:1 on white, 11:1 on cream. The white arrow on the charcoal chip is 13.7:1. Focus ring is 3px `orange-600` with a 3px offset.
