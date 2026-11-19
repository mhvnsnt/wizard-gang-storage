"""Parametric old-school cartoon white glove generator v2 (PIL, supersampled).
Construction learned from the owner's pro holdings (Pim/Charlie XFL hand shapes:
white fill, black outline, 4 plump fingers + thumb, cuffed wrist) and the generic
1920s rubber-hose glove convention. No Disney art copied - original construction
from capsules/ellipses. Two-layer trick: primitives drawn black (expanded) then
white (normal); white covers interior seams leaving a clean outer outline.
Fold model: low curl = progressive joint bends; high curl = knuckle stub up,
finger back folding DOWN the palm front (flat-cartoon fist convention) with seam
detail lines so the folded band reads."""
import math, os
from PIL import Image, ImageDraw

SS = 4
U = 5
WU, HU = 118, 122
INK = (18, 18, 20, 255)
WHI = (252, 252, 250, 255)
OL = 1.6

def pt(p): return (p[0]*U*SS, p[1]*U*SS)

def capsule(dr, p1, p2, w, color):
    dr.line([pt(p1), pt(p2)], fill=color, width=int(w*U*SS), joint='curve')
    for p in (p1, p2):
        r = w/2*U*SS
        x, y = pt(p)
        dr.ellipse([x-r, y-r, x+r, y+r], fill=color)

def _seg(base, ang, ln):
    a = math.radians(ang - 90)
    return (base[0] + ln*math.cos(a), base[1] + ln*math.sin(a))

def finger_chain(base, ang, length, width, curl, tip=0.0):
    if curl < 55:   # progressive bend
        d1 = ang + 0.25*curl; d2 = d1 + 0.45*curl + 0.5*tip; d3 = d2 + 0.30*curl + 0.5*tip
        l1, l2, l3 = length*0.50, length*0.30, length*0.20
    else:           # folded over the palm front
        d1 = ang + 6; d2 = ang + 168 - (115-curl)*0.3; d3 = d2 + 14
        l1, l2, l3 = length*0.34, length*0.42, length*0.24
    p1 = _seg(base, d1, l1); p2 = _seg(p1, d2, l2); p3 = _seg(p2, d3, l3)
    return [(base, p1, width), (p1, p2, width*0.92), (p2, p3, width*0.8)]

FING = [(34.0, 30.0, 10.6), (46.5, 34.0, 10.8), (58.5, 31.5, 10.2), (69.5, 24.5, 9.2)]
BASE_Y = [35.5, 33.0, 34.0, 37.5]
PALM = (26.0, 33.0, 78.0, 82.0)
CUFF = (33.0, 76.0, 69.0, 95.0)

BAND_SEAMS = [((41,32),(40,45)), ((52,31),(52,45)), ((63,32),(64,45))]
POSES = {
 'REST':      dict(sp=[-7,-2,3,8],   cu=[16,12,16,22],  tip=[10,8,10,12],  th=((28,60),-54,24,11,14,6),   tilt=0,  st=True,  det=[]),
 'OPEN':      dict(sp=[-4,-1,2,5],   cu=[2,2,2,4],      tip=[0,0,0,0],     th=((27,59),-60,25,11,6,2),    tilt=0,  st=True,  det=[]),
 'WAVE':      dict(sp=[-10,-3,3,10], cu=[5,3,5,8],      tip=[2,2,2,4],     th=((27,59),-62,25,11,8,3),    tilt=11, st=True,  det=[]),
 'FIST':      dict(sp=[-5,-1,2,5],   cu=[104,108,108,112], tip=[0,0,0,0],  th=((28,58),62,27,11.5,16,6),   tilt=0,  st=False, det=BAND_SEAMS+[((31,57),(56,47))]),
 'POINT':     dict(sp=[-4,-1,2,5],   cu=[0,106,110,114],   tip=[0,0,0,0],  th=((28,58),58,25,11,16,6),    tilt=0,  st=False, det=[((50,33),(50,46)),((61,34),(62,46)),((31,57),(55,48))]),
 'GRAB':      dict(sp=[-3,0,3,6],    cu=[58,62,62,66],  tip=[30,32,32,34], th=((28,63),-34,24,11,48,20),   tilt=0,  st=True,  det=[]),
 'THUMBS_UP': dict(sp=[-5,-1,2,5],   cu=[104,108,108,112], tip=[0,0,0,0],  th=((40,42),-2,34,12.5,2,0),    tilt=0,  st=False, det=BAND_SEAMS+[((47.5,40),(46.5,13))]),
 'PEACE':     dict(sp=[-12,10,3,6],  cu=[2,2,108,112],  tip=[0,0,0,0],     th=((28,58),58,25,11,16,6),    tilt=0,  st=False, det=[((58,35),(59,47)),((68,36),(69,46)),((31,57),(53,48))]),
 'FINGER_GUN':dict(sp=[88,-1,2,5],   cu=[0,106,110,114],   tip=[0,0,0,0],  th=((34,42),-6,20,11,2,0),      tilt=0,  st=False, det=[((46,35),(47,47)),((57,36),(58,46))], ibase=(36,24), ilen=44, fshift=-6),
 'PINCH':     dict(sp=[-2,-2,3,7],   cu=[88,16,22,28],  tip=[0,10,12,14],  th=((30,64),22,26,11,12,4),    tilt=0,  st=True,  det=[]),
}

