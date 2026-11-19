#!/usr/bin/env python3
"""Contact sheets + verification for WG mouth sets."""
import os, json
import numpy as np
from PIL import Image, ImageDraw

OUT = os.path.expanduser("~/workspace/your_files/wizard-gang-mouth-sets")
ORDER = ["X_REST", "A", "B", "C", "D", "E", "F", "G", "H", "O_ROUND", "WIDE",
         "HOLD_POSE", "SMUG", "BARE_TEETH", "FERAL", "JAGGED", "SING", "MIMIC",
         "GLITCH", "ORACLE", "SOFT_SMILE", "WHISPER"]
CELL_W, CELL_H, LAB = 340, 240, 30
COLS = 5

def shape_of(fn):
    return fn.replace("WG_", "").split("_MOUTH_")[1][:-4]

report = {}
for char in sorted(os.listdir(OUT)):
    d = os.path.join(OUT, char)
    if not os.path.isdir(d):
        continue
    files = [f for f in os.listdir(d) if f.startswith("WG_") and f.endswith(".png")]
    files.sort(key=lambda f: ORDER.index(shape_of(f)) if shape_of(f) in ORDER else 99)
    rows = (len(files) + COLS - 1) // COLS
    sheet = Image.new("RGB", (COLS * CELL_W, rows * (CELL_H + LAB) + 44), (24, 24, 30))
    dr = ImageDraw.Draw(sheet)
    dr.text((14, 12), f"{char.upper()} — MOUTH SET ({len(files)} mouths)", fill=(240, 240, 240))
    entries = []
    for i, fn in enumerate(files):
        p = os.path.join(d, fn)
        im = Image.open(p)
        arr = np.array(im)
        has_alpha = im.mode in ("RGBA", "LA") and arr.shape[2] == 4
        a = arr[:, :, 3]
        ys, xs = np.where(a > 10)
        fill = float(((a > 10).sum()) / a.size) if len(xs) else 0.0
        entries.append({"file": fn, "shape": shape_of(fn), "size": list(im.size),
                        "mode": im.mode, "has_alpha": bool(has_alpha),
                        "opaque_fill_pct": round(fill * 100, 1),
                        "bbox": [int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())] if len(xs) else None})
        # cell
        cx, cy = (i % COLS) * CELL_W, 44 + (i // COLS) * (CELL_H + LAB)
        for yy in range(0, CELL_H, 24):
            for xx in range(0, CELL_W, 24):
                c = (38, 38, 46) if ((xx // 24) + (yy // 24)) % 2 == 0 else (30, 30, 38)
                dr.rectangle([cx + xx, cy + yy, cx + xx + 23, cy + yy + 23], fill=c)
        thumb = im.copy()
        thumb.thumbnail((CELL_W - 20, CELL_H - 16), Image.LANCZOS)
        sheet.paste(thumb, (cx + (CELL_W - thumb.width) // 2, cy + (CELL_H - thumb.height) // 2), thumb)
        dr.text((cx + 10, cy + CELL_H + 7), shape_of(fn), fill=(235, 235, 235))
    sheet.save(os.path.join(d, "_CONTACT_SHEET.png"))
    report[char] = entries
    print(char, len(entries), "mouths; sizes:", sorted({tuple(e["size"]) for e in entries})[:4],
          "fill% range:", min(e["opaque_fill_pct"] for e in entries), "-", max(e["opaque_fill_pct"] for e in entries))

with open(os.path.join(OUT, "_verify.json"), "w") as f:
    json.dump(report, f, indent=1)
print("sheets + _verify.json written")
