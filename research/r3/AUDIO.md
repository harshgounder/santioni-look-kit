# r3 / AUDIO: producing and playing a Santioni-style sound layer from our own audio

date: 2026-10-10. lane: sound + VO for the santioni look kit. nothing of santioni's audio ships; this file is about tools to make our own and play it.

context read first: `r2/UNIQUENESS.md` sections 2, 3, 10 (one Web Audio graph, 15 loops whose gain follows scroll progress, cursor stereo pan, VO queue that waits for scroll idle, word karaoke from `all_timestamps.json`, human VO, ogg/mp3 with mp3 trim, round robins 3 to 7, no `audioSession` in their bundle) and `SYNTHESIS.md` (audio module confidence 14, loudness spec listed as missing).

method: parallel search (3 loops + 1 uniqueness loop, EN + JA + ZH queries), `gh api` for stars / push dates / licences / releases, Hugging Face model API for model licences and dates, GitHub code search for `SKILL.md` files about audio, primary pages fetched for licence text (Stability, Kyutai). nothing installed, nothing run except read-only API calls.

grades: **VERIFIED** = I read the primary source (repo file, model card, licence text, official doc) today. **SECONDARY** = a third-party write-up or search excerpt of a primary page. **UNVERIFIED** = seen in a listing only.

dedupe: r2 already had Howler, Tone.js, three.js PositionalAudio, ElevenLabs TTS-with-timestamps and Forced Alignment, stable-ts example repo, WebVTT, WCAG 1.4.2, `navigator.audioSession`, unmute.js. those appear below only as "known" with new facts.

laptop assumed: CachyOS, GTX 1650 4 GB (Turing: fp16 yes, bf16 and FlashAttention-2 no), 7 GB RAM, Python via uv, Node 22.

## 0. the short version

1. **audio-as-code is further along than the brief says**: v0.4.0 on PyPI 2026-10-06, 70 synthesized instruments (not 49), `aac render --stems DIR`, `--target-lufs`, and a `LoopRegion` + `render_loop_preview()` that measures the loop join. that is exactly a "loopable stems from a score" tool. instrumental only, MIT, 0 GitHub stars (created 2026-10-03). VERIFIED.
2. **Stable Audio 3 small-sfx and small-music (2026-05-20) run on CPU** (433M, 120 s max) and the Stability Community License lets us own and use outputs commercially if our org is under USD 1M revenue and registers. one review site (ChatForest) says commercial needs a separate licence: the primary licence text says otherwise. VERIFIED.
3. **Kokoro-82M gives word timestamps natively** (English only, `KPipeline.join_timestamps` writes `start_ts`/`end_ts` per token from predicted durations), so scratch VO needs no aligner. for a human read: `ctc-forced-aligner` (MMS-300M, CPU) or `Qwen3-ForcedAligner-0.6B` (Apache-2.0, 11 languages). VERIFIED.
4. **Safari 18.4 (2025-03-31) added Ogg Opus and Ogg Vorbis** on iOS 18.4 / macOS 15.4, so santioni's `useOgg` path now covers new iPhones; older iOS still needs an mp3 or m4a fallback. VERIFIED (Apple release notes via search excerpt).
5. **no web loudness standard exists.** the nearest primary numbers: AES TD1008 (speech -18 LUFS, music -16 LUFS track-normalised, true peak -1 dBTP) and Sony ASWG-R001 (portable -18 LUFS, home -24, true peak -1 dBTP). VERIFIED.

## 1. music and stems as code (offline render to loopable stems)

what we need: 10 to 15 loops (drones, wind bed, a jazz-ish motif, scene beds) that start together and loop without a click, rendered as files we own.

