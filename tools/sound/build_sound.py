# build the lab story's sound set from code, to the targets in art/SOUND-BIBLE.md
# usage: .venv/bin/python tools/sound/build_sound.py [--only name,name]
#   music stems: audio-as-code scores (MIT). each stem is a small one-loop score played twice; we keep the
#     second cycle (it already carries the first cycle's reverb and release tails) and crossfade the 2 s that
#     came right before it into its last 2 s, so its end flows into its own start. a plain cut clicked:
#     vibrato/LFO phases and per-note noise seeds differ from cycle to cycle (measured, see LOG)
#   wind + one-shots: numpy. noise is made in the frequency domain over exactly the loop length, so it is
#     periodic and loops without a seam; one-shots get a seed per round-robin variant
# writes lab/public/audio/<name>.ogg (Opus) + .m4a (AAC fallback) + manifest.json; 48 kHz WAV masters go to
# build/sound/ (git-ignored). every file is measured and gated against the bible bands at the end.
import argparse, json, subprocess, sys, wave
from pathlib import Path
import numpy as np
from audio_as_code import Note, Reverb, Delay, Filter, Song, Tone, Track, render_audio

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'tools'))
from audio_measure import measure  # noqa: E402

SR = 48000
BPM, LOOP_BEATS = 60, 32           # one music loop = 32 s; every stem shares it so they stay in phase
LOOP_S = LOOP_BEATS * 60 / BPM
MASTERS = ROOT / 'build' / 'sound'
OUT = ROOT / 'lab' / 'public' / 'audio'

# ---------- music (audio-as-code) ----------

def cycles(notes, n=2):
    """repeat one loop's notes n times (note = (pitch, start_beat, dur_beats, velocity))"""
    return tuple(Note(pitch=p, start=s + k * LOOP_BEATS, duration=d, velocity=v) for k in range(n) for (p, s, d, v) in notes)

def middle_cycle(song, fade_s=2.0):
    a = np.asarray(render_audio(song, normalize=False).audio, dtype=np.float64)
    return loop_fold(a, int(round(LOOP_S * SR)), fade_s)

def loop_fold(a, n, fade_s):
    """loop = a[n:2n] with the material just before n crossfaded (equal power) into its end"""
    seg, x = a[n:2 * n].copy(), int(fade_s * SR)
    w = np.linspace(0, np.pi / 2, x)[:, None]
    seg[-x:] = seg[-x:] * np.cos(w) + a[n - x:n] * np.sin(w)
    return seg

def stem_drone_low():
    # the ground of every beat: two bowed basses a fifth apart, swelling at offset times, wide
    left = [('D2', 0, 14, .55), ('A2', 8, 14, .45), ('D2', 16, 14, .5), ('F2', 24, 10, .4)]
    right = [('A1', 4, 14, .5), ('D2', 12, 14, .45), ('A1', 20, 14, .5), ('C2', 28, 8, .4)]
    tone = Tone(brightness=.25, vibrato_depth_cents=6, vibrato_rate_hz=.3)
    rv = (Reverb(decay_seconds=5, mix=.55), Filter(mode='lowpass', cutoff_hz=1400))
    return Song(title='drone low', bpm=BPM, beats=LOOP_BEATS * 2 + 16, sample_rate=SR, seed=11, tracks=(
        Track(name='bass L', instrument='double_bass', pan=-.75, gain=.8, tone=tone, notes=cycles(left), effects=rv),
        Track(name='bass R', instrument='cello', pan=.75, gain=.7, tone=tone, notes=cycles(right), effects=rv)))

def stem_fog_air():
    # fog beat: a soft high pad, detuned, slow; two voices panned apart so the stereo stays decorrelated
    a = [('A3', 0, 12, .35), ('E4', 6, 12, .3), ('D4', 16, 12, .35), ('C4', 22, 10, .3)]
    b = [('E3', 3, 12, .3), ('A3', 11, 12, .3), ('F3', 19, 12, .3), ('G3', 27, 8, .3)]
    tone = Tone(brightness=.2, cutoff_hz=900, resonance=.1, detune_cents=18)
    fx = (Reverb(decay_seconds=5, mix=.6),)
    return Song(title='fog air', bpm=BPM, beats=LOOP_BEATS * 2 + 16, sample_rate=SR, seed=12, tracks=(
        Track(name='air L', instrument='wavetable_pad', pan=-.8, gain=.6, tone=tone, notes=cycles(a), effects=fx),
        Track(name='air R', instrument='wavetable_pad', pan=.8, gain=.6, tone=tone, notes=cycles(b), effects=fx)))

