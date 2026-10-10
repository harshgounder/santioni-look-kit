# santioni look kit

a reusable kit to give any brand or topic the look, motion, art style and sound design of santionispirits.com (Active Theory, Awwwards SOTD 2026-10-05), built by us from our own code, Codex image_gen and Blender. nothing of Santioni's ships.

status (2026-10-10): **slice 1 done**: lab with headless checks, GLSL + TSL woodcut material, comic panel compositor with mist plate, our own character (MPFB CC0 body, scripted coat + hat, baked AO), Codex art track, live motion capture of the reference site. **slice 2, 4 of 10 modules done**: scroll story, inset close-ups, accessible age gate, ink trail. not started: sound/VO, hold interaction, titles, crumble, carousel, glass. see `DESIGN.md` for the kit, `HANDOFF-2026-10-10.md` for state.

a fresh clone renders every scene with our committed character standing still; the walk is a local-only bake (Mixamo-derived, never pushed), rebuild steps in the HANDOFF.

## read in this order

| file | what |
|---|---|
| `HANDOFF-2026-10-10.md` | current state: done / not done / open questions / how we work |
| `research/SYNTHESIS.md` | everything the research found, module map with confidence 0-20, licence traps |
| `PLAN.md` | build order (vertical slices, one scene at a time) |
| `logs/LOG.md` | every step, decision and mistake, in order |
| `DESIGN.md` | the kit: modules, tools, reskin checklist |

## folders

```
research/
  decode-01-character-shader.md   how their hatch + frame shaders work (method, in our words)
  r1/                             first pass: methodology, sibling sites, X, reddit/HN, design + techart, Sept-Oct 2026
  r2/D1..D7                       deep lanes: labs, design harnesses, NPR papers, engraving, art craft (measured), NPR tools, non-English
  r2/deep/                        Parallel deep research reports (D5, D6, D7)
  r2/LIE-HUNT.md                  15 decision claims re-checked at the source
  r2/UNIQUENESS.md                what nobody else covered (sound/VO system, tiers, fonts, a11y, age gate)
  codex-image-test/               one Codex image_gen test (gpt-image-2)
tools/ptask.py                    save a Parallel task result to disk via the local MCP proxy
archive/                          older PLAN / RESUME versions (never deleted)
```

## not in this repo

`original/` (Santioni's downloaded site files and clips, ~95 MB) and `research/r2/D5-frames/` (crops of their frames). both stay on the local disk only, as reference.
