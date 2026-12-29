# Photo sources and licences

Free-stock slots were approved by Michael (War Room) on 2026-08-04:
Pexels/Unsplash only, licences checked. Peter's own slots — portrait,
before, after, project-1..4 — stay on illustrations until his real
photos land. Replace any of these the moment a real HARDT photo exists.

The two files below are from Pexels, under the Pexels licence
(https://www.pexels.com/license/ — free for commercial use, no
attribution required, checked August 2026).

| Slot | Pexels photo | Why it was picked |
|---|---|---|
| hero.jpg | pexels.com/photo/10316674 | Slightly tired white stucco bungalow at golden hour, dry SoCal hills. Reads exactly like the houses HARDT buys — no magazine gloss. |
| county-kern.jpg | pexels.com/photo/31353860 | 1950s board-and-batten ranch, vintage wagon, CA plates. Bakersfield's older core to the letter. |

Cliché check (per PHOTO-BRIEF.md): no handshakes, no sold signs, no
couples with keys, no hard hats with clipboards, no cash imagery. Passed.


---

## December 2026 — the Northern California counties

The three Southern California county photos (San Diego, Riverside, San
Bernardino) were **removed** with the pivot, source files included, so a
future run of `process_photos.py` cannot quietly regenerate retired assets.

### Sacramento — landed

| Slot | Source | Licence | Why |
|---|---|---|---|
| county-sacramento.jpg | [Cul-de-Sac.jpg](https://commons.wikimedia.org/wiki/File:Cul-de-Sac.jpg), Wikimedia Commons, by "Indolences" | **Public domain** — no attribution required, checked December 2026 | Described at source as a cul-de-sac in Sacramento, and it looks it: redwood, birch and deciduous canopy, ordinary two-storey and single-storey houses, cars in the driveways, evening light. No palms, no mountains, no gloss. |

Cropped from the 1600×1067 original to 960×720 (4:3) to remove a gravel
verge across the foreground. The crop box, against the original, is
`(250, 60, 1210, 780)`.

At 960px the source is below the slot's 1000px base, so `process_photos.py`
correctly emitted **no @2x file** rather than upscaling. `pic()` handles that
and serves a 1x-only srcset. The card renders at roughly 500 CSS px, so this
is not visible in practice — but it is the reason to replace this image first
if a better Sacramento photo turns up.

### San Joaquin and Fresno — still illustrations, deliberately

Searched Pexels, Unsplash, Wikimedia Commons and Openverse in December 2026.
Free stock does not contain credible residential street photography for these
two counties. What exists is one of three things, and all three are worse than
the illustration:

- **Southern California with palms** — Los Angeles, Laguna Beach, Santa
  Barbara. The brand just left Southern California; a palm-lined street on a
  Stockton page undoes that.
- **Midwest and East Coast** — brick, vinyl siding, red shutters, lush humid
  lawns, almost all of it Akron, Ohio. Valley houses are stucco or wood siding
  and the climate is dry. A local spots this instantly.
- **Landmarks and mansions** — Tower Bridge, the Capitol, named historic
  houses. One Sacramento Victorian on Commons was otherwise excellent and was
  rejected because **the house number is legible above the door**, which
  breaks the no-addresses rule.

The rule applied: **use a photo only where it genuinely reads as that county.**
An honestly-drawn illustration beats a photograph of the wrong state. Both
slots stay on the generated SVG until there is something real.

The most likely route to fixing this is not stock at all — it is Peter
photographing a street in Stockton and one in Fresno on his phone on a
walkthrough trip. Per PHOTO-BRIEF.md, a recent phone photo in good light beats
mediocre stock, and it is real, which is the whole point. What is needed: a
4:3 landscape frame of an ordinary residential street, no address or house
number legible, shot in the afternoon rather than at midday.

**The hero is still Southern California.** `hero.jpg` is the Pexels bungalow
with dry SoCal hills behind it, chosen in August 2026 for a Southern
California brand. It is the most prominent photograph on the site and it is
now geographically wrong. Replacing it matters more than either county slot.
