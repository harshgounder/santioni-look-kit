# measure audio files for the sound bible (the audio twin of lab/tools/measure.py)
# usage: python3 -I tools/audio_measure.py a.ogg [b.wav ...] > out.jsonl
# per file: duration, channels, integrated loudness (LUFS, ffmpeg ebur128 = ITU BS.1770), loudness range,
# true peak, rms, crest factor, spectral centroid + 85% rolloff, stereo correlation + side/mid ratio,
# onset rate (spectral flux peaks per second), tempo guess from onset autocorrelation, and loop seam:
# seam: the jump from the last sample back to the first, in dB against the 99th percentile of the file's own
# sample-to-sample steps (> 0 dB = a step bigger than almost any inside the file = an audible click when looped).
# decoding and loudness use ffmpeg; everything else is numpy.
import json, re, subprocess, sys
import numpy as np

SR = 44100

def decode(path):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'],
                         capture_output=True, check=True).stdout
    ch = int(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'a:0', '-show_entries', 'stream=channels',
                             '-of', 'csv=p=0', path], capture_output=True, text=True).stdout.strip() or 2)
    return np.frombuffer(raw, np.float32).reshape(-1, 2).astype(np.float64), ch

def loudness(path):
    err = subprocess.run(['ffmpeg', '-v', 'info', '-nostats', '-i', path, '-af', 'ebur128=peak=true', '-f', 'null', '-'],
                         capture_output=True, text=True).stderr
    tail = err[err.rfind('Summary:'):]
    num = lambda k: float(m.group(1)) if (m := re.search(k + r':\s+(-?[\d.]+|-inf)', tail)) and m.group(1) != '-inf' else None
    return {'lufs_i': num('I'), 'lra_lu': num('LRA'), 'true_peak_dbtp': num('Peak')}

def db(x):
    return round(20 * np.log10(max(x, 1e-12)), 2)

def measure(path):
    x, ch = decode(path)
    n = len(x); mono = x.mean(1)
    out = {'file': path, 'seconds': round(n / SR, 3), 'channels': ch, **loudness(path)}
    if n < SR // 10:
        return out
    rms = float(np.sqrt((mono ** 2).mean())); peak = float(np.abs(x).max())
    out.update(rms_dbfs=db(rms), peak_dbfs=db(peak), crest_db=round(db(peak) - db(rms), 2))
    # spectrum: 2048-sample frames, hop 512
    w = np.hanning(2048); hop = 512
    frames = np.lib.stride_tricks.sliding_window_view(mono, 2048)[::hop] * w
    mag = np.abs(np.fft.rfft(frames, axis=1)); f = np.fft.rfftfreq(2048, 1 / SR)
    e = mag.sum(1); ok = e > e.max() * 1e-3
    cen = (mag[ok] * f).sum(1) / e[ok]
    cum = np.cumsum(mag[ok], 1); roll = f[(cum < 0.85 * cum[:, -1:]).sum(1).clip(max=len(f) - 1)]
    out.update(centroid_hz=round(float(np.median(cen))), rolloff85_hz=round(float(np.median(roll))))
    # stereo: correlation of L/R and side energy relative to mid
    L, R = x[:, 0], x[:, 1]
    corr = float(np.corrcoef(L, R)[0, 1]) if L.std() > 0 and R.std() > 0 else 1.0
    mid, side = (L + R) / 2, (L - R) / 2
    out.update(lr_corr=round(corr, 3), side_mid_db=db(np.sqrt((side ** 2).mean())) - db(np.sqrt((mid ** 2).mean())))
    # onsets: half-wave rectified spectral flux, peaks above a moving median
    flux = np.maximum(np.diff(np.log1p(mag), axis=0), 0).sum(1)
    k = 16; med = np.array([np.median(flux[max(0, i - k):i + k]) for i in range(len(flux))])
    # floor: a real onset changes at least 2% of the frame's log-spectral mass (a steady tone gives none)
    thr = np.maximum(med + 0.5 * flux.std(), 0.02 * np.log1p(mag).sum(1).mean())
    pk = (flux[1:-1] > thr[1:-1]) & (flux[1:-1] >= flux[:-2]) & (flux[1:-1] >= flux[2:])
    out['onsets_per_s'] = round(pk.sum() / (n / SR), 2)
    # tempo guess: autocorrelation of the flux between 60 and 180 bpm
    fps = SR / hop; fl = flux - flux.mean()
    ac = np.correlate(fl, fl, 'full')[len(fl) - 1:]
    lo, hi = int(fps * 60 / 180), int(fps * 60 / 60)
    if hi < len(ac) and ac[0] > 0 and pk.sum() >= 4:
        lag = lo + int(np.argmax(ac[lo:hi])); out['tempo_bpm_guess'] = round(60 * fps / lag, 1)
        out['tempo_strength'] = round(float(ac[lag] / ac[0]), 3)
    # loop seam: rms of the jump from the last sample to the first, against the file's rms
    m = int(0.01 * SR)
    steps = np.abs(np.diff(x, axis=0)).max(1)
    out['seam_jump_db'] = round(db(float(np.abs(x[-1] - x[0]).max())) - db(float(np.percentile(steps, 99))), 2)
    out['edge_rms_db'] = [db(float(np.sqrt((x[:m] ** 2).mean()))), db(float(np.sqrt((x[-m:] ** 2).mean())))]
    return out

if __name__ == '__main__':
    for p in sys.argv[1:]:
        try:
            print(json.dumps(measure(p)), flush=True)
        except Exception as ex:  # one bad file must not stop the batch
            print(json.dumps({'file': p, 'error': str(ex)[:200]}), flush=True)
