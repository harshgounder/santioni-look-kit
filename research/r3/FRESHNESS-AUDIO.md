# r3 / FRESHNESS-AUDIO: is each audio pick still the latest, and is there something newer and better?

date: 2026-10-10. lane: freshness audit of the audio stack in `research/r3/AUDIO.md` and `art/SOUND-BIBLE.md`. this file extends and challenges AUDIO.md; it does not repeat its tables.

method: PyPI JSON, npm registry, `gh api` (repos, releases, commits, issues, PRs, code), Hugging Face model API and raw model cards, Parallel search in EN + ZH + JA (3 loops + 1 uniqueness loop), Hacker News Algolia (stories since 2026-07-01 plus the 2026-07-07 Kokoro thread comments), Reddit via `site:reddit.com` search, `gh search repos --created ">2026-07-01"`, arXiv HTML for one paper. nothing installed or run. read-only local checks only (`which`, `pacman -Q`, `nvidia-smi`, `free`).

grades: **VERIFIED** = read at the primary source today. **SECONDARY** = third-party write-up or search excerpt. **UNVERIFIED** = listing only, or my inference.

dedupe: every alternative below was grepped against `research/` (no hits for KittenTTS 2, audio.cpp, Inflect, Sopro, Magpie, FA-Bench, Magenta RT 2, fluidsynth, foley, audiobits). items already in AUDIO.md are marked "known" and appear only with new facts.

laptop (read-only check today): GTX 1650 4096 MiB, 7 GB RAM (about 2 GB free while idle), 12 threads, system Python 3.14.7, uv has CPython 3.11 / 3.12 / 3.13, `fluidsynth 2.6.1` and `ffmpeg 9.0.2` already installed, no SoundFont files in `/usr/share/soundfonts`.

## 0. short version

| layer | current pick | verdict | confidence 0-20 | the one fact that drives it |
|---|---|---|---|---|
| VO TTS | Kokoro-82M, pip `kokoro` 0.9.4 | **KEEP** (pin Python 3.12, synthesize at speed 1.0) | 14 | still tied for the top permissive open-weights model on Artificial Analysis in Oct 2026 (Elo 1065); nothing newer is both better and cleanly licensed with timestamps |
| word timing | ctc-forced-aligner + MMS-300M | **SWITCH the model** (Qwen3-ForcedAligner-0.6B, or MFA 3.4.3) | 16 | the default MMS-300M aligner weights are **CC-BY-NC-4.0**; the tool's own README says to use a different model for commercial work |
| music | audio-as-code 0.4.0 (native render) | **KEEP aac as the score tool, SWITCH the pad/string render path** | 13 | aac's bowed and synth voices are additive (32 to 48 partials x 3 detunes of `np.sin` over each full note), so long held notes are slow by design; aac already exports type-1 MIDI and FluidSynth 2.6.1 is installed |
| SFX | numpy synthesis + Stable Audio 3 small-sfx option | **KEEP** (SA3 got a lighter CPU path today) | 14 | SA3 TFLite now ships small-sfx as w8a8 by default (commit 2026-10-10), "flat ~0.8 GB RAM" for the small DiT; no newer SFX model with a clean output licence was found |
| runtime | raw Web Audio | **KEEP** | 17 | no browser change in Jul-Oct 2026 adds a reason for a library; Audio Session API is still Safari-only, and MDN now states an AudioContext defaults to session type `ambient` |

five things AUDIO.md got wrong or missed:

1. ctc-forced-aligner's default model is non-commercial (AUDIO.md said "check model licence"). VERIFIED.
2. OmniVoice weights are CC-BY-NC "due to constraints from its training data (e.g., Emilia)" (card text VERIFIED; the change date 2026-07-03 comes from audio.cpp's licence table, SECONDARY, and matches the card's last modification). AUDIO.md listed it as Apache-2.0 repo with no card licence. VERIFIED.
3. pip `kokoro` 0.9.4 declares `requires_python <3.13,>=3.10` and `misaki` 0.9.4 the same; this laptop's system Python is 3.14. the repo raised it to `<3.14` on 2025-08-06 but never published; issue #342 "Publish Python 3.13-compatible release" is open. VERIFIED.
4. Kokoro issue #344 (open, 2026-07-02): any `speed < 1` stretches the BOS/EOS tokens and adds an audible phantom vowel at clip start. a calm storybook read is exactly where someone sets speed 0.85. VERIFIED.
5. a new single runtime, **audio.cpp** (Apache-2.0, created 2026-06-23, v0.9.1 2026-10-07, 3.4k stars), runs Kokoro, Pocket TTS, KittenTTS 2, Magpie, Sopro, Qwen3-ForcedAligner and Stable Audio 3 small through one ggml CPU build with an "Arena" tab. it is the cheapest way to A/B the TTS candidates on this laptop. VERIFIED (README); not built here.

## 1. voice-over TTS

### 1a. current pick, latest state

