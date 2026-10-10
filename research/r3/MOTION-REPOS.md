# r3 / MOTION-REPOS: the "20 motion repos" post, checked against our live WebGL comic kit

date: 2026-10-10. author: research lane agent (read only, nothing installed or run from these repos).
scope: verify each repo in a social post, judge it for OUR kit (a live, scroll-driven three.js r186 comic page, not MP4 rendering), check morluto/rea for our two open gaps (easing per scene, Web Audio graph), then one uniqueness pass.
grades: VERIFIED = I read it at the source (gh api, raw file, official page) today. SECONDARY = from a search excerpt or a third party. UNVERIFIED = claim not checked or not checkable.
dedupe: grepped research/ (SYNTHESIS.md, r1, r2, m1). Known before this file: greensock/gsap-skills, frankxai/awesome-motion-design-agent-skills, the Remotion/HyperFrames video-skill family (all in r2/D2-design-harnesses.md), Theatre.js, Lenis, timesnap / puppeteer-capture (m1/MOTION.md). Everything else below is new.

## 0. bottom line

- 17 of the 20 repos are MP4 video pipelines (Remotion, HyperFrames, Playwright + ffmpeg). None ships anything we should install. What transfers is (1) timing and camera rules with numbers, (2) the "render(t) is a pure function, step it headless, tile a contact sheet, score it" check loop, (3) procedural sound recipes. VERIFIED.
- Our own static pass over the reference bundle (Hydra `TweenManager`) closes most of gap (a): 140 literal tween calls, the full named cubic-bezier table, and 4 custom eases, with durations. REA is not needed for that. VERIFIED (section 4).
- Gap (b), the Web Audio graph: REA has no Web Audio tool and is attach-only (never evaluates page code). The Chrome DevTools Protocol has an experimental `WebAudio` domain that reports nodes, params and connections; that plus our existing puppeteer capture is the direct route. VERIFIED (doc page), not yet run.
- `npx rea-agents setup` is a reviewed, opt-in config writer (backups, dry run), not a postinstall trap, but it pins an `npx -y` MCP server into `~/.claude.json` and drops a skill into `~/.claude/skills`. Not worth it for us. VERIFIED (source read).

## 1. the post itself

| item | finding | grade |
|---|---|---|
| origin | X post by @N01ennn, 2026-10-08 ("Netflix engineers posted 20 GitHub repos ... built for Opus 5.5"), reposted 2026-10-09 by @RoundtableSpace with the same 20 links in the same order | SECONDARY (search excerpt of x.com) |
| "Netflix engineers" | no repo owner is Netflix or claims Netflix ties; owners are solo devs, HeyGen, Remotion AG, GreenSock/Webflow, LottieFiles, Airbnb, Motion Division. The claim is false as worded | VERIFIED (owners via gh api) |
| "built for Opus 5.5" | true only for a few READMEs that mention the model (claude-motion effort table, howseen demo, charlie947 install note). Engines (GSAP 2012, Remotion 2020, lottie-web 2015, motion 2018) predate it | VERIFIED |
| names as given | #6 is `Sunwood-ai-labs` (with s), #18 is `199-biotechnologies/motion-dev-animations-skill`; all 20 resolve | VERIFIED |

## 2. the 20 repos (stars and dates from `gh api repos/...` on 2026-10-10; all rows "new" unless marked known)