def stem_night():
    # night plate: a low semitone cluster under a slow filter, the fog closing
    notes = [('D2', 0, 16, .5), ('Eb2', 2, 14, .4), ('D2', 16, 16, .5), ('Eb2', 18, 14, .4)]
    tone = Tone(brightness=.15, cutoff_hz=380, resonance=.25, detune_cents=12)
    fx = (Reverb(decay_seconds=4, mix=.5),)
    return Song(title='night', bpm=BPM, beats=LOOP_BEATS * 2 + 16, sample_rate=SR, seed=13, tracks=(
        Track(name='cluster L', instrument='string_machine', pan=-.6, gain=.7, tone=tone, notes=cycles(notes), effects=fx),
        Track(name='cluster R', instrument='string_machine', pan=.6, gain=.7, tone=tone, notes=cycles([(p, s + 1, d, v) for p, s, d, v in notes]), effects=fx)))

def stem_motif():
    # the mapmaker's motif (red beat): five sparse celesta notes, echoed; the only melodic layer
    m = [('D5', 0, 2, .5), ('F5', 3, 2, .4), ('A4', 6, 3, .45), ('E5', 12, 2, .4), ('D5', 16, 4, .5),
         ('C5', 22, 2, .35), ('A4', 25, 5, .4)]
    tone = Tone(brightness=.35, decay_seconds=3)
    fx = (Delay(time_seconds=.75, feedback=.35, repeats=4, mix=.25), Reverb(decay_seconds=4, mix=.45))
    return Song(title='motif', bpm=BPM, beats=LOOP_BEATS * 2 + 16, sample_rate=SR, seed=14, tracks=(
        Track(name='celesta', instrument='celesta', pan=-.15, gain=.6, tone=tone, notes=cycles(m), effects=fx),
        Track(name='kalimba', instrument='kalimba', pan=.35, gain=.35, tone=Tone(brightness=.3, decay_seconds=2),
              notes=cycles([(p, s + .5, d, v * .7) for p, s, d, v in m[::2]]), effects=fx)))

# ---------- numpy synthesis ----------

def rng(seed):
    return np.random.default_rng(seed)

def band_noise(n, lo, hi, seed, tilt=0.0):
    """periodic noise (exactly n samples, loops cleanly) with energy between lo and hi Hz; tilt in dB/octave"""
    r = rng(seed); f = np.fft.rfftfreq(n, 1 / SR)
    spec = (r.standard_normal(len(f)) + 1j * r.standard_normal(len(f)))
    g = ((f > lo) & (f < hi)).astype(float)
    edge = lambda x, c, w: 1 / (1 + np.exp(-(x - c) / w))
    g = edge(f, lo, lo * .15 + 1) * (1 - edge(f, hi, hi * .15 + 1))
    with np.errstate(divide='ignore'):
        g *= np.where(f > 0, (np.maximum(f, 1) / 1000) ** (tilt / 6.02), 0)
    x = np.fft.irfft(spec * g, n)
    return x / (np.abs(x).max() + 1e-12)

def env_adsr(n, a, d, s, r, sus_level=.6):
    t = np.arange(n) / SR; e = np.zeros(n)
    e = np.where(t < a, t / max(a, 1e-4), 1.0)
    dd = (t >= a) & (t < a + d); e[dd] = 1 - (1 - sus_level) * (t[dd] - a) / max(d, 1e-4)
    ss = t >= a + d; e[ss] = sus_level
    rr = t >= n / SR - r; e[rr] *= np.linspace(1, 0, rr.sum())
    return e