| item | latest version / date | source | grade |
|---|---|---|---|
| `kokoro` (PyPI) | 0.9.4, uploaded 2025-04-05; `requires_python <3.13,>=3.10`; deps `misaki[en]>=0.9.4`, torch, transformers | https://pypi.org/pypi/kokoro/json | VERIFIED |
| `misaki` (PyPI, G2P) | 0.9.4, 2025-04-05; `requires_python <3.13` | https://pypi.org/pypi/misaki/json | VERIFIED |
| hexgrad/kokoro (GitHub) | last commit 2025-08-06 "Enable Python 3.13 (#244)", pyproject now `>=3.10, <3.14`, version still 0.9.4; not archived; 9,236 stars | `gh api repos/hexgrad/kokoro` | VERIFIED |
| hexgrad/Kokoro-82M weights | lastModified 2025-04-10; no newer English checkpoint (only `Kokoro-82M-v1.1-zh`, 2025-03) | HF API | VERIFIED |
| open Kokoro bugs that touch us | #344 speed<1 phantom vowel (2026-07-02, open); #367 `logger.disable("kokoro")` hides the truncation warning (2026-08-30); #342 no 3.13 release on PyPI (2026-06-27) | GitHub issues | VERIFIED |
| `kokoro-onnx` | 0.6.0 (2026-08-18) added timestamps + continuous synthesis + fp16/int8 exports; 0.6.1 (2026-08-19). **timings are per phoneme** and need a model exported with a duration output (the shipped example uses `kokoro-v1.1-zh.onnx`); you regroup IPA strings into words yourself | https://github.com/thewh1teagle/kokoro-onnx (examples/with_timestamps.py, PR #197) | VERIFIED |
| `kokoro-js` (npm) | 1.2.1, 2025-05-03 (no change) | npm registry | VERIFIED |
| Hangry-Labs/kokoroTTS fork | v1.0 2026-10-05, Apache-2.0, 14 stars; Docker + API, Python 3.13 / Torch 2.11, fixes #344 by scaling only interior token durations (per its comment on #344) | https://github.com/Hangry-Labs/kokoroTTS | VERIFIED (README, issue comment); fix untested |
| remsky/Kokoro-FastAPI | v0.9.0 2026-09-10, push 2026-10-05, 5.5k stars | GitHub | VERIFIED |

reading: the weights are 18 months old but nobody has shipped a better permissive English replacement at this size. the risk is packaging, not quality: use `uv` with CPython 3.12 for the `kokoro` env, and keep the PyTorch `KPipeline` path because it returns **word** tokens with `start_ts`/`end_ts`, while kokoro-onnx returns phonemes.

### 1b. leaderboards as of Oct 2026

| board | what it says for us | date | grade |
|---|---|---|---|
| Artificial Analysis, Provider Voice, open-weights filter | 1 Breeze TTS 2 1222 (non-commercial), 2 Fish S2 Pro 1116 (research licence), 3 Step Audio EditX 1097, 4 Voxtral TTS 1085 (CC BY-NC via voices), **5-6 Magpie-Multilingual 357M 1065 ±13 and Kokoro 82M v1.0 1065 ±11**, 7 Maya1 1048, 8 OpenAudio S1 Mini 1045, 9 Higgs Audio V3 1038, 10 Chatterbox 1028. Pocket TTS, KittenTTS 2, Sopro, Inflect, OmniVoice are not on the board | https://artificialanalysis.ai/text-to-speech/leaderboard/provider-voice/open-weights (fetched 2026-10-10) | VERIFIED |
| Cartesia guide (vendor, competitor) | same AA numbers, "Kokoro 82M (Apache 2.0) and NVIDIA's Magpie TTS Multilingual both score 1064 ... as of October 2026" | https://www.cartesia.ai/learn/open-source-tts (2026-10-09) | SECONDARY |
| HF Open TTS Leaderboard (new) | Kokoro-82M, Supertonic 3 and Fish S2 Pro lead English WER; "kyutai/pocket-tts is a great model for streaming on both GPU and CPU" | https://huggingface.co/blog/open-tts-leaderboard (2026-09-30) | VERIFIED (blog text) |
| TTS Arena V2 | not read (Space UI only) | https://huggingface.co/spaces/TTS-AGI/TTS-Arena-V2 | gap |
| CPU benchmark, heyneo | Kokoro best UTMOS (3.69) and RTF 0.124; Pocket TTS RTF 0.243 | https://heyneo.com/blog/voice-cloning-models-cpu-benchmark (2026-08-15) | SECONDARY |
| CPU benchmark, r/MachineLearning (gvij) | 4-core Xeon: Kokoro UTMOS 4.44 to 4.46, RTF 0.64 to 0.67; Pocket TTS UTMOS 4.10, RTF 0.71, "sounds legitimately natural" by ear | https://www.reddit.com/r/MachineLearning/comments/1up0azr/ (post date not shown) | SECONDARY |
| HN thread on Kokoro (515 points) | comments: "pocket-tts is much better especially when you rip a good voice"; "Pocket TTS has more natural intonation"; a long-time Kokoro user notes it mispronounces homographs and pads single words ("ah-six-ah"), fixable with IPA | https://news.ycombinator.com/item?id=48821576 (2026-07-07) | VERIFIED (comments via Algolia) |

### 1c. alternatives released or majorly updated Jul-Oct 2026 (plus the ones the brief named)

