# sound bible v1 (2026-10-10): what the reference sounds like, in numbers, and the targets for our own audio

the audio twin of `ART-BIBLE.md`. numbers come from measuring the reference site's 64 audio files with `tools/audio_measure.py` (raw rows: `research/r3/sound-measure.jsonl`; the files themselves stay in `original/`, git-ignored, reference only). behaviour comes from the bundle (`research/r2/UNIQUENESS.md` sound section). tools and sources for making our own: `research/r3/AUDIO.md`. nothing of theirs ships: we copy roles, levels and rules, never sounds.

## 1. the layers (inventory, measured 2026-10-10)

| layer | files | length s | loudness LUFS (file) | true peak dBTP | brightness (centroid Hz) | stereo (L/R corr) | role |
|---|---|---|---|---|---|---|---|
| drones | 5 | 36 to 79 | -21.9 to -16.7 (median -19.3) | -7.9 to -1.5 | 401 to 1205 (dark) | -0.17 to 0.43 (very wide, decorrelated) | the score: long beds whose gain follows scroll progress per scene |
| ambient beds | 2 (wind, a source-music loop) | 6 to 15.6 | -25.7 / -13.9 | -13.6 / -1.4 | 741 / 2251 | 0.87 to 0.91 | place: what the world sounds like |
| interaction loops | 12 (hold-pour, portal base/contact/move, beam, levitate...) | 2.8 to 12.5 | -47.5 to -21.9 (median -32.9) | | 651 to 5204 | 0.15 to 0.96 | held while the user acts (hold, drag, draw) |
| round robins | textbox 6, footsteps in 7 / out 6, hover 3, carousel 3 | 1 to 3.1 | -48.6 to -26.9 | | textbox 3.9-5.3k, steps 1.9-2.5k | outside steps mono (1.0) | one-shots; never the same file twice in a row |
| transition stinger | 1 (crack) | 5.3 | -15.8 | -0.1 | 2857 | 0.83 | the loudest single hit on the whole site, on a scene change |
| UI click | 1 | 2.1 | -30.9 | -7.9 | 508 | 0.87 | buttons |
| voice-over | 18 clips (16 story + 2 product variants) | 3.4 to 20.8 | -22.1 to -18.9 (median -20.5) | -6.1 to -2.4 | 1103 to 2217 | mono | one clip per caption box, word timings from speech-to-text (Scribe-shaped JSON) |

read: the score is DARK and WIDE; UI sounds are BRIGHT and QUIET; the voice sits at about -20.5 LUFS and nothing but the one transition hit is louder than it.

## 2. behaviour rules (from the bundle)

1. sound starts on the age-gate "yes" click (consent + the user gesture that unlocks audio).
2. drones loop for the whole visit; each scene rides their gains from its scroll progress.
3. VO waits for the reader: it plays only after scroll delta < 0.6 for 100 ms; leaving a panel fades its VO out.
4. word karaoke: a word highlights from 0.4 s before its start to 0.4 s after its end (smoothstep), timed from the AudioContext clock; mute fades the highlight out over 400 ms.
5. drawing pans with the cursor: x across the screen maps to stereo pan -1..1.
6. round robins avoid repeats; footsteps follow the walk.
7. kit fixes on top of the reference: `navigator.audioSession.type = "playback"` behind a check (iPhone silent switch), mute first in tab order and remembered, nothing autoplays before the click (WCAG 1.4.2), VO ducks the music bus.

## 3. targets for OUR files (the gate, check with `python3 -I tools/audio_measure.py`)

| layer | LUFS (file) | true peak | other |
|---|---|---|---|
| beds / drones | -19 +- 2.5 (wind may sit lower, to -26) | <= -1.5 dBTP | centroid < 1300 Hz, L/R corr < 0.5, >= 30 s, seam <= +1 dB (clean loop) |
| interaction loops | -35 to -25 | <= -6 | seam <= +1 dB |
| one-shots | -45 to -28 | <= -6 | 3 to 7 variants each; UI bright (centroid > 3 kHz), steps 1.5-3 kHz |
| stinger | -18 to -15 | <= -1 | one per transition, the loudest thing allowed |
| bed mix per beat (as played, all loops together) | -24 +- 3 | <= -1 | about 6 dB under the voice; measured by lab/tools/test-sound.mjs from the real output |
| VO | -20.5 +- 1.5 (mono file = -17.5 as played) | <= -2 | mono, word timestamps JSON in the Scribe shape `{id: {text, words: [{text, start, end, type}]}}` |

loudness convention: every LUFS number here is measured on the FILE as shipped. a mono file reads 3.01 dB under the same signal on two channels (BS.1770 sums channel power; checked on our files: 2.9 to 3.1 dB), and browsers play mono on both speakers, so the reference VO at -20.5 (mono files) plays like -17.5 next to the stereo beds. our builders level stereo masters "as played" and gate the shipped file.

seam = the jump from a file's last sample back to its first, in dB against the 99th percentile of the file's own sample-to-sample steps (above 0 = a step bigger than almost any inside the file = a click when looped). reference drones measure -20 to -3 dB (clean); their wind +1.95 and portal base +17.7 would click if looped raw (the bundle trims some files in code). an earlier version of the metric (jump vs rms) was wrong for noise and was replaced, see logs/LOG.md.

short one-shots are padded to >= 1.2 s with silence before measuring: BS.1770 loudness gates on 400 ms blocks and reads a 0.2 s click as -70 LUFS (the reference ships its one-shots as 1.5-2 s files too).

## 4. how we make each layer (from research/r3/AUDIO.md, tested where marked)

| layer | tool | status |
|---|---|---|
| drones, beds | audio-as-code (MIT, Python, renders sample-aligned stems; tested here 2026-10-10: 18.5 s, 6 stems in 0.8 s) + numpy noise synthesis for wind/air | tested (demo only) |
| one-shots, interaction loops | numpy synthesis (filtered noise + envelopes: pen scratch, paper, steps, blips, crack) with seeds for round robins | to build |
| VO scratch | Kokoro-82M (Apache-2.0, CPU, English word timestamps) | to test |
| VO final | a human read + forced alignment (ctc-forced-aligner) | later |
| runtime | raw Web Audio: buses music / sfx / vo -> limiter -> master | to build |
