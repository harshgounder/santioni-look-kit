# LOG, santioni look kit

## 2026-10-09 recon + plan v1

- read ANSWER_PROTOCOL, design-taste SKILL, TASTE.md before starting.
- curl of the homepage: 32,519 bytes, body empty, Hydra 1.1.20. so a css-only clone was never going to work, and the plan pivoted to WebGL techniques.
- awwwards page: credits Active Theory + plan8, SOTD 2026-10-05, 9 element videos. downloaded all 9 and made 8-frame contact sheets with ffmpeg (`original/awwwards-elements/*-sheet.jpg`). mapped each sheet to a scene by looking at it.
- bundle 2,086,900 bytes + UIL 270,255 bytes saved to `original/site/`. asset paths grepped from the bundle; 41 shader/material names counted from UIL keys.
- why interpretation B: the user said "different topic, different org, same design and animations". a replica of their story can't be reused, and their assets aren't ours to ship.
- mistake: the first curl used fish `set` syntax, but the Bash tool runs a POSIX shell, so mkdir got no operand and wc ran on `/*`. nothing was written outside the scratchpad. fix: POSIX `VAR=...` in tool calls.
- mistake caught in red team: the PLAN said "about 45 shaders" from eyeballing a top-60 list. recounted by script: 41. fixed.

## 2026-10-09 plan v2

- user answers: DOM + full WebGL; art = mix AND "understand the art and art style completely so u can generate such art"; free lookalike fonts; proof topic later.
- added phase PA (art style bible + 3 generators: shader, SVG engraver, image-model prompt pack). told the user plainly that i make art through code and prompts, not by painting pixels.
- v1 archived to archive/PLAN.v1.md before editing.
- waiting for GO on P1.

## 2026-10-09 plan v3, codex image test

- user asked to use their ChatGPT Plus + Codex for images.
- checked: codex-cli 0.160.1 (npm), "Logged in using ChatGPT", feature `image_generation` stable/true.
- read ~/.codex/skills/.system/imagegen/SKILL.md in full (19,201 bytes): built-in `image_gen` tool needs no OPENAI_API_KEY; outputs land in ~/.codex/generated_images/<thread>/; reference images go in through view_image / `codex exec -i`; the CLI fallback (needs an API key) defaults to gpt-image-2. the model behind the built-in tool is not named in the skill: UNVERIFIED.
- test: one prompt (hooded traveller, wood engraving, mustard spot color robe) -> research/codex-image-test/test-woodcut.png, 1024x1536, exit 0, about 1 min. codex used 205,183 input tokens (144,256 cached) for one image, which counts against the Plus usage limits.
- quality read: strong engraving + spot color. but it is denser (Doré-like) than Santioni, which uses flatter comic ink, big white paper areas and heavy solid blacks. the style bible has to pin this down.
- PA4 confidence 9 -> 15. v2 archived.

## 2026-10-09 decode 01 + best-path question

- user asked for the best path to understand the site fully and make similar ones (other intents, similar animations and characters).
- before answering, ran a check that could change the answer: downloaded lines.jpg, tex_atlas.png, skylines.png, tex_trim-2.png, tex_clothing_trim.png, hair_card.png, saint-walk-2(.anim).bin, compiled.vs into original/site/assets/.
- result: compiled.vs is readable GLSL with comments. the woodcut look = lighting thresholds + one wobbly line texture + baked AO + 8 fps stepped time. characters are low-poly meshes + a small inked face atlas. written up in research/decode-01-character-shader.md.
- machine: GTX 1650 4 GB, 7 GB RAM, no Blender. local image-to-3D models are out (UNVERIFIED exact VRAM needs, research later); hosted is the likely route.
- recommendation: switch from finishing each phase across the whole site to vertical slices (one scene end to end, then the next). reason: the riskiest part is making our own characters, and the phase plan only reached that at P5.

## 2026-10-09 research r1 (small)