columns: licence of weights and outputs; CPU / GTX 1650 4 GB / 7 GB RAM fit; word timestamps (native = from the model, aligner = needs section 2); why it might beat Kokoro for calm storybook narration.

| model | url | date | licence | fits here | timestamps | why it might be better / why not | grade | new/known |
|---|---|---|---|---|---|---|---|---|
| **KittenTTS 2** | https://huggingface.co/KittenML/kitten-tts-2 ; C++: https://github.com/KittenML/kitten-tts-2-cpp | HF created 2026-09-30, mod 2026-10-07; repo push 2026-10-06 (vLLM path) | **Stellon Labs Community Licence**: commercial OK only while you and affiliates are under USD 1M revenue **and** under USD 1M total funding; must register; must show "Powered by Stellon Labs" and ship a NOTICE file; no training on outputs; you own outputs | 1.7B ternary LM, 954 MB packed default; "runs realtime on a CPU" (vendor claim); C++ runtime needs CPU LibTorch | aligner | 47 voices incl. "06_elderly_professor_wise_male", emotion tags (`[tender]`, `[contemplative]`), `<pause>`, `(((emphasis)))`. could be warmer than Kokoro; licence and attribution duty make it a worse default | VERIFIED (card, LICENSE.md) | new |
| **Pocket TTS** v3.3.0 | https://github.com/kyutai-labs/pocket-tts | v3.3.0 2026-09-24 (default temperature 0.3), retrained non-English models 2026-10-01 | weights CC-BY-4.0 (credit), gated, no cloning without consent | 100M, CPU, 2 cores; install from the CPU torch index | aligner (upstream declined a timestamps PR in #280, 2026-09; fork `dpm63/pocket-tts-timestamped`) | the most-cited "better intonation than Kokoro" in Jul-Oct comments; UTMOS lower than Kokoro in two CPU tests | VERIFIED (releases, card, issue) | known, new facts |
| **NVIDIA Magpie TTS Multilingual 357M** v2607 | https://huggingface.co/nvidia/magpie_tts_multilingual_357m | v2607 released 2026-07-21; card mod 2026-09-09 | NVIDIA Open Model License, "ready for commercial use" | 357M, NeMo; GGUF via audio.cpp; CPU speed unknown | aligner | tied with Kokoro on AA (1065); 5 English voices (Aria, Jason, Leo, Sofia, John Van Stan); 22.05 kHz mono (Kokoro is 24 kHz) | VERIFIED (card) | new |
| **Sopro v2 turbo** | https://huggingface.co/samuel-vitorino/sopro-v2-turbo | mod 2026-10-06 | Apache-2.0 | 120M, "0.24 RTF offline on an M3 CPU", also runs in the browser via ONNX | aligner | voice cloning from 5 to 20 s: lets us use a consented human narrator's timbre; but cloning needs a reference read first | VERIFIED (card) | new |
| **Inflect-Micro-v2** | https://huggingface.co/owensong/Inflect-Micro-v2 | mod 2026-07-31 | Apache-2.0 | 9.4M params, 37.5 MB, 6.28x real time on 4 threads (vendor) | has a `duration.onnx`; no word API documented | tiny fixed voice; compared only against Kitten nano, Piper, Supertonic, not Kokoro; v1 had a 15 s cap and buzz per the Reddit test. not a narrator | VERIFIED (card) | new |
| Kokoro-7M-Distill | https://huggingface.co/oddadmix/Kokoro-7M-Distill | 2026-09-08 | Apache-2.0 | 7.5M, RTF 0.022 vs 0.090 on 4 threads (vendor) | same StyleTTS2 duration path, untested | faster, but a distill can only lose quality vs Kokoro; speed is not our problem | VERIFIED (card head) | new |
| NeuTTS 2E | https://github.com/neuphonic/neutts | 2026-07-21 | **NeuTTS Open Licence 1.0**: commercial only under USD 5M revenue (per audio.cpp licence table); NeuTTS Air remains Apache-2.0 | 236M, GGUF, CPU | aligner | 4 fixed speakers, 6 emotions; gated | VERIFIED (README table) / licence SECONDARY | known name, new facts |
| Gepard 1.0 | https://huggingface.co/nineninesix/gepard-1.0 | mod 2026-09-10 | Apache-2.0 (codec under NVIDIA Open Model Licence) | 556M; vendor speed figures are GPU (vLLM, RTX 5090) | aligner | best NISQA-MOS in its own Seed-TTS-eval table, but WER 3.6% vs 1.5 to 1.7% for others; built for streaming dialogue, not narration | VERIFIED (card) | new |
| Audio8 TTS Preview 0.6B | https://huggingface.co/Edge0/Audio8-TTS-Preview-0.6b | 2026-07-28 | Apache-2.0 (the 0.1B is a custom licence) | 601M, "CUDA-capable GPU recommended"; RTF 1.42 on CPU (heyneo) | aligner | a cloner; slower than real time on CPU | VERIFIED (card) / speed SECONDARY | new |
| Tencent AuK / AuK-Flash | https://huggingface.co/tencent/AuK-Flash | 2026-09-09 | MIT | 1.5B, 4-step distilled | aligner | instruction TTS ("speak calmly, warmly") plus speech editing; size and CPU speed unknown | VERIFIED (card head) | new |
| FireRedTTS3 | https://github.com/FireRedTeam/FireRedTTS3 | 2026-08-13 | Apache-2.0 | size not on card; likely GPU | aligner | voice design by instruction, 24 languages | SECONDARY | new |
| OmniVoice | https://huggingface.co/k2-fsa/OmniVoice | model 2026-07-03, `omnivoice` 0.2.1 2026-07-16 | **weights CC-BY-NC** ("due to constraints from its training data (e.g., Emilia)"); code Apache-2.0 | 0.6B | aligner | ruled out by licence | VERIFIED (card "License" section) | known, corrected |
| Breeze TTS 2 | https://huggingface.co/BreezeBlue/Breeze-TTS-2 | 2026-08-25 | research and non-commercial, outputs included | 3.5B | n/a | top open model on AA (1222) but unusable for a client site | VERIFIED (HF API, AA) | new |
| Higgs TTS 3 4B, YuE-style NC models, F5-TTS, Fish S2 Pro, Voxtral TTS, VibeVoice-1.5B | various | 2026 | non-commercial or research (Higgs 3: "research and non-commercial"; Voxtral: CC BY-NC via voices; VibeVoice card: research only) | mostly > 4 GB | n/a | ruled out by licence | VERIFIED (HF API) / SECONDARY (Cartesia) | known |
| Qwen3-TTS 0.6B / CosyVoice 3 0.5B / Chatterbox (Turbo, Nano, Multilingual v3) / MOSS-TTS-Nano / Supertonic 3 / Dia / Orpheus / Sesame CSM / Zonos / Spark-TTS / IndexTTS 2.5 / MegaTTS3 / Step-Audio | see AUDIO.md and HF | Qwen3-TTS repo push 2026-03-17; Chatterbox push 2026-07-21; IndexTTS 2.5 release 2026-08-13 (bilibili licence); Dia push 2025-11-19; Orpheus 2025-12-05; Zonos 2025-03-05; Spark-TTS 2025-04-09; Sesame CSM 2025-05-27 (several may be outdated) | Apache / MIT except IndexTTS (bilibili licence), Supertonic (OpenRAIL-M), Chatterbox outputs watermarked | mixed | aligner | none of them beats Kokoro on AA, and none adds native word timestamps | VERIFIED (gh push dates) | known |

