# santioni look kit: design notes (v3, 2026-10-11, after slice 2 complete; v1, v2, v2.1 in archive/)

what exists, how the parts fit, and what to change for a new brand or topic. measured rules live in `art/ART-BIBLE.md`; the motion grammar in `research/m1/MOTION.md`; every decision in `logs/LOG.md`.

## 1. pipeline at a glance

```
 art direction                       3D character                          page (lab/src)
 ─────────────                       ────────────                          ──────────────
 art/ART-BIBLE.md (measured rules)   art/character/build_mapmaker.py       scenes/story.js      7 beats + copy
 tools/codex_img.sh (+ -i refs)      MPFB body (CC0), Mixamo bone NAMES    ├ story/story.js     scroll -> beats
 tools/inkify.py (snap to inks)      dress.py: CC0 robe + hood (or coat)   ├ access/agegate.js  age gate dialog
 lab/tools/measure.py (art gate v2)  AO baked into `_ao` (0.1 m contact)   ├ look/hatch.js      GLSL woodcut material
                                     retarget.py: CC0 Quaternius walk      │  look/hatch-tsl.js same in TSL (WebGPU)
 sound                               gltf-transform meshopt                ├ look/panel.js      panel, env plate, strokes,
 ─────                                                                     │                    boxes, grain, refraction
 tools/sound/build_sound.py                                                ├ look/inktrail.js   pointer ink trail
   music stems + sfx, seam gate                                            ├ look/crumble.js, glass.js, carousel.js
 tools/sound/build_vo.py                                                   ├ look/titlesheet.js, mapsheet.js
   Kokoro voice + word times                                               ├ interaction/hold.js
                                                                           ├ audio/audio.js + storysound.js
                                                                           ├ look/tiers.js      GPU quality tiers
                                                                           └ look/panel.css     HTML text + layout
```

## 2. modules (lab/src)

