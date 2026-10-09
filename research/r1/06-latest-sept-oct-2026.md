# L6 what is new as of 2026-10-09 (focus: Sept + Oct 2026)

user (verbatim): "also make sure u do the latest cutting edge stuff as well as off oct 9th 2026 cuz i lot came out this oct and sept"
lane done by the main session. grades: VERIFIED = primary source (GitHub API, vendor page, official docs) read by me; SECONDARY = third-party page; UNVERIFIED = snippet or claim not checked.

## 1. web stack (all VERIFIED by `gh api` on 2026-10-09 unless noted)

| item | latest | date | what matters for us |
|---|---|---|---|
| three.js | r186 | 2026-09-24 | `QuadMesh` skips MVP transforms (faster full-screen passes); `WebGLRenderer` can now `compile()` Node Materials; `SunLight` with cascaded shadows; TSL fixes incl. `rotate()` direction and `bitcast`; Line2NodeMaterial and ToonLightingModel touched. release notes saved in scratchpad, migration guide link in the notes |
| react-three-fiber | 9.8.1 stable, 10.0.0-alpha.5 | 2026-09-24 / 2026-09-08 | only matters if a future site is React |
| pmndrs/postprocessing | 6.39.5 | 2026-09-09 | GLSL post stack if we stay on WebGLRenderer |
| lenis | 1.3.26 | 2026-08-05 | smooth scroll |
| Tweakpane | 4.0.5 (last release 2024-11-03), repo pushed 2026-03-15, not archived | | stable but slow. fine for a debug panel. lil-gui pushed 2025-10-12, leva 0.10.1 2025-10-31 |
| WebGPU support | Chrome/Edge Linux since 144 (Intel) and **147 (NVIDIA on Wayland)**; Firefox Linux/Android still off in stable; Safari 26; caniuse about 87% global (Aug 2026) | Utsubo guide updated 2026-09-24 | SECONDARY (Utsubo cites gpuweb status page). this laptop: Brave 154 (`brave --version`), NVIDIA, Hyprland Wayland, so WebGPU should be on here. UNVERIFIED until we run it |

## 2. shader language: the one real decision this lane raised

| option | for | against |
|---|---|---|
| GLSL on WebGLRenderer (what Santioni does) | their decoded shader maps 1:1; every hatch tutorial so far is GLSL; works everywhere WebGL2 runs | dead end long term: three.js new features land in the node/TSL system first |
| TSL on WebGPURenderer with automatic WebGL2 fallback | one codebase for both backends (Utsubo IVRESS, FWA SOTM May 2026); Still (Codrops 2026-09-09) and the custom cursor-trail tutorial (Codrops 2026-09-24) are both TSL; r186 keeps fixing TSL | fewer NPR examples; async init; post stack differs; headless testing on this laptop unknown |

recommendation (candidate, tested in slice 1 S1): write the hatch material in **TSL**, run it on both backends, compare against a 20-line GLSL version of the same math. keep whichever passes the side-by-side. confidence 12/20.

## 3. Codrops, Sept 2026 (VERIFIED from the all-articles listing)

| date | article | why it matters |
|---|---|---|
| 09-09 | Still: From Akira to Ink Wash (WebGPU, TSL) | woodblock toon in TSL (already in 02) |
| 09-10 | Inside the first Three.js Conference in Paris | community moment, talk list worth a later read |
| 09-14 | Inside Resn's digital experiences | studio process |
| 09-19 | Interactive crumpled paper with Houdini VAT + three.js | VAT = baked simulation played on GPU; same family as a crumble/shatter transition |
| 09-24 | Custom-shaped cursor trail with three.js + TSL (WebGPU) | **direct lead for the Santioni hand-ink trail**, in TSL |
| 09-28 | Wide: open-source grid experiment with optional WebGL shader (BL/S) | layout + shader template |
| 09-29 | The Drive: Resident Evil scroll concept (Webflow x GSAP x CodeTV) | dark scroll storytelling |
| 07-08 | Ten Years Away: interactive comic for Studio375 (scroll-driven, WebGL) | **closest sibling not in 02**: printed comic to WebGL |
| 07-01 | OFF+BRAND: Tsitsipas digital character, photogrammetry to rig to WebGL | character pipeline write-up |

