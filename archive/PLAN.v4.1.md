# santioni look kit, PLAN v4.1 (2026-10-09)

status: PLAN v4.1, waiting for GO on slice 1 / S1. nothing built yet. older versions in `archive/` (v4 = same text before the corrections below).

## v4.1 corrections (resume state check, 2026-10-09)

lines further down that were stale or never done, re-checked against the disk:

| line in this file | real state |
|---|---|
| section 1: "woodcut look comes from line textures ... HYPOTHESIS, shader code not read yet" | now VERIFIED for the character shader: `research/decode-01-character-shader.md` read `BaseShader.glsl` and `BorderShader.glsl`. the other ~190 shader chunks in `compiled.vs` are NOT read |
| section 1: "fonts are commercial ... to check in P2" | still UNVERIFIED. no font licence or lookalike research done |
| section 3: "exact scene order and scroll vs time triggers" | still unknown. P1 live capture was never run. no EVIDENCE.md exists |
| section 4: "P0 ... private repo" | NOT done. the folder is not a git repo, nothing pushed |
| section 4b: "PA1 art style bible" | NOT started. no `research/art-style-bible.md` |
| stack line: "own GLSL" | open: TSL vs GLSL to be tested in S1 (`research/r1/06-latest-sept-oct-2026.md`) |

## v4: one scene at a time, start to finish (replaces the phase order in section 4; section 4b art work folds into the slices)

why: research round r1 (`research/r1/`). Active Theory's own making-of (LBB 2026-09-17) says they prototyped the hatch shader + comic-frame system and made "the walk cycle early, since it made a good MVP test" of the style. their walk-cycle clip shows Blender + a Mixamo rig (`mixamo_trudge_rig_NOTORSO`) + the Wiggle 2 add-on. other studios (Abeto, Ponpon Mania, Monolith) all tune live in the browser with a debug panel.

```
KIT FRONT END (for every future site, from Active Theory's process)
  references -> story script -> storyboard (codex image_gen + sketches) -> pick 3 hero moments
  every scene gets the baseline: camera tilt, parallax, cursor displacement, easter eggs, environment reaction

SLICE 1  "a figure walks through mist" (technique MVP, like their walk cycle)
  S1 Vite + three.js lab with a Tweakpane panel + shader hot reload; our own hatch material
     (light thresholds + line texture + AO + 8 fps step) on a free rigged Mixamo character   [17]
  S2 rough ink frame, caption box, nav pill, comic panels; compare vs their frame 01         [16]
  S3 our own character: codex concept sheet -> 3D (hosted image-to-3D or simple Blender model)
     -> Mixamo rig + walk -> Wiggle 2 on cloth -> AO bake -> glTF                         [11]  needs Blender (user sudo)
  S4 write it up: first kit module + DESIGN.md + art bible section                          [17]

SLICE 2+  one technique each: ink fluid hand, hold-to-pour, ink/crumble transition, MSDF title,
          product carousel, glass refraction, 3D-floor-masks-DOM bridge
after 3-4 slices: package kit + scene recipe format, then the proof page on the user's topic
```

