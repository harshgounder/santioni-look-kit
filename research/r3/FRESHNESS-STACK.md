# r3 / FRESHNESS-STACK: rendering, character and art stack, checked 2026-10-10

scope: for every tool the kit uses, (1) latest version, (2) anything newer or better from Jul-Oct 2026, with a KEEP / SWITCH / ADD call, confidence 0-20 and the test that decides it. Extends `research/r1/06-latest-sept-oct-2026.md` (2026-10-09); items already there are marked "known" and only repeated when a new fact was found.
grades: VERIFIED = read at the primary source today (gh api, npm, HF API, release notes, source code, local file). SECONDARY = third-party page or search excerpt. UNVERIFIED = claim not checked.
nothing was installed or run from any found project. read-only local checks only (versions, `strings` on our own PNGs, `free`, `swapon`).

## 0. bottom line

1. **The Mixamo gap has a no-login, local answer.** `localai-org/kimodo.cpp` (Apache-2.0, created 2026-08-22, 902 stars) runs NVIDIA Kimodo text-to-motion on CPU or Vulkan, with GGUF weights from `LocalAI-io` and a Q4_K Llama-3 text encoder of 4.39 GB, and writes a skeleton-only `animation.glb` "ready to copy into a Three.js project". Python Kimodo needs ~17 GB VRAM or <3 GB VRAM with the encoder on CPU, but the encoder is Llama-3-8B (about 15 GB in BF16) and this laptop has 7 GB RAM, so the Python route is out and the cpp route is the one to test. VERIFIED (README, HF API sizes, `free -g`). Fallback with no model at all: Quaternius Universal Animation Library 1 and 2, CC0, Mixamo-compatible rig, updated 2026-09-16 / 2026-09-28. VERIFIED (itch.io pages).
2. **Codex 0.162.1 changes nothing for images.** The release notes for 0.161.0, 0.162.0 and 0.162.1 have no image items. On `main` today `codex-rs/ext/image-generation/src/tool.rs` still hard-codes `const IMAGE_MODEL: &str = "gpt-image-2"`, `quality: Auto`, `size: "auto"`. Images 2.5 (Flare / Sunburst) stays API-key only for us. Our own 2026-10-10 PNGs carry C2PA `softwareAgent {name: "ChatGPT", version: "gpt-image"}`, which no longer names a version, so C2PA cannot settle it either. VERIFIED.
3. **three.js r187 is due 2026-10-21** (milestone, 372 closed / 66 open). No NPR feature in it. One change touches our compositor: PR #34460 stops multiplying `setScissor()` / `setViewport()` by pixel ratio while a render target is bound. `look/panel.js` calls `setScissor()` while its panel target is still bound, then `draw()` rebinds the canvas, which recomputes the scissor from the stored CSS-px value, so it should be unaffected. Re-shoot at dpr 1 and 2 after the upgrade to be sure. VERIFIED (PR body, our code).
4. **No new open image model fits 4 GB + commercial use.** Qwen-Image-2.1 (2026-09-20, 7B) ships under the Qwen RESEARCH licence (non-commercial). VERIFIED (LICENSE in repo).
5. **Display font: three new OFL faces worth a test.** Google Fonts added Libre Caslon Condensed (2026-09-28), Caacupé One (2026-08-25) and Isometra (2026-09-28). VERIFIED (fonts.google.com metadata `dateAdded`).
6. **Small ADDs:** pixelmatch 8.0.0 (2026-10-06) adds `windowSize`, which keeps scattered noise (our 8 fps boil, grain) low while compact real changes stand out. `@pixiv/three-vrm-springbone` (MIT) runs spring bones on plain Object3D bones, which gives coat secondary motion at runtime in the browser with no Wiggle bake. VERIFIED.

## 1. per-item verdict table

