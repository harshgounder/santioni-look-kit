# D5 art craft: measured Santioni frames + style references (2026-10-09)

Scope: job 1 measures the real Santioni frames so the art bible rests on numbers. Job 2 fills the deep report's gaps (sref codes, LoRAs, gpt-image prompt patterns, colour hold and riso practice). Baseline read in full: `deep/D5-art-craft-deep.md`, `../decode-01-character-shader.md`; r1 and r2 grepped before listing anything.

## 1. Measurement method (re-runnable)

Scripts (kept in the session scratchpad; copy them if you need them later):
- `measure.py`: `python3 -I measure.py OUTDIR clip.mp4 ...` (numpy 2.5.3, PIL 12.3.0, ffmpeg).
- `inks.py`: `python3 -I inks.py OUTDIR` (median RGB of each tone class).
- `hatch.py`: `python3 -I hatch.py FRAME.png x0 y0 x1 y1 OUT.png [dark|light]`.

Steps:
1. Frames: `ffmpeg -v error -i CLIP -vf fps=4 OUTDIR/f_NN/%04d.png` (4 fps, not 1 fps, because the Awwwards clips are only 4 to 10.5 s long; 1 fps would give 4 to 10 frames).
2. Crop (Awwwards clips, 1600x1200): the site sits inside a rough black frame drawn by Awwwards on a white page with barcode marks. Profiles across x=800 and y=600 put the frame at y 155 to 160 and 1038 to 1048, x 43 to 55 and 1549 to 1556. Crop kept: x 64 to 1518, y 176 to 1026 (1454 x 850 px). The right strip x 1518 to 1536 is dropped because it holds the red scroll bar.
3. UI masks inside the crop (pixels excluded from every count): logo x 64 to 240, y 176 to 258; header pill x 1195 to 1518, y 180 to 245; sound icon x 1470 to 1518, y 955 to 1026. Caption boxes and "HOLD" cursor circles are NOT masked: captions are drawn as comic caption boxes and belong to the panel art.
4. LBB making-of clips are full-bleed, so no crop. 182393 (WalkCycle) is Blender UI and is excluded. 178357 is a 80 s montage of everything, reported for colour only.
5. Per pixel: luma `L = 0.2126R + 0.7152G + 0.0722B` on 8-bit sRGB values; chroma `C = max(R,G,B) - min(R,G,B)`.
   - spot colour: `C >= 40`
   - near-black: `C < 40` and `L < 70`
   - near-white: `C < 40` and `L > 200`
   - mid-grey: `C < 40` and `70 <= L <= 200` (this class also catches anti-aliased hatch edges)
   - ink-equivalent coverage: mean of `clip((243 - L) / (243 - 20), 0, 1)` over achromatic pixels, as % of the crop (243 and 20 are the measured paper and ink lumas). It counts grey hatch edges as partial ink.
   - sensitivity: spot share also computed at `C >= 30` and `C >= 60`; the hue clusters do not change. Where the C>=60 figure differs a lot, the note says so (dark maroon and tan grounds sit near C 45 to 55).
6. Spot hue clusters: spot pixels binned by HSV hue in 15 degree bins, split into dark (max channel < 0.45) and bright tiers, adjacent occupied bins (over 1% of spot pixels) merged; hex = per-channel median RGB of the cluster.
7. Hatch: structure tensor on the crop gives the line direction; 1D luma profiles are sampled perpendicular to the lines every 2 px along them; Otsu threshold; widths = run lengths of the line class; spacing = centre-to-centre distance of consecutive runs; median and interquartile range reported. Crops saved as PNG plus a 3x nearest-neighbour enlargement.

Caveats: the clips are H.264 captures (chroma subsampling blurs colour edges by about 1 px and shifts hex values by a few units). Awwwards captures are 1600x1200 with the site at about 1480 x 860 CSS-ish pixels, so line widths below are in capture pixels, about 1:1 with a 1480 px wide desktop viewport.

### Measured inks (median RGB of each class, all frames, `inks.py`)

| clip | near-black | paper | mid-grey |
|---|---|---|---|
| 01 walk | #252525 | #F3F3F3 | #837F75 |
| 02 hand | #16100F | #F4F4F4 | #837872 (warm grey skin) |
| 03 flavour pick | #121212 | #F3F3F3 | #878787 |
| 04 pour | #111111 | #F3F3F3 | #878587 |
| 05 vortex | #111111 | #F3F3F3 | #878889 |
| 06 pillars | #171313 | #F3F3F3 | #929191 |
| 07 poster | #010101 | #F3F3F3 | #909090 |
| 09 title | #1A1A1B | #F3F3F3 | #838284 |
| 182395 prototypes (LBB) | #1E1814 | #FDFDFD | #968E7D |

Finding: the paper is a cool neutral #F3F3F3 in every live-site clip, not warm cream, and the ink is a soft black #111111 to #252525, never #000000 (the 01 sky is a lifted charcoal #252525; the 09 title ground is #1A1A1B). Only the LBB prototype clip uses near-white #FDFDFD on a tan ground, so warm paper belongs to an earlier prototype, not the shipped site. verified (own measurement).

## Table A: per-clip measurements (4 fps, % of measured area, mean and min-max)

