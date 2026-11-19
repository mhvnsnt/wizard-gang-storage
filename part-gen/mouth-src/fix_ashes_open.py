#!/usr/bin/env python3
"""Ashes open-mouth fix v3 (owner 2026-10-29 ~12:56 CDT): E, H, O_ROUND (+ D,
same builder) rebuilt WITHOUT the square crop.

Owner's complaint: the original ashes_open() cut straight horizontal
rectangular strips off the grin (rows 0..50% / 55%..100%), slicing through
teeth and leaving fragment rows when the mouth opens. The cut must follow
the RIDGE LINE between the top and bottom teeth rows.

Method (verified on a debug overlay before compositing):
- Ridge = darkest seam row per column, found on horizontally-blurred
  darkness (the seam is a horizontal dark line; tooth dividers are vertical,
  so a wide horizontal blur keeps the seam and kills divider noise), band
  limited to 38%..80% of each column's own teeth span, then median-smoothed.
  The overlay line tracks the visible ridge across the grin.
- Split the grin along that line; the seam rows themselves drop out (they
  are the mouth line). Every tooth stays whole, on its own row's piece.
- Pieces stay REGISTERED at full grin canvas (no trim, no squash, no
  flattening): top piece sits at the top of the opening, bottom piece is
  shifted down whole so its arc forms the bottom of the opening, both
  clipped to the opening ellipse so edges follow the mouth outline.
His bottom row is naturally segmented (lower teeth peek in clusters in the
source grin) — the pieces keep his real pixels, gaps included.
"""
import os
import numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import median_filter, uniform_filter

SRC = os.path.expanduser("~/workspace/_wg-mouth-src/rig")
OUT = os.path.expanduser("~/workspace/your_files/wizard-gang-mouth-sets")

m = Image.open(f"{SRC}/ashes/rig_layers/09_mouth.png").convert("RGBA")
sub = np.array(m)[:, 148:228]
ys = np.where(sub[:, :, 3] > 10)[0]
grill = m.crop((146, ys.min() - 2, 230, ys.max() + 3))
grill = grill.resize((grill.width * 4, grill.height * 4), Image.LANCZOS)
W, H = grill.size
g = np.array(grill).astype(np.float32)
alpha = g[:, :, 3]
mask = (alpha > 10).astype(np.float32)
lum = 0.35 * g[:, :, 0] + 0.45 * g[:, :, 1] + 0.20 * g[:, :, 2]
num = uniform_filter(lum * mask, size=(3, 31))
den = uniform_filter(mask, size=(3, 31))
dark = np.where(den > 0.05, 255.0 - num / np.maximum(den, 1e-6), 0.0)

seam = np.full(W, np.nan)
for x in range(W):
    col = np.where(alpha[:, x] > 10)[0]
    if len(col) < 8:
        continue
    y0, y1 = int(col.min()), int(col.max())
    lo = int(y0 + 0.38 * (y1 - y0)); hi = int(y0 + 0.80 * (y1 - y0))
    if hi - lo < 3:
        continue
    seam[x] = lo + int(np.argmax(dark[lo:hi, x]))
xs = np.arange(W)
ok = ~np.isnan(seam)
seam = np.interp(xs, xs[ok], seam[ok])
seam = median_filter(seam, size=31, mode="nearest")
seam = uniform_filter(seam, size=11, mode="nearest")
print("seam y range:", seam.min(), seam.max(), "grill H:", H)

yy = np.arange(H)[:, None]
garr = np.array(grill)
top_arr = garr.copy(); bot_arr = garr.copy()
top_arr[yy > (seam[None, :] - 1)] = 0
bot_arr[yy < (seam[None, :] + 1)] = 0
top_piece = Image.fromarray(top_arr, "RGBA")   # full canvas, registered
bot_piece = Image.fromarray(bot_arr, "RGBA")

def ashes_open3(oh_mult, tongue=False):
    ow, oh = int(W * 0.94), int(H * oh_mult)
    out = Image.new("RGBA", (ow, oh), (0, 0, 0, 0))
    ImageDraw.Draw(out).ellipse([2, 2, ow - 3, oh - 3], fill=(9, 5, 4, 255))
    emask = Image.new("L", (ow, oh), 0)
    ImageDraw.Draw(emask).ellipse([2, 2, ow - 3, oh - 3], fill=255)
    tw = int(ow * 0.94)
    th = int(H * tw / W)
    top = top_piece.resize((tw, th), Image.LANCZOS)
    bot = bot_piece.resize((tw, th), Image.LANCZOS)
    layer = Image.new("RGBA", (ow, oh), (0, 0, 0, 0))
    if tongue:
        td = ImageDraw.Draw(layer)
        twd, thd = ow * 0.46, oh * 0.30
        td.ellipse([(ow - twd) / 2, oh - thd * 1.02, (ow + twd) / 2, oh + thd * 0.30],
                   fill=(156, 56, 60, 255))
    layer.alpha_composite(top, ((ow - tw) // 2, int(oh * 0.02)))
    layer.alpha_composite(bot, ((ow - tw) // 2, oh - th - int(oh * 0.02)))
    out.alpha_composite(Image.composite(layer, Image.new("RGBA", (ow, oh), (0, 0, 0, 0)), emask))
    return out

def save(im, shape):
    im.save(os.path.join(OUT, "ashes", f"WG_ASHES_MOUTH_{shape}.png"))
    print("saved", shape, im.size)

save(ashes_open3(2.15), "D")
save(ashes_open3(1.5), "E")
save(ashes_open3(1.65, tongue=True), "H")
save(ashes_open3(1.8), "O_ROUND")