| name | url | licence | latest release / push | what it does for us | runs here | grade | new/known |
|---|---|---|---|---|---|---|---|
| audio-as-code (aac) | https://audioascode.com/ ; https://github.com/joaoCarvalho1000/audio-as-code ; https://pypi.org/project/audio-as-code/ | MIT | v0.4.0 on PyPI 2026-10-06; push 2026-10-09; 0 stars | score JSON or Python -> stereo WAV + per-track stems (`aac render score.json -o mix.wav --stems DIR`), MIDI, render report (peak, RMS, clipping, silence), `--target-lufs`, `LoopRegion` + `render_loop_preview(song, region, repetitions=2)` to measure the loop join, ships a `SKILL.md` and `llms.txt` for agents. 70 voices (20 electronic, 16 drums), 44.1 or 48 kHz, 300 s render cap | yes: numpy only, CPU, no model weights | VERIFIED (PyPI page, repo `docs/site/reference.md`) | known, new facts: 70 voices not 49, stems flag, loop join check, LUFS target |
| Stable Audio 3 small-music | https://huggingface.co/stabilityai/stable-audio-3-small-music ; https://github.com/Stability-AI/stable-audio-3 | weights: Stability Community License (outputs owned by us; commercial OK under USD 1M revenue with registration; no using outputs to train other foundation models); code MIT | model updated 2026-10-06; repo push 2026-10-10; paper arXiv 2605.17991 (2026-05-18) | text -> music up to 120 s, inpainting / extend, LoRA training. good for textural beds (drone, room tone with tonal colour) that are tedious to synthesize | probably yes on CPU: README lists "CPU" hardware, 2.27 GB safetensors, a TFLite/LiteRT CPU path for Linux x86. 7 GB RAM is tight but not ruled out. untested | VERIFIED (README table, model card, licence page) | new |
| Strudel (via Wirbel CLI) | https://codeberg.org/uzu/strudel ; https://github.com/dehenne/wirbel | AGPL-3.0 (both). rendered audio is our output, but shipping the Strudel runtime in the site would pull AGPL in | Strudel push 2026-10-09 (1,255 Codeberg stars); `@strudel/web` 1.3.0 (2026-01-18); Wirbel 0.1.0 npm 2026-08-18 | pattern language for loops; Wirbel renders a `.strudel` file to WAV/MP3/OGG headless with `--cycles`/`--duration` and `--json` output for agents. Strudel's own FAQ now lists an "export" tab | yes: Node 20+, Chromium, ffmpeg. sample packs load from the network unless local | VERIFIED (Wirbel README, Codeberg API, npm) | new (Wirbel); Strudel known by name |
| Tone.js `Tone.Offline` | https://github.com/Tonejs/Tone.js | MIT | npm `latest` 15.1.22, repo push 2026-10-04 | render a Tone graph to an AudioBuffer in a browser, then save WAV. fine for synth loops; heavier than needed at runtime | yes in Brave/headless | SECONDARY (offline API from docs knowledge, not re-read today) | known |
| Elementary Audio + `@elemaudio/offline-renderer` | https://github.com/elemaudio/elementary | MIT | repo push 2026-01-19; offline-renderer 4.0.3 (npm modified 2025-10-22) | functional DSP in JS, Node offline renderer for "static file processing". good for generative drones written as code | yes, Node | VERIFIED (README lines) | new |
| Faust + faustwasm | https://github.com/grame-cncm/faust ; https://github.com/grame-cncm/faustwasm | Faust compiler GPL with output exception (NOASSERTION in GitHub); `@grame/faustwasm` LGPL-3.0 | Faust 2.88.0 (2026-09-09); faustwasm 0.19.0 (npm 2026-10-01) | DSP language; faustwasm compiles in Node or browser and "supports offline rendering scenarios". best fit for physical-ish drones, wind, filtered noise beds | yes, Node or CLI | VERIFIED (README) | new |
| Csound 7 (+ `@csound/browser`) | https://github.com/csound/csound | LGPL-2.1; browser pkg Apache-2.0 | 7.0.0-beta.18 (2026-10-01); `@csound/browser` 7.0.0-beta38 (2026-10-07) | classic score+orchestra, `-o file.wav` offline. huge opcode set for granular textures | yes, CPU | VERIFIED (gh, npm); render flag SECONDARY | new |
| SuperCollider (NRT) | https://github.com/supercollider/supercollider | GPL-3.0 | 3.14.1 (2025-11-24), push 2026-10-09 | non-real-time Score rendering; the Designing Sound wikibook is written in SC (section 2) | yes | SECONDARY | new |
| pyo | https://github.com/belangeo/pyo | LGPL-3.0 | push 2026-10-10, no GitHub releases | Python DSP with an offline server mode | likely yes, needs native build | SECONDARY | new |
| DawDreamer | https://github.com/DBraun/DawDreamer | GPL-3.0 | v0.9.0 (2026-08-12) | Python offline render of Faust code and VST hosting | yes on Linux | SECONDARY | new |
| Spotify pedalboard | https://github.com/spotify/pedalboard | GPL-3.0 | v0.9.26 (2026-10-07) | Python effects (reverb, compressor, limiter, filters) for post on rendered stems | yes | VERIFIED (release) | new |
| LatentScore | https://github.com/prabal-rje/latentscore | Apache-2.0 | push 2026-05-29; SIGGRAPH 2026 and NIME 2026 talks | text -> ambient music on CPU, `ls.render("...")` | yes per README (CPU, Python 3.11/3.12) | VERIFIED (README) | new, niche |
| tono | https://github.com/marmikshah/tono | MIT | push 2026-10-04; 6 stars | deterministic Rust engine: SFX, instruments, songs, beat-quantized adaptive music, WebAssembly adapter, Python bindings, Linux-only builds | yes (Linux-first) | VERIFIED (README) | new, niche |
| BeepBox | https://github.com/johnnesky/beepbox | MIT | push 2026-08-07 | browser tracker with WAV export; chip timbre | yes | SECONDARY | new |
| ZzFXM | https://github.com/keithclark/ZzFXM | MIT | push 2023-12-25 (may be outdated) | tiny tracker format on top of ZzFX | yes | VERIFIED (gh) | new |
| glicol | https://github.com/chaosprint/glicol | MIT | push 2025-04-06 (may be outdated) | graph live-coding in Rust/wasm | yes | VERIFIED (gh) | new |
| PyMusicLooper | https://github.com/arkrow/PyMusicLooper | MIT | push 2025-11-01 | finds best loop points in any rendered or generated file, exports loop sample points or intro/loop/outro split. pairs with Stable Audio output, which has no loop guarantee | yes, CPU | VERIFIED (README) | new |
| pyloudnorm | https://github.com/csteinmetz1/pyloudnorm | MIT | push 2026-01-04 | BS.1770 loudness measure + normalise for every stem and VO file in a build script | yes | VERIFIED (gh) | new |

reading: for santioni-style beds the split is code for anything tonal or rhythmic (aac, Faust, Csound), and a CPU diffusion model only for textures that are slow to synthesize, then PyMusicLooper to find a clean loop and pyloudnorm to level it.

## 2. procedural SFX (ink scratch, paper, pen, whoosh, wind, footsteps, UI ticks)

santioni's one-shots: text-box blips x6, footsteps in x7 / out x6, carousel x3, bottle hover x3, `transition_crack`, plus loops for pouring, portal, vortex (r2 section 10). round robins = same recipe, different seed.

### 2a. code recipes and synth libraries

