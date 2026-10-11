# santioni look kit, PLAN v7 (2026-10-11)

status (2026-10-11, rechecked against the code, verifier 80/80): slice 1 done. slice 2 done, all 10 modules (scroll story, insets, age gate + a11y, ink trail, hold, sound/VO, titles, crumble, carousel, glass) + GPU quality tiers. the original slice-2 line also named the cursor hand, hold-to-pour stream, panel pop-out, MSDF titles (ours are canvas-painted) and the a11y text mirror: those moved to 'E' and 'U' below, not built. what is left is the tree at the bottom ("v7: what is left"). v6 text kept below for the history; v6 itself in `archive/PLAN.v6.1.md`.
older plans: `archive/PLAN.v1..v6.1.md` (v4.1 holds the original element breakdown, interpretations and user answers).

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

## v7: what is left (2026-10-11), confidence 0-20 per node

scored against the 19 reference elements in `archive/PLAN.v4.1.md` section 2 (done 7, partial 9, not built 3) and the
plan phases P3 / P5 / P6 / PA3 / PA5 that never ran.

```
LEFT
├─ K  kit packaging (P6) ................................................ [15]
│   ├─ K1 tokens.css (P3 never made it): palette slots, type scale (the reference's calc() scale), frame, motion
│   ├─ K2 modules out of the lab into one package with a small public API (story, panel, hatch, sound, hold,
│   │     carousel, crumble, glass, tiers, agegate), lab keeps using them
│   ├─ K3 scene-recipe format: beats + captions + sound + interactions as data (story-script.json grown up)
│   └─ K4 reskin guide, step by step, proved by a second palette/character on the same story
├─ E  reference elements not built yet (each its own small module + test) ......... [13]
│   ├─ loader (progress from real asset loads)        ├─ link underline swap (CSS only)
│   ├─ nav pill as real links with an active state     ├─ sound toggle as 4 bars (difference blend)
│   ├─ title ink splash                                ├─ cursor-following hand (needs a hand/arm asset)
│   ├─ cursor badge lag (it jumps to the pointer)      ├─ age gate: split heading + tilt (a11y part done)
│   ├─ pick: hover lifts a bottle (one module serves pick + carousel)
│   ├─ pour stream on the hold (DrinkLine idea)        └─ vortex (ink swirl transition)
├─ U  upgrades: panels that pop into 3D [12], DOM text mirror / WebVTT from VO timestamps [16],
│     form-following hatch from a baked attribute [11], smoothed-normal outlines / Sobel [13],
│     easing table from the reference bundle [14], WebGPU compositor + TSL crumble/glass [10]
├─ A  art generators: PA3 SVG engraver (image -> hatched vectors) [14]; PA5 blind A/B with the user [needs user]
├─ C  character: face detail, cloth motion (Wiggle Bones / cloth bake), arm swing [11]; paid route optional [user]
├─ T  three.js r187 re-test at dpr 1 and 2 (due 2026-10-21) [18]
└─ P  proof page on the user's topic (P5) [12, blocked: topic], human listening test [user], real phone test [user]
```

order: T when r187 lands; K1 -> K2 -> K3 -> K4 next (the kit is the goal; everything after it is cheaper once
modules are packaged); E items slot in as small steps; P as soon as the user picks the topic.