| # | real repo | stars | licence | created / last push | what it actually contains | relevant to us? why | one thing to take | grade |
|---|---|---|---|---|---|---|---|---|
| 1 | [whaleyxbt/claude-motion](https://github.com/whaleyxbt/claude-motion) | 240 | MIT | 2026-09-29 / 2026-10-09 | Remotion example + 4 skills (motion-design, review-loop, sound-design, web-sims), a pure-Python sound engine (`sfx/synth.py`: click, pop, whoosh, riser, impact, scratch "pencil on paper", pad; BS.1770 loudness), and `sims/`: one-HTML three.js pages where `render(t)` is pure, `window.SIM.render(t)` stepped by Playwright, `--stills 0,2,5 --cols 4` tiled into one review sheet | yes (partly): the only repo with a live three.js page + headless frame stepping + sound from code. Video output itself is not our goal | the `--stills` contract: expose `window.__lab.render(t)` (we already have `?t=` and `capture()`), render one still per beat key time, tile with ffmpeg `tile=`, look at the sheet, checklist (one focal point, frame 0 strong, nothing blown, text readable at phone width). Also `scratch()`: band noise 3.8 kHz +/-1.4 kHz wobble, gated by `sin^3` at 7.5 Hz = pen strokes, an ink-comic sound we can port to Web Audio | VERIFIED |
| 2 | [howseen-ai/claude-motion-design](https://github.com/howseen-ai/claude-motion-design) | 384 | MIT | 2026-09-27 / 2026-10-04 | one 34 KB SKILL.md: `window.seek(t)` films, Playwright render with subframe motion blur, Mixkit music/SFX scraping, a "remake mode" that copies a reference video shot by shot, critique loop with 1-10 scores | partly: video pipeline, but its QA section is the most concrete "agent checks its own frames" text in the set | `pops` check: frame-diff spikes > 3x neighbours, plus a one-frame flash detector (frame n differs from both neighbours while n-1 ~ n+1). Also "judge != builder": run critique in a fresh read-only subagent and have it restate the message from frames alone. Camera: zoom keyed in log space, never zoom in then out back to back | VERIFIED |
| 3 | [charlie947/motion-graphics-skills](https://github.com/charlie947/motion-graphics-skills) | 156 | MIT | 2026-09-26 / 2026-09-30 | 13 skills for 8 s looping HTML effects with `window.seek(s)`, a style validator script (no em dashes, no `/Users/` paths) | partly: effect recipes are SaaS UI morphs, not comics | the 3-frame liveness check: capture t = 0, 1, 2.2; if any two match, part of the effect is not running. For us: three scroll positions inside one beat must all differ, or a beat is dead | VERIFIED |
| 4 | [haidrrrry/claude-remotion-skill](https://github.com/haidrrrry/claude-remotion-skill) | 347 | MIT | 2026-06-13 / 2026-08-12 | Remotion skill + `motion-patterns.md` (entrance, stagger 3-6 frames, exits faster, idle breathing, motion blur > 30 px/frame) + `gen-sfx.mjs` (Node WAV synth) | no for the engine, yes for one sync rule | "SFX 2-3 frames BEFORE the visual lands" (33-50 ms lead at 60 fps). Our VO/SFX module should fire hits slightly ahead of the visual beat | VERIFIED |
| 5 | [t3knobox/klik-anim-skill-creation](https://github.com/t3knobox/klik-anim-skill-creation) | 45 | none (all rights reserved) | 2026-08-03 / 2026-08-06 | 59 KB animation-law skill, a camera skill (klik-cam), a Remotion method; scripts `lint-motion.mjs` (static motion lint) and `measure-motion.py` (motion energy from rendered frames) | yes for principles, read only: no licence, so take facts and numbers, never text or code | (a) duration bands: micro 120-240 ms, small 320-480, panel 560-880, scene 800-1200, camera phrase 1.6-3.6 s; exits 60-70% of entry; (b) rest ratio: 40-60% of the piece is holds, measured from frame-diff energy (`tblend=difference` + `signalstats` YAVG, threshold p10 + 0.35 x (p90 - p10)); (c) camera: dolly-zoom keeps the subject size with `s = (P - c)/P`, one per piece; moves come in pairs (dolly + roll, truck + pan); roll rationed to about +/-0.9 deg | VERIFIED |
| 6 | [Sunwood-ai-labs/hyperframes-motion-reel-skill](https://github.com/Sunwood-ai-labs/hyperframes-motion-reel-skill) | 79 | MIT | 2026-09-29 / 2026-09-29 | one Japanese SKILL.md: 120 BPM / 60 fps showreel on HyperFrames, GSAP timeline with one `ease:"none"` proxy tween that calls `render(t)` | no: video only, one-day repo | the proxy-tween pattern (one linear master tween drives a pure `render(t)`), which is what our story already does with scroll progress | VERIFIED |
| 7 | [AbubakrChan/product-launch-motion](https://github.com/AbubakrChan/product-launch-motion) | 127 | MIT (+NOTICE) | 2026-07-27 / 2026-08-27 | 12 reference files (motion grammar, camera rig, sound and mastering, QA), GSAP compositions on HyperFrames | partly: the grammar and QA files are engine-free | (a) easing table by job: entrance `power3.out`, exit `power2.in`, camera / long travel `power1-2.inOut`, one sanctioned bounce `back.out(1.4-2.4)`, clocks `none`; (b) anticipation: 8 px, 0.05 s against the move, never on text; (c) "gate with the grade off, ship with it on": run contrast checks with the grain/grade overlay disabled, because the overlay fools the sampler (applies to our multiply grain pass and measure.py) | VERIFIED |
| 8 | [cth9191/animate](https://github.com/cth9191/animate) | 335 | MIT | 2026-10-04 / 2026-10-05 | Claude plugin: single-file canvas videos in 7 styles, including a **crosshatch ink** style (line boil on 2s, hatch/cross/stipple clipped in shapes shaded by a density function, paper grain); a storyboard renderer that draws each beat with the real `renderFrame(t)`; a Web Audio score (`OfflineAudioContext`, biquads, convolver) with an RMS -17 dBFS stage and look-ahead limiter at -1 dBFS | yes: closest look and the only sound-in-code that is already browser Web Audio | (a) storyboard = the real renderer at each beat's key time, tiled with notes, for user thumbs up/down (we can do this per beat with shot.mjs --scroll); (b) "silence before the payoff, loudest on the payoff", "busiest moment is not the loudest"; (c) `review.mjs` DEAD BEATS: flag still stretches longer than 2-4 s | VERIFIED |
| 9 | [iart-ai/motion-design-skills](https://github.com/iart-ai/motion-design-skills) | 98 | MIT | 2026-06-22 / 2026-06-22 | 8 skills (principles, beat sync, colour, logo, After Effects, Remotion), `seek-shot.sh` (`?t=N` screenshots), `contact-sheet.sh` | partly: reference tables only | its `easeOutCubic` is `0.33,1,0.68,1` (easings.net), while Hydra's `easeOutCubic` is `0.215,0.61,0.355,1` (Penner/Ceaser). Same name, different curve: our kit must store bezier numbers, never names | VERIFIED |
| 10 | [nateherkai/hyperframes-student-kit](https://github.com/nateherkai/hyperframes-student-kit) | 1277 | MIT + brand-asset carve-out (shows as NOASSERTION) | 2026-04-18 / 2026-09-28 | 15 skills for editing talking-head footage (silence cuts, transcript retiming), 406 motion-graphics cards, HyperFrames templates | no: footage editing | nothing for the page; brand assets in it are not licensed for reuse | VERIFIED |
| 11 | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | 60025 | Apache-2.0 | 2026-03-10 / 2026-10-10 (tag v0.8.145) | HTML + seekable animations to deterministic MP4; 21 agent skills; `hyperframes check` gates (lint, runtime, layout, motion "still moving at frame boundary", contrast) | no for the page: it renders video, and its seek adapters assume a time-driven page, not scroll | the gate list as a checklist idea only (we already have measure.py + probe scripts) | VERIFIED (README) |
| 12 | [remotion-dev/remotion](https://github.com/remotion-dev/remotion) | 62937 | Remotion License (shows NOASSERTION): free for individuals and orgs up to 3 people, company licence from 4 people | 2020-06-23 / 2026-10-10 | React video framework | no: video. Licence would also bind a client project later | nothing | VERIFIED (repo) / SECONDARY (licence FAQ via search) |
| 13 | [remotion-dev/skills](https://github.com/remotion-dev/skills) | 4988 | none in repo | 2026-01-19 / 2026-10-07 | official Remotion agent skills (best practices, captions, "interactivity" = Remotion Studio editable props) | no | nothing | VERIFIED |
| 14 | [greensock/GSAP](https://github.com/greensock/GSAP) + [greensock/gsap-skills](https://github.com/greensock/gsap-skills) | 28994 / 16117 | GSAP Standard "No Charge" licence (Webflow, effective 2025-04-30, all plugins free incl. commercial; bans use in no-code visual animation builders that compete with Webflow) / skills MIT | GSAP 2012-09-21 / 2026-04-13 (v3.15.0 on npm); skills 2026-03-04 / 2026-07-29 | animation library; the skills are known from r2/D2 | partly, known: SYNTHESIS already picks GSAP 3.15 + ScrollTrigger. New fact only: the licence clause means a future "visual story builder" UI on top of our kit must not lean on GSAP | keep GSAP behind the story module's own easing table (numbers), so the kit never depends on GSAP names | VERIFIED (gsap.com licence page) |
| 15 | [LottieFiles/motion-design-skill](https://github.com/LottieFiles/motion-design-skill) | 2059 | MIT | 2026-03-12 / 2026-05-18 | engine-agnostic motion principles: duration by element, distance scaling, enter/exit ratio, springs, stagger budgets, material easing, ambient patterns, quality checklist | yes, small: clean numeric tables, MIT | distance-duration scaling 50 px 0.8x, 100 px 1.0x, 200 px 1.3x, 300 px 1.5x, 400 px 1.6x, full screen 1.8-2.0x; exit 65-75% of entrance; total stagger under 500 ms; "1/3 rule": no unbroken motion over 1/3 of the container, max 1/3 of elements active at once; ambient float +/-5-15 px at 3-5 s per cycle | VERIFIED |
| 16 | [frankxai/awesome-motion-design-agent-skills](https://github.com/frankxai/awesome-motion-design-agent-skills) | 35 | CC0-1.0 | 2026-06-18 / 2026-10-10 | link list + a few thin skills + rubrics | known (r2/D2 said skip). New fact: `rubrics/site-motion-excellence-gate.md` is written for live sites | its automatic fails fit our kit: "scroll pinning traps reading", "the page is weaker when motion is disabled", "no visual proof was inspected"; and the "Still Frame: strong enough to ship static" score (our reduced-motion stills must pass on their own) | VERIFIED |
| 17 | [Barty-Bart/motion-graphics](https://github.com/Barty-Bart/motion-graphics) | 563 | MIT + OFL fonts + Lucide ISC (shows NOASSERTION) | 2026-09-25 / 2026-10-08 | B-roll cutaways and transparent panels over talking-head video; `inspect_video.py` finds empty screen regions; object separation skill | no | nothing for us. Note `setup.sh` runs `pip install --break-system-packages numpy` as a fallback | VERIFIED |
| 18 | [199-biotechnologies/motion-dev-animations-skill](https://github.com/199-biotechnologies/motion-dev-animations-skill) | 137 | MIT | 2025-11-07 / 2026-03-30 | Motion.dev (React) skill: springs 300-400 / 20, scroll reveal via `whileInView`, parallax via `useScroll`; plus leftover files (`SKILL.md.backup`, `DEPLOYMENT_STATUS.md`) | no: React DOM UI; our story is vanilla + WebGL. May be outdated (7 months, React-only) | nothing beyond generic spring presets | VERIFIED |
| 19 | [motiondivision/motion](https://github.com/motiondivision/motion) | 33930 | MIT | 2018-11-16 / 2026-10-09 (npm 14.1.0) | Motion (ex Framer Motion), vanilla + React | partly: its vanilla `scroll()` and `animate()` could drive DOM captions, but we already have our own scroll smoothing and GSAP picked | nothing new; do not add a second animation library | VERIFIED |
| 20 | [airbnb/lottie-web](https://github.com/airbnb/lottie-web) | 32184 | MIT | 2015-02-20 / last push 2025-09-01, last commit on default branch 2024-11-19, npm 5.13.0 (2025-05) | After Effects / Lottie JSON player | partly at most: r2/D6 already lists Grease Pencil to Lottie for 2D ink accents. The player itself looks maintenance-only; may be outdated | if we ship Lottie ink accents, check LottieFiles' newer dotLottie player first | VERIFIED (dates) |

## 3. the extra three: rea, unbuild, video-shotcraft

| repo | stars | licence | created / last push | what it is | relevant? | grade |
|---|---|---|---|---|---|---|
| [morluto/rea](https://github.com/morluto/rea) | 57746 | MIT | 2026-04-14 / 2026-10-10; npm `rea-agents` 6.3.0 (2026-10-10) | MCP server + CLI + skill "reverse-engineer-anything": native binaries (Hopper / Ghidra / IDA), JS/Electron static analysis, websites over CDP, HAR captures, .NET, APK, firmware. 133 MCP tools in 5.0.0 (docs) | partly: its website tools are passive CDP observers; useful idea (V8 coverage window), not needed as an install. See section 3a | VERIFIED |
| [detreaba/unbuild](https://github.com/detreaba/unbuild) | 6 | none | 2026-04-08 / 2026-04-08 | Next.js app + `npx unbuild-dev <url>`: an LLM writes a "blueprint + CLAUDE.md + build prompt" for any site or repo; website mode renders with Playwright on their server (unbuild.tech) | no: one-day repo, no licence, sends the target to a hosted LLM service, outputs prose not measurements | VERIFIED |
| [Vincentwei1021/video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft) | 11100 | Apache-2.0 | 2026-07-19 / 2026-10-05 | Remotion product-video skill: shot recipe cards, 214 motion previews, an "Ink Press" theme, bundled MP3 music and SFX with an attribution file | no for the page (Remotion video). The bundled audio has per-file third-party terms; do not lift any of it | VERIFIED (README, tree) |

### 3a. rea in detail (read: README, install.sh, docs/installation.md, docs/web-runtime.md, docs/browser-observation.md, src/application/SupportedClients.ts, SetupClients.ts)

website tools (all attach to a browser YOU start with `--remote-debugging-port`, loopback only; REA never launches, clicks, evaluates or mutates the page):

| tool | what it returns | use for our gaps |
|---|---|---|
| `list_browser_targets`, `inspect_web_page` | DOM, accessibility tree, scripts, resources, network/console metadata, workers, storage key names | nothing we lack (capture.mjs already reads layout) |
| `analyze_web_bundle` | static parse of loaded scripts: chunk edges, routes, endpoint candidates, vendor fingerprints, source maps | no easing or audio extraction; our bundle has no source map |
| `observe_web_session` | ordered navigation / lifecycle events in a window | no |
| `observe_web_execution` | V8 precise coverage for a time window: every executed function/block range with call counts, plus request initiators | the one interesting idea for gap (a): arm a window, scroll through ONE scene, get the list of functions that ran with counts. Docs warn it disables optimised execution and changes timing, so do it separately from timing captures. We can call the same CDP methods (`Profiler.startPreciseCoverage` with `callCount` + `detailed`) from our own puppeteer script without REA |
| `inspect_web_event_listeners` | listeners on one CSS selector with source coordinates | could locate the hold-to-pour pointer handlers |
| `capture_web_screenshot`, `compare_web_screenshots`, `compare_web_captures` | PNG + bounded pixel diff | we already have shot.mjs + measure.py |
| Web Audio | **no tool**. Nothing in docs or source names AudioContext or the CDP `WebAudio` domain | does not help gap (b) |

what `npx rea-agents setup` writes (VERIFIED from docs + `SupportedClients.ts`):
- interactive plan first, nothing written until approved; `--dry-run` prints the plan; Ctrl-C makes no change.
- Claude Code: adds `mcpServers.rea` to the user file `~/.claude.json` (or `$CLAUDE_CONFIG_DIR/.claude.json`), command pinned to `npx -y rea-agents@<exact version> mcp`, plus env entries for any detected Ghidra / JDK / Hopper paths. Backup kept as `~/.claude.json.rea.backup`; atomic write; read-back check.
- copies the skill to `~/.claude/skills/reverse-engineer-anything/` (other clients: `~/.agents/skills`, `~/.codex`, etc.).
- optional, separate approval: installs Hopper (commercial, demo mode) on Linux into `/opt/hopper` or `~/.local/share/rea/hopper`, run on a private Xvfb display; never installs Ghidra/Java/Python.
- cache/state under `~/.rea`; `rea uninstall [--purge-data]` removes REA-owned entries only.
- `install.sh` (the `curl | bash` route) only runs `npm install --global rea-agents@<latest tag>` into `~/.local` on Linux, checks the version, then starts `rea setup` if a TTY exists.
- npm package has no `preinstall` / `install` / `postinstall` script (only `prepare`, which npm runs for git installs, not registry installs). VERIFIED via `npm view rea-agents scripts`.

risk notes: an `npx -y ...@version` MCP server in user scope runs on every Claude Code start with your user rights; the version is pinned (good) but a 6-month-old project at 57.7k stars and 6.3.0 releases moves fast. Star velocity is unusual (README celebrates 50k); treat popularity as UNVERIFIED signal. Verdict: do not install for this project; copy the coverage-window idea into our own script.

## 4. gap (a) and (b): what works without REA

### 4a. easing inside the reference bundle (static pass, reference only, nothing copied into the kit)

method: regex over `original/site/app.1782836328290.js` (2.09 MB, no source map) for literal `tween(target?, {props}, ms, "ease", delay?)` calls in all three forms (global `tween`, element `.tween`, shader `.tween`), plus `TweenManager.CubicEases` and `TweenManager.addCustomEase`. Pattern used (python3 -I, read-only): `tween\((?:[^,()]{1,80},\s*)?\{[^{}]{0,240}\},\s*(NUM)\s*,\s*"(\w+)"(?:\s*,\s*(NUM))?` with NUM = `\d+(?:\.\d+)?(?:e\d)?`, and `addCustomEase\(\{name:"(\w+)",curve:"([^"]+)"`. The throwaway script lived in the session scratchpad and is not kept. VERIFIED (run today).

| ease name | literal calls | median duration | range | bezier as defined in the bundle |
|---|---|---|---|---|
| easeOutCubic | 62 | 500 ms | 200-3000 ms | 0.215, 0.610, 0.355, 1.000 |
| easeInOutCubic | 44 | 1000 ms | 600-2000 ms | 0.645, 0.045, 0.355, 1.000 |
| speedUpEase (custom) | 14 | 3000 ms | 3000-6000 ms | 0.52, 0.02, 0.02, 1.00 |
| collectionEase (custom) | 5 | 2000 ms | 667-3000 ms | 0.30, 0.09, 0.00, 1.05 (a second definition 0.22, 1.00, 0.36, 1.00 also exists) |
| easeInOutSine | 4 | 1000 ms | 1000 | 0.445, 0.050, 0.550, 0.950 |
| linear | 3 | 3000 ms | 1000-5000 | n/a |
| easeInOutQuart | 2 | 1000 ms | 1000 | 0.770, 0.000, 0.175, 1.000 |
| easeOutSine | 2 | 5000 ms | 1200-5000 | 0.390, 0.575, 0.565, 1.000 |
| textBoxEase (custom) | 2 | 800 ms | 800 | defined twice: 0.14, 1.00, 0.34, 1.00 and 0.45, 0.30, 0.16, 1.00 |
| easeOutQuint | 1 | 3000 ms | | 0.230, 1.000, 0.320, 1.000 |
| easeOutBack | 1 | 2000 ms | | 0.175, 0.885, 0.320, 1.275 |
| productsEase (custom) | 0 literal | | | 0.22, 1.00, 0.36, 1.00 |

reading: the house style is out-cubic at ~500 ms for UI/text and in-out-cubic at ~1 s for state moves; long 3-6 s "speedUp" moves use a very late, sharp curve (fast finish); nothing bounces except one `easeOutBack` and the 1.05 overshoot on collectionEase. Library-level default when an ease is missing: `easeOutCubic`; a snap helper defaults to `friction .5`, `easeTime 500`. Limits: only literal calls are counted; many tweens pass `time`/`ease` variables, and scroll-scrubbed scene motion does not go through `tween` at all, so per-scene camera curves still need the runtime pass below. Which custom definition wins when a name is registered twice is UNVERIFIED (addCustomEase checks existing names; I did not trace the branch).

runtime pass (not run, proposal): in `lab/tools/capture.mjs`, before navigation, add an init script that traps `window.tween` (the bundle sets `window.tween = this.tween`) and `TweenManager.addCustomEase`, wraps them, and logs `{t: performance.now(), scrollY, ms, ease, delay, propKeys}` per call while scrolling scene by scene. That gives per-scene durations and eases including the variable ones. Optional second run: CDP `Profiler.startPreciseCoverage({callCount:true, detailed:true})` armed for one scene's scroll window to see which update functions run (the REA idea, done ourselves; it perturbs timing, so never in the same run as the timing log).

### 4b. Web Audio graph of the reference (method, not run)

- CDP has an experimental `WebAudio` domain: `WebAudio.enable`, events `contextCreated`, `audioNodeCreated` (nodeType, inputs/outputs, channelCount), `audioParamCreated` (paramType, default/min/max), `nodesConnected`, `nodeParamConnected`, `getRealtimeData` (renderCapacity). Source: https://chromedevtools.github.io/devtools-protocol/tot/WebAudio (undated living doc). VERIFIED (doc page).
- In puppeteer: `const s = await page.createCDPSession(); await s.send('WebAudio.enable'); s.on('WebAudio.nodesConnected', ...)` then pass the gate, scroll, hold, and write nodes + edges to JSON. Gives structure, not automation values.
- For automation (what the bundle does with `setTargetAtTime`, 16 literal calls, smoothing constants like `_droneSmoothing` 0.6 s on unsuppress), wrap `AudioParam.prototype.setTargetAtTime / linearRampToValueAtTime / setValueAtTime` in the same init script and log `(paramType, target, time, constant)`.
- Visual check by hand: Google's Audion DevTools extension (https://github.com/GoogleChrome/audion, Apache-2.0, 393 stars, pushed 2026-06-24) draws the live graph. Not for headless use.
- Static hints already visible (counts in the bundle): AudioContext 3, createGain 16, createBiquadFilter 1, createStereoPanner 1, no convolver, no compressor, no Howler; mix crossfades between "drone" layers by `baseGain` with `setTargetAtTime`. The AUDIO.md lane owns the interpretation.
- headless note from m1/MOTION.md: the ~20 .ogg loads hang in headless Brave unless capture.mjs serves them; the same interception is needed here or no nodes will be created.

## 5. motion and timing rules worth encoding in `story/story.js` (scroll-driven, so "duration" becomes "screens of scroll" except for triggered tweens)

| rule | numbers | where from | fits us how | grade |
|---|---|---|---|---|
| store curves as bezier numbers, not names | Hydra easeOutCubic 0.215,0.61,0.355,1 vs easings.net 0.33,1,0.68,1 | bundle + iart-ai | `story/ease.js` exports the reference table above by number | VERIFIED |
| triggered UI/text default | out-cubic, ~500 ms; state moves in-out-cubic ~1 s | bundle (4a) | caption boxes, badge, nav pill | VERIFIED (measured) |
| exits shorter than entries | 60-75% of the entry (claude-motion says ~50%) | klik-anim, LottieFiles, claude-motion | panel slide-out vs slide-in | VERIFIED |
| distance scales duration | 100 px 1.0x, 400 px 1.6x, full screen 1.8-2.0x | LottieFiles | inset rise and panel slide lengths | VERIFIED |
| anticipation | 8 px / 0.05 s against the move, never on text | product-launch-motion | character turn, hold-to-pour cup tilt, not captions | VERIFIED |
| scroll-scrubbed values stay linear in progress; shape them per beat | ease applied to beat progress, not to scroll | awwwards-skill excerpt ("never linear except ... scroll-scrubbed values"), scroll-rig | our `progress` per beat feeds an ease per property | SECONDARY |
| camera moves are pairs, one hero move per piece | dolly + roll, truck + pan; dolly-zoom once; roll about +/-0.9 deg | klik-cam (no licence, facts only) | night-beat / red reveal gets the single dolly-zoom; other beats truck or pedestal | VERIFIED |
| "put a world point on a screen point" | camera solves for a target framing, never zooms about a point | cth9191/animate craft.md | inset cameras keep the figure's head on a fixed screen point while rising | VERIFIED |
| holds | 40-60% of total time is rest (low motion energy) | klik-anim A6 | per-beat pin length vs move length; measure, don't guess | VERIFIED |
| nothing dead-still | idle life in every hold (line boil 8 fps already; add breathing 0.98-1.02 at 2-4 s, float +/-5-15 px at 3-5 s) | LottieFiles, claude-motion | figure idle sway and fog drift during pins | VERIFIED |
| sound leads picture | SFX 2-3 frames before the visual lands | haidrrrry | hit scheduling in the sound module | VERIFIED |
| silence before the payoff | 0.5-4 s near-silence on a held image, then the loudest hit | cth9191/animate | the night plate before the red beat | VERIFIED |

## 6. "agent checks its own frames" methods we can adopt for headless shot checks

| method | how | from | effort for us |
|---|---|---|---|
| beat contact sheet | one still per beat key scroll y (shot.mjs --page --scroll), tile with `ffmpeg -vf tile=4x2`, read it against a short checklist (one focal point, silhouette rule, caption readable at 360 px wide, nothing blown) | claude-motion sims/capture.mjs `--stills`, cth9191 board.js | small: shot.mjs exists |
| 3-frame liveness | three scroll positions inside one beat; any two identical = dead beat | charlie947 | tiny |
| dead-beat finder | flag scroll stretches with no motion energy longer than X | cth9191 review.mjs | small |
| rest ratio / energy curve | frame-diff energy series (`tblend=difference,signalstats` YAVG) along a scroll capture; rest share 40-60% | klik measure-motion.py (no licence: re-implement the idea) | small, ffmpeg only |
| pops and one-frame flashes | frame n differs from both neighbours while n-1 ~ n+1 | howseen | small; catches panel/compositor glitches between passes |
| grade-off gate | run contrast/caption checks with grain and env plate off, ship with them on | product-launch-motion | tiny: add a `?grain=0` flag to measure runs |
| judge != builder | a fresh read-only subagent scores the sheet and restates the story from frames alone | howseen | process rule, no code |
| numeric frame QA for WebGL scroll sites | black / saturation / flat detection per scroll shot | sainzs/pi-webgl-scroll-site (search excerpt; repo now 404) | already covered by measure.py |

## 7. sound-in-code approaches seen (for the procedural sound/VO module; AUDIO.md lane decides)

| approach | where | runs in browser? | what to take |
|---|---|---|---|
| generator recipes in Python stdlib (state-variable band-pass noise, enveloped sines) | claude-motion `sfx/synth.py` (MIT) | no, offline WAV | the recipes port 1:1 to Web Audio: whoosh = band-pass noise sweeping f0 to f1 with a `sin^2` window; impact = 38 Hz + 60 Hz decaying (tau 70 ms) sine + short low-passed noise, tanh drive; scratch = band noise gated at 7.5 Hz for pen strokes |
| Web Audio score rendered with `OfflineAudioContext`, then looped live | cth9191/animate `kit/score-head.js` (MIT) | yes | pre-render one-shots into AudioBuffers at load, play them on scroll events; RMS normalise to -17 dBFS, limiter at -1 dBFS |
| one timeline file read by picture and sound | claude-motion, Sunwood, cth9191 | n/a | our beats JSON should carry sound cue keys so retiming a beat retimes its sounds |
| levels | claude-motion sound-design skill | n/a | hero hits gain 0.25-0.35, support 0.08-0.2, pad ~0.03 ducked ~65% under the hero moment; one key for all tonal sounds |
| tiny parametric SFX in JS | ZzFX (section 9) | yes, < 1 KB | quick design of UI ticks and pops without files |
| synthesized cues, live in page or offline | majiayu000/stillmotion (section 9) | yes | 14 oscillator + filtered-noise voices on one cue list |

## 8. security and licence flags

| repo | flag | severity |
|---|---|---|
| morluto/rea | `curl -fsSL .../install.sh \| bash` documented; setup writes a user-scope MCP server (`npx -y rea-agents@ver mcp`) into `~/.claude.json` and a skill into `~/.claude/skills`; optional Hopper install; runtime CDP tools need a debugging port you open. Mitigations seen: plan + approval, backups, `--dry-run`, pinned version, no npm install hooks | medium if installed; we do not install |
| whaleyxbt/claude-motion | README tells the agent to "install whatever is missing"; `.mcp.json.example` adds `npx -y @remotion/mcp@latest` and `@playwright/mcp@latest` (unpinned) and an ElevenLabs key slot | low (read only for us) |
| howseen-ai/claude-motion-design | scrapes Mixkit/Unsplash, reads a 21st.dev key from `~/.config/21st.key`, author-specific paths; remake mode copies third-party videos shot by shot | low for us; licence risk if followed |
| Barty-Bart/motion-graphics | `setup.sh` may run `pip install --break-system-packages numpy` | low |
| t3knobox/klik-anim | no licence file: all rights reserved; principles and numbers only | licence |
| remotion | company licence from 4 people | licence (not used) |
| GSAP | Webflow standard licence; no-code visual builder that competes with Webflow is a prohibited use | licence (watch if the kit grows a visual editor) |
| video-shotcraft, nateherkai kit | bundled third-party audio / brand assets with their own terms | licence |
| detreaba/unbuild | analysis runs on a hosted service: the target URL and output go to a third party | privacy |

## 9. uniqueness loop: niche items the post missed that matter for a LIVE scroll WebGL comic

| item | url | date (created / last push or published) | why it matters | grade | new/known |
|---|---|---|---|---|---|
| intframe/scroll-rig | https://github.com/intframe/scroll-rig | 2026-08-14 / 2026-08-15, MIT, 0 stars | ~350 lines vanilla TS + three.js: everything is a function of ONE smoothed progress scalar; `smooth += (raw - smooth) * (1 - exp(-dt * 3.6))` (time constant ~280 ms) for the camera, camera beats, staggered assembly, adaptive quality governor. Contrast: the reference's page scroll closes 0.5 per frame (~24 ms time constant, m1). A second, slower smoothing layer for camera progress is a design question to measure on the reference | VERIFIED (README) | new |
| intframe/scroll-qa | https://github.com/intframe/scroll-qa | 2026-08-14 / 2026-08-15, MIT, 0 stars | Playwright helpers for scroll sites: verify a scroll command really applied, capture pinned sections at the right y, rAF frame pacing and long-frame counts, canvas draw-call counts. Its own note: headless timings are only honest for the main thread (it assumes SwiftShader; we run on the real GPU) | VERIFIED (README head) | new |
| majiayu000/stillmotion | https://github.com/majiayu000/stillmotion | 2026-10-03 / 2026-10-09, MIT, 0 stars | virtual-time frame-exact capture of CSS, SVG and your own WebGL render loop + synthesized sound cues (14 oscillator/noise voices) that play live or render offline from one cue list. Closest to "sound in code on a live page" + exact frames for easing measurement of OUR scenes | VERIFIED (README head) | new |
| CDP WebAudio domain | https://chromedevtools.github.io/devtools-protocol/tot/WebAudio | living doc, experimental | node/param/connection events = the reference's audio graph without reading minified code | VERIFIED | new |
| GoogleChrome/audion | https://github.com/GoogleChrome/audion | 2016-06-17 / 2026-06-24, Apache-2.0, 393 stars | DevTools panel drawing the live Web Audio graph; manual cross-check for 4b | VERIFIED | new |
| KilledByAPixel/ZzFX | https://github.com/KilledByAPixel/ZzFX | 2019-04-01 / 2026-10-01, MIT, 801 stars | < 1 KB, 20-parameter SFX synth in the browser, with a designer web app; good for UI ticks/pops of the age gate and badge | VERIFIED (gh api + README excerpt) | new |
| Codrops: "ZERO: The Engineering Behind a Defiant Interactive Narrative" | https://tympanus.net/codrops/2026/07/17/zero-the-engineering-behind-a-defiant-interactive-narrative/ | 2026-07-17 | scroll-driven WebGL narrative case study (Three.js, GLSL, GSAP, Howler, Draco, Vite) with desktop and mobile performance work | SECONDARY (excerpt) | new |
| Codrops: "Building a Scroll-Driven 3D Gallery Using a Blender Camera Path with Three.js and GSAP" | https://tympanus.net/codrops/2026/07/07/building-a-scroll-driven-3d-gallery-using-a-blender-camera-path-with-three-js-and-gsap/ | 2026-07-07 | camera path authored in Blender and scrubbed by scroll; fits our Blender 5.2 pipeline for per-beat camera moves | SECONDARY (excerpt) | new |
| gomida/DeterministicChromium | https://github.com/gomida/DeterministicChromium | 2026-07-07 / 2026-07-14, BSD-3, 0 stars | Chromium fork experiments for virtual-time headless capture; watch only, a browser fork is too heavy for us | SECONDARY (description) | new |

## 10. take this (top 5, confidence 0-20)

| # | take | from | confidence |
|---|---|---|---|
| 1 | Add a beat contact-sheet check to our shot tooling: one still per beat key y, tiled, plus three automatic tests (3-frame liveness per beat, dead-beat stretch finder, one-frame pop detector) and a grain-off run for caption contrast. Review by a fresh read-only subagent | claude-motion, charlie947, cth9191, howseen, product-launch-motion | 17 |
| 2 | Put the reference easing table into `story` as bezier numbers (out-cubic 500 ms UI, in-out-cubic 1 s state, late-sharp 3-6 s long moves, overshoot only once), then finish per-scene timing with a runtime `window.tween` / `addCustomEase` logger inside capture.mjs | our bundle pass (4a) | 16 |
| 3 | Get the reference Web Audio graph with CDP `WebAudio.enable` + an `AudioParam` automation wrapper in capture.mjs; hand the JSON to the AUDIO.md lane | CDP doc, Audion | 14 |
| 4 | Sound module recipes: pre-render one-shots with `OfflineAudioContext` (whoosh, impact, pen scratch ported from claude-motion), RMS -17 dBFS + limiter -1 dBFS, hits 2-3 frames ahead of the visual, silence before the payoff | claude-motion, cth9191/animate, haidrrrry | 14 |
| 5 | Camera and timing rules for beats: exits 60-75% of entries, distance-scaled durations, one dolly-zoom (red reveal), paired camera moves, insets solved as "world point to screen point", rest share 40-60% measured from frame-diff energy along the scroll | klik-anim / klik-cam (facts only), LottieFiles, cth9191 | 12 |

## 11. gaps

- Not installed or run: any repo, REA, the runtime tween logger, the CDP WebAudio capture. Section 4a numbers are from a static regex only; variable-argument tweens and scroll-scrubbed scene motion are not counted.
- Which of two same-name custom eases (textBoxEase, collectionEase) wins at runtime: not traced.
- The CDP `WebAudio` domain is experimental; whether it fires in headless Brave on this laptop is untested.
- REA: read docs, install.sh and three setup source files; did not read the full Setup.ts transaction code or the MCP catalog; 57.7k stars in 6 months not explained.
- sainzs/pi-webgl-scroll-site (SKILL.md seen in a search excerpt) now returns 404; its scripts could not be read.
- The X post was read through search excerpts only (x.com not fetched directly). "Netflix engineers" has no support anywhere I looked.
- Skimmed, not read in full: howseen SKILL.md sections 9d-11, klik-anim parts A7-A18 and B/C/D, product-launch-motion references 01-03, 06, 09-12, hyperframes docs, remotion skills, video-shotcraft (Chinese SKILL.md headings only).
- Remotion licence terms came from its FAQ via search, not a direct fetch of LICENSE.md.
