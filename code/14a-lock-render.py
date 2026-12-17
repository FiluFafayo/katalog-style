import os
#!/usr/bin/env python3
"""14A->S4 rebuild v6. 88 frames 720x1280 @24fps."""
import math, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

REPO=os.environ.get('KATALOG_REPO') or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = os.path.join(REPO,'assets')
W, H, N = 720, 1280, 88
ORANGE = (194, 69, 45)
FONT_SANS = os.path.join(REPO,'fonts','OverusedGrotesk-SemiBold.ttf')
FONT_SERIF = os.path.join(REPO,'fonts','LibreCaslonCondensed-BoldItalic.ttf')

def clamp01(v): return max(0.0, min(1.0, v))
def lerp(a, b, t): return a + (b - a) * t
def ease_out(t): return 1 - (1 - t) ** 3
def ease_in(t): return t ** 2

def base_frame(f):
    # pingpong loop cleaned Z frames c001..c038
    idx = f % 74
    if idx >= 38: idx = 74 - idx
    idx = max(0, min(37, idx))
    clean = Image.open(os.path.join(BASE, '13a-zframes/mov-clean', f'c{idx+1:03d}.jpg')).convert('RGB')
    mask = Image.open(os.path.join(BASE, '13a-zframes/masks', f'm{idx+1:03d}.png')).convert('L')
    # slow push-in
    zt = f / (N - 1); zoom = lerp(1.0, 1.18, zt*zt*(3-2*zt))
    bg = clean.filter(ImageFilter.GaussianBlur(6))
    bg = ImageEnhance.Brightness(bg).enhance(0.75)
    person = clean.copy(); person.putalpha(mask.filter(ImageFilter.MinFilter(5)).filter(ImageFilter.GaussianBlur(1.6)))
    layers = []
    for layer in (bg.convert('RGBA'), person):
        nw, nh = int(W * zoom), int(H * zoom)
        scaled = layer.resize((nw, nh), Image.LANCZOS)
        canvas = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        canvas.alpha_composite(scaled, ((W - nw) // 2, (H - nh) // 2))
        layers.append(canvas)
    return layers

def floor_grid(alpha_scale=1.0):
    layer = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    horizon = 980
    # dark gradient bottom
    for y in range(horizon, H):
        a = int(200 * alpha_scale * (y - horizon) / (H - horizon))
        d.line([(0, y), (W, y)], fill=(0, 0, 0, a))
    # perspective lines converging
    for i in range(-6, 7):
        x_bottom = 360 + i * 170
        x_top = 360 + i * 45
        d.line([(x_top, horizon), (x_bottom, H)], fill=(180, 180, 190, int(45*alpha_scale)), width=2)
    for j in range(6):
        y = horizon + int((j / 5) ** 1.7 * (H - horizon))
        d.line([(0, y), (W, y)], fill=(180, 180, 190, int(35*alpha_scale)), width=2)
    return layer

def text_layer(words, f):
    """words: list of (text, font_path, size, color, appear_frame) one line, left x=40."""
    layer = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    total = 0
    for text, fp, size, color, appear in words:
        total += d.textlength(text + ' ', font=ImageFont.truetype(fp, size))
    x = (W - total) / 2
    for text, fp, size, color, appear in words:
        font = ImageFont.truetype(fp, size)
        p = clamp01((f - appear) / 6)
        if p > 0:
            alpha = int(255 * p)
            d.text((x, 865), text, font=font, fill=color + (alpha,))
        x += d.textlength(text + ' ', font=font)
    # ease-in zoom from the very start: slow approach, smooth acceleration
    t = clamp01(f / 54)
    scale = 0.88 * (2.6 ** (t ** 2.4))
    blur = 9 * (t ** 4)
    fade = clamp01((t - 0.72) / 0.28) ** 1.5
    dy = 340 * (t ** 3)
    nw, nh = int(W * scale), int(H * scale)
    big = layer.resize((nw, nh), Image.LANCZOS)
    if blur > 0.3:
        big = big.filter(ImageFilter.GaussianBlur(blur))
    if fade > 0:
        big.putalpha(big.split()[3].point(lambda v: int(v * (1 - fade))))
    out = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    out.alpha_composite(big, ((W - nw) // 2, int(dy) - (nh - H) // 2))
    return out

def x_polygon(cx, cy, rx, ry, w):
    tl, tr, bl, br = (cx-rx, cy-ry), (cx+rx, cy-ry), (cx-rx, cy+ry), (cx+rx, cy+ry)
    def normal(p, q):
        dx, dy = q[0]-p[0], q[1]-p[1]; L = math.hypot(dx, dy)
        return (-dy/L*w, dx/L*w)
    def add(p, n, s=1): return (p[0]+s*n[0], p[1]+s*n[1])
    def inter(p, d1, q, d2):
        den = d1[0]*(-d2[1]) - d1[1]*(-d2[0])
        t = ((q[0]-p[0])*(-d2[1]) - (q[1]-p[1])*(-d2[0])) / den
        return (p[0]+t*d1[0], p[1]+t*d1[1])
    n1, n2 = normal(tl, br), normal(tr, bl)
    d1 = (br[0]-tl[0], br[1]-tl[1]); d2 = (bl[0]-tr[0], bl[1]-tr[1])
    tl_top, tl_side = add(tl, n1, -1), add(tl, n1, 1)
    tr_top, tr_side = add(tr, n2, 1), add(tr, n2, -1)
    br_side, br_bot = add(br, n1, -1), add(br, n1, 1)
    bl_bot, bl_side = add(bl, n2, 1), add(bl, n2, -1)
    top_n = inter(tl_top, d1, tr_top, d2)
    right_n = inter(tr_side, d2, br_side, d1)
    left_n = inter(br_bot, d1, bl_bot, d2)
    bottom_n = inter(bl_side, d2, tl_side, d1)
    return [tl_top, top_n, tr_top, tr_side, right_n, br_side, br_bot,
            bottom_n, bl_side, bl_bot, left_n, tl_side]

def chest_layer(f):
    layer = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    # X grows f61-70 behind text
    p = ease_out(clamp01((f - 61) / 9))
    if p > 0:
        s = lerp(0.08, 1.0, p)
        pts = x_polygon(360, 845, 170*s, 140*s, 52*s)
        d.polygon(pts, fill=ORANGE + (255,))
    # 'itu enak loh,' together (not split), centered, 'beneran.' second line
    p = clamp01((f - 61) / 8)
    if p > 0:
        kw = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        kd = ImageDraw.Draw(kw)
        for text, y, fp, size, color in [
                ('itu enak loh', 615, FONT_SANS, 54, (255,255,255)),
                ('beneran', 800, FONT_SERIF, 84, (255,255,255))]:
            font = ImageFont.truetype(fp, size)
            tw = kd.textlength(text, font=font)
            kd.text(((W-tw)/2, y), text, font=font, fill=color + (int(255*p),))
        if p < 1:
            kw = kw.filter(ImageFilter.GaussianBlur(lerp(6, 0, p)))
        layer.alpha_composite(kw)
    return layer

os.makedirs(os.path.join(REPO,'output','14a-rebuild'), exist_ok=True)
for f in range(N):
    bg_layer, person_layer = base_frame(f)
    canvas = Image.new('RGBA', (W, H), (0, 0, 0, 255))
    canvas.alpha_composite(bg_layer)
    canvas.alpha_composite(floor_grid(1.0))
    canvas.alpha_composite(person_layer)
    canvas.alpha_composite(floor_grid(0.35))
    words = [
        ('Hidup', FONT_SANS, 44, (255,255,255), 3),
        ('disetir', FONT_SERIF, 54, ORANGE, 6),
        ('orang', FONT_SANS, 44, (255,255,255), 9),
        ('lain', FONT_SANS, 44, (255,255,255), 12),
    ]
    canvas.alpha_composite(text_layer(words, f))
    canvas.alpha_composite(chest_layer(f))
    canvas.convert('RGB').save(os.path.join(REPO, 'output', '14a-rebuild', f'out{f:03d}.jpg'), quality=92)
print('done', N)