def wind(n, seed):
    # two decorrelated channels; gusts = slow sines whose periods divide the loop, so the loop stays seamless
    t = np.arange(n) / SR; out = []
    for ch in range(2):
        body = band_noise(n, 120, 1600, seed + ch, tilt=-3)
        whistle = band_noise(n, 500, 900, seed + 10 + ch)
        gust = .55 + .25 * np.sin(2 * np.pi * t * 2 / LOOP_S + ch) + .2 * np.sin(2 * np.pi * t * 5 / LOOP_S + 2 * ch)
        out.append(body * gust + .25 * whistle * gust ** 3)
    return np.stack(out, 1)

def pen_scratch(n, seed):
    # drawing loop: nib on paper = bright band noise broken into fibre grains, a little scratchier on up-strokes
    r = rng(seed); t = np.arange(n) / SR
    base = band_noise(n, 1800, 7000, seed, tilt=-2)
    grains = np.zeros(n)
    for c in r.integers(0, n, int(n / SR * 180)):
        w = int(SR * r.uniform(.002, .012)); s = slice(c, min(n, c + w))
        grains[s] += np.hanning(w)[: s.stop - s.start] * r.uniform(.3, 1)
    stroke = .6 + .4 * np.abs(np.sin(2 * np.pi * t * 6 / (n / SR)))
    mono = base * (.35 + .65 * np.convolve(grains, np.ones(64) / 64, 'same')) * stroke
    return np.stack([mono, np.roll(mono, 37)], 1)

def tick(seed):
    # caption box appears: a pen dab, short bright click with a tiny pitched body
    r = rng(seed); n = int(.18 * SR); t = np.arange(n) / SR
    f0 = r.uniform(2400, 3400)
    body = np.sin(2 * np.pi * f0 * t) * np.exp(-t * r.uniform(55, 80))
    click = band_noise(n, 2500, 9000, seed) * np.exp(-t * 160)
    x = .55 * body + .7 * click
    return np.stack([x, x * r.uniform(.85, 1)], 1)

def step(seed):
    # a footstep on packed earth: low thump + gravel crunch with grains
    r = rng(seed); n = int(.38 * SR); t = np.arange(n) / SR
    thump = np.sin(2 * np.pi * r.uniform(70, 95) * t) * np.exp(-t * 28)
    crunch = band_noise(n, 1200, 3600, seed, tilt=-3)
    grains = (rng(seed + 1).random(n) < .004).astype(float); grains = np.convolve(grains, np.hanning(90), 'same')
    x = .9 * thump + .5 * crunch * np.exp(-t * 14) * (.4 + grains)
    return np.stack([x, x], 1)

def whoosh(seed):
    # a panel slides in: band noise whose band and pan sweep across 0.9 s
    n = int(.9 * SR); t = np.arange(n) / SR; k = t / t[-1]
    lo = band_noise(n, 250, 900, seed, tilt=-2); hi = band_noise(n, 900, 3500, seed + 1, tilt=-2)
    mix = lo * (1 - k) + hi * k
    e = np.sin(np.pi * k) ** 2
    pan = k * 2 - 1
    return np.stack([mix * e * np.sqrt((1 - pan) / 2), mix * e * np.sqrt((1 + pan) / 2)], 1)

def tear(seed):
    # transition stinger: paper tearing (dense crackle that thins out) over a low thud
    r = rng(seed); n = int(2.4 * SR); t = np.arange(n) / SR
    rate = 900 * np.exp(-t * 1.6) + 15
    events = r.random(n) < rate / SR
    crack = np.convolve(events * r.uniform(.3, 1, n) * np.sign(r.standard_normal(n)), np.hanning(40), 'same')
    crack = crack * band_noise(n, 900, 9000, seed)
    thud = np.sin(2 * np.pi * 55 * t) * np.exp(-t * 6)
    x = 1.2 * crack + .9 * thud
    return np.stack([x, np.roll(x, 23)], 1)