Spot hex: share of spot pixels in brackets. "ink-eq" = ink-equivalent coverage (method step 5).

| clip | frames | black % | white % | grey % | spot % | spot hex (share of spot) | notes |
|---|---|---|---|---|---|---|---|
| 01 story intro walk | 28 | 28.8 (24.8-32.6) | 60.8 (57.4-65.2) | 3.6 (3.2-4.0) | 6.8 (5.7-7.7) | #9C8761 tan (94%), #5E4A28 shaded tan (6%) | pre-reveal. ink-eq 28.9. The one hue is the robe and the two inset close-ups. At C>=60 spot drops to 3.1%: the tan is a low-chroma colour |
| 02 hand | 34 | 10.0 (8.4-11.6) | 1.7 (1.4-2.0) | 10.7 (4.5-24.1) | 77.6 (62.7-84.5) | #4C1C1C maroon ground (96%), #AE1A1B red splash (4%) | the ground is a dark desaturated maroon (C about 48; spot at C>=60 is only 3.5%). Hand is a flat warm grey #837872, not hatched paper. Close to the Awwwards palette tag #592223 |
| 03 flavour pick | 19 | 47.8 (47.0-48.6) | 28.4 (26.9-31.5) | 12.9 (11.0-14.1) | 11.0 (9.5-11.8) | #AD1F19 red (35%), #63B3E6 blue (19%), #ECDC70 yellow (19%), #86E39D green (19%) | the only scene with 4 hues at once: one per flavour bottle plus a red band at the top. Grey 12.9% is the dense vertical-line backdrop (edges) |
| 04 pour | 29 | 17.3 (16.8-17.8) | 8.4 (6.7-10.9) | 1.9 (1.4-2.4) | 72.5 (69.2-75.0) | #AB1D18 red ground (93%), #55AFDE blue liquid (6%, about 4.5% of frame) | red is the ground, blue is the accent. Black is two vertical side bars plus hand and shaker |
| 05 vortex (after drink) | 42 | 47.3 (44.3-52.0) | 43.5 (39.5-45.6) | 5.0 (3.8-6.0) | 4.3 (3.3-5.2) | #55ACDD blue (87%), #123952 shaded blue (13%) | the reveal beat: almost exactly half black, half paper, and blue covers only 4.3% (robe, scarf, droplets) |
| 06 pillar crumble | 22 | 6.0 (5.3-6.6) | 35.0 (33.8-36.2) | 4.8 (3.9-5.7) | 54.2 (52.7-55.6) | #AB1D18 red sky (95%), #561412 dark red (4%) | red "deep red sky" fills half the frame; pillars are white with fine black hatching; inset has a blue shirt |
| 07 poster | 16 | 5.9 (5.9-6.0) | 34.0 (33.8-34.1) | 2.0 (1.9-2.1) | 58.1 (57.9-58.4) | #B8211E red (97%), #3790EE blue glass (3%) | UI-like poster page: white sheet on red, black type |
| 08 product carousel | 38 | 0.8 (0.6-1.1) | 5.6 (0.1-9.5) | 1.5 (0.7-2.0) | 92.1 (87.7-98.5) | #B8211E red (94%), #76C996 green (2%), #D8D56E yellow (1%) | product pages are a red field with cream type and a 3D bottle; almost no ink |
| 09 opening title | 31 | 92.1 (87.9-100) | 7.2 (0.0-11.2) | 0.7 (0.0-1.0) | 0.0 | none | charcoal #1A1A1B ground with faint wave texture, white title and a white cloud rising from the bottom. Zero colour |
| LBB 182392 DDD part two (pour test) | 57 | 4.2 (3.9-4.8) | 2.7 (1.4-3.1) | 0.7 (0.5-0.8) | 92.5 (91.8-94.2) | #B61F19 red (93%), #64B6E5 blue (4%) | dev clip: shaker on red, a magenta placeholder pour (below the 1% cluster cut) |
| LBB 182394 About section | 40 | 3.1 (0.1-6.8) | 11.9 (0.5-28.2) | 1.1 (0.1-1.7) | 84.0 (67.6-97.8) | #B8211E red (97%), #66C589 green (1%) | about pages: red field, black display type |
| LBB 182395 Prototypes | 48 | 22.9 (5.3-48.4) | 36.1 (11.5-56.1) | 8.4 (2.8-18.8) | 32.6 (0.7-79.6) | #AB9B76 tan (99%) | early prototypes: tan ground, cream shapes, engraved hand; stairs scene is black/white/tan. Tan matches the shader colour #B09C76 from decode-01 within 6 units. Spot at C>=60 is 0%: the tan is low chroma |
| LBB 182446 DDD part one (hand fluid) | 69 | 85.1 (75.8-95.4) | 0.0 | 11.7 (3.8-21.8) | 3.2 (0.0-6.9) | #E8EB00 yellow (50%), #373600 dark yellow glow (48%) | fluid-sim test: grey hand on black, acid yellow trail with soft glow (the only soft gradient seen) |
| LBB 178357 montage | 319 | 34.1 (0-100) | 55.3 (0-99.9) | 3.0 (0-19.6) | 7.6 (0-56.3) | #B8211E red (63%), #AC9C77 tan (18%), #4C1B1E maroon (10%), #5CB0E2 blue (4%), #84D19A green (3%), #99739F purple (1%) | full palette in one list. Purple is a prototype cloth test |
| LBB 182393 WalkCycle | n/a | | | | | | excluded: Blender viewport UI |