| module | what it does | knobs (params) | status |
|---|---|---|---|
| `look/hatch.js` | woodcut material: one family of lines in a baked mean-pose line space (`hatchPos`, so lines stay on a walking body in world units) thresholded against N.L, toothed terminator, middle band lines whose width carries tone and dash out in the light, bounce rim, inverted-hull outline in screen px, 8 fps boil, baked `_ao`, sin-free hash, USE_CRUMBLE chunk motion | lineTile, lineAngle, tooth, shadow, high, midWidth, stipple, boilFps, outline, ao, ink/mid/skin/paper | done, default path |
| `look/hatch-tsl.js` | same material in TSL for WebGPURenderer | same | parity checked (1.7% px differ); 2-3x slower here |
| `look/panel.js` | full-screen pass: scene inside a panel, rough ink strokes around panel/boxes/badge (weight wobbles, line drifts, re-drawn at 8 fps), environment plate `envAt` (ink sky, fog mass behind the figure, engraved ground marks: gouge / wood grain / dry brush, hatched cast shadow), refraction lookup, blue-noise paper grain in sRGB; boil state wrapped so marks never decay with uptime; sin-free hash | panelStroke, boxStroke, grain, env, horizon, fogAmp, fogPeak, refractPx | done |
| `look/panel.css` | HTML layer: panel rect, captions, nav pill, badge label; GL reads their rects | CSS | done |
| `story/story.js` | scroll story: beats sized in screens on one native scroll; the shown y closes half the remaining distance per 60 fps frame (measured on the live site), frame-rate independent, instant under reduced motion; each beat's panel slides in, pins, slides out; per beat progress / visible / active with 0.25-screen trigger offsets | `createStory(beats, { gap })`, beat `screens` | done (ratio 0.497-0.506/frame, probe-story.mjs) |
| beat insets (in `scenes/story.js` + `look/panel.js` uFit) | comic inset close-ups: own camera at the inset's aspect, rise over 12% of the beat; hatch density scaled by 3.9 m / camera distance so close-ups keep ~4 px lines | beat `insets: [{ cls, at, cam }]` | done |
| `look/panel.js` passes | renderPanel (one beat, scissored, own render target), renderOverlay (pill, badge, gate boxes), renderGrain (multiply); `autoClear` off | | done |
| `access/agegate.js` | accessible age gate: role=dialog, aria-modal, focus to first control, role=alert denial; `yesno` or `dob` per market (4-digit plausible year); story inert + scroll locked until passed; focus to the h1 after; GL draws it as a night plate | `createAgeGate({ mode, legalAge, copy })`, `?gate=yesno|dob` | done (test-agegate 12/12) |
| `look/inktrail.js` | pointer ink trail: capsule stamps into a half-res ping-pong buffer, radius thins with speed, fades to 0.5 at `life`; thresholded with boil on the ground layer behind the figure; no fluid sim (tier-0 safe) | `createInkTrail(renderer, { scale, life })`, beat `trail: true` | done |
| `interaction/hold.js` | press-and-hold: linear fill 3 s / drain 1 s (read from the reference bundle), scroll locked while held, real <button> with Space/Enter hold, progressbar + announcement, stays done | `createHold({ area, fill, drain, label, done, onComplete })` | done (test-hold 11/11) |
| `look/mapsheet.js` | procedural map drawn by a progress value (coast, river, roads, towns), thresholded with boil like cut wood | progress 0..1 | done (map beat) |
| `look/titlesheet.js` | display titles painted by GL under the panel border (real transparent <h1> on top for layout + screen readers) | font from CSS (Gloock, OFL) | done |
| `audio/audio.js` + `audio/storysound.js` | one Web Audio graph: music / sfx / vo buses, limiter, mute toggle (aria-pressed), unlock on a gesture, VO waits for the reader to rest and ducks the music; per-beat bed mix is data on the beat; footsteps from the clip's foot plants; karaoke caption words | beat `sound: { loop: gain or (progress) => gain }` | done (test-sound 29/29) |
| `look/crumble.js` | any closed mesh fractured at load (three-pinata, MIT) into one geometry with per-vertex pivots; the hatch shader's USE_CRUMBLE turns chunks about hashed axes by scroll | `colonnade()`, crumble 0..1 | done (crumble beat) |
| `look/glass.js` | engraved glass bottle: highlight streaks + outline only, liquid inside, and a refraction pass that bends the ground marks behind it (screen-aligned panels) | refractPx, fill, ink colour | done (inks beat) |
| `look/carousel.js` | pick one of N: buttons, arrow keys, swipe (pointer capture), aria-live line, letter stagger, short-way wrap | `createCarousel(root, { items, label, onChange })` | done (test-carousel 11/11) |
| `look/tiers.js` | adaptive GPU quality: median frame time over 90-frame windows steps dpr / MSAA / refraction / insets down, up at most once; no CDN lookup | `?tier=0-3`, `?tier=off` | done (test-tiers 12/12) |
| `scenes/*.js` | one file per scene: `params`, `ranges`, `create(ctx)` -> `{ scene, update(t), render?(camera, t) }` | | pattern |
| `main.js` + `flags.js` | lab shell: query flags, presets, Tweakpane, `__lab.capture()` / `bench()` | `?scene=&backend=&panel&preset=&t=&dpr=&gate=&tier=` | done |

## 3. tools

| tool | use |
|---|---|
| `lab/tools/shot.mjs` | headless Brave screenshot of a scene on sw / amd / nvidia, WebGL or WebGPU; canvas or page; benchmark |
| `lab/tools/measure.py` | art gate v2 on any image (black/white/grey/spot, solid share, hatch width/spacing, grey areas of marks, crossing regions, coarse share); `gate_selftest.py` proves it judges known defects; `gate_beats.py` runs it per story beat |
| `lab/tools/probe-story.mjs` | measures the story's scroll smoothing per frame, normal and reduced motion |
| `lab/tools/test-*.mjs`, `*-probe.mjs`, `beats.mjs` | behaviour tests and probes, all run by `tools/verify_state.sh` with expected counts (list in lab/README.md) |
| `tools/sound/build_sound.py`, `build_vo.py`, `tools/audio_measure.py` | build the music, sfx and voice; loudness + loop-seam gate on the decoded files |
| `lab/tools/capture.mjs` | records a live scroll site: gate pass, scene layout, scroll inertia, frames |
| `tools/codex_img.sh` | one Codex image_gen call (gpt-image-2), optional reference images; exits non-zero on failure, archives an old image first |
| `tools/inkify.py` | snap a generated image to the art-bible inks |
| `tools/bluenoise.py` | void-and-cluster blue noise texture |
| `tools/motion.py` | timing facts from a screen capture (boil FFT) |
| `art/character/*.py` | Blender 5.2 character build (body, CC0 garments fitted by MPFB, AO, walk bake); every knob is an env var (art/character/SOURCES.md) |
| `tools/verify_state.sh` | the whole project state in one run: git, key files, every test with its expected count |

