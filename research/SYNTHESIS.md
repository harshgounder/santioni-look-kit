# SYNTHESIS, santioni look kit research (2026-10-09)

Built only from the reviewed notes in this folder. Every line points to its source file. Anything without a test on this laptop is tagged **candidate**.

Sources: `decode-01-character-shader.md`, `r1/01..06`, `r2/D1..D7`, `r2/deep/D5..D7`, `r2/LIE-HUNT.md`, `r2/UNIQUENESS.md`.

## 1. what Santioni is, mechanism by mechanism

```
┌ engine ────── Active Theory Hydra 1.1.20, WebGL, UIL live-tuning file (3,612 keys)           r1/01, PLAN
├ look ──────── character: N.L + wobbly line texture inside the threshold + baked AO, 3 bands  decode-01
│               (black / tan #B09C76 / white), backfaces black = outline, lines boil at 8 fps
│               frame: parabola vignette - stepped noise -> aastep(0.4)                         decode-01
│               final pass: 10% multiplied blue-noise paper grain, scrolled with the page       D5 review
├ art ───────── measured: paper #F3F3F3 on screen, ink #111-#1A1A1B, one hatch direction,       D5
│               2 px lines at 4-4.5 px spacing, width carries tone, 85-91% of black is solid,
│               3 colour regimes (ink only / small accent / full colour ground), no crosshatch
├ story ─────── references -> script -> Midjourney+sketch storyboard -> character -> shader +   r1/01
│               comic frames + walk-cycle MVP -> 3 hero moments get the interaction budget
├ character ─── Blender + Mixamo "trudge" rig + Wiggle 2 for the robe                           r1/01 (LBB clip)
├ sound / VO ── one Web Audio graph, 15 loops ridden by gain on scroll progress, cursor         UNIQUENESS
│               stereo pan, VO queue waits for scroll idle (delta<0.6 for 100 ms), word
│               karaoke in the MSDF caption shader from all_timestamps.json, human VO
├ quality ───── GPU tier table for DPR/MSAA, fluid sim off on tier 0                            UNIQUENESS
└ weak spots ── no reduced motion, zoom disabled, no h1, yes/no age gate, no iOS audioSession   UNIQUENESS, r1/04
```

## 2. what the kit should be (candidate architecture)

| module | what goes in | built from | confidence 0-20 |
|---|---|---|---|
| `look/hatch` | Santioni recipe (lines inside the threshold, AO, 3 bands, 8 fps boil) + upgrades: real boil (3-4 looping states, per-stroke seeds), constant screen-size spacing with self-similar levels, form-following direction from a baked attribute, stripe AA against shimmer | decode-01, D3 ranked list, D7 (Imagire +48 instr.), LIE-HUNT #1 | 15 |
| `look/outline` | inverted hull with smoothed normals (baked to UV1 or `_` attribute), vertex-painted width; optional depth+normal Sobel post pass boiling at ~11 fps for inner lines; SDF inner lines for drawn detail | D3, D6 (XIV, AleFeng), D7 (Zhihu SDF, Endfield) | 15 |
| `look/frame+paper` | rough ink frame shader, scrolled blue-noise multiply for paper grain, neutral paper | decode-01, D5 review | 17 |
| `panels` | (a) inset panels = second-camera renders into a render target, rate-limited; (b) layered illustration panels that pop into 3D with perspective correction | D6 (XIV), D7 (Pokémon TCG Pocket) | 13 |
| `text` | MSDF captions with a per-glyph word-time attribute (karaoke); Slug for in-world titles seen at angles | UNIQUENESS (three-msdf-text-utils, Slug free since 2026-03-17) | 13 |
| `story` | one scroll-progress timeline 0..1 (一镜到底 / HONKA pattern), native scroll kept, GSAP 3.15 + ScrollTrigger; Theatre.js **core** only at runtime (studio is AGPL) | D7, deep/D7, UNIQUENESS, r1/04 | 15 |
| `audio` | Web Audio graph, stems with gain curves on progress, VO queue on scroll idle, `navigator.audioSession.type="playback"` behind a check, mute toggle first in tab order | UNIQUENESS | 14 |
| `quality` | `@pmndrs/detect-gpu` tiers mapped to Santioni's DPR/MSAA table, runtime DPR step-down, whole-tab budget under iOS 2 GB, few wasm workers on iOS | UNIQUENESS, r1/04 | 14 |
| `access+legal` | build-time DOM text mirror + WebVTT from the same timestamps, reduced-motion still panels, zoom allowed, age gate with DOB mode and yes/no mode per market | UNIQUENESS, r1/04 | 16 |
| `art` | art bible = D5 measured rules A1-A12; acceptance gate = D5 classifier (reject grey > 6%, any crossing hatch, shares off-band); Codex prompt pattern; SVG engraver (tone -> ETF field -> streamlines + width modulation -> vpype-js) | D5, D4, deep/D5 | 14 |
| `pipeline` | Blender 5.2 LTS: bake AO / curvature to `_`-prefixed attributes, export with explicit flags, Wiggle 2 RTX baked to keys, Mixamo (raw files never in a public repo), gltf-transform meshopt/KTX2 | D6, LIE-HUNT #2-#4, r1/05 | 12 (nothing tested yet) |
| `tooling` | debug query flags per subsystem (Santioni pattern), Tweakpane with JSON presets, visual checks with screenshots of the canvas (agent-browser diff or our Brave audit) | UNIQUENESS, D1, D2 | 15 |