- user asked: check if one-scene-at-a-time is the best way, how similar sites do it, and look on X.
- lanes: L1 methodology (main session), L2 sibling sites (researcher agent), L3 X posts (researcher agent). scope in research/r1/SCOPE.md.
- L1 key find: Active Theory's own making-of on LBBOnline (2026-09-17), full text read. they built the shader + comic frames + walk cycle first as an "MVP test", after a story + storyboard week. confirms the direction, with 2 corrections (story/storyboard front end, live tweak panel day 1). notes in research/r1/01-methodology.md.
- found 6 Active Theory making-of clips on LBB (ids 178357, 182392-182395, 182446), saved to original/lbb/. walk cycle frame shows Blender + Mixamo rig "mixamo_trudge_rig_NOTORSO" + Wiggle 2 add-on. S3 confidence goes up: their character route is free tools.
- r1 done. L2 sibling sites (13 sites, 14 tutorials) and L3 X posts (agent-written). main session verified 4 claims in L2 (Prometheus 12 fps, Monolith outline method, Ponpon pipeline, spite/sketch stats) and 3 posts in L3 via the public syndication endpoint. all confirmed. review sections appended to each note.
- correction from L3: Santioni launched 2026-07-30 (Active Theory X post), not Aug-Oct as my brief to the agent assumed. Awwwards SOTD came later (2026-10-05).
- plan v4: vertical slices + kit front end (story/storyboard/hero moments) + Tweakpane on day 1. v3 archived.
- user asked for the newest Sept/Oct 2026 material. lane L6 done by the main session (both agent slots busy): gh api releases (three.js r186 2026-09-24, R3F 9.8.1, postprocessing 6.39.5, lenis 1.3.26, tweakpane stale since 2024-11), Codrops Sept listing, Blender 5.2 LTS / 5.3 alpha, ChatGPT Images 2.5 (2026-09-08), Kimodo (Apache-2.0 code), 3D-gen timeline. new decision raised: TSL vs GLSL for the hatch material, to test in S1. notes in research/r1/06-latest-sept-oct-2026.md.
- r2 started after the user called r1 "too shallow". failure logged in ~/hermes_logs/reasoning_failures.md. scope r2 (D1-D7) in research/r1/SCOPE.md. D2 done (design harnesses, ~95 items, 3 repos re-checked). D1 and D3 running.
- mistake: launched D4 while D1 and D3 were still running (3 agents, user rule is max 2). stopped D4 within a minute. it will be relaunched when a slot frees; any partial D4 file is kept and the new run told to continue it.
- 2026-10-09 ~11:50 IST: D1 and D3 both died on the usage limit (HTTP 429, reset 13:30 IST). D1 had written 89 lines (Table A 46 rows, Table B started); D3 wrote nothing. 13:30: relaunched D1 as "continue the partial file" and D3 fresh (told to write early). 2 agents running. queue: D4, D5, D6, D7.
- D1 done (46 studios, 65 findings, 5 repos re-checked). D3 + D4 running.
- 2026-10-09 paused by user. stopped D3 (110 lines saved) and D4 (38 lines saved). no agents running. RESUME.md written with the exact restart steps.
- found at pause: research agents ran on Sonnet against the opus-for-subagents memory; noted in RESUME.md and reasoning_failures.md.
- resumed 2026-10-09: full disk state check, PLAN v4.1 corrections (stale lines: shader HYPOTHESIS, P0 repo, P1 capture, PA1, fonts), Blender requirement verified (8 GB min RAM vs 7.5G online here).
- relaunched D3 and D4 as continuations of their partial files, model opus, told to use the full Parallel search stack. 2 agents running. D5-D7 queued.
- user said "yes resume". started 3 Parallel createDeepResearch runs (ultra), external tasks not agents, as input for the remaining lanes:
  D5 art craft: trun_c47f3b07f8f245ae97e933c7ebb77190
  D6 NPR tools/forks: trun_c47f3b07f8f245ae8f0be4f18573852b
  D7 non-English: trun_c47f3b07f8f245aeb61c8416767c3c73
  each 5-25 min. results will be saved to research/r2/deep/ and then checked; the D5-D7 agents will be told to build on them.