## 4. reskin checklist (new brand or topic)

1. **palette**: set the slots in `ART-BIBLE.md` section 3 (paper, ink, skin, accent, ground) and the matching params (`ink`, `mid`, `skin`, `paper`).
2. **colour arc**: plan beats with the regimes and the travelling accent (art bible 2.1); each beat picks one regime.
3. **type**: three font slots (display, ui, body); captions are HTML, so any licensed webfont works; keep OFL text next to free fonts.
4. **character**: edit the MPFB macros and the outfit functions in `art/character/` (or swap the outfit for the brand's costume); generate a turnaround sheet with `codex_img.sh` + a reference; the walk ships from a CC0 clip (Quaternius Universal Animation Library) retargeted onto the rig by `retarget.py` with a name map (`WALK_MAP=rigify`, art/character/SOURCES.md); the rig only uses Mixamo-style bone NAMES, no Adobe account or Mixamo file is involved. any other CC0 clip works with its own name map.
5. **copy + voice**: captions and VO lines come from ONE file, `lab/src/scenes/story-script.json`; rebuild the voice with `tools/sound/build_vo.py` (only changed lines are rebuilt). captions are HTML, so screen readers get them.
   **sound**: the bed mix is data on each beat (`sound`); keep each beat inside -27..-21 LUFS (test-sound checks it); new loops and one-shots go through `build_sound.py` and its gate.
   **interactions**: hold, carousel and crumble take items, meshes and labels as arguments; any product, chapter or building works.
6. **story layout**: size beats in screens (1.25 single image, 2-2.5 walk/pick, 4 for a hold interaction), about 30-35 screens total (MOTION.md 1).
7. **gate**: run `measure.py` (v2) on shots of every beat and on figure-only renders (hatch spacing is gated there), at dpr 1 (the bands are dpr-1 numbers); `gate_selftest.py` proves the gate still judges known defects; fix whatever misses its band.

## 5. known gaps (rechecked 2026-10-11 against the code; the full list is STATE-LEDGER.md section 2)

- kit packaging: the modules live in the lab; no package, scene-recipe format or step-by-step reskin guide yet. no proof page (topic not picked).
- reference elements not built: loader, vortex, link underline swap. partly built: title (no ink splash), nav pill (plain words, no links or active state), cursor badge (no lag), hand (ink trail, no arm), pick (no hover lift), hold (no pour stream), refraction (ground marks, not poster text), age gate (no split heading or tilt), sound toggle (text, not the 4 bars).
- upgrades not built: panels that pop into 3D, DOM text mirror + WebVTT from the VO timestamps, form-following hatch direction from a baked attribute, smoothed-normal outlines / Sobel inner lines, the SVG engraver for 2D art, easing curves measured from the reference.
- WebGPU: the story compositor is WebGL only (GLSL); crumble and glass have no TSL version.
- character: face detail (the hood hides most of it), no cloth motion (Wiggle Bones / cloth bake), little arm swing.
- night beat: the figure's shadow side is black on the black sky mid-transition (silhouette rule).
- the standalone `panel` scene measures black 23-24.6%, just under the calm band (25-33); the story's fog beat passes.
- never tested on a real phone (headless Brave only); no human has listened to the sound yet.
