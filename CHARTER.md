# AFA social media charter

> Status: **v0.1 draft.** Built from the official *Charte graphique AFRICA First Assist*
> (PDF, 36 pages) and the logos in the Figma file *AFA Social media repo*.
> The brand PDF covers print (stationery, posters, goodies). This charter turns
> those rules into rules for social media posts. Open questions are listed at the end.

Sources:
- `assets/brand/CHARTE_GRAPHIQUE_AFA.pdf`: the official brand book (French)
- Figma: *AFA Social media repo*, page **Logos**
- `assets/logos/`: logo files exported from Figma

---

## 1. Logo

**The logo cannot be changed.** The brand book says: "L'ensemble (logotype) est immuable
et ne doit pas être interprété ou modifié." Never redraw, recolour, stretch, rotate,
outline or add effects to it.

It has two parts:
- **The symbol:** a double "A" shaped like Africa, inside a half circle that stands for assistance and global coverage.
- **The wordmark:** "AFRICA" in bold (expertise) and "First Assist" in rounded lower case (closeness to clients).

| File | Use |
|---|---|
| `assets/logos/afa-logo-horizontal.png` | Wordmark left, symbol right. From Figma. |
| Stacked logo (wordmark over the symbol) | The main version in the brand book. **We still need the file.** |

**Clear space:** keep at least **2A** of empty space around the logo, where A is the
height of the letters "AFRICA".

**Minimum size:** 20 mm wide in print. On social media, keep the logo **at least 160 px wide on a
1080 px post** and 120 px on a story.

**Background rules (from the brand book, p. 9 and 10):**
- ✅ White, light grey, light tints and light photos: use the logo as it is, with "AFRICA" in navy.
- ✅ Dark backgrounds: put the logo on a **white rounded tile**, as on the brand book's posters (p. 23). That's the default for social media.
- ⚠️ A white "AFRICA" on a dark background is allowed only "avec parcimonie", in special cases.
- ❌ Never on strong colours like green, purple or bright saturated blue, or on busy dark photos. The logo becomes hard to recognise.
- ❌ Never low resolution (72 dpi), upscaled, or taken from a scan or screenshot of a print.

## 2. Colours

Colours measured from the brand book. Use these hex values and nothing else.

| Role | Name | Pantone | Hex |
|---|---|---|---|
| Text, "AFRICA" | **AFA Navy** | 533 C | `#1E3551` |
| Main brand blue, graphic shapes | **AFA Blue** | 660 C | `#0075BC` |
| Dark blue, backgrounds | **AFA Deep Blue** | (brand book cover) | `#005E94` |
| "First Assist", light accents | **AFA Sky** | 2915 C | `#69ACDF` |
| Secondary | **AFA Slate Blue** | 653 C | `#4E6797` |
| Secondary, use rarely | **AFA Indigo** | 7687 C | `#283583` |
| Light background | **AFA Light Grey** | — | `#E3E3E3` |
| Background | White | — | `#FFFFFF` |

**Rules:**
- Blue is the brand. Most posts use White or AFA Light Grey with AFA Navy text and one blue accent, or an AFA Blue or Deep Blue background with white text.
- Don't add other colours (green, purple, orange…). The brand book shows a red bench in the poster campaign, but that colour belongs to the photo, not to the brand.
- Text must pass **WCAG AA contrast** (4.5:1 for small text). AFA Sky on white is too light for body text, so use it only for large text or shapes.

## 3. Typography

The brand typeface is **Gotham**, in every weight.

| Role | Weight | Size on a 1080 px post |
|---|---|---|
| Headline | Gotham **Black** or **Bold**, often in CAPITALS | 72 to 120 px |
| Subtitle | Gotham **Medium** | 36 to 48 px |
| Body text | Gotham **Book** | 28 to 32 px, never under 24 px |
| Small print, legal, URL | Gotham Book or Light | 20 to 24 px |

- Gotham is a paid font. If a tool doesn't have it (Canva, a phone app), use **Montserrat** as the backup, and write that down in the post's notes.
- One family per post. Use 2 or 3 weights at most.
- Headlines should be short: **6 words or fewer** is best, and never more than 3 lines.