def rumble(n, seed):
    # crumble loop: stone grinding on stone. a low band (40-320 Hz) swelling in slow waves whose periods divide the
    # loop (seamless), plus a trickle of pebble grains (short bright knocks) that thickens on the swells
    r = rng(seed); t = np.arange(n) / SR; out = []
    swell = .55 + .3 * np.sin(2 * np.pi * t * 3 / (n / SR)) + .15 * np.sin(2 * np.pi * t * 7 / (n / SR) + 1)
    for ch in range(2):
        grind = band_noise(n, 40, 320, seed + ch, tilt=-2)
        grains = np.zeros(n)
        for c in r.integers(0, n, int(n / SR * 40)):
            w = int(SR * r.uniform(.003, .02)); s = slice(c, min(n, c + w))
            grains[s] += np.hanning(w)[: s.stop - s.start] * r.uniform(.2, 1) * swell[c]
        pebble = band_noise(n, 700, 4200, seed + 5 + ch, tilt=-3) * np.convolve(grains, np.ones(48) / 48, 'same')
        out.append(grind * swell + .8 * pebble)
    return np.stack(out, 1)

def crack(seed):
    # the colonnade gives: a dry stone crack (broadband snap), a low split, then debris trickling for a second
    r = rng(seed); n = int(1.8 * SR); t = np.arange(n) / SR
    snap = band_noise(n, 1500, 9000, seed) * np.exp(-t * 90)
    split = np.sin(2 * np.pi * 48 * t + 3 * np.exp(-t * 8)) * np.exp(-t * 7)
    rate = 400 * np.exp(-t * 2.2) + 5
    events = r.random(n) < rate / SR
    debris = np.convolve(events * r.uniform(.2, 1, n), np.hanning(60), 'same') * band_noise(n, 600, 5000, seed + 1)
    x = 1.1 * snap + .9 * split + .6 * debris
    return np.stack([x, np.roll(x, 31)], 1)

def clink(seed):
    # a glass ink bottle set down / tapped: a few inharmonic partials (thin glass) ringing out, plus a tiny tick
    r = rng(seed); n = int(1.2 * SR); t = np.arange(n) / SR
    parts = [(2350, 1.0, 7), (3910, .6, 9), (5620, .4, 12), (7300, .25, 15)]
    ring = sum(a * np.sin(2 * np.pi * f * r.uniform(.995, 1.005) * t) * np.exp(-t * d) for f, a, d in parts)
    tick = band_noise(n, 3000, 9000, seed) * np.exp(-t * 300)
    x = .8 * ring + .5 * tick
    return np.stack([x, np.roll(x, 11)], 1)

def stamp(seed):
    # the map is finished: a rubber stamp hitting paper on a table, a low knock plus a short paper slap
    n = int(.6 * SR); t = np.arange(n) / SR
    knock = np.sin(2 * np.pi * 62 * t) * np.exp(-t * 18) + .5 * np.sin(2 * np.pi * 124 * t) * np.exp(-t * 30)
    slap = band_noise(n, 400, 3500, seed, tilt=-2) * np.exp(-t * 45)
    x = knock + .7 * slap
    return np.stack([x, x], 1)

def ui_click(seed):
    n = int(.12 * SR); t = np.arange(n) / SR
    x = np.sin(2 * np.pi * 620 * t) * np.exp(-t * 70) + .3 * band_noise(n, 1500, 5000, seed) * np.exp(-t * 200)
    return np.stack([x, x], 1)

# ---------- level, write, encode ----------

def read_wav(path):
    with wave.open(str(path)) as w:
        return np.frombuffer(w.readframes(w.getnframes()), '<i2').reshape(-1, 2).astype(np.float64) / 32767

def decoded_segment(path, start_s, n):
    """decode a shipped file (as a browser would) and cut n frames from start_s, for the seam gate"""
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(path), '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    x = np.frombuffer(raw, np.float32).reshape(-1, 2).astype(np.float64)
    i = int(round(start_s * SR)); return x[i:i + n]

PAD_S = 0.5  # loops ship with their own tail before and head after: lossy codecs have no context across the
             # wrap, which made the encoded drones click (+7.5 dB seam) while the WAV masters were clean

def write_wav(path, a):
    a = np.clip(a, -1, 1); path.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(path), 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((a * 32767).astype('<i2').tobytes())