def build_hand(pose):
    P = POSES[pose]
    prims = [('cuff', CUFF), ('palm', PALM)]
    segs = []
    for i, (bx, ln, wd) in enumerate(FING):
        base = (bx, BASE_Y[i])
        if i > 0 and 'fshift' in P:
            base = (bx + P['fshift'], BASE_Y[i])
        if i == 0 and 'ibase' in P:
            base = P['ibase']; ln = P.get('ilen', ln)
        segs += finger_chain(base, P['sp'][i], ln, wd, P['cu'][i], P['tip'][i])
    tb, ta, tl, tw, tc, tt = P['th']
    segs += finger_chain(tb, ta, tl, tw, tc, tt)
    prims += [('seg', s) for s in segs]

    def render(color, grow):
        im = Image.new('RGBA', (WU*U*SS, HU*U*SS), (0,0,0,0))
        dr = ImageDraw.Draw(im)
        for kind, d in prims:
            if kind == 'cuff':
                x0,y0,x1,y1 = d
                dr.rounded_rectangle([(x0-grow)*U*SS,(y0-grow)*U*SS,(x1+grow)*U*SS,(y1+grow)*U*SS], radius=3*U*SS, fill=color)
                dr.rectangle([(x0-grow)*U*SS,(y1-3)*U*SS,(x1+grow)*U*SS,(y1+grow)*U*SS], fill=color)
            elif kind == 'palm':
                x0,y0,x1,y1 = d
                dr.ellipse([(x0-grow)*U*SS,(y0-grow)*U*SS,(x1+grow)*U*SS,(y1+grow)*U*SS], fill=color)
            else:
                capsule(dr, d[0], d[1], d[2] + 2*grow, color)
        return im
    img = render(INK, OL)
    img.alpha_composite(render(WHI, 0.0))
    dr = ImageDraw.Draw(img)
    x0,y0,x1,y1 = CUFF
    dr.line([pt((x0+1.5, y0+4.5)), pt((x1-1.5, y0+4.5))], fill=INK, width=int(1.1*U*SS))
    if P['st']:
        for (sx, sy, sa) in [(40,44,-18),(50,42,-4),(60,44,12)]:
            a = math.radians(sa-90)
            capsule(dr, (sx,sy), (sx + 8*math.cos(a), sy + 8*math.sin(a)), 1.3, INK)
    for (a, b) in P['det']:
        capsule(dr, a, b, 1.15, INK)
    if P['tilt']:
        img = img.rotate(P['tilt'], resample=Image.BICUBIC, center=pt((51,58)))
    bbox = img.getbbox()
    m = 3*U*SS
    box = (max(0,bbox[0]-m), max(0,bbox[1]-m), min(img.width,bbox[2]+m), min(img.height,bbox[3]+m))
    img = img.crop(box)
    return img.resize((img.width//SS, img.height//SS), Image.LANCZOS)

if __name__ == '__main__':
    outdir = '/tmp/glove_test'
    os.makedirs(outdir, exist_ok=True)
    for pose in POSES:
        im = build_hand(pose)
        im.save(f'{outdir}/{pose}_R.png')
        im.transpose(Image.FLIP_LEFT_RIGHT).save(f'{outdir}/{pose}_L.png')
    print('done')
