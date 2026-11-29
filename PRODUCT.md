# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Stack

Static HTML/CSS/JS in a single page, with no build step and no network dependency at runtime. Fonts and images are self-hosted next to `index.html`.

The user wants two ways to open it: the local file, which works without internet, and a private online link.

## Users

The primary user is the event host or a volunteer at the church's "Celebração Voluntários" event. They run the prize draws live on stage from a computer connected to a 16:9 projector/telão (1920×1080). The audience in the room watches the screen. It is a dark hall where people read from a distance.

## Product Purpose

The page is a number draw (sorteador de números), modelled on the function of sorteio.com/sorteio-de-numeros. The host sets a range, sets how many numbers to draw, and draws. The result is revealed to the room.

Success means the room sees a fair and legible draw, and the host can run several prizes in a row without fiddling.

## Positioning

It is made for this one event: it carries the event's visual identity, not a generic tool's. It also remembers the numbers already drawn, so a winner cannot come out again in a later prize round.

## Operating Context

- Several prizes are drawn one after another during the event. Already-drawn numbers are excluded from later rounds by default, and the host can clear the history.
- It is shown full screen on a projector, so it must read from the back of the room.
- The host drives it with a mouse or keyboard.
- The connection may be unreliable at the venue, so the local file must work offline.

## Capabilities and Constraints

- Inputs:
  - how many numbers to draw;
  - the minimum and maximum of the range.
- Options, all present in the reference:
  - do not repeat numbers;
  - countdown animation;
  - sort the results in ascending order;
  - sound on or off.
- After a draw: draw again, or copy the result.
- Randomness comes from the browser's cryptographic RNG (`crypto.getRandomValues`), which is unbiased.
- The history of drawn numbers persists across reloads (localStorage).
- Language: Brazilian Portuguese.

## Brand Commitments

The page must match the event panel art `../PAINEL LED FUNDO.png`. The user made this binding for all the event's material on 28/11/2026. The art has:

- a deep navy background with grain;
- cyan/electric-blue silk light streaks;
- heavy white sans lettering;
- "CELEBRAÇÃO" in a light-blue outlined pill;
- marble Corinthian columns.

The sponsor loop videos in `../Videos finais/` already follow this identity.

## Evidence on Hand

- `../PAINEL LED FUNDO.png` is the event art (3328×769).
- `../_loop/bg_plate.png` is the same art with the centre title removed.
- `../_loop/fonts/` holds the Archivo font, already used in the sponsor loops.
- There is no church logo file or prize list on hand, so do not invent prize names.

## Product Principles

1. The room must be able to read it: big numerals, high contrast, legible from the back.
2. The draw must look fair: the reveal is a show, but it never hides or fakes the result.
3. The host must be able to run round after round fast, without menus.
4. It must work offline.
