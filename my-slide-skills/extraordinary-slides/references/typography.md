# Typography: follow what the user wants

Type is chosen per deck from the user's wishes, not fixed. Ask or infer one word for the mood, then pick a pairing. If they name fonts, use those and skip this table.

| Mood the user asks for | Heading | Body | Notes |
|---|---|---|---|
| Modern, techy (default for your style) | Space Grotesk 700 | Inter | tight tracking on big headings (-2 to -4px) |
| Editorial, serious | Fraunces or Playfair Display 700 | Inter | serif only for headings, never body |
| Friendly, human | DM Sans 700 | DM Sans | rounded feel, more line height (1.4) |
| Bold, poster-like | Archivo Black or Bebas Neue | Inter | all caps only for short headings |
| Premium, calm | Cormorant Garamond 600 | Jost | generous whitespace, lighter weights |
| Safe for PowerPoint files | Arial or Calibri | same | the user's machine may lack other fonts |

## Rules that hold for any pairing
- Two families at most. One for headings, one for body.
- Minimum text on a 1920x1080 slide: 24px. Source lines and tick labels sit at 24 to 26px.
- Scale contrast does the work: hero number or title 4 to 10 times the body size.
- Heading tracking tightens as size grows. Small caps labels get +2 to +3px tracking.
- Weight changes (400, 600, 700) before size changes for emphasis within a line.
- Load web fonts from Google Fonts in the deck face list (`deck.json` `faces`, one entry per family, four at most). Always give a fallback (Arial). A deck that must run offline gets the same faces embedded or falls back to Arial and Calibri.
- JetBrains Mono is the eyebrow and code face in Daylight; keep it to eyebrows, terminals and numbers.
- When the user says "too big" or "too small", scale every heading step by about 20 percent, not one slide.
