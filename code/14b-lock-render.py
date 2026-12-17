import os
#!/usr/bin/env python3
"""14B->S3 rebuild v1. 152 frames 720x1280 @24fps."""
import math, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

REPO=os.environ.get('KATALOG_REPO') or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = os.path.join(REPO,'assets')
W, H, N = 720, 1280, 152
ORANGE = (194, 69, 45)
FONT_SANS = os.path.join(REPO,'fonts','OverusedGrotesk-SemiBold.ttf')
FONT_SERIF = os.path.join(REPO,'fonts','LibreCaslonCondensed-BoldItalic.ttf')

def clamp01(v): return max(0.0, min(1.0, v))
def lerp(a, b, t): return a + (b - a) * t
def ease_out(t): return 1 - (1 - t) ** 3

def card():
    im = Image.new('RGBA', (W, H), (252, 252, 252, 255))
    d = ImageDraw.Draw(im)
    for x in range(35, W, 105):
        d.line([(x, 0), (x, H)], fill=(226, 220, 220, 255), width=2)
    for y in range(85, H, 105):
        d.line([(0, y), (W, y)], fill=(226, 220, 220, 255), width=2)
    for cx, cy, sx, sy in [(28,28,1,1),(W-28,28,-1,1),(28,H-28,1,-1),(W-28,H-28,-1,-1)]:
        d.line([(cx, cy), (cx+sx*42, cy)], fill=(30,30,30,255), width=4)
        d.line([(cx, cy), (cx, cy+sy*42)], fill=(30,30,30,255), width=4)
    font = ImageFont.truetype(FONT_SANS, 20)
    txt = Image.new('RGBA', (160, 30), (0,0,0,0))
    ImageDraw.Draw(txt).text((0, 0), 'BODY2.MP4', font=font, fill=(90,90,90,255))
    im.alpha_composite(txt.rotate(90, expand=True), (8, 120))
    return im

def figure(f):
    idx = f % 92
    if idx >= 47: idx = 92 - idx
    idx = max(0, min(46, idx))
    im = Image.open(os.path.join(BASE, '13b-masks3', f'a{idx+1:03d}.png')).convert('RGBA')
    rgb = ImageEnhance.Brightness(im.convert('RGB')).enhance(0.5)
    rgb = ImageEnhance.Contrast(rgb).enhance(1.15)
    rgb.putalpha(im.split()[3].filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.2)))
    # zoom-out f0-22 then slow
    scale = lerp(1.55, 1.0, ease_out(clamp01(f / 22))) * lerp(1.0, 0.96, clamp01((f-22)/130))
    nw, nh = int(720*scale), int(1280*scale)
    scaled = rgb.resize((nw, nh), Image.LANCZOS)
    layer = Image.new('RGBA', (W, H), (0,0,0,0))
    layer.alpha_composite(scaled, ((W-nw)//2, int(lerp(-160, 60, ease_out(clamp01(f/22))))))
    return layer

def mask_prop(f):
    # white mask held left of face, phases up/down
    if f < 12 or f > 105:
        return Image.new('RGBA', (W, H), (0,0,0,0))
    p_in = ease_out(clamp01((f-12)/8)); p_out = ease_out(clamp01((f-88)/14))
    x = lerp(90, 175, p_in) - 60*p_out
    y = lerp(520, 330, p_in) + 260*p_out
    layer = Image.new('RGBA', (W, H), (0,0,0,0))
    d = ImageDraw.Draw(layer)
    d.rounded_rectangle([x, y, x+150, y+200], radius=60, fill=(235,235,235,245), outline=(40,40,40,255), width=3)
    d.ellipse([x+32, y+70, x+62, y+92], fill=(10,10,10,255))
    d.ellipse([x+88, y+70, x+118, y+92], fill=(10,10,10,255))
    d.arc([x+40, y+105, x+110, y+165], 20, 160, fill=(40,40,40,255), width=4)
    return layer.filter(ImageFilter.GaussianBlur(1))

def gradient():
    layer = Image.new('RGBA', (W, H), (0,0,0,0))
    d = ImageDraw.Draw(layer)
    for y in range(560, H):
        a = int(235 * ((y-560)/(H-560)) ** 1.4)
        d.line([(0, y), (W, y)], fill=(0,0,0,a))
    return layer

def phase_alpha(f, start, end):
    return clamp01((f-start)/6) * (1 - clamp01((f-end)/6) if end else 0) if end else clamp01((f-start)/6)

def text_block(f):
    layer = Image.new('RGBA', (W, H), (0,0,0,0))
    blocks = [
        ('Terusin aja overthinkingmu', FONT_SANS, 42, (255,255,255), 3, 48, 880),
        ('biar hidupmu', FONT_SERIF, 96, ORANGE, 20, 52, 940),
        ('disetir', FONT_SANS, 42, (255,255,255), 58, 108, 880),
        ('orang lain', FONT_SERIF, 110, ORANGE, 92, None, 940),
    ]
    for text, fp, size, color, start, end, y in blocks:
        a = phase_alpha(f, start, end)
        if a <= 0: continue
        sub = Image.new('RGBA', (W, H), (0,0,0,0))
        d = ImageDraw.Draw(sub)
        font = ImageFont.truetype(fp, size)
        tw = d.textlength(text, font=font)
        d.text(((W-tw)/2, y), text, font=font, fill=color + (int(255*a),))
        if a < 1:
            sub = sub.filter(ImageFilter.GaussianBlur(lerp(6, 0, a)))
        layer.alpha_composite(sub)
    return layer

os.makedirs(os.path.join(REPO,'output','14b-rebuild'), exist_ok=True)
for f in range(N):
    canvas = card()
    canvas.alpha_composite(figure(f))
    # mask prop removed: cartoonish
    canvas.alpha_composite(gradient())
    canvas.alpha_composite(text_block(f))
    canvas.convert('RGB').save(os.path.join(REPO, 'output', '14b-rebuild', f'out{f:03d}.jpg'), quality=92)
print('done', N)
