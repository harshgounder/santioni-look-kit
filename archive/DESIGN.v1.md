# santioni look kit: design notes (v1, 2026-10-10, after slice 1)

what exists, how the parts fit, and what to change for a new brand or topic. measured rules live in `art/ART-BIBLE.md`; the motion grammar in `research/m1/MOTION.md`; every decision in `logs/LOG.md`.

## 1. pipeline at a glance

```
 art direction                       3D character                         page
 ─────────────                       ────────────                         ────
 art/ART-BIBLE.md (measured rules)   art/character/build_mapmaker.py      lab/src/scenes/panel.js
 tools/codex_img.sh (+ -i refs)       MPFB body (CC0) + Mixamo rig         ├ look/hatch.js     GLSL woodcut material
 tools/inkify.py (snap to inks)       dress.py: coat, sleeves, hat         │  look/hatch-tsl.js  same in TSL (WebGPU)
 lab/tools/measure.py (D5 gate)       AO baked into `_ao`                  ├ look/panel.js     one post pass: panel,
                                      retarget.py: walk bake                │                    env plate, ink strokes,
                                      gltf-transform meshopt               │                    boxes, badge, grain
                                                                           └ look/panel.css    HTML text + layout
```

## 2. modules (lab/src)

| module | what it does | knobs (params) | status |
|---|---|---|---|
| `look/hatch.js` | woodcut material: one family of object-space lines thresholded against N.L, toothed terminator, middle band lines whose width carries tone and dash out in the light, bounce rim, inverted-hull outline in screen px, 8 fps boil, baked `_ao` | lineTile, lineAngle, tooth, shadow, high, midWidth, stipple, boilFps, outline, ao, ink/mid/skin/paper | done, default path |
| `look/hatch-tsl.js` | same material in TSL for WebGPURenderer | same | parity checked (1.7% px differ); 2-3x slower here |
| `look/panel.js` | full-screen pass: scene inside a panel, rough ink strokes around panel/boxes/badge (weight wobbles, line drifts, re-drawn at 8 fps), environment plate (ink sky, fog mass behind the figure, ground strokes, hatched cast shadow), blue-noise paper grain in sRGB | panelStroke, boxStroke, grain, env, horizon, fogAmp, fogPeak | done |
| `look/panel.css` | HTML layer: panel rect, captions, nav pill, badge label; GL reads their rects | CSS | done |
| `scenes/*.js` | one file per scene: `params`, `ranges`, `create(ctx)` -> `{ scene, update(t), render?(camera, t) }` | | pattern |
| `main.js` + `flags.js` | lab shell: query flags, presets, Tweakpane, `__lab.capture()` / `bench()` | `?scene=&backend=&panel&preset=&t=&dpr=` | done |

## 3. tools

| tool | use |
|---|---|
| `lab/tools/shot.mjs` | headless Brave screenshot of a scene on sw / amd / nvidia, WebGL or WebGPU; canvas or page; benchmark |
| `lab/tools/measure.py` | D5 gate on any image (black/white/grey/spot, solid share, hatch width/spacing, crossing score) |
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
4. **character**: edit the MPFB macros and the outfit functions in `art/character/` (or swap the outfit for the brand's costume); generate a turnaround sheet with `codex_img.sh` + a reference; walk from Mixamo for that exact rig (user login) or the local test bake.
5. **copy**: captions in the scene file; HTML, so screen readers get them.
6. **story layout**: size beats in screens (1.25 single image, 2-2.5 walk/pick, 4 for a hold interaction), about 30-35 screens total (MOTION.md 1).
7. **gate**: run `measure.py` on shots of every beat; fix whatever misses its band.

## 5. known gaps (after slice 1)

- no scroll story yet (beats, triggers, 0.5/frame smoothing): first item of slice 2.
- no secondary motion on the coat (Wiggle 2 needs cloth bones).
- walk is a local test bake from a three.js example; a Mixamo download for this rig is needed to ship.
- WebGPU path has no panel compositor (GLSL default).
- easing curves inside Santioni's scenes not measured.