- D3 (202 lines) and D4 (151 lines) finished by opus continuations; main-session reviews appended (Dither3D, Pixar PDF, Robust Planar Maps award, Shadertoy default licence, 3 repos: all confirmed).
- D6 deep research (Parallel ultra) saved to research/r2/deep/D6-npr-tools-deep.md via a small proxy script; reviewed (Lightning Boy, WebGPURenderer limits confirmed; Malt/BEER/Goo push dates filled).
- D6 agent (opus) started, building on the D6 deep report. D5 and D7 deep research still running; their agents start when those land. 1 agent running.
- D5 and D7 deep reports fetched via tools/ptask.py, read in full, reviewed (Midjourney sw/sv, wood engraving white/black line, Capcom 7 FPS, ICS Lottie->PixiJS confirmed; ICS is 2023 and client unverified). D6 agent relaunched (opus) after the 429.
- D5 agent (opus) started: measures real Santioni frames (black/white/spot %, hatch spacing) + fills sref/LoRA/prompt gaps. 2 agents running (D6, D5). D7 agent queued.
- D6 agent finished (50 repos, 19 Blender rows, 11 pipeline facts, 14 npm); reviewed (5.3 beta to 2026-11-04 + Material Lighting nodes, bb-yi Linux build, 3 repos confirmed). D7 agent (opus) launched. D5 agent still running.
- D5 agent finished: measured frames (black/white/spot per clip, hatch 2 px @ 4-4.5 px, no crosshatch, 3 colour regimes). main session re-ran the classifier on clip 05 and reproduced 47.3/43.5/4.3 exactly; found the paper-grain mechanism in CompositeShader (10% scrolled blue-noise multiply).
- D7 agent finished (29 rows across JP/CN/KR/RU/FR, 7 sites, top 10); reviewed (CEDEC 2026 CSV 221 rows / 0 hatching talks, Imagire +48 instructions confirmed). all 7 r2 lanes done. next: lie hunt + uniqueness pass.
- lie hunt (fact-checker, opus, 15 decision claims -> research/r2/LIE-HUNT.md) and uniqueness pass (researcher, opus -> research/r2/UNIQUENESS.md) launched. 2 agents running.
- lie hunt done: 12 CONFIRMED, 3 PARTLY, 0 WRONG. corrections appended to D6 (vertex-colour export flags) and r1/06 (Codex image model). local driver 615.71.09 + Wayland noted for WebGPU.
- uniqueness pass done (sound/VO system mined from the bundle, fonts, fluid, tiers, iOS memory, age gate law, Slug text, Sept-Oct awards); reviewed (bundle strings, Theatre studio AGPL, Charles Rosie on Creative Market confirmed). research phase complete. next: synthesis + plan v5 + ask GO.
- synthesis written (research/SYNTHESIS.md), PLAN v5 written (v4.1 archived), RESUME updated. waiting for GO on slice 1 / S1.
- 2026-10-10 00:08: user announced a context compaction. wrote HANDOFF-2026-10-10.md (done / not done / pending questions / user preferences / mistakes / pointers), pointed RESUME and memory at it.
- 2026-10-10: post-compaction check against disk. matches HANDOFF: original/ 51 files (95M), 46 research files, no git, no code (no package.json/js/glsl outside original/), blender not installed, no agents running. fixed stale memory description (said 'paused, resume via RESUME.md'). still waiting on GO for S1 + repo answer.
- 2026-10-10: user said yes to repo + resume and asked for best course of action. session check: all 20 user messages in the transcript are reflected in HANDOFF (2nd transcript 35442beb is a mostly unrelated session that also holds one D6 agent run). created private repo harshgounder/santioni-look-kit (38 files; original/ and D5-frames/ git-ignored as Santioni material). wrote NEXT-2026-10-10.md: 4 gaps in our own plan (no art step in S1, motion never captured: 0/3612 UIL keys are timing, whole-frame share compare is scene-dependent, GLSL+TSL at once) and a v6 candidate order. waiting for GO on v6.
- 2026-10-10: user GO on v6 ('yes get started'). PLAN v5 archived, PLAN.md now v6. starting S1a. env: node 22.23.1, npm 10.9.8, brave 154 at /usr/bin/brave, three 0.186.1, vite 8.3.4, tweakpane 4.0.5, puppeteer-core 25.13.0; RAM 2.6G available.
- 2026-10-10 S1a done. lab/ = Vite 8.3.4 + three 0.186.1 + tweakpane 4.0.5, query flags, JSON presets, tools/shot.mjs (puppeteer-core 25.13 + /usr/bin/brave headless). results: plain headless = SwiftShader (works). '--use-angle=vulkan --disable-vulkan-surface' (Chrome blog recipe) broke WebGL context and gave VK_ERROR_OUT_OF_DEVICE_MEMORY on NVIDIA WebGPU. working: ANGLE gl-egl; AMD iGPU by default, GTX 1650 via PRIME offload env vars. found the laptop is hybrid (AMD Vega iGPU + GTX 1650), not NVIDIA-only as noted before. headless page screenshots were blank for hardware WebGPU (canvas not composited) -> capture() reads the canvas in-page right after render. 6/6 matrix (sw/amd/nvidia x webgl/webgpu) non-blank. vite build ok (webgpu chunk 581 KB loads only with backend=webgpu). confidence for S1a was 12-13, result: passed.
- 2026-10-10 S1b (GLSL hatch) first pass done. files: lab/src/look/hatch.js (our own GLSL: object-space parallel lines, N.L threshold with tapered teeth, middle-band hatch whose width grows toward shadow and dashes toward light, tan band, bounce rim, inverted-hull outline in screen px, boil re-seeds the wobble 8x/s over 4 states), lab/src/scenes/hatch.js (Xbot walk from three.js r186 examples, local only, gitignored), lab/tools/measure.py.
- measure.py validated before use: hatch width/spacing match D5 hand numbers on the Santioni crops (floor 1/2/2 @ 3.5/4/4.5 exact; sleeve 2/3/4 @ 6.5/7.5/8 vs 2/3/4.2 @ 6.5/7.5/8.5). crosshatch detector took 4 tries: gradient histogram (40% false positive on parallel lines from pixel staircases), smoothed + valley (missed real crosshatch: crossings make diamond gaps), patch FFT two-peak (100% on synthetic crosshatch, 0% on parallel, but 30-49% on Santioni from contour+hatch patches), + sharp-peak test -> Santioni 4-22%, synthetic cross 100%. gate = stay inside Santioni's 0-22.
- bug found: Xbot mesh is in cm under a 0.01 armature scale, so 90 lines/unit was 90/cm -> aliasing noise. fix: line coords = mat3(modelMatrix) * transformed (world units, still object-attached).
- WebGL context loss seen 2 of 12 headless runs early on (amd once, nvidia once), 0 of 9 on rerun. intermittent; not chased further. note for later: add a retry in shot.mjs if it returns.
- S1b gate results (preset now default; 1280x800 dpr 1, D5 targets scaled by 1280/1454): hatch width 1/2/2 px (target ~1.8) PASS; spacing 3.5/4/4.5 (target 3.5-4) PASS; grey in figure box 4.5% (<6) PASS; crossing 20.5% (Santioni 4-22) PASS but near the top; boil: 0.0% px change within one 1/8 s step, 0.4% at the next step PASS. scene-dependent, report only: solid share of black 70% (Santioni story beats 85-91, carried by sky/ground masses we don't have yet), black in figure box 34.5% (calm band 25-33).
- side-by-side vs clip 01: same family (tan band, toothed terminator, heavy contour, one direction). differences: Santioni keeps more tan with lines inside it and the shadow side is mostly line not solid; no AO yet (test model has none); no environment masses; outline reads heavy on a small figure.
- 2026-10-10 A1 started. user asked for "gpt image 2.5 or whatever at best settings" on Codex. checked: Codex CLI 0.160.1 installed (0.162.1 on npm, not upgraded without asking); the binary contains only gpt-image-1 / 1-mini / 1.5 / 2 strings, no 2.5; built-in tool args include `size` (sample schema in binary: prompt, use_case, composition, lighting, constraints, size). Hermes-agent #106708 (2026-09-14 live probe with a ChatGPT OAuth token): the Codex backend images route ignores `model` and `quality` (sunburst/high request came back low 1254x1254, C2PA gpt-image 2.0); openai/codex#44369: desktop app advertises Images 2.5 but output C2PA says 2.0. our 10-09 test PNG C2PA: softwareAgent ChatGPT / gpt-image (no version number). conclusion: on the subscription path the model is gpt-image-2, quality is not ours to set, size is requested (1536x1024). Images 2.5 needs an API key (or the ChatGPT app by hand).
- wrote art/ART-BIBLE.md v1 (marks, colour regimes, palette slots, acceptance gate, prompt pattern) from D5 A1-A12 + decode-01. 3 prompts for an ORIGINAL character (old cartographer in long coat + wide-brim hat), one per colour regime: p1 calm ink-only, p2 blue accent on lantern glass, p3 red ground close-up. runner: tools/codex_img.sh.
- 2026-10-10 A1 done (round 1 + round 2). results table + 7 lessons in art/A1-RESULTS.md. tools: tools/inkify.py, tools/codex_img.sh (v2: copies from own thread folder; v1 asked Codex to copy "newest file" and a parallel run grabbed the other's image; found because p2-v2 and p3-v2 had identical numbers; md5 check: round 1 all OK, only p2-v2 wrong; wrong file kept renamed). Codex itself said its image tool takes no size param; round-2 came out portrait.
- mistake: my background wait loop used `pgrep -f 'codex exec --json'`, which matched its own command line, so it could never exit. verified the PID was the loop and killed it.
- 2026-10-10 M1 (live motion capture) blocked in headless. tools: lab/tools/explore.mjs, capture.mjs, probe-gate.mjs, probe-net.mjs. findings: the site keeps its own scroll (page height = one screen, Hydra `Scroll` global); loader stalled at ~70% because ~20 .ogg audio loads stay pending forever in headless Brave -> fixed by serving .ogg through request interception (loader reaches 100%). then the age gate never fades in: the "Yes"/"No" DOM nodes (div.action) exist with size but computed opacity 0, after 25 s+, after page click, key press, click at the Yes spot, and with navigator.webdriver hidden (--disable-blink-features=AutomationControlled, no --enable-automation). cause unknown. no Xvfb / cage / weston installed; wf-recorder + ffmpeg are. next: ask user (install xorg-server-xvfb, or allow a headed Brave window, or derive motion from the bundle + Awwwards clips without a live capture).