## 4. Post formats

| Format | Size (px) | Use |
|---|---|---|
| Square | 1080 × 1080 | Instagram and Facebook feed, LinkedIn |
| Portrait | 1080 × 1350 | Instagram feed (preferred) |
| Story / Reel cover | 1080 × 1920 | Instagram and Facebook stories |
| Landscape | 1200 × 627 | LinkedIn and Facebook link posts |

**Safe margin:** the brand book's **2A margin** on all sides. On a 1080 px post that's
**64 px**. On stories, keep the top 250 px and the bottom 250 px free of text, because the app interface covers them.

## 5. Layout (from the brand book's posters and ads, p. 22 to 26)

All of the brand book's campaign pieces follow the same layout:

1. **Visual first:** one strong photo of real African people, bright and confident, *or* a solid AFA blue background.
2. **Headline over the visual:** big, white, Gotham Black, mixing lower case and CAPITALS for emphasis
   (e.g. "Everyday heroes have **ATTITUDE**").
3. **Logo bottom right** on a white rounded tile, inside the 2A margin.
4. **Signature to the left of the logo:** one or two short lines, right aligned, separated from the logo by a thin vertical line.
5. **Angled shapes** (diagonal planes in AFA Blue and Deep Blue, as on the brand book's covers and section pages) can frame text-only posts. This is the brand's graphic motif.

## 6. Photos and graphics

- Real people, African settings, natural light, confident and positive. "Everyday heroes".
- Photos must be sharp and high resolution. No heavy filters.
- Photos must be light enough that the logo stays readable (see section 1). If a photo is dark or busy, use the white logo tile.
- Icons: simple line icons in AFA Navy or white. **To be confirmed** once we have examples.

## 7. Tone of voice

- Languages: **French** first, English where needed. **To be confirmed.**
- Voice: reassuring, close to people, expert. Talk to the reader ("vous"). Short sentences.
- Every post has **one message** and, where it fits, **one call to action**.
- Contact block (from the brand book): www.africafirstassist.ma · +212 (0) 322 47 59 42.

## 8. Do and don't

**Do**
- Start every post from a template in `templates/`.
- Use only the colours and fonts above.
- Leave space. One idea per post.

**Don't**
- Don't stretch, recolour, crop or rebuild the logo.
- Don't put the logo straight onto green, purple, bright blue or busy dark photos.
- Don't add new colours, fonts or effects (shadows, glows, gradients on text).
- Don't use low-resolution logos or screenshots.

## 9. Review checklist (the critic agent runs this on every post)

- [ ] Uses a template from `templates/`, or adds a new one
- [ ] Logo: approved file, not changed, at least 2A of clear space, at least 160 px wide, correct background treatment
- [ ] Colours: only from the palette in section 2
- [ ] Typography: Gotham (or Montserrat as noted), 3 weights or fewer, body text at least 24 px
- [ ] Contrast passes WCAG AA
- [ ] Safe margins respected (64 px; story top and bottom zones kept free)
- [ ] One message, headline of 6 words or fewer, spelling checked
- [ ] Exported at the right size for each platform

---

## Open questions

1. ~~**IRIS**~~ **Answered:** Iris is AFA's platform that insurance agents use to sign up their clients. Iris is the product and Africa First Assist is the company behind it ("Iris by Africa First Assist"). Iris posts speak to two audiences: end clients (the general public) and insurance agents. *Still to define:* how the two logos sit together on a post, and whether Iris has its own colours (its symbol is a bright blue burst).
2. **Logo version:** the brand book's main logo is the **stacked** version, with the symbol overlapping "AFRICA". The Figma logo is a **horizontal** version, with the wordmark beside the symbol. Is the horizontal one approved for social media? Could you add the stacked logo, and a white or reversed version, to Figma, ideally as SVG or as a high-resolution PNG?
3. **Signature line:** the brand book's posters use "Saham Assistance expertise and knowledge to help you keep being everyday heroes". Is that still current, or is there a new tagline?
4. **Languages and platforms:** which networks (LinkedIn, Instagram, Facebook…) and which languages?
5. **Gotham licence:** does the team have Gotham installed for social design, or should we use Montserrat?
