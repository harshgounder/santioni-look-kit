# M1 motion grammar (2026-10-10, fallback route: bundle + Awwwards clips; no live capture)

why no live capture: logs/LOG.md 2026-10-10 (headless: age gate never fades in even on the real GPU at tier 2; Xvfb: their GPU blocklist rejects SwiftShader -> "browser not supported"). sources here: `original/site/app.*.js` (scene setup, read for structure only), `original/site/uil.*.json` (tuning-file key names), the 9 Awwwards clips (`tools/motion.py`). our notes, our words; nothing here ships.

## 1. structure: one long scroll, 18 scenes in a fixed order

the app builds every scene up front and gives each an explicit `order` index (0-17). an intro/title plate and a few test scenes exist outside the ordered list.

| order | scene (their class name) | what it is (from clips / names) | clip |
|---|---|---|---|
| - | Intro | title plate, charcoal ground, white title | 09 |
| 0 | Wander | lone figure walks through mist, inset close-ups | 01 |
| 1 | Profile | close-up profile beat | - |
| 2 | Approach | figure approaches a structure | - |
| 3 | Near | closer approach | - |
| 4 | Hand | the reaching hand + ink/fluid trail | 02 |
| 5 | Target | interaction target (portal) | - |
| 6 | Transition | scene-to-scene transition plate | - |
| 7 | Cathedral | interior, floor + background shaders | - |
| 8 | DrinkSelection | pick a flavour, 4 bottle hues | 03 |
| 9 | DrinkPour | hold-to-pour on a red ground | 04 |
| 10 | AntiGravity | after the drink: vortex / levitation | 05 (inferred) |
| 11 | PillarCrumble | pillars fracture under a red sky | 06 |
| 12 | Colosseum | floating rocks arena | - |
| 13 | Taste | taste beat | - |
| 14 | Collection | collection intro (poster-like) | 07 (inferred) |
| 15 | Products | product carousel on red | 08 |
| 16 | Retail | where to buy | - |
| 17 | Footer | end | - |

clip-to-scene mapping marked "inferred" is by content, not proven.

## 2. how a scene turns on

- every scene defaults to a scroll trigger with entry and exit offsets of 0.25 of the viewport (some scenes override to 0.5 or 0). so a scene wakes when its block is a quarter into the screen and sleeps a quarter after it leaves: neighbours overlap, which is what makes the cuts feel continuous.
- every scene is wired to one shared audio effect chain that pans with the cursor (UNIQUENESS: one Web Audio graph, loops gain-ridden by scroll progress, VO only when scroll is idle for 100 ms).
- per-scene tuning lives in a live-tuning file (3,612 keys); 1,844 keys are input/interaction, 575 mesh, the rest are per-scene shader uniforms (BorderShader alone has per-scene padding, skew, depth and fluid-edge values in at least 9 scenes).

## 3. the clock: things that are drawn re-draw 8 times a second

FFT of the frame-to-frame change signal (30 fps captures, slow motion removed):

| clip | strongest frequencies | reading |
|---|---|---|
| 03, 05, 06 | 7.8-8.6 Hz (+ 6 and 14 Hz) | 8 Hz boil confirmed; 6 and 14 Hz are where 8 Hz harmonics fold at 30 fps |
| 01 | 10.0, then 7.9 Hz | 8 Hz present; 10 Hz unexplained (walk cycle?) |
| 04 | 10.9 Hz | liquid motion dominates |
| 07, 08, 09 | weak 2-4 Hz | poster, product and title pages do not boil |

matches the decoded shaders (`floor(time*8)`). kit rule: story art boils at 8 Hz; UI/product pages stay still.

## 4. what this means for the kit

1. `story` module: one scroll, scenes as ordered blocks; each block has `triggerIn` / `triggerOut` (default 0.25 viewport) and receives its own 0..1 progress. this is the same "one progress timeline" pattern as SYNTHESIS (一镜到底).
2. one global `boil` clock at 8 Hz shared by every drawn material and the frame shader; pages that are "UI" opt out.
3. audio hooks per scene (cursor pan, gain by progress) belong to the same scene object.
4. a story of this size is about 18 beats; the 3 hero interactions (hand trail, hold-to-pour, crumble) sit at 4, 9 and 11.

## 5. still unknown (honest list)

- scroll length per scene and the easing curves: not readable from my 60k-character windows (neighbouring classes bleed in); would need a live capture or a proper parse of each class.
- the exact clip-to-scene mapping for 05 and 07.
- what the 10 Hz component in clip 01 is.
- why the age gate never appears in automated browsers.
