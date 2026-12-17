#!/usr/bin/env python3
"""12C->S6 rebuild v4, 72 frames @24fps.
CORRECTED motion (measured from reference frames, red-pixel bbox):
v4 changes (Z 2026-12-11): switch 12 frames f33-f44 ease in-out (6 was
too stepped); inactive items 0.88x, growing to 1.0x in the slot, shrinking
again on leaving; text vertically centred by real glyph bbox (was sitting
low); list layer rendered 2x for sub-pixel smoothness.
v4.1 fix: white text is masked to the pill shape (highlight-window wipe)
instead of flipping white when its centre crosses the slot edge — the
old flip left white text floating above the empty pill mid-switch.
- f1-f2 full white flash (2 frames, mean lum 250.7); f3 orange wash strong,
  fading by f4-f5. (v1 had 1 white frame + weak wash.)
- Pill does NOT slide in. It EXPANDS rightward from a fixed left edge
  (x=70 at 720), width 36 -> 312 over f6-f20 (ease-out), height 62.
  Text reveals with the expansion (clipped to pill width).
- The red SLOT is fixed at y604-668 (720). The LIST scrolls up behind it:
  scroll f33-f35 (76px, ease-out); the item landing in the slot turns red.
  Pill width grows to fit the new label (312 -> 396) over f33-f36.
- f32 hard cut keyboard->reading; f54 HARD CUT reading->silhouette
  (v1 wrongly crossfaded 12 frames; reference lum jumps 29.4->41.9 in 1 frame).
- Shot 3 (choice B): no third item, list stays as shot 2, no scroll at f54.
- B-rolls static (reference frame diffs are hands/page motion only)."""
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
import os, subprocess

REPO=os.environ.get('KATALOG_REPO') or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = os.path.join(REPO,'assets')
OUT = os.path.join(REPO,'output','12c-rebuild')
FONTS = os.path.join(REPO,'fonts')
ORANGE = (194, 69, 45)
W, H = 720, 1280
N = 72

os.makedirs(OUT, exist_ok=True)

def get_font(size):
    return ImageFont.truetype(os.path.join(FONTS, 'OverusedGrotesk-SemiBold.ttf'), size)

F_PILL = get_font(40)  # reference text ~40px tall at 720 wide

def extract(clip, name, count, start=0):
    d = os.path.join(OUT, name)
    os.makedirs(d, exist_ok=True)
    last = os.path.join(d, 'f%03d.jpg' % count)
    if not os.path.exists(last):
        subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(start), '-i',
                        os.path.join(BASE, '12c', clip),
                        '-vf', 'fps=24,scale=720:1280', '-frames:v', str(count),
                        os.path.join(d, 'f%03d.jpg'), '-y'], check=True)
    return [Image.open(os.path.join(d, 'f%03d.jpg' % (k + 1))) for k in range(count)]

typing = extract('typing.mp4', 'typing', 32)
reading = extract('reading.mp4', 'reading', 34, start=0)   # wider shot from 0s
sil = extract('silhouette2.mp4', 'sil', 18, start=12)      # figure small/far

BRIGHT = {'typing': 0.55, 'reading': 0.8, 'sil': 0.95}

def bw(frame, key):
    im = frame.convert('L').convert('RGB')
    return ImageEnhance.Brightness(im).enhance(BRIGHT[key])

SLOT_Y, SLOT_H = 604, 62
ROW = 76
X0 = 70

def pill_width(text):
    return int(F_PILL.getlength(text)) + 88

SS = 2  # list layer is rendered 2x then downscaled: sub-pixel smooth scroll/scale

