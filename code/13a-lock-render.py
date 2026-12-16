#!/usr/bin/env python3
"""13A->S5 rebuild v10 (Z corrections 2026-12-12 21:22, 22:56, 23:03, 2026-12-13 00:00 WIB).

- Top text layer BELOW speaker layer, lowered 45px so hair covers it a bit.
  Person cutout via mediapipe masks in 13a-zframes/masks/.
- NO drop shadow / glow / fringe on any text. Flat fill only.
- Top text fade-in RIGHT -> LEFT while SLIDING left into place (+90px -> 0).
- Bottom text fade-in LEFT -> RIGHT while SLIDING right into place (-90px -> 0).
- Bar behind 'waktu.' centered on text bbox (center 288,920 @720),
  horizontal gradient: brand orange at left -> dark color -> fade out right.
Base mechanism from v4 / BREAKDOWN-13A-FULL.md: 38 frames, f0 poster,
whole composite dy +34@576 f1 -> +67 f17-21 -> 0 f36/37, stepped timing.
"""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 720, 1280
PADX, PADY = 16, 100
SW, SH = W + 2 * PADX, H + 2 * PADY
ORANGE = (194, 69, 45)
WHITE = (255, 255, 255)
N = 38
FB = '/home/hatch/workspace/video-editor/fonts/libre-caslon-condensed/fonts/ttf/LibreCaslonCondensed-BoldItalic.ttf'
FO = '/home/hatch/workspace/video-editor/fonts/overused-grotesk/fonts/ttf/OverusedGrotesk-SemiBold.ttf'
BASE = '/home/hatch/workspace/video-editor/analysis/n8-recreate'

DY576 = [0,34,35,37,41,46,51,54,57,59,61,62,64,64,65,66,66,67,67,67,67,67,
         64,55,45,35,28,22,17,13,10,7,5,3,2,1,0,0]
DX576 = [0,-6,-6,-5,-4,-4,-3,-2,-2,-1,-1,-1,0,0,0,0,0,0,0,0,0,0,
         0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]

kw_font = ImageFont.truetype(FB, 130)
lead_font = ImageFont.truetype(FO, 52)
_tmp = ImageDraw.Draw(Image.new('RGBA', (SW, SH), (0, 0, 0, 0)))

