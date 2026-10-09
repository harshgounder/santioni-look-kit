# RESUME, santioni look kit (paused 2026-10-09 by user, resumed same day)

> 2026-10-10: read HANDOFF-2026-10-10.md first (current state, pending questions, not-done list).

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

- `sudo pacman -S blender` (Blender 5.2 LTS) before slice S3. note: `research/r1/05-design-techart.md` (not a D-lane, corrected 2026-10-09) says 7 GB RAM is under Blender 5.2's 8 GB minimum. re-checked 2026-10-09: blender.org/download/requirements lists Linux minimum RAM 8 GB (recommended 32), GPU 2 GB VRAM minimum with OpenGL 4.3 / Vulkan 1.3. this laptop: MemTotal 7,443,148 kB, lsmem 7.5G online (likely 8 GB physical minus reserved), GTX 1650 4 GB. so Blender should start but RAM is tight with a browser open.
- decision in S1: TSL vs GLSL for the hatch material (test both).
- Codex image_gen works on the Plus login (test image in `research/codex-image-test/`).

## fix before resuming (found while pausing)

memory `model-and-research-tools-pref` (2026-10-03) says: subagents get **model opus**, and research uses the full Parallel stack (createDeepResearch, createTaskGroup, multilingual queries). this session ran every research agent as the `researcher` type on Sonnet and never used deep research or task groups. that is part of why r1 was shallow. on resume: pass `model: "opus"` to every agent, and add one Parallel createDeepResearch run per remaining lane.

## resume state check (2026-10-09, after the pause)

checked on disk: no agents running, no git repo, Blender not installed, original/ holds 51 files (25M awwwards clips, 67M LBB clips, 3.2M site files). D3 = 110 lines (table A ~42 rows, table B ~23, ranked list, radiance-field section; no gaps section; not reviewed). D4 = 38 lines (table A rows A1-A26 only). PLAN.md corrected to v4.1 (stale lines listed at its top). v4 and RESUME v1 archived.

## running (2026-10-09, after resume)
- agents (opus): D3 continuation, D4 continuation.
- Parallel deep research (ultra): D5 trun_c47f3b07f8f245ae97e933c7ebb77190, D6 trun_c47f3b07f8f245ae8f0be4f18573852b, D7 trun_c47f3b07f8f245aeb61c8416767c3c73. fetch with getResultMarkdown, save to research/r2/deep/.

## progress (2026-10-09, later)
- D3 done (202 lines) + reviewed. D4 done (151 lines) + reviewed.
- D6 deep report saved to research/r2/deep/D6-npr-tools-deep.md + reviewed. D6 agent (opus) running -> research/r2/D6-npr-tools.md.
- D5, D7 deep research still running (run ids above). fetch helper: python3 -I tools/ptask.py RUN_ID OUTFILE (script also copied below).
- 18:3x IST: D6 agent died on 429 (wrote nothing), relaunched. D5 + D7 deep reports fetched, read, reviewed. D5 agent running (measures real frames). D7 agent queued.
- all 7 r2 lanes done + reviewed (D1-D7 + deep D5/D6/D7). running: LIE-HUNT.md (15 claims) and UNIQUENESS.md. after both: synthesis, then ask GO for slice 1 / S1.

## state at end of research (2026-10-09)
- research complete: research/SYNTHESIS.md (start here). PLAN.md is v5 (v4.1 archived).
- every research file has a main-session review section. LIE-HUNT: 12 confirmed, 3 partly, 0 wrong.
- nothing built. next action: user GO for slice 1 / S1 (lab + hatch material, GLSL first, then TSL A/B).
- user-side item still open: `sudo pacman -S blender` before S3.
