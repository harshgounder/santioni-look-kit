# santioni look kit: design notes (v2, 2026-10-10, after slice 2 modules 1-4; v1 in archive/)

what exists, how the parts fit, and what to change for a new brand or topic. measured rules live in `art/ART-BIBLE.md`; the motion grammar in `research/m1/MOTION.md`; every decision in `logs/LOG.md`.

## 1. pipeline at a glance

```
 art direction                       3D character                         page
 ─────────────                       ────────────                         ────
 art/ART-BIBLE.md (measured rules)   art/character/build_mapmaker.py      lab/src/scenes/story.js  beats + copy
 tools/codex_img.sh (+ -i refs)       MPFB body (CC0) + Mixamo rig         ├ story/story.js     scroll -> beats
 tools/inkify.py (snap to inks)       dress.py: coat, sleeves, hat         ├ access/agegate.js  age gate dialog
 lab/tools/measure.py (D5 gate)       AO baked into `_ao`                  ├ look/inktrail.js   pointer ink trail
                                      retarget.py: walk bake                ├ look/hatch.js      GLSL woodcut material
                                      gltf-transform meshopt               │  look/hatch-tsl.js  same in TSL (WebGPU)
                                                                           ├ look/panel.js      passes: panel, env plate,
                                                                           │                    strokes, boxes, grain
                                                                           └ look/panel.css     HTML text + layout
```

## 2. modules (lab/src)

| module | what it does | knobs (params) | status |
|---|---|---|---|
| `look/hatch.js` | woodcut material: one family of object-space lines thresholded against N.L, toothed terminator, middle band lines whose width carries tone and dash out in the light, bounce rim, inverted-hull outline in screen px, 8 fps boil, baked `_ao` | lineTile, lineAngle, tooth, shadow, high, midWidth, stipple, boilFps, outline, ao, ink/mid/skin/paper | done, default path |
| `look/hatch-tsl.js` | same material in TSL for WebGPURenderer | same | parity checked (1.7% px differ); 2-3x slower here |
| `look/panel.js` | full-screen pass: scene inside a panel, rough ink strokes around panel/boxes/badge (weight wobbles, line drifts, re-drawn at 8 fps), environment plate (ink sky, fog mass behind the figure, ground strokes, hatched cast shadow), blue-noise paper grain in sRGB | panelStroke, boxStroke, grain, env, horizon, fogAmp, fogPeak | done |
| `look/panel.css` | HTML layer: panel rect, captions, nav pill, badge label; GL reads their rects | CSS | done |
| `story/story.js` | scroll story: beats sized in screens on one native scroll; the shown y closes half the remaining distance per 60 fps frame (measured on the live site), frame-rate independent, instant under reduced motion; each beat's panel slides in, pins, slides out; per beat progress / visible / active with 0.25-screen trigger offsets | `createStory(beats, { gap })`, beat `screens` | done (ratio 0.497-0.506/frame, probe-story.mjs) |
| beat insets (in `scenes/story.js` + `look/panel.js` uFit) | comic inset close-ups: own camera at the inset's aspect, rise over 12% of the beat; hatch density scaled by 3.9 m / camera distance so close-ups keep ~4 px lines | beat `insets: [{ cls, at, cam }]` | done |
| `look/panel.js` passes | renderPanel (one beat, scissored, own render target), renderOverlay (pill, badge, gate boxes), renderGrain (multiply); `autoClear` off | | done |
| `access/agegate.js` | accessible age gate: role=dialog, aria-modal, focus to first control, role=alert denial; `yesno` or `dob` per market; story inert + scroll locked until passed; GL draws it as a night plate | `createAgeGate({ mode, legalAge, copy })`, `?gate=yesno|dob` | done (8/8, test-agegate.mjs) |
| `look/inktrail.js` | pointer ink trail: capsule stamps into a half-res ping-pong buffer, radius thins with speed, fades to 0.5 at `life`; thresholded with boil on the ground layer behind the figure; no fluid sim (tier-0 safe) | `createInkTrail(renderer, { scale, life })`, beat `trail: true` | done |
| `scenes/*.js` | one file per scene: `params`, `ranges`, `create(ctx)` -> `{ scene, update(t), render?(camera, t) }` | | pattern |
| `main.js` + `flags.js` | lab shell: query flags, presets, Tweakpane, `__lab.capture()` / `bench()` | `?scene=&backend=&panel&preset=&t=&dpr=&gate=` | done |