| name | url | licence | latest release / push | what it does for us | runs here | grade | new/known |
|---|---|---|---|---|---|---|---|
| claude-motion `sfx/` engine | https://github.com/whaleyxbt/claude-motion (`sfx/synth.py`, `sfx/loudness.py`, `.claude/skills/sound-design/SKILL.md`) | MIT | push 2026-10-09; created 2026-09-29; 240 stars | pure-stdlib Python generators at 48 kHz: `click`, `key` (typing), `blip`, `pop`, `chime`, `whoosh`, `riser`, `impact`, **`scratch()` "pencil on paper: a sketch or line drawing itself on"** (band-passed noise around 3.8 kHz, 7.5 Hz stroke gating), `pad`, `envelope` (ducking curves). `loudness.py` is BS.1770-4 with true-peak in pure Python; masters to -14 LUFS, true peak -2 dBFS. cue sheets read the same timeline JSON as the picture | yes, stdlib only | VERIFIED (read source) | known, new facts: `scratch()` exists and is the ink-draw sound; loudness code is reusable |
| designing-sound-experiments | https://github.com/materializepath/designing-sound-experiments ; live hub https://unimcom.materialize.fun/designingDSP/ | MIT | created 2026-05-16, push 2026-09-09, 2 stars | 38 Faust -> WebAssembly demos after Andy Farnell's *Designing Sound*: wind, rain, fire, water, footsteps, scraping and grinding, creaking door, impacts, breaking glass, rolling, utensils. 3 to 12 KB wasm each, source shown on page | yes (browser, or compile .dsp with faustwasm in Node to render files) | VERIFIED (README) | new, the closest thing to "Farnell ported for the web, 2026" |
| Designing Sound in SuperCollider (wikibook) | https://en.wikibooks.org/wiki/Designing_Sound_in_SuperCollider | CC BY-SA (Wikibooks) | 2009 onward (may be outdated, still valid DSP) | SC versions of Farnell practicals (pedestrians, phone, wind, fire...) | yes with SC | SECONDARY | new |
| Farnell's original Pd patches | https://mitp-content-server.mit.edu/books/content/sectbyfn/books_pres_0/8375/designing_sound.zip/index.html | book code, MIT Press page (licence not stated on index) | Pd 0.42+ files (old, may be outdated) | the source of all the ports: footsteps, wind, fire, water, motors | yes with Pure Data `-nogui` (not tested) | VERIFIED (index page) | new |
| ZzFX | https://github.com/KilledByAPixel/ZzFX | MIT | npm 1.4.0 (modified 2026-10-01); push 2026-10-01 | 20-parameter one-liner synth under 1 KB; good for UI ticks and blips at runtime, no files | yes | VERIFIED (npm, gh) | known by name |
| jsfxr | https://github.com/chr15m/jsfxr | Unlicense | push 2026-05-05 | sfxr port, WAV export | yes | VERIFIED (gh) | known by name |
| procedural-sounds (no name yet) | https://github.com/m1ckc3s/procedural-sounds | MIT (third-party seeds listed in THIRD-PARTY-NOTICES) | created 2026-08-15, push 2026-08-18, 196 stars | Next.js workbench: generate interface sounds from recipes, keep/delete trains each generator's odds, export WAV or "a few lines of JavaScript", ear-safety ceilings and loudness targets set by listening | yes, Node 24 suggested (we have 22: may need nvm) | VERIFIED (README) | new |
| web-have-sound | https://github.com/NormVg/web-have-sound | MIT | push 2026-08-11, 3 stars | zero-dependency TS library of UI sounds made from Web Audio math | yes | SECONDARY (search excerpt) | new |
| hayao audio engine | https://hayao.dev/create/sound ; https://github.com/hellojanpacan/hayao-js | MIT | page 2026-10-07; repo push 2026-07-11 | agent-first 2D engine whose SFX are one-line "SoundSpecs", songs are notes+mix, with a ZzFX bridge; "Sound Workshop" folder | yes (browser) | VERIFIED (page) | new, niche |
| AgentsORG `sound-family.mjs --provider synth` | https://github.com/AgentsORG/design-engineering (`skills/design-engineering/scripts/sound-family.mjs`) | MIT | push 2026-10-08 | writes a WAV family (`tick`, `tap`, `chime`, `thud`, `pop`, `whoosh`) from one manifest; falls back to synth when no ElevenLabs key | yes, Node | VERIFIED (reference doc) | known, new fact: the synth fallback exists |
| The Spark scroll-speed footsteps (technique) | https://tympanus.net/codrops/2026/01/09/the-spark-engineering-an-immersive-story-first-web-experience/ | article | 2026-01-09 | "Footsteps scale with how aggressively you scroll and fade down when you pause"; train sound pans left to right as it crosses; ambient beds change with altitude | n/a | VERIFIED (Codrops text) | new |

### 2b. local SFX generation models (licence of OUTPUTS is the column that matters)

| name | url | licence (weights / outputs) | date | what it does for us | runs here | grade |
|---|---|---|---|---|---|---|
| Stable Audio 3 small-sfx | https://huggingface.co/stabilityai/stable-audio-3-small-sfx | Stability Community License: "You own any outputs"; commercial use free if org revenue under USD 1M, must register; above that, enterprise licence. gated (accept terms on HF). T5Gemma text encoder under Gemma terms | released 2026-05-20, card updated 2026-10-06 | 433M, CPU, up to 120 s, inpaint/extend. trained on AudioSparx (licensed) + Freesound CC0/CC-BY/CC-Sampling+. for pouring liquid, glass, cork, paper handling, whooshes | probably yes on CPU (README "CPU", H200 peak VRAM 1.69 GB at 5 s, so the 4 GB card may also work in fp16); untested | VERIFIED (card, README, licence text) |
| Stable Audio Open Small | https://huggingface.co/stabilityai/stable-audio-open-small | Stability Community License (same terms) | 2025-05 (may be outdated, superseded by SA3 small) | 341M, 11 s clips, Arm-optimised | yes | SECONDARY |
| Woosh (Sony AI) | https://github.com/SonyResearch/Woosh ; arXiv 2604.01929 | code Apache-2.0, **weights non-commercial** | v3 paper 2026-04-29, push 2026-09-11 | SFX foundation model, text and video to audio, loop generation by looping noise latents | unknown | VERIFIED (paper text) |
| TangoFlux | https://huggingface.co/declare-lab/TangoFlux | **non-commercial research only** (Stability SAO licence + WavCaps academic-only) | ICLR 2026 | 515M text-to-audio | likely fits, but outputs not usable for a client site | VERIFIED (LICENSE.md) |
| Meta AudioGen | https://github.com/facebookresearch/audiocraft | code MIT, **weights CC BY-NC 4.0** | old (may be outdated) | text-to-SFX | not for shipping | SECONDARY (via AgentsORG doc) |

rule for the kit: synthesize first (scratch, ticks, whoosh, wind, footsteps), use SA3 small-sfx only for materials that synthesis does badly (liquid pour, glass clink, cork), and log the model + prompt + seed + licence next to each file.

## 3. voice-over

santioni used a human read (r1/01 says AI voice was rejected). the kit should treat TTS as **scratch VO for animatics and timing**, and as a fallback narrator only with a consented voice. dates and licences from the Hugging Face model API (`/api/models/...`) and repos, read 2026-10-10.

### 3a. local TTS that fits CPU or 4 GB VRAM