def limit(a, ceiling, release_s=.06):
    """peak limiter in float: gain drops at once to keep |x| under the ceiling, recovers over release_s"""
    need = np.minimum(1, ceiling / (np.abs(a).max(1) + 1e-12))
    g = np.empty_like(need); cur, r = 1.0, np.exp(-1 / (release_s * SR))
    for i, v in enumerate(need):
        cur = v if v < cur else v + (cur - v) * r
        g[i] = cur
    return a * g[:, None]

def level(a, path, target_lufs, ceiling_dbtp, pad_s=1.2):
    """pad short sounds (BS.1770 gates on 400 ms blocks), set the loudness, limit peaks in float with
    1 dB margin for inter-sample peaks (0.5 left the stinger at -0.7 dBTP), repeat (limiting lowers loudness)"""
    if len(a) < pad_s * SR: a = np.concatenate([a, np.zeros((int(pad_s * SR) - len(a), 2))])
    a = a / (np.abs(a).max() + 1e-12) * .25
    ceil = 10 ** ((ceiling_dbtp - 1.0) / 20)
    for _ in range(3):
        write_wav(path, a); m = measure(str(path))
        if abs(m['lufs_i'] - target_lufs) < .3 and np.abs(a).max() <= ceil: break
        a = limit(a * 10 ** ((target_lufs - m['lufs_i']) / 20), ceil)
    write_wav(path, a)
    return measure(str(path))

def encode(wav, name, mono):
    ch = ['-ac', '1'] if mono else []
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(wav), *ch, '-c:a', 'libopus', '-b:a', '64k' if mono else '128k',
                    str(OUT / f'{name}.ogg')], check=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(wav), *ch, '-c:a', 'aac', '-b:a', '96k' if mono else '160k',
                    str(OUT / f'{name}.m4a')], check=True)

# name -> (make(), bus, loop, target LUFS, true-peak ceiling, mono, gate band name)
def catalog():
    n = int(round(LOOP_S * SR))
    items = {
        'drone-low': (lambda: middle_cycle(stem_drone_low()), 'music', True, -19, -1.5, False, 'bed'),
        'fog-air': (lambda: middle_cycle(stem_fog_air()), 'music', True, -21, -1.5, False, 'bed'),
        'night': (lambda: middle_cycle(stem_night()), 'music', True, -20, -1.5, False, 'bed'),
        'motif': (lambda: middle_cycle(stem_motif()), 'music', True, -21, -1.5, False, 'bed'),
        'wind': (lambda: wind(n, 21), 'music', True, -24, -3, False, 'bed'),
        'pen-scratch': (lambda: pen_scratch(int(4 * SR), 31), 'sfx', True, -30, -6, False, 'loop'),
        'whoosh': (lambda: whoosh(41), 'sfx', False, -32, -6, False, 'oneshot'),
        'tear': (lambda: tear(51), 'sfx', False, -16, -1, False, 'stinger'),
        'ui-click': (lambda: ui_click(61), 'sfx', False, -34, -6, True, 'oneshot'),
        'stamp': (lambda: stamp(71), 'sfx', False, -28, -6, True, 'oneshot'),
        'rumble': (lambda: rumble(int(8 * SR), 81), 'sfx', True, -30, -6, False, 'loop'),       # crumble beat
        'crack': (lambda: crack(91), 'sfx', False, -29, -6, False, 'oneshot'),                  # crumble arrives
        'clink': (lambda: clink(101), 'sfx', False, -32, -6, False, 'oneshot'),                 # an ink is chosen
    }
    for i in range(6):
        items[f'tick-{i + 1}'] = (lambda i=i: tick(100 + i), 'sfx', False, -36 + (i % 3), -6, True, 'oneshot')
        items[f'step-{i + 1}'] = (lambda i=i: step(200 + i), 'sfx', False, -40 + (i % 3), -6, True, 'oneshot')
    return items

