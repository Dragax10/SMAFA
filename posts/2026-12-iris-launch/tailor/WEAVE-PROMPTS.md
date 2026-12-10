# IRIS carousel: one continuous tape measure (Figma Weave)

**Goal:** one tape measure runs through all 6 slides. On each slide it forms a different shape, and it leaves each slide at the same height it enters the next one.

**Final strip:** 6480 × 1350 px, which is 6 slides of 1080 × 1350 side by side. The background is plain white so it can be removed. Each slide is then cut as a 1080-wide crop.

## The tape's path: entry and exit heights per slide

Heights are a percentage of the slide height, measured from the top.

| Slide | Text zone (keep the tape out) | Tape shape | Enters at | Exits at |
|---|---|---|---|---|
| 1 Cover | bottom-left 35% | big "?" in the upper 60%, chrome case as the dot, loose tape running right | — | 55% |
| 2 Plus modulable | top 45% | climbs in **three rising steps** (flat terraces) | 55% | 50% |
| 3 Plus simple | top 45% | **one long, smooth, calm wave** | 50% | 70% |
| 4 Plus agile | top 45% | a **rising performance curve**, low on the left and higher on the right | 70% | 50% |
| 5 Plus évolutif | top 45% | an **open spiral that grows** outward | 50% | 65% |
| 6 Closing | top 40% | a **loop / ring** in the lower centre, empty inside for the logos, ending on the chrome metal tip | 65% | — |

## Style lock (paste into every prompt)

> Premium 3D product render. One continuous wide ribbon of glossy translucent blue tailor's tape measure, slightly thick like candy-coloured acrylic, with tiny precise white measurement tick marks along both edges and no numbers. Colours blend along the ribbon: deep blue #005E94, bright blue #0075BC, sky blue #69ACDF. Polished silver chrome details. Soft studio lighting from the top left, glossy highlights, gentle subsurface glow, high-end editorial 3D illustration like modern consulting-firm carousels. The ribbon always has the same width. Isolated on a perfectly flat pure white seamless background, no floor, no cast shadow, no reflection, no text, no logo.

## Prompts

Generate the strip in **3 segments of 2 slides each** (2160 × 1350 each). Each new segment extends the previous image to the right, so the tape continues without a break.

**Segment A: slides 1–2 (generate)**
> [Style lock] Wide 16:10 frame made of two equal halves. LEFT HALF: a single huge, perfectly legible question mark drawn by the ribbon, filling the upper 60% of the left half and centred in it; below the stem, the round polished chrome tape-measure case forms the dot of the question mark. The bottom 35% of the left half is empty except for the ribbon. From the case, the ribbon continues to the right and crosses into the RIGHT HALF at 55% of the image height. RIGHT HALF: the ribbon dips down, then climbs in three clear rising steps (three flat terraces, each one higher than the last), like levels being raised, all in the lower 55% of the frame. It leaves the right edge of the image at 50% of the height. The top 45% of the right half is empty white.

**Segment B: slides 3–4 (extend Segment A to the right by 2160 px)**
> [Style lock] Continue the same ribbon from the left edge at 50% height, same width, same colours and the same tick marks. FIRST HALF: the ribbon flows in one long, smooth, calm wave through the lower half of the frame and reaches 70% height at the middle of the image. SECOND HALF: the ribbon rises as a confident upward performance curve, from low on the left to higher on the right, and leaves the right edge at 50% height. Keep the top 45% of both halves empty white.

**Segment C: slides 5–6 (extend Segment B to the right by 2160 px)**
> [Style lock] Continue the same ribbon from the left edge at 50% height, same width, same colours and the same tick marks. FIRST HALF: the ribbon opens into a growing spiral that widens outward, in the lower 55% of the frame, and reaches 65% height at the middle of the image. SECOND HALF: the ribbon wraps into one clean, elegant open loop (a ring) in the lower centre, with an empty white space inside the ring (logos will go there). It ends with its small polished chrome metal end tip. Keep the top 40% of the second half empty white.

## Weave workflow

Node names can differ slightly in your Weave version; the order is what matters.

1. **Import** `01-cover-v2-question-mark-raw.png` as a **reference image**, so the tape keeps the same look as the cover we approved.
2. **Segment A:** use an image model that accepts a reference image (for example Nano Banana / Gemini Image, Flux Kontext, or GPT Image). Inputs: Segment A prompt + reference. Size 2160 × 1350, or the closest 16:10. Generate a few variations and keep the best one.
3. **Segment B:** add an **Outpaint / Expand** node on Segment A's output and extend it **right by 2160 px**, using the Segment B prompt. This is what keeps the tape continuous.
4. **Segment C:** extend that result **right by another 2160 px**, using the Segment C prompt.
5. **Upscale** the full strip so it's at least 6480 px wide (2× or 4× upscaler node).
6. **Remove background**, so you get a transparent PNG.
7. Export the PNG and drop it into the Figma file (page "social media posts"), or send it to me and I'll place it.

## What I'll do in Figma once the strip is in

- Build 6 frames of 1080 × 1350 side by side with the shared gradient, and place the strip across them so each frame crops its slide.
- Lay out the text in the zones listed above (copy from `../content.md`).
- Fix any seam or tick-mark detail at the slide borders, and add the IRIS + AFA logos inside the final loop.
