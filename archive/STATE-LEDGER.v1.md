# STATE LEDGER (2026-10-11): what is TRUE, with evidence. a compaction summary can twist facts; this file + `bash tools/verify_state.sh` win.

rule after any compaction: run `bash tools/verify_state.sh` (full, ~10 min) or `--quick` (no browser), read this file and the LOG tail, and believe only what checks out. if this file and the disk disagree, the disk wins; fix this file.

## 1. done, with evidence

| claim | evidence (commit / file / command -> expected) |
|---|---|
| repo github.com/harshgounder/santioni-look-kit, PRIVATE, branch master, no Claude attribution | verify_state.sh git section |
| story beats in order: title (1.25 screens), fog (2.5), night (1.25), red (2), map (4, the hold beat) | lab/src/scenes/story.js `const beats`; beats.mjs prints 5 rows |
| captions = VO lines come from ONE file | lab/src/scenes/story-script.json (title "The mapmaker", 4 beats, map caption 2 appears after the hold) |
| character: MPFB CC0 body + scripted coat + hat; SHIPPABLE walk = Quaternius Universal Animation Library `Walk_Loop`, CC0 (License.txt in the zip), Standard 1.0 from the Godot store, retargeted with a Rigify name map | commit 1279d50; art/character/SOURCES.md; lab/public/chars/mapmaker-walk(.min).glb |
| NOT Mixamo: no Adobe login was ever used; the old Xbot (Mixamo-derived) walk is LOCAL ONLY, git-ignored | .gitignore `lab/public/chars/*.local*.glb` |
| walk ground speed 1.081 m/s (1.44 m stride, 1.333 s clip); fog walk is SCRUBBED by scroll at that speed; 2 foot plants (0.644 s right, 1.311 s left) | lab/tools/stride.mjs; window.__world.plants |
| sound: 28 files in lab/public/audio/manifest.json = 6 loops (drone-low, fog-air, night, motif, wind, pen-scratch) + 16 one-shots (tick-1..6, step-1..6, whoosh, tear, stamp, ui-click) + 6 voice clips (fog-1, fog-2, night-1, red-1, map-1, map-2) | verify_state.sh manifest check |
| music stems made with audio-as-code 0.4.0 (MIT); SFX numpy; loops ship padded (pad 0.5 s) at 128k Opus / 160k AAC; gate decodes both and checks the loop seam | tools/sound/build_sound.py; `.venv/bin/python tools/sound/build_sound.py --reencode` -> "0 gate failures" |
| voice: Kokoro-82M (Apache-2.0) voice af_heart, speed 1.0 (NOT 0.92: hexgrad/kokoro#344 phantom vowel); spaCy en_core_web_sm 3.8.0; mono files at -20.5 LUFS (= -17.5 as played); last word clamped to measured speech end | tools/sound/build_vo.py; .venv-vo (Python 3.12) |
| loudness convention: LUFS per SHIPPED file; mono reads 3.01 dB under the same signal on 2 channels | art/SOUND-BIBLE.md |
| bed mix per beat (computed from file LUFS + gains): title -26.1, fog -24.1, night -23.0, red -22.2, map -26.8 (band -27..-21). red motif gain is 0.6 (at 1.0 it was -19.5) | test-sound "every beat bed mix" check |
| runtime audio v2: duck is its own node; mono one-shots x sqrt2 through the StereoPanner (measured -3.01 dB); unlock on pointerup/click/Enter/Space; label from ctx.state | lab/src/audio/audio.js header; archive/audio.v1.js is the buggy one |
| age gate: DOB needs a 4-digit plausible year (2-digit year bypass FIXED); focus goes to the h1 after passing | test-agegate 12/12 |
| hold: 3 s linear fill, 1 s linear drain (read from the reference bundle), scroll locked while holding, ends on keyup anywhere or blur, aria-disabled when done | test-hold 11/11 |
| titles: display face Gloock (OFL) chosen BY MEASUREMENT vs the reference (not Caacupe One / Libre Caslon Condensed, which the audit suggested); letters painted in GL, h1 real | logs/LOG.md 2026-10-11; lab/public/fonts/Gloock-Regular.latin.woff2 |
| ground marks: gouge (night dissolve, carves the figure), wood grain (red), dry brush (title sky, only on dark pixels) | commit ca77df4 |
| art gate = lab/tools/measure.py v2: grey areas of marks <= 6, largest crossing region <= 12, figure-only coarse_share <= 25, regime bands for black/solid | `python3 -I lab/tools/gate_selftest.py` -> PASSED (5/5); art/ART-BIBLE.md section 4 |
| tests at the last full run (2026-10-11): test-sound 29/29, test-hold 11/11, test-agegate 12/12, test-resize PASS, beats 5/5 live | verify_state.sh |

## 2. NOT done (do not believe a summary that says otherwise)

- slice-1 review fixes still open: #7 insets render into the full-screen target and get squeezed (MEASURED: spacing 2.5 px, width 1 px, moire); #6 outline is in drawing-buffer px (thinner at dpr 2) and uses screen size, not the render target; #17 hatch lines use the SKINNED position and swim over moving limbs; #11 sin() hash precision at large arguments; #8 presets hatch.mapmaker/mapwalk/maprest use the broken Xbot retarget or .local files; #5 right sleeve twists ~120 deg at the elbow (needs dress.py parallel transport + Blender rebuild + re-bake of the walk); #9 codex_img.sh exits 0 on failure and can report a stale image; #10 inktrail bleed not dt-scaled; #14 inkify '#hex' eaten by shells; #15 probe-story never fails; #16 shot.mjs exits 0 on a missing model or page error, has no --dpr. (#12, #13 fixed in measure v2.)
- after those: re-run gate v2 on every beat + figure-only render and record the numbers.
- visual audit fix #3: the character (hood, robe trail, face detail, arm swing; head reads bald from below in the red beat).
- slice 2 remaining: crumble transition, product carousel, glass refraction.
- upgrades: GPU quality tiers, panels that pop into 3D, DOM text mirror/WebVTT, hatch direction from a baked attribute, smoothed-normal outlines/Sobel inner lines, SVG engraver, WebGPU compositor, three.js r187 (due 2026-10-21) re-test at dpr 1 and 2, easing table from the reference bundle into story.js.
- kit packaging; proof page on the user's topic (user has not picked a topic); a human listening test (the user); real iPhone test (not possible here).

## 3. facts most likely to get twisted (check before repeating them)

| easy to misremember | the truth |
|---|---|
| "we used Mixamo" | no: the shipped walk is Quaternius CC0; Mixamo-derived Xbot walk is local-only test material |
| "Images 2.5 in Codex" | no: Codex 0.162.1 still gives gpt-image-2 on a ChatGPT login; 2.5 needs an API key |
| "Kokoro is outdated, switched" | no: kept, verified Elo 1065 +-11 on Artificial Analysis (tied best commercial open weights that fit); Step Audio EditX (1097) is 3.5 B params, does not fit |
| "ctc-forced-aligner for VO timings" | no: its default model is CC-BY-NC; Kokoro's own timestamps are used |
| "red bed mix -22.6 passed" | that was a lucky 4 s window; the true mix was -19.5 until motif went to 0.6 |
| "all D5 gates passed" (before 2026-10-11) | measured by gate v1, which had holes; re-run with v2 is still TODO for the beats |
| "the map beat passes solid share" | no: 77-79 vs 85-91, a deliberate choice by eye (engraved band) |
| "title plate black 88-100%" | no: live reference frame ~67%; ours 66.5% in-panel (the 88-100 came from crops) |
| "speed 0.92 VO" | no: 1.0 |
| "footsteps from foot bones" | no: from the clip's precomputed plant phases crossed by the beat's walk time |
| "the reviewer findings were fixed because the reviewer said so" | every one was reproduced by the main session first; slice-1 ones are mostly still OPEN (section 2) |
| "tests prove the fixes" | tested on the old code: age gate 2-digit, hold focus, hold blur-release, music volume all FAIL on the old code; touch tap does NOT (Chromium auto-resumes; the iOS fix rests on the spec) |

## 4. where things are

local only (never pushed): original/ (reference site files, audio capture, ours-vs-ref image), research/r2/D5-frames, research/m1/frames, lab/public/models (Xbot, Soldier), lab/public/chars/*.local*.glb, art/character/sources (Quaternius zip glb), lab/fonts-src, build/, .venv (audio-as-code), .venv-vo (Kokoro, torch CPU).
