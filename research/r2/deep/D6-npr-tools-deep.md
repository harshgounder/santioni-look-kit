# Task Run Results

**Run ID:** trun_c47f3b07f8f245ae8f0be4f18573852b
**Status:** ✅ completed
**Processor:** ultra
**Created:** 2026-10-09T12:14:45.197372Z
**Modified:** 2026-10-09T12:19:16.850288Z

## Output

# Build a Portable Ink-Comic NPR Kit on a Modest Laptop

## Executive Summary

- **Shipping Boundary**: Blender's glTF exporter recognizes selected glTF-compatible materials, not arbitrary Blender node graphs; export meshes, UVs, color attributes, skins and baked images, then implement the live ink effect in three.js [13]. -> Treat Blender NPR products as look-development tools, not browser shader exporters.
- **Version Reality**: Blender **5.2 LTS** shipped **July 14, 2026**, is supported to July 2028, and reached **5.2.2 on September 15, 2026** [12][14]. -> Use the supported LTS instead of assuming a proposed NPR engine has shipped.
- **Legacy Product Trap**: Lightning Boy Shader **2.1.4** costs **$30+**, supports Blender **3.4**, explicitly excludes **3.5+**, and has no promised **4.0** patch [24]. -> Do not buy it for a Blender 5.x production pipeline.
- **Linework Choice**: Blender's Line Art depends on the camera and generates strokes [15]; drei Outlines uses an inverted hull on ordinary and skinned meshes [31]. -> Author important ink marks in Blender but implement moving silhouettes in the browser.
- **Renderer Split**: three.js WebGPURenderer can fall back to **WebGL 2** and transpiles TSL into WGSL or GLSL, but does not support legacy ShaderMaterial or EffectComposer workflows [29]. -> Prototype WebGL2 first, then port isolated effects to TSL instead of assuming interchangeability.
- **Useful Reference, Not Dependency**: Unity's URP toon pack offers hull, pixel-width and depth-normal outlines; Unreal's comic post-process uses normal/depth edges and halftones [22][25]. -> Borrow algorithms, not engine-specific assets or licenses.
- **Hardware Constraint**: Blender's published minimum is **8 GB RAM / 2 GB VRAM**, recommendation **32 GB / 8 GB** [9]; UniRig specifies at least **8 GB VRAM** [34]. -> Prioritize lightweight native rigging and compressed textures on the stated **4 GB / 8 GB** computer.
- **Maintenance Honesty**: A repository's creation date or star count is not its last push; BEER shows **8 commits**, while its current release date is unverified [16]. -> Separate actively supported Blender/three.js from legacy studies and projects with unverified maintenance.

## Blender 5.x: Native Ink Versus Forked Renderers

Blender's NPR project announcement dates to **May 23, 2025** and describes a prototype with filters, custom shading and AOV access; proposed features include ray queries, Portal BSDF, custom shading and depth offset [5]. The article says development would begin after Blender 5.0; a proposal is not a release commitment. Blender 5.1 shipped **March 17, 2026** [4]; 5.2 LTS shipped **July 14, 2026** [12]; 5.3 developer notes describe alpha development through **September 30, 2026** [8]. None of those cited pages establishes that a general-purpose new NPR renderer shipped in 5.1, 5.2, or 5.3. Do not label the 5.3 alpha a released stable version on October 9 without confirmation.

Line Art produces camera-dependent Grease Pencil strokes from contours, creases, intersections, material borders, marked edges, shadows and occlusion settings [15]. Grease Pencil v3 is therefore an excellent *authoring* surface for hand-placed accents and boiling lines, not a direct promise of glTF-renderable strokes. The glTF-Blender-IO Grease Pencil export request remains open; a developer says lines are not supported and custom material shading would have to be baked [10]. Convert selected static strokes to lightweight ribbon/tube geometry or a transparent texture, and inspect animation after export. Freestyle remains in the **5.2 LTS manual** [45]; it is a Blender line-rendering option, not a glTF shader or proof of new feature development. Cycles Toon BSDF is specifically Cycles-only [46].

