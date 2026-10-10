# M1 fallback: timing facts from a screen capture (reference clips only, nothing shipped)
# usage: python3 -I tools/motion.py CLIP.mp4 [more ...]
# per clip: fps, duration, hard cuts, motion segments (start, length, peak change),
# and the boil rate = dominant period of "small redraw" changes while nothing else moves
import json, subprocess, sys
import numpy as np

def frames(path, w=400, h=300):
    probe = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=avg_frame_rate',
                            '-of', 'csv=p=0', path], capture_output=True, text=True).stdout.strip()
    num, den = (probe.split('/') + ['1'])[:2]
    fps = float(num) / float(den)
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-vf', f'scale={w}:{h}', '-f', 'rawvideo', '-pix_fmt', 'gray', '-'],
                         capture_output=True).stdout
    return fps, np.frombuffer(raw, np.uint8).reshape(-1, h, w).astype(np.int16)

def analyse(path):
    fps, f = frames(path)
    # Awwwards 1600x1200 capture -> site viewport crop (D5 method), scaled to 400x300
    f = f[44:256, 16:379]
    d = np.abs(np.diff(f, axis=0))
    changed = (d > 24).mean(axis=(1, 2)) * 100          # % of pixels that changed between frames
    t = lambda i: round(i / fps, 2)
    cuts = [t(i + 1) for i in np.nonzero(changed > 35)[0]]
    moving = changed > 2.0
    segs, i = [], 0
    while i < len(moving):
        if moving[i]:
            j = i
            while j < len(moving) and moving[j]: j += 1
            segs.append({'start_s': t(i), 'len_s': round((j - i) / fps, 2), 'peak_pct': round(float(changed[i:j].max()), 1)})
            i = j
        else: i += 1
    # boil: in quiet stretches, small changes come in bursts; take the spacing between bursts
    quiet = changed < 2.0
    bursts = np.nonzero(quiet & (changed > 0.05) & np.r_[True, changed[1:] > changed[:-1] * 1.5])[0]
    gaps = np.diff(bursts) / fps
    gaps = gaps[(gaps > 0.03) & (gaps < 0.5)]
    boil_hz = round(float(1 / np.median(gaps)), 1) if len(gaps) > 3 else None
    return {'clip': path.split('/')[-1][:2], 'fps': round(fps, 2), 'dur_s': t(len(f)), 'cuts_s': cuts,
            'motion_segments': segs[:12], 'quiet_pct_of_time': round(100 * float(quiet.mean()), 1),
            'boil_hz_est': boil_hz, 'boil_gap_s_q25_50_75': [round(float(np.percentile(gaps, p)), 3) for p in (25, 50, 75)] if len(gaps) > 3 else None}

if __name__ == '__main__':
    for p in sys.argv[1:]:
        print(json.dumps(analyse(p)))
