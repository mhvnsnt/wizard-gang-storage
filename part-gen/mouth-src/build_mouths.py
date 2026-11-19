#!/usr/bin/env python3
"""Build Wizard Gang mouth sets.
Ashes: variants edited from his OWN grill pixels (09_mouth.png) + cavity.
Void-face chars: Blair shapes drawn flat in the character's own void-face
language, interior/teeth palette derived per character; X_REST is a swatch
of the character's own face-void pixels (their canon rest = no visible mouth).
"""
import os, math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

SRC = os.path.expanduser("~/workspace/_wg-mouth-src/rig")
OUT = os.path.expanduser("~/workspace/your_files/wizard-gang-mouth-sets")
SS = 3  # supersample

def bbox_of(im):
    a = np.array(im)[:, :, 3]
    ys, xs = np.where(a > 10)
    return xs.min(), ys.min(), xs.max() + 1, ys.max() + 1

def crop_to(im, pad=4):
    x0, y0, x1, y1 = bbox_of(im)
    x0 = max(0, x0 - pad); y0 = max(0, y0 - pad)
    x1 = min(im.width, x1 + pad); y1 = min(im.height, y1 + pad)
    return im.crop((x0, y0, x1, y1))

def save(im, char, shape):
    d = os.path.join(OUT, char.lower())
    os.makedirs(d, exist_ok=True)
    im.save(os.path.join(d, f"WG_{char}_MOUTH_{shape}.png"))
    return im.size

results = {}

# ---------------- ASHES (real grill pixels) ----------------
grill_src = Image.open(f"{SRC}/ashes/rig_layers/09_mouth.png").convert("RGBA")
grill = crop_to(grill_src, 2)
grill = grill.resize((grill.width * 3, grill.height * 3), Image.LANCZOS)
cav_src = Image.open(f"{SRC}/ashes/rig_layers/9_mouth_cavity.png").convert("RGBA")
cavity = crop_to(cav_src, 2)
W, H = grill.size
res = {}

def rz(im, fx, fy):
    return im.resize((max(2, int(im.width * fx)), max(2, int(im.height * fy))), Image.LANCZOS)

def open_mouth(open_h_mult, tongue=False, top_frac=0.45, bot_frac=0.35):
    """Open shape: dark cavity interior + top/bottom strips of his own grill."""
    ow = int(W * 1.02); oh = int(H * open_h_mult)
    cav = cavity.resize((ow, oh), Image.LANCZOS)
    # keep only the dark interior: alpha from cavity, color forced deep maroon-black
    ca = np.array(cav).astype(np.float32)
    ca[:, :, 0] = ca[:, :, 0] * 0.25 + 12
    ca[:, :, 1] = ca[:, :, 1] * 0.15 + 3
    ca[:, :, 2] = ca[:, :, 2] * 0.15 + 5
    out = Image.fromarray(ca.astype(np.uint8), "RGBA")
    top = grill.crop((0, 0, W, int(H * top_frac))).resize((ow, int(oh * 0.30)), Image.LANCZOS)
    bot = grill.crop((0, int(H * (1 - bot_frac)), W, H)).resize((ow, int(oh * 0.26)), Image.LANCZOS)
    out.alpha_composite(top, (0, 0))
    out.alpha_composite(bot, (0, oh - bot.height))
    if tongue:
        dr = ImageDraw.Draw(out)
        tw, th = ow * 0.44, oh * 0.30
        tx, ty = (ow - tw) / 2, oh - th - oh * 0.16
        dr.rounded_rectangle([tx, ty, tx + tw, ty + th * 1.6], radius=th * 0.5, fill=(156, 56, 60, 255))
        out.alpha_composite(bot, (0, oh - bot.height))
    return out

def bare_teeth(im):
    a = np.array(im).astype(np.float32)
    r, g, b = a[:, :, 0], a[:, :, 1], a[:, :, 2]
    gold = (r > 120) & (g > 70) & (b < r * 0.62) & (a[:, :, 3] > 10)
    lum = (0.35 * r + 0.45 * g + 0.2 * b) / 255.0
    ivory = np.stack([235 * (0.55 + 0.45 * lum), 228 * (0.55 + 0.45 * lum), 205 * (0.55 + 0.45 * lum)], -1)
    a[:, :, :3] = np.where(gold[:, :, None], ivory, a[:, :, :3])
    return Image.fromarray(a.astype(np.uint8), "RGBA")