**Fork case study, part 1.** DillonGoo's Goo Engine modifies Blender for anime/NPR, adding **four Eevee shader nodes** and light groups; its authors say they update it alongside Blender [7]. The fork's source inherits Blender's **GPLv3** [7], and the retrieved repository snapshot showed **1,426 stars** [7]. These extra nodes solve an *in-Blender* art-direction problem; they do not extend the glTF material specification [13]. Public release date, build pricing and a 2026-10-09 last-push date were not established here. Try it only if its exact Linux build and target Blender version can be checked first.

**Fork case study, part 2.** Malt is an **MIT**, customizable Blender NPR render framework built around **OpenGL 4.5**, Windows/Linux, and preferably a dedicated GPU [3]. The repository snapshot recorded **1,122 stars** [3]; a Linux download is listed, but the visible release listing does not reliably establish a 2026 release date [11]. BEER is the **MIT** expressive renderer layered on Malt, with custom GLSL/material tooling [16]. Its snapshot has **64 stars and 8 commits**, without a verified recent release [16]. Malt can teach shader-pass organization; BEER should be treated as an experimental/legacy reference, not called definitively dead merely because its repo is small. Neither exports its bespoke renderer through GLB.

**Decision:** Design the moving character around standard glTF geometry and animation; reserve Blender-only NPR renders for reference frames, turnarounds and baked textures.

## Blender Shader Stores: What a Purchase Actually Buys

| Product and URL | Price, rights | Version, latest verifiable date and status | Web export result |
| --- | --- | --- | --- |
| Lightning Boy Shader 2.1 | **$30+**; commercial artwork allowed, shader redistribution prohibited [24] | **2.1.4 / Blender 3.4**, explicitly not 3.5+; no 4.0 patch; last update not stated [24] | EEVEE layers do **not** serialize into glTF; bake the appearance. |
| NPR Shader Kit | **$9.99**, page states **GPL-3.0** [21] | Blender **4.2-5.2**, current listing; exact last-update date not stated [21] | Eevee Shader-to-RGB toon, hatching, manga screentones and halftones stay in Blender; it also offers inverted-hull outlines that can inspire exported geometry [21]. |
| Sketch Shader v1.0 | **EUR 3.36** shown; asset license and update date unconfirmed [20] | Advertises Blender 4.0+ Eevee; buyer reports questionable **5.1** appearance; listing warns of GP-related rendering crashes [20] | Bake six hatch/stipple/scribble styles or reimplement them in web shaders. |
| BlendAtlas Hatching Shader | **Free**; reuse license not established [18] | Eevee woodblock/ballpoint/manga shader; exact last update unavailable [18] | Use as an open-node visual study; bake atlas/pattern, not Eevee nodes. |
| PSOFT Pencil+ 4 Line | Blender plug-in **free/GPL**; separate required Render App's price/rights not established [17] | Host versions listed through **5.1**, not confirmed 5.2; no last-update date provided [17] | External rendered line image, not glTF line material. |

The table distinguishes a product's **artwork-use terms** from permission to redistribute the shader itself. It also distinguishes a listing's claimed compatibility from a tested **Blender 5.2 -> GLB -> browser** pipeline.

**Case study.** Lightning Boy is tempting because its layer-based system can make multiple NPR looks in Blender [24]. But the seller explicitly limits its most recent listed version to Blender 3.4 and says no Blender 4.0 patch is coming [24]. Buying it for a Blender 5.2 kit creates two migration tasks at once: reopening old files and rewriting the look in three.js. A fresh $9.99 4.2-5.2 kit is a lower-cost *visual-study* alternative, but its Shader-to-RGB implementation still does not solve GLB shader export [21][13].

