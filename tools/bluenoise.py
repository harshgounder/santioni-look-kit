# blue-noise texture by void-and-cluster (Ulichney 1993), our own: rank every pixel so that each threshold
# level is evenly spread. used for the paper grain (art bible rule 1: grain in the final pass).
# usage: python3 -I tools/bluenoise.py OUT.png [size=128] [seed=1]
import sys
import numpy as np
from PIL import Image

def blue_noise(n, sigma=1.5, seed=1):
    rng = np.random.default_rng(seed)
    f = np.fft.fftfreq(n)
    g = np.exp(-2 * (np.pi * sigma) ** 2 * (f[:, None] ** 2 + f[None, :] ** 2))   # gaussian in frequency space
    energy = lambda m: np.real(np.fft.ifft2(np.fft.fft2(m) * g))                   # circular gaussian blur
    m = np.zeros((n, n), bool)
    m.flat[rng.choice(n * n, n * n // 10, replace=False)] = True
    while True:                                                                    # 1. spread the initial points
        e = energy(m)
        c = np.argmax(np.where(m, e, -np.inf)); m.flat[c] = False
        e = energy(m)
        v = np.argmin(np.where(m, np.inf, e)); m.flat[v] = True
        if c == v: break
    rank = np.zeros(n * n, np.int32)
    ones = int(m.sum())
    t = m.copy()
    for r in range(ones - 1, -1, -1):                                              # 2. rank the initial points
        e = energy(t); c = np.argmax(np.where(t, e, -np.inf)); t.flat[c] = False; rank[c] = r
    t = m.copy()
    for r in range(ones, n * n):                                                   # 3. fill the voids
        e = energy(t); v = np.argmin(np.where(t, np.inf, e)); t.flat[v] = True; rank[v] = r
    return rank.reshape(n, n) / (n * n - 1)

if __name__ == '__main__':
    out, n, seed = sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 128, int(sys.argv[3]) if len(sys.argv) > 3 else 1
    b = blue_noise(n, seed=seed)
    Image.fromarray(np.round(b * 255).astype(np.uint8)).save(out)
    hist = np.histogram(b, 4, (0, 1))[0]
    # check: blue noise has almost no low-frequency energy
    p = np.abs(np.fft.fftshift(np.fft.fft2(b - b.mean()))) ** 2
    yy, xx = np.indices(p.shape) - n // 2; r = np.hypot(yy, xx)
    print(out, n, 'levels per quarter', hist.tolist(), 'low/high freq power', round(float(p[r < n / 16].mean() / p[r > n / 4].mean()), 4))
