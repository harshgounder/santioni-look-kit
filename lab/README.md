# lab

one page that renders one scene at a time, plus a headless screenshot check.

```
npm install
npm run dev                      # http://localhost:5173/?scene=story  (scenes: smoke, hatch, panel, story, crumble, inks)
npm run shot -- --gpu nvidia --backend webgpu
```

## query flags (`src/flags.js`)

| flag | default | what |
|---|---|---|
| `scene` | `smoke` | which file in `src/scenes/` |
| `backend` | `webgl` | `webgl` = WebGLRenderer (GLSL), `webgpu` = WebGPURenderer (TSL, falls back to WebGL2) |
| `panel` | off | Tweakpane with every param of the scene + "copy preset json" |
| `preset` | none | loads `public/presets/<scene>.<preset>.json` into the params |
| `dpr` | min(device, 2) | pixel ratio |
| `t` | live | freeze time (seconds) for repeatable frames |
| `gate` | off | story only: show the age gate, `yesno` or `dob` |
| `tier` | auto | quality tier (`look/tiers.js`): auto steps down on slow frames; `0`-`3` fixes low/medium/high/full; `off` turns the controller off, and so does an explicit `dpr` when no `tier` is given |

## models

every scene with the figure (hatch, panel, story) defaults to our shipped character `public/chars/mapmaker-walk.min.glb`: MPFB body (CC0), MakeHuman monk's robe + hood (CC0), walking with the Quaternius `Walk_Loop` (CC0), baked onto our rig in Blender by `art/character/retarget.py` (only the bake ships). `retargetFromRest` in scenes/hatch.js is for borrowing a clip from another model at runtime (`animSource`), with the same rules. provenance and sha256s in `art/character/SOURCES.md`. `public/chars/mapmaker.min.glb` is the same character without the walk. local-only test files (git-ignored): the three.js Xbot/Soldier in `public/models/` and a Mixamo-derived walk `mapmaker-walk.local*.glb`; a missing model or clip falls back to `mapmaker` in its rest pose.

## shot (`tools/shot.mjs`)

starts Vite, opens headless Brave with a temp profile (your own profile is never touched), waits for 3 frames, reads the canvas pixels in the page (`window.__lab.capture()`), saves `shots/<scene>-<backend>-<gpu>.png`, prints renderer + pixel stats, exits 1 on a blank frame. `--page` screenshots the whole page instead (DOM included). `--scroll px` scrolls and lets the story settle, `--draw` sweeps the mouse first (ink trail), `--out name` names the file, `--bench N` times N frames.

other checks (all but the last row are run by `bash tools/verify_state.sh` from the repo root; the JS suites and the beat count must match an exact number, the probes must print PASS):

| check | what it proves |
|---|---|
| `probe-story.mjs` | scroll smoothing 0.5 per 60 fps frame at 30/60/120/144 Hz, reduced motion, dt clamp |
| `test-agegate.mjs` `test-hold.mjs` `test-sound.mjs` `test-carousel.mjs` `test-tiers.mjs` | behaviour of the age gate, hold, sound system, ink carousel + refraction, quality tiers |
| `test-resize.mjs` `inset-probe.mjs` | no WebGL errors on resize; insets 1:1 with constant line spacing at dpr 1 and 2; after a resize the outline width is judged (the insets get too small for the spacing check) |
| `swim-probe.mjs` `test-longrun.mjs` `retarget-probe.mjs` | hatch lines stay on the surface; marks unchanged after 100 h uptime; browser retarget vs the Blender bake (local files, SKIP on a fresh clone) |
| `beats.mjs` + `gate_beats.py` | one frame per story beat, each must move with scroll; art gate v2 (`measure.py`) per beat + figure |
| `stride.mjs` `capture.mjs` (not in the verifier) | walk stride / foot plants; live capture of a scroll site |

GPU recipes, tested 2026-10-10 on this laptop (AMD Vega iGPU + GTX 1650, Brave 154):

| `--gpu` | webgl | webgpu |
|---|---|---|
| `sw` | SwiftShader | no adapter, so it tests WebGPURenderer's WebGL2 fallback |
| `amd` | ANGLE on radeonsi | Vulkan, amd gcn-5 |
| `nvidia` | ANGLE on the GTX 1650 (PRIME offload env) | Vulkan, nvidia turing |

page screenshots miss hardware WebGPU frames in headless (the canvas isn't composited), which is why the default reads the canvas itself.