## 3. decisions the research settled

| question | answer | source |
|---|---|---|
| one scene at a time or phase by phase | one scene at a time; Active Theory built shader + frames + walk cycle first as the MVP | r1/01 |
| crosshatch? | no, Santioni has none; default 0 | D5 |
| how much spot colour at the reveal | small saturated accent (3-6%); area jumps one beat later as a colour ground | D5 |
| paper colour | white in the material, grain in the final pass; reads #F3F3F3 | D5 review |
| GLSL or TSL | separate code paths (WebGPURenderer cannot run ShaderMaterial); every working reference (three-anime-style, XIV, our decode) is GLSL; no TSL NPR library exists | deep/D6 review, D6 |
| AI images | Codex built-in image_gen = gpt-image-2 (doc 2026-10-06); for concepts and boards, not final ink | LIE-HUNT #6, r1/01 |
| local AI 3D / rigging | out on a 4 GB GPU (UniRig 8 GB, SkinTokens 14 GB); hosted or Mixamo | D6 |
| fonts | Charles Rosie is a $24 webfont; free lookalikes listed (OFL / Fontshare) | UNIQUENESS |

## 4. still open (to settle by testing, not reading)

| question | how to settle | where |
|---|---|---|
| GLSL vs TSL for the hatch material | same hatch math in both, A/B on this laptop (Brave 154, NVIDIA 615.71, Wayland: WebGPU should be on) | slice 1 / S1 |
| `_` attribute round trip Blender -> three.js | export one baked attribute, read `_name` in a shader | slice 1 / S3 |
| Codex prompt pattern quality | 3 images, measured with the D5 classifier | art step in slice 1 |
| does headless Brave render WebGL here | one smoke-test page, screenshot not black | S1 first step |

## 5. licence traps to remember

Shadertoy without a header = CC BY-NC-SA 3.0 (no commercial). XIV, Kaizen, hand-painting, inktober-2025: no licence, read only. Theatre.js studio AGPL-3.0. GSAP free licence bans GSAP-based visual builders that compete with Webflow. Krea 2 outputs commercial only under USD 1M revenue. FLUX.2 dev / klein 9B non-commercial. Mixamo raw files never redistributed. Dither3D MPL-2.0 (file-level copyleft). Santioni's own code and assets: reference only.

## 6. what was not covered (honest list)

Localisation, cookie consent, retailer module, audio loudness spec, real-device QA matrix (UNIQUENESS 11.7). No real iPhone test. CEDiL slides behind login. Expressive 2026 program not found. Nothing in this file has been built or run yet, except the D5 frame measurements and the one Codex test image.
