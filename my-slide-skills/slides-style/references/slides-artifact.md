# Building for the Slides artifact

The Slides artifact is the default target for every deck in this pack: it is live, shareable, editable by the person, and exports to .pptx or PDF from the page. Build a .pptx file by hand only when the person asks for that file, or needs the deck offline (no internet at the venue); in that case build the artifact first, then convert with the same palette, layouts and notes.

Sizes are px on a 1920 x 1080 canvas (px / 2 = pt). Margins 128px, so 1664 x 824 inside. 4:3 is 1440 x 1080.

## Files

```
project/deck.json            index: v 5, title, order, sections, faces (and createdOnFiles, lists, format)
project/deck.css             every shared rule and --variable
project/slides/<id>.html     one <section id="<id>"> per slide, notes in a last-child <aside>
```

Write `deck.json` first with the full `order`, then `deck.css` and the cover, publish those three together, then add the remaining slides three at a time. Never publish `index.html`, `SKILL.md` or anything under `artifact-type/`.

## One stylesheet, classes everywhere

- Declare the palette once as `:root { --ink; --paper; --accent; ... }` (see `palettes.md`) and start from `../templates/deck-daylight.css` or `deck-midnight.css`.
- Style a slide with classes on the `<section>` and its children, never `#id` rules and never per-slide hex. A copied slide keeps its classes but gets a new id.
- Specificity trap: `.card p` also hits `<p class="num">` inside the card and wins over `.num`. Write `.card .num`, or give plain text its own class.
- Words people may edit are real text, not `::before` or `::after` content.
- Fonts: one `faces` entry per family with a Google Fonts `href`; at most four. Space Grotesk plus Inter, and JetBrains Mono for eyebrows and code.

## Slide rules that bite

- Every text element sets its own `font-size`, 24px or more. Footer source line: one 24px row pinned at `bottom:64px`, and that slide gets `padding:128px 128px 160px`.
- Content fills about 70 percent of the column or spreads with `justify-content:space-between`. Title at the top margin on every content slide.
- Each section needs a `background`. One full-color statement slide per deck. One plain gradient at most (cover and closing); never conic, stacked or sized gradients.
- Blobs and glows are `<x-shape kind="ellipse">` with `opacity`, listed first so they sit under the text. No `z-index`.
- A `<div>` with more than 24 pinned (`position:absolute`) children disappears; at most 200 elements per slide.
- No `data:` URIs, no http images. Upload every screenshot or font as an asset and use the returned `/_blob/<id>` verbatim.
- Every `<img>` gets `alt` that says what it shows, explicit `width` and `height`, and `object-fit:contain` for screenshots (`cover` for photos).
- `<th>` only in the first table row; table rows render taller than `2.1 x font-size`, so leave a full row of slack under a table before any note or footer.
- Icons in circles and a row of rounded cards are allowed only as the one card row per deck (see `extraordinary-slides`).

## Motion

- Plain CSS in `deck.css`: `@keyframes rise { from { opacity:0; transform:translateY(24px) } to { opacity:1; transform:none } }`, then `.rise { animation: rise 600ms ease-out both }` with `.d1 .d2 .d3` delays of 150, 300, 450ms. The whole slide is visible within a second.
- The plain rule is the finished look; the start lives in the keyframes. Animate opacity, transform, colors, filter, shadow; never size or position.
- A speaker-paced reveal uses `class="fragment"`; style `.fragment` for before the click and `.fragment.visible` after. A child rule such as `.fragment.visible .x` shows from the start, so put the style on the fragment itself.
- Slide-to-slide: `data-transition="fade"` on the slide being left. Never flash more than three times a second. Do not write `prefers-reduced-motion` rules; they never run.

## Speaker notes

One `<aside>` as the last child of each `<section>`: two or three sentences of what to say, plain text, 4,000 characters at most, readable by anyone who opens the deck.

## Slide types that recur

- Cover and closing: hero background (one gradient), glow shapes, giant title, one muted line; closing is an action sentence and chips, not "Thank you" alone.
- Statement: full color field, 100 to 128px claim, one 34px support line.
- Screenshot and takeaway: see `daylight-recipes.md`.
- Tool or comparison table: a real `<table>`, first row `<th>`, widths in % on the first row.
- Process flow: pills joined by `<x-shape kind="arrow-right">` at about 2:1, in a flex row.

## Check before saying done

1. Publish, then preview the cover, the densest slide and any slide with a table or screenshot; a preview only approximates.
2. Titles read in order tell the story; every screenshot has alt text and a source in the notes.
3. No hex outside `:root`, no font under 24px, no purple outside the Plum and Champagne set.
4. If the person must present offline, build the .pptx from the same content: theme colors set once, layouts, sections, notes, native animation, and render every slide to an image before delivering.
