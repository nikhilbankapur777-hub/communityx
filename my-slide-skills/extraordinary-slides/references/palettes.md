# Slide palettes that blend

Each palette is four colors used 60/30/10: a dark base, a light paper, one loud accent, and a darker accent for small text on light backgrounds. Every pair below was contrast-checked (WCAG ratios shown). Accent on dark is for big type, numbers and highlights. On light backgrounds use the dark accent for anything small.

Rule for all of them: one accent only (Daylight adds a mint fill and an amber risk label, see its section). The pack deliberately has no blue-on-charcoal "Cobalt" set: the user declined it, so do not add or suggest one. Charts use the accent for the thing that matters and muted tints of the base for context.

## 1. Midnight and Amber (your signature)
Navy, cream, amber. Authoritative, warm, good for tech briefings.

| Role | Hex | Use |
|---|---|---|
| Base | `0B1020` | dark slides, text on light |
| Paper | `F4F1EA` | cream slides, text on dark |
| Accent | `F5A524` | hero numbers, highlights, full amber slides |
| Accent, dark | `8F5200` | small accent text on cream |
| Muted | `B9C0D4` / `8791AD` | secondary text, context bars |

Contrast: paper on base 16.8, accent on base 9.3, base on accent 9.3, dark accent on paper 5.5.

## 2. Evergreen and Coral
Deep green, warm sand, coral. Calm, human, good for sustainability, health, food, education.

| Role | Hex |
|---|---|
| Base | `0E2A25` |
| Paper | `F3ECDD` |
| Accent | `FF7A59` |
| Accent, dark | `B8431F` |
| Muted | `A9BDB6` / `6F8C84` |

Contrast: paper on base 13.0, accent on base 5.9, dark accent on paper 4.6 (use at 28px or larger).

## 3. Ink and Signal Red
Near-black, off-white, red. Sharp, editorial, good for opinion pieces, launches, news.

| Role | Hex |
|---|---|
| Base | `111214` |
| Paper | `F6F4EF` |
| Accent | `FF4A3D` |
| Accent, dark | `B3201C` |
| Muted | `A3A6AD` / `6B6F78` |

Contrast: paper on base 17.1, dark accent on paper 6.1. Accent on base is about 4.3 to 5, so keep it to big type only.

## 4. Daylight (light, blue and mint)
Warm paper, ink navy, one clear blue, a pale sky field and a mint highlight. Fresh, friendly, projector-safe; good for talks, teaching, product and engineering topics. This is the light-first set: most slides are paper, the statement slide is the sky field.

| Role | Hex | Use |
|---|---|---|
| Base (ink) | `14213D` | text on light, the one dark surface (terminal or code card), hero type |
| Paper | `F6F4EE` | main slide background |
| Field | `CFE4FF` | the full-color statement slide; soft glow shapes at 55% opacity use `9CC2FF` |
| Accent | `2458D3` | eyebrows, numbered badges, key shapes, the primary pill |
| Highlight | `7FE0C0` | one positive fill per slide (dark text on it), glow shapes |
| Highlight, dark | `0B7A5E` | small green text on paper or white |
| Caution | `B45309` | risk labels only, never decoration |
| Body text | `4B5568` | paragraphs on paper or sky |
| Muted | `586177` | footers, sources, captions (5.6 on paper, 4.8 on sky) |
| Surface | `FFFFFF` with `DCE1EA` hairline | the rare card |

Contrast: ink on paper 14.5, accent on paper 5.6, paper on accent 5.6, ink on mint 10.1, ink on sky 12.3, accent on sky 4.7 (28px or larger), dark mint on paper 4.8, body on paper 6.8. Do not use a grey lighter than `586177` for text; `6A7388` fails at 4.3.

Daylight is the one palette that uses two supporting hues: blue is the accent, mint is a fill with dark text, amber is reserved for risk. Never combine them in one chart; a chart uses blue for the hero and neutral tints of ink for the rest.