method choices taken from r1 (each tagged candidate until tested in a slice):
- hatch at material level like Santioni (moves with the mesh), with a post-process outline pass as an option (Monolith, Heckel). candidate.
- composable shader modules instead of one big shader (Monolith). candidate.
- debug views and Tweakpane JSON presets in the page (Ponpon, Monolith). candidate.
- stepped low frame rate only on supporting layers, camera stays at 60 (Active Theory Prometheus 2021, Santioni 8 fps). candidate.
- AI for boards and concepts, craft for finals; voiceover by a human (Active Theory's lesson). note for P5.

v3 change: PA4 now uses Codex's built-in image_gen through the user's ChatGPT Plus login (tested, works).

## v2 changes (user answers 2026-10-09)

| question | answer |
|---|---|
| kit scope | DOM + full WebGL |
| assets | "must be a mix and more like i want u to understand the art and art style completely so u can generate such art and all as well for our future websites and designs" |
| fonts | free lookalikes, set up so licensed fonts can drop in |
| proof topic | user picks later, at P5 |

so the art itself becomes part of the kit, not only the code. new phase **PA, art style bible + art generators** (section 4b).
source site: https://santionispirits.com/ (Active Theory, sound by plan8, Awwwards SOTD 2026-10-05, 8.09/10, dev 7.66/10)

## 0. what the user asked (restated)

capture the design, aesthetics and animations of santionispirits.com so later sites for OTHER orgs and topics can reuse the same look and motion. learn how each part works first (research + examples), then build in small steps, clean non-bloated code. include a breakdown of its elements plus similar sites to get more ideas.

### interpretations considered

| # | reading | verdict |
|---|---|---|
| A | pixel replica of santionispirits.com, same story and content | rejected as the end goal: their 3D models, illustrations, fonts and copy are theirs, and a replica can't be reused for another org. used only as the reference to measure against |
| B | a reusable look + motion kit extracted from it (tokens, frame, panels, captions, cursor badges, ink shaders, transitions), then reskinned per topic | **picked**, matches "different topic, different org, same design and animations" |
| C | a kit for the whole genre (comic / woodcut WebGL storytelling), Santioni as main reference plus sibling sites | folded into B as the "more such clever ways" breakdown |

## 1. knowns (graded)

| claim | grade | evidence |
|---|---|---|
| built with Active Theory's Hydra engine, v1.1.20, almost everything drawn in WebGL | VERIFIED | `original/site/index.html` line 46 `CREATED_WITH_HYDRAX = "1.1.20"`, body is empty, one 2,086,900 byte bundle |
| scene params live in a UIL file, 3,612 keys | VERIFIED | `original/site/uil.1782836328290.json` |
| 41 distinct shader/material names in UIL (regex `*Shader|PBR|Material@`), plus a HandLayerPass post pass (BorderShader, PortalShader, PillarFractureShader, TextAnimatedShader, TextCarouselShader, GlassLiquidPBR, DrinkLineShader, CursorIndicatorShader, SkinHandShader, WaterHandShader ...) | VERIFIED | UIL key prefixes, counted by script |
| text in the 3D scenes is MSDF (font atlas json + png) | VERIFIED (by file names) | `assets/fonts/CharlesRosie.json` + `.png` in the bundle |
| woodcut look comes from line textures (`lines.jpg`, `skylines.png`, `tex_trim*.png`, `hair_card.png`) | HYPOTHESIS | file names only, shader code not read yet |
| fonts: Charles Rosie (display), PP Nikkei Maru Ultrabold (small UI caps), GT Era Text Light (body) | VERIFIED | @font-face in index.html |
| fonts are commercial (PP = Pangram Pangram, GT = Grilli Type, Charles Rosie foundry unknown) | UNVERIFIED | to check in P2 |
| colors: ink #121212 / #1d1d1d, paper #fff, crimson #c82924, oxblood #592223, plus one spot color per flavor (blue, green, yellow) | VERIFIED for hexes in CSS + Awwwards palette; spot colors seen in video frames only |
| fluid type scale is `calc(Avw + Bpx)` between min and max widths (e.g. heading1 70px to 217px) | VERIFIED | inline CSS |
| voiceover synced to captions | VERIFIED (by file) | `assets/data/vo/all_timestamps.json` |
| 9 scenes captured as video: opening, story intro, hand, flavor select, pour, vortex, pillar crumble, collection poster, product carousel | VERIFIED | `original/awwwards-elements/*.mp4` + `*-sheet.jpg` |

## 2. element breakdown (from the 9 videos + CSS + UIL)

```
 ┌──────────────────────── torn ink frame (BorderShader) ────────────────────────┐
 │ (logo)                                     [EXPERIENCE ✦ COLLECTION] pill     │
 │                                                                               │
 │   ┌panel┐        3D scene, woodcut hatch + ONE spot color                     │
 │   └─────┘                                      ┌caption box────────┐          │
 │          ( HOLD & MOVE )  <- cursor badge      │ UPPERCASE NARRATION│          │
 │                                                └───────────────────┘          │
 │                                                                     ||| audio │
 └───────────────────────────────────────────────────────────────────────────────┘
```

| # | element | where seen | how it probably works | reusable as |
|---|---|---|---|---|
| 1 | torn ink viewport frame | every scene | BorderShader, noise-displaced rectangle edge | global frame, any site |
| 2 | title reveal + ink splash | opening (09) | MSDF letters stretch in, ink blobs rise from the bottom (noise threshold) | hero intro |
| 3 | woodcut / hatch shading | all scenes | line textures thresholded by light, toon steps | the core look on any 3D model or image |
| 4 | selective color | intro (01), pour (04), vortex (05) | everything black/white ink, one flat spot color on the subject | brand accent rule |
| 5 | comic inset panels | intro (01), crumble (06) | close-ups rendered to a second target, drawn in boxes | story sections, feature callouts |
| 6 | narration caption boxes | 01, 02, 05, 06 | white box, thin black rule, tiny uppercase Nikkei Maru | captions, stats, quotes |
| 7 | header pill | all | white box with sketchy stroke, active link at full opacity, others 0.5 | nav |
| 8 | cursor badge "HOLD & MOVE / HOLD / CHOOSE FLAVOR" | 02, 03, 04, 05 | 120px white circle, 3px black border, follows pointer with lag | every interaction prompt |
| 9 | hand that follows the cursor + red ink trail | hand (02) | skinned arm aimed at the pointer, fluid-like trail in a layer pass | cursor play scenes |
| 10 | flavor pick | 03 | 3 bottles on a plinth, hover lifts one, vertical-line woodcut backdrop | product or plan picker |
| 11 | hold to pour | 04 | hold the pointer: stream (DrinkLineShader) + glass fills | "hold to do X" interactions |
| 12 | vortex | 05 | black/white ink swirl, figure floats, droplets spray from cursor | transition / climax |
| 13 | pillar crumble | 06 | fractured mesh pieces drift apart, wipe to red | scene transition |
| 14 | poster + refraction | 07 | white poster card, huge serif text, 3D glass of liquid distorts the text behind | manifesto block |
| 15 | product carousel | 08 | bottle rotates, big title per item swaps (TextCarouselShader), prev/next labels on the sides | product / service carousel |
| 16 | loader | css | lottie + logo + rounded stroke progress bar | preloader |
| 17 | age gate | css | split heading top/bottom, two square outline buttons, tilt | consent / entry gate |
| 18 | audio toggle | all | 4 bars, `mix-blend-mode: difference` | sound toggle |
| 19 | link underline swap | footer css | two pseudo lines: one scales out right, the other scales in left, 0.3s, 0.1s offset | every text link |

## 3. unknowns and blockers

| unknown / blocker | why it matters | how to resolve |
|---|---|---|
| exact scene order and scroll vs time triggers | the motion grammar | P1 live capture in headless Brave (WebGL may need SwiftShader; unknown if it renders) |
| real shader math (hatch, border, ink) | so we learn it instead of guessing | P1: read `assets/shaders/compiled.vs` + UIL uniforms |
| **asset problem**: the look depends on illustrated 3D characters. a new org has none | biggest blocker for "reuse on any topic" | user decision Q2 |
| font licenses | can't ship their fonts on other orgs' sites without licenses | user decision Q3 |
| similar sites for the breakdown | "more such clever ways" | P2 Awwwards search: comic, woodcut, engraving, ink, illustrated WebGL |

## 4. plan as a decision tree (confidence 0-20)

```
GOAL: reusable santioni-style look + motion kit, proven on a new topic
│
├─ P0 setup  [19]  folder done (~/site-clones/santioni), private repo, LOG.md
│
├─ P1 capture the original  [13]
│   ├─ live scroll capture, frames per scene, mobile + desktop   [11]  headless WebGL might fail -> fallback: user screen-records once
│   ├─ shader source + UIL uniforms per scene                    [14]  minified, readable enough to learn from
│   └─ output: original/ + EVIDENCE.md (each claim -> file + line)
│
├─ P2 research + learn, one technique at a time  [16]
│   ├─ MSDF text + split-text reveals
│   ├─ woodcut / hatching NPR shaders (screen-space vs UV lines, toon steps)
│   ├─ torn border / ink-threshold wipes (noise + smoothstep)
│   ├─ cursor ink trail (cheap FBO ping-pong vs real fluid sim)
│   ├─ refraction of DOM-like text through glass
│   ├─ scroll scrubbing (GSAP ScrollTrigger / Lenis vs a hand-rolled timeline)
│   ├─ sibling sites breakdown (5-8 sites, url + date + what to steal)
│   └─ output: research/<topic>.md each, sources dated, max 2 subagents, all claims checked
│
├─ P3 DESIGN.md + tokens.css  [17]
│   └─ color, type scale (their calc() scale), frame, caption, badge, motion vocab with named easings
│
├─ P4 component lab, one per step, each audited + compared to reference frames
│   ├─ DOM layer: frame, header pill, caption, cursor badge, loader, gate, carousel text, link swap   [17]
│   └─ GL layer (three.js + own shaders):                                                          [12]
│       hatch shader on any model ─ title + ink splash ─ ink wipe transition ─ cursor ink trail ─ glass refraction
│
├─ P5 proof: one new-topic story page built only from the kit   [12]  quality depends on Q2 assets
│
└─ P6 package: README "how to reskin" (tokens + scenes.json), push private   [17]
```

## 4b. PA, art style bible + art generators (new in v2)

what i can and can't do, said plainly: i can't paint pixels the way an image model does. i can make art **through code** (SVG, canvas, shaders) and write exact prompts and style rules for image models. so "generate such art" means three generators plus a written bible:

```
PA art
├─ PA1 study the style from the 9 videos, frame by frame                 [16]
│   line weight vs form, hatch direction (follows the surface or fixed on screen?),
│   cross-hatch density per tone step, how many tone steps, where black is solid,
│   spot-color rules, panel composition, rough frame edge, paper texture
│   + the traditions it comes from: woodcut, wood engraving, comic inking, Mignola-style flat black
│   output: research/art-style-bible.md with crops from the frames as evidence
│
├─ PA2 generator A: shader, any 3D model or photo -> woodcut ink, live in WebGL   [13]
├─ PA3 generator B: SVG engraver, image -> hatched line art as vectors
│       (for print, posters, OG images, static pages)                            [14]
├─ PA4 generator C: Codex CLI built-in image_gen (ChatGPT Plus login, no API key),
│       prompt pack + style-reference images via `codex exec -i`, judged against the bible   [15]
│       tested 2026-10-09: works, 1024x1536 PNG in about 1 min (research/codex-image-test/)
└─ PA5 side by side: each generator vs a real Santioni frame, blind-pick test with you   [15]
```

PA1 runs inside P2. PA2 to PA4 run inside P4. PA5 comes before P5.

stack (hypothesis until P2 checks it): Vite + vanilla JS modules + three.js + own GLSL, GSAP for timelines, Lenis for smooth scroll. no framework, so the kit drops into anything. confidence 13: OGL is lighter, R3F if future sites are React.

## 5. decisions

answered 2026-10-09, see the v2 table at the top. PA4 image model: Codex built-in image_gen (user suggested ChatGPT Plus, 2026-10-09).

## 6. rules for the build

- small steps, each one shown before the next. never delete, archive as v1/v2.
- their files in `original/` are reference only, never shipped.
- no santioni branding, copy or assets in anything we ship.
- every decision + mistake goes in `logs/LOG.md`.
