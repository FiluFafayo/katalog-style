#!/usr/bin/env python3
"""13B->S4 rebuild v10 (2026-12-13).
Reference src f38-f84 = 47 frames. Lead 'Hidup disetir orang lain',
keyword 'enak loh.', asset Z steering wheel BW cutout, X orange brand.
Mechanism: figure zoom-out/settle stepped, lead shrink+move down,
outline diamond grows, X fill arms grow stepped, keyword fade/deblur.
"""
import math, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

BASE = os.path.dirname(os.path.abspath(__file__))
W, H = 720, 1280
ORANGE = (194, 69, 45)
DARK = (20, 20, 20)
LEAD_FONT = os.path.expanduser('~/workspace/video-editor/fonts/overused-grotesk/fonts/ttf/OverusedGrotesk-SemiBold.ttf')
KW_FONT = os.path.expanduser('~/workspace/video-editor/fonts/libre-caslon-condensed/fonts/ttf/LibreCaslonCondensed-BoldItalic.ttf')
OUT = os.path.join(BASE, '13b-rebuild')
os.makedirs(OUT, exist_ok=True)

def stepped(f):
    """Quantize animation state: hold 2-3 frames like reference."""
    # state boundaries roughly every 2-3 frames
    return f - (f % 2) if f < 24 else f - (f % 3)

def clamp01(x): return max(0.0, min(1.0, x))
def lerp(a, b, t): return a + (b - a) * t
def ease_out(t): return 1 - (1 - t) ** 3

def alpha_scale(layer, opacity):
    if opacity >= 1: return layer
    a = layer.split()[3].point(lambda v: int(v * opacity))
    layer.putalpha(a)
    return layer

def card():
    im = Image.new('RGBA', (W, H), (252, 252, 252, 255))
    d = ImageDraw.Draw(im)
    # corner brackets
    m, L, wdt = 24, 44, 3
    for (x, y, sx, sy) in [(m, m, 1, 1), (W-m, m, -1, 1), (m, H-m, 1, -1), (W-m, H-m, -1, -1)]:
        d.line([(x, y), (x + sx*L, y)], fill=DARK, width=wdt)
        d.line([(x, y), (x, y + sy*L)], fill=DARK, width=wdt)
    # microtext BODY1.MP4 vertical left top
    fnt = ImageFont.truetype(LEAD_FONT, 17)
    txt = Image.new('RGBA', (150, 24), (0, 0, 0, 0))
    ImageDraw.Draw(txt).text((0, 2), 'BODY1.MP4', font=fnt, fill=DARK + (255,))
    im.alpha_composite(txt.rotate(90, expand=True), (8, 84))
    # barcode right bottom
    import random
    rng = random.Random(13)
    x = W - 46
    for i in range(14):
        bw = rng.choice([2, 3, 5])
        d.rectangle([x, H-132, x+bw, H-84], fill=(120,120,120))
        x += bw + rng.choice([2, 3, 4])
        if x > W - 18: break
    return im

def x_polygon():
    """Single unified X shape (12-point polygon), center (360,790)."""
    tl, tr, bl, br = (30, 460), (690, 460), (30, 1120), (690, 1120)
    w = 98
    def normal(p, q):
        dx, dy = q[0]-p[0], q[1]-p[1]
        L = math.hypot(dx, dy)
        return (-dy/L*w, dx/L*w)
    def add(p, n, s=1): return (p[0]+s*n[0], p[1]+s*n[1])
    def intersect(p, d1, q, d2):
        # p + t d1 = q + u d2
        den = d1[0]*(-d2[1]) - d1[1]*(-d2[0])
        t = ((q[0]-p[0])*(-d2[1]) - (q[1]-p[1])*(-d2[0])) / den
        return (p[0]+t*d1[0], p[1]+t*d1[1])
    n1 = normal(tl, br)   # bar1 tl->br
    n2 = normal(tr, bl)   # bar2 tr->bl
    d1 = (br[0]-tl[0], br[1]-tl[1])
    d2 = (bl[0]-tr[0], bl[1]-tr[1])
    tl_top, tl_side = add(tl, n1, -1), add(tl, n1, 1)
    tr_top, tr_side = add(tr, n2, 1), add(tr, n2, -1)
    br_side, br_bot = add(br, n1, -1), add(br, n1, 1)
    bl_bot, bl_side = add(bl, n2, 1), add(bl, n2, -1)
    top_notch = intersect(tl_top, d1, tr_top, d2)
    right_notch = intersect(tr_side, d2, br_side, d1)
    left_notch = intersect(br_bot, d1, bl_bot, d2)
    bottom_notch = intersect(bl_side, d2, tl_side, d1)
    return [tl_top, top_notch, tr_top, tr_side, right_notch,
            br_side, br_bot, bottom_notch, bl_side, bl_bot,
            left_notch, tl_side]

def reveal_mask(radius):
    """Diamond reveal expanding from X center."""
    mask = Image.new('L', (W, H), 0)
    if radius <= 0:
        return mask
    cx, cy = 360, 790
    ImageDraw.Draw(mask).polygon(
        [(cx, cy-radius), (cx+radius, cy), (cx, cy+radius), (cx-radius, cy)], fill=255)
    return mask

def scaled_x(scale, f=46):
    # track figure settle movement + head drift (measured +15px right)
    settle = ease_out(clamp01(f / 12))
    fig_cx = lerp(295, 360, settle)
    head_top = lerp(285, 385, settle)
    head_dx = clamp01((f - 12) / 24) * 12
    cx = 360 + (fig_cx - 360) * 0.6 + head_dx
    cy = 790 + (head_top - 385) * 0.6
    base_cx, base_cy = 360, 790
    return [(cx + (x-base_cx)*scale, cy + (y-base_cy)*scale) for x, y in x_polygon()]

