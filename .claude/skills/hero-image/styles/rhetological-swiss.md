# Rhetological Swiss (series)

The house look for the **rhetological fallacies** series: posts that each dissect
one fallacy or rhetorical move as it shows up in business and office life.
"Rhetological" is the coinage of Information is Beautiful's *Rhetological
Fallacies* poster. The series borrows that poster's idea of a catalogue — one icon
per fallacy, with colour marking the category — and draws it as a Swiss/
mid-century print.

**This style is not prompted. It is rendered from a template.** Every hero in the
series has the same layout, and only the icon, the disc colour, the name and the
number change. That consistency is the point of a series, and an image
generator can't hold it: text drifts, icons get redrawn, and the layout wanders.
So there is no Style block or Palette to paste. Run the script instead.

## Anatomy

```
 ┌──────────────────────────────────────────────────────────────┐
 │                                                              │
 │        ●●●●●●            ───────────                         │
 │     ●●  ICON  ●●  ◐      FALSE                     0  1      │
 │     ●●  on a  ●●         DILEMMA                (sage, huge) │
 │     ●● disc   ●●         RHETOLOGICAL FALLACIES · Nº 01      │
 │ ·····●●●●●●·········································· dots   │
 │                                                              │
 └──────────────────────────────────────────────────────────────┘
```

- **Disc**: r 250 at (560, 450), filled in the fallacy's category colour. A
  translucent ink disc sits offset behind it, like a print misregistration.
- **Icon**: the fallacy's pictogram in deep ink, 380px, centred on the disc.
- **Title**: the fallacy name in heavy caps, wrapped at about 11 characters,
  under a short ink rule. Three lines step the size down.
- **Kicker**: `RHETOLOGICAL FALLACIES · Nº NN`.
- **Numeral**: the series number, huge, in sage behind the title. It switches to
  faint ink when the disc is sage.
- **Texture**: a band of halftone dots and an overall paper grain.

Everything sits inside the card-crop band (y 168–732), so the blog index shows
the disc, the name and the number.

## Palette

Warm off-white paper `#F2EADB`, deep ink `#1E3B3F`, and sage `#8EA597` for the
numeral. Disc colours come from the category in `series.json`:

| Category | Colour | Examples |
|---|---|---|
| `faulty-deduction` | burnt orange `#CF6A2E` | false dilemma, slippery slope, non sequitur |
| `on-the-attack` | mustard `#E0A63A` | ad hominem, tu quoque, poisoning the well |
| `manipulating-content` | sage `#8EA597` | straw man, cherry picking, moving the goalposts |
| `appeal` | dusty blue `#7F9DB3` | appeal to authority, bandwagon, appeal to emotion |

Assign a new fallacy to one of these four. Don't add a fifth colour unless a
category genuinely won't fit: four inks is what keeps the series looking printed.

## Icons

One SVG per fallacy in `series/rhetological/icons/<key>.svg`. Each icon is the
fallacy's core idea drawn as a single pictogram, the way the Information is
Beautiful poster gives every entry its own small diagram. The rules below keep
the set coherent:

- `viewBox="-50 -50 100 100"`, with the drawing inside about ±46.
- `stroke="currentColor"`, so the template sets the colour. No hard-coded colours.
- Main strokes 6–7 wide and secondary strokes 3–4, all with round caps and joins.
- Fill only for small solid accents, like the ball in slippery slope.
- Use one idea and three or four elements at most. It has to read at 60px.
- Use dashes or dots for something absent, implied or hypothetical: the
  hidden third option, the ghost positions of the rolling ball.
- People are drawn as a head circle and a shoulder arc, or a stick figure. No
  faces.
- Prefer the fallacy's own metaphor, such as a scarecrow for straw man or a slope
  for slippery slope, over an abstract symbol.

Check a new icon against the rest with the contact sheet:

```bash
.claude/skills/hero-image/scripts/series_hero.py --sheet
```

## Workflow for a new post in the series

1. Read the post and decide which fallacy it is mainly about. If it covers
   several, use the one in its title or central argument.
2. If that fallacy isn't in `series.json`, add it with its display name and
   category, then draw its icon following the rules above. Check it with
   `--sheet`.
3. Render and install the hero. The first run registers the post and gives it
   the next series number:

   ```bash
   .claude/skills/hero-image/scripts/series_hero.py <slug> --fallacy <key>
   ```

   After that, re-render with just `<slug>`, for example after changing an icon.
4. Look at the card check it prints.

Nothing to generate, no API key, no prompt file. The script writes
`astro/public/images/heroes/<slug>-hero.jpg`, sets `heroImage`, and updates
`series.json`.

## Works well for

Posts that name and take apart a single fallacy or rhetorical move.

## Avoid

Posts about rhetoric in general with no single fallacy at their centre. Use
`flat-editorial` for those, because a series hero with no fallacy in it reads as
an empty slot.

## Used by

- `2026-06-18-rhetological-fallacies-business` — Nº 01, false dilemma. "I wish
  you'd put as much energy into fixing it as arguing against it."