def draw_item_content(text, fill, scale, limit_w):
    """One item's icon + text on its own layer, scaled around its left
    edge, text vertically centred on the pill's centre by its real glyph
    bbox (v4 fix: text was sitting low, descenders dipping below the pill)."""
    w_full = pill_width(text)
    h_full = SLOT_H
    lay = Image.new('RGBA', (w_full, h_full), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    shown = text
    while shown and F_PILL.getlength(shown) > limit_w - 80:
        shown = shown[:-1]
    # vertical centre by real glyph bbox, not by font size
    bx0, by0, bx1, by1 = F_PILL.getbbox(shown) if shown else (0, 0, 0, 0)
    ty = (h_full - (by1 - by0)) // 2 - by0
    # icon: 24px box centred on the pill centre
    iy = (h_full - 24) // 2
    d.rectangle([20, iy + 5, 44, iy + 23], outline=fill, width=4)
    d.line([26, iy + 5, 26, iy - 1, 38, iy - 1, 38, iy + 5], fill=fill, width=4)
    d.text((64, ty), shown, font=F_PILL, fill=fill)
    if scale != 1.0:
        lay = lay.resize((max(1, int(w_full * scale)), max(1, int(h_full * scale))),
                         Image.LANCZOS)
    return lay

def draw_list(d, items, scroll_px, slot_w, sweep_t=None):
    """The red SLOT is fixed (y604-668); the list scrolls up behind it.
    v4 (Z 2026-12-11): switch is 12 frames ease in-out (was 6, too stepped);
    inactive items are SMALLER (0.88x) and grow to 1.0x when they enter the
    slot, shrinking again when they leave; text is vertically centred by
    its real glyph bbox; the whole list layer renders 2x for sub-pixel
    smoothness. Inactive items stay bare dim blurred text, no outline."""
    from PIL import ImageFilter
    slot_cy = SLOT_Y + SLOT_H // 2
    W2, H2 = W * SS, H * SS
    blur_layer = Image.new('RGBA', (W2, H2), (0, 0, 0, 0))
    white_layer = Image.new('RGBA', (W2, H2), (0, 0, 0, 0))
    layer = Image.new('RGBA', (W2, H2), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    X, SY, SH = X0 * SS, SLOT_Y * SS, SLOT_H * SS
    SW = slot_w * SS
    # pill mask (reused for the highlight sweep and the white-text clip)
    pill_mask = Image.new('L', (W2, H2), 0)
    md = ImageDraw.Draw(pill_mask)
    md.rounded_rectangle([X, SY, X + SW, SY + SH], radius=SH // 2, fill=255)
    ld.rounded_rectangle([X, SY, X + SW, SY + SH], radius=SH // 2, fill=ORANGE + (255,))
    # bevel emboss: light top edge, dark bottom edge
    ld.line([X + 24 * SS, SY + 3 * SS, X + SW - 24 * SS, SY + 3 * SS],
            fill=(255, 255, 255, 90), width=3 * SS)
    ld.line([X + 24 * SS, SY + SH - 4 * SS, X + SW - 24 * SS, SY + SH - 4 * SS],
            fill=(0, 0, 0, 70), width=3 * SS)
    # diagonal highlight sweep across the pill, clipped to its shape
    if sweep_t is not None and slot_w > 40:
        hl = Image.new('RGBA', (W2, H2), (0, 0, 0, 0))
        hd = ImageDraw.Draw(hl)
        cx = (X0 - 80 + sweep_t * (slot_w + 160)) * SS
        hd.polygon([(cx - 30 * SS, SY - 10 * SS), (cx + 30 * SS, SY - 10 * SS),
                    (cx - 10 * SS, SY + SH + 10 * SS), (cx - 70 * SS, SY + SH + 10 * SS)],
                   fill=(255, 255, 255, 70))
        tmp = Image.new('RGBA', (W2, H2), (0, 0, 0, 0))
        tmp.paste(hl, (0, 0), pill_mask)
        layer = Image.alpha_composite(layer, tmp)
    for k, (text, _icon) in enumerate(items):
        # item 0 starts IN the slot, item 1 below it; scroll moves all up
        cy = SLOT_Y + SLOT_H // 2 + k * ROW - scroll_px
        # scale: 1.0x in the slot, 0.88x outside, growing/shrinking with proximity
        prox = max(0.0, 1.0 - abs(cy - slot_cy) / ROW)
        scale = 0.88 + 0.12 * prox
        w = pill_width(text)
        # dim version: always drawn (blurred later), bare text, no outline
        dim = draw_item_content(text, (210, 210, 210, 170), scale, w)
        dim2x = dim.resize((dim.width * SS, dim.height * SS), Image.LANCZOS)
        px, py = X0 * SS, int((cy - SLOT_H * scale / 2) * SS)
        blur_layer.paste(dim2x, (px, py), dim2x)
        # white version: same position/scale, clipped to the pill shape
        # (v4.1 fix: text no longer flips white the moment its centre
        # crosses the slot edge — it wipes through the highlight window)
        white = draw_item_content(text, (255, 255, 255, 255), scale, slot_w)
        white2x = white.resize((white.width * SS, white.height * SS), Image.LANCZOS)
        white_layer.paste(white2x, (px, py), white2x)
    blur_layer = blur_layer.filter(ImageFilter.GaussianBlur(2.5 * SS))
    # white text only where it overlaps the red pill
    tmp = Image.new('RGBA', (W2, H2), (0, 0, 0, 0))
    tmp.paste(white_layer, (0, 0), pill_mask)
    out = Image.alpha_composite(blur_layer, layer)
    out = Image.alpha_composite(out, tmp)
    return out.resize((W, H), Image.LANCZOS)

def ease_out(t):
    t = max(0.0, min(1.0, t))
    return 1 - (1 - t) ** 3

def ease_in_out(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)

W_KERJA = pill_width('kerja keras')      # ~312
W_UPGRADE = pill_width('upgrade diri')   # ~396

for i in range(N):
    if i < 32:
        base = bw(typing[i], 'typing')
    elif i < 54:
        base = bw(reading[i - 32], 'reading')
    else:
        base = bw(sil[i - 54], 'sil')
    d = ImageDraw.Draw(base, 'RGBA')
    items = [('kerja keras', None), ('upgrade diri', None)]
    # entry: pill expands f6-f20 (ease-out, as measured); highlight sweeps with it
    # switch: f33-f44, 12 frames ease IN-OUT (v4: 6 frames was too stepped);
    # highlight sweep spans the same 12 frames
    sweep_t = None
    if i < 6:
        slot_w, scroll = 0, 0
    elif i < 21:
        t = (i - 6) / 14
        slot_w = int(36 + (W_KERJA - 36) * ease_out(t))
        scroll = 0
        sweep_t = t
    elif i < 33:
        slot_w, scroll = W_KERJA, 0
    elif i < 45:
        t = ease_in_out((i - 33) / 11)
        slot_w = int(W_KERJA + (W_UPGRADE - W_KERJA) * t)
        scroll = int(ROW * t)
        sweep_t = (i - 33) / 11
    else:
        slot_w, scroll = W_UPGRADE, ROW
    if slot_w > 0:
        layer = draw_list(d, items, scroll, slot_w, sweep_t)
        base.paste(layer, (0, 0), layer)
    # entry flash: f1-f2 white, f3 strong orange wash, f4 fading
    if i in (1, 2):
        base = Image.new('RGB', (W, H), 'white')
    elif i == 3:
        base = Image.blend(base, Image.new('RGB', (W, H), ORANGE), 0.85)
    elif i == 4:
        base = Image.blend(base, Image.new('RGB', (W, H), ORANGE), 0.4)
    base.save(os.path.join(OUT, 'out%03d.jpg' % i), quality=88)

refs = sorted([os.path.join(BASE, '12c-frames', f) for f in os.listdir(os.path.join(BASE, '12c-frames'))
               if f.startswith('f') and f.endswith('.jpg')])
frames = []
for i in range(N):
    ref = Image.open(refs[i]).resize((360, 640))
    reb = Image.open(os.path.join(OUT, 'out%03d.jpg' % i)).resize((360, 640))
    s = Image.new('RGB', (720, 640))
    s.paste(ref, (0, 0)); s.paste(reb, (360, 0))
    frames.append(s)
frames[0].save(os.path.join(OUT, 'side-by-side.gif'), save_all=True,
               append_images=frames[1:], duration=1000 // 24, loop=0)
print('done', N, 'frames')
