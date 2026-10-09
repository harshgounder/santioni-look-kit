# santioni look kit, PLAN v5 (2026-10-09)

status: research done (`research/SYNTHESIS.md`). nothing built yet. waiting for GO on slice 1 / step S1.
older plans: `archive/PLAN.v1..v4.1.md` (v4.1 holds the original element breakdown, interpretations and user answers).

## goal (unchanged)

a reusable kit that gives any brand or topic the santionispirits.com look, motion, art style and sound design, made by us (code + Codex image_gen + Blender), not copied. user choices: DOM + full WebGL, art mix that we understand and can generate, free lookalike fonts, proof topic picked later.

## build order: one scene at a time, start to finish

```
SLICE 1  "a figure walks through mist" (Active Theory's own MVP: shader + frames + walk cycle)
│
├─ S1 lab + hatch material                                                      [15]
│   1. Vite + three r186 lab page, debug query flags, Tweakpane with JSON presets
│   2. smoke test: headless Brave renders WebGL here (screenshot not black)       [12]
│   3. hatch material, GLSL on WebGLRenderer: Santioni recipe (lines inside the
│      threshold, AO, 3 bands, 8 fps boil) on a test character from the three.js
│      examples (local test only, never shipped)
│   4. same math in TSL on WebGPURenderer; A/B frame time + look (m2-md harness idea)
│   5. measure the render with the D5 classifier; compare to Santioni clip 01
│   stop, show user: side-by-side screenshot + numbers
│
├─ S2 frame + paper + captions + nav pill                                        [15]
│   rough ink frame shader, scrolled blue-noise paper grain, MSDF caption box,
│   cursor badge; upgrades from D3 ranked list (real boil, stable spacing)
│
├─ S3 our own character                                                          [11]
│   Codex turnaround sheet -> base mesh (hosted image-to-3D or hand model) ->
│   Mixamo walk -> Wiggle 2 RTX on cloth, baked -> AO/curvature baked to `_`
│   attributes -> export with explicit flags -> gltf-transform
│   needs: user runs `sudo pacman -S blender` (5.2 LTS; RAM 7.5 GB vs 8 GB min)
│
└─ S4 write-up: first kit modules, DESIGN.md, art bible section                  [17]

SLICE 2+ (one technique each, same loop): panels (second-camera + layered pop-out),
  hand + ink trail (stamp brush, optional fluid by tier), hold-to-pour, crumble
  transition, MSDF/Slug titles, product carousel, glass refraction,
  sound/VO system, age gate + a11y mirror
after 3-4 slices: package the kit + story front end (script -> storyboard -> 3 hero
  moments), then the proof page on the user's topic
```

numbers in brackets = confidence 0-20, with reasons in `research/SYNTHESIS.md` sections 2 and 4.

## rules

- small steps; show each step before the next; never delete, archive as v1/v2.
- `original/` is reference only, never shipped; no Santioni branding, copy, assets or code in anything we ship.
- licence traps in SYNTHESIS section 5 apply to every dependency.
- every decision and mistake goes in `logs/LOG.md`.
