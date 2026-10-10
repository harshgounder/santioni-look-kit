# snap a generated image to the art-bible inks (art/ART-BIBLE.md rule 1 + section 2)
# usage: python3 -I tools/inkify.py IN.png OUT.png [#hex ...]   (hex = the beat's allowed colours)
# neutral pixels -> ink or paper by luma; coloured pixels -> nearest allowed colour (or ink/paper if none given).
# runs at 2x size and box-downsamples, so edges keep one pixel of anti-aliasing instead of jaggies.
import sys
import numpy as np
from PIL import Image

INK, PAPER = np.array([21, 21, 21]), np.array([243, 243, 243])

def inkify(src, dst, colours):
    im = Image.open(src).convert('RGB')
    w, h = im.size
    a = np.asarray(im.resize((w * 2, h * 2), Image.BICUBIC)).astype(np.float64)
    L = a @ np.array([.2126, .7152, .0722]); C = a.max(2) - a.min(2)
    out = np.where((L < 131)[..., None], INK, PAPER).astype(np.float64)   # 131 = midpoint of paper and ink luma
    if colours:
        pal = np.array([[int(c[i:i + 2], 16) for i in (1, 3, 5)] for c in colours], np.float64)
        spot = C >= 40
        d = ((a[spot][:, None, :] - pal[None]) ** 2).sum(2)
        out[spot] = pal[d.argmin(1)]
    Image.fromarray(out.astype(np.uint8)).resize((w, h), Image.BOX).save(dst)

if __name__ == '__main__':
    inkify(sys.argv[1], sys.argv[2], sys.argv[3:])
