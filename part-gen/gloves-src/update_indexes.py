"""Append pack-system rows + notes to per-character and battle INDEX.md files."""
import os, json

LIB = os.path.expanduser('~/workspace/your_files/wizard-gang-part-libraries')
V = {r['file']: r for r in json.load(open(os.path.expanduser('~/workspace/_wg-gloves-src/verify.json')))}
CHARS = [('ashes','ASHES'), ('cipher','CIPHER'), ('echo','ECHO'), ('hollow','HOLLOW'),
         ('kiko','KIKO'), ('onyx','ONYX'), ('sombra','SOMBRA'), ('static','STATIC'),
         ('theory','THEORY')]
POSES = ['REST','OPEN','WAVE','FIST','POINT','GRAB','THUMBS_UP','PEACE','FINGER_GUN','PINCH']
GLOVE_SRC = 'WG glove pack — parametric construction (glove_gen.py); style ref: owner pro holdings (Pim/Charlie XFL hands) + owner-approved Ashes 10-pose set'
ROBE_SRC = 'WG robe pack — parametric construction (robe_gen.py); generic wizard-robe engineering in canon palette/motif'
SHOE_SRC = 'WG shoe pack — parametric generic cartoon shoe (robe_gen.py); PACK-SOURCED, not character art'

def row(cat, folder, fname, kind, src):
    r = V[f'{folder}/{cat}/{fname}']
    d = f"{r['size'][0]}x{r['size'][1]}"
    return f"| {cat} | {fname} | {kind} | {src} | {d} | PASS fill={r['fill']:.2f} |"

for folder, P in CHARS:
    rows = []
    for pose in POSES:
        for side in ('R', 'L'):
            rows.append(row('hands-gloves', folder, f'WG_{P}_FRONT_GLOVE_{pose}_{side}.png',
                            'pack-built (parametric)', GLOVE_SRC))
    for part in ('ROBE_FRONT', 'ROBE_BACK', 'SLEEVE_R', 'SLEEVE_L'):
        rows.append(row('robe', folder, f'WG_{P}_FRONT_{part}.png',
                        'pack-built (parametric)', ROBE_SRC))
    for part in ('SHOE_R', 'SHOE_L', 'SHOE_PAIR'):
        rows.append(row('feet', folder, f'WG_{P}_FRONT_{part}.png',
                        'pack-built (parametric, generic)', SHOE_SRC))
    if folder == 'theory':
        rows.append('| eyes | WG_THEORY_FRONT_EYE_L_SHUT.png | mirrored (own art) | mirror of WG_THEORY_FRONT_EYE_R_SHUT.png — her own pixels; fills gap register #12 | 47x26 | PASS (dims identical to shipped R_SHUT) |')
    if folder == 'onyx':
        rows.append('| hair-accessories | WG_ONYX_FRONT_BELL_L.png | mirrored (own art) | mirror of WG_ONYX_FRONT_BELL_R.png — her own pixels; fills gap register #8 | 33x43 | PASS fill=0.32 |')
        rows.append('| hair-accessories | WG_ONYX_FRONT_BELL_L_FRAGMENTS.png | extracted (fragments, provenance) | original extraction renamed 2026-10-29 — left-bell pixels split across layers; kept for provenance, superseded by the mirrored BELL_L | 389x960 | FRAGMENTS (sparse by nature) |')
        rows.append('| hair-accessories | WG_ONYX_FRONT_STAFF_SHAFT.png | pack-built (generic prop) | generic wood shaft, pack-style prop engineering — no shaft pixels exist in source; fills gap register #8 | 44x560 | PASS fill=0.75 |')
    idx = os.path.join(LIB, folder, 'INDEX.md')
    txt = open(idx).read()
    sep = '\n---\n\n## Owner-law notes'
    assert sep in txt, folder
    txt = txt.replace(sep, '\n' + '\n'.join(rows) + sep, 1)
    extra = ''
    if folder in ('hollow', 'sombra'):
        extra = ('\n**ARMS GAP — PACK RESOLUTION (2026-10-29):** this character has no separable arm/hand '
                 'pixels in the source (gap register #4). The arm is now assembled from the robe pack: '
                 'SLEEVE_L/R (robe/) + any glove pose (hands-gloves/) = a complete robe-sleeved arm with a '
                 'cuffed glove. No arm was drawn by slicing the body illustration; the sleeve IS the arm '
                 'covering in robe design.')
    if folder == 'kiko':
        extra = ('\n**KIKO NOTE:** her robe/ folder holds her open COAT (pale, fur-scalloped opening, dark '
                 'inner panel) built on the same robe-pack engineering — she wears a coat, not a closed robe.')
    note = f"""
---

## Pack systems (added 2026-10-29 — owner order: pull packs in to fill the gaps)
**GLOVES — hands-gloves/ (20 files):** one shared old-school white-glove system for the whole cast:
10 poses (REST, OPEN, WAVE, FIST, POINT, GRAB, THUMBS_UP, PEACE, FINGER_GUN, PINCH) x L/R, thumb
side in the filename, wrist cut at a clean cuff line so each glove plugs into the robe sleeves.
Original parametric construction (no Disney art copied — the 1928 Steamboat design wears no
gloves; white gloves are the generic rubber-hose convention), built from capsule/ellipse geometry
styled on the owner's pro holdings (Smiling Friends Pim/Charlie XFL hand shapes) and the owner's
approved Ashes 10-pose hand set. Sources + licenses: top-level INDEX, "Pack systems" section.
These gloves sit ALONGSIDE the extracted own-art hands in hands/ — nothing was overwritten.
**ROBE — robe/ (4 files):** ROBE_FRONT, ROBE_BACK, SLEEVE_L, SLEEVE_R from the generic wizard-robe
pack engineering (bell sleeve, V collar, waist sash, A-line drape), customized per character in
canon palette + motif read from the cast's own art.
**FEET — feet/ (3 files):** SHOE_L, SHOE_R, SHOE_PAIR — generic pack cartoon shoes in a darkened
canon shade, for under robe hems. PACK-SOURCED generic art, never the character's own design.
Contact sheets in each pack folder; every sheet viewed by the builder; every file verified
(RGBA + real alpha).{extra}
"""
    open(idx, 'w').write(txt + note)
    print('updated', folder)

for folder, P in CHARS:
    b = f'{folder}-battle'
    idx = os.path.join(LIB, b, 'INDEX.md')
    if not os.path.exists(idx):
        print('no battle index', b); continue
    note = f"""
---

## Pack systems — SHARED WITH STANDARD (2026-10-29)
The battle variant uses the standard folder's pack systems — battle hands/robes do not differ,
so no duplicate files were made: gloves = `{folder}/hands-gloves/` (10 poses x L/R white-glove
pack), robe + sleeves = `{folder}/robe/`, shoes = `{folder}/feet/`. See the standard INDEX and
the top-level INDEX "Pack systems" section for sources, licenses and verification.
"""
    open(idx, 'a').write(note)
    print('battle note', b)
print('done')