def x_layer(f):
    """Unified X fill: the X shape itself scales up from center."""
    layer = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    p = ease_out(clamp01((f - 13) / 21))
    if p <= 0:
        return layer
    ImageDraw.Draw(layer).polygon(scaled_x(lerp(0.12, 1.0, p), f), fill=ORANGE + (255,))
    return layer

def outline_layer(f):
    """Outline of the same X shape, topmost, scaling slightly ahead of fill."""
    layer = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    p = ease_out(clamp01((f - 13) / 21))
    if p <= 0:
        return layer
    ImageDraw.Draw(layer).polygon(scaled_x(lerp(0.12, 1.0, p), f),
                                  outline=(140, 40, 25, 215), width=3)
    return layer

def figure_layer(f):
    idx = min(f, 46) + 1
    im = Image.open(os.path.join(BASE, '13b-masks3', f'a{idx:03d}.png')).convert('RGBA')
    # darken face toward silhouette: overall contrast + brightness down
    rgb = ImageEnhance.Brightness(im.convert('RGB')).enhance(0.55)
    rgb = ImageEnhance.Contrast(rgb).enhance(1.18)
    im = rgb.convert('RGBA'); alpha = Image.open(os.path.join(BASE, '13b-masks3', f'a{idx:03d}.png')).split()[3]
    im.putalpha(alpha)
    bbox = im.split()[3].getbbox()
    im = im.crop(bbox)
    # scale: start large, settle by r12, slight grow r36-46
    sf = stepped(f)
    if sf < 12:
        scale = lerp(1.32, 1.0, ease_out(sf / 12))
    elif sf < 36:
        scale = 1.0
    else:
        scale = lerp(1.0, 1.035, (sf - 36) / 10)
    target_h = int(965 * scale)
    ratio = target_h / im.height
    im = im.resize((int(im.width * ratio), target_h), Image.LANCZOS)
    # position: start left/down, settle center; head top final y~370
    settle = ease_out(clamp01(sf / 12))
    cx = lerp(295, 360, settle)
    top = lerp(285, 385, settle)
    if sf >= 36:
        top -= (sf - 36) * 1.2
    layer = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    layer.alpha_composite(im, (int(cx - im.width/2), int(top)))
    return layer

def text_layer(text, font_path, size, cx, top, color, opacity, blur=0):
    layer = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    font = ImageFont.truetype(font_path, size)
    d = ImageDraw.Draw(layer)
    bb = d.textbbox((0, 0), text, font=font)
    x = cx - (bb[2]-bb[0])//2 - bb[0]
    d.text((x, top), text, font=font, fill=color + (255,))
    if blur > 0.3:
        layer = layer.filter(ImageFilter.GaussianBlur(blur))
    return alpha_scale(layer, opacity)

def lead_layers(f):
    """Lead single line: starts large top, shrinks/moves down, words reveal."""
    sf = max(stepped(f), 5) if f >= 5 else stepped(f)
    if f < 5:
        return []
    text = 'Hidup disetir orang lain'
    font = ImageFont.truetype(LEAD_FONT, 54)
    tmp = Image.new('RGBA', (900, 90), (0, 0, 0, 0))
    d = ImageDraw.Draw(tmp)
    bb = d.textbbox((0, 0), text, font=font)
    d.text((-bb[0], -bb[1]), text, font=font, fill=DARK + (255,))
    line = tmp.crop((0, 0, bb[2]-bb[0], bb[3]-bb[1]))
    # word reveal alpha by x ranges (fractions of line width)
    import numpy as np
    arr = np.array(line).astype(np.float32)
    reveals = [(0.00, 0.265, 5), (0.265, 0.56, 8), (0.56, 0.84, 8), (0.84, 1.01, 10)]
    wdt = arr.shape[1]
    for x0f, x1f, appear in reveals:
        if sf < appear:
            arr[:, int(x0f*wdt):int(x1f*wdt), 3] = 0
        else:
            op = 1.0 if appear == 5 else clamp01((sf - appear) / 4 + 0.4)
            arr[:, int(x0f*wdt):int(x1f*wdt), 3] *= op
    line = Image.fromarray(arr.astype('uint8'), 'RGBA')
    settle = ease_out(clamp01((sf - 5) / 15))
    scale = lerp(1.35, 1.0, settle)
    # early: only 'Hidup' visible large at top center; crop reveals handle rest
    nw, nh = int(line.width * scale), int(line.height * scale)
    line = line.resize((nw, nh), Image.LANCZOS)
    cx = 360 + nw * 0.37 * (1 - settle)
    top = lerp(18, 190, settle)
    layer = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    layer.alpha_composite(line, (int(cx - nw/2), int(top)))
    return [layer]

def keyword_layers(f):
    sf = stepped(f)
    layers = []
    # enak r22, loh. r24, full r32
    for word, cx, appear in [('enak', 212, 22), ('loh.', 502, 24)]:
        if sf < appear: continue
        p = clamp01((sf - appear) / 9)
        op = lerp(0.45, 1.0, p)
        blur = lerp(5, 0, p)
        size = int(lerp(128, 142, ease_out(p)))
        layers.append(text_layer(word, KW_FONT, size, cx, 205, ORANGE, op, blur))
    return layers

for f in range(47):
    scene = card()
    scene.alpha_composite(x_layer(stepped(f)))
    scene.alpha_composite(figure_layer(f))
    scene.alpha_composite(outline_layer(stepped(f)))
    for layer in lead_layers(f):
        scene.alpha_composite(layer)
    for layer in keyword_layers(f):
        scene.alpha_composite(layer)
    scene.convert('RGB').save(os.path.join(OUT, f'out{f:03d}.jpg'), quality=93)
    print(f'f{f} done')
print('done 47 frames')