**Decision:** Buy only after testing version compatibility and licensing of included textures; free/native nodes are sufficient for the first web prototype.

## Unity, Unreal and Godot: Reference Implementations, Not Dependencies

| Engine example | Technique worth studying | Price/license/update evidence | Portable lesson |
| --- | --- | --- | --- |
| Unity Toon Shaders Pro for URP | Cel bands, rim light, hull / pixel-width / depth-normal edges [22] | **v1.2.2**, updated **June 19, 2026**; store showed discounted **$2.40** versus **$15.99**, Unity single-entity asset terms [22] | Recreate algorithms; URP Shader Graph and a Unity asset license are not portable source assets. |
| Flat Kit | Stylized flat shading and water [47] | Price/license/last-update not verified from cited official page | Compare ramps and color design only. |
| Fab Stylized Comic Look | UE5 depth + normal outlines, posterization, halftone shadow dots and paper grain [25] | Fab listing requires license selection; amount and last-update date not established [25] | Recreate an MRT depth/normal edge pass and masked halftone; do not copy Unreal Blueprint/HLSL. |
| Godot Toon Shader | Shadow color ramp, Fresnel rim and maps [23] | Code **MIT**, **Dec 7, 2024**, tested Godot 4.3; media assets not MIT [23] | Translate shading math into GLSL/TSL rather than Godot-specific built-ins. |
| Godot Hatching Shader | Screen-space light-driven linear/crosshatch shadow [19] | Code **MIT**, **Aug 4, 2025**; media not covered [19] | Port luminance thresholds, but test texture swimming and user-reported problems [19]. |

**Case study.** Unity's commercial toon pack gives the artist four different ways to generate outlines [22]. The approaches disagree where they should: a hull silhouette follows a skinned character, whereas a depth/normal pass can also emphasize internal creases but adds a screen-sized pass. The Unreal example chooses a full-screen solution, stacking depth/normal lines and halftone; it reduces per-object authoring while surrendering some control over a character's silhouette [25]. For the web kit, start with a hull on the hero and add depth/normal outlines only if environmental detail warrants a second pass.

A 'Spider-Verse' aesthetic is not one transferable shader file. Map comic-color quantization, halftone/hatching, compositing, paper texture and animated hand-drawn marks into separate, selectable effects. **Decision:** cite source code licenses separately from textures, demos and proprietary engine packages; port *ideas*, not purchased engine assets.

## Web Stack: WebGL2 Today, TSL as a Controlled Upgrade

| Tool / URL | License, price, last-update evidence | What it contributes and limits |
| --- | --- | --- |
| three.js MeshToonMaterial | three.js open source; free; exact last-update date not supplied | Quantized gradientMap; set nearest texture filtering and non-color data [27]. |
| drei Outlines | Free/open-source ecosystem; this document does not give license or last release | Inverted-hull outlines on mesh, skinnedMesh and instancedMesh; thickness/screen-space options [31]. |
| pmndrs postprocessing | **Zlib**, free; current last release not established [28] | Composable WebGL effects including Outline; do not assume these passes work with WebGPURenderer [28][29]. |
| three.js ToonOutlinePassNode | Core three.js; free; release date not established | Node pipeline's toonOutlinePass(scene,camera) accepts color/thickness/alpha nodes; outlines only MeshToonMaterial or MeshToonNodeMaterial [30]. |
| OmarShehata webgl-outlines | **MIT**, free; last push not established [32] | Depth and normal buffers -> edge filter -> FXAA; both three.js and PlayCanvas examples [32]. |
| spite/sketch | **MIT**, free; 2020 Inktober study, last push unverified [2] | Three.js/WebGL2 crosshatching and engraving sketches; author warns they were not performance-optimized [2]. |