### 1d. recommendation: KEEP Kokoro-82M (af_heart), confidence 14

- still tied for the best permissive open-weights voice on the only arena that lists it (AA, Oct 2026), first on English WER on the new HF Open TTS Leaderboard, and still the only small model with **native word timestamps** in its own pipeline.
- changes to make now: build the env with `uv` on CPython 3.12 (pip 0.9.4 refuses 3.13+); synthesize at `speed=1.0` and get the slower storybook pace from punctuation and inserted silences, not from `speed<1` (#344); keep each chunk short enough that Kokoro does not truncate it, and do not silence the `kokoro` logger, since that also hides the truncation warning (#367).
- challenger worth one listening test: **Pocket TTS** (CC-BY-4.0 credit line, needs the aligner). second: **Magpie 357M** (commercial licence, equal AA score, 22 kHz). **KittenTTS 2** only if the client accepts "Powered by Stellon Labs" and stays under USD 1M revenue and funding.
- the deciding test on this laptop: render the same three caption paragraphs with Kokoro `af_heart` (speed 1.0), Pocket TTS (a stock voice) and Magpie (Sofia or Aria), level all to -20.5 LUFS with `tools/audio_measure.py`, and listen blind. switch only if one challenger wins at least 2 of 3 and its aligned word times (section 2) pass the karaoke check. audio.cpp's Arena tab can host all three in one build; that build is the main cost.

## 2. forced alignment (word timestamps for the karaoke)

### 2a. current pick, latest state

| item | latest / date | finding | grade |
|---|---|---|---|
| `ctc-forced-aligner` (PyPI) | **1.0.2, uploaded 2025-02-09** | 20 months old on PyPI; repo commits continue to 2026-09-07 (BSD-2 LICENSE file added 2026-09-07, "score from sum to mean" 2026-07-12), unreleased | VERIFIED |
| default model `MahmoudAshraf/mms-300m-1130-forced-aligner` | HF mod 2026-04-15 | **licence cc-by-nc-4.0**. README line 245: "the default model has CC-BY-NC 4.0 License, so make sure to use a different model for commercial usage." audio.cpp's licence table also marks it "No" for commercial | VERIFIED |
| accuracy context: FA-Bench (arXiv 2609.32396 v2, 2026-10-08) | TIMIT clean word MAE: **MFA 3.4 21.8 ms** (F1@50 ms .92), Charsiu 28.1, MMS-FA 31.1, Qwen3-FA 32.2 (F1@50 .82), TorchAudio 39.8, WhisperX 37.2; Buckeye clean: MFA 21.3, Qwen3-FA 33.8, MMS-FA 37.1. Qwen3-FA reports on an 80 ms grid. Whisper alone is about 150 ms early | all open aligners are far inside our 0.4 s smoothstep; the choice is about licence and install, not accuracy | VERIFIED (paper HTML table 1) |

### 2b. alternatives

| tool / model | url | latest / date | licence (code; weights) | fits here | why |
|---|---|---|---|---|---|
| **Kokoro native timestamps** | hexgrad/kokoro `KPipeline` | 0.9.4 | Apache-2.0 | yes | for Kokoro VO no aligner at all; exact by construction. VERIFIED (AUDIO.md, unchanged) |
| **Qwen3-ForcedAligner-0.6B** | https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6B | 2026-01-30 (no newer version) | Apache-2.0; Apache-2.0 | CPU fp32 about 2.4 GB RAM, or GPU fp16 (no bf16 on Turing); GGUF in audio.cpp | pip, permissive weights, 11 languages, up to 300 s per call; 32 ms MAE on TIMIT. VERIFIED |
| **Montreal Forced Aligner** | https://github.com/MontrealCorpusTools/Montreal-Forced-Aligner | **v3.4.3, 2026-10-08** (PyPI 3.4.3) | MIT; `english_us_arpa` acoustic v3.0.0 **CC BY 4.0** (credit) | CPU; needs Kaldi binaries, so a conda env in practice | most accurate open aligner on FA-Bench. VERIFIED (release, model README); install path SECONDARY |
| ctc-forced-aligner with an Apache English model | e.g. `facebook/wav2vec2-base-960h` (Apache-2.0) via `--alignment_model` | model 2022 | BSD-2; Apache-2.0 | CPU | keeps our current code path and makes it licence-clean; accuracy of this exact pairing not measured (FA-Bench's "TorchAudio" row is a different wrapper, 39.8 ms). UNVERIFIED |
| nyra-forced-aligner | https://github.com/CrispStrobe/CrispASR/issues/456 | issue 2026-09-23 | unknown | unknown | listing only; nyra's CrisperWhisper weights are non-commercial, so check before use. UNVERIFIED |
| asrx | https://github.com/ahmed-eladl/asrx | 2026-08-26, 5 stars | Apache-2.0 | unknown | "model-agnostic engine that aligns raw text from any ASR with audio". too new, unproven. UNVERIFIED |

### 2c. recommendation: SWITCH the aligner model, confidence 16

- Kokoro VO: use its native timestamps, no aligner.
- any other VO (Pocket TTS, Magpie, a human read): **Qwen3-ForcedAligner-0.6B** as the default (pip, Apache weights, CPU), **MFA 3.4.3** when a conda env is acceptable and you want the tightest boundaries. stop using the MMS-300M default for client work.
- the deciding test on this laptop: synthesize one 20 s Kokoro clip, take Kokoro's own word times as ground truth, run Qwen3-ForcedAligner on the same wav + text, and compare word starts. adopt it if the median absolute difference is under 50 ms and no word is off by more than 150 ms (the karaoke fade is 0.4 s). same test decides MFA vs Qwen3 if both are tried.

## 3. music from code (loopable stems)

### 3a. current pick, latest state

| item | latest / date | finding | grade |
|---|---|---|---|
| `audio-as-code` (PyPI) | **0.4.0, 2026-10-06** (still latest) | repo commits after 0.4.0 (2026-10-06 to 2026-10-09) are site, SEO and security work; no render-speed change; no open speed issue | VERIFIED |
| why pads and strings are slow | `src/audio_as_code/orchestra.py` | `_synthesizer` loops `for n in range(1, 33)` partials x 3 detunes and evaluates `np.sin(2*pi*f*t)` over every sample of each note; `_piano` loops 40 partials with pole pairs; the bowed model is similar. cost grows with notes x partials x unison x note length, so long held pad chords in a 32 s stereo stem take minutes while short plucks are fast (matches the bible's 0.8 s for an 18.5 s demo vs about 4 min for a 32 s pad here) | VERIFIED (code read); timing link is my inference |
| aac MIDI export | `src/audio_as_code/midi.py` | "Standard MIDI type-1 export with tempo, programs, pan, and percussion mapping"; warns that tone controls, articulations, automation and procedural effects are not exported | VERIFIED |

### 3b. faster or better code-first render paths

| tool | url | latest / date | licence | fits here | why it might be better for pads / strings / drones | grade | new/known |
|---|---|---|---|---|---|---|---|
| **FluidSynth** + an MIT SoundFont | https://github.com/FluidSynth/fluidsynth ; MuseScore_General.sf2 licence: https://ftp.osuosl.org/pub/musescore/soundfont/MuseScore_General/MuseScore_General_License.md | **2.6.1, 2026-09-19**; already installed here (`fluidsynth 2.6.1-1.1`) | LGPL-2.1 engine (not shipped, only renders); MuseScore_General and FluidR3 are MIT; GeneralUser GS v1.471 allows commercial music use | yes, sample playback is far faster than real time | `aac` score -> type-1 MIDI -> `fluidsynth -ni -F stem.wav font.sf2 song.mid`, one stem per track by muting channels. sampled strings and pads instead of additive math; loses aac's tone/articulation controls, keep aac native for the voices that render fast | VERIFIED (release, pacman, licence texts); speed UNVERIFIED here | new |
| **Faust** (faustwasm or CLI) | https://github.com/grame-cncm/faust | 2.88.0, 2026-09-09 | GPL with output exception; faustwasm LGPL | yes | compiled DSP: drones, wind, filtered-noise pads run in C++ speed, offline render to file | VERIFIED (release) | known |
| **Csound 7** | https://github.com/csound/csound | 7.0.0-beta.18, 2026-10-01 | LGPL-2.1 | yes (not installed) | oscillator banks and granular pads in compiled code; `-o file.wav` | VERIFIED (release) | known |
| **signalflow** (Python) | https://github.com/ideoforms/signalflow | PyPI 0.5.5, 2026-10-01; push 2026-10-09 | GitHub shows NOASSERTION; not read | likely yes | Python graph API, C++ engine, offline render; closest to aac's "music as Python" style but fast | VERIFIED (PyPI, gh); licence UNVERIFIED | new |
| pedalboard | https://github.com/spotify/pedalboard | 0.9.26, 2026-10-07 | GPL-3.0 (tool only) | yes | hosts VST3 instruments and renders MIDI offline, plus reverb/limiter on stems | VERIFIED (release) | known |
| DawDreamer | https://github.com/DBraun/DawDreamer | 0.9.0, 2026-08-12 | GPL-3.0 | yes | Faust + VST + MIDI offline graph in Python | VERIFIED (release) | known |
| sfizz (SFZ player, for CC0 VSCO-2 CE strings) | https://github.com/sfztools/sfizz | 1.2.3 (2024-01-14); **repo archived** | BSD-2 | n/a | do not build on it | VERIFIED (archived flag) | new |
| Tone.js `Offline` | https://github.com/Tonejs/Tone.js | npm `latest` 15.1.22 published 2025-04-27 (repo push 2026-10-04) | MIT | headless browser | same additive-style cost in JS; no speed win | VERIFIED (npm time) | known |

### 3c. open music models (CPU or 4 GB, clean output licence)

| model | url | date | licence | fits here | verdict | grade |
|---|---|---|---|---|---|---|
| **Stable Audio 3 small-music** | https://github.com/Stability-AI/stable-audio-3 (optimized/tflite) | TFLite small-music and small-sfx switched to **w8a8 rung ladders by default on 2026-10-10**; small DiT "flat ~0.8 GB RAM"; Mac CPU 30 s in 1.72 s (CoreML + TFLite, vendor table) | Stability Community Licence (outputs ours; free under USD 1M revenue, register) | yes, now comfortably in 7 GB | best fit for textural beds (air, room tone with pitch colour). then PyMusicLooper for loop points | VERIFIED (README, tflite README, commits) |
| Stable Audio 3 medium (w8a8 TFLite) | same | same | same | "flat ~2-4 GB RAM" on CPU; tight with 7 GB | higher quality option for 1 or 2 hero beds; test RAM first | VERIFIED (tflite README) |
| **Magenta RealTime 2** (small 230M) | https://huggingface.co/google/magenta-realtime-2 ; PyTorch port https://huggingface.co/magenta-community/magenta-realtime-2-small | google card 2026-05-28; port 2026-06-05 | code Apache-2.0, weights CC-BY-4.0, "Google claims no rights in outputs" | port examples use CUDA + bf16 (Turing has no bf16); CPU speed unknown | streams 48 kHz stereo and morphs style by text; interesting for long evolving drones; may be outdated vs the Jul-Oct window, still the cleanest licence of the neural music models | VERIFIED (cards) |
| ACE-Step 1.5 (2B turbo) | https://github.com/ace-step/ACE-Step-1.5 | HF card 2026-01-23 / 2026-02-03 | MIT (HF tag) | "<=6 GB: DiT only, INT8 + full CPU offload"; 7 GB system RAM is the risk | song-oriented; instrumental possible; heavier than SA3 small for beds | VERIFIED (HF API, README tier table) |
| YuE2-3B | https://huggingface.co/m-a-p/YuE2-3B | 2026-09-09 | CC-BY-NC-4.0 | no | ruled out by licence | VERIFIED |
| MiniMax-Music3 | https://huggingface.co/MiniMaxAI/MiniMax-Music3 | 2026-08-07 | community licence: "MiniMax-Music3" must be shown in the product UI; written authorization above a revenue threshold | 2.4B | ruled out by display duty and size | VERIFIED (LICENSE grep) / threshold SECONDARY |
| MiDashengLM-Gen | https://huggingface.co/mispeech/midashenglm-gen | 2026-08-12 | Apache-2.0 | 2.9B | music + SFX + ambience in one prompt, but **16 kHz mono** output: below our bed spec | VERIFIED (card) |
| HeartMuLa-oss-3B | listed in audio.cpp | 2026 | Apache-2.0 (per audio.cpp table) | 3B | song model, too big for beds | SECONDARY |

### 3d. recommendation: KEEP aac as the composer, SWITCH the slow render path, confidence 13

- nothing newer than aac 0.4.0 does "score as code -> sample-aligned stems -> loop check -> LUFS target" in one MIT package, so keep it for writing the score, the stems layout and `render_loop_preview`.
- for pad and string tracks, stop rendering through aac's additive voices: export the same score to MIDI and render those tracks with FluidSynth 2.6.1 (installed) and an MIT SoundFont; or write the drone/pad as a Faust or signalflow patch. for non-tonal texture beds use SA3 small-music on the new w8a8 TFLite CPU path, then PyMusicLooper.
- the deciding test on this laptop: one 32 s stereo pad stem, three ways (aac native, aac -> MIDI -> FluidSynth with MuseScore_General.sf2, SA3 small-music w8a8). record wall time and peak RSS, then run `tools/audio_measure.py` for the bible gate (centroid < 1300 Hz, L/R corr < 0.5, seam <= +1 dB). switch the pad path to whichever passes the gate in under 15 s and sounds least "toy" in a blind listen.

## 4. SFX

| item | latest / date | finding | grade | new/known |
|---|---|---|---|---|
| numpy synthesis (our recipes) | n/a | still the right first tool for scratch, paper, steps, blips, crack; no newer model makes these better or more controllable | n/a | known |
| Stable Audio 3 small-sfx | card mod 2026-10-06; repo push 2026-10-10 (MIT code, 796 stars); TFLite w8a8 default for small-sfx 2026-10-10 | the CPU path got lighter today (flat ~0.8 GB RAM for the small DiT, int8 codec "quality-free", about 3x faster than fp32); licence unchanged (Stability Community, gated) | VERIFIED | known, new facts |
| SFX models with clean output licences, Jul-Oct 2026 | none found | ControlFoley (Xiaomi): CC-BY-NC-4.0; Woosh: non-commercial weights; MiDashengLM-Gen: Apache but 16 kHz mono; Tencent AuK is speech, not SFX; LTX-2.3 Foley LoRA is video-to-audio (licence not read) | VERIFIED (audio.cpp licence table, HF API) | new |
| **@foleyjs/core** | 2.9.0, 2026-09-15, MIT; repo created 2026-07-29, 107 stars | 28 synthesized UI cues, 7.6 kB gz, master limiter, 60 ms per-cue cooldown, ±30 cent humanization, pan by element position, WAV / sprite export, cue specs as data | VERIFIED (README, npm) | new |
| **audiobits** | 0.1.4, 2026-10-09, MIT; repo created 2026-10-06 | procedural web sounds from editable JSON recipes, zero deps | VERIFIED (README head, npm) | new |
| ZzFX | npm 1.4.0, 2026-10-01 | unchanged | VERIFIED | known |

recommendation: **KEEP** (numpy first, SA3 small-sfx for liquids, glass, cork), confidence 14. foley's cue designer and audiobits recipes are reference material for our blips and ticks, not runtime dependencies. the deciding test: run SA3 small-sfx w8a8 on this CPU for three prompts (slow liquid pour into glass, single glass clink, cork pop), log wall time and peak RSS; keep it in the kit if each 5 s clip renders under 30 s with RSS under 2 GB and passes the one-shot gate (true peak <= -6 dBTP after levelling).

## 5. runtime (raw Web Audio)

| item | latest / date | finding | grade |
|---|---|---|---|
| Web Audio API 1.1 | W3C WD 2026-09-22 | known from AUDIO.md; no new feature we need | VERIFIED (AUDIO.md) |
| Safari 27 | 2026-09-14; 27.2 beta 2026-09-16 | one Web Audio fix: PannerNode orientation-only changes now update the cone gain. we use StereoPannerNode, so no effect | VERIFIED (Apple notes excerpt) |
| Audio Session API | caniuse (Aug 2026 usage): Safari / iOS 16.4 to 27.x only; Chrome to 157, Firefox to 159 not supported | keep the feature check. MDN (modified 2026-08-19): with type `auto`, an `AudioContext` defaults to **`ambient`** while media elements default to `playback`. so a Web-Audio-only site is "ambient" on iOS unless we set `playback`, which is why the bible's rule matters | VERIFIED (MDN, caniuse) |
| libraries | Howler 2.2.4 (2023-09-19), Tone 15.1.22 (2025-04-27), @foleyjs/core 2.9.0 | no library release changes the case for raw Web Audio | VERIFIED (npm) |

recommendation: **KEEP** raw Web Audio, confidence 17. the deciding test: on an iPhone with the silent switch on, load the page twice, once with `navigator.audioSession.type = "playback"` set inside the age-gate click and once without. expected: sound only in the first case. if both are silent or both play, revisit the session code before anything else.

## 6. cross-layer find: audio.cpp as the test bench

| field | value | grade |
|---|---|---|
| repo | https://github.com/0xShug0/audio.cpp (WebUI fork: https://github.com/kigner/audio.cpp-webui) | VERIFIED |
| licence | Apache-2.0 (LICENSE, "Copyright 2026 ShugoAI LLC"); GitHub API shows NOASSERTION; model weights keep their own licences, listed per family in `docs/model_licenses.md` (each row dated 2026-09-21 or later) | VERIFIED |
| dates | created 2026-06-23; v0.9.0 2026-09-30; v0.9.1 2026-10-07; push 2026-10-10; 3,423 stars | VERIFIED |
| covers our layers | TTS: `kokoro_tts`, `pocket_tts`, `kitten_tts2`, `magpie_tts`, `sopro_tts`, `inflect_v2`, `soprano_tts`; align: `qwen3_forced_aligner`, `mms_forced_aligner`; music/SFX: `stable_audio` (SA3 small-music, small-sfx, medium), `ace_step`, `heartmula` | VERIFIED (README tables) |
| why it matters | one native build with a CPU backend and an "Arena" tab to compare TTS outputs side by side, instead of five Python envs fighting over torch versions in 7 GB RAM | VERIFIED (README); not built here |
| caution | C++ build with ggml; GGUF conversions are community-made for some families; its own licence table is a convenience, check each model card before shipping (this audit did, for the rows used above) | my reading |

## 7. claims in AUDIO.md / SOUND-BIBLE.md that need correcting

| claim | where | what the primary source says now |
|---|---|---|
| "ctc-forced-aligner ... check model licence before shipping the model, outputs are just numbers" | AUDIO.md 3b | default model is CC-BY-NC-4.0 and the README says to use another model commercially. treat it as not usable for client work |
| ctc-forced-aligner "PyPI 1.0.2" with no date | AUDIO.md 3b | 1.0.2 is from 2025-02-09; newer fixes sit unreleased on GitHub |
| OmniVoice "repo Apache-2.0; HF card has no licence tag" | AUDIO.md 3a | card's License section: model under CC-BY-NC because of Emilia training data |
| Kitten TTS mini 0.8 "quality below Kokoro (UNVERIFIED)" | AUDIO.md 3a | superseded by KittenTTS 2 (1.7B, 2026-09-30) with a different, restrictive licence; the 0.8 ONNX models stay Apache-2.0 |
| NeuTTS Air "Apache-2.0, gated" | AUDIO.md 3a | still true for Air; NeuTTS Nano and 2E use the NeuTTS Open Licence (revenue-capped) |
| "VO scratch: Kokoro ... to test" with no Python note | SOUND-BIBLE 4 | `kokoro` 0.9.4 will not install on this laptop's Python 3.14; use CPython 3.12 via uv |

## 8. the five tests, in order

1. Kokoro env on CPython 3.12, 3 paragraphs at speed 1.0, word times saved. (prerequisite for 2 and 3)
2. Qwen3-ForcedAligner on the same clip vs Kokoro's own times: median under 50 ms, max under 150 ms.
3. blind A/B: Kokoro vs Pocket TTS vs Magpie, levelled to -20.5 LUFS.
4. one 32 s pad: aac native vs aac -> MIDI -> FluidSynth vs SA3 small-music w8a8; time, RSS, bible gate.
5. SA3 small-sfx w8a8: 3 material prompts, time, RSS, one-shot gate. (iPhone session test is separate and needs the device.)

## 9. gaps

- **nothing installed or run.** every speed, RAM and quality statement is from vendor cards, READMEs or third-party benchmarks; the five tests in section 8 are the only way to settle them on a GTX 1650 / 7 GB machine.
- **no listening.** "warmer", "more natural intonation" come from HN and Reddit comments, not my ears.
- **TTS Arena V2** not read (Space UI only, no text export). Voice Arena not read. Artificial Analysis lists only 16 open models; Pocket TTS, KittenTTS 2, Sopro, Inflect and OmniVoice are not among them, and no board scores storybook narration specifically.
- **KittenTTS 2 CPU speed** on x86 without AMX is unmeasured anywhere I found; "runs realtime on a CPU" is the vendor's line. no independent review yet (released 10 days ago).
- **Magpie 357M on CPU**: no RTF figure found; NeMo install weight unknown.
- the r/MachineLearning CPU benchmark post shows no date ("10h ago" at crawl time); treated as SECONDARY.
- **MFA install** on CachyOS with pip only (no conda) not confirmed; FA-Bench numbers are from TIMIT and Buckeye, not from TTS audio.
- **FluidSynth render speed** for a 32 s stem and the sound of MuseScore_General strings/pads for a dark Santioni bed are unknown; a General MIDI font may sound cheap, which is why test 4 includes a blind listen.
- **signalflow licence** shows NOASSERTION on GitHub; LICENSE file not read.
- **Magenta RT 2** CPU speed and fp16-on-Turing behaviour unknown; the PyTorch port examples assume CUDA + bf16.
- **SA3 TFLite on x86 Linux**: the speed table is Mac only; w8a8 needs `litert >= 2.2.0`; not run.
- MiniMax-Music3 revenue threshold read from a third-party summary (audio.cpp table says USD 20M); the LICENSE grep showed the display duty but the threshold line was truncated.
- Chinese and Japanese searches returned 2026 overviews (声网 2026-05-26, opensourcelab.jp 2026-06-13, neosophie 2026-04-27) that still rank Kokoro first for light local use; no CN/JP source named a newer small permissive English narrator. Korean not searched.
- Reddit r/LocalLLaMA Sept-Oct 2026 TTS threads: the sub's "Best TTS/STT models" megathread is dated Feb 2026; no newer megathread surfaced. Reddit JSON is blocked here, so only search excerpts were read.
- HN: no Sept-Oct 2026 story about an open small TTS model above 30 points other than Qwen3-TTS hosting posts (Nari Labs, 2026-08-21 and 2026-09-14) and Google's Gemini 3.8 TTS (2026-09-23, closed).