What table A says (all verified, own measurement):
- The site has three colour regimes, not one spot ladder: (1) ink-only (09 title: 0% colour; 01 walk: one low-chroma tan at 7%), (2) black-and-paper with a small accent (05 vortex: blue 4%), (3) full-field colour grounds (02 maroon 78%, 04 pour red 73%, 06 sky red 54%, 07/08 red 58 to 92%).
- Red is a ground, not an accent. Every red frame uses red as the background field; the accent on top of red is blue (04, 07) or the flavour colours (08).
- Blue #55ACDD to #64B6E5 is the drink colour and the only accent that appears on paper-and-black scenes.
- The red has two measured values: #AB1D18 inside the comic scenes (04, 06) and #B8211E on the poster and product pages (07, 08, About). The Awwwards tags #C82924 and #592223 are about 15 to 25 units brighter than what the capture shows; trust the CSS or shader source over either.

Saved crops: `research/r2/D5-frames/viewport-NN-FFFF.png` (one measured viewport crop per Awwwards clip, frame FFFF at 4 fps) and `h1` to `h6` hatch crops plus `-x3` enlargements.

### Solid mass versus line (`mass.py`, every 4th frame)

A near-black pixel counts as "solid mass" if it lies within 3 px of a pixel whose whole 7x7 box is near-black; the rest is "thin line".

| clip | solid share of all black | solid mass % of frame | thin black line % of frame |
|---|---|---|---|
| 01 walk | 87% | 25.0 | 3.5 |
| 02 hand | 53% | 5.3 | 4.6 |
| 03 flavour pick | 52% | 24.5 | 22.4 (the vertical-line backdrop) |
| 04 pour | 88% | 16.0 | 2.1 |
| 05 vortex | 91% | 43.7 | 4.1 |
| 06 pillars | 35% | 2.2 | 4.1 |
| 07 poster | 60% | 3.6 | 2.4 (type) |
| 09 title | 100% | 91.9 | 0.2 |

Finding: in the story scenes, line work (hatch plus contour) covers only 2 to 5% of the frame. The darkness is carried by big solid shapes (sky, vortex walls, side bars, robe shadow). The one exception is the flavour-pick backdrop (03), a full-field line texture. verified (own measurement).

## Table B: hatch and line measurements on close-ups

Capture pixels at 1600x1200 (site viewport about 1454 px wide in the capture). width and spacing: q25 / median / q75.

| crop file (in D5-frames/) | source | line spacing px | line width px | angle (deg from horizontal) | notes |
|---|---|---|---|---|---|
| h1-01-floor-shadow.png | 01 frame 0008, x615-685 y900-945 | 3.5 / 4.0 / 4.5 | 1 / 2 / 2 | 168 (about 12 deg off horizontal) | cast shadow under the feet is only parallel lines, no solid; lines taper at both ends; dark share of crop 19% |
| h2-01-robe-terminator-teeth.png | 01 frame 0008, x805-830 y740-850 | 4.0 / 5.0 / 5.5 | 1.8 / 2 / 3 | 18 | the light-to-shadow edge on the tan robe is a comb of tapered teeth: each hatch line runs out of the solid shadow and thins to a point. This is the shader terminator `aastep(0.10, light + lines*0.3 - ao)` from decode-01, seen on screen |
| h3-06-pillar-lines.png | 06 frame 0010, x875-915 y480-640 | 4.0 / 4.5 / 6.0 | 1 / 2 / 2 | 111 (follows the tilted pillar axis) | white stone: lines break into short dashes and dots in the lit part (stipple), stay continuous near the shadow side |
| h4-01-inset-face.png | 01 frame 0008, x1230-1320 y750-850 | 3.5 / 4.0 / 6.0 | 2 / 2 / 3 (white lines), 1 / 2 / 2 (black lines) | 11, low coherence 0.36 | close-up inset: wavy lines that bend around cheek and hand (form-following), white and black lines about equal width, so the face reads as a 50% line field |
| h5-03-backdrop-lines.png | 03 frame 0010, x100-400 y600-800 (light mode) | 7.5 / 8.5 / 9.5 | 2 / 2 / 3 (white cuts) | 91 (vertical) | white-line-on-black field (79% black). Wobbly vertical white cuts that end in drips; reads as a woodcut plank |
| h6-02-sleeve-lines.png | 02 frame 0015, x1185-1320 y725-840 | 6.5 / 7.5 / 8.5 | 2 / 3 / 4.2 | 152 | sleeve on a flat warm-grey arm: wavy parallel lines swell and fuse into solid black toward the shadow, and break into dots in the light. Width carries the tone; spacing stays constant |

Contour and frame widths (single luma profiles, pixels darker than the mid-point 131 between paper 243 and ink 20):

