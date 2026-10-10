# snap a generated image to the art-bible inks (art/ART-BIBLE.md rule 1 + section 2)
# usage: python3 -I tools/inkify.py IN.png OUT.png [hex ...]   (hex = the beat's allowed colours, e.g. ab1d18)
# the '#' is optional: unquoted, a shell reads '#ab1d18' as a comment and the colour silently vanished (review #14),
# so colours are written without it and anything that is not 6 hex digits is an error
# neutral pixels -> ink or paper by luma; coloured pixels -> nearest allowed colour (or ink/paper if none given).
# runs at 2x size and box-downsamples, so edges keep one pixel of anti-aliasing instead of jaggies.
import re, sys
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
        pal = np.array([[int(c[i:i + 2], 16) for i in (0, 2, 4)] for c in colours], np.float64)
        spot = C >= 40
        d = ((a[spot][:, None, :] - pal[None]) ** 2).sum(2)
        out[spot] = pal[d.argmin(1)]
    Image.fromarray(out.astype(np.uint8)).resize((w, h), Image.BOX).save(dst)

def parse_hex(args):
    out = []
    for c in args:
        h = c.strip().lstrip('#')
        if not re.fullmatch(r'[0-9a-fA-F]{6}', h): sys.exit(f'inkify: colour {c!r} is not 6 hex digits (write ab1d18)')
        out.append(h)
    return out

if __name__ == '__main__':
    if len(sys.argv) < 3: sys.exit('usage: inkify.py IN.png OUT.png [hex ...]')
    inkify(sys.argv[1], sys.argv[2], parse_hex(sys.argv[3:]))
