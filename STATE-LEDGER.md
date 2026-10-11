# STATE LEDGER (2026-10-11): what is TRUE, with evidence. a compaction summary can twist facts; this file + `bash tools/verify_state.sh` win.

rule after any compaction: run `bash tools/verify_state.sh` (full, ~10 min) or `--quick` (no browser), read this file and the LOG tail, and believe only what checks out. if this file and the disk disagree, the disk wins; fix this file.

## 1. done, with evidence

| claim | evidence (commit / file / command -> expected) |
|---|---|
| repo github.com/harshgounder/santioni-look-kit, PRIVATE, branch master, no Claude attribution | verify_state.sh git section |
| story beats in order: title (1.25 screens), fog (2.5), night (1.25), red (2), crumble (2), inks (2.5), map (4, the hold beat) | lab/src/scenes/story.js `const beats`; beats.mjs prints 7 rows |
| captions = VO lines come from ONE file | lab/src/scenes/story-script.json (title "The mapmaker", 4 beats, map caption 2 appears after the hold) |
| character: MPFB CC0 body + CC0 Monk's robe + raised hood (default since 2026-10-11; the scripted coat + hat is MM_OUTFIT=coat); SHIPPABLE walk = Quaternius Universal Animation Library `Walk_Loop`, CC0 (License.txt in the zip), Standard 1.0 from the Godot store, retargeted with a Rigify name map | commit 1279d50; art/character/SOURCES.md; lab/public/chars/mapmaker-walk(.min).glb |
| NOT Mixamo: no Adobe login was ever used; the old Xbot (Mixamo-derived) walk is LOCAL ONLY, git-ignored | .gitignore `lab/public/chars/*.local*.glb` |
| walk ground speed 1.081 m/s (1.44 m stride, 1.333 s clip); fog walk is SCRUBBED by scroll at that speed; 2 foot plants (0.644 s right, 1.311 s left) | lab/tools/stride.mjs; window.__world.plants |
| sound: 33 files in lab/public/audio/manifest.json = 7 loops (drone-low, fog-air, night, motif, wind, pen-scratch, rumble) + 18 one-shots (tick-1..6, step-1..6, whoosh, tear, stamp, ui-click, crack, clink) + 8 voice clips (fog-1, fog-2, night-1, red-1, crumble-1, inks-1, map-1, map-2) | verify_state.sh manifest check |
| music stems made with audio-as-code 0.4.0 (MIT); SFX numpy; loops ship padded (pad 0.5 s) at 128k Opus / 160k AAC; gate decodes both and checks the loop seam | tools/sound/build_sound.py; `.venv/bin/python tools/sound/build_sound.py --reencode` -> "0 gate failures" |
| voice: Kokoro-82M (Apache-2.0) voice af_heart, speed 1.0 (NOT 0.92: hexgrad/kokoro#344 phantom vowel); spaCy en_core_web_sm 3.8.0; mono files at -20.5 LUFS (= -17.5 as played); last word clamped to measured speech end | tools/sound/build_vo.py; .venv-vo (Python 3.12) |
| loudness convention: LUFS per SHIPPED file; mono reads 3.01 dB under the same signal on 2 channels | art/SOUND-BIBLE.md |
| bed mix per beat (computed from file LUFS + gains): title -26.1, fog -24.1, night -23.0, red -22.2, crumble -24.5, inks -25.2, map -26.8 (band -27..-21; rerun 2026-10-11 after compaction). red motif gain is 0.6 (at 1.0 it was -19.5) | test-sound "every beat bed mix" check |
| runtime audio v2: duck is its own node; mono one-shots x sqrt2 through the StereoPanner (measured -3.01 dB); unlock on pointerup/click/Enter/Space; label from ctx.state | lab/src/audio/audio.js header; archive/audio.v1.js is the buggy one |
| age gate: DOB needs a 4-digit plausible year (2-digit year bypass FIXED); focus goes to the h1 after passing | test-agegate 12/12 |
| hold: 3 s linear fill, 1 s linear drain (read from the reference bundle), scroll locked while holding, ends on keyup anywhere or blur, aria-disabled when done | test-hold 11/11 |
| titles: display face Gloock (OFL) chosen BY MEASUREMENT vs the reference (not Caacupe One / Libre Caslon Condensed, which the audit suggested); letters painted in GL, h1 real | logs/LOG.md 2026-10-11; lab/public/fonts/Gloock-Regular.latin.woff2 |
| ground marks: gouge (night dissolve, carves the figure), wood grain (red), dry brush (title sky, only on dark pixels) | commit ca77df4 |
| art gate = lab/tools/measure.py v2: grey areas of marks <= 6, largest crossing region <= 12, figure-only coarse_share <= 25, regime bands for black/solid | `python3 -I lab/tools/gate_selftest.py` -> PASSED (5/5); art/ART-BIBLE.md section 4 |
| tests at the last full run (2026-10-11 after compaction, at 786980d: 80/80 = 65 quick + 15 browser; the 79 logged at 6b80c89 was the same suite with a dirty tree, so 'working tree clean' was a WARN, not a PASS): test-sound 29/29, test-hold 11/11, test-agegate 12/12, test-resize PASS, probe-story 12/12, test-carousel 11/11, test-tiers 12/12, inset-probe PASS at dpr 1, 2 and after a resize (the resize run judges the outline; the insets are too small there for the spacing check), swim-probe PASS, test-longrun PASS, retarget-probe PASS, trail rate PASS, beats 7/7 live, art gate PASS | verify_state.sh |
| slice-1 review #7 + #6 FIXED: insets render into their own inset-sized target (look/panel.js insetFor), line density scaled by inset height; outline = CSS px x pixel ratio against the ACTUAL target, set per draw (bindOutline, GLSL + TSL). before: outline 0.55-1.64 CSS px, moire; after: 3.1-3.3 at dpr 1 AND 2 (canvas view reads ~3 for outline 4.4, so they match) | lab/tools/inset-probe.mjs (fails on the old code: outline 1.64 / 0.89) |
| #16 FIXED: shot.mjs --dpr; exit 2 on page/console error, model fallback or missing preset (--allow-fallback); main.js preset check by content type (a missing preset used to hang the page) | LOG 2026-10-11 |
| #9 FIXED: codex_img.sh v2 exits non-zero on codex failure / no image, archives an old PROMPT.png to .vN first | tested with a fake codex (LOG) |
| #14 FIXED: inkify takes hex with or without '#', rejects anything else | LOG |
| #10 FIXED: ink trail bleed scaled by dt | lab/tools/test_trail_rate.py (v1 maths: stroke gone at 120 Hz, 0.64 at 30 Hz) |
| #17 FIXED (v2): hatch lines use a baked `hatchPos` = mean skinned pose over the walk (scenes/hatch.js bakeHatchPos), NOT the raw `position` (tried first: hat 4.2x off in units, A-pose packed sleeve lines) | lab/tools/swim-probe.mjs (units per mesh 0.96-1.01, zero slide; v1 skinned slid 0.18 periods/frame) |
| #11 FIXED + uptime bug: sin-free hash (Hoskins, MIT, THIRD-PARTY-NOTICES.md) in all 3 shaders; panel boil state wrapped at 4096 (unwrapped, the marks degraded with uptime: at 100 h the ground strokes were gone) | lab/tools/test-longrun.mjs (fails on the old panel) |
| #5 FIXED: sleeve rings by parallel transport (twist R 118.7 / L 45.8 deg -> 0); both character glbs rebuilt from the CC0 recipe; stride still 1.081 m/s | dress.py prints SLEEVE TWIST on every build |
| reviewer pass on de0c4b1: inset rect snapped to device px; inset-probe --resize (test-resize alone passed with setSize removed); shot.mjs load-time errors + preset typo exit 2 | LOG 2026-10-11 |
| #8 FIXED: retargetFromRest (same rules as art/character/retarget.py) replaces copy-by-name; presets + hatch default use the shipped mapmaker-walk; the borrowed-walk test preset is hatch.borrowed-local | lab/tools/retarget-probe.mjs: 1.5 cm median / 2.0 cm max vs the Blender bake (local only) |
| art gate v2 run on every beat + figure (first time): 3 fails fixed (fog fogAmp 0.46, night ramp 2.94k); all pass; runs inside verify_state | art/GATE-RESULTS.md, lab/tools/gate_beats.py |
| fresh clone from GitHub passes the verifier (after the test-hold shots/ fix) | LOG 2026-10-11 FRESH-CLONE |
| slice 2 crumble: look/crumble.js (three-pinata 2.0.1 MIT fracture at load) + hatch USE_CRUMBLE; story beat 'crumble' (2 screens) with caption, VO, rumble + crack; manifest 31 sounds | verify_state (6/6 beats live, gate incl. crumble), LOG 2026-10-11 |
| visual audit fix #3 (character) DONE via the free route: CC0 MakeHuman Monk's robe + raised hood fitted by MPFB, hem flared, pleats softened, AO as 0.1 m contact shadow at 128 samples; figure gate 18.9 / 17.9 coarse (was 67 with Blender's 10 m AO) | art/character/SOURCES.md, LOG 2026-10-11 |
| slice 2 carousel + glass: 'inks' beat (look/carousel.js, look/glass.js, scenes/inks.js), compositor envAt + refraction; test-carousel 9/9; manifest 33 sounds | verify_state 76/76 |
| GPU quality tiers: adaptive (look/tiers.js), dpr / MSAA / refraction / insets per tier; ?tier=N, ?tier=off, ?dpr disables | test-tiers 12/12 |
| review of crumble + character + carousel: swipe after a cancelled touch changed the ink (fixed, tested); refraction clear, fit panels, target release, build asserts | LOG 2026-10-11, test-carousel 11/11 |
| #15 FIXED: probe-story asserts the 0.5-per-60fps-frame smoothing at 30/60/120/144 Hz with synthetic timestamps + reduced motion; story.js clamps dt >= 0 (an older timestamp pushed the position AWAY from the target: 4 checks fail on the old code) | probe-story 12/12 |

## 2. NOT done (do not believe a summary that says otherwise)

- slice-1 review fixes: ALL 17 closed 2026-10-11 (#12, #13 in measure v2; the rest in section 1).
- character, still open after fix #3: face detail (the hood mostly hides it), real cloth motion (robe trail: Wiggle Bones / cloth bake, research/r4), arm swing. paid AI routes (Meshy, Tripo) are only an OPTION for the user (research/r4/CHARACTER-OPTIONS.md).
- slice 2: all modules done (crumble, carousel + glass on 2026-10-11). their WebGPU/TSL versions wait for the WebGPU compositor (the story was already WebGL-only).
- upgrades (GPU quality tiers DONE 2026-10-11: look/tiers.js, test-tiers): panels that pop into 3D, DOM text mirror/WebVTT, hatch direction from a baked attribute, smoothed-normal outlines/Sobel inner lines, SVG engraver, WebGPU compositor, three.js r187 (due 2026-10-21) re-test at dpr 1 and 2, easing table from the reference bundle into story.js.
- reference elements: 9 partial + 3 not built (see the twisted-facts row and PLAN.md v7 'E').
- kit packaging (tokens.css, package, scene-recipe format, reskin guide); proof page on the user's topic (user has not picked a topic); a human listening test (the user); real iPhone test (not possible here).

## 3. facts most likely to get twisted (check before repeating them)

| easy to misremember | the truth |
|---|---|
| "we used Mixamo" | no: the shipped walk is Quaternius CC0; Mixamo-derived Xbot walk is local-only test material |
| "Images 2.5 in Codex" | no: Codex 0.162.1 still gives gpt-image-2 on a ChatGPT login; 2.5 needs an API key |
| "Kokoro is outdated, switched" | no: kept, verified Elo 1065 +-11 on Artificial Analysis (tied best commercial open weights that fit); Step Audio EditX (1097) is 3.5 B params, does not fit |
| "ctc-forced-aligner for VO timings" | no: its default model is CC-BY-NC; Kokoro's own timestamps are used |
| "red bed mix -22.6 passed" | that was a lucky 4 s window; the true mix was -19.5 until motif went to 0.6 |
| "all D5 gates passed" (before 2026-10-11) | measured by gate v1, which had holes; the v2 re-run FAILED 3 frames (fog, night), fixed, see art/GATE-RESULTS.md |
| "the map beat passes solid share" | no: 77-79 vs 85-91, a deliberate choice by eye (engraved band) |
| "title plate black 88-100%" | no: live reference frame ~67%; ours 66.5% in-panel (the 88-100 came from crops) |
| "speed 0.92 VO" | no: 1.0 |
| "hatch lines use the raw rest `position` (like the reference)" | no: that first #17 fix was wrong (hat 4.2x off in units); lines use the baked `hatchPos` (mean skinned walk pose). the LOG keeps the wrong entry with a CORRECTION below it |
| "the inset 1:1 fix was proven with pixels" | no: outline + spacing were measured; the sub-pixel snap is exact by construction, its old defect could not be shown with pixels |
| "footsteps from foot bones" | no: from the clip's precomputed plant phases crossed by the beat's walk time |
| "the reviewer findings were fixed because the reviewer said so" | every one was reproduced by the main session first; all 17 slice-1 findings are closed; a kept test that fails on the old code exists for #6 #7 (inset-probe), #8 (retarget-probe), #10 (trail rate), #11 (test-longrun), #15 (probe-story), #17 (swim-probe), #1-#3 #12 #13 went into measure v2 (gate_selftest proves the gate judges 5 known defects; which finding each case covers is not mapped); #5 #9 #14 #16 were checked once by hand or by a build print (LOG), no kept test |
| "the verifier has 79 checks" | 80 on a clean tree (65 quick + 15 browser); 79 was a dirty-tree run |
| "slice 2 done = the reference is fully covered" | no: of the 19 reference elements (archive/PLAN.v4.1.md sec 2) 7 are done (frame, hatch, selective colour, insets, captions, crumble, carousel), 9 partial (title: no ink splash; nav pill: no links/active state; badge: no lag; hand: trail only; pick: no hover lift, same module as the carousel; hold: no pour stream; refraction: ground marks, not poster text; age gate: no split heading/tilt; sound toggle: text, not 4 bars), 3 not built (vortex, loader, link underline). first count said 10/6/3; the reviewer found 3 'done' rows missing parts, confirmed in the code; PLAN.md v7 tree |
| "tests prove the fixes" | tested on the old code: age gate 2-digit, hold focus, hold blur-release, music volume all FAIL on the old code; touch tap does NOT (Chromium auto-resumes; the iOS fix rests on the spec) |

## 4. where things are

local only (never pushed): original/ (reference site files, audio capture, ours-vs-ref image), research/r2/D5-frames, research/m1/frames, lab/public/models (Xbot, Soldier), lab/public/chars/*.local*.glb, art/character/sources (Quaternius zip glb), lab/fonts-src, build/, .venv (audio-as-code), .venv-vo (Kokoro, torch CPU).
