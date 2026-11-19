"""Parametric front-view wizard robe system (PIL, supersampled).
Garment engineering = generic cartoon robe pack construction (A-line drape,
bell sleeves, V collar, center front band, waist sash, hem band) studied from
the owner's pro holdings (Grim/Foster's-style robes, Gumball/Smiling Friends
puppet bodies) + generic open robe-pack silhouettes. Identity = each Wizard
Gang character's own canon colours/motifs sampled + eyeballed from their full
figures in God-Molecule-Show-Studio wizard-rig-proof. Nothing copied from any
Disney/witch character art."""
import math, os, random
from PIL import Image, ImageDraw

SS = 4
INK = (18, 18, 20, 255)

def shade(c, f):
    return tuple(max(0, min(255, int(v*f))) for v in c) + (255,)

# base, trim, dark(=base*0.55 if None), accent
PALETTES = {
 'ashes':  dict(base=(194,44,52),  trim=(232,168,32),  dark=None, motif='flames'),
 'cipher': dict(base=(233,184,58), trim=(154,116,32),  dark=None, motif='sigils'),
 'echo':   dict(base=(240,79,180), trim=(55,200,216),  dark=None, motif='splats'),
 'hollow': dict(base=(196,102,42), trim=(122,58,20),   dark=None, motif='glyphs'),
 'kiko':   dict(base=(216,213,206),trim=(240,238,232), dark=(110,106,100), motif='fur'),
 'onyx':   dict(base=(47,168,79),  trim=(232,168,32),  dark=None, motif='none'),
 'sombra': dict(base=(25,20,48),   trim=(123,79,166),  dark=None, motif='sigils'),
 'static': dict(base=(46,75,192),  trim=(191,212,255), dark=None, motif='runes'),
 'theory': dict(base=(94,35,128),  trim=(216,160,40),  dark=None, motif='bands'),
}
for p in PALETTES.values():
    if p['dark'] is None:
        p['dark'] = tuple(int(v*0.55) for v in p['base'])

W, H = 660, 920
PROFILE = [  # (y, halfwidth) silhouette spine, center x = W/2
    (30, 58), (80, 148), (160, 168), (300, 172), (430, 156),
    (560, 172), (700, 205), (820, 232), (885, 244),
]