## 3. tools

| tool | use |
|---|---|
| `lab/tools/shot.mjs` | headless Brave screenshot of a scene on sw / amd / nvidia, WebGL or WebGPU; canvas or page; benchmark |
| `lab/tools/measure.py` | D5 gate on any image (black/white/grey/spot, solid share, hatch width/spacing, crossing score) |
| `lab/tools/probe-story.mjs` | measures the story's scroll smoothing per frame, normal and reduced motion |
| `lab/tools/test-agegate.mjs` | 8 behaviour tests for the age gate (semantics, inert, focus, keyboard, DOB) |
| `lab/tools/capture.mjs` | records a live scroll site: gate pass, scene layout, scroll inertia, frames |
| `tools/codex_img.sh` | one Codex image_gen call (gpt-image-2), optional reference images |
| `tools/inkify.py` | snap a generated image to the art-bible inks |
| `tools/bluenoise.py` | void-and-cluster blue noise texture |
| `tools/motion.py` | timing facts from a screen capture (boil FFT) |
| `art/character/*.py` | Blender 5.2 character build (body, outfit, AO, walk bake) |

## 4. reskin checklist (new brand or topic)

1. **palette**: set the slots in `ART-BIBLE.md` section 3 (paper, ink, skin, accent, ground) and the matching params (`ink`, `mid`, `skin`, `paper`).
2. **colour arc**: plan beats with the regimes and the travelling accent (art bible 2.1); each beat picks one regime.
3. **type**: three font slots (display, ui, body); captions are HTML, so any licensed webfont works; keep OFL text next to free fonts.
4. **character**: edit the MPFB macros and the outfit functions in `art/character/` (or swap the outfit for the brand's costume); generate a turnaround sheet with `codex_img.sh` + a reference; the walk ships from a CC0 clip (Quaternius Universal Animation Library) retargeted onto the rig by `retarget.py` with a name map (`WALK_MAP=rigify`, art/character/SOURCES.md); the rig only uses Mixamo-style bone NAMES, no Adobe account or Mixamo file is involved. any other CC0 clip works with its own name map.
5. **copy**: captions in the scene file; HTML, so screen readers get them.
6. **story layout**: size beats in screens (1.25 single image, 2-2.5 walk/pick, 4 for a hold interaction), about 30-35 screens total (MOTION.md 1).
7. **gate**: run `measure.py` (v2) on shots of every beat and on figure-only renders (hatch spacing is gated there), at dpr 1 (the bands are dpr-1 numbers); `gate_selftest.py` proves the gate still judges known defects; fix whatever misses its band.

## 5. known gaps (after slice 2 modules 1-4, rechecked 2026-10-10)

- slice 2 not started: hold interaction, sound/VO (procedural, our own audio), titles (display font slot EMPTY), crumble transition, product carousel, glass refraction.
- planned in research/SYNTHESIS.md 2 but in no slice yet: `quality` (GPU tiers -> DPR/MSAA, runtime DPR step-down), layered illustration panels that pop into 3D, DOM text mirror + WebVTT from the VO timestamps, hatch upgrades (form-following line direction from a baked attribute, self-similar spacing levels), outline upgrades (smoothed normals, Sobel inner lines), the SVG engraver for 2D art.
- character: stands in A-pose on a fresh clone; the walk is a local test bake (Mixamo-derived, never pushed); a Mixamo download for this rig needs the user's login. no coat secondary motion (Wiggle 2 needs cloth bones). no boots/hood yet.
- night beat: the figure's shadow side is black on the black sky (silhouette rule broken mid-transition); on the A-pose fallback the hat crown also merges into the sky.
- the standalone `panel` scene measures black 23-24.6% of frame, just under the calm band (25-33); the story's fog beat passes (26.0-26.2).
- WebGPU path has no panel compositor (GLSL default). easing curves inside Santioni's scenes not measured.
