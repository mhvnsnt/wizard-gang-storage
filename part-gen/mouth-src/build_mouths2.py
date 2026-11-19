#!/usr/bin/env python3
"""WG mouth sets v2 — fixes from own-eyes sheet review:
- Ashes grill isolated to the grin column-run (side braid ornaments removed);
  open mouths built as ellipse interiors in his cavity color with teeth
  strips clipped inside, tongue clipped inside the opening.
- Void chars: teeth chords + tongues clipped to the mouth ellipse;
  FERAL/JAGGED rebuilt as band + hanging fangs.
"""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

SRC = os.path.expanduser("~/workspace/_wg-mouth-src/rig")
OUT = os.path.expanduser("~/workspace/your_files/wizard-gang-mouth-sets")
SS = 3

def bbox_of(im):
    a = np.array(im)[:, :, 3]
    ys, xs = np.where(a > 10)
    return xs.min(), ys.min(), xs.max() + 1, ys.max() + 1

def crop_to(im, pad=4):
    x0, y0, x1, y1 = bbox_of(im)
    return im.crop((max(0, x0 - pad), max(0, y0 - pad), min(im.width, x1 + pad), min(im.height, y1 + pad)))

def save(im, char, shape):
    d = os.path.join(OUT, char.lower())
    os.makedirs(d, exist_ok=True)
    im.save(os.path.join(d, f"WG_{char}_MOUTH_{shape}.png"))

results = {}

