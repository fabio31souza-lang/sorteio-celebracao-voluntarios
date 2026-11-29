---
name: Sorteio · Celebração Voluntários
description: A live number draw for the church's volunteer celebration, projected on a 16:9 telão and dressed in the event's LED panel art.
colors:
  cyan: "#3fb6e6"
  cyan-hi: "#66c8ee"
  ice: "#bfe7f6"
  ice-dim: "#8fb7c9"
  ground: "#0e1821"
  ground-deep: "#091017"
  card: "#101c28"
  well: "#0b141d"
  ink: "#06121c"
  white: "#f2f4f6"
  ball-face: "#f6f8fa"
  ball-shade: "#dfe7ec"
  line: "rgba(191, 231, 246, .16)"
  line-strong: "rgba(191, 231, 246, .34)"
  error: "#ff9b8a"
typography:
  display:
    fontFamily: "Archivo, system-ui, sans-serif"
    fontSize: "min(46vh, 34vw)"
    fontWeight: 900
    lineHeight: 1
    letterSpacing: "-0.04em"
    fontFeature: "tnum"
  headline:
    fontFamily: "Archivo, system-ui, sans-serif"
    fontSize: "clamp(30px, 3.2vw, 46px)"
    fontWeight: 900
    lineHeight: 1
    letterSpacing: "-0.012em"
  numeral-field:
    fontFamily: "Archivo, system-ui, sans-serif"
    fontSize: "clamp(24px, 2vw, 30px)"
    fontWeight: 800
    fontFeature: "tnum"
  title:
    fontFamily: "Archivo, system-ui, sans-serif"
    fontSize: "clamp(19px, 1.6vw, 24px)"
    fontWeight: 400
  body:
    fontFamily: "Archivo, system-ui, sans-serif"
    fontSize: "18px"
    fontWeight: 400
  label:
    fontFamily: "Archivo, system-ui, sans-serif"
    fontSize: "17px"
    fontWeight: 600
    letterSpacing: "0.14em"
rounded:
  pill: "999px"
  result: "26px"
  card: "22px"
  slab: "16px"
  button: "14px"
  control: "12px"
  segment: "10px"
spacing:
  xs: "10px"
  sm: "14px"
  md: "16px"
  lg: "28px"
  xl: "44px"
components:
  button-draw:
    backgroundColor: "{colors.cyan}"
    textColor: "{colors.ink}"
    typography: "{typography.headline}"
    rounded: "{rounded.slab}"
    height: "clamp(66px, 7.5vh, 82px)"
    width: "100%"
  button-draw-hover:
    backgroundColor: "{colors.cyan-hi}"
  button-primary:
    backgroundColor: "{colors.cyan}"
    textColor: "{colors.ink}"
    rounded: "{rounded.button}"
    padding: "0 30px"
    height: "60px"
  button-primary-hover:
    backgroundColor: "{colors.cyan-hi}"
  button-ghost:
    backgroundColor: "transparent"
    textColor: "{colors.ice}"
    rounded: "{rounded.button}"
    padding: "0 30px"
    height: "60px"
  chip:
    backgroundColor: "transparent"
    textColor: "{colors.ice}"
    rounded: "{rounded.pill}"
    padding: "0 14px"
    height: "34px"
  input-number:
    backgroundColor: "{colors.card}"
    textColor: "{colors.white}"
    typography: "{typography.numeral-field}"
    rounded: "{rounded.control}"
    height: "60px"
  card:
    backgroundColor: "{colors.card}"
    rounded: "{rounded.card}"
    padding: "clamp(24px, 3.4vw, 44px)"
  well:
    backgroundColor: "{colors.well}"
    textColor: "{colors.ice}"
    rounded: "{rounded.slab}"
    padding: "22px 24px"
  event-pill:
    textColor: "{colors.ice}"
    rounded: "{rounded.pill}"
    padding: "0 26px"
    height: "46px"
  tile:
    backgroundColor: "{colors.cyan}"
    textColor: "{colors.ink}"
    rounded: "{rounded.slab}"
    size: "58px"
  result-ball:
    backgroundColor: "{colors.ball-face}"
    textColor: "{colors.ink}"
  history-number:
    backgroundColor: "{colors.ground-deep}"
    textColor: "{colors.white}"
    rounded: "{rounded.control}"
    height: "46px"
