# measure a render against the D5 art rules (research/r2/D5-art-craft.md)
# usage: python3 -I tools/measure.py shot.png [more.png ...]
# prints, per image: black/white/grey/spot % of frame and of the figure box, solid-mass share of black,
# and hatch width / spacing from local structure-tensor patches, plus crossing_patches_pct.
# crossing_patches_pct calibration (2026-10-10): synthetic crosshatch 100%, synthetic parallel 0%,
# Santioni viewport frames 01-09 (no crosshatch) 4-22% from edge and type residue. gate: stay inside 0-22.
import json, sys
import numpy as np
from PIL import Image

def box(m, r):  # sum of m over a (2r+1)^2 box, via an integral image
    p = np.pad(m.astype(np.int32), r + 1)
    c = p.cumsum(0).cumsum(1)
    k = 2 * r + 1
    return (c[k:, k:] - c[:-k, k:] - c[k:, :-k] + c[:-k, :-k])[: m.shape[0], : m.shape[1]]

def otsu(v):
    h, e = np.histogram(v, 64)
    w = np.cumsum(h); mu = np.cumsum(h * e[:-1]); best, t = -1, v.mean()
    for i in range(1, 63):
        w0, w1 = w[i], w[-1] - w[i]
        if w0 == 0 or w1 == 0: continue
        m0, m1 = mu[i] / w0, (mu[-1] - mu[i]) / w1
        b = w0 * w1 * (m0 - m1) ** 2
        if b > best: best, t = b, e[i + 1]
    return t

def blur(a, r):
    return box(a, r) / (2 * r + 1) ** 2

def measure(path):
    a = np.asarray(Image.open(path).convert('RGB')).astype(np.float64)
    L = a @ np.array([.2126, .7152, .0722]); C = a.max(2) - a.min(2)
    spot = C >= 40; ach = ~spot
    black, white = ach & (L < 70), ach & (L > 200); grey = ach & ~black & ~white
    pct = lambda m, k: round(100 * float((m & k).sum()) / max(1, k.sum()), 1)
    frame = np.ones_like(black)
    ys, xs = np.nonzero(~white | spot)
    fig = np.zeros_like(black)
    if len(ys): fig[ys.min():ys.max() + 1, xs.min():xs.max() + 1] = True
    solid_core = box(black, 3) == 49
    solid = black & (box(solid_core, 3) > 0)

    # hatch: 24 px patches inside the figure, structure tensor -> direction + coherence,
    # then a luma profile across the lines through the patch centre
    gy, gx = np.gradient(L)
    jxx, jyy, jxy = blur(gx * gx, 3), blur(gy * gy, 3), blur(gx * gy, 3)
    widths, spacings, angles = [], [], []
    P, H = 24, 16
    for y in range(H, L.shape[0] - H, P // 2):
        for x in range(H, L.shape[1] - H, P // 2):
            if not fig[y, x]: continue
            sl = np.s_[y - P // 2:y + P // 2, x - P // 2:x + P // 2]
            a_, b_, c_ = jxx[sl].sum(), jyy[sl].sum(), jxy[sl].sum()
            tr = a_ + b_
            if tr < 1e3: continue
            coh = np.sqrt((a_ - b_) ** 2 + 4 * c_ ** 2) / tr
            if coh < 0.5: continue
            th = 0.5 * np.arctan2(2 * c_, a_ - b_)           # gradient direction = across the lines
            t = np.arange(-H, H + 1)
            px, py = np.clip(np.round(x + t * np.cos(th)).astype(int), 0, L.shape[1] - 1), np.clip(np.round(y + t * np.sin(th)).astype(int), 0, L.shape[0] - 1)
            prof = L[py, px]
            if prof.max() - prof.min() < 80: continue
            dark = prof < otsu(prof)
            runs, start = [], None
            for i, d in enumerate(dark):
                if d and start is None: start = i
                if not d and start is not None: runs.append((start, i)); start = None
            runs = [r for r in runs if r[0] > 0]                # drop runs touching the profile ends
            if len(runs) < 3 or any(r[1] - r[0] > 10 for r in runs): continue
            widths += [r[1] - r[0] for r in runs]
            cs = [(r[0] + r[1]) / 2 for r in runs]
            spacings += list(np.diff(cs))
            angles.append((np.degrees(th) + 90) % 180)          # line direction
    q = lambda v: [round(float(np.percentile(v, p)), 1) for p in (25, 50, 75)] if len(v) else None

    # crossing hatch = two line families inside the SAME patch (different surfaces may differ, that's fine).
    # a crossing is a 2D lattice: two strong peaks in the patch spectrum at orientations >= 30 deg apart.
    # one family gives one peak (plus harmonics on the same orientation); stipple dots give no strong peak.
    F = 32
    win = np.outer(np.hanning(F), np.hanning(F))
    fy, fx = np.meshgrid(np.fft.fftfreq(F), np.fft.fftfreq(F), indexing='ij')
    rad = np.hypot(fx, fy)
    ori = np.degrees(np.arctan2(fy, fx)) % 180
    band = (rad > 1 / 11) & (rad < 0.5)                      # periods 2..11 px (hatch, not edges)
    textured = crossing = 0
    for y in range(F // 2, L.shape[0] - F // 2, F):
        for x in range(F // 2, L.shape[1] - F // 2, F):
            if not fig[y, x]: continue
            patch = L[y - F // 2:y + F // 2, x - F // 2:x + F // 2]
            dk = (patch < 131).mean()  # 131 = midpoint of paper 243 and ink 20
            if patch.std() < 40 or not 0.15 < dk < 0.85: continue  # needs both ink and paper
            textured += 1
            pw = np.abs(np.fft.fft2((patch - patch.mean()) * win)) ** 2 * band
            i = pw.argmax()
            d = np.abs(ori - ori.flat[i]); d = np.minimum(d, 180 - d)
            j = (pw * (d >= 30)).argmax()
            # a hatch family is a sharp spike; a single edge spreads its energy along a whole ray
            def sharp(k):
                dd = np.abs(ori - ori.flat[k]); ray = (np.minimum(dd, 180 - dd) < 8) & band
                return pw.flat[k] / (pw[ray].mean() + 1e-9)
            if pw.flat[j] >= 0.4 * pw.flat[i] and sharp(j) > 4: crossing += 1

    return {
        'file': path,
        'frame': {k: pct(m, frame) for k, m in [('black', black), ('white', white), ('grey', grey), ('spot', spot)]},
        'figure_box': {k: pct(m, fig) for k, m in [('black', black), ('white', white), ('grey', grey), ('spot', spot)]},
        'solid_share_of_black': round(100 * float(solid.sum()) / max(1, black.sum()), 1),
        'hatch': {'patches': len(angles), 'width_px_q25_50_75': q(widths), 'spacing_px_q25_50_75': q(spacings),
                  'crossing_patches_pct': round(100 * crossing / max(1, textured), 1), 'textured_patches': textured},
    }

if __name__ == '__main__':
    for f in sys.argv[1:]:
        print(json.dumps(measure(f)))
