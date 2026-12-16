#!/usr/bin/env python3
"""14C->S9 rebuild v20. 130 frames 720x1280 @24fps. Icons mata/telinga/mulut."""
import math, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

BASE = os.path.dirname(os.path.abspath(__file__))
W, H, N = 720, 1280, 130
ORANGE = (194, 69, 45)
FONT_SANS = os.path.expanduser('~/workspace/video-editor/fonts/overused-grotesk/fonts/ttf/OverusedGrotesk-SemiBold.ttf')
FONT_SERIF = os.path.expanduser('~/workspace/video-editor/fonts/libre-caslon-condensed/fonts/ttf/LibreCaslonCondensed-BoldItalic.ttf')
FONT_HOOK = os.path.expanduser('~/workspace/video-editor/fonts/neue-soviet/Neue_soviet.ttf')

def clamp01(v): return max(0.0, min(1.0, v))
def lerp(a, b, t): return a + (b - a) * t
def ease_out(t):
    t = clamp01(t); return t*t*(3-2*t)  # ease in-out

def z_layers(f):
    idx = f % 74
    if idx >= 38: idx = 74 - idx
    idx = max(0, min(37, idx))
    clean = Image.open(os.path.join(BASE, '13a-zframes/mov-clean', f'c{idx+1:03d}.jpg')).convert('RGB')
    mask = Image.open(os.path.join(BASE, '13a-zframes/masks', f'm{idx+1:03d}.png')).convert('L')
    bg = ImageEnhance.Brightness(clean.filter(ImageFilter.GaussianBlur(6))).enhance(0.7).convert('RGBA')
    person = clean.copy()
    person.putalpha(mask.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.4)))
    return bg, person

def camera(layer, scale, cx=360, cy=640):
    nw, nh = int(W*scale), int(H*scale)
    big = layer.resize((nw, nh), Image.LANCZOS)
    x = int(cx*scale - W/2); y = int(cy*scale - H/2)
    x = max(0, min(nw-W, x)); y = max(0, min(nh-H, y))
    return big.crop((x, y, x+W, y+H))

def phase1(f):
    bg, person = z_layers(f)
    scene = Image.open(os.path.join(BASE, '13a-zframes/mov-clean', f'c{(f%38)+1:03d}.jpg')).convert('RGBA')
    scene = ImageEnhance.Brightness(scene).enhance(0.82)
    # hook words animate in above the person: fade + deblur + gentle rise, ease in-out
    for wi, (text, y) in enumerate([('KARENA', 95), ('KAMU', 300)]):
        a = ease_out(clamp01((f - 3 - wi*5) / 10))
        if a <= 0:
            continue
        txt = Image.new('RGBA', (W, H), (0,0,0,0))
        d = ImageDraw.Draw(txt)
        font = ImageFont.truetype(FONT_HOOK, 250)
        tw = d.textlength(text, font=font)
        d.text(((W-tw)/2, y + lerp(36, 0, a)), text, font=font,
               fill=(255,255,255,int(255*a)))
        if a < 1:
            txt = txt.filter(ImageFilter.GaussianBlur(lerp(10, 0, a)))
        scene.alpha_composite(txt)
    bg2, person2 = z_layers(f)
    scene.alpha_composite(person2)
    # camera: slow push-in, ease in-out, background and person move together
    scale = lerp(1.02, 1.10, ease_out(f / 24))
    return camera(scene, scale, 360, 620)