def smug(im):
    # shear: right side rises
    w, h = im.size
    coeffs = (1, 0.10, -0.10 * h * 0, 0, 1, 0)  # x' = x + 0.10*y
    return im.transform((int(w + h * 0.12), h), Image.AFFINE, (1, -0.10, 0.10 * h * 0 + h * 0.10, 0, 1, 0), Image.BICUBIC)

res["X_REST"] = save(grill, "ASHES", "X_REST")
res["A"] = save(rz(grill, 0.98, 0.26), "ASHES", "A")
res["B"] = save(rz(grill, 0.98, 0.72), "ASHES", "B")
res["C"] = save(rz(grill, 1.12, 0.85), "ASHES", "C")
res["D"] = save(open_mouth(2.3), "ASHES", "D")
res["E"] = save(open_mouth(1.55), "ASHES", "E")
res["F"] = save(rz(grill, 0.50, 0.95), "ASHES", "F")
g_top = grill.crop((0, 0, W, int(H * 0.58)))
g_bot = rz(grill.crop((0, int(H * 0.58), W, H)), 1.0, 0.38)
g_im = Image.new("RGBA", (W, g_top.height + g_bot.height), (0, 0, 0, 0))
g_im.alpha_composite(g_top, (0, 0)); g_im.alpha_composite(g_bot, (0, g_top.height))
res["G"] = save(g_im, "ASHES", "G")
res["H"] = save(open_mouth(1.7, tongue=True), "ASHES", "H")
res["O_ROUND"] = save(open_mouth(1.8), "ASHES", "O_ROUND")
res["WIDE"] = save(rz(grill, 1.30, 1.06), "ASHES", "WIDE")
hp_top = grill.crop((0, 0, W, H // 2)); hp_bot = grill.crop((0, H // 2, W, H))
hp = Image.new("RGBA", (W, H + 10), (0, 0, 0, 0))
hp.alpha_composite(hp_top, (0, 0)); hp.alpha_composite(hp_bot, (0, H // 2 + 10))
res["HOLD_POSE"] = save(hp, "ASHES", "HOLD_POSE")
res["SMUG"] = save(smug(grill), "ASHES", "SMUG")
res["BARE_TEETH"] = save(bare_teeth(grill), "ASHES", "BARE_TEETH")
results["ashes"] = res

# ---------------- VOID-FACE characters ----------------
CW, CH = 512, 360  # logical canvas

def sample_void(char_dir):
    """Void color = median of the darkest opaque cluster in the head's face
    region; mouth anchor = below the void cluster's centroid."""
    im = Image.open(f"{SRC}/{char_dir}/rig_layers/01_face_base.png").convert("RGBA")
    arr = np.array(im)
    x0, y0, x1, y1 = bbox_of(im)
    # face region: upper-middle of the head layer bbox
    fy1 = int(y0 + (y1 - y0) * 0.55)
    fx0 = int(x0 + (x1 - x0) * 0.22); fx1 = int(x0 + (x1 - x0) * 0.78)
    region = arr[y0:fy1, fx0:fx1]
    ys, xs = np.where(region[:, :, 3] > 200)
    px = region[ys, xs]
    lum = px[:, :3].astype(int).sum(axis=1)
    dark = px[lum < 170]
    dys, dxs = ys[lum < 170], xs[lum < 170]
    if len(dark) == 0:
        return (8, 6, 18), (int((x0 + x1) / 2), int(y0 + (y1 - y0) * 0.4))
    # keep only the darkest quartile so hood shading can't outvote the void
    dl = dark[:, :3].astype(int).sum(axis=1)
    keep = dl <= np.percentile(dl, 25)
    dark, dys, dxs = dark[keep], dys[keep], dxs[keep]
    med = np.median(dark[:, :3], axis=0).astype(int)
    vx0, vx1 = dxs.min(), dxs.max(); vy0, vy1 = dys.min(), dys.max()
    anchor = (int(fx0 + (vx0 + vx1) / 2), int(y0 + vy1 + (vy1 - vy0) * 0.16))
    return tuple(int(v) for v in med), anchor

def canvas():
    return Image.new("RGBA", (CW * SS, CH * SS), (0, 0, 0, 0))

def fin(im):
    return im.resize((CW, CH), Image.LANCZOS)

def teeth_band(dr, cx, cy, w, h, teeth, interior, dividers, jagged=False, lift=0.0):
    x0, x1 = cx - w / 2, cx + w / 2
    y0, y1 = cy - h / 2, cy + h / 2
    if jagged:
        pts = [(x0, y0), (x1, y0)]
        n = max(6, int(w // 26))
        for i in range(1, n):
            x = x0 + w * i / n
            pts.append((x, y1 - (h * 0.55 if i % 2 else 0)))
        pts.append((x1, y1))
        dr.polygon([(p[0] * SS, p[1] * SS) for p in pts], fill=teeth)
    else:
        dr.rounded_rectangle([x0 * SS, (y0 - lift * h) * SS, x1 * SS, y1 * SS], radius=h * 0.28 * SS, fill=teeth)
    for i in range(1, dividers + 1):
        x = x0 + w * i / (dividers + 1)
        dr.line([x * SS, (y0 + h * 0.14) * SS, x * SS, (y1 - h * 0.14) * SS], fill=interior, width=max(2, SS * 2))

def build_void(char, char_dir, special):
    void_rgb, anchor = sample_void(char_dir)
    interior = tuple(int(v * 0.30 + d) for v, d in zip(void_rgb, (14, 3, 6)))
    interior = (min(interior[0], 60), interior[1], interior[2], 255)
    teeth = (233, 226, 206, 255)
    tongue = (150, 52, 58, 255)
    dark = (8, 6, 12, 255)
    cx, cy = CW / 2, CH / 2
    out = {}
    def new():
        im = canvas(); return im, ImageDraw.Draw(im)
    # X_REST: own-void swatch, feathered edges
    im = Image.new("RGBA", (CW * SS, CH * SS), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    dr.rounded_rectangle([cx * 0.30 * SS * 2 * 0 + (cx - 150) * SS, (cy - 58) * SS, (cx + 150) * SS, (cy + 58) * SS],
                         radius=40 * SS, fill=void_rgb + (255,))
    im = im.filter(ImageFilter.GaussianBlur(6 * SS))
    out["X_REST"] = fin(im)
    # A: pressed seam
    im, dr = new(); dr.rounded_rectangle([(cx - 155) * SS, (cy - 7) * SS, (cx + 155) * SS, (cy + 7) * SS], radius=7 * SS, fill=dark); out["A"] = fin(im)
    # B: teeth grin small
    im, dr = new(); teeth_band(dr, cx, cy, 400, 52, teeth, interior, 3); out["B"] = fin(im)
    # C: teeth grin bigger
    im, dr = new(); teeth_band(dr, cx, cy, 450, 78, teeth, interior, 4); out["C"] = fin(im)
    # D: big open + tongue + top teeth
    im, dr = new()
    dr.ellipse([(cx - 175) * SS, (cy - 105) * SS, (cx + 175) * SS, (cy + 105) * SS], fill=interior)
    dr.pieslice([(cx - 130) * SS, (cy + 8) * SS, (cx + 130) * SS, (cy + 150) * SS], 0, 180, fill=tongue)
    dr.rectangle([(cx - 175) * SS, (cy - 105) * SS, (cx + 175) * SS, (cy - 62) * SS], fill=teeth)
    out["D"] = fin(im)
    # E: round open medium
    im, dr = new()
    dr.ellipse([(cx - 128) * SS, (cy - 82) * SS, (cx + 128) * SS, (cy + 82) * SS], fill=interior)
    dr.rectangle([(cx - 128) * SS, (cy - 82) * SS, (cx + 128) * SS, (cy - 48) * SS], fill=teeth)
    out["E"] = fin(im)
    # F: small purse
    im, dr = new(); dr.ellipse([(cx - 72) * SS, (cy - 56) * SS, (cx + 72) * SS, (cy + 56) * SS], fill=interior); out["F"] = fin(im)
    # G: teeth over lip
    im, dr = new(); teeth_band(dr, cx, cy - 16, 380, 62, teeth, interior, 3)
    dr.pieslice([(cx - 150) * SS, (cy - 6) * SS, (cx + 150) * SS, (cy + 66) * SS], 0, 180, fill=interior); out["G"] = fin(im)
    # H: open + tongue up
    im, dr = new()
    dr.ellipse([(cx - 145) * SS, (cy - 74) * SS, (cx + 145) * SS, (cy + 74) * SS], fill=interior)
    dr.rounded_rectangle([(cx - 52) * SS, (cy - 30) * SS, (cx + 52) * SS, (cy + 74) * SS], radius=40 * SS, fill=tongue)
    out["H"] = fin(im)
    # O_ROUND
    im, dr = new(); dr.ellipse([(cx - 108) * SS, (cy - 96) * SS, (cx + 108) * SS, (cy + 96) * SS], fill=interior); out["O_ROUND"] = fin(im)
    # WIDE: biggest teeth grin, corners lifted
    im, dr = new(); teeth_band(dr, cx, cy, 486, 92, teeth, interior, 5, lift=0.22); out["WIDE"] = fin(im)
    # HOLD_POSE: half-open
    im, dr = new(); dr.rounded_rectangle([(cx - 160) * SS, (cy - 30) * SS, (cx + 160) * SS, (cy + 30) * SS], radius=26 * SS, fill=interior); out["HOLD_POSE"] = fin(im)
    # special
    name, fn = special
    im, dr = new(); fn(dr, cx, cy, teeth, interior, tongue, dark); out[name] = fin(im)
    res = {}
    for shape, img in out.items():
        res[shape] = save(crop_to(img, 10), char, shape)
    results[char.lower()] = res
    return void_rgb, anchor

def sp_feral(dr, cx, cy, teeth, interior, tongue, dark):
    teeth_band(dr, cx, cy, 430, 96, teeth, interior, 0, jagged=True)
def sp_jagged(dr, cx, cy, teeth, interior, tongue, dark):
    teeth_band(dr, cx, cy, 400, 110, teeth, interior, 0, jagged=True)
def sp_sing(dr, cx, cy, teeth, interior, tongue, dark):
    dr.ellipse([(cx - 120) * SS, (cy - 118) * SS, (cx + 120) * SS, (cy + 118) * SS], fill=interior)
    dr.pieslice([(cx - 92) * SS, (cy + 22) * SS, (cx + 92) * SS, (cy + 140) * SS], 0, 180, fill=tongue)
def sp_mimic(dr, cx, cy, teeth, interior, tongue, dark):
    teeth_band(dr, cx, cy, 410, 60, teeth, interior, 3, lift=0.3)
def sp_glitch(dr, cx, cy, teeth, interior, tongue, dark):
    teeth_band(dr, cx, cy, 420, 58, teeth, interior, 3)
    dr.rectangle([(cx - 210) * SS, (cy - 8) * SS, (cx + 30) * SS, (cy + 8) * SS], fill=(0, 0, 0, 0))
def sp_oracle(dr, cx, cy, teeth, interior, tongue, dark):
    dr.ellipse([(cx - 84) * SS, (cy - 70) * SS, (cx + 84) * SS, (cy + 70) * SS], fill=interior)
    dr.ellipse([(cx - 44) * SS, (cy - 34) * SS, (cx + 44) * SS, (cy + 34) * SS], fill=dark)
def sp_soft(dr, cx, cy, teeth, interior, tongue, dark):
    dr.arc([(cx - 170) * SS, (cy - 90) * SS, (cx + 170) * SS, (cy + 90) * SS], 15, 165, fill=dark, width=10 * SS)
def sp_whisper(dr, cx, cy, teeth, interior, tongue, dark):
    dr.rounded_rectangle([(cx - 92) * SS, (cy - 6) * SS, (cx + 92) * SS, (cy + 6) * SS], radius=6 * SS, fill=dark)

void_chars = [
    ("CIPHER", "cipher", ("FERAL", sp_feral)),
    ("ONYX", "onyx", ("SOFT_SMILE", sp_soft)),
    ("THEORY", "theory", ("ORACLE", sp_oracle)),
    ("ECHO", "echo", ("MIMIC", sp_mimic)),
    ("STATIC", "static", ("GLITCH", sp_glitch)),
    ("HOLLOW", "hollow", ("JAGGED", sp_jagged)),
    ("SOMBRA", "sombra", ("WHISPER", sp_whisper)),
    ("KIKO", "kiko", ("SING", sp_sing)),
]
meta = {}
for char, d, sp in void_chars:
    v, a = build_void(char, d, sp)
    meta[char] = {"void_rgb": v, "anchor": a}
    print(char, "void", v, "anchor", a, "mouths", len(results[char.lower()]))

import json
print(json.dumps({k: len(v) for k, v in results.items()}, indent=1))
with open(os.path.join(OUT, "_build_meta.json"), "w") as f:
    json.dump({"counts": {k: len(v) for k, v in results.items()},
               "void_meta": {k: {"void_rgb": v["void_rgb"], "anchor": v["anchor"]} for k, v in meta.items()}}, f, indent=1, default=str)
