"""Assemble the WG glove/robe/feet pack systems into the part libraries.
Run AFTER visual QA of glove_gen + robe_gen test renders."""
import os, sys, json, math
sys.path.insert(0, os.path.expanduser('~/workspace/_wg-gloves-src'))
from PIL import Image, ImageDraw
import numpy as np
import glove_gen, robe_gen

LIB = os.path.expanduser('~/workspace/your_files/wizard-gang-part-libraries')
CHARS = [('ashes','ASHES'), ('cipher','CIPHER'), ('echo','ECHO'), ('hollow','HOLLOW'),
         ('kiko','KIKO'), ('onyx','ONYX'), ('sombra','SOMBRA'), ('static','STATIC'),
         ('theory','THEORY')]
INK = (18,18,20,255)
made = []

def save(im, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    im.save(path)
    made.append(path)

def sheet(items, path, cols, cell_w, cell_h):
    rows = math.ceil(len(items)/cols); lab = 20
    sh = Image.new('RGB', (cols*cell_w, rows*(cell_h+lab)), (40,40,46))
    d0 = ImageDraw.Draw(sh)
    for y in range(0, rows*(cell_h+lab), 20):
        for x in range(0, cols*cell_w, 20):
            if (x//20 + y//20) % 2 == 0:
                d0.rectangle([x, y, x+19, y+19], fill=(52,52,60))
    dr = ImageDraw.Draw(sh)
    for i, (im, label) in enumerate(items):
        t = im.copy(); t.thumbnail((cell_w-14, cell_h-14))
        x = (i%cols)*cell_w + (cell_w-t.width)//2
        y = (i//cols)*(cell_h+lab) + (cell_h-t.height)//2
        sh.paste(t, (x, y), t)
        dr.text(((i%cols)*cell_w+7, (i//cols)*(cell_h+lab)+cell_h+3), label, fill=(255,255,120))
    sh.save(path)
    made.append(path)

def main():
    for folder, P in CHARS:
        pal = robe_gen.PALETTES[folder]
        # ---- gloves ----
        gdir = os.path.join(LIB, folder, 'hands-gloves')
        items = []
        for pose in glove_gen.POSES:
            r = glove_gen.build_hand(pose)
            l = r.transpose(Image.FLIP_LEFT_RIGHT)
            save(r, os.path.join(gdir, f'WG_{P}_FRONT_GLOVE_{pose}_R.png'))
            save(l, os.path.join(gdir, f'WG_{P}_FRONT_GLOVE_{pose}_L.png'))
            items.append((r, f'{pose}_R')); items.append((l, f'{pose}_L'))
        sheet(items, os.path.join(gdir, '_CONTACT_SHEET.png'), 5, 210, 210)
        # ---- robe ----
        rdir = os.path.join(LIB, folder, 'robe')
        front = robe_gen.robe_image(pal)
        back = robe_gen.robe_image(pal, back=True)
        sl_r = robe_gen.sleeve_image(pal, +1).rotate(5, resample=Image.BICUBIC, expand=True)
        sl_l = robe_gen.sleeve_image(pal, -1).rotate(-5, resample=Image.BICUBIC, expand=True)
        save(front, os.path.join(rdir, f'WG_{P}_FRONT_ROBE_FRONT.png'))
        save(back, os.path.join(rdir, f'WG_{P}_FRONT_ROBE_BACK.png'))
        save(sl_r, os.path.join(rdir, f'WG_{P}_FRONT_SLEEVE_R.png'))
        save(sl_l, os.path.join(rdir, f'WG_{P}_FRONT_SLEEVE_L.png'))
        sheet([(front,'ROBE_FRONT'), (back,'ROBE_BACK'), (sl_r,'SLEEVE_R'), (sl_l,'SLEEVE_L')],
              os.path.join(rdir, '_CONTACT_SHEET.png'), 2, 300, 430)
        # ---- feet / shoes ----
        fdir = os.path.join(LIB, folder, 'feet')
        sr = robe_gen.shoe_image(pal)
        sl = sr.transpose(Image.FLIP_LEFT_RIGHT)
        pair = Image.new('RGBA', (sr.width*2+24, sr.height), (0,0,0,0))
        pair.alpha_composite(sl, (0,0)); pair.alpha_composite(sr, (sr.width+24, 0))
        save(sr, os.path.join(fdir, f'WG_{P}_FRONT_SHOE_R.png'))
        save(sl, os.path.join(fdir, f'WG_{P}_FRONT_SHOE_L.png'))
        save(pair, os.path.join(fdir, f'WG_{P}_FRONT_SHOE_PAIR.png'))
        sheet([(sl,'SHOE_L'), (sr,'SHOE_R'), (pair,'SHOE_PAIR')],
              os.path.join(fdir, '_CONTACT_SHEET.png'), 3, 300, 200)
        print('done', folder)
    # ---- stage 3 fills ----
    # Theory EYE_L_SHUT = mirror of her own EYE_R_SHUT
    tdir = os.path.join(LIB, 'theory', 'eyes')
    rshut = Image.open(os.path.join(tdir, 'WG_THEORY_FRONT_EYE_R_SHUT.png')).convert('RGBA')
    save(rshut.transpose(Image.FLIP_LEFT_RIGHT), os.path.join(tdir, 'WG_THEORY_FRONT_EYE_L_SHUT.png'))
    eye_items = []
    for f in sorted(os.listdir(tdir)):
        if f.endswith('.png') and f != '_CONTACT_SHEET.png':
            eye_items.append((Image.open(os.path.join(tdir, f)).convert('RGBA'), f.replace('WG_THEORY_FRONT_','').replace('.png','')))
    sheet(eye_items, os.path.join(tdir, '_CONTACT_SHEET.png'), 5, 190, 120)
    # Onyx BELL_L: preserve fragments file under honest name, ship mirror of her own BELL_R
    odir = os.path.join(LIB, 'onyx', 'hair-accessories')
    os.rename(os.path.join(odir, 'WG_ONYX_FRONT_BELL_L.png'),
              os.path.join(odir, 'WG_ONYX_FRONT_BELL_L_FRAGMENTS.png'))
    made.append(os.path.join(odir, 'WG_ONYX_FRONT_BELL_L_FRAGMENTS.png'))
    bell_r = Image.open(os.path.join(odir, 'WG_ONYX_FRONT_BELL_R.png')).convert('RGBA')
    save(bell_r.transpose(Image.FLIP_LEFT_RIGHT), os.path.join(odir, 'WG_ONYX_FRONT_BELL_L.png'))
    # Onyx STAFF_SHAFT: generic wood shaft (pack-style prop engineering, logged as such)
    S = 4
    shaft = Image.new('RGBA', (44*S, 560*S), (0,0,0,0))
    d = ImageDraw.Draw(shaft)
    d.rounded_rectangle([6*S, 4*S, 38*S, 556*S], radius=16*S, fill=(107,74,43,255), outline=INK, width=3*S)
    d.line([16*S, 14*S, 16*S, 546*S], fill=(150,110,66,255), width=3*S)
    save(shaft.resize((44, 560), Image.LANCZOS), os.path.join(odir, 'WG_ONYX_FRONT_STAFF_SHAFT.png'))
    acc_items = []
    for f in sorted(os.listdir(odir)):
        if f.endswith('.png') and f != '_CONTACT_SHEET.png':
            acc_items.append((Image.open(os.path.join(odir, f)).convert('RGBA'), f.replace('WG_ONYX_FRONT_','').replace('.png','')))
    sheet(acc_items, os.path.join(odir, '_CONTACT_SHEET.png'), 3, 240, 300)
    print('stage3 done')
    # ---- verification ----
    results = []
    for p in made:
        if '_CONTACT_SHEET' in p:
            continue
        im = Image.open(p).convert('RGBA')
        a = np.array(im)[:, :, 3]
        fill = float((a > 10).mean())
        ok = im.width >= 30 and im.height >= 30 and fill > 0.03 and fill < 0.995 and a.min() == 0
        results.append(dict(file=os.path.relpath(p, LIB), size=list(im.size),
                            fill=round(fill, 2), verify='PASS' if ok else 'FAIL'))
    fails = [r for r in results if r['verify'] == 'FAIL']
    json.dump(results, open(os.path.expanduser('~/workspace/_wg-gloves-src/verify.json'), 'w'), indent=1)
    print(f'verified {len(results)} files, FAILs: {len(fails)}')
    for f in fails: print('FAIL', f)

if __name__ == '__main__':
    main()
