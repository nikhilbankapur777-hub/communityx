# Slide QA

Run after rendering every slide to an image. Look at a contact sheet first for rhythm, then each slide at full size.

## Deck level

- [ ] Titles read in order tell the whole story.
- [ ] At least seven distinct compositions; none repeated back to back.
- [ ] Backgrounds alternate on purpose, with one color-field slide for the line to remember.
- [ ] At most one row of cards in the whole deck.
- [ ] The ending is an action or decision.
- [ ] Margins, title position, footer, type sizes, and accent use are identical across slides of the same kind.

## Slide level

- [ ] One dominant element, at least four times the size of its neighbors.
- [ ] A stranger can state the point in three seconds.
- [ ] Squint test: blur the render; the hero is still the first thing seen.
- [ ] Content spans the height; no empty lower third, no centered paragraph.
- [ ] Sentences are 32px or larger; nothing is under 24px.
- [ ] No text overflows, collides, or breaks inside a word; no number split from its unit.
- [ ] Data is drawn, not boxed; the highlighted series is labeled; axes are honest.
- [ ] Contrast holds: text 4.5:1, large text and marks 3:1.
- [ ] Every claim has a source line, quiet but present; independent versus vendor numbers are distinguished.
- [ ] Notes carry the script so the slide can stay light.

## Slides artifact checks

- [ ] Colors only as `--variables` in `deck.css`; no hex in slide files; purple only if the deck uses the Plum and Champagne set, never as a glow or gradient in another set.
- [ ] Classes, not `#id` rules; `.card p` style rules do not swallow `.num` or other classed text.
- [ ] Every image is an uploaded asset with `alt`, width and height; screenshots use `contain`.
- [ ] A note or footer sits a full table row below any table (rows render taller than estimated).
- [ ] Footer is one 24px row at `bottom:64px` and the slide has `padding-bottom:160px`.
- [ ] Muted text is `586177` or darker on paper and sky; `6A7388` fails 4.5:1.
- [ ] Preview the cover, the densest slide, every table and every screenshot slide before saying done.
- [ ] Offline delivery requested? The .pptx is built from the same content and rendered slide by slide.

## Anti-patterns that read as cheap

1. The same row of rounded cards on many slides.
2. Stat tiles instead of a chart.
3. Small body text (under 32px) and tiny footers doing the explaining.
4. An empty lower third, or everything vertically centered under a heading.
5. A colored edge stripe or underline under every title.
6. Gradient blobs, glow, drop shadows on everything, emoji, icons in circles.
7. Accent color on every element.
8. Centered paragraphs; long lines over 1000px.
9. Titles that are topics, not claims; "It is not X, it is Y" drama.
10. Bullets, four or more per slide.
11. A "Thank you" or "Questions?" slide as the finish.
12. Identical animation on everything.

## Fix order

Structure first (story, cuts), then composition, then scale, then type and color, then polish. Never polish a slide that should be deleted.
