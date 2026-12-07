---
name: extraordinary-slides
description: Design rules and a quality bar for decks that look designed, not templated: story first, scale contrast, few boxes, varied compositions, real charts, restrained color and type, motion, and a render-and-critique pass. Use for any presentation, briefing, pitch, or talk, in any tool or format.
---

# Extraordinary Slides

The target is the Slides artifact (HTML and CSS on a 1920 x 1080 canvas, one shared `deck.css`); `../slides-style/references/slides-artifact.md` holds its file layout and hard limits. Cheap-looking decks fail in the same ways: every slide is the same row of rounded cards, text is small, the bottom third is empty, numbers sit in boxes instead of becoming the slide, and nothing was cut. This skill is the opposite checklist. A brand skill (colors, fonts) layers on top; this one decides story, scale and composition. Sizes below are px on a 1920 x 1080 canvas (px / 2 = pt).

## 1. Story before slides

- Write the title sequence first, one sentence per slide. If the titles alone do not tell the story, fix the story, not the slides.
- One claim per slide, and the slide is its evidence. Arc: what it is, what is surprising, the proof, the cost or risk, what to do.
- Cut after drafting: lose a quarter of the slides and 40% of the words. If a slide can vanish and nobody notices, it goes.
- End on a decision or action, never "Thank you".
- Choose the one number or image the audience must remember and give it a full-size slide of its own.

## 2. Scale is the whole trick

- Every slide has one dominant element 4 to 10 times bigger than anything near it: a number, a phrase, a chart. The eye must know where to start within half a second.
- Three type levels per slide at most: hero (120 to 400), statement (56 to 96), reading text (32 to 40). Labels and sources 24 to 28; nothing under 24.
- Sentences are 32px or larger. If text only fits smaller, cut words, never shrink.
- Numbers as heroes: 200 to 400px with a one-line caption. A 100px sentence can be a whole slide.

## 3. Fewer boxes

- Default to no containers. Group with space, alignment, hairline rules (1 to 2px, 12 to 20% opacity) and color fields.
- A row of rounded cards is the strongest "template" signal. Allow at most one card row per deck, and only for parallel items that each need their own surface.
- Prefer typographic rows: big label, big value, one-line note, hairline between.
- Never: coloured edge stripes on cards, gradient blobs, emoji, icons in circles as bullets, stock-looking clip art.

## 4. Vary composition inside a fixed system

- In a 12 to 15 slide deck use at least seven different compositions and never the same one twice in a row (catalog: `references/layout-patterns.md`).
- Fixed: margins, grid, type scale, title position on content slides, footer, one recurring motif. Varying composition on a fixed system reads as designed; varying everything reads as random.
- Alternate backgrounds on purpose: dark, light, and one full color field for the line people should remember.
- Fill the canvas. Anchor the body low or spread it with space-between so content spans top to bottom. A short block hanging under a heading, with an empty lower third, reads unfinished.

## 5. Show data as data

- A stat in a box is a caption pretending to be a chart. If numbers compare, draw the comparison (`references/data-slides.md`).
- Highlight one series in the accent, mute the rest, label values on the marks, annotate the insight on the chart itself ("2.3x").

## 6. Type and color craft

- Two typefaces at most. Display: line-height 1.0 to 1.1, slightly negative tracking at 100px and up. Text: 1.35 to 1.45.
- Sentence case titles. Capitals only for small eyebrow labels with wide tracking.
- Text columns 800 to 1000px, 40 to 65 characters per line. Left-align paragraphs; center only a statement or cover.
- 60 / 30 / 10: one dominant surface, one supporting tone, one hero accent. Use the accent for the single thing that matters on each slide; an accent used everywhere signals nothing.
- Contrast 4.5:1 for text, 3:1 at 44px and up and for chart marks. Never color alone for meaning.

## 7. Motion

- Only to direct attention: staggered arrival (whole slide visible within a second), numbers counting up, bars growing. No spin, bounce, or per-letter effects. Click-paced reveals only when the speaker needs the pace.

## 8. Verify like a critic

- Render every slide and look at a contact sheet (`scripts/contact_sheet.py`), then run `references/slide-qa.md`.
- Three tests: squint (does the hero survive a blur), three seconds (can a stranger state the point), delete (what can go).
- Fix, re-render once, and state any assumptions in one line.

## References

- `references/layout-patterns.md`: fourteen compositions with sizes and when to use each.
- `references/data-slides.md`: choosing a form, highlighting, labeling, honest axes.

- `references/slide-qa.md`: the review checklist, Slides-artifact checks and the list of anti-patterns.

## Palettes and typography
- Color: `references/palettes.md` lists seven blended palettes with hex codes (Midnight and Amber, Evergreen and Coral, Ink and Signal Red, Daylight, Forest and Terracotta, Obsidian and Emerald, Plum and Champagne). Purple lives only in Plum and Champagne; there is no blue-on-charcoal set. If the user doesn't choose, pick one at random and say which. Their own colors or saved preference win.
- Type: `references/typography.md` gives pairings by mood. Follow what the user asks for; don't hard-code one font.