def icon_tile(kind, size):
    im = Image.new('RGBA', (size, size), (0,0,0,0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0,0,size-1,size-1], radius=size//5, fill=ORANGE+(255,),
                        outline=(255,255,255,255), width=2)
    # dark gradient toward bottom-right for a 3D feel
    grad = Image.new('RGBA', (size, size), (0,0,0,0))
    gp = grad.load()
    for yy in range(size):
        for xx in range(size):
            t = (xx + yy) / (2*size)
            gp[xx, yy] = (60, 15, 8, int(150 * t * t))
    mask = Image.new('L', (size, size), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0,0,size-1,size-1], radius=size//5, fill=255)
    im.alpha_composite(Image.composite(grad, Image.new('RGBA',(size,size),(0,0,0,0)), mask))
    d = ImageDraw.Draw(im)
    cx, cy, s = size/2, size/2, size
    if kind == 'mata':
        d.ellipse([cx-s*0.34, cy-s*0.20, cx+s*0.34, cy+s*0.20], fill=(255,255,255,255))
        d.ellipse([cx-s*0.13, cy-s*0.13, cx+s*0.13, cy+s*0.13], fill=ORANGE+(255,))
        d.ellipse([cx-s*0.05, cy-s*0.05, cx+s*0.05, cy+s*0.05], fill=(20,20,20,255))
    elif kind == 'telinga':
        d.arc([cx-s*0.22, cy-s*0.34, cx+s*0.26, cy+s*0.34], 270, 130, fill=(255,255,255,255), width=max(4,size//12))
        d.arc([cx-s*0.10, cy-s*0.20, cx+s*0.16, cy+s*0.20], 270, 130, fill=(255,255,255,255), width=max(3,size//16))
    else:  # mulut
        d.pieslice([cx-s*0.34, cy-s*0.30, cx+s*0.34, cy+s*0.30], 0, 180, fill=(255,255,255,255))
        d.rectangle([cx-s*0.34, cy-s*0.02, cx+s*0.34, cy+s*0.03], fill=ORANGE+(255,))
    return im

def phase2(f):
    r = f - 25
    bg, person = z_layers(f)
    scene = Image.open(os.path.join(BASE, '13a-zframes/mov-clean', f'c{(f%38)+1:03d}.jpg')).convert('RGBA')
    scene = ImageEnhance.Brightness(scene).enhance(0.88)
    # camera: gentle pull-back then slow push-in, ease in-out throughout
    if r < 40:
        scale = lerp(1.08, 1.00, ease_out(r / 40))
    else:
        scale = lerp(1.00, 1.06, ease_out((r - 40) / 64))
    canvas = camera(scene, scale, 360, 640)
    # grid overlay top
    grid = Image.new('RGBA', (W, H), (0,0,0,0))
    gd = ImageDraw.Draw(grid)
    for x in range(0, W, 72): gd.line([(x,0),(x,640)], fill=(255,255,255,36), width=2)
    for y in range(0, 640, 72): gd.line([(0,y),(W,y)], fill=(255,255,255,36), width=2)
    canvas.alpha_composite(grid)
    # selection phases: A r18-44, B r54-79, C r90-104
    sel = None
    if 18 <= r <= 44: sel = 0
    elif 54 <= r <= 79: sel = 1
    elif r >= 90: sel = 2
    labels = ['selalu mikirin', 'gimana kata', 'orang lain']
    windows = [(18,40),(46,72),(78,130)]
    for wi, ((a0, b0), text) in enumerate(zip(windows, labels)):
        ain = ease_out(clamp01((r - a0) / 10))
        aout = 1 - ease_out(clamp01((r - (b0 - 8)) / 8)) if b0 < 130 else 1
        a = ain * aout
        if a <= 0:
            continue
        txt = Image.new('RGBA', (W, H), (0,0,0,0))
        d = ImageDraw.Draw(txt)
        font = ImageFont.truetype(FONT_SANS, 56)
        tw = d.textlength(text, font=font)
        y = 120 + lerp(34, 0, ain) - lerp(0, 22, 1-aout)
        d.text(((W-tw)/2, y), text, font=font, fill=(255,255,255,int(255*a)))
        blur = lerp(9, 0, ain) + lerp(0, 7, 1-aout)
        if blur > 0.3:
            txt = txt.filter(ImageFilter.GaussianBlur(blur))
        canvas.alpha_composite(txt)
    # icons pop in r0-4, selected enlarges
    kinds = ['mata','telinga','mulut']
    centers = [232, 360, 488]
    def own_amt(i):
        a,b = [(18,40),(46,72),(78,130)][i]
        return ease_out(clamp01((r-a)/12)) * (1-ease_out(clamp01((r-b)/12))) if b < 130 else ease_out(clamp01((r-a)/12))
    for i in sorted(range(3), key=own_amt):
        kind = kinds[i]
        pop = ease_out(clamp01((r - i) / 4))
        if pop <= 0: continue
        windows = [(18,40),(46,72),(78,130)]
        def win(a,b):
            return ease_out(clamp01((r-a)/12)) * (1-ease_out(clamp01((r-b)/12))) if b < 130 else ease_out(clamp01((r-a)/12))
        own = win(*windows[i])
        others = max(win(*windows[j]) for j in range(3) if j != i)
        target = 1.0 + 0.55*own
        bounce = 1 + 0.18 * math.sin(clamp01((r-i)/6) * math.pi) if r < 10 else 1
        size = int(120 * target)
        tile = icon_tile(kind, max(8, size))
        canvas.alpha_composite(tile, (centers[i]-size//2, 305-size//2))
    return canvas

os.makedirs(os.path.join(BASE, '14c-rebuild'), exist_ok=True)
for f in range(N):
    canvas = phase1(f) if f < 25 else phase2(f)
    canvas.convert('RGB').save(os.path.join(BASE, '14c-rebuild', f'out{f:03d}.jpg'), quality=92)
print('done', N)