| name | url | licence (weights; outputs) | model updated / repo push | narrator quality + notes for us | runs here | grade |
|---|---|---|---|---|---|---|
| Kokoro-82M | https://huggingface.co/hexgrad/Kokoro-82M ; https://github.com/hexgrad/kokoro | Apache-2.0; no output restriction stated | model 2025-04-10, repo 2025-08-06 (may be outdated, still the default pick in June to Oct 2026 guides) | 82M, fixed voices (no cloning), neutral read; **native word timestamps for English** (`lang_code` 'a'/'b' only, `join_timestamps` from `pred_dur`). `kokoro-js` 1.2.1 runs it in the browser | yes, CPU | VERIFIED (source lines 284-328 of `kokoro/pipeline.py`, HF API) |
| Kyutai Pocket TTS | https://github.com/kyutai-labs/pocket-tts ; https://huggingface.co/kyutai/pocket-tts | code MIT; **weights CC-BY-4.0** (attribution); gated; prohibits cloning "without explicit and lawful consent"; each stock voice has its own licence (tts-voices repo) | v3.3.0 2026-09-24; `english_drifting_26-09` head 2026-09-28; training code 2026-08-25 | 100M, voice cloning from a wav, 6 languages, ~6x real time on M4 CPU using 2 cores, streams. drifting model: 0.90% WER, UTMOS 4.37 on LibriSpeech test-clean (vendor numbers). community fork `dpm63/pocket-tts-timestamped` adds word timestamps (2 stars, push 2026-10-08) | yes, CPU; install from the PyTorch CPU index or it pulls ~3 GB of CUDA wheels | VERIFIED (card, blog, gh) |
| Chatterbox Turbo / Nano | https://github.com/resemble-ai/chatterbox ; https://huggingface.co/ResembleAI/chatterbox-nano | MIT; **every output carries Resemble's PerTh neural watermark** | repo push 2026-07-21; Nano created 2026-04-14 | Turbo 350M (English, paralinguistic tags like `[laugh]`), Nano 110M "3x faster than realtime on 8 CPU cores"; zero-shot cloning; Multilingual v3 (2026-06-10, 25 languages) per a secondary guide | Nano: yes CPU. Turbo: likely on 4 GB GPU, untested | VERIFIED (README) |
| MOSS-TTS-Nano | https://github.com/OpenMOSS/MOSS-TTS-Nano | Apache-2.0 | model 2026-04-13, repo 2026-09-06 | 100M, 20 languages, voice cloning, ONNX CPU build, runs in a browser extension | yes, CPU | SECONDARY (fork README + HF API) |
| Kitten TTS mini 0.8 | https://huggingface.co/KittenML/kitten-tts-mini-0.8 | Apache-2.0 | 2026-02-19 | tiny CPU voices, quality below Kokoro (no first-hand listening) | yes | UNVERIFIED (HF API only) |
| NeuTTS Air | https://huggingface.co/neuphonic/neutts-air | Apache-2.0, gated | 2026-08-26 | on-device cloning model | likely yes | UNVERIFIED (HF API only) |
| OmniVoice (k2-fsa) | https://github.com/k2-fsa/OmniVoice | repo Apache-2.0; HF card has no licence tag | model 2026-07-03, repo 2026-10-06, 14.4k stars | 0.6B, 600+ languages per a secondary review | likely yes on 4 GB fp16, untested | SECONDARY |
| Qwen3-TTS 0.6B | https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base | Apache-2.0 | 2026-01-29 | cloning from 3 s and natural-language voice direction ("slow, warm"); a review says 1.7B wants 6 GB | 0.6B: unknown on 4 GB | SECONDARY |
| VoxCPM2 | https://huggingface.co/openbmb/VoxCPM2 | Apache-2.0 | 2026-08-18 | 2B | probably no at 4 GB | UNVERIFIED |
| Piper (piper1-gpl) | https://github.com/OHF-Voice/piper1-gpl | **GPL-3.0** (old rhasspy/piper MIT repo archived) | v1.8.0 2026-09-04 | tiny VITS voices, robotic for narration | yes | VERIFIED (gh) |
| Supertonic 3 | https://huggingface.co/Supertone/supertonic-3 | OpenRAIL-M (use restrictions); code repo now archived under `supertone-oss-archive` | model 2026-05-18, archived repo push 2026-09-09 | fast ONNX, 31 languages | yes | VERIFIED (HF API, gh archived flag) |
| VibeVoice | https://github.com/microsoft/VibeVoice | MIT | push 2026-10-08 | **TTS-1.5B code removed by Microsoft (2025-09-05) and marked "Disabled"**; only Realtime-0.5B remains for TTS; the repo now focuses on ASR | Realtime-0.5B: unknown | VERIFIED (README) |
| not for us (licence) | F5-TTS (CC-BY-NC weights), XTTS v2 (CPML), Fish S2 (research licence), Higgs TTS 3 (non-commercial + creator grant), Orpheus 3B (Apache but ~8 GB) | | | | | SECONDARY / HF API |

**human VO path (the santioni way)**: record on the laptop, clean, align. local cleaners: Rikorose/DeepFilterNet (push 2024-10-17, may be outdated) and resemble-ai/resemble-enhance (MIT, push 2024-12-03, may be outdated). Pocket TTS README itself recommends Adobe Podcast Enhance (cloud) for cleaning reference audio.

### 3b. word-level timestamps for the karaoke caption