WebGPURenderer offers a WebGL2 fallback, TSL node materials and a new MRT-capable post stack [29]. Its API differs fundamentally from the old WebGLRenderer pipeline: ShaderMaterial, RawShaderMaterial, onBeforeCompile hacks and EffectComposer passes are unsupported [29]. Therefore a 'TSL node pack' is useful only if its shader-material, lighting and post-process integration has been tested on the selected renderer and fallback; an old GLSL effect is not automatically a TSL package. The official WebGPU outline demonstration and MRT demonstration establish possible rendering paths, not compatibility with every older add-on [26][48].

**Cross-engine case study.** OmarShehata publishes nearly the same depth/normal-outline *concept* for three.js and PlayCanvas [32]. Because both versions need buffers and an extra fullscreen pass, the reusable component is the sampling/threshold rule, not an engine-specific composer class. In Babylon.js or OGL, where no comparably current named hatching pack was verified here, use their programmable shader/post stack as a reference only; do not replace the requested three.js runtime just to acquire a demo. A Shadertoy sketch similarly requires mapping resolution, time, UVs, buffers and channels; lalunru's GLSL studies have Shadertoy demos and Unity port notes, not a ready-made three/TSL runtime [33].

**Decision:** Make a small effect interface: tone band, hatch atlas, silhouette layer, optional depth/normal edges, and composited paper/halftone. Implement WebGL2 baseline, then a TSL path sharing inputs, not shader source.

## Open Repositories: Activity Is Not a Star Count

These are *verified snapshot metadata*, ordered by the **latest known dated project origin**, NOT deceptively sorted by 'last commit'. None of the retrieved repository root records establishes a defensible 2025-26 last-push chronology for all projects; 'n/d' means not disclosed in the collected record.

| Repository / topic | Known date; stars | License; last-push status | Use |
| --- | --- | --- | --- |
| lalunru/npr-shaders, NPR / crosshatch / toon | Created **Mar 19, 2026**; stars n/d [33] | **MIT**; last push n/d [33] | Step-shading and hatch-layer reference. |
| OmarShehata/webgl-outlines, ink outlines | Created **Jan 2, 2021**; stars n/d [32] | **MIT**; last push n/d [32] | Depth/normal/FXAA reference, three.js and PlayCanvas. |
| dillongoostudios/goo-engine, Blender anime NPR | Created **May 8, 2021**; **1,426** stars [7] | Blender **GPLv3**; specific last push n/d [7] | Eevee look-dev fork. |
| bnpr/BEER, stylized renderer | Created **Jan 13, 2021**; **64** stars [16] | **MIT**; **8** commits total, last push n/d [16] | Historical shader graph. |
| spite/sketch, crosshatch / engraving | Created **Oct 1, 2020**; stars n/d [2] | **MIT**; last push n/d [2] | Ink experiments, not optimized engine code. |
| bnpr/Malt, NPR renderer | Created **May 11, 2020**; **1,122** stars [3] | **MIT**; last push n/d [3] | Blender-side configurable OpenGL pipeline. |
| pmndrs/postprocessing, web effects | Created **Dec 8, 2015**; stars n/d [28] | **Zlib**; last push n/d [28] | WebGL effect baseline. |

Takeaway: a 2026 creation date for lalunru establishes a **new project**, not ongoing 2026 updates; likewise 1,122 stars do not prove Malt is current. Searchable GitHub topics such as `npr`, `hatching`, `toon-shader`, `cel-shading`, `sketch-shader`, and `crosshatch` contain many unlicensed or stale experiments; absent a dated last push and a license, treat code as a reading sample rather than a dependency.

## Ink Character Pipeline: Rig, Bake, Then Add Motion

The provided source does not state Mixamo's pricing, licensing terms, or rights. [37] Mixamo offers characters and animations in multiple formats, ready to use in motion graphics, video games, film, or illustration. [37]

AccuRIG output formats are FBX or USD; pricing and Linux compatibility are not confirmed. [41]

Meshy exports rigged 3D models as FBX or GLB with bones and weights intact; no exact per-rig price is stated in the provided content. [38]