def _place(text, font, bx, by_top, cx=None):
    bb = _tmp.textbbox((0, 0), text, font=font)
    w = bb[2] - bb[0]
    x = (cx - w // 2) if cx is not None else bx
    return dict(text=text, font=font, x=x - bb[0] + PADX, y=by_top - bb[1] + PADY)

GEO = {
    'kw_top': _place('diem aja', kw_font, 0, 317, cx=360),
    'lead_top': _place('Tinggal', lead_font, 0, 270, cx=360),
    'kw_bot': _place('waktu.', kw_font, 0, 866, cx=360),
    'lead_bot': _place('tiap', lead_font, 0, 822, cx=360),
}
BAR = (88 + PADX, 868 + PADY, 488 + PADX, 972 + PADY)
TOP_RANGE = (90 + PADX, 575 + PADX)
BOT_RANGE = (84 + PADX, 505 + PADX)

def stepped(f, steps):
    cur = (0.0, 0.0)
    for start, op, blur in steps:
        if f >= start:
            cur = (op, blur)
    return cur

STEPS = {
    'lead_top': [(5, .45, 2.0), (8, .75, 1.2), (10, .92, .6), (12, 1.0, 0.0)],
    'kw_top':   [(15, .35, 6.0), (17, .62, 4.0), (20, .82, 2.5), (22, .93, 1.0), (24, 1.0, 0.0)],
    'lead_bot': [(22, .35, 2.0), (24, .75, 1.2), (27, 1.0, 0.0)],
    'bar':      [(27, .70, 0.0), (29, .85, 0.0), (32, 1.0, 0.0)],
    'kw_bot':   [(29, .55, 6.0), (32, .85, 3.0), (34, 1.0, 0.0)],
}

def directional_alpha(layer, progress, direction, x_range, soft=200):
    if progress >= 1.0:
        return layer
    x0, x1 = x_range
    xs = np.arange(SW, dtype=np.float32)
    if direction == 'rtl':
        edge = x1 - progress * (x1 - x0)
        mult = np.clip((xs - (edge - soft / 2)) / soft, 0, 1)
    else:
        edge = x0 + progress * (x1 - x0)
        mult = np.clip(((edge + soft / 2) - xs) / soft, 0, 1)
    arr = np.array(layer).astype(np.float32)
    arr[:, :, 3] *= mult[None, :]
    return Image.fromarray(arr.astype(np.uint8), 'RGBA')

def alpha_scale(layer, opacity):
    if opacity >= 1.0:
        return layer
    r, g, b, a = layer.split()
    a = a.point(lambda p: int(p * opacity))
    return Image.merge('RGBA', (r, g, b, a))

SLIDE = 90  # px @720 horizontal travel during fade-in

def text_layer(g, color, opacity, blur, direction, x_range):
    # fade + slide: rtl starts offset right, slides left; ltr starts left, slides right
    dx = (1 - opacity) * SLIDE * (1 if direction == 'rtl' else -1)
    layer = Image.new('RGBA', (SW, SH), (0, 0, 0, 0))
    ImageDraw.Draw(layer).text((g['x'] + dx, g['y']), g['text'], font=g['font'], fill=color + (255,))
    if blur > 0.3:
        layer = layer.filter(ImageFilter.GaussianBlur(blur))
    return alpha_scale(layer, opacity)

def bar_layer(opacity):
    grad = np.zeros((SH, SW, 4), dtype=np.uint8)
    x0, y0, x1, y1 = BAR
    xs = np.linspace(0, 1, x1 - x0, dtype=np.float32)
    # gradient stops: 0 brand orange -> 0.55 dark -> 1 dark transparent
    dark = np.array([35, 25, 20], dtype=np.float32)
    brand = np.array(ORANGE, dtype=np.float32)
    t1 = np.clip(xs / 0.55, 0, 1)
    rgb = brand[None, :] * (1 - t1[:, None]) + dark[None, :] * t1[:, None]
    alpha = np.where(xs < 0.55, 165.0, 165.0 * (1 - (xs - 0.55) / 0.45))
    grad[y0:y1, x0:x1, 0] = rgb[:, 0].astype(np.uint8)[None, :]
    grad[y0:y1, x0:x1, 1] = rgb[:, 1].astype(np.uint8)[None, :]
    grad[y0:y1, x0:x1, 2] = rgb[:, 2].astype(np.uint8)[None, :]
    grad[y0:y1, x0:x1, 3] = alpha.astype(np.uint8)[None, :]
    layer = Image.fromarray(grad, 'RGBA')
    mask = Image.new('L', (SW, SH), 0)
    ImageDraw.Draw(mask).rounded_rectangle(BAR, radius=26, fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(1))
    arr = np.array(layer).astype(np.float32)
    arr[:, :, 3] *= (np.array(mask).astype(np.float32) / 255.0)
    layer = Image.fromarray(arr.astype(np.uint8), 'RGBA')
    # bar slides with bottom text (left -> right), staying centered on it
    dx = int(round((1 - opacity) * -SLIDE))
    if dx != 0:
        shifted = Image.new('RGBA', (SW, SH), (0, 0, 0, 0))
        shifted.paste(layer, (dx, 0))
        layer = shifted
    return alpha_scale(layer, opacity)


import random
def scramble_waktu(f):
    """Random-letter scramble, slow: state holds 3 frames, resolves f36."""
    target = 'waktu.'
    if f < 29 or f >= 36:
        return target
    stage = 0 if f <= 31 else (1 if f <= 34 else 2)
    rng = random.Random(1300 + stage)  # hold each random state 3 frames (slower)
    # resolved prefix grows: f29-31 none, f32 wa, f33 wak
    resolved = {29:0, 30:0, 31:0, 32:2, 33:2, 34:2, 35:3}[f]
    chars = []
    for i, ch in enumerate(target):
        if ch == '.' or i < resolved:
            chars.append(ch)
        else:
            chars.append(rng.choice('abcdefghijklmnopqrstuvwxyz'))
    return ''.join(chars)

def chromatic_radial_blur(im):
    """Thin chromatic radial blur on background: RGB channels scaled
    slightly around center + edge-weighted blur blend."""
    w, h = im.size
    cx, cy = w // 2, h // 2
    channels = []
    for idx, scale in enumerate((1.008, 1.0, 0.992)):
        ch = im.split()[idx]
        if scale != 1.0:
            nw, nh = int(w * scale), int(h * scale)
            ch = ch.resize((nw, nh), Image.BILINEAR).crop(
                ((nw - w) // 2, (nh - h) // 2, (nw - w) // 2 + w, (nh - h) // 2 + h))
        channels.append(ch)
    out = Image.merge('RGB', channels)
    blurred = out.filter(ImageFilter.GaussianBlur(5))
    yy, xx = np.mgrid[0:h, 0:w]
    dist = np.sqrt(((xx - cx) / (w / 2)) ** 2 + ((yy - cy) / (h / 2)) ** 2)
    weight = np.clip((dist - 0.25) / 0.9, 0, 1) ** 2 * 0.75
    arr = np.array(out).astype(np.float32)
    barr = np.array(blurred).astype(np.float32)
    mixed = arr * (1 - weight[:, :, None]) + barr * weight[:, :, None]
    return Image.fromarray(mixed.astype(np.uint8))

def footage_and_person(f):
    idx = 38 if f == 0 else f
    im = Image.open(f'{BASE}/13a-zframes/mov-clean/c{idx:03d}.jpg').convert('RGB')
    ghost = im.crop((0, 540, 150, 820)).filter(ImageFilter.GaussianBlur(2.0))
    im.paste(ghost, (0, 540))
    arr = np.array(im)
    padded = np.pad(arr, ((PADY, PADY), (PADX, PADX), (0, 0)), mode='edge')
    bg = chromatic_radial_blur(Image.fromarray(padded)).convert('RGBA')
    mask = Image.open(f'{BASE}/13a-zframes/masks/m{idx:03d}.png').convert('L')
    marr = np.pad(np.array(mask), ((PADY, PADY), (PADX, PADX)), mode='edge')
    person = Image.fromarray(padded).convert('RGBA')
    person.putalpha(Image.fromarray(marr))
    return bg, person

os.makedirs(f'{BASE}/13a-rebuild', exist_ok=True)
for f in range(N):
    bg, person = footage_and_person(f)
    scene = bg
    states = {k: (1.0, 0.0) for k in STEPS} if f == 0 else {k: stepped(f, v) for k, v in STEPS.items()}
    op, blur = states['kw_top']
    if op > 0:
        scene.alpha_composite(text_layer(GEO['kw_top'], ORANGE, op, blur, 'rtl', TOP_RANGE))
    op, blur = states['lead_top']
    if op > 0:
        scene.alpha_composite(text_layer(GEO['lead_top'], WHITE, op, blur, 'rtl', TOP_RANGE))
    scene.alpha_composite(person)
    # bar removed (Z, 2026-12-12 23:03 WIB)
    op, blur = states['kw_bot']
    if op > 0:
        g = dict(GEO['kw_bot'])
        if f != 0:
            g['text'] = scramble_waktu(f)
            # re-center scrambled text (width differs per random letters)
            bb = _tmp.textbbox((0, 0), g['text'], font=g['font'])
            g['x'] = 360 - (bb[2] - bb[0]) // 2 - bb[0] + PADX
        scene.alpha_composite(text_layer(g, ORANGE, op, blur, 'ltr', BOT_RANGE))
    op, blur = states['lead_bot']
    if op > 0:
        scene.alpha_composite(text_layer(GEO['lead_bot'], WHITE, op, blur, 'ltr', BOT_RANGE))
    dx = round(DX576[f] * 1.25); dy = round(DY576[f] * 1.25)
    left = PADX - dx; top = PADY - dy
    frame = scene.crop((left, top, left + W, top + H)).convert('RGB')
    frame.save(f'{BASE}/13a-rebuild/out{f:03d}.jpg', quality=92)
    print(f'f{f} dy={dy} states={ {k: round(v[0],2) for k,v in states.items()} }')
print('done', N, 'frames')