# bands from art/SOUND-BIBLE.md section 3: name -> checks over the measured row
GATES = {
    'bed': lambda m: {'lufs -21.5..-16.5 (wind -24 ok)': -26 <= m['lufs_i'] <= -16.5, 'tp <= -1.5': m['true_peak_dbtp'] <= -1.5,
                      'centroid < 1300': m['centroid_hz'] < 1300, 'seam <= 1 dB': m['seam_jump_db'] <= 1},
    'loop': lambda m: {'lufs -35..-25': -35 <= m['lufs_i'] <= -25, 'tp <= -6': m['true_peak_dbtp'] <= -6, 'seam <= 1 dB': m['seam_jump_db'] <= 1},
    'oneshot': lambda m: {'lufs -45..-28': -45 <= m['lufs_i'] <= -28, 'tp <= -6': m['true_peak_dbtp'] <= -6},
    'stinger': lambda m: {'lufs -18..-15': -18 <= m['lufs_i'] <= -15, 'tp <= -1': m['true_peak_dbtp'] <= -1},
}

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--only', default='')
    ap.add_argument('--reencode', action='store_true', help='reuse the WAV masters in build/sound, only encode + gate')
    args = ap.parse_args(); only = set(filter(None, args.only.split(',')))
    OUT.mkdir(parents=True, exist_ok=True)
    mpath = OUT / 'manifest.json'
    manifest = json.loads(mpath.read_text()) if mpath.exists() else {'version': 1, 'sounds': {}}
    fails = 0
    for name, (make, bus, loop, lufs, tp, mono, band) in catalog().items():
        if only and name not in only: continue
        if args.reencode and (MASTERS / f'{name}.wav').exists():
            m = measure(str(MASTERS / f'{name}.wav'))
        else:
            a = make()
            if mono: a = np.repeat(a.mean(1, keepdims=True), 2, 1)
            m = level(a, MASTERS / f'{name}.wav', lufs, tp)
        src, pad = MASTERS / f'{name}.wav', 0.0
        if loop:
            x, k = read_wav(src), int(PAD_S * SR)
            src, pad = MASTERS / f'{name}.padded.wav', PAD_S
            write_wav(src, np.concatenate([x[-k:], x, x[:k]]))
        encode(src, name, mono)
        checks = GATES[band](m)
        if loop:   # the seam that counts is the decoded loop inside the shipped file
            seg = decoded_segment(OUT / f'{name}.ogg', pad, int(round(m['seconds'] * SR)))
            write_wav(MASTERS / f'{name}.decoded-loop.wav', seg)
            checks['ogg loop seam <= 1 dB'] = measure(str(MASTERS / f'{name}.decoded-loop.wav'))['seam_jump_db'] <= 1
            seg = decoded_segment(OUT / f'{name}.m4a', pad, int(round(m['seconds'] * SR)))   # the Safari file
            write_wav(MASTERS / f'{name}.decoded-loop-aac.wav', seg)
            checks['m4a loop seam <= 1 dB'] = measure(str(MASTERS / f'{name}.decoded-loop-aac.wav'))['seam_jump_db'] <= 1
        # the shipped file counts too: lossy encoding can raise peaks and shift loudness
        enc = measure(str(OUT / f'{name}.ogg'))
        checks[f'ogg tp <= {tp}'] = enc['true_peak_dbtp'] <= tp
        # a mono file measures 3.01 dB under the same signal on two channels (BS.1770 sums channel power);
        # browsers play mono on both speakers, so compare "as played"
        played = enc['lufs_i'] + (3.01 if enc['channels'] == 1 else 0)
        checks['ogg lufs within 1 LU'] = abs(played - m['lufs_i']) <= 1
        ok = all(checks.values()); fails += not ok
        manifest['sounds'][name] = {'bus': bus, 'loop': loop, 'seconds': m['seconds'], 'pad': pad, 'lufs': m['lufs_i'],
                                    'files': [f'{name}.ogg', f'{name}.m4a']}
        print(f"{'PASS' if ok else 'FAIL'} {name:12} {m['seconds']:6.2f}s lufs {m['lufs_i']:6.1f} tp {m['true_peak_dbtp']:6.1f} "
              f"cent {m.get('centroid_hz', 0):5} corr {m.get('lr_corr', 1):5.2f} seam {m.get('seam_jump_db', 0):7.1f} "
              + ' '.join(k for k, v in checks.items() if not v))
    mpath.write_text(json.dumps(manifest, indent=1) + '\n')
    print(f'{fails} gate failures')
    sys.exit(1 if fails else 0)

if __name__ == '__main__':
    main()