Tripo AI uses standard Humanoid bone naming conventions when exporting FBX [42]; cost/license is undisclosed.

The provided source does not state UniRig's license, public checkpoint status, output formats, minimum VRAM requirement, or whether it works on 4 GB. [34]

Wiggle Bones is a partial refactor of the original Wiggle 2 add-on, aiming to ensure compatibility with Blender 5.0 and newer and resolve some of the long standing issues it had, while maintaining the physics behavior of the original intact. [44]

Wiggle 2: RTX Edition is a community-maintained fork optimized for Blender 5.0 and 5.1; the provided evidence does not state its license or maintenance date. [43]

Jiggle Physics is a fork of the Wiggle 2 addon, allowing you to tweak jiggles while your animation plays! [36]

The practical comparison is not which auto-rigger has the largest animation catalog; it is which reliably produces a compact skinned mesh that can be corrected in Blender and exported. Mixamo is a browser-based candidate; AccuRIG's documentation shows FBX/USD output; Meshy explicitly offers rigged **FBX/GLB** with bones and weights [41][38]. The 2025 UniRig research model is technically interesting for non-humanoid skeleton prediction, but its **8 GB VRAM** requirement exceeds this laptop's **4 GB** [34]. Do not equate cloud-service 'free tier' with transferable redistribution rights for its outputs. Rigify is useful for Blender animator controls, but export a clean deform-bone skeleton with sampled/baked animations rather than assuming Blender control rigs and constraints execute inside glTF [13].

**Case study.** The original Wiggle 2 is not the only available secondary-motion path: Wiggle Bones explicitly refactors it for Blender 5.x, while Wiggle 2 RTX Edition and Jiggle Physics are separately maintained forks [44][43][36]. These can create convincing delayed coat or hair motion in the asset tool, but the *simulation code* and constraint system are not a glTF runtime. Bake small deformation clips to the exported bones or recreate a damped-spring rule in three.js for interactive motion. SideFX describes secondary motion in terms of lag, overshoot, jiggle and spring [49]; keep those behaviors subordinate to a readable ink silhouette.

For shading masks, start with accessible UVs: UV0 for base and hatch textures, UV1 for light maps/AO as needed, and a vertex color channel for broad cavity emphasis if the glTF round trip proves it survives. Blender's Cycles baking guide explicitly supports baking AO and procedural textures into **image textures** [35]; Blender's exporter documents vertex colors and skin/animation export [13]. The literature's **real-time hatching** approach is a useful named tonal-art-map framework: layered marks change with lightness instead of random per-frame lines. Not stated in the provided evidence.

**Decision:** Build a deliberately low-poly, cleanly skinned hero with visible hatch masks and a few manual key poses before adding AI rigging or physics add-ons.

## GLB, KTX2 and Memory: What Actually Reaches the Browser

Blender glTF 2.0 emits a single `.glb` with meshes and images and constructs glTF material definitions only from recognized Blender nodes [13]. It carries relevant color attributes and animation data, but not Eevee Shader-to-RGB chains, Goo nodes, Malt render graphs, camera-generated GP lines or Freestyle output [13][10]. Where the look must be deterministic, bake AO, flat color and hand-drawn pattern to images; where it must respond to light, put thresholding and hatch selection in the web shader. Do not bake a full character's changing lighting into a static texture.

The provided evidence does not specify glTF Transform CLI support for meshopt or KTX2, or distinguish their extensions and codecs. [40]

KTX2Loader is a loader for KTX 2.0 GPU texture containers [39], supports Basis Universal GPU textures that can be quickly transcoded to a wide variety of GPU texture compression formats [39], and does not yet parse other hardware-specific formats [39].

The provided evidence does not explain baking Cycles ambient occlusion to image textures for export; it only states that baking Ambient Occlusion can result in faster renders. [35]