## 4. art and character pipeline tools

| item | date | status | grade |
|---|---|---|---|
| ChatGPT Images 2.5 | 2026-09-08 | OpenAI's new image model, plus two new API models | VERIFIED (openai.com page title + date). API model names "Flare" / "Sunburst" from a reseller page: UNVERIFIED |
| gpt-image-2 | 2026-04-21 | API model, snapshot `gpt-image-2-2026-04-21`; Codex app image gen on ChatGPT login since Apr 2026 | VERIFIED (OpenAI docs). which model Codex's built-in tool uses today: UNVERIFIED |
| Blender 5.2 LTS | 2026-07-14, 5.2.2 on 2026-09-15 | LTS to July 2028; Grease Pencil new fill algorithm + line material settings | VERIFIED (blender.org) |
| Blender 5.3 | alpha until 2026-09-30, release planned Nov 2026 | | VERIFIED (dev docs / roadmap) |
| Blender 5.1 Raycast shader node | 2026-03-17 | "enables NPR stylization integrated with scene shading" | VERIFIED (release notes via releasebot) |
| Blender NPR project | roadmap 2026-01-30: "this is the year NPR will shine brighter ... ready for development" | not shipped as of 5.2 as far as I saw | VERIFIED (roadmap); shipped state UNVERIFIED |
| NVIDIA Kimodo text-to-motion | first release 2026-03-16, v1.1 2026-04-10, ARDY real-time 2026-07-10 | code Apache-2.0, SOMA/G1 models under NVIDIA Open Model License; `TEXT_ENCODER_DEVICE=cpu` for small-VRAM GPUs | VERIFIED (GitHub README). runs on a 4 GB GTX 1650: UNVERIFIED |
| Animcraft 6.0 (AI skinning + Kimodo) | 2026-09-14 | commercial | SECONDARY (digitalproduction.com) |
| TRELLIS.2 (Microsoft) | 2025-12-16 | open, MIT, 4B, image-to-3D with PBR, GLB | SECONDARY (cinevva timeline 2026-09-06). too big for this laptop: UNVERIFIED |
| Meshy 7 | 2026-08-12 | hosted, download on Pro+ | SECONDARY |
| Hyper3D WorldGen (single image to editable 3D scene) | 2026-09-09 | hosted | SECONDARY (PR Newswire) |
| Hunyuan3D 3.x | 3.0 Sep 2025, 3.1 early 2026 | hosted only; fal.ai Oct 2026: $0.225 geometry-only, $0.375 textured, $0.45 low-poly per run | SECONDARY (wireflow 2026-10-01) |
| Mixamo | unchanged | still free, biped only, no real update in years | SECONDARY (Meshy blog 2026-09-16, a competitor) |

## 5. what changes in our plan

1. S1 tests TSL vs GLSL for the hatch material (section 2), instead of assuming GLSL.
2. hand-ink trail slice starts from the Codrops 2026-09-24 TSL cursor-trail tutorial.
3. character route candidate for S3 on this laptop:
   codex image_gen turnaround sheet → hosted image-to-3D (Hunyuan3D v3 on fal, or TRELLIS.2 hosted) → Blender 5.2 LTS cleanup + AO bake → Mixamo walk (or Kimodo for custom motion, local test needed) → Wiggle 2 on cloth → glTF.
   for our flat-ink look, geometry matters more than textures, so the geometry-only $0.225 run is likely enough. candidate.
4. read "Ten Years Away" (Codrops 2026-07-08) as a second sibling before slice 2.

## gaps

- Awwwards SOTM Sept 2026 not found in this pass.
- did not read the r186 migration guide line by line.
- 3D-gen dates come from a third-party timeline; vendor pages not opened.

## correction (2026-10-09, from r2/LIE-HUNT.md #6)
- GPT-Image-2.5 Flare and Sunburst: names now CONFIRMED on openai.com (API ids `gpt-image-2.5-flare`, `gpt-image-2.5-sunburst`). the launch post says Images 2.5 rolls out to Codex users, but the Codex doc dated 2026-10-06 still says built-in image generation uses `gpt-image-2`, and openai/codex#43965 (no model field) is open. treat Codex image_gen as gpt-image-2 unless proven otherwise.