## 5. Forest and Terracotta
Deep pine, warm linen, terracotta. Organic and grounded; good for sustainability, architecture, healthcare and lifestyle decks. Close to set 2 but deeper and earthier: pick 5 for calm, material, place-based subjects and 2 for friendly, human, community subjects.

| Role | Hex |
|---|---|
| Base (Deep Pine) | `10211B` |
| Paper (Warm Linen) | `F5F2EB` |
| Accent (Terracotta Coral) | `E06D53` |
| Accent, dark (Rust Clay) | `8C3623` |
| Muted (Soft Sage) | `B5C7C0` |

Contrast: paper on base 15.0, accent on base 5.2, dark accent on paper 7.0, muted on base 9.5. Accent on paper is only 2.9, so on light slides use the dark accent for text and the accent for shapes.

## 6. Obsidian and Emerald
Dark obsidian, cool mist, emerald. Modern and analytical; crisp and trustworthy for data-heavy slides, SaaS and product launches.

| Role | Hex |
|---|---|
| Base (Dark Obsidian) | `0D1518` |
| Paper (Cool Mist) | `F2F6F5` |
| Accent (Vibrant Emerald) | `10B981` |
| Accent, dark (Deep Spruce) | `065F46` |
| Muted (Steel Mist) | `9FB3BA` |

Contrast: paper on base 16.9, accent on base 7.3, dark accent on paper 7.1, muted on base 8.5. Accent on paper is 2.3, so never set text in the accent on light slides; use the dark accent. Charts: emerald for the hero series, muted tints for the rest.

## 7. Plum and Champagne
Deep aubergine, soft ivory, warm rose gold. Editorial and creative; sophisticated and expressive for branding, design portfolios and storytelling. This is the pack's only purple-leaning set and it is here by the user's own choice.

| Role | Hex |
|---|---|
| Base (Deep Aubergine) | `1B1124` |
| Paper (Soft Ivory) | `F7F3EE` |
| Accent (Warm Rose Gold) | `E8998D` |
| Accent, dark (Spiced Plum) | `8A4236` |
| Muted (Dusty Lavender) | `C5B9CE` |

Contrast: paper on base 16.5, accent on base 8.1, dark accent on paper 6.5, muted on base 9.7. Accent on paper is 2.0, so on ivory slides use the dark accent for text and keep rose gold for shapes, or put the rose gold on the aubergine slides. The lavender is for secondary text and context on dark slides only.

## Choosing
- Technical or data-heavy: 1.
- Warm or human subject: 2.
- Bold point of view: 3.
- Light, friendly, projector-safe or teaching: 4.
- Sustainability, architecture, healthcare, lifestyle: 5 (or 2 for a friendlier tone).
- SaaS, product launch, analytics: 6.
- Branding, portfolio, storytelling: 7.
- Brand or premium feel: 1 with a cream-led slide mix, or the user's own colors.

Pick one palette per deck and never mix. Alternate base, accent and paper backgrounds across slides so no more than two slides in a row share a background.

## Picking when the user doesn't choose
- If the user names a palette, a brand or colors, use theirs and build the four roles (base, paper, accent, dark accent) from them. Check contrast the same way.
- If they don't say, pick one of the seven at random. Don't default to the first one every time. Tell them in one line which you picked and offer to switch.
- If they have a saved preference (for example the signature Midnight and Amber), that wins over random.

## Purple
Purple is allowed in exactly one place: set 7, Plum and Champagne, which the user added on purpose. The older Plum and Gold set stays removed. Do not add purple, violet or lavender glows, gradients or accents to any other set, and never mix set 7 with another palette in one deck. If the user asks for other purple colors, use their exact hexes.

## Using a palette in a Slides artifact
Declare the hex roles once as `--variables` on `:root` in `project/deck.css` (see `../../slides-style/references/slides-artifact.md`) and use classes, never per-slide hex. Starter stylesheets: `../../slides-style/templates/deck-daylight.css` and `deck-midnight.css`; all seven palettes as classes in `../../slides-style/templates/palettes.css`.