| line | where | width px | ratio to 2 px interior hatch |
|---|---|---|---|
| figure contour (hood) | 01 frame 0008, row 470, x 682-687 | 5 | 2.5x |
| main panel frame line | 01 frame 0008, column 300 and column 1000 | 5 and 2 | 1x to 2.5x (weight wobbles along the stroke) |
| caption box border | 01 column 300 and 450; 06 column 300 | 3 to 4 | 1.5x to 2x |
| inset panel border | 06 column 250 | 4 | 2x |
| ground and horizon strokes | 01 column 480 | 2 | 1x |
| Awwwards outer frame (not site art) | all clips | 10 to 12 | for reference only |

Not seen in any measured crop: crosshatching (a second line family crossing the first). Every hatch field is one direction of parallel lines. Not checked frame by frame across all clips, so read this as "none in 6 crops and none visible in the 9 contact sheets".

The shader backs this up: decode-01 shows one line texture (`tLines`, wobbly vertical lines) feeding every threshold, so a second crossing family cannot appear from the base shader.

## Table C: deep report's proposed limits vs measured Santioni

| limit (deep report, section 7) | proposed | measured Santioni | verdict |
|---|---|---|---|
| tone vocabulary | 3 mark states (paper, solid black, directional hatch), no continuous grey | grey class 0.7 to 5% in most scenes (anti-aliased edges). Exceptions: flat warm-grey fill on the hand (#837872, 02 and LBB 182446), faint wave texture in the 09 title ground, a soft glow on the fluid test (182446) | holds for ink. Add a 4th state: a flat mid-grey or tan fill as a "skin" under the lines (the shader's middle band, #B09C76 in decode-01). No gradients except effects |
| bright panel black | 20 to 35% black, 65 to 80% paper | 01 walk: 28.8% black (24.8 to 32.6), 60.8% paper, 6.8% tan | holds |
| dramatic panel black | 40 to 55% black | 03: 47.8%; 05 vortex: 47.3% (44.3 to 52.0) | holds |
| (not proposed) title or night plate | none | 09 opening: 92.1% black, 0% colour | add: an opening or night plate can run 85 to 100% black |
| black + paper = 100% on an uncoloured panel | measure colour as a separate layer | in 6 of 9 clips colour is the ground (02, 04, 06, 07, 08 at 54 to 92%) | wrong for Santioni. Measure three ways: black / paper / colour ground |
| spot before the reveal | 0 to 5% | 09: 0%; 01: 6.8% (5.7 to 7.7) of a low-chroma tan (3.1% at C>=60) | near. Use 0 to 8%, and keep the pre-reveal colour low chroma (C under about 70, eg tan #9C8761 to #B09C76) |
| spot at the reveal | 10 to 25% | 05 vortex (the drink moment): 4.3% blue. Next beats flip to a red ground: 04 pour 72.5%, 06 sky 54.2% | wrong. Santioni does either a small saturated accent (3 to 6%) on black and paper, or a full-field colour ground (50 to 90%). Nothing sits in 10 to 25% except 03 (11%, four product hues) |
| one hue per scene | one spot hue on its own mask | holds in 01, 02 (maroon and red are one hue), 05, 06, 09. Broken in 04 and 07 (red ground plus blue accent) and in 03 and 08 (four flavour hues) | partly wrong. Rule: one ground hue plus at most one accent hue; product colour-coding is the exception |
| main contour vs interior | 2 to 3x | hood contour 5 px vs hatch 2 px = 2.5x | holds |
| frame stroke vs interior | 1.5 to 2.5x | panel frame 2 to 5 px (1x to 2.5x, wobbling along the stroke); caption border 3 to 4 px (1.5x to 2x) | holds, with a wobble the proposal does not mention |
| hatch gap to width | try 4:1, 2:1, 1:1 | fine hatch: 2 px lines at 4 to 4.5 px spacing (gap 2 to 2.5 px, about 1:1). Broad fields: 2 to 3 px at 7.5 to 8.5 px spacing (about 2:1 to 3:1) | partly wrong. Santioni keeps spacing fixed per surface and changes line width with tone (lines swell into solid shadow and break into dots in light), so local coverage runs from 0 to 100% inside one field. Use two spacings only: about 4 px (fine, figures and stone) and about 8 px (broad, backdrops and sleeves) at a 1454 px wide viewport |
| crosshatching | second family at 45 to 75 deg, under 10% of area | 0% in all measured crops and none visible in the contact sheets; shader has one line texture | wrong for Santioni. Default to 0 crosshatch |
| paper colour (deep report prompt: "warm uncoated paper") | warm | #F3F3F3 neutral in every live clip; ink #111111 to #252525 | wrong. Neutral cool paper and soft black |
| mass versus line (deep report section 2: "silhouette and connected shadow first") | qualitative | solid mass is 87 to 91% of all black in 01, 04, 05; thin lines 2 to 5% of frame | holds, and now has a number |

## Table D: style references and models (job 2)

Status column: "new" = not in deep report or r1/r2; "known" = listed before, only new facts added. "measured" = I downloaded the published example and ran the table A classifier on it (achromatic thresholds as in section 1).

| name | url | type | base model / version | licence | date | example seen? | verified | status and notes |
|---|---|---|---|---|---|---|---|---|
| Midjourney sref version rules | https://docs.midjourney.com/hc/en-us/articles/32180011136653-Style-Reference ; https://blakecrosley.com/blog/midjourney-sref-library-strategy | docs + blog | V7 docs: `--sv 6` default, codes only with `--sv 4`/`--sv 6`. V8 family: `--sv 7` baseline since March 2026; V8.2 default since 2026-07-23/24; V8 declares backward compatibility with V7 srefs | n/a | docs undated; blog 2026-08-04 | n/a | docs verified; V8 details from blog (unverified at docs.midjourney.com Version page) | new. Store every code with its `--sv` era and the reference image; image-URL srefs are not version-bound |
| `--sref 466232597` "Bold Linocut Aesthetic" | https://sref-midjourney.com/sref/466232597 | sref | page offers `--sv 4`, `--sv 6`, `--v 7` variants; original post by Drew Brucker on X (status 1834939404600664484, Sept 2024) | Midjourney ToS | 2024-09 | 4 user thumbnails listed, not viewed | listing verified | new. may be outdated (V6-era code): pin `--sv 4` |
| `--sref 575394233` "Western Woodcut Expressionism" | https://www.kajimelo.com/midjourney-sref-library/sref575394233 | sref | not stated | Midjourney ToS | 2025-05-25 | sample prompts with images on page, not viewed | text verified | new. Curator lists palette "black, tan, muted red, dusty pink", dense hatch: closest public code to Santioni's tan + red. may be outdated; era unknown, run the 3-way `--sv` test |
| `--sref 1122334455` "Woodcut Illustration & Surreal Nature" | https://www.kajimelo.com/midjourney-sref-library/tag/linocut | sref | not stated | Midjourney ToS | not stated | thumbnail listed | listing verified | new |
| `--sref 4113189100` "Elegant Etching Style" | https://sref-midjourney.com/style/engraving | sref | not stated | Midjourney ToS | not stated | 4 images listed, not viewed | listing verified | new |
| Midlibrary "Precise Engraving Vision" (style d50806) | https://midlibrary.io/styles/d50806 | sref page with 16-prompt benchmark | code not shown in fetched text | Midlibrary images: ask before reuse | page 2026-08-25 | benchmark gallery exists, not viewed | page verified, code not | new. Midlibrary also has generic "engraving" and "linocut print" style pages with a V6 benchmark (https://midlibrary.io/benchmark/linocut-print-v6) |
| `--sref 4149639536` noir comics | https://promptsref.com/srefcodedetail/--sref%204149639536 | sref | not re-checked | | | | not re-checked | known (deep report) |
| ilkerzgi/krea-2-black-ink-linocut-lora | https://huggingface.co/ilkerzgi/krea-2-black-ink-linocut-lora | LoRA | Krea 2 Turbo; trigger `black ink linocut style`; scale 1.0 to 1.25; one of "1600+" fal-trained style LoRAs | krea-2-community-license | 2026-06-26 | yes, ex_1 measured: black 38.2%, white 49.6%, grey 12.1%, spot 0% | verified (HF API + card) | new as a single row (D2 named the family). Bold black trees, but grey 12% = dense fine lines that would turn to grey mush at Santioni's 2 px line scale |
| ilkerzgi/krea-2-inked-comic-crosshatch-lora | https://huggingface.co/ilkerzgi/krea-2-inked-comic-crosshatch-lora | LoRA | Krea 2 Turbo; trigger `inked comic crosshatch style` | krea-2-community-license | 2026-06-26, updated 06-29 | yes, ex_1 measured: black 45.3%, grey 12.4%; crosshatched, halftone-like window | verified | known (deep report, D2). New fact: it crosshatches, which Santioni never does |
| ilkerzgi/krea-2-bold-woodcut-linocut-lora | https://huggingface.co/ilkerzgi/krea-2-bold-woodcut-linocut-lora | LoRA | Krea 2 Turbo; trigger `bold woodcut linocut style` | krea-2-community-license | 2026-06-26 | yes, ex_1 measured: black 46.8%, spot 23.6% (red-orange autumn) | verified | new as row. Closest of the three to Santioni's parallel white cuts, but multi-hue |
| Krea 2 Community License | https://www.krea.ai/krea-2-licensing ; https://github.com/krea-ai/krea-2/blob/main/docs/KREA-2-COMMUNITY-LICENSE | licence | Krea 2 Raw and Turbo, v1 dated 2026-06-22 | commercial use of model, derivatives (LoRAs) and outputs only if company-wide trailing 12-month revenue is under USD 1M; revocable; content-filter duty when deploying to others | 2026-06-22 | n/a | verified (licence text) | new. Applies to every Krea 2 LoRA in this table. A brand client above USD 1M needs an enterprise licence even for outputs |
| Engraving Cross Hatching Style (civitai 2627909) | https://civitai.com/models/2627909 | LoRA | Krea 2 (also an Anima version); trigger `@cr00shatch`; strength 0.8 (0.6 to 1.0) | civitai flags allow commercial image use and selling; Krea 2 licence still applies | 2026-07-30 | 18 images on version, not viewed | API verified | new. Card text: "densely textured dark backgrounds, and striking selective color accents", the nearest description to Santioni's black + one accent |
| Engraving Style (civitai 2647498) | https://civitai.com/models/2647498 | LoRA | Krea 2 version; trigger `Eingruv1ng, This is a detailed, black-and-white ink drawing,` | image use not flagged; rent only | 2026-09-15 | 20 images, not viewed | API verified | new. Aimed at dark-fantasy and anthro characters |
| psxLino Linocut/Woodcut (civitai 2181041) | https://civitai.com/models/2181041 | LoRA | Z-Image Turbo (Apache 2.0 base); no trigger, strength about 1, euler/beta 9 steps CFG 1 | commercial flags allowed | 2025-11-30 | 20 images incl. before/after, not viewed | API verified | new. Apache base makes this the cleanest licence path of the recent ones |
| Perfect Ink Drawing (Engraving Style) (civitai 1717646; HF kemosato/perfect-ink-drawing-engraving-style) | https://civitai.com/models/1717646 | LoRA | Z-Image Turbo; trigger `1NK_H4TCH1NG` | commercial flags allowed (HF lists licence "unknown") | 2025-12-01 | 6 images, not viewed | API verified | new. Card says "heavy use of cross-hatching" |
| Linocut Relief Print (civitai 2744788) | https://civitai.com/models/2744788 | LoRA | SDXL 1.0; trigger `linoprint`; weight 0.85 | commercial flags allowed | 2026-07-01 | 12 images, not viewed | API verified | new. Runs on small GPUs; card promises "visible gouge and chisel marks" and crosshatching |
| Cross Hatch Engraving (civitai 2868571) | https://civitai.com/models/2868571 | LoRA | SDXL 1.0 (Juggernaut XL suggested); trigger `artengraving`; 0.7 to 0.9 | image use, rent | 2026-08-18 | 3 images, not viewed | API verified | new |
| jva-ink klein (civitai 2766168) | https://civitai.com/models/2766168 | LoRA | FLUX.2 Klein 9B-base; trigger `jvaink01` | civitai flags allow commercial, but FLUX.2 klein 9B base is flux-non-commercial-license (HF) | 2026-07-10 | 3 images, not viewed | API verified | new. Base licence blocks commercial use |
| Base licences checked | HF API model pages | licence | Qwen-Image apache-2.0; Z-Image-Turbo apache-2.0; FLUX.2-klein-4B apache-2.0; FLUX.2-klein-9B and FLUX.2-dev flux-non-commercial-license; Krea-2-Turbo krea-2-community-license | | 2025-08 to 2026-06 | n/a | verified (HF API tags) | new. No woodcut, engraving or hatch LoRA found for Qwen-Image or FLUX.2 on HF or civitai (searched) |
| GPT-Image2-Skill gallery No. 147 "Risograph Print: City Shadows" | https://github.com/wuyoscar/GPT-Image2-Skill (skills/gpt-image/references/gallery-more-illustration-styles.md) | prompt + output | GPT Image 2 (repo now also covers Image 2.5) | MIT; 5,691 stars; pushed 2026-09-30 | repo created 2026-04-22 | yes, measured: 96% coloured, two inks plus overprint navy as asked | verified | new. Wording that held: "palette is limited to 'Fluorescent Pink' and 'Teal Blue', with a dark navy created where the two inks overlap", "slight, intentional misregistration". Side effect: the word Risograph brought photo-like halftone dots, not line work. Do not say "riso" when you want hatch |
| same gallery, "expressionist noir clockwork alley" | same repo (gallery-cinematic-film-references.md) | prompt + output | GPT Image 2 | MIT | 2026 | yes, measured: 87% near-black, red accent 0.4% of frame | verified | new. "The palette is deep ink black, tarnished brass, bone white, and one controlled accent of crimson from a distant theatre sign" produced a single small accent. Good pattern for the Santioni pre-reveal and vortex beats: name the accent and the one object that carries it |
| image2.im "Woodcut Engraving Portrait Style" | https://image2.im/gpt-image-2-prompts/woodcut-engraving-portrait-style-205 | prompt (third-party site) | GPT Image 2 (claimed) | site terms | 2026-05-20 | preview on page, not viewed | text verified | new. Uses "bold black ink shadows under chin", "strong contour lines", plus a negative list ("soft shading, blurred lines, low contrast, 3D render"). It also asks for "fine cross-hatching", which you should delete for Santioni |
| techpresso "Bold Ink Comic Inking" | https://academy.techpresso.co/prompts/chatgpt-prompts-pencil-sketch | prompt | ChatGPT image (GPT-4o era wording, page updated 2026-08-28) | site terms | 2026-08-28 | no | text verified | new. Useful clauses: "dramatic spotted blacks in the shadows, and sharp white highlights with no grey in between"; "No grey washes, no shading, only line density"; tip "ask for thicker, more confident strokes if the crosshatching looks too fine" |
| PrintFilmReady, AI prompts for screen print and lino | https://printfilmready.com/guides/ai-prompts-for-screen-printing.html | guide | Midjourney, ChatGPT, SD | site | fetched 2026-10-09 (page date) | no | verified | new. "No generator reliably delivers exactly three clean tones on the first try"; ask for a stated tone count ("3-tone illustration ... each tone a separate flat shape"); export PNG not JPEG because anti-aliased edges read as extra colours |
| Colour hold (comics) | https://www.creativebloq.com/advice/how-to-colour-comics (Dave McCaig, 2018); https://www.pipelinecomics.com/learncsp/how-to-do-color-holds-on-hair (2021) | practice | Photoshop / Clip Studio | | 2018, 2021 | n/a | verified | McCaig: 3 to 4 layers (flats, render, lines) "and a layer or two for colour-holds (coloured line art) and/or glows". Pipeline: a "Holds" layer clipped to the inks layer recolours only the selected black lines. may be outdated in tooling, the method is stable. known (deep report cited Pipeline) |
| Flatting before colour | https://colleendoran.substack.com/p/more-on-flatting | practice | Photoshop + Peltmade Multifill / Flatten Pro | | 2026-06-09 | images in post | verified | new. Flats sit on their own layer under the line art and are expanded under the lines ("Flatten Pro") so a slipped plate leaves no ghost halo: the same reason to extend the spot mask 1 to 2 px under black lines in a shader |
| Riso comic practice | https://www.risopop.com/blog/making-a-comic-with-riso (2023); https://us.riso.com/resources/featured-artists/riso-artist-of-the-month-shannon-spence-2 (2025-06-18); https://palette.ecuad.ca/comdtech/2025/10/01/five-ways-to-separate-a-poster-design-for-a-2-ink-riso-print (2025-10-01, revised 2026-05-05) | practice | Photoshop channels, Illustrator spot swatches, Spectrolite | | 2023 to 2026 | yes, process images in Riso Pop post (not measured) | verified | new. Riso Pop: plan separations before drawing; one folder per ink; each ink used only at fixed tint steps (20, 30, 40, 50, 100%). ECUAD: the deliverable is one greyscale page per ink; on-screen previews never match printed overprints. Shannon Spence moved from woodcut comics to riso because woodcut was too slow |

## Art-bible rules backed by measurement

Numbers are for a desktop viewport about 1454 px wide (the Awwwards capture). Scale pixel values by `viewport_width / 1454`. Each rule names its source in this file.

| # | rule | numbers | source |
|---|---|---|---|
| A1 | Paper is cool neutral, ink is soft black. Never #FFFFFF paper or #000000 ink in story scenes | paper #F3F3F3; ink #111111 to #1A1A1B; lifted sky charcoal #252525 | inks table |
| A2 | Every beat picks one of three colour regimes | (a) ink-only: colour 0 to 8%, low chroma only; (b) accent: black + paper with one saturated accent at 3 to 6%; (c) colour ground: one hue fills 50 to 90%, plus at most one accent at 3 to 6% | table A (01, 09 / 05 / 02, 04, 06, 07, 08) |
| A3 | Black share by beat type | calm establishing 25 to 33%; dramatic 44 to 52%; title or night plate 88 to 100% | table A (01; 03, 05; 09) |
| A4 | Darkness comes from solid shapes, not from line density | in story beats 85 to 91% of all black is solid mass; line work (hatch + contour) 2 to 5% of the frame. A full-field line texture is allowed once as a backdrop (03: 22%) | mass table |
| A5 | One hatch direction per surface; no crosshatching | 0 crossing families seen; shader has one line texture | table B, decode-01 |
| A6 | Fixed spacing, width carries tone | fine hatch: 2 px lines at 4 to 4.5 px spacing (about viewport/340); broad fields: 2 to 3 px at 7.5 to 8.5 px (about viewport/180). Lines swell and fuse into the solid shadow, make a comb of tapered teeth at the light/shadow edge, and break into dashes and dots in the light | table B h1 to h6 |
| A7 | Line hierarchy | figure contour about 5 px (2.5x hatch); panel frame 2 to 5 px with the weight wobbling along the stroke; caption and inset borders 3 to 4 px; ground strokes 2 px | contour table |
| A8 | Palette (screen values from capture) | tan #9C8761 on screen (shader #B09C76, prototype #AB9B76); maroon ground #4C1C1C; scene red #AB1D18; poster/product red #B8211E; drink blue #55ACDD (shade #123952); flavour green #86E39D, yellow #ECDC70; dev-only acid yellow #E8EB00 | table A, decode-01 |
| A9 | Saturation is the reveal, not area | before the drink only low-chroma colour (tan, chroma under about 70); the first saturated hue (blue) arrives at the drink at only 4% of the frame; the area jump comes one beat later as a red ground | table A 01 vs 05 vs 04/06 |
| A10 | Flat mid-grey is allowed only as a skin under lines | warm grey #837872 (hand) or tan; no gradients in art plates. Soft gradients only in effects (title wave texture, fluid glow) | table A 02, 09, LBB 182446 |
| A11 | Product colour-coding overrides A2 | flavour pick (03) shows 4 hues at 11% total; product pages are red grounds with the flavour hue on the bottle only | table A 03, 08 |
| A12 | Accept or reject generated art by measuring it | run `measure.py` and `mass.py` on the candidate; reject if grey class > 6% (line mush), if any crossing hatch family appears, or if black/colour shares miss the beat's A2/A3 band | method section; LoRA examples in table D measured 12% grey |

### Derived prompt pattern for Codex image_gen (gpt-image-2 / Images 2.5): untested, built from A1 to A10 and the wording that held in table D

```
[subject and action], comic panel, black ink on flat neutral light grey paper (#F3F3F3),
large solid black shadow shapes carry the darkness, one direction of parallel hatch lines
per surface following the form, lines thicken and merge into the solid black in shadow and
break into short dashes in the light, no crosshatching, no grey wash, no gradients,
no halftone dots, contour lines about twice as thick as the hatch lines.
Palette: ink black, paper, and one controlled accent of [blue #55ACDD] on [the robe only].
```

Notes: name the one object that carries the accent (the noir example kept its accent to 0.4% of the frame that way). For a colour-ground beat, replace the palette line with "flat [red #AB1D18] background field filling the frame behind the figure, figure in black ink and paper". Afterwards threshold to the A1 inks and redraw lines that collapsed below 2 px.

## Appendix: core of the classifier (enough to re-run without the scratchpad)

```python
# python3 -I; numpy + PIL; frames from: ffmpeg -i CLIP -vf fps=4 out/%04d.png
import numpy as np; from PIL import Image
a = np.asarray(Image.open(f).convert('RGB')).astype(np.int16)
if a.shape[:2] == (1200, 1600): a = a[176:1026, 64:1518]      # Awwwards viewport crop
keep = np.ones(a.shape[:2], bool)                               # then zero the logo, pill, sound icon boxes (section 1)
L = a @ np.array([.2126, .7152, .0722]); C = a.max(2) - a.min(2)
spot = (C >= 40) & keep; ach = ~spot & keep
black, white = ach & (L < 70), ach & (L > 200); grey = ach & ~black & ~white
share = lambda m: 100 * m.sum() / keep.sum()
# solid mass: black pixel within 3 px of a pixel whose 7x7 box is all black (integral-image box sums)
# hatch: structure-tensor direction, perpendicular 1D profiles every 2 px, Otsu, run lengths
```

## Gaps

- Hatch and contour widths come from 6 crops and about 10 single profiles in 3 clips (01, 02, 06, plus 03 backdrop). Clips 04, 05, 07, 08 and 09 were not profiled. Widths are in 1600x1200 H.264 capture pixels; true CSS pixel widths and device-pixel-ratio behaviour are unknown.
- The Awwwards capture scale is assumed about 1:1 with a 1454 px viewport; I did not confirm the browser width used by Awwwards.
- Colour hex values are from compressed video (4:2:0 chroma); expect a few units of error. The shader brown #B09C76 (decode-01) matches the LBB prototype tan within 6 units, but the live-site robe reads #9C8761 because hatch lines and AO darken the median. The red and blue hex values should be checked against the site's CSS or shader uniforms.
- "No crosshatching" is checked in 6 crops and by eye on the 9 contact sheets, not frame by frame.
- Captions and HOLD cursor circles were left inside the measured area; they add a few % of white and black in 01, 05, 06, 07.
- LBB 178357 montage and 182393 WalkCycle were not used for the rules (montage is mixed; WalkCycle is Blender UI).
- Midjourney: I could not see the actual code for Midlibrary's "Precise Engraving Vision" page, and I did not view any sref example images, so none of the sref rows is verified as producing woodcut output today. V8 sref details come from a third-party blog, not the Midjourney Version page.
- civitai LoRA example images were not viewed (API metadata only). Only the three Krea 2 HF examples and two GPT-Image2-Skill outputs were downloaded and measured.
- No woodcut, engraving or hatch LoRA was found for Qwen-Image or FLUX.2 (HF API and civitai name search); a Qwen "Ink Style" LoRA (civitai 1853891) is Chinese ink wash with an unrelated description, so it was left out.
- Reddit: Parallel `site:reddit.com` searches returned no thread with a woodcut or hatch result from gpt-image-2; the prompt evidence is from GitHub galleries and prompt sites. No X post ids for ink prompts were found, so the X syndication route was not used.
- Comic colour hold sources are older (2018, 2021) and may be outdated in tooling; I found no 2026 colourist interview about holds.

## main-session review (2026-10-09)
read the whole file (35,880 bytes). checks:
| claim | check | verdict |
|---|---|---|
| clip 05 vortex: black 47.3%, white 43.5%, spot 4.3% | re-ran the appendix classifier myself (4 fps, same crop and UI masks, 42 frames) | REPRODUCED exactly: 47.3 / 43.5 / 4.3 |
| sleeve hatch: lines swell into solid black in shadow, break into dots in light, constant spacing | looked at h6-02-sleeve-lines-x3.png | CONFIRMED by eye |
| paper #F3F3F3 on screen, "never #FFFFFF" | shader source: character and border shaders write paper as vec3(1.0), but `CompositeShader.glsl` (compiled.vs) ends with `globalNoise = texture(tBlueNoise, scrolledUvs).r * 2. + 0.1; color = blendMultiply(color, globalNoise, .1);` with the noise scrolled by `uScrollY`. so the on-screen paper is white darkened by a 10% multiplied blue-noise grain that moves with scroll. that mechanism plus video encoding explains the measured #F3F3F3 | CONFIRMED on screen; mechanism found. kit rule: keep paper white in the material and add a scrolling blue-noise multiply in the final pass, rather than hard-coding #F3F3F3 |
not re-checked: per-clip numbers other than 05, the sref/LoRA rows (metadata only, as the agent says), Krea 2 licence text.
