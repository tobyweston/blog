# Hero prompt: Stop Arguing and Start Fixing
**Style:** flat-editorial
**Date:** 2026-06-18
**Inspired by:** Information is Beautiful / Rhetological Fallacies poster visual vocabulary

---

```text
Create a wide 16:9 hero illustration, exactly 1600 x 900 pixels, for a blog post
about a logical fallacy that shuts down workplace dissent. Output a single flat
image, no borders, no frame, no watermark, no signature.

STYLE
Flat editorial illustration in a mid-century printed style, as though screen
printed in a small number of inks. Bold simplified geometric shapes, strong
silhouettes, minimal interior detail, no outlines or only occasional rough ones.
Visible paper grain and light halftone or misregistration texture. Figures
stylised and faceless or near-faceless. Confident and graphic. Not
photorealistic, not a 3D render, not a cartoon with thick outlines, not flat
corporate vector art with gradient blobs.

INFORMATION IS BEAUTIFUL TAXONOMY INFLUENCE
Borrow the visual vocabulary of a rhetological fallacies classification poster:
small rectangular specimen-label cards attached to logical diagrams, clean
typographic labelling in a strict hierarchy, logical connectors and categorical
colour bands. Everything is flattened and simplified into the screen-print style
— no gradients, no shadows, no digital polish. The taxonomy aesthetic provides
the structure; the mid-century ink feel provides the warmth.

SUBJECT
A large speech bubble, occupying the left and central portion of the composition,
rendered in deep dark-teal ink. Attached to the bubble — like a museum specimen
tag, tied on a short cord — a small rectangular label card in burnt orange with
the words FALSE DILEMMA printed in bold uppercase. To the right of the bubble,
visually detached and independent, a simplified wrench or spanner silhouette in
the mid-tone ink. These two objects — the speech bubble and the wrench — are
clearly separate and unconnected, not drawn from the same source, not competing.
They coexist in parallel. That separation is the point of the image.

SUPPORTING DETAIL
Behind the wrench, a minimal faceless silhouette of a person, stylised,
suggesting someone at work. Behind the speech bubble, faint radiating lines like
a speaker's projection. A subtle horizontal grid of faint lines crossing the
background — evoking the grid of a classification chart or index — but very low
contrast, almost just texture.

TEXT IN THE IMAGE
One string only, rendered large on the specimen tag and spelled exactly:
  - FALSE DILEMMA

Fallback if the generator cannot render legible lettering: omit all text. The
image must work without it — the speech bubble and the wrench tell the story on
their own. Do not add any other words, labels, or placeholder letters elsewhere.

COLOUR
Three inks printed on warm off-white paper: deep dark teal (the dominant ink,
used for the speech bubble, outlines, background grid lines), a warm mid-tone
dusty sage (used for the person silhouette and background texture), and burnt
orange or mustard (used only for the specimen label card, the highest-contrast
focal accent). Colours overlap and multiply where shapes cross. No photographic
colour range.

The specimen label in burnt orange is the highest-contrast focal point. The
speech bubble should be large enough to dominate the left two-thirds. The wrench
should be secondary in scale.

COMPOSITION FOR A WEB CARD
This image is centre-cropped hard to a wide strip for post cards, about 2.8:1,
and is also used as a social preview. Only the middle 60% of the image height
survives that crop. Keep the focal subject — the speech bubble and its orange
label — entirely inside that central band. The wrench should also sit inside the
central band. The top 20% and the bottom 20% may be cut away entirely, so put
nothing essential there. Keep text away from the left and right edges. The image
must still read at roughly 550 x 190 pixels: the speech bubble and the separate
wrench must be legible as distinct shapes. Balanced composition, not centred
symmetrically — the bubble dominates the left, the wrench anchors the right.
```

---

**Style reference to attach:** `astro/public/images/heroes/2020-02-01-engineering-culture-hero.jpg`
(for mid-century ink register and palette; do not reproduce the levers or labels from it)

**Post images to reference:** none (the post contains no images)

**Likely failure modes:**
- The "FALSE DILEMMA" text on the small label is the most likely thing to be
  mangled. If it comes back as gibberish or misshapen letters, regenerate once
  with the text-free fallback instruction. The image reads fine without it.
- The generator may add gradient fills or drop shadows — regenerate if so,
  restating "flat, no gradients, no shadows, screen-print only".
- If the wrench ends up touching or visually connecting to the speech bubble,
  restate "the wrench and the speech bubble must not be connected, touching, or
  drawn from the same visual source — they are independent objects with clear
  space between them."