# ---------------- ASHES ----------------
m = Image.open(f"{SRC}/ashes/rig_layers/09_mouth.png").convert("RGBA")
# grin run = x 148..227 (measured); recompute y within that run
sub = np.array(m)[:, 148:228]
ys = np.where(sub[:, :, 3] > 10)[0]
grill = m.crop((146, ys.min() - 2, 230, ys.max() + 3))
grill = grill.resize((grill.width * 4, grill.height * 4), Image.LANCZOS)
W, H = grill.size
cav = np.array(Image.open(f"{SRC}/ashes/rig_layers/9_mouth_cavity.png").convert("RGBA"))
cm = cav[:, :, 3] > 10
lum = cav[cm][:, :3].astype(int).sum(axis=1)
darkq = cav[cm][lum <= np.percentile(lum, 25)][:, :3]
CAVC = tuple(int(v) for v in np.median(darkq, axis=0))
CAVC = (max(10, CAVC[0] // 2), max(4, CAVC[1] // 2), max(4, CAVC[2] // 2), 255)
print("ashes grill", grill.size, "cavity color", CAVC)

def rz(im, fx, fy):
    return im.resize((max(2, int(im.width * fx)), max(2, int(im.height * fy))), Image.LANCZOS)

def ashes_open(oh_mult, tongue=False):
    ow, oh = int(W * 0.94), int(H * oh_mult)
    out = Image.new("RGBA", (ow, oh), (0, 0, 0, 0))
    dr = ImageDraw.Draw(out)
    dr.ellipse([2, 2, ow - 3, oh - 3], fill=(9, 5, 4, 255))
    mask = Image.new("L", (ow, oh), 0)
    ImageDraw.Draw(mask).ellipse([2, 2, ow - 3, oh - 3], fill=255)
    top = grill.crop((0, 0, W, int(H * 0.5))).resize((int(ow * 0.94), int(oh * 0.30)), Image.LANCZOS)
    bot = grill.crop((0, int(H * 0.55), W, H)).resize((int(ow * 0.94), int(oh * 0.26)), Image.LANCZOS)
    layer = Image.new("RGBA", (ow, oh), (0, 0, 0, 0))
    layer.alpha_composite(top, ((ow - top.width) // 2, int(oh * 0.03)))
    layer.alpha_composite(bot, ((ow - bot.width) // 2, oh - bot.height - int(oh * 0.03)))
    if tongue:
        td = ImageDraw.Draw(layer)
        tw, th = ow * 0.46, oh * 0.34
        td.ellipse([(ow - tw) / 2, oh - th * 1.15, (ow + tw) / 2, oh + th * 0.35], fill=(156, 56, 60, 255))
        layer.alpha_composite(bot, ((ow - bot.width) // 2, oh - bot.height - int(oh * 0.03)))
    out.alpha_composite(Image.composite(layer, Image.new("RGBA", (ow, oh), (0, 0, 0, 0)), mask))
    return out

def bare_teeth(im):
    a = np.array(im).astype(np.float32)
    r, g, b = a[:, :, 0], a[:, :, 1], a[:, :, 2]
    gold = (r > 120) & (g > 70) & (b < r * 0.62) & (a[:, :, 3] > 10)
    lum = (0.35 * r + 0.45 * g + 0.2 * b) / 255.0
    ivory = np.stack([235 * (0.55 + 0.45 * lum), 228 * (0.55 + 0.45 * lum), 205 * (0.55 + 0.45 * lum)], -1)
    a[:, :, :3] = np.where(gold[:, :, None], ivory, a[:, :, :3])
    return Image.fromarray(a.astype(np.uint8), "RGBA")

save(grill, "ASHES", "X_REST")
save(rz(grill, 0.98, 0.26), "ASHES", "A")
save(rz(grill, 0.98, 0.72), "ASHES", "B")
save(rz(grill, 1.12, 0.85), "ASHES", "C")
save(ashes_open(2.15), "ASHES", "D")
save(ashes_open(1.5), "ASHES", "E")
save(rz(grill, 0.50, 0.95), "ASHES", "F")
g_top = grill.crop((0, 0, W, int(H * 0.58)))
g_bot = rz(grill.crop((0, int(H * 0.58), W, H)), 1.0, 0.38)
g_im = Image.new("RGBA", (W, g_top.height + g_bot.height), (0, 0, 0, 0))
g_im.alpha_composite(g_top, (0, 0)); g_im.alpha_composite(g_bot, (0, g_top.height))
save(g_im, "ASHES", "G")
save(ashes_open(1.65, tongue=True), "ASHES", "H")
save(ashes_open(1.8), "ASHES", "O_ROUND")
save(rz(grill, 1.30, 1.06), "ASHES", "WIDE")
hp_top = grill.crop((0, 0, W, H // 2)); hp_bot = grill.crop((0, H // 2, W, H))
hp = Image.new("RGBA", (W, H + 10), (0, 0, 0, 0))
hp.alpha_composite(hp_top, (0, 0)); hp.alpha_composite(hp_bot, (0, H // 2 + 10))
save(hp, "ASHES", "HOLD_POSE")
sm = grill.transform((int(W + H * 0.12), H), Image.AFFINE, (1, -0.10, H * 0.10, 0, 1, 0), Image.BICUBIC)
save(sm, "ASHES", "SMUG")
save(bare_teeth(grill), "ASHES", "BARE_TEETH")
results["ashes"] = 14

# ---------------- VOID-FACE ----------------
CW, CH = 512, 360

def sample_void(char_dir):
    im = Image.open(f"{SRC}/{char_dir}/rig_layers/01_face_base.png").convert("RGBA")
    arr = np.array(im)
    x0, y0, x1, y1 = bbox_of(im)
    fy1 = int(y0 + (y1 - y0) * 0.55)
    fx0 = int(x0 + (x1 - x0) * 0.22); fx1 = int(x0 + (x1 - x0) * 0.78)
    region = arr[y0:fy1, fx0:fx1]
    ys, xs = np.where(region[:, :, 3] > 200)
    px = region[ys, xs]
    lum = px[:, :3].astype(int).sum(axis=1)
    dark = px[lum < 170]; dys, dxs = ys[lum < 170], xs[lum < 170]
    if len(dark) == 0:
        return (8, 6, 18), (int((x0 + x1) / 2), int(y0 + (y1 - y0) * 0.4))
    dl = dark[:, :3].astype(int).sum(axis=1)
    keep = dl <= np.percentile(dl, 25)
    dark, dys, dxs = dark[keep], dys[keep], dxs[keep]
    med = np.median(dark[:, :3], axis=0).astype(int)
    anchor = (int(fx0 + (dxs.min() + dxs.max()) / 2), int(y0 + dys.max() + (dys.max() - dys.min()) * 0.16))
    return tuple(int(v) for v in med), anchor

def S(v):
    return v * SS

def teeth_band(dr, cx, cy, w, h, teeth, interior, dividers):
    dr.rounded_rectangle([S(cx - w / 2), S(cy - h / 2), S(cx + w / 2), S(cy + h / 2)], radius=S(h * 0.28), fill=teeth)
    for i in range(1, dividers + 1):
        x = cx - w / 2 + w * i / (dividers + 1)
        dr.line([S(x), S(cy - h * 0.36), S(x), S(cy + h * 0.36)], fill=interior, width=max(2, S(2)))

def fangs(dr, cx, cy, w, h, teeth, interior, n=7, fang=0.62):
    """Teeth band with triangular fangs hanging from its bottom edge."""
    teeth_band(dr, cx, cy, w, h, teeth, interior, 0)
    yb = cy + h / 2
    for i in range(n):
        x0 = cx - w / 2 + w * i / n; x1 = cx - w / 2 + w * (i + 1) / n
        dr.polygon([(S(x0), S(yb - 2)), (S(x1), S(yb - 2)), (S((x0 + x1) / 2), S(yb + h * fang))], fill=teeth)

def clipped_open(w, h, cx, cy, interior, teeth=None, tongue=None, teeth_h=0.22):
    """Open mouth: interior ellipse; teeth chord + tongue clipped inside."""
    im = Image.new("RGBA", (CW * SS, CH * SS), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    box = [S(cx - w / 2), S(cy - h / 2), S(cx + w / 2), S(cy + h / 2)]
    dr.ellipse(box, fill=interior)
    mask = Image.new("L", (CW * SS, CH * SS), 0)
    ImageDraw.Draw(mask).ellipse(box, fill=255)
    layer = Image.new("RGBA", (CW * SS, CH * SS), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    if teeth:
        ld.rectangle([S(cx - w / 2), S(cy - h / 2), S(cx + w / 2), S(cy - h / 2 + h * teeth_h)], fill=teeth)
    if tongue:
        tw, th = w * 0.52, h * 0.52
        ld.ellipse([S(cx - tw / 2), S(cy + h / 2 - th * 0.72), S(cx + tw / 2), S(cy + h / 2 + th * 0.30)], fill=tongue)
    im.alpha_composite(Image.composite(layer, Image.new("RGBA", (CW * SS, CH * SS), (0, 0, 0, 0)), mask))
    return im

def build_void(char, char_dir, special):
    void_rgb, anchor = sample_void(char_dir)
    interior = (min(int(void_rgb[0] * 0.30) + 14, 60), int(void_rgb[1] * 0.30) + 3, int(void_rgb[2] * 0.30) + 6, 255)
    teeth = (233, 226, 206, 255); tongue = (150, 52, 58, 255); dark = (8, 6, 12, 255)
    cx, cy = CW / 2, CH / 2
    out = {}
    def blank():
        im = Image.new("RGBA", (CW * SS, CH * SS), (0, 0, 0, 0))
        return im, ImageDraw.Draw(im)
    im = Image.new("RGBA", (CW * SS, CH * SS), (0, 0, 0, 0))
    ImageDraw.Draw(im).rounded_rectangle([S(cx - 150), S(cy - 58), S(cx + 150), S(cy + 58)], radius=S(40), fill=void_rgb + (255,))
    out["X_REST"] = im.filter(ImageFilter.GaussianBlur(S(6))).resize((CW, CH), Image.LANCZOS)
    im, dr = blank(); dr.rounded_rectangle([S(cx - 155), S(cy - 7), S(cx + 155), S(cy + 7)], radius=S(7), fill=dark); out["A"] = im
    im, dr = blank(); teeth_band(dr, cx, cy, 400, 52, teeth, interior, 3); out["B"] = im
    im, dr = blank(); teeth_band(dr, cx, cy, 450, 78, teeth, interior, 4); out["C"] = im
    out["D"] = clipped_open(350, 210, cx, cy, interior, teeth=teeth, tongue=tongue)
    out["E"] = clipped_open(256, 164, cx, cy, interior, teeth=teeth)
    im, dr = blank(); dr.ellipse([S(cx - 72), S(cy - 56), S(cx + 72), S(cy + 56)], fill=interior); out["F"] = im
    im, dr = blank(); teeth_band(dr, cx, cy - 18, 380, 62, teeth, interior, 3)
    dr.pieslice([S(cx - 150), S(cy - 4), S(cx + 150), S(cy + 92)], 0, 180, fill=interior); out["G"] = im
    out["H"] = clipped_open(290, 150, cx, cy, interior, tongue=tongue)
    im, dr = blank(); dr.ellipse([S(cx - 108), S(cy - 96), S(cx + 108), S(cy + 96)], fill=interior); out["O_ROUND"] = im
    im, dr = blank(); teeth_band(dr, cx, cy, 486, 92, teeth, interior, 5); out["WIDE"] = im
    im, dr = blank(); dr.rounded_rectangle([S(cx - 160), S(cy - 30), S(cx + 160), S(cy + 30)], radius=S(26), fill=interior); out["HOLD_POSE"] = im
    name, fn = special
    im, dr = blank(); fn(dr, cx, cy, teeth, interior, tongue, dark); out[name] = im
    for shape, img in out.items():
        if shape != "X_REST":
            img = img.resize((CW, CH), Image.LANCZOS)
        save(crop_to(img, 10), char, shape)
    results[char.lower()] = len(out)
    print(char, "void", void_rgb, "anchor", anchor, "mouths", len(out))
    return void_rgb, anchor

def sp_feral(dr, cx, cy, teeth, interior, tongue, dark): fangs(dr, cx, cy, 430, 84, teeth, interior, n=8)
def sp_jagged(dr, cx, cy, teeth, interior, tongue, dark): fangs(dr, cx, cy, 400, 92, teeth, interior, n=6, fang=0.8)
def sp_sing(dr, cx, cy, teeth, interior, tongue, dark):
    pass  # handled below via clipped_open swap
def sp_mimic(dr, cx, cy, teeth, interior, tongue, dark):
    pts = [(S(cx - 205), S(cy - 38)), (S(cx + 205), S(cy - 52)), (S(cx + 205), S(cy + 22)), (S(cx - 205), S(cy + 34))]
    dr.polygon(pts, fill=teeth)
    for i in range(1, 4):
        x = cx - 205 + 410 * i / 4
        dr.line([S(x), S(cy - 34), S(x), S(cy + 24)], fill=interior, width=max(2, S(2)))
def sp_glitch(dr, cx, cy, teeth, interior, tongue, dark):
    teeth_band(dr, cx, cy, 420, 58, teeth, interior, 3)
    dr.rectangle([S(cx - 210), S(cy - 7), S(cx + 26), S(cy + 7)], fill=(0, 0, 0, 0))
def sp_oracle(dr, cx, cy, teeth, interior, tongue, dark):
    dr.ellipse([S(cx - 84), S(cy - 70), S(cx + 84), S(cy + 70)], fill=interior)
    dr.ellipse([S(cx - 44), S(cy - 34), S(cx + 44), S(cy + 34)], fill=dark)
def sp_soft(dr, cx, cy, teeth, interior, tongue, dark):
    dr.arc([S(cx - 170), S(cy - 90), S(cx + 170), S(cy + 90)], 15, 165, fill=dark, width=S(10))
def sp_whisper(dr, cx, cy, teeth, interior, tongue, dark):
    dr.rounded_rectangle([S(cx - 92), S(cy - 6), S(cx + 92), S(cy + 6)], radius=S(6), fill=dark)

meta = {}
for char, d, sp in [("CIPHER", "cipher", ("FERAL", sp_feral)), ("ONYX", "onyx", ("SOFT_SMILE", sp_soft)),
                    ("THEORY", "theory", ("ORACLE", sp_oracle)), ("ECHO", "echo", ("MIMIC", sp_mimic)),
                    ("STATIC", "static", ("GLITCH", sp_glitch)), ("HOLLOW", "hollow", ("JAGGED", sp_jagged)),
                    ("SOMBRA", "sombra", ("WHISPER", sp_whisper))]:
    v, a = build_void(char, d, sp); meta[char] = (v, a)
# KIKO: SING needs clipped_open — build manually on the same standard
v, a = sample_void("kiko")
interior = (min(int(v[0] * 0.30) + 14, 60), int(v[1] * 0.30) + 3, int(v[2] * 0.30) + 6, 255)
# reuse build_void with a dummy special then overwrite SING properly
build_void("KIKO", "kiko", ("SING", sp_whisper))
sing = clipped_open(240, 236, CW / 2, CH / 2, interior, tongue=(150, 52, 58, 255))
save(crop_to(sing.resize((CW, CH), Image.LANCZOS), 10), "KIKO", "SING")
meta["KIKO"] = (v, a)

import json
prev = json.load(open(os.path.join(OUT, "_build_meta.json"))) if os.path.exists(os.path.join(OUT, "_build_meta.json")) else {}
prev["counts"] = results
prev.setdefault("void_meta", {}).update({k: {"void_rgb": vv[0], "anchor": vv[1]} for k, vv in meta.items()})
json.dump(prev, open(os.path.join(OUT, "_build_meta.json"), "w"), indent=1, default=str)
print("done", results)
