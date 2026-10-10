# lab

one page that renders one scene at a time, plus a headless screenshot check.

```
npm install
npm run dev                      # http://localhost:5173/?scene=smoke&panel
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

## shot (`tools/shot.mjs`)

starts Vite, opens headless Brave with a temp profile (your own profile is never touched), waits for 3 frames, reads the canvas pixels in the page (`window.__lab.capture()`), saves `shots/<scene>-<backend>-<gpu>.png`, prints renderer + pixel stats, exits 1 on a blank frame. `--page` screenshots the whole page instead (DOM included).

GPU recipes, tested 2026-10-10 on this laptop (AMD Vega iGPU + GTX 1650, Brave 154):

| `--gpu` | webgl | webgpu |
|---|---|---|
| `sw` | SwiftShader | no adapter, so it tests WebGPURenderer's WebGL2 fallback |
| `amd` | ANGLE on radeonsi | Vulkan, amd gcn-5 |
| `nvidia` | ANGLE on the GTX 1650 (PRIME offload env) | Vulkan, nvidia turing |

page screenshots miss hardware WebGPU frames in headless (the canvas isn't composited), which is why the default reads the canvas itself.
