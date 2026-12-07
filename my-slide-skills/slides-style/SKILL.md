---
name: slides-style
description: Nikhil's deck brand for the Slides artifact: Midnight and Amber (navy, one amber accent, cream for data) or Daylight (light paper, ink navy, blue, pale sky and mint), Space Grotesk and Inter, eyebrow labels, giant hero type. Use with extraordinary-slides for any presentation, briefing, or talk deck; this skill supplies the look, that one supplies the craft.
---

# Slides Style (navy and amber)

This is the brand layer. Always apply `extraordinary-slides` first for story, scale, composition and review; this file only says what colors, fonts and signature moves to use. Reference look: the "GPT-6 Family Briefing" deck, built with more craft: fewer boxes, bigger type, real charts. Sizes are px on a 1920 x 1080 canvas (px / 2 = pt).

## Palette

| Role | Hex |
| --- | --- |
| Dark background | `0B1020` |
| Raised surface on dark (rare) | `151C33`, hairline `27304F` |
| Accent (amber) | `F5A524` |
| Dark amber (text on light, or on amber) | `8F5200` |
| Cream background | `F4F1EA`; raised on cream `FBF9F4`, rule `E6DFCB` |
| Body text on dark | `C8C7C3` |
| Muted on dark | `B9C0D4` (secondary), `8791AD` (captions, sources) |
| Text on amber or cream | `0B1020` |
| Chart context greys on dark | `6B769B`, `A8B0CC` (validated against `0B1020`) |

Amber is the only accent: dominant navy, one amber field slide, cream for dense data. In Midnight and Amber: no blue, no gradients, no accent stripes, underlines or glow.

## Two looks, and the other sets

- **Midnight and Amber** (above) is the default for briefings and dense talks.
- **Daylight** (light paper `F6F4EE`, ink `14213D`, blue `2458D3`, sky field `CFE4FF`, mint `7FE0C0`) is for light, friendly or projector-safe decks and for anything the person asks to be "light". Hexes, contrast and rules: `../extraordinary-slides/references/palettes.md` set 4; compositions: `references/daylight-recipes.md`. Daylight is the one look that may use blue, one gradient on cover and closing, and soft glow ellipses.
- Sets 5 to 7 (Forest and Terracotta, Obsidian and Emerald, Plum and Champagne) are in `../extraordinary-slides/references/palettes.md` for decks whose subject fits them; their variables are in `templates/palettes.css`. Purple appears only in Plum and Champagne, by the user's choice; never add it to another set.

## Type

- Space Grotesk, bold, for eyebrows, titles, numbers and hero words. Inter for body, tables, captions.
- Eyebrow 26px, caps, 4px tracking, amber (dark amber on cream), one short phrase above the title.
- Title 64 to 96px bold, cream on dark, navy on cream. Hero numbers and words 120 to 400px. Statement sentences 72 to 100px.
- Reading text 32 to 40px. Labels 26 to 28px. Source line 24px, `8791AD`.
- Display tracking about -2% at 100px and up. Space Grotesk and Inter are not on every Office install and preview approximately: leave 10% slack in text boxes.

## Canvas

- 16:9. 128px margins; footer source line at `bottom:64px` on every slide that cites something.
- Eyebrow at the top margin, title under it, same position on every content slide. Body spreads down to y 920.
- Left-align everything except full-bleed color-field slides and the cover.

## Signature moves

- Cover: an oversized amber numeral or word bleeding off an edge, title at 120 to 160px, one muted line.
- One full-bleed amber color-field slide holds the line to remember: navy text, the contrast pair in navy and dark amber.
- Dense data goes on a cream slide with navy text; the winning column or cell in dark amber.
- Closing is an action sentence on amber, not "Thank you".
- Cards are a last resort: one row per deck at most, `151C33` with a `27304F` hairline and a 28px radius.

## Content

- Titles are claims or short topic labels in one consistent grammar, no trailing period except deliberate hero statements.
- Every slide with facts ends with a quiet source line; mark vendor-reported numbers as such.
- Every slide has speaker notes: two or three sentences of what to say.

## Building and checking

- Build in the Slides artifact by default: `references/slides-artifact.md` (files, one stylesheet of classes, hard format limits, motion, notes), starting from `templates/deck-midnight.css` or `templates/deck-daylight.css`. Make a .pptx only when asked for that file or when the venue has no internet; then build the artifact first and convert with the same palette, layouts, sections and notes.
- Render every slide and review with `extraordinary-slides` (`references/slide-qa.md`).
- UI work for his apps and sites follows `x0s-design-system` (black and blue), which is deliberately different.

## Other palettes and fonts
Midnight and Amber is the default for this style; Daylight is the light alternative. For other colors, see `../extraordinary-slides/references/palettes.md` (pick one at random if the user wants variety). For other fonts, see `../extraordinary-slides/references/typography.md`. If the user asks for a different palette or typeface, follow them and keep the same layout rules.
