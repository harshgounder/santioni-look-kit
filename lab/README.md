# lab

one page that renders one scene at a time, plus a headless screenshot check.

```
npm install
npm run dev                      # http://localhost:5173/?scene=story  (scenes: smoke, hatch, panel, story)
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

## models

`story` uses our character with the local walk bake; `hatch` and `panel` default to the three.js Xbot test model (S1b). our committed character is `public/chars/mapmaker.min.glb`. the walk bake `mapmaker-walk.local*.glb` and the three.js test models in `public/models/` are git-ignored; when they are missing the scene falls back to `mapmaker` standing in its rest pose (rebuild steps in `HANDOFF-2026-10-10.md`).

## shot (`tools/shot.mjs`)

starts Vite, opens headless Brave with a temp profile (your own profile is never touched), waits for 3 frames, reads the canvas pixels in the page (`window.__lab.capture()`), saves `shots/<scene>-<backend>-<gpu>.png`, prints renderer + pixel stats, exits 1 on a blank frame. `--page` screenshots the whole page instead (DOM included). `--scroll px` scrolls and lets the story settle, `--draw` sweeps the mouse first (ink trail), `--out name` names the file, `--bench N` times N frames.

other checks: `node tools/probe-story.mjs` (scroll smoothing), `node tools/test-agegate.mjs` (8 age gate tests), `python3 -I tools/measure.py shots/x.png` (D5 art gate).

GPU recipes, tested 2026-10-10 on this laptop (AMD Vega iGPU + GTX 1650, Brave 154):

| `--gpu` | webgl | webgpu |
|---|---|---|
| `sw` | SwiftShader | no adapter, so it tests WebGPURenderer's WebGL2 fallback |
| `amd` | ANGLE on radeonsi | Vulkan, amd gcn-5 |
| `nvidia` | ANGLE on the GTX 1650 (PRIME offload env) | Vulkan, nvidia turing |

page screenshots miss hardware WebGPU frames in headless (the canvas isn't composited), which is why the default reads the canvas itself.