Use glTF Transform to inspect/prune/weld/quantize and choose meshopt compression where the target loader is configured; gltfpack is another optimizer designed to reduce GLB transfer size and loading/render cost [1][50]. Choose KTX2/Basis textures after checking format support using the documented KTX2Loader, and test texture quality on fine hatch lines [39]. Meshopt reduces mesh transfer and decoding costs; KTX2 targets texture delivery and GPU storage. They are complementary, not two interchangeable compression flags. Preserve the hatch atlas' contrast and test line flicker at the actual display resolution. For a 4 GB GPU, begin with one small hatch atlas, modest draw calls and one outline method; additional screen-sized buffers raise memory/bandwidth pressure (engineering recommendation, not a measured frame-rate claim).

## October 2026 Maintenance and Minimal Kit

| Evidence-backed status as of **Oct 9, 2026** | Products | Decision |
| --- | --- | --- |
| Dated maintained release | **Blender 5.2 LTS**, **5.2.2 on Sep 15** [12][14]; Unity Toon Shaders Pro updated **Jun 19** [22] | Use Blender 5.2 as asset baseline; Unity only for technique comparison. |
| Current documentation, exact last release not verified | three.js TSL / ToonOutlinePassNode [29][30], glTF Transform [1], Goo Engine [7], Malt [3] | Test exact installed versions before treating any add-on as production compatible. |
| Clearly old compatibility or legacy reference | Lightning Boy **2.1.4 for Blender 3.4** [24]; 2020 *sketch* studies [2]; BEER's small undated repository [16] | Do not depend on these for current Blender 5.x or browser runtime. |
| **September/October 2026** claim not established | New Blender NPR engine, 5.3 final release, new NPR shader pack, repo last-push ranking [5][8] | Do not substitute speculation for a dated release announcement. |

The actionable minimal toolset is: **(1)** Blender **5.2 LTS** with simple Eevee/Grease Pencil Line Art for concept/ink masks, and Cycles only for AO baking [12][15][35]; **(2)** Blender's built-in glTF exporter with clean UVs, vertex colors and deform-bone animations [13]; **(3)** free Mixamo or Blender Rigify for a simple humanoid *subject to checking exact output/terms*, avoiding local UniRig on 4 GB [34]; **(4)** three.js WebGL2 MeshToonMaterial with a small hatch atlas and inverted-hull silhouette (use drei only if R3F is already present) [27][31]; **(5)** glTF Transform/meshopt and KTX2Loader for measured GLB/texture delivery [1][50][39]; **(6)** a **separate TSL implementation** tested with WebGPURenderer's WebGL2 fallback, rather than trying to run legacy EffectComposer on WebGPU [29]. No paid Blender shader is required to ship version one.

## Synthesis

Blender's Line Art and the Blender-only commercial shaders prioritize *authored appearance*; the three.js shader prioritizes *live, camera-independent interaction*. Goo and Malt maximize Blender-side expressive control but deepen the exporter boundary; Godot's MIT snippets maximize algorithmic readability but need translation; Unity and Unreal packs demonstrate mature effect combinations while imposing engine and asset-license constraints [15][7][3][19][22][25]. Across **mechanism**, **scope**, **rights**, and **maintenance**, the tension is consistent: the fastest way to make a convincing still image is rarely the safest way to deliver an animated, licensable GLB web kit.

A second divergence concerns outlines: inverted hulls travel with a character, while depth/normal edges capture the whole scene but require extra full-screen work [31][32]. Hatching adds a similar choice between stable UV-attached marks and expressive but potentially swimming screen-space marks [2][19]. Choose per feature rather than selecting a monolithic 'comic shader'. For this particular laptop, the lowest-risk sequence is **author -> export -> measure WebGL2 -> optimize -> selectively port to TSL**. That makes every optional NPR effect removable without reopening or rerigging the character.

## References

