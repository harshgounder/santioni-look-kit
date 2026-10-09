# RESUME, santioni look kit (paused 2026-10-09 by user)

user: "can u stip for now? i will continue later in a while dont break anything and try to make stuff pause"
nothing was built yet. nothing installed. no repo pushed. all work is files in this folder.

## where things stand

| item | state | file |
|---|---|---|
| plan | v4 (vertical slices), waiting for GO on slice 1 / S1 | `PLAN.md` (v1-v3 in `archive/`) |
| decode of their hatch shader | done | `research/decode-01-character-shader.md` |
| research r1 (6 lanes) | done, key claims re-checked; user called it too shallow | `research/r1/01..06*.md`, scope in `research/r1/SCOPE.md` |
| r2 D1 niche labs | done, 5 repos re-checked | `research/r2/D1-labs.md` |
| r2 D2 design harnesses | done, 3 repos re-checked | `research/r2/D2-design-harnesses.md` |
| r2 D3 academic + game NPR | **paused mid-run**: 110 lines, has tables A and B, ranked section, radiance-field section; gaps section probably missing; not reviewed | `research/r2/D3-npr-research.md` |
| r2 D4 engraving + line art | **paused mid-run**: 38 lines, only table A started | `research/r2/D4-engraving-lineart.md` |
| r2 D5 art craft, D6 NPR tools/forks, D7 non-English | not started | lanes in `research/r1/SCOPE.md` (round r2 section) |
| log | up to date | `logs/LOG.md` |

## to resume (in order)

1. relaunch D3 as "read the partial file, continue it, add gaps" (same prompt as before plus that line). same for D4.
2. max 2 agents at once (user rule). D5, D6, D7 after.
3. main session reads each finished file in full, re-checks 2-4 decision claims, appends a "main-session review" section.
4. after all 7: lie hunt + uniqueness pass, then one synthesis for the user, then ask GO for slice 1 / S1.

## open items for the user

- `sudo pacman -S blender` (Blender 5.2 LTS) before slice S3. note: a D-lane says 7 GB RAM is under Blender 5.2's 8 GB minimum.
- decision in S1: TSL vs GLSL for the hatch material (test both).
- Codex image_gen works on the Plus login (test image in `research/codex-image-test/`).

## fix before resuming (found while pausing)

memory `model-and-research-tools-pref` (2026-10-03) says: subagents get **model opus**, and research uses the full Parallel stack (createDeepResearch, createTaskGroup, multilingual queries). this session ran every research agent as the `researcher` type on Sonnet and never used deep research or task groups. that is part of why r1 was shallow. on resume: pass `model: "opus"` to every agent, and add one Parallel createDeepResearch run per remaining lane.
