# art bible v2 (2026-10-10; v1 in archive/)

the look in rules we can check with numbers. every rule comes from measuring Santioni's frames (`research/r2/D5-art-craft.md`, rules A1-A12) or from the decoded shaders (`research/decode-01-character-shader.md`). use it for shaders, hand drawing, and image-gen prompts alike. numbers are for a 1454 px wide viewport; scale pixel values by `width / 1454`.

## 1. the marks

| # | rule | numbers |
|---|---|---|
| 1 | paper is cool neutral, ink is soft black. no #FFFFFF paper, no #000000 ink on screen | paper #F3F3F3 (white in the material + 10% blue-noise grain in the final pass); ink #111111-#1A1A1B; lifted charcoal sky #252525 |
| 2 | darkness comes from solid shapes, not line density | 85-91% of all black is solid mass; hatch + contour cover only 2-5% of a story frame |
| 3 | one hatch direction per surface. never crosshatch | 0 crossing families measured |
| 4 | fixed spacing, width carries the tone | fine: 2 px lines every 4-4.5 px (figures, stone). broad: 2-3 px every 7.5-8.5 px (backdrops, sleeves) |
| 5 | lines swell and fuse into the shadow, make a comb of tapered teeth at the light/shadow edge, break into dashes and dots in the light | seen on robe, sleeve, pillars |
| 6 | line hierarchy | figure contour ~5 px (2.5x hatch); panel frame 2-5 px, weight wobbling along the stroke; caption / inset borders 3-4 px; ground strokes 2 px |
| 7 | a flat skin colour may sit under the lines, never a gradient | tan #B09C76 in material (reads #9C8761 on screen), warm grey #837872. gradients only in effects (glow, fog) |
| 8 | everything that is "drawn" boils | re-drawn 8 times a second (lines, frame edge), never smooth wobble |

## 2. colour, per beat

every beat picks ONE regime:

| regime | what | numbers | use for |
|---|---|---|---|
| a. ink only | black + paper, at most one low-chroma skin | colour 0-8%, chroma < ~70 | openings, calm establishing beats |
| b. accent | black + paper + one saturated accent on ONE named object | accent 3-6% of frame | the reveal: saturation arrives, not area |
| c. colour ground | one hue fills the field behind the ink figure, plus at most one accent | ground 50-90%, accent 3-6% | the beat after the reveal, product pages |

black share by beat: calm 25-33%, dramatic 44-52%, night plate 88-100%. title plate: about 67% of the frame on the live site (research/m1/MOTION.md; the 88-100 figure came from full-ink title crops, not frames), measure it inside the panel when the page has paper margins (ours: 66.5% in-panel).

### 2.1 the colour arc across a story (measured on the live site, research/m1/MOTION.md 4)

1. a hero object may carry the ground hue BEFORE the hue becomes a ground (red portal disc ~18% of frame, then red grounds 40-95%). the 10-25% "gap" from D5 holds for grounds and accents, not for one hero object.
2. the accent travels in three steps: on the product (~2%), on the character at the key moment (~5%), then it grows after it (~14%).
3. exactly one night plate (ink ~89%) separates act one (paper + skin tone) from act two (colour grounds).
4. silhouette rule (from building slice 1): a figure with a solid shadow side must stand against paper or fog, never against an ink sky; raise the fog behind the figure.
the reveal rule: before the key moment, only low-chroma colour. the first saturated hue arrives small (about 4%). the area jump comes one beat later as a ground.
product colour-coding (one hue per product) may break the one-hue rule.

## 3. palette slots (reskin per brand, keep the roles)

| role | Santioni value (screen) | rule for a new brand |
|---|---|---|
| paper | #F3F3F3 | neutral, L* about 95 |
| ink | #111111-#1A1A1B | soft black |
| skin (pre-reveal) | tan #9C8761 | low chroma (C < 70), warm or neutral |
| accent | blue #55ACDD (shade #123952) | the one saturated hue of the story's key object |
| ground | red #AB1D18 (scenes), #B8211E (product) | brand primary, deep and saturated |
| dark ground | maroon #4C1C1C | ground darkened, chroma ~45-55 |

## 4. acceptance gate (run `lab/tools/measure.py`, v2 2026-10-11)

v1 of the gate had three holes, each reproduced with synthetic images before fixing (logs/LOG.md 2026-10-11): a
figure 20% crosshatched passed (crossing 18.8), a hatch mostly 4x too coarse read 3.5/4/4.5 px, a small mushy
figure read 2.3% grey on the frame. v2 thresholds are calibrated on the reference frames (research/r2/D5-frames,
research/m1/frames/run5) and synthetic bad cases:

| check | where | pass | calibration |
|---|---|---|---|
| grey areas (`grey_of_marks`: grey pixels with >= 6 grey neighbours, as a share of all marks) | every beat frame and figure render | <= 6% | our renders 0.0-0.3; mushy synthetic 14.8; reference video captures 0.1-11 (compression) |
| crosshatch (`crossing_largest_region`: largest connected region of crossing patches) | every beat frame | <= 12 patches | crosshatched synthetic 57; reference max 11; ours <= 3 |
| hatch width / spacing (profile, 81 samples) | FIGURE-ONLY renders (`--scene hatch`), not story frames: environment marks (ground strokes, gouges, architecture) are coarse on purpose | inside rule 4, scaled to the image width; `coarse_share` (patches with spacing > 8 px) <= 25% | ours: width 1/2/3, spacing 3.5/4/5, coarse 15.5; coarse synthetic 65.7 |
| black / colour shares, solid share | every beat frame | inside the beat's regime band (section 2) | |

`--allow '#b09c76'` (or the brand's skin/mid hex) keeps an allowed flat tone out of the grey count (rule 7).

## 5. image-gen prompt pattern (Codex image_gen = gpt-image-2)

```
[subject and action], comic panel, black ink on flat neutral light grey paper (#F3F3F3),
large solid black shadow shapes carry the darkness, one direction of parallel hatch lines
per surface following the form, lines thicken and merge into the solid black in shadow and
break into short dashes in the light, no crosshatching, no grey wash, no gradients,
no halftone dots, contour lines about twice as thick as the hatch lines.
Palette: ink black, paper, and [regime line].
```

regime lines: (a) "one flat low-chroma tan (#9C8761) on [the coat] only"; (b) "one controlled accent of [blue #55ACDD] on [the lantern glass] only, nothing else coloured"; (c) "flat [red #AB1D18] background field filling the frame behind the figure, figure in black ink and paper".
words that hurt: "riso" (brings halftone dots), "engraving portrait" prompts that add "fine cross-hatching", "warm paper".
after generation: threshold to the inks in rule 1, redraw lines that collapsed below 2 px.