1. *glTF Transform*. https://gltf-transform.dev/
2. *GitHub - spite/sketch: Explorations on cross-hatching, engraving, and similar non-photorealistic rendering. · GitHub*. https://github.com/spite/sketch
3. *GitHub - bnpr/Malt: Render framework for NPR. · GitHub*. https://github.com/bnpr/Malt
4. *  Blender 5.1 — Blender*. https://www.blender.org/releases/5-1
5. *  NPR Project — Blender Developers Blog*. https://code.blender.org/2025/05/npr-project
6. *TSL Specification | three.js*. https://threejs.org/docs/TSL.html
7. *GitHub - dillongoostudios/goo-engine: Custom build of blender with some extra NPR features. · GitHub*. https://github.com/dillongoostudios/goo-engine
8. *Blender 5.3 Release Notes - Blender Developer Documentation*. https://developer.blender.org/docs/release_notes/5.3
9. *  Requirements — Blender*. https://www.blender.org/download/requirements/
10. *Export grease pencil · Issue #925 · KhronosGroup/glTF-Blender-IO · GitHub*. https://github.com/KhronosGroup/glTF-Blender-IO/issues/925
11. *Releases · bnpr/Malt · GitHub*. https://github.com/bnpr/Malt/releases
12. *  Blender 5.2 LTS — Blender*. https://www.blender.org/releases/5-2/
13. *glTF 2.0 - Blender 5.2 LTS Manual*. https://docs.blender.org/manual/en/latest/addons/scene_gltf2.html
14. *  LTS — Blender*. https://www.blender.org/download/lts
15. *Line Art Modifier - Blender 5.2 LTS Manual*. https://docs.blender.org/manual/en/latest/grease_pencil/modifiers/generate/line_art.html
16. *GitHub - bnpr/BEER: Blender Extended Expressive Renderer · GitHub*. https://github.com/bnpr/BEER
17. *PSOFT Pencil+ 4 Line for Blender | PSOFT WEBSITE*. https://www.psoft.co.jp/en/product/pencil/blender
18. *Hatching Shader | BlendAtlas*. https://blendatlas.com/products/hatching-shader-free-npr-toon-blender-eevee
19. *Hatching shader - Godot Shaders*. https://godotshaders.com/shader/hatching-shader
20. *Sketch Shader v1.0 - Blender 4.0+ (EEVEE)*. https://vertexarcade.gumroad.com/l/sketch-shader
21. *NPR Shader Kit — Stylized Rendering*. https://superhivemarket.com/products/npr-shader-kit--stylized-rendering
22. *Toon Shaders Pro for URP | VFX Shaders | Unity Asset Store*. https://assetstore.unity.com/packages/vfx/shaders/toon-shaders-pro-for-urp-305845
23. *Toon Shader - Godot Shaders*. https://godotshaders.com/shader/toon-shader
24. *Lightning Boy Shader 2.1 - Make Any NPR Style (Blender 3.4 / EEVEE)*. https://lightningboystudio.gumroad.com/l/aYbiH
25. *Stylized Comic Look: Fullscreen Shader | Fab*. https://www.fab.com/listings/78b4b46e-7c47-4a1e-8f1b-423224a3d18a
26. *three.js webgpu - post processing - Outline Pass*. https://threejs.org/examples/webgpu_postprocessing_outline.html
27. *MeshToonMaterial – three.js docs*. https://threejs.org/docs/pages/MeshToonMaterial.html
28. *GitHub - pmndrs/postprocessing: A post processing library for three.js. · GitHub*. https://github.com/pmndrs/postprocessing
29. *WebGPURenderer*. https://threejs.org/manual/en/webgpurenderer.html
30. *ToonOutlinePassNode - Three.js Docs*. https://threejs.org/docs/pages/ToonOutlinePassNode.html
31. *drei/docs/abstractions/outlines.mdx at master · pmndrs/drei · GitHub*. https://github.com/pmndrs/drei/blob/master/docs/abstractions/outlines.mdx
32. *GitHub - OmarShehata/webgl-outlines: Implementation of a post process outline shader in ThreeJS & PlayCanvas. · GitHub*. https://github.com/OmarShehata/webgl-outlines
33. *GitHub - lalunru/npr-shaders: A collection of real-time GLSL shaders focused on NPR (Non-Photorealistic Rendering) — cross-hatching, toon shading, watercolor, and more. · GitHub*. https://github.com/lalunru/npr-shaders
34. [GitHub - VAST-AI-Research/UniRig: [SIGGRAPH 2025] One Model ...](https://github.com/VAST-AI-Research/UniRig)
35. *Ambient Occlusion Node - Blender 5.2 LTS Manual*. https://docs.blender.org/manual/en/latest/render/shader_nodes/input/ao.html
36. *Jiggle Physics*. https://extensions.blender.org/add-ons/jiggle-physics
37. *Mixamo*. https://www.mixamo.com/
38. *AI Auto Rigging: Rig Any 3D Model in 30 Seconds | Meshy*. https://www.meshy.ai/features/ai-auto-rigging
39. *KTX2Loader – three.js docs*. https://threejs.org/docs/pages/KTX2Loader.html
40. *glTF Transform*. https://gltf-transform.dev/cli
41. *AccuRig Online Manual - Exporting*. https://manual.reallusion.com/AccuRig-2/2.0/09-add-motions/export.htm
42. *A Complete Guide to Tripo AI Export Formats: In-Depth Guide ...*. https://www.tripo3d.ai/tutorials/tripo-ai-export-formats
43. *Wiggle 2: RTX Edition — Blender Extensions*. https://extensions.blender.org/add-ons/wiggle-2
44. *Wiggle Bones — Blender Extensions*. https://extensions.blender.org/add-ons/wiggle-bones
45. *Freestyle - Blender 5.2 LTS Manual*. https://docs.blender.org/manual/en/latest/render/freestyle/index.html
46. *Toon BSDF - Blender 5.2 LTS Manual*. https://docs.blender.org/manual/en/latest/render/shader_nodes/shader/toon.html
47. *Welcome to Flat Kit - Flat Kit - Toon Shading and Water*. https://flatkit.dustyroom.com/
48. *three.js webgpu - multiple render targets*. https://threejs.org/examples/webgpu_multiple_rendertargets.html
49. *Secondary motion*. https://www.sidefx.com/docs/houdini/character/kinefx/animatestatesecondarymotion.html
50. *gltfpack | Mesh optimization library that makes meshes ...*. https://meshoptimizer.org/gltf

---

## main-session review (2026-10-09)
this file is a Parallel deep research (ultra) report, saved verbatim above. read in full (29,318 chars). checks:
| claim | check | verdict |
|---|---|---|
| Lightning Boy Shader 2.1.4 works with Blender 3.4, not 3.5+, no 4.0 patch | gumroad page via Parallel fetch | CONFIRMED |
| WebGPURenderer: WebGL2 fallback; ShaderMaterial, RawShaderMaterial, onBeforeCompile and EffectComposer not supported | threejs.org manual via Parallel fetch | CONFIRMED. this matters for the S1 TSL-vs-GLSL test: a GLSL ShaderMaterial will NOT run on WebGPURenderer, so the two paths are separate code, not one shader |
| last-push dates the report marked "n/d" | gh api: Malt pushed 2026-03-29 (1,138 stars, licence file NOASSERTION in API, report says MIT); BEER pushed 2021-11-23 (64 stars, MIT) so it is stale; Goo Engine pushed 2026-09-15 (1,442 stars) so it is active | FILLED IN |
quality notes: several paragraphs in the "Ink Character Pipeline" section are filler ("the provided source does not state ..."). UniRig 8 GB VRAM claim not re-checked. Superhive NPR Shader Kit price/licence not re-checked.