def smooth_profile():
    pts = []
    for i in range(len(PROFILE)-1):
        (y0, w0), (y1, w1) = PROFILE[i], PROFILE[i+1]
        steps = max(2, (y1-y0)//8)
        for s in range(steps):
            t = s/steps
            t = t*t*(3-2*t)
            pts.append((y0 + (y1-y0)*s/steps, w0 + (w1-w0)*t))
    pts.append(PROFILE[-1])
    left = [(W//2 - w, y) for (y, w) in pts]
    right = [(W//2 + w, y) for (y, w) in reversed(pts)]
    return left + right

def robe_image(pal, back=False):
    base = pal['base']; trim = pal['trim']; dark = pal['dark']
    fill = shade(base, 0.8) if back else base + (255,)
    S = SS
    cx = W//2
    poly = [(x*S, y*S) for (x, y) in smooth_profile()]
    mask = Image.new('L', (W*S, H*S), 0)
    ImageDraw.Draw(mask).polygon(poly, fill=255)
    im = Image.new('RGBA', (W*S, H*S), (0,0,0,0))
    ImageDraw.Draw(im).polygon(poly, fill=fill)
    det = Image.new('RGBA', (W*S, H*S), (0,0,0,0))
    dr = ImageDraw.Draw(det)
    if not back:
        neck_y, chest_y = 34, 148
        dr.polygon([(cx*S, neck_y*S), ((cx-60)*S, chest_y*S), ((cx+60)*S, chest_y*S)], fill=INK)
        dr.polygon([(cx*S, (neck_y+18)*S), ((cx-42)*S, chest_y*S), ((cx+42)*S, chest_y*S)], fill=shade(base, 0.45))
        for sgn in (-1, 1):
            dr.line([(cx*S, (neck_y+6)*S), ((cx + sgn*88)*S, chest_y*S)], fill=trim+(255,), width=22*S)
        if pal['motif'] == 'fur':
            dr.polygon([((cx-16)*S, chest_y*S), ((cx+16)*S, chest_y*S),
                        ((cx+74)*S, 850*S), ((cx-74)*S, 850*S)], fill=(52,50,58,255))
        else:
            bw = 17
            dr.rectangle([(cx-bw)*S, chest_y*S, (cx+bw)*S, 862*S], fill=dark+(255,))
            dr.line([(cx-bw)*S, chest_y*S, (cx-bw)*S, 862*S], fill=INK, width=2*S)
            dr.line([(cx+bw)*S, chest_y*S, (cx+bw)*S, 862*S], fill=INK, width=2*S)
            motif_marks(dr, pal, cx, chest_y+16, 850, S)
    if pal['motif'] != 'fur':
        dr.rectangle([(cx-170)*S, 424*S, (cx+170)*S, 458*S], fill=dark+(255,))
        dr.line([(cx-170)*S, 424*S, (cx+170)*S, 424*S], fill=INK, width=2*S)
        dr.line([(cx-170)*S, 458*S, (cx+170)*S, 458*S], fill=INK, width=2*S)
    dr.rectangle([(cx-260)*S, 846*S, (cx+260)*S, 886*S], fill=trim+(255,))
    dr.line([(cx-260)*S, 846*S, (cx+260)*S, 846*S], fill=INK, width=2*S)
    if not back and pal['motif'] == 'flames':
        flames(dr, cx, S)
    if not back and pal['motif'] == 'splats':
        splats(dr, S)
    if not back and pal['motif'] == 'fur':
        fur_trim(dr, cx, S)
    im.alpha_composite(Image.composite(det, Image.new('RGBA', (W*S, H*S), (0,0,0,0)), mask))
    ImageDraw.Draw(im).line(poly + [poly[0]], fill=INK, width=7*S, joint='curve')
    return im.resize((W, H), Image.LANCZOS)

def motif_marks(dr, pal, cx, y0, y1, S):
    """small generic geometric marks down the front band"""
    m = pal['motif']
    col = pal['trim'] + (255,)
    y = y0 + 14
    i = 0
    while y < y1 - 10:
        if m in ('sigils', 'glyphs'):
            k = i % 3
            if k == 0:
                dr.ellipse([(cx-7)*S, (y-7)*S, (cx+7)*S, (y+7)*S], outline=col, width=3*S)
            elif k == 1:
                dr.line([(cx-8)*S, y*S, (cx+8)*S, y*S], fill=col, width=3*S)
                dr.line([cx*S, (y-8)*S, cx*S, (y+8)*S], fill=col, width=3*S)
            else:
                dr.polygon([(cx*S,(y-9)*S), ((cx+8)*S, y*S), (cx*S,(y+9)*S), ((cx-8)*S, y*S)], outline=col, width=3*S)
        elif m == 'runes':
            k = i % 4
            if k == 0:
                dr.line([cx*S, (y-9)*S, cx*S, (y+9)*S], fill=col, width=3*S)
                dr.line([cx*S, (y-4)*S, (cx+7)*S, (y-9)*S], fill=col, width=3*S)
            elif k == 1:
                dr.arc([(cx-8)*S, (y-9)*S, (cx+8)*S, (y+9)*S], 300, 120, fill=col, width=3*S)
            elif k == 2:
                dr.line([(cx-7)*S, (y-9)*S, (cx+7)*S, (y+9)*S], fill=col, width=3*S)
            else:
                dr.line([(cx-7)*S, y*S, (cx+7)*S, y*S], fill=col, width=3*S)
        elif m == 'bands':
            if i % 2 == 0:
                dr.rectangle([(cx-17)*S, (y-3)*S, (cx+17)*S, (y+3)*S], fill=col)
        y += 34; i += 1

def flames(dr, cx, S):
    cols = [(255, 122, 26), (255, 178, 32), (255, 94, 20)]
    x = cx - 225
    i = 0
    while x < cx + 215:
        h = 44 + (i % 3) * 14
        w = 26
        c = cols[i % 3] + (255,)
        dr.polygon([((x-w/2)*S, 884*S), ((x+w/2)*S, 884*S), (x*S, (884-h)*S)], fill=c)
        dr.ellipse([((x-w/2)*S, (884-14)*S), ((x+w/2)*S, 890*S)], fill=c)
        x += 34; i += 1

def splats(dr, S):
    rng = random.Random(42)
    cols = [(55,200,216), (255,222,64), (120,230,120), (240,240,240)]
    for _ in range(46):
        x = rng.randint(120, 540); y = rng.randint(200, 830)
        if abs(x - W/2) < 30: continue
        r = rng.randint(6, 20); c = cols[rng.randrange(len(cols))] + (255,)
        dr.ellipse([(x-r)*S, (y-r)*S, (x+r)*S, (y+r)*S], fill=c)
        for _ in range(3):
            dx, dy = rng.randint(-r-8, r+8), rng.randint(-r-8, r+8)
            dr.ellipse([(x+dx-3)*S, (y+dy-3)*S, (x+dx+3)*S, (y+dy+3)*S], fill=c)

def fur_trim(dr, cx, S):
    fur = (240, 238, 232, 255)
    # scalloped fur edging along the two slanted opening edges + collar + hem
    import math
    for sgn in (-1, 1):
        for t in range(0, 41):
            f = t/40
            x = cx + sgn*(16 + (74-16)*f)
            y = 150 + (850-150)*f
            r = 13
            dr.ellipse([(x-r)*S, (y-r)*S, (x+r)*S, (y+r)*S], fill=fur)
    for x in range(cx-238, cx+238, 20):
        dr.ellipse([(x-12)*S, (858-12)*S, (x+12)*S, (858+12)*S], fill=fur)

def sleeve_image(pal, side=+1):
    """bell sleeve hanging down; side=+1 = character's R (drawn opening left),
       mirrored by caller for L. Canvas 320x540."""
    w, h = 320, 540
    S = SS
    im = Image.new('RGBA', (w*S, h*S), (0,0,0,0))
    dr = ImageDraw.Draw(im)
    base = pal['base']; trim = pal['trim']; dark = pal['dark']
    # silhouette: shoulder narrow at top, flaring to wide cuff at bottom
    prof = [(10, 62), (90, 78), (220, 98), (380, 128), (520, 150)]
    left = [(160 - ww, y) for (y, ww) in prof]
    right = [(160 + ww, y) for (y, ww) in reversed(prof)]
    poly = [(x*S, y*S) for (x, y) in left + right]
    dr.polygon(poly, fill=base + (255,))
    # cuff band
    dr.rectangle([10*S, 452*S, 310*S, 522*S], fill=dark + (255,))
    dr.line(poly + [poly[0]], fill=INK, width=7*S, joint='curve')
    dr.line([14*S, 452*S, 306*S, 452*S], fill=INK, width=3*S)
    # cuff opening ellipse (dark) at very bottom
    dr.ellipse([52*S, 492*S, 268*S, 534*S], fill=shade(base, 0.35))
    im = im.resize((w, h), Image.LANCZOS)
    if side < 0:
        im = im.transpose(Image.FLIP_LEFT_RIGHT)
    return im

def shoe_image(pal):
    """generic big cartoon shoe, 3/4 front, toe pointing right (R); mirror for L."""
    w, h = 300, 190
    S = SS
    im = Image.new('RGBA', (w*S, h*S), (0,0,0,0))
    dr = ImageDraw.Draw(im)
    upper = shade(pal['base'], 0.38)
    # body blob: heel left, round toe right
    dr.ellipse([18*S, 58*S, 150*S, 158*S], fill=upper)          # heel/ankle mass
    dr.ellipse([90*S, 66*S, 288*S, 160*S], fill=upper)          # toe mass
    dr.rectangle([60*S, 84*S, 220*S, 158*S], fill=upper)
    dr.ellipse([18*S, 58*S, 150*S, 158*S], outline=INK, width=6*S)
    dr.ellipse([90*S, 66*S, 288*S, 160*S], outline=INK, width=6*S)
    dr.rectangle([60*S, 84*S, 220*S, 158*S], fill=upper)
    dr.line([66*S, 86*S, 66*S, 156*S], fill=upper, width=8*S)
    # ankle opening
    dr.ellipse([34*S, 48*S, 128*S, 92*S], fill=INK)
    dr.ellipse([42*S, 54*S, 120*S, 88*S], fill=shade(pal['base'], 0.2))
    # toe cap line + sole
    dr.arc([196*S, 70*S, 292*S, 158*S], 270, 90, fill=INK, width=4*S)
    dr.rectangle([14*S, 148*S, 290*S, 168*S], fill=(40, 32, 28, 255))
    dr.line([14*S, 148*S, 290*S, 148*S], fill=INK, width=4*S)
    return im.resize((w, h), Image.LANCZOS)

if __name__ == '__main__':
    out = '/tmp/robe_test'
    os.makedirs(out, exist_ok=True)
    for name, pal in PALETTES.items():
        robe_image(pal).save(f'{out}/{name}_ROBE_FRONT.png')
        robe_image(pal, back=True).save(f'{out}/{name}_ROBE_BACK.png')
        sleeve_image(pal, +1).save(f'{out}/{name}_SLEEVE_R.png')
        sleeve_image(pal, -1).save(f'{out}/{name}_SLEEVE_L.png')
        shoe_image(pal).save(f'{out}/{name}_SHOE_R.png')
    print('done', len(os.listdir(out)))
