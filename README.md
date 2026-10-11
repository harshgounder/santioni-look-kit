# santioni look kit

a reusable kit to give any brand or topic the look, motion, art style and sound design of santionispirits.com (Active Theory, Awwwards SOTD 2026-10-05), built by us from our own code, Codex image_gen and Blender. nothing of Santioni's ships.

status (2026-10-11, rechecked in session 3: verifier 80/80, 86 checks since 6 commit checks were added): **slice 1 done** (lab + headless checks, GLSL + TSL woodcut material, comic panel compositor, our own character, Codex art track, live motion capture). **slice 2 done, all 10 modules**: scroll story (7 beats: title, fog, night, red, crumble, inks, map), inset close-ups, accessible age gate, ink trail, hold interaction, sound + voice-over (33 sounds, each as .ogg + .m4a, our own), GL titles (Gloock, OFL), crumble transition, ink carousel, glass refraction; plus adaptive GPU quality tiers. **not done**: kit packaging + reskin guide, the proof page (topic not picked yet), upgrades (panels that pop into 3D, WebGPU compositor, outline/hatch upgrades, SVG engraver), and parts of the reference: of its 19 elements 7 are done, 9 partial, 3 not built (loader, vortex, link underline swap); list in PLAN.md v7 'E'. exact list: `STATE-LEDGER.md` section 2.

the shipped character walks on a fresh clone: MPFB body + MakeHuman robe and hood + Quaternius walk, all CC0 (`art/character/SOURCES.md`). nothing from Mixamo ships; a Mixamo-derived test walk exists on the local disk only.

first thing after a break or a context compaction: `bash tools/verify_state.sh` (about 10 min, every test suite with expected counts), then `STATE-LEDGER.md`.

## read in this order

| file | what |
|---|---|
| `STATE-LEDGER.md` | what is true, with evidence; facts that are easy to misremember |
| `HANDOFF-2026-10-10.md` | current state: done / not done / open questions / how we work |
| `research/SYNTHESIS.md` | everything the research found, module map with confidence 0-20, licence traps |
| `PLAN.md` | build order (vertical slices, one scene at a time) |
| `logs/LOG.md` | every step, decision and mistake, in order |
| `DESIGN.md` | the kit: modules, tools, reskin checklist |
| `THIRD-PARTY-NOTICES.md` | licences of everything we ship (MIT, OFL, CC0); build-only tools like Kokoro (Apache-2.0) are listed in STATE-LEDGER and research/r3 |
| `art/` | ART-BIBLE (measured style rules), SOUND-BIBLE, QUALITY-AUDIT, GATE-RESULTS, character build |
| `lab/` | the code: modules in `lab/src`, checks in `lab/tools` (see `lab/README.md`) |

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
  m1/MOTION.md                    motion grammar measured from a live capture (frames stay local)
  r3/                             sound research, motion repos, freshness audits (latest versions of every tool)
  r4/CHARACTER-OPTIONS.md         character routes: free (done) vs paid image-to-3D
tools/ptask.py                    save a Parallel task result to disk via the local MCP proxy
archive/                          older versions of every doc and module we replaced (never deleted)
```

## not in this repo

`original/` (Santioni's downloaded site files and clips, ~95 MB) and `research/r2/D5-frames/` (crops of their frames). both stay on the local disk only, as reference.
