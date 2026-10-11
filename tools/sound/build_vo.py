# scratch voice-over for the story script, with word timings for the karaoke captions
# usage: .venv-vo/bin/python tools/sound/build_vo.py [--voice af_heart] [--speed 1.0]   (keep 1.0: below it Kokoro adds a
#   phantom vowel at clip start, hexgrad/kokoro#344)
#   reads lab/src/scenes/story-script.json (the same lines the captions show), one clip per caption: vo-<beat>-<n>
#   TTS: Kokoro-82M (Apache-2.0, CPU). word times come from the model's own durations (English only)
#   writes lab/public/audio/vo-*.ogg/.m4a (mono file at -20.5 LUFS = -17.5 as played, like the reference; sound
#   bible 3), adds them to manifest.json, and
#   lab/public/audio/vo-timestamps.json in the speech-to-text shape the reference used:
#   { id: { text, words: [ { text, start, end, type: 'word' | 'spacing' } ] } }
# a final read should be a human voice: record it, align it with an aligner whose MODEL licence allows it (the
# default ctc-forced-aligner model is CC-BY-NC: not for a shipped kit), keep this JSON shape.
import argparse, json, subprocess, sys
from pathlib import Path
import numpy as np
import soundfile as sf
from kokoro import KPipeline

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).parent))
from build_sound import level, encode, MASTERS, OUT, SR  # noqa: E402

LEAD = 0.25  # seconds of silence before the first word

def words_of(result, offset):
    out = []
    for t in result.tokens or []:
        if t.start_ts is None or t.end_ts is None:
            if out and t.text.strip():              # punctuation without timing joins the previous word
                out[-1]['text'] += t.text
            continue
        if not any(c.isalnum() for c in t.text):
            if out: out[-1]['text'] += t.text
            continue
        out.append({'text': t.text, 'start': round(offset + t.start_ts, 3), 'end': round(offset + t.end_ts, 3), 'type': 'word'})
        if t.whitespace:
            out.append({'text': ' ', 'start': out[-1]['end'], 'end': out[-1]['end'], 'type': 'spacing'})
    return out

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--voice', default='af_heart'); ap.add_argument('--speed', type=float, default=1.0); ap.add_argument('--force', action='store_true', help='rebuild every line')   # < 1 adds a phantom vowel at clip start (hexgrad/kokoro#344)
    a = ap.parse_args()
    script = json.loads((ROOT / 'lab/src/scenes/story-script.json').read_text())
    pipe = KPipeline(lang_code='a', repo_id='hexgrad/Kokoro-82M')
    stamps, manifest_path, fails = {}, OUT / 'manifest.json', 0
    manifest = json.loads(manifest_path.read_text())
    # only changed lines are rebuilt: a re-encode changes every file's bytes (Ogg streams get a random serial) even
    # when the audio is the same, so a full rebuild showed all clips as changed in git. same text + voice + speed
    # and both files on disk = keep the clip and its timings (--force rebuilds all)
    old = json.loads((OUT / 'vo-timestamps.json').read_text()) if (OUT / 'vo-timestamps.json').exists() else {}
    for beat, lines in script['beats'].items():
        for i, text in enumerate(lines):
            vid = f'{beat}-{i + 1}'
            o = old.get(vid)
            if (not a.force and o and o.get('text') == text and o.get('voice') == f'kokoro-82m/{a.voice}' and o.get('speed', 1.0) == a.speed
                    and (OUT / f'vo-{vid}.ogg').exists() and (OUT / f'vo-{vid}.m4a').exists() and f'vo-{vid}' in manifest['sounds']):
                stamps[vid] = o; print(f'KEEP vo-{vid:10} unchanged'); continue
            audio, words, t = [], [], LEAD
            for r in pipe(text, voice=a.voice, speed=a.speed):
                words += words_of(r, t)
                chunk = r.audio.numpy() if hasattr(r.audio, 'numpy') else np.asarray(r.audio)
                audio.append(chunk); t += len(chunk) / 24000
            x = np.concatenate([np.zeros(int(LEAD * 24000)), *audio, np.zeros(int(0.35 * 24000))])
            raw = MASTERS / f'vo-{vid}.24k.wav'; MASTERS.mkdir(parents=True, exist_ok=True); sf.write(raw, x, 24000)
            # to 48 kHz stereo float for the shared level() step, then mono files
            pcm = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(raw), '-ar', str(SR), '-ac', '2', '-f', 'f32le', '-'], capture_output=True, check=True).stdout
            st = np.frombuffer(pcm, np.float32).reshape(-1, 2).astype(np.float64)
            # encode-aware ceiling: lossy encoding raises peaks (vo-crumble-1 came out at -1.3 dBTP from a -2 master),
            # so if a SHIPPED file (ogg or m4a) peaks over -2, re-level the master lower by the overshoot + 0.4 dB (AAC overshoots most)
            from audio_measure import measure
            ceiling = -2.0
            for attempt in range(8):
                m = level(st, MASTERS / f'vo-{vid}.wav', -17.5, ceiling)  # stereo master, as played
                encode(MASTERS / f'vo-{vid}.wav', f'vo-{vid}', mono=True)
                mono = measure(str(OUT / f'vo-{vid}.ogg'))                 # the shipped mono files
                aac = measure(str(OUT / f'vo-{vid}.m4a'))
                over = max(mono['true_peak_dbtp'], aac['true_peak_dbtp']) + 2
                if over <= 0: break
                ceiling -= over + 0.4
            manifest['sounds'][f'vo-{vid}'] = {'bus': 'vo', 'loop': False, 'seconds': m['seconds'], 'lufs': m['lufs_i'], 'files': [f'vo-{vid}.ogg', f'vo-{vid}.m4a']}
            # the model's last word also covers the closing punctuation pause (measured +0.18..0.22 s past the
            # speech): end it where the shipped audio actually falls under -42 dBFS
            pcm = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(OUT / f'vo-{vid}.ogg'), '-ac', '1', '-ar', '48000', '-f', 'f32le', '-'], capture_output=True, check=True).stdout
            y = np.frombuffer(pcm, np.float32); env = np.sqrt(np.convolve(y ** 2, np.ones(480) / 480, 'same'))
            speech_end = np.nonzero(env > 10 ** (-42 / 20))[0][-1] / 48000
            last = [w for w in words if w['type'] == 'word'][-1]
            last['end'] = round(max(last['start'] + 0.05, min(last['end'], speech_end + 0.02)), 3)
            stamps[vid] = {'text': text, 'voice': f'kokoro-82m/{a.voice}', 'speed': a.speed, 'words': words}
            n = sum(w['type'] == 'word' for w in words)
            ok = abs(mono['lufs_i'] + 20.5) <= 1.5 and max(mono['true_peak_dbtp'], aac['true_peak_dbtp']) <= -2 and n == len(text.split())
            fails += not ok
            print(f"{'PASS' if ok else 'FAIL'} vo-{vid:10} {m['seconds']:5.2f}s mono-file lufs {mono['lufs_i']:6.1f} tp ogg {mono['true_peak_dbtp']:5.1f} m4a {aac['true_peak_dbtp']:5.1f} ceiling {ceiling:5.1f} words {n}/{len(text.split())}")
    manifest_path.write_text(json.dumps(manifest, indent=1) + '\n')
    (OUT / 'vo-timestamps.json').write_text(json.dumps(stamps, indent=1) + '\n')
    print(f'{fails} gate failures')
    sys.exit(1 if fails else 0)       # v1 printed FAIL and still exited 0

if __name__ == '__main__':
    main()