target file shape (from santioni's code, r2): per VO id, `words[]` with `type:"word"`, `start`, `end` in seconds. the shader fades each word over 0.4 s, so 30 to 80 ms aligner error is invisible; a 200 ms late start is not.

| name | url | licence | latest release / push | what it gives us | runs here | grade |
|---|---|---|---|---|---|---|
| Kokoro native timestamps | see 3a | Apache-2.0 | see 3a | `start_ts`/`end_ts` per token straight from the synth durations: no aligner, exact by construction for scratch VO. English only | yes | VERIFIED |
| ctc-forced-aligner | https://github.com/MahmoudAshraf97/ctc-forced-aligner | BSD-2-Clause (GitHub); default model `MahmoudAshraf/mms-300m-1130-forced-aligner` (MMS, check model licence before shipping the model, outputs are just numbers) | push 2026-09-07; PyPI 1.0.2 | transcript + audio -> word, sentence or char times, 1100+ languages, `--romanize`. SubtitleEdit added it as its forced-alignment backend (issue #11332, closed completed 2026-09-21) with a measured median word span of 0.24 s vs 0.42 s for faster-whisper DTW on a 57 min talk, ~2 min on 8 CPU cores, and an ASSA `\k` karaoke export | yes, CPU | VERIFIED (README, issue text) |
| Qwen3-ForcedAligner-0.6B | https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6B ; https://github.com/QwenLM/Qwen3-ASR ; arXiv 2601.21337 | Apache-2.0 | model 2026-01-30; `-hf` Transformers port exists | LLM-based non-autoregressive slot filling: word or char times, 11 languages, up to 300 s per call, 80 ms frame grid. paper claims 67 to 77% lower accumulated shift than other aligners on human-labelled sets (vendor claim). accepts transcripts from any ASR | 0.6B: CPU fp32 ~2.4 GB RAM, or GPU fp16 (Turing has no bf16; the card's example uses bf16 + flash-attn, change that) | VERIFIED (card, paper abstract) |
| Montreal Forced Aligner | https://github.com/MontrealCorpusTools/Montreal-Forced-Aligner | MIT | v3.4.3 2026-10-08 | the reference aligner (AssemblyAI's 2026 benchmark harness uses it as ground truth and says its error is ~30 to 50 ms on clean read speech). conda install, not pip/uv | yes, CPU; conda env needed | VERIFIED (release); accuracy SECONDARY |
| whisperX | https://github.com/m-bain/whisperX | BSD-2-Clause | 3.8.7rc1 2026-06-26 | ASR + wav2vec2 alignment in one pass; on 4 GB use a small Whisper model with `--compute_type int8`, or skip ASR since we have the script | yes, reduced model | VERIFIED (gh) |
| aeneas | https://github.com/readbeyond/aeneas | AGPL-3.0 | push 2026-07-25 | old TTS-based sync-map aligner, sentence-level is its strength | unknown (old deps) | VERIFIED (gh) |
| stable-ts | https://github.com/jianfch/stable-ts | MIT | **archived**, last push 2026-05-30 | r2's example repo used it; now archived, so do not build on it | n/a | VERIFIED (gh archived flag) |
| alignment-benchmark (EN+RU) | https://github.com/beshkenadze/alignment-benchmark | n/a | created 2026-03-01, 1 star | small benchmark: mean start deviation MFA 69 ms, ctc-forced-aligner 73 ms, whisperX 82 ms, Qwen3 aligner 86 ms (30 s EN clip, Apple Silicon). too small to rank, but all are inside the 0.4 s fade | n/a | SECONDARY (search excerpt of README) |
| ElevenLabs Forced Alignment / TTS with timestamps | (r2) | paid API | 2026 | known; cloud | n/a | known |

build step, either path: `vo/<id>.wav` + `vo/<id>.txt` -> aligner -> `all_timestamps.json` (words with `type:"word"`) + `vo/<id>.vtt` for the DOM transcript (r2 WCAG note).

## 4. playback runtime in the browser

### 4a. facts that decide the runtime

| topic | finding | source + date | grade |
|---|---|---|---|
| Ogg Opus / Vorbis on Safari | Safari 18.4 "Added support for Ogg Opus and Ogg Vorbis on macOS Sequoia 15.4, iOS 18.4, iPadOS 18.4". caniuse (2026-03 data, Aug 2026 usage) marks iOS 18.4 to 27.x "Supported", desktop Safari still "Partial". a dev blog (frequal.com, undated) reports the 18.4 support as incomplete for recording | https://developer.apple.com/documentation/safari-release-notes/safari-18_4-release-notes (2025-03-31); https://caniuse.com/opus ; https://www.frequal.com/java/OggOpusStillNotWorkingInSafari18_4.html | VERIFIED (release note excerpt, caniuse) |
| gapless loops | MP3 adds encoder padding; AAC adds priming samples; whether `decodeAudioData` trims them differs by browser (Web Audio issue #1091, Jake Archibald's test: Safari trimmed AAC correctly, 2016, may be outdated). Opus and Vorbis decode gapless. Mozilla's padenot: "those are browser bugs" | https://github.com/WebAudio/web-audio-api/issues/1091 (2016); https://github.com/WebAudio/web-audio-api/discussions/2505 (2022-23) | VERIFIED (threads), may be outdated |
| loop trick that always works | decode to an `AudioBuffer`, `source.loop = true`, set `loopStart`/`loopEnd` in seconds to the clean range (export the sample points from PyMusicLooper or aac's loop region) | MDN AudioBufferSourceNode.loop / loopStart; playgama FAQ 2026-09-30 | VERIFIED (MDN) |
| AudioContext `interrupted` state | MDN now documents `state === "interrupted"` and a resume snippet for iOS Safari when the user leaves the page; spec issue #2392 says the WG agreed on the state. a 2025-09-26 report (mediabunny #152, still open) says iOS 26 leaves contexts stuck "interrupted" and the canvas frozen after the notification tray | https://github.com/mdn/content (baseaudiocontext/state); https://github.com/WebAudio/web-audio-api/issues/2392 ; https://github.com/Vanilagy/mediabunny/issues/152 | VERIFIED |
| Audio Session API | types `auto`, `playback`, `transient`, `transient-solo`, `ambient`, `play-and-record`; `state` (`active`/`interrupted`/`inactive`) + `statechange`; when interrupted the browser suspends AudioContexts itself and resumes them only if they were audible | MDN AudioSession (2026) | VERIFIED; `playback` line itself known from r2 |
| Web Audio API 1.1 | W3C Working Draft 2026-09-22 | https://www.w3.org/TR/webaudio/all | VERIFIED (W3C listing) |
| autoplay | create/resume the context inside the first real gesture; module-load contexts start suspended and every play silently drops ("works on the second click") | AgentsORG `sound-playback-web.md` (push 2026-10-08), citing Chrome autoplay policy | VERIFIED (doc) |
| decoded memory | a 60 s stereo 48 kHz loop is ~23 MB as Float32 (r2); 15 such loops ~345 MB inside an iOS tab with a 2 GB jetsam limit | r2 section 6 | known |

### 4b. loudness targets (no web-specific standard found)

| source | number | grade |
|---|---|---|
| AES TD1008 (2021-09-24, PDF re-hosted 2026-10) | speech normalised to **-18 LUFS**; music track-normalised to **-16 LUFS**; mixed content with unmeasurable speech: -18 LUFS; true peak **-1 dBTP** at lossy codec input | VERIFIED (AES page + PDF excerpt) |
| Sony ASWG-R001 v1.2 (GitHub, repo created 2025-03-04; v1.1 2013) | home consoles **-24 LKFS ±2**, portable **-18 LKFS ±2**, true peak -1 dBTP, measure whole content incl. music+SFX+dialogue over 30 min | VERIFIED (v1.1 text; v1.2 file listed) |
| Spotify (published) / Apple Sound Check (not published, ~-16 reported) | -14 LUFS, true peak below -1 (below -2 if master louder than -14) | SECONDARY (mued.jp 2026-09, cites Spotify page) |
| AgentsORG `sound-spec.md` | UI ticks -18 to -14 LUFS, notifications ~-12, peak files at -3 dBFS, mono 44.1 kHz, zero leading silence, high-pass 150 to 200 Hz; integrated LUFS is unstable under ~400 ms, match short ticks by ear | VERIFIED (doc); numbers trace to Envato / Toptal blogs, so treat as SECONDARY |
| claude-motion | masters video mixes to -14 LUFS, true peak -2 dBFS | VERIFIED (skill) |

proposed kit spec (my inference, not a standard): VO files at -18 LUFS integrated (TD1008 speech), full score with every bed at its scroll maximum around -20 to -18 LUFS short-term so VO sits on top without ducking to silence, one-shots matched by ear to a -16 LUFS reference tick, all files true peak -1 dBTP, measured with pyloudnorm in the build.

### 4c. libraries and 2026 write-ups of sound on scroll-driven sites

| name | url | licence | date | what it tells / gives us | grade | new/known |
|---|---|---|---|---|---|---|
| raw Web Audio (santioni's choice) | MDN Web Audio API (page modified 2026-08-27) | n/a | 2026 | GainNode per stem with `setTargetAtTime` from scroll progress, StereoPannerNode from cursor x, BiquadFilter per scene, one master bus. santioni needed no library | VERIFIED (MDN; santioni bundle via r2) | known |
| Howler.js | https://github.com/goldfire/howler.js | MIT | npm 2.2.4 (2023-09-19), push 2025-11-23 | still used on new award work: ZERO (Codrops 2026-07-17) built with Three.js + GSAP + Howler + Vite, under 10 MB, 60 fps on a budget Android | VERIFIED | known, new usage fact |
| Tone.js | https://github.com/Tonejs/Tone.js | MIT | `latest` 15.1.22; `next` 15.5.x (2026-10-04, r2) | only if the score is beat-quantised | VERIFIED | known |
| use-sound | https://github.com/joshwcomeau/use-sound | MIT | push 2025-06-10 | React hook over Howler with sprites and a global mute | VERIFIED (gh) | new |
| The Spark (The Digital Panda) | https://tympanus.net/codrops/2026/01/09/the-spark-engineering-an-immersive-story-first-web-experience/ | article | 2026-01-09 | beds change with scroll depth (wind and thunder high, rail and traffic low); **reactions driven by scroll speed, not only position**; train sound pans across the frame; built in cables.gl + Webflow with one scroll container every scene reads | VERIFIED | new |
| ZERO (BUNQ LABS) | https://tympanus.net/codrops/2026/07/17/zero-the-engineering-behind-a-defiant-interactive-narrative/ | article | 2026-07-17 (SOTD 2026-09-07) | one virtual scroll value drives everything; **the shatter sound is triggered on the first rendered frame of the effect, not a timer**, so slow devices stay in sync | VERIFIED | new |
| Sixty Frames for the Record | https://tympanus.net/codrops/2026/08/22/sixty-frames-for-the-record-a-three-js-game-seven-fly-throughs-and-a-wall-of-crts/ | article | 2026-08-22 | **all SFX go through one bus that ducks hard while music plays**; **offline analysis bakes BPM, beat grid, kick times and per-frame band envelopes to JSON**, runtime is a lookup against `currentTime`, no live FFT | VERIFIED | new |
| Volatile Nexus | https://tympanus.net/codrops/2026/08/31/volatile-nexus-tinkering-with-glass-caustics-cubes-and-sound-in-three-js/ | article | 2026-08-31 | procedural beeps and tones composed in code to finish a three.js scene (detail not extracted) | SECONDARY | known (r2 listing), now read |
| Awwwards "sound-audio" category | https://www.awwwards.com/websites/sound-audio | n/a | page read 2026-10-10 | Santioni Spirits is listed with HM 2026-08-30 + Developer Award; Overworld Audio HM 2026-09-06; Why Zero SOTD 2026-09-07 | VERIFIED | new |

## 5. agent skills and repos for sound design by coding agents (2026)

found by GitHub code search on `filename:SKILL.md` + `AudioContext` / `"sound design"` / `LUFS` / `zzfx` / `"forced alignment"`, then read.

| name | url | licence | date (file commit / push) | what it is | useful for us | grade | new/known |
|---|---|---|---|---|---|---|---|
| AgentsORG design-engineering: `sound-designer` subagent, `/sound-pass` command, 10 sound references, `sound-family.mjs`, `sound-sheet.mjs`, a `sound-values` eval | https://github.com/AgentsORG/design-engineering | MIT | push 2026-10-08; eval results dated 2026-09-05 | decision framework, palette ("one material"), sound-from-motion, sync, web playback rules, spec (durations, LUFS, mono, trim), open-source generation table | best written rulebook for UI one-shots; its playback snippet is a good base for our audio-start code. it is UI-sound oriented, not score/stems | VERIFIED (read 3 refs) | known, new facts: SA3 small-sfx named as default model; synth fallback |
| claude-motion `sound-design` skill + `sfx/` | https://github.com/whaleyxbt/claude-motion | MIT | push 2026-10-09 | cue sheet in Python against a timeline JSON, auto-mastering, waveform PNG with beat lines to check sync | the "cue sheet reads the same timeline as the picture" idea maps to our scroll timeline 0..1; reuse `scratch()`, `whoosh()`, `envelope()`, `loudness.py` | VERIFIED | known |
| audio-as-code `skills/audio-as-code/SKILL.md` + `llms.txt` | https://audioascode.com/skills/audio-as-code/SKILL.md | MIT | v0.4.0 2026-10-06 | composition skill: inspect before render, validate, render, report, revise | the music half of the kit | VERIFIED | known |
| audiojs `audio` skill + CLI | https://github.com/audiojs/audio (`skills/audio/SKILL.md`) | MIT | skill commit 2026-10-07; repo push 2026-10-10; 321 stars | `npx -y audio SOURCE [OP]... [SINK]`: loudness/LUFS, true peak, noise floor, normalise, `check SPEC` against podcast/streaming specs, convert, no ffmpeg; also an MCP tool | a Node-only loudness gate for the build (`check`), no Python needed | VERIFIED (SKILL.md head) | new |
| OpusGameLabs `game-audio` skill | https://github.com/PlayableIntelligence/game-creator (`skills/game-audio/SKILL.md`) | skill frontmatter says MIT; repo has no licence file | skill commit 2026-03-10 | "procedural music and sound effects in browser games, zero dependencies", Web Audio | reference for procedural BGM in Web Audio; body not read | VERIFIED (frontmatter only) | new |
| userinterface-wiki skill | https://github.com/raphaelsalaja/userinterface-wiki | MIT | skill v3.0.0, commit 2026-03-17; 907 stars | UI review skill that includes an audio category, outputs file:line findings | review pass for sound UX (mute control, no sound-only info) | VERIFIED (frontmatter only) | new |
| sound-engineer skill | https://github.com/curiositech/some_claude_skills | MIT | commit 2026-03-05 | spatial audio, procedural footsteps, adaptive music; pairs with ElevenLabs SFX MCP | generic; low priority | VERIFIED (frontmatter) | new |
| Strudel skills (strudel-claude, openharness, toaster-strudel) + Wirbel | https://github.com/renatoworks/strudel-claude ; https://github.com/dehenne/wirbel | MIT / AGPL | 2026-02 to 2026-08 | agent writes Strudel, Wirbel renders it with `--json` results | option for rhythmic loops; AGPL stays in the toolchain, not in the site | VERIFIED | new |
| m1ckc3s/procedural-sounds | https://github.com/m1ckc3s/procedural-sounds | MIT | 2026-08-18 | has `.claude/CLAUDE.md` "rulebook"; human-curated generator training | taste-steered UI sounds | VERIFIED | new |
| lattifai skills (`lai-align`) | https://github.com/lattifai/lattifai-skills | MIT | push 2026-05-15 | alignment skill tied to LattifAI's service | not needed if we run ctc-forced-aligner locally | UNVERIFIED (search listing) | new |
| hayao | https://hayao.dev | MIT | 2026-10-07 page | engine built for agents; sound as data in the same diff as the mechanic | idea: SFX recipes live next to the scene code that fires them | VERIFIED (page) | new |

gap in the market: none of these skills covers **scroll-progress mixing of many stems + VO queue + word timestamps**. that combination is ours to write (section 8).

## 6. uniqueness loop: things no list or skill above puts together

| # | idea | why it matters for a santioni-style kit | built from |
|---|---|---|---|
| U1 | **bake audio analysis to JSON at build time** (VO RMS envelope per 1/60 s, word times, bed onsets) and look it up against `ctx.currentTime` at runtime | lets the caption shader, character mouth or ink boil react to VO without an AnalyserNode or FFT on mobile; same clock santioni uses for `uKaraokeTime` | Sixty Frames (2026-08-22) + santioni karaoke (r2) |
| U2 | **two scroll signals, not one**: position drives bed gains (santioni), velocity drives footsteps/scratch density (The Spark) | santioni's footsteps follow position windows; adding velocity makes the walk sound stop when the reader stops | The Spark (2026-01-09) + r2 |
| U3 | **fire one-shots on the first rendered frame of the visual**, not on a timer or the scroll event | ZERO's fix for slow phones; pairs with santioni's keyframe triggers | ZERO (2026-07-17) |
| U4 | **Kokoro scratch VO gives timestamps for free**, so the whole karaoke + VO queue can be built and tuned before any human read exists; swap in the human read later and re-run ctc-forced-aligner with the same JSON shape | removes the "no VO yet, can't build captions" blocker | kokoro source + ctc-forced-aligner |
| U5 | **loop QA in the render step**: aac `render_loop_preview(region, repetitions=2)` for scored loops, PyMusicLooper for model-made beds, then store `loopStart`/`loopEnd` in a manifest the runtime reads | a click at the loop seam is the most common amateur tell in layered beds | aac reference + PyMusicLooper |
| U6 | **one seed per round robin** (`footstep_in_1..7` = same recipe, seeds 1..7) and keep the recipe file in the repo | round robins become reproducible and editable, not 7 mystery WAVs | claude-motion generators + santioni ROUND_ROBINS |
| U7 | **licence column per audio file** in the manifest (tool, model, prompt, seed, licence, attribution string) | SA3 needs registration + under-USD-1M check; Pocket TTS weights need CC-BY credit; Chatterbox outputs are watermarked | licence texts in sections 2b, 3a |
| U8 | **handle `interrupted` explicitly** (context state and `navigator.audioSession.state`) and re-render the canvas loop on resume | iOS 26 report of contexts stuck after the notification tray, with the canvas frozen | mediabunny #152 + MDN |

## 7. corrections and claims that did not hold

| claim | where | what the primary source says |
|---|---|---|
| audio-as-code has 49 instruments | task brief | 70 playable voices in v0.4.0 (PyPI 2026-10-06, site) |
| Stable Audio 3 open weights need a separate licence for any commercial use | ChatForest review 2026-05-20 | Community License grants commercial use to orgs under USD 1M annual revenue after registration; outputs owned by the user |
| Kokoro is "#1 on TTS Arena" and "MOS 4.2" | texttolab 2026 guide | not checked against the arena; treat as marketing |
| Chatterbox beat ElevenLabs 65.3% to 24.5% | localaimaster | Resemble's own study (vendor claim) |
| Pocket TTS needs no GPU and gains nothing from one | Kyutai docs | its own README now says a T4 gave ~2.6x over a 4 vCPU VM; hardware dependent |
| stable-ts as the free alignment path (r2) | r2 UNIQUENESS section 3 | stable-ts repo is now archived (last push 2026-05-30) |

## 8. recommended stack for the kit

confidence is 0 to 20; nothing here has been run on this laptop yet.

| layer | pick | fallback | confidence | reasons |
|---|---|---|---|---|
| music / stems | **audio-as-code** scores -> `--stems` per bed, `LoopRegion` join check, `--target-lufs`; drones and wind as **Faust** `.dsp` rendered offline with faustwasm in Node | Stable Audio 3 small-music on CPU for textural beds, then PyMusicLooper for loop points | 12 | aac is MIT, CPU-only, agent-ready and has stems + loop checks, but it is 1 week old, 0 stars and its voices are "playful, simplified models" (its own words), so a jazz bed may sound toy-like. Faust gives full control of noise-based beds. SA3 quality on our CPU is unknown |
| SFX | **code first**: claude-motion style Python generators (`scratch`, `whoosh`, `click`, `blip`, `impact`) and Farnell-style Faust patches (footsteps, wind, paper scraping, creak), seeds for round robins; **ZzFX** for runtime UI ticks | Stable Audio 3 small-sfx (CPU) for liquids, glass, cork; log licence per file | 13 | ink-scratch and pen sounds are band-passed noise with stroke envelopes, which code does well and deterministically. liquids and glass are where synthesis sounds fake |
| VO (scratch) | **Kokoro-82M** on CPU | Pocket TTS (CC-BY credit) or Chatterbox Nano (MIT, watermarked) if a cloned, consented narrator is wanted | 14 | Apache, tiny, good neutral read, native timestamps. santioni's lesson is still that the final read should be human |
| VO (final) | **human read** recorded locally, cleaned (DeepFilterNet or resemble-enhance, both may be outdated), levelled to -18 LUFS | ElevenLabs (paid, r2) | 13 | matches santioni's choice; avoids TTS licence and watermark questions |
| word timestamps | Kokoro native for scratch; **ctc-forced-aligner** (MMS-300M, CPU) for the human read | Qwen3-ForcedAligner-0.6B (Apache, CPU fp32 or GPU fp16); MFA in a conda env when precision matters | 15 | all measured aligners land well inside the 0.4 s highlight fade; ctc-forced-aligner is pip-installable, CPU, 1100+ languages, and SubtitleEdit chose it in 2026 |
| loudness gate | **pyloudnorm** in the Python build, or `npx audio ... check` in Node | ffmpeg `ebur128` | 15 | both MIT; numbers per section 4b |
| runtime | **raw Web Audio**, no library: one context created/resumed on the age-gate click; buses `music`, `sfx`, `vo` -> `master` (gentle DynamicsCompressor as a safety limiter); all stems as looping AudioBufferSourceNodes started at one `ctx.currentTime`, each with a GainNode ridden by `setTargetAtTime` from scroll progress curves; footsteps/scratch density from scroll velocity; StereoPannerNode from cursor x; VO queue plays only after scroll delta < 0.6 for 100 ms and ducks `music` ~6 to 9 dB with gain ramps; `navigator.audioSession.type = "playback"` behind a feature check; `interrupted` handling; mute button first in tab order, remembered | Howler only if sprites or HTML5 fallback are needed | 15 | santioni proved the raw graph is enough; adds the 2026 fixes (iOS session, interrupted state, frame-synced one-shots, ducking bus) |
| formats | **Opus in Ogg** (`.ogg`) primary, **AAC `.m4a`** fallback picked by `canPlayType`, both encoded from 48 kHz WAV masters; loop bounds from the manifest via `loopStart`/`loopEnd`; mono for one-shots; beds 20 to 30 s to keep decoded PCM in budget | MP3 with santioni-style padding trim | 12 | Ogg Opus on iOS needs 18.4+; AAC priming handling differs by browser, so the manifest loop bounds are the safety net. no device test yet |

```
age gate click -> ctx.resume() + audioSession.type="playback"
  stems[15] --gain(progress curve)--> music bus --gain(duck)--+
  one-shots --pan(cursor)----------> sfx bus -----------------+--> compressor --> master gain (mute) --> out
  vo queue (idle 100 ms) ----------> vo bus -----------------+
  karaoke: uKaraokeTime = ctx.currentTime - voStart ; words[] from all_timestamps.json
```

## 9. gaps

- **nothing was installed or run.** every "runs here" is from READMEs and model sizes. first test: Kokoro on CPU, ctc-forced-aligner on a 30 s read, aac render with `--stems`, SA3 small-sfx on CPU (RAM peak on 7 GB is the unknown).
- **no listening tests.** quality claims for TTS and SA3 are vendor or blog numbers. aac's instrument quality for a jazz motif is unknown.
- **no real iPhone test** of Ogg Opus decode in Web Audio, AAC loop gaps, the `interrupted` bug on iOS 26, or `audioSession`.
- **no published loudness target for websites** was found in any search; section 4b's kit spec is my inference from AES TD1008 and Sony ASWG.
- MMS-300M aligner model licence and Kokoro voice-data provenance were not read at the source; outputs (numbers, audio) are believed unrestricted, not confirmed.
- Stability's "Powered by Stability AI" display duty applies when distributing the model or a product "that uses" it; whether a site that only ships rendered SFX must show it is unclear from the text. ask or register and display to be safe.
- Strudel's built-in "export" tab is listed in its FAQ, but the WAV-export PR #1414 is still WIP; not confirmed which build has it.
- Japanese and Chinese searches returned only generic Web Audio tutorials (MDN JA/ZH, a CSDN listicle); no JP/CN/KR scroll-sound case study or local SFX model was found. Korean query not run separately.
- Reddit and HN comment threads were not searched in this pass (no `site:reddit.com` loop, no HN Algolia query).
- bodies of OpusGameLabs `game-audio`, userinterface-wiki audio rules, and AgentsORG `sound-designer.md` were not read beyond frontmatter or the 3 reference files named.
- OmniVoice, Qwen3-TTS 0.6B, NeuTTS Air, Kitten TTS fit on the GTX 1650 is unknown.
- plan8's Klang article (r2) still unread.