---

# Design System: Sorteio · Celebração Voluntários

## Overview

**Creative North Star: "The Panel at Night"**

The page is the event's LED panel art lit for a dark hall: a grained navy field, cyan silk light falling from the top edge, marble Corinthian columns standing at both sides, and heavy white Archivo lettering. The functional layer sits in that world as one solid navy card, the arrangement of sorteio.com's number draw carried over as the user asked. The world supplies the material; the reference supplies the layout.

Everything is sized for the back of the room. The base design is 1280×800 and the page scales itself to the projector (zoom 0.75 to 1.7), so a 1920×1080 telão gets the same composition at 1.2×. Density is low: one sentence of inputs, two or three switches, one full-width cyan slab. The reveal is the show: the drawn number appears as a white slab, up to 260px tall, in a dialog crowned by the same silk.

Cyan is the only voice that acts. Ice labels, white numerals, navy everywhere else.

**Key Characteristics:**
- Navy ground (#0e1821) with an overlay grain, never flat black.
- Panel imagery (silk crown, column wings) is fixed scenery behind the content, masked to fade into the ground.
- One accent: cyan for the act of drawing and for "on"; ice for labels and hairlines.
- Archivo variable, 900 for display and numerals, 400 to 800 for UI.
- Tabular numerals wherever a number is shown or typed.

## Colors

A night palette taken from the panel: navy darks, a cyan accent and an ice tint of it for everything secondary.

### Primary
- **Silk Cyan** (`cyan`): the Sortear slab, the primary dialog button, the card's icon tile, switches when on, input focus rings and caret, the newest number in the history strip, confetti.
- **Lit Cyan** (`cyan-hi`): hover state of every cyan surface, and the "Mais ações" disclosure text.

### Secondary
- **Ice** (`ice`): the event pill, the sentence text inside the well, chip and ghost-button text, stepper glyphs, section labels, the focus outline, the pressed segment.
- **Faded Ice** (`ice-dim`): secondary text (history count, "Limpar histórico", segment caption) and the switch knob when off.

### Neutral
- **Panel Navy** (`ground`): the page field, part of a vertical gradient that runs from #0c151d at the top through #12202d to `ground-deep` at the bottom.
- **Deep Navy** (`ground-deep`): the bottom of the field, the scrollbar track, the history number fill (at 75%).
- **Card Navy** (`card`): the drawer card, the result dialog, input and stepper fills.
- **Well Navy** (`well`): the recessed band that holds the input sentence.
- **Ink** (`ink`): text on cyan and on the white result slab. Never pure black.
- **Stage White** (`white`): headings, numerals, body option text.
- **Slab White** (`ball-face` to `ball-shade`): the top-to-bottom gradient of the result number slab.
- **Ice Hairline** (`line`, `line-strong`): ice at 16% and 34% alpha for every border; the strong one for controls and the dialog edge.
- **Error Coral** (`error`): validation text and the invalid-field border; also the armed state of "Limpar histórico".

### Named Rules
**The One Voice Rule.** Cyan means "do it" or "on". It fills the Sortear slab, the primary dialog button, the tile and active switches, and nothing decorative. Every other emphasis is ice or white.

**The Ink-on-Light Rule.** Text on cyan or on the white slab is `ink` (#06121c), never white and never #000.

## Typography

**Display Font:** Archivo (variable 100–900, self-hosted woff2, with system-ui, sans-serif)
**Body Font:** Archivo (same family)

**Character:** One grotesque in two registers. At 900 with tight tracking it is the panel's heavy white lettering; at 400 to 600 it is plain, readable UI.

### Hierarchy
- **Display** (900, min(46vh, 34vw), line-height 1, -0.04em, tabular): the countdown numeral. The result slab uses the same weight at a computed size from 22px to 260px (one number: 30% of viewport height, capped at 260px), tracking -0.03em.
- **Headline** (900, clamp(30px, 3.2vw, 46px), line-height 1, -0.012em, word-spacing 0.1em): the card title and the result dialog title. The Sortear slab uses 900 at clamp(24px, 2.2vw, 30px).
- **Numeral field** (800, clamp(24px, 2vw, 30px), tabular): typed quantity and range values; history numbers use 800 at 22px.
- **Title** (400, clamp(19px, 1.6vw, 24px)): the input sentence "Sortear … número entre … e …" in ice.
- **Body** (400, 18px): switch labels. Dialog buttons are 800 at 20px; chips and text buttons 600 at 15px.
- **Label** (600, 17px, 0.14em, uppercase): the "Já sorteados" strip heading only. The event pill is 700, 20px, 0.07em, uppercase.

### Named Rules
**The Tabular Rule.** Every displayed or typed number uses `font-variant-numeric: tabular-nums`, so digits never shift while rolling.

**The Two-Caps Rule.** Uppercase belongs to the event pill (it reproduces the panel's "CELEBRAÇÃO" pill) and the history heading. Everything else is sentence case.

## Layout

A single centred column over fixed scenery. `main` is a flex column, centred, padded `clamp(28px, 5vh, 64px)` at the top and 56px at the bottom, with a 16px minimum side gutter that respects safe-area insets. From the top: the event pill, then the card (max 980px), then the history strip at the same 980px width. The full-screen toggle sits fixed at the top right (18px / 20px).

The whole of `main` and the result dialog are zoomed by `min(innerWidth / 1280, innerHeight / 900)`, clamped to 0.75 to 1.7, so the 1280×800 design fills a projector. The dialog is 1120px wide, capped at the viewport minus 40px divided by the zoom.

Spacing steps are 10, 14, 16 and 26 to 30px; card padding runs `clamp(24px, 3.4vw, 44px)`. The input sentence wraps freely and stays centred.

Breakpoints: under 1100px the column wings fade to 45% opacity; under 700px they are removed, the pill shrinks to 15px / 38px, the well tightens to 16px padding and the countdown segments lose their indent.

## Elevation & Depth

Depth comes from three layers: fixed scenery (silk, columns, grain) at the back, the solid navy card floating above it on a long, soft, dark shadow, and full-screen overlays (countdown, result) over a 78% navy scrim with a 6px backdrop blur. Shadows are always diffuse, tinted toward the navy (rgba(2, 7, 12, …)), and fall downward. No hard offsets and no coloured glows, except a 3px cyan halo on focused inputs and on the newest history number.

### Shadow Vocabulary
- **Card float** (`box-shadow: 0 30px 80px rgba(2, 7, 12, .7), 0 2px 8px rgba(2, 7, 12, .5)`): the drawer card.
- **Dialog float** (`box-shadow: 0 40px 120px rgba(0, 0, 0, .7)`): the result dialog.
- **Slab lift** (`box-shadow: 0 14px 30px rgba(2, 7, 12, .5)`): the Sortear slab; 0 18px 36px at .55 on hover. The dialog primary button uses 0 10px 24px at .5.
- **Pill glass** (`box-shadow: 0 10px 30px rgba(0, 0, 0, .35), inset 0 1px 0 rgba(220, 245, 255, .25)`): the event pill only.
- **Focus halo** (`box-shadow: 0 0 0 3px rgba(63, 182, 230, .25)`): focused number inputs.

### Named Rules
**The Scenery Stays Back Rule.** The panel imagery is fixed, non-interactive and masked to transparent toward the centre (wings fade from 40% to 92% of their width, silk fades downward and at both sides). Content never sits on raw imagery except the result dialog's silk header, which carries a navy gradient scrim.

## Shapes

Soft, generous rectangles; nothing sharp, nothing fully round except pills and switches. Radius steps by size: 26px for the dialog, 22px for the card, 16px for the well, tile and Sortear slab, 14px for dialog buttons and the icon button, 12px for inputs, steppers and history numbers, 10px for countdown segments, and full pills for the event pill, chips and switch tracks. The result slab's radius scales with its type (0.26 × font size). Every edge is a 1.5px ice hairline; the event pill alone uses a 2px ice border at 55%.

## Components

### Buttons
Confident slabs; the primary is solid cyan, the rest are outlines in ice.
- **Shape:** gently rounded (16px for the Sortear slab, 14px for dialog buttons).
- **Draw (Sortear):** full width of the card, `clamp(66px, 7.5vh, 82px)` tall, cyan fill, ink text at 900, a trailing chevron that slides 4px right on hover.
- **Primary (dialog):** 60px tall, 30px side padding, cyan fill, ink text at 800 / 20px, leading 22px icon.
- **Hover / Active:** cyan lifts to `cyan-hi`; the slab presses down 2px on `:active`. Disabled drops to 55% opacity.
- **Ghost:** transparent with a `line-strong` hairline and ice text; on hover the border turns ice and text white.
- **Text button:** borderless faded-ice text with a leading icon ("Limpar histórico"); turns coral when armed for confirmation.
- **Icon button:** 48px square, 14px radius, translucent deep-navy fill, ice glyph.

### Chips
- **Style:** 34px pill, transparent, `line-strong` hairline, ice text at 600 / 15px ("Personalizar").
- **State:** expanded fills with ice at 10% and turns the text white. Countdown segments are 38px, 10px-radius outlines; the pressed one fills solid ice with ink text.

### Cards / Containers
- **Corner Style:** 22px (card), 26px (result dialog).
- **Background:** card navy, with a short top gradient from #13212f over the first 22%.
- **Shadow Strategy:** Card float and Dialog float (see Elevation & Depth).
- **Border:** 1.5px ice hairline; `line-strong` on the dialog.
- **Internal Padding:** `clamp(24px, 3.4vw, 44px)`.
- **Well:** a recessed band in well navy, 16px radius, 22px × 24px padding, holding the input sentence centred and wrapping.

### Inputs / Fields
- **Style:** 60px tall number fields in card navy, `line-strong` hairline, 12px radius, white 800 tabular numerals, centred, cyan caret. The quantity sits in a stepper: minus and plus 46px buttons with ice glyphs, divided by hairlines.
- **Focus:** border turns cyan with a 3px cyan halo (inside the stepper, an inset 2px cyan ring).
- **Error:** border (or the stepper's border) turns coral; the message appears below the well in coral at 17px / 500.

### Switches
- **Style:** 52 × 30px pill track in #233646 with an ice hairline; 21px knob in faded ice.
- **On:** the track fills cyan and the knob slides 22px and turns white, on the out-expo ease.
- **Focus:** the global 2.5px ice outline at 3px offset moves to the track.

### Event Pill (signature)
The panel's "CELEBRAÇÃO" pill reproduced: 46px tall, full pill radius, 2px ice border at 55%, a glassy vertical gradient from rgba(120, 170, 200, .32) to rgba(30, 58, 80, .55), ice uppercase 700 / 20px at 0.07em tracking, sitting over the silk at top centre.

### Result Slab (signature)
The drawn number as a white slab: a #f6f8fa to #dfe7ec vertical gradient, ink numerals at 900 with -0.03em tracking, radius and shadow proportional to the font size. While rolling it is a dark navy slab with faded-ice digits and an inset hairline; on lock it scales from 1.18 to 1 with a brief brightness flash (0.7s). The dialog header behind it is the silk image under a navy scrim, with the cyan tile and a 900 headline. Cyan, lit cyan, ice, white and a deeper #1f7fb8 confetti falls on reveal.

### History Strip
Wrapped 46px tiles at 12px radius, deep navy at 75% with an ice hairline, white 800 / 22px tabular numerals. The newest round's numbers carry a cyan border and a 3px cyan halo.

## Do's and Don'ts

### Do:
- **Do** keep the navy ground with its grain overlay (fractal noise at 9% opacity, overlay blend) behind every surface.
- **Do** frame the page with the panel's own imagery (silk crown at top, marble column wings at the sides) as fixed, masked scenery.
- **Do** reserve cyan (#3fb6e6) for the draw action, active states and the newest result; use ice (#bfe7f6) for labels and hairlines.
- **Do** set every number in Archivo with tabular figures, and display numerals at 900.
- **Do** design at 1280×800 and let the zoom scale it to the telão; check legibility at 1920×1080.
- **Do** use 1.5px ice hairlines (16% or 34% alpha) for every edge.
- **Do** keep motion on the out-expo curve `cubic-bezier(.16, 1, .3, 1)` and collapse it under `prefers-reduced-motion`.

### Don't:
- **Don't** use pure black or white text on cyan; text on cyan or on the white slab is ink (#06121c).
- **Don't** add a second accent hue; the panel has one light colour, and it is cyan.
- **Don't** use hard offset shadows or coloured glows; depth is long, soft, navy-tinted shadow.
- **Don't** put content directly over raw panel imagery without a navy scrim.
- **Don't** invent uppercase kicker labels over headings; uppercase is limited to the event pill (the panel's own device) and the history heading.