| item | installed | latest (date) | newer or better from Jul-Oct 2026 | call | conf | deciding test | grade |
|---|---|---|---|---|---|---|---|
| three.js | 0.186.1 | 0.186.1 (npm 2026-09-24; 0.186.0 was 2026-09-08). r187 milestone due 2026-10-21, r188 due 2026-11-25 | r187 merged so far: Outline Nodes honour `positionNode` (#34759), LineMaterial world-unit fix for ortho cameras (#34540), `setEffects()` gains `needsDepthTexture` (#34858), `three/tsl` tree-shakeable (#34533, about 12% smaller WebGPU bundle), Bayer `maskNode` dither example (#34710), pixel-ratio fix for setScissor/setViewport on render targets (#34460) | KEEP r186, upgrade to r187 after release | 16 | after `npm i three@0.187`: `shot.mjs --scene story` at `?dpr=1` and `?dpr=2`; panel stroke rect must sit on the same px as on r186 (diff with pixelmatch, windowSize 16) | VERIFIED |
| Vite | 8.3.4 | 8.3.4 (2026-10-08) | none | KEEP | 18 | none needed | VERIFIED |
| Tweakpane | 4.0.5 | 4.0.5 (2024-11-03); repo pushed 2026-03-15, not archived | three.js built-in `Inspector` (examples/jsm/inspector, tabs Parameters/Performance/Memory/Timeline/Viewer) imports from `three/webgpu`, so it only serves the WebGPURenderer path; lil-gui 0.21.0 (2025-10-12) and leva 0.10.1 (2025-10-31, React) not newer | KEEP | 15 | only revisit if the WebGPU path becomes default: then try `renderer.inspector = new Inspector()` | VERIFIED |
| puppeteer-core + Brave | 25.13.0 + Brave 154.1.96.61 | puppeteer-core 25.13.0 (2026-10-08) | playwright-core 1.64.0 (2026-10-10), vitest 5.0.3 (2026-09-30): no reason to switch. pixelmatch 8.0.0 (2026-10-06, OKLab/HyAB metric, `windowSize`, `ignoreMask`); odiff 4.5.0 (2026-07-23) | KEEP puppeteer, ADD pixelmatch 8 for regression stills | 14 | freeze boil (`?t=` fixed), shoot 3 beats twice, windowSize 16 count must be 0; then nudge one hatch param and count must jump | VERIFIED |
| glTF-Transform | 4.5.1 | 4.5.1 (2026-09-28); 4.5 = KTX-Software 4.4 + fixes; 4.4 added KHR_accessor_float16 | none that matters for meshopt | KEEP | 18 | none | VERIFIED |
| Blender | 5.2.2 LTS | 5.3 beta since 2026-10-08, RC 2026-11-04, release 2026-11-10 | 5.3: Vulkan default on Linux, glTF exporter "Animation Pointer" for custom properties, EEVEE "Material Lighting Nodes" (per-light attribute, light-space transform) | KEEP 5.2 LTS for the build scripts | 16 | after 5.3 ships: run `build_mapmaker.py` headless on 5.3, diff the exported GLB node/bone list and `_ao` attribute against 5.2 | VERIFIED (devtalk, dev docs, 9to5linux) |
| MPFB 2 | 2.0.17 | 2.0.17 (2026-07-22): human randomisation, material icon grid | none; 2.0.15 (2026-05-05) added custom-rig lifecycle, 2.0.11 a Mixamo rig with Unity extensions | KEEP | 17 | none | VERIFIED (extensions.blender.org, local manifest) |
| Mixamo walk | not done (needs Adobe login) | Mixamo unchanged | kimodo.cpp (section 3), Quaternius UAL CC0, ARDY Mini in-browser | SWITCH to kimodo.cpp as first try, Quaternius as fallback | 12 | section 3 test | VERIFIED facts, fit UNVERIFIED |
| Wiggle 2 (coat) | not used yet | Wiggle 2 v2.2.3 (2023-08-05, repo pushed 2024-04); refactor "Wiggle Bones" 1.1.2 (2026-09-07, GPL-3.0, Blender 4.5+) known | `@pixiv/three-vrm-springbone` 3.5.5 (2026-07-09, MIT): runtime spring joints on any bones | ADD springbone as the first try, Wiggle Bones bake as fallback | 11 | add 3-4 coat-tail bones in `dress.py`, drive them with VRMSpringBoneJoint at 60 fps; scrub scroll back and forth: no explosion, tail settles within 0.5 s | VERIFIED (API, example `single.html` uses plain cubes) |
| Codex CLI image tool | 0.160.1 | 0.162.1 (2026-10-09); 0.163.0-alpha.5 (2026-10-10) | no image changes; transparent background flag and file-reference edits (#47484, #47956) are already in 0.159.0+ | update is harmless; KEEP the gpt-image-2 assumption | 17 | none; only an API key unlocks `gpt-image-2.5-flare` / `-sunburst` | VERIFIED (source, release notes) |
| hatch shader | own GLSL (+ TSL port) | n/a | no NPR / hatching package on npm (searched "three npr", "three hatching", "tsl npr"); r187 has no NPR change | KEEP GLSL default | 15 | n/a; see section 6 for one technique to borrow | VERIFIED |
| Node | 22.23.1 | 22.23.3 (2026-09-23); 24.21.0 LTS; 26.11.1 current, becomes LTS 2026-10-28 | none needed by Vite 8 | KEEP 22 (patch to 22.23.3); move to 26 after 2026-10-28 | 14 | `npm run build` + `test-agegate.mjs` on the new Node | VERIFIED (nodejs.org index, Release schedule.json) |
| scroll | own `story.js` | lenis 1.3.26 (2026-08-05), lenis 2.0.0-dev.5 (2026-09-18), GSAP 3.15.0 (2026-04-13) | none better than our measured 0.5/frame smoothing | KEEP | 16 | n/a | VERIFIED |

## 2. three.js detail (r186 known, r187 new)

- r186 items (SunLight cascades, QuadMesh without MVP, WebGLRenderer compiling node materials, Line2NodeMaterial / ToonLightingModel touches): known from r1/06. New fact: PR #34586 (r187) limits SunLight to "larger scenes" in the examples; our panels are small, so plain DirectionalLight or our own N.L stays right. VERIFIED.
- `WebGLRenderer.setEffects()` is not new (PR #32461, r182, 2025-12-09). r187 only adds depth texture support for passes that set `needsDepthTexture` (#34858). Our compositor is our own pass chain, so nothing to adopt. VERIFIED.
- `ToonOutlinePassNode` / `OutlineNode` now honour `positionNode` (#34759, 2026-10-03). Only matters if the TSL path ever gets an outline pass that must follow skinned or displaced vertices. VERIFIED.
- `webgpu_tsl_occlusion_dither` (#34710, 2026-10-01): screen-space `bayer16` discard inside a camera-to-character cone, with `maskShadowNode` keeping the wall shadows. A clean pattern if a later beat walks the figure behind scenery. VERIFIED.
- The r186 GitHub release tag is dated 2026-09-24 while npm 0.186.0 was published 2026-09-08; r1/06 and this file both used the tag date. Not a problem, just two dates for one release. VERIFIED (npm `time`).

## 3. character pipeline: motion, rig, cloth (4 GB GPU, 7 GB RAM, free)

machine facts read today: GTX 1650 4096 MiB, 7 GB RAM, 8 GB swapfile + 7.1 GB zram. VERIFIED (`nvidia-smi`, `free -g`, `swapon`).

| option | date | licence | runs here? | output | notes | grade |
|---|---|---|---|---|---|---|
| **kimodo.cpp** `localai-org/kimodo.cpp` | created 2026-08-22, pushed 2026-09-17, 902 stars | port Apache-2.0; SOMA RP/SEED v1.1 and G1 weights NVIDIA Open Model License ("permitted"); SMPL-X RP is internal-R&D only and not redistributed; text encoder under Meta Llama 3 Community License | likely: CPU or Vulkan; text encoder streamed in 8-layer chunks (`KIMODO_TEXT_LAYER_CHUNK`); Q4_K encoder 4.39 GB, Q8_0 8.14 GB; SOMA motion model about 1.13 GB | skeleton-only `animation.glb` (30-joint SOMA control skeleton), raw streams | not yet: constraints input, 77-joint expansion, skinned GLB. needs C++23, CMake 3.25, Vulkan headers to build | VERIFIED (README, HF API) |
| Kimodo cpp + MoMask CPU Space `Luminia/Kimodo-cpp_momask-codes` | updated 2026-09-05 | NVIDIA OML (Kimodo), MoMask separate | hosted, free cpu-basic; was in RUNTIME_ERROR when checked | BVH + glTF preview; MCP endpoint at `/gradio_api/mcp/sse` | first prompt about 2 min (one LLM2Vec encode), MoMask about 10 s | VERIFIED (Space API + README); uptime UNVERIFIED |
| official `nvidia/Kimodo` Space | 2026-03-16 | Apache-2.0 code | hosted on L40S, RUNNING | demo export (BVH per CHANGELOG 2026-04-13 `--bvh_standard_tpose`) | needs an HF account for heavy use (UNVERIFIED) | VERIFIED (Space API) |
| `ArtyomITA/lfm-to-kimodo` | created 2026-10-05, 0 stars | Apache-2.0 repo; LFM2.5 embedding licence not checked | swaps Llama-3-8B (15 GB, 90-190 s per sentence) for LFM2.5-Embedding-350M + a linear map to 4096-d: 0.7 s per sentence, 700 MB | `.npz`, `.bvh`, `.gif` | own numbers: cosine 0.815, right sentence first try 97.8% (English); fine left/right detail drifts. still runs the Python Kimodo motion model | VERIFIED (README); quality claims are the author's |
| ARDY Mini `intsuc/ardy-mini` | 2026-07-31, 4 likes | Space Apache-2.0; model "ardy-mini-composite-model-terms" (Llama 3 derived, student on all-MiniLM-L6-v2) | in-browser WebGPU + ONNX, 653 MiB fp16 / 684 MiB fp32; three.js + three-vrm preview | live motion; export not documented | real-time text-to-motion in Brave on this laptop, no install; good for blocking walk timing | VERIFIED (README, HF API); export UNVERIFIED |
| HY-Motion 1.0 / Lite (Tencent) | 2025-12-30, no new model since; README news last 2026-01-29 | Tencent licence (NOASSERTION on GitHub) | no: 26 GB / 24 GB VRAM minimum | SMPL-H / FBX | out | VERIFIED |
| Quaternius Universal Animation Library 1 + 2 | UAL1 v3.0 2026-06-16, page updated 2026-09-16; UAL2 v2.2 2026-09-28 | CC0 | yes (just files) | FBX / GLB / .blend, root-motion and in-place versions, "compatible with ... Mixamo" | 120+ and 130+ clips incl. 8-way locomotion and zombie locomotion; one Godot review says UpperChest bends too much on other characters | VERIFIED (itch.io pages) |
| 100STYLE retarget (orangeduck) | dataset 2022, may be outdated but static | CC BY 4.0 (the Geno mesh is non-commercial, do not ship it) | yes (BVH/FBX) | 100 locomotion styles | attribution needed; style list not checked for a "trudge" | VERIFIED (repo README) |
| AssetFurnace `Bingeljell/image-to-3dlab` | created 2026-08-02, 633 stars | Apache-2.0 code; per-backend weight licences | no for rigging: uses SkinTokens (14 GB per r2/D6) | rigged GLB + 21 move presets | move preset source licence not stated in README | VERIFIED (README) |
| `nff747/auto-rig-web` | 2026-09-01, 5 stars | Apache-2.0 | yes (browser) | 19-bone skeleton, inverse-distance weights | weaker than the MPFB rig we already have; not needed | VERIFIED |
| `@pixiv/three-vrm-springbone` 3.5.5 | 2026-07-09; repo pushed 2026-10-02 | MIT | yes, runtime | spring joints on any Object3D | backward scroll scrub is not reversible (physics state), fine for secondary motion | VERIFIED |
| Wiggle Bones 1.1.2 | 2026-09-07 | GPL-3.0 (add-on only; baked keys are ours) | yes, Blender 4.5+ | baked keys | known in r2; refactor of Wiggle 2 for Blender 5 | VERIFIED |
| BONES-SEED dataset | n/a | academic / qualifying startups only; commercial needs a paid licence; bans training motion generators | n/a | n/a | do not use the raw data in the kit | VERIFIED (bones.studio licence page) |

**deciding test (character, about 1 hour):** build kimodo.cpp with Vulkan, `--text-quantization q4_k`, model `soma-rp-v1.1`; prompt "a tired man in a heavy coat walks slowly forward, steady pace" for 4 s. Map the 30 SOMA joints to the MPFB Mixamo rig in `retarget.py`. Pass if: peak RSS under 6 GB, foot slide under 2 cm per planted frame, a loop cut exists with pose error under 3 degrees per joint, and the shot passes `measure.py` like the Xbot bake. If the build or RAM fails: Quaternius UAL1 walk (CC0) through the same retarget. Confidence that one of the two replaces Mixamo this week: 14.

## 4. art and image generation

### 4a. Codex (installed 0.160.1, latest 0.162.1)

| fact | source | date | grade |
|---|---|---|---|
| 0.161.0 notes: GPT-6.1 Sol default model, Bedrock, MCP login, voice devices, Daybreak opt-in. no image items | `gh release view rust-v0.161.0` | 2026-10-07 | VERIFIED |
| 0.162.0 notes: managed worktrees, pinned tasks, `/copy`, clickable URLs, sandbox fixes. only image line: "Suppress repeated image paste presses in legacy terminals" (#51411) | `rust-v0.162.0` | 2026-10-08 | VERIFIED |
| 0.162.1: two bug fixes (TUI crash on multi-line questions, background-server feature mismatch) | `rust-v0.162.1` | 2026-10-09 | VERIFIED |
| built-in tool sends `model: "gpt-image-2"`, `quality: Auto`, `size: "auto"`, up to 5 edit references, `transparent_background` flag | `codex-rs/ext/image-generation/src/tool.rs` on main | read 2026-10-10 | VERIFIED |
| transparent background (#47484) and file references in edits (#47956) are already in 0.159.0, so our 0.160.1 has them | `gh api compare` | 2026-09-23/24 | VERIFIED |
| open issues: #43965 (expose effective image model, open, updated 2026-09-14), #48134 "Codex serving Image-2 instead of Flare & Sunburst" (open, 2026-09-25), #45452 C2PA does not distinguish 2.5 models; on 2026-10-05 a commenter saw the label change to `ChatGPT / gpt-image` | GitHub issues | 2026-09-14 to 2026-10-05 | VERIFIED |
| our own `art/gen/p3-ground-v2.png` (2026-10-10 04:31Z) carries `softwareAgent {name: ChatGPT, version: gpt-image}` plus `c2pa.watermarked.unbound`; same on `research/codex-image-test/test-woodcut.png` | `strings` on our files | 2026-10-10 | VERIFIED |
| OpenAI's launch page still says Images 2.5 "is rolling out ... to Codex users across all tiers" | openai.com/index/introducing-chatgpt-images-2-5 | 2026-09-08 | VERIFIED (page) but contradicted by the CLI source |

verdict: updating Codex to 0.162.1 is safe and changes nothing for art. On a ChatGPT login the CLI requests gpt-image-2. KEEP `codex_img.sh` + `inkify.py`. Images 2.5 needs an OpenAI API key (`gpt-image-2.5-flare` for generation, `-sunburst` for edits). Confidence 17.

### 4b. open image models for clean ink line art (4 GB local or cheap hosted)

| model | date | licence (outputs / use) | VRAM | fit | grade |
|---|---|---|---|---|---|
| Qwen-Image-2.1 (7B, RGBA, 10 refs) | 2026-09-20 | Qwen RESEARCH licence: no commercial use without a separate licence | 24 GB class; GGUF repos exist (unsloth, leejet) | strong refs + transparency, but licence blocks a commercial kit | VERIFIED (LICENSE) |
| Qwen-Image 3.0 | 2026-07-21 | no public weights | n/a | out | SECONDARY (andrew.ooo 2026-09-21) |
| Z-Image Turbo (6B) | 2025-11-27; Z-Image-Edit still unreleased (issues up to 2026-09-01) | Apache-2.0 | about 16 GB, less with GGUF + offload | nothing new in the window | SECONDARY |
| FLUX.2 [klein] 4B | 2026-01-15 | Apache-2.0 (the 9B is non-commercial) | about 13 GB | older than the window | SECONDARY |
| Krea 2, FLUX.2 dev | known (SYNTHESIS 5) | revenue cap / non-commercial | | | known |

verdict: nothing released Jul-Oct 2026 is both permissive and 4 GB-friendly. KEEP Codex gpt-image-2 for boards and concepts, with `inkify.py` snapping to the art-bible inks. Confidence 15. The 2026-09-28 SiliconFlow "best open models for comics" page recommends hosted FLUX Kontext variants, which are not open weights (vendor claim, SECONDARY).

## 5. display font slot (still empty)

new families in the Google Fonts catalogue since 2026-06-29 (from `fonts.google.com/metadata/fonts`, field `dateAdded`), all OFL. VERIFIED (metadata + `google/fonts` article text):

| family | added | what it is | fit for woodcut / comic titles |
|---|---|---|---|
| **Libre Caslon Condensed** | 2026-09-28 | condensed Caslon, variable weight + italic, by Ertekin Erdin et al. | high: condensed serif is the broadside / wood-type poster register; pairs with our 2 px ink lines at heavy weight |
| **Caacupé One** | 2026-08-25 | condensed heavy display from hand-painted Buenos Aires shop signs | medium-high: brush-sign energy for the comic badge and big beat titles |
| **Isometra** | 2026-09-28 | bold slab on a 60 degree isometric grid | medium: strong slab, but the geometric grid reads digital |
| Montenegrin Gothic One | 2026-06-29 | slab-terminal "modern gothic" serif | medium-low: one weight, more logo than headline |
| Kripa, Asap Sharp, Valley Sans, Scoutie Sans, Clarity City, Geomini, Hibur Mono | Jul-Sep 2026 | sans / mono families | no |

Velvetyne news has nothing after 2026-02-16; Collletttivo lists no dated new release. VERIFIED (their pages).

call: ADD Libre Caslon Condensed and Caacupé One to the shortlist next to Limelight, Federo, Bodoni Moda, Young Serif. Confidence 10 (taste call, not measured). deciding test: set the three beat titles at 96 px and 40 px in each face over the fog, night and red beats, shoot at 375 and 1440 wide, and pick the face whose stem width at 96 px is closest to 2-3x our 2 px hatch line (measured with `measure.py` width stats) and that stays legible at 375 px.

## 6. uniqueness loop: little-known, recent, would change the kit

dedupe: grepped `research/` for every name below; all are "new" unless marked.

| # | item | date / stars | licence | what to take | grade |
|---|---|---|---|---|---|
| 1 | `localai-org/kimodo.cpp` + `LocalAI-io` GGUF weights | 2026-08-22, 902 stars | Apache-2.0 port, model licences as section 3 | local text-to-motion on CPU/Vulkan with a GLB out; closes the Mixamo gap without a login | VERIFIED |
| 2 | `ArtyomITA/lfm-to-kimodo` | 2026-10-05, 0 stars | Apache-2.0 | 350M multilingual embedding + linear map replaces the 8B encoder (0.7 s vs 90-190 s per sentence); BVH out | VERIFIED (author numbers) |
| 3 | `intsuc/ardy-mini` HF Space | 2026-07-31, 4 likes | Apache-2.0 Space, composite model terms | ARDY real-time motion in the browser via WebGPU/ONNX with a three.js preview: a way to block walk timing for a beat before baking anything | VERIFIED |
| 4 | `cjauvin/esterhazy-3d` (walkable three.js "hand-coloured engraving") | 2026-09-27, 0 stars | none stated, read only | one post pass picks hatch direction from the depth gradient: horizontal where `abs(d/dy) >> abs(d/dx)` of 1/depth (ground, sky), diagonal on walls; three tone-gated layers; Laplacian of 1/depth for crease lines. A no-bake answer to "form-following direction" for our environment plate | VERIFIED (read `index.html` lines 1176-1230) |
| 5 | pixelmatch 8.0.0 `windowSize` | 2026-10-06 | ISC | regression test for boiling ink: count the worst 16x16 window, not total pixels | VERIFIED |
| 6 | `@pixiv/three-vrm-springbone` used on non-VRM bones | 3.5.5, 2026-07-09 | MIT | runtime coat secondary motion, no Wiggle bake | VERIFIED |
| 7 | Quaternius UAL1 v3.0 + UAL2 v2.2 | 2026-06-16 / 2026-09-28 | CC0 | free Mixamo-compatible walks with root-motion and in-place versions | VERIFIED |
| 8 | Google Fonts Libre Caslon Condensed / Caacupé One | 2026-09-28 / 2026-08-25 | OFL | display slot candidates | VERIFIED |
| 9 | three.js `webgpu_tsl_occlusion_dither` | 2026-10-01 | MIT | bayer16 mask in a camera cone; for future beats where the figure passes behind props | VERIFIED |
| 10 | `mrgbpjpy/datin-interactive-comic` ("DATIN - Ink & Shadow", R3F + GSAP + Blender, ink-mode toggle, one shared canvas for many panels) and `andreumassanet/planeteer` (MIT, whole Earth "in an inked comic style", outline pass) | 2026-10-08 / 2026-09-06, 0-1 stars | none / MIT | sibling projects confirming the one-canvas, many-panels design we already use; nothing new to copy beyond that | VERIFIED (READMEs only) |

searched and nothing usable: new hatching / woodcut / ink NPR libraries for three.js or TSL created after 2026-07-01 (GitHub repo search with 14 query variants incl. 描边, 素描, woodblock, engraving; npm search with 6 variants); Japanese / Chinese / Korean articles on three.js hatching in Aug-Oct 2026 (only general TSL guides, e.g. oflight.co.jp 2026-04-24); Awwwards SOTD Sept 2026 list (no comic / woodcut site with a tech note; Noho 2026-09-18 and Illoca 2026-09-04 pages have no tech write-up); three.js forum showcase (grass, Quake 3, TSL Graph; no NPR).

## 7. corrections to earlier files

| file / claim | correction | grade |
|---|---|---|
| SYNTHESIS 2 `story`: "Theatre.js core only at runtime" | Theatre.js repo last pushed 2024-08-14, `@theatre/core` 0.7.2 from 2024-05-19. Treat as unmaintained; our own `story.js` already replaces it | VERIFIED |
| r1/06 4: Kimodo "`TEXT_ENCODER_DEVICE=cpu` for small-VRAM GPUs" | true for VRAM (<3 GB) but the CPU encoder is Llama-3-8B (about 15 GB BF16), more than this laptop's 7 GB RAM. Use kimodo.cpp with a Q4_K encoder instead | VERIFIED |
| r1/06 4: Pebblous blog "~17 GB VRAM" for Kimodo | matches README for all-GPU; misleading without the CPU-encoder and cpp options | VERIFIED |
| C2PA as a check for which image model Codex used (#44369 method) | no longer works: since about 2026-10-05 the label is `ChatGPT / gpt-image` with no version (our files confirm) | VERIFIED |
| HANDOFF env: "Mixamo for walks (needs Adobe login)" as the only clean route | two no-login routes exist (section 3) | VERIFIED facts |

## 8. gaps

- Nothing in this file was run. kimodo.cpp build on this laptop (C++23, Vulkan on GTX 1650), its RAM peak, and SOMA-30 to MPFB-Mixamo retarget quality are UNVERIFIED.
- Output licence of Kimodo motions under the NVIDIA Open Model License was not read clause by clause; the kimodo.cpp README says use is "permitted by the model licence". LFM2.5 embedding licence (for lfm-to-kimodo) not checked.
- ARDY Mini: whether it can export a clip was not checked (no export mentioned in its README).
- Quaternius: exact clip names (is there a slow or tired walk) not checked; the free "Standard" tier holds only part of the clips.
- 100STYLE style list not checked for a trudge-like style.
- HN Algolia, GitHub and Parallel searches gave nothing for Aug-Oct 2026 Korean sources; Reddit not searched directly (blocked from this machine); X not searched.
- Awwwards Oct 2026 SOTD list beyond Oct 1 (Colonia Zacamil) not read.
- r187 is not released; its final PR list can still change before 2026-10-21.
- Whether the Codex desktop app (not the CLI) serves Images 2.5 on a ChatGPT login is still disputed in open issues; only the CLI source was read.
