# santioni look kit, PLAN v6 (2026-10-10)

status (2026-10-10, after the post-compaction recheck): slice 1 done (S1a S1b A1 M1 S1c S2 S3 S4 + mist plate). slice 2 done: #1 scroll story, #2 insets, #3 age gate + a11y, #4 ink trail. next: slice 2 #5 hold interaction, then sound/VO, titles, crumble, carousel, glass. full open list in HANDOFF.
older plans: `archive/PLAN.v1..v5.md` (v4.1 holds the original element breakdown, interpretations and user answers).

## goal (unchanged)

a reusable kit that gives any brand or topic the santionispirits.com look, motion, art style and sound design, made by us (code + Codex image_gen + Blender), not copied. user choices: DOM + full WebGL, art mix that we understand and can generate, free lookalike fonts, proof topic picked later.

## build order: one scene at a time, start to finish (v6, from NEXT-2026-10-10.md, GO 2026-10-10)

```
SLICE 1  "a figure walks through mist" (Active Theory's own MVP: shader + frames + walk cycle)
│
├─ S1a lab skeleton + headless Brave WebGL smoke test ............ [13]
│     Vite + three r186, debug query flags, Tweakpane with JSON presets,
│     shot script (puppeteer-core + /usr/bin/brave) that screenshots the canvas
│     and fails on a blank frame; also reports GPU vs software and WebGPU
├─ S1b GLSL hatch port on a three.js example character (local only) [15]
│     gate (scene-independent): hatch ~2 px at 4-4.5 px, grey < 6%,
│     no crossing hatch, 8 fps boil, crisp aastep edges
├─ A1 art track on Codex, beside S1b .............................. [12]
│     art-bible v1 file from D5 rules A1-A12 -> 3 Codex images ->
│     D5 classifier -> fix the prompt -> repeat once
├─ M1 motion capture of the live site with the S1a harness -> MOTION.md [10]
│     scene list, scroll->progress beats, boil rate, transitions
│     fallback: headed Brave + screen record
├─ S1c TSL port, A/B against the locked GLSL look ................ [12]
├─ STOP: side-by-side + numbers to the user
│
├─ S2 frame + paper + captions + nav pill ......................... [15]
│     rough ink frame shader, scrolled blue-noise paper grain, MSDF caption box,
│     cursor badge; upgrades from D3 ranked list (real boil, stable spacing)
├─ S3 our own character ........................................... [11]
│     Codex turnaround sheet -> base mesh -> Mixamo walk -> Wiggle 2 RTX baked ->
│     AO/curvature to `_` attributes -> explicit export flags -> gltf-transform
│     needs: user runs `sudo pacman -S blender`
└─ S4 write-up: first kit modules, DESIGN.md, art bible ........... [17]

SLICE 2+ (one technique each, same loop): panels (second-camera + layered pop-out),
  hand + ink trail (stamp brush, optional fluid by tier), hold-to-pour, crumble
  transition, MSDF/Slug titles, product carousel, glass refraction,
  sound/VO system, age gate + a11y mirror
after 3-4 slices: package the kit + story front end, then the proof page on the user's topic
```

numbers in brackets = confidence 0-20; reasons in `research/SYNTHESIS.md` sec 2 and 4 and `NEXT-2026-10-10.md`.

## rules

- small steps; show each step before the next; never delete, archive as v1/v2.
- `original/` is reference only, never shipped; no Santioni branding, copy, assets or code in anything we ship.
- licence traps in SYNTHESIS section 5 apply to every dependency.
- every decision and mistake goes in `logs/LOG.md`.
