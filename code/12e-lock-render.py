#!/usr/bin/env python3
"""12E->S6 rebuild v2.6, 51 frames @24fps, 720x1280.
Asset: greenscreen v2 (12e-greenscreen-v2.mp4) re-timed. v2.5: rebuild
f0-29 <- video f30-59 (front, 1:1); rebuild f30-50 <- video f60-90
resampled 30->21 frames (turn compressed to the reference's 20-frame
span). Cursor slide f33-39 lands mid-turn, like the reference (turn
f30-50, slide f31-39). v2.6: dialog words fitted to the S6 narration —
right button "Batal" -> "Nggak perlu" (the narration's phrase; the
cursor ends on it, declining "kerja keras"). Z: "kata katanya
disesuaikan narasi, termasuk tombolnya, ga harus yang kanan itu tombol
batal". Title "Kerja keras" + subtitle "Kamu tidak bisa
membatalkannya" kept (the risky action + the reference's warning).
v3/v4 regenerations both overshot the turn (near-profile, not 3/4)
and turned back to front at ~f60 — the timeline prompt fixed timing
but not angle or hold. v2's window has the correct 3/4 turn (both
eyes visible, weighing); its own camera push-in (~19% over video
f30-90) supplies the growth, so the render scale is CONSTANT 0.85.
Measured motion (MEASURE-12E.md + own verification):
- Dialog pops in as a small blurred smear low (x141-579, y540-740 at f0),
  scales up + rises to settled box (x47-674, y200-480) over 30 frames,
  quintic ease-out, blur only f0-f2. Drawn BEHIND the figure (head covers it during entry).
- Figure (chroma-keyed greenscreen video) scale 0.85 constant, anchored
  at the face (canvas 343,609 == asset 360,260). Head ~6% small vs ref;
  hands sit below the frame edge in this framing (ref shows them only
  f0-f5 at the bottom edge, then they sink out — same end state).
- Cursor: absent f0-f5; enters (614,494) at f6, LINEAR snap to
  Confirm tip (330,436) by f12; dead-still hover f12-f32; slides to
  Cancel tip (500,420) f33-f39 (ease-in-out); dead-still hover f40-f50.
  NO click anywhere (button luminance flat all 51 frames).
- Hovered button gets a thin orange ring just inside its edge
  (Confirm from f12, Cancel from f33).
- Dialog fill is brand orange #C2452D (Z approved; still v1 was red).
- Coords below are 720x1280 unless noted.
"""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 720, 1280
N = 51
OUT = os.path.join(os.environ.get('KATALOG_REPO') or os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'output','12e')
os.makedirs(OUT,exist_ok=True)
REPO=os.environ.get('KATALOG_REPO') or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT_DIR = os.path.join(REPO,'fonts')+'/'
BOLD = ImageFont.truetype(FONT_DIR + 'OverusedGrotesk-Bold.ttf', 50)
ROMAN = ImageFont.truetype(FONT_DIR + 'OverusedGrotesk-Roman.ttf', 38)
MED = ImageFont.truetype(FONT_DIR + 'OverusedGrotesk-Medium.ttf', 40)
SMALL = ImageFont.truetype(FONT_DIR + 'OverusedGrotesk-Medium.ttf', 22)

ORANGE = (194, 69, 45)
DARK = (26, 26, 26)
GRID = (226, 220, 224)


def ease_out(t):
    # quintic ease-out: matches the measured dialog top-edge deltas
    # (-28,-23,-19,-16,-13,-11... px/frame at 360-wide) over 30 frames
    return 1 - (1 - t) ** 5


def ease_in_out(t):
    return t * t * (3 - 2 * t)


def lerp(a, b, t):
    return a + (b - a) * t


# ---------- background: white grid card (static) ----------
def make_bg():
    img = Image.new('RGB', (W, H), (252, 252, 252))
    d = ImageDraw.Draw(img)
    for x in (35, 262, 456, 675):
        d.line([(x, 0), (x, H)], fill=GRID, width=2)
    for y in (85, 295, 505, 715, 925, 1135):
        d.line([(0, y), (W, y)], fill=GRID, width=2)
    # corner brackets
    BR = (40, 40, 40)
    for (x0, y0, sx, sy) in [(36, 64, 1, 1), (684, 64, -1, 1),
                             (36, 1216, 1, -1), (684, 1216, -1, -1)]:
        d.line([(x0, y0), (x0 + 50 * sx, y0)], fill=BR, width=3)
        d.line([(x0, y0), (x0, y0 + 50 * sy)], fill=BR, width=3)
    # barcode, top-right
    rng = np.random.default_rng(7)
    x = 668
    while x < 688:
        wdt = int(rng.integers(1, 3))
        if rng.random() < 0.7:
            d.rectangle([x, 88, x + wdt, 88 + 88], fill=(30, 30, 30))
        x += wdt + int(rng.integers(1, 3))
    return img.convert('RGBA')


def make_label():
    """BODY2.MP4 vertical label, drawn AFTER the figure so the blazer
    cannot cover it (reference keeps it readable at the left edge)."""
    lbl = Image.new('RGBA', (200, 30), (0, 0, 0, 0))
    ld = ImageDraw.Draw(lbl)
    ld.text((0, 0), 'BODY2.MP4', font=SMALL, fill=(200, 0, 20, 255))
    return lbl.rotate(90, expand=True)


# ---------- dialog drawn once at settled size, then scaled per frame ----------
def make_dialog(hover):
    """hover: 'confirm' | 'cancel' | None. Layer is 627x280 + shadow margin."""
    lw, lh = 627 + 40, 280 + 40
    lay = Image.new('RGBA', (lw, lh), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    # soft shadow (offset +12)
    sh = Image.new('RGBA', (lw, lh), (0, 0, 0, 0))
    sd = ImageDraw.Draw(sh)
    sd.rounded_rectangle([20, 20 + 12, 20 + 627, 20 + 280 + 12], radius=36,
                         fill=(0, 0, 0, 60))
    sh = sh.filter(ImageFilter.GaussianBlur(10))
    lay = Image.alpha_composite(lay, sh)
    d = ImageDraw.Draw(lay)
    d.rounded_rectangle([20, 20, 20 + 627, 20 + 280], radius=36, fill=ORANGE + (255,))
    # subtle vertical gradient: lighter top
    grad = Image.new('RGBA', (627, 280), (0, 0, 0, 0))
    gd = ImageDraw.Draw(grad)
    for yy in range(140):
        a = int(46 * (1 - yy / 140))
        gd.line([(0, yy), (627, yy)], fill=(255, 150, 120, a))
    mask = Image.new('L', (627, 280), 0)
    md = ImageDraw.Draw(mask)
    md.rounded_rectangle([0, 0, 627, 280], radius=36, fill=255)
    tmp = Image.new('RGBA', (627, 280), (0, 0, 0, 0))
    tmp.paste(grad, (0, 0), mask)
    lay.alpha_composite(tmp, (20, 20))
    d = ImageDraw.Draw(lay)
    # v2.2: dialog text adapted to the S6 narration (Z: "sesuaikan dengan
    # narasiku") — the risky action is "kerja keras", cursor declines it.
    d.text((88 - 47 + 20, 232 - 200 + 20), 'Kerja keras', font=BOLD,
           fill=(255, 255, 255))
    d.text((88 - 47 + 20, 302 - 200 + 20), 'Kamu tidak bisa membatalkannya',
           font=ROMAN, fill=(255, 255, 255))
    # buttons y379-454 -> layer coords
    d.rounded_rectangle([83 - 47 + 20, 379 - 200 + 20, 357 - 47 + 20, 454 - 200 + 20],
                        radius=38, fill=(255, 255, 255))
    d.rounded_rectangle([373 - 47 + 20, 379 - 200 + 20, 647 - 47 + 20, 454 - 200 + 20],
                        radius=38, fill=(255, 255, 255))
    # hover ring just inside the hovered button
    if hover == 'confirm':
        d.rounded_rectangle([89 - 47 + 20, 385 - 200 + 20, 351 - 47 + 20, 448 - 200 + 20],
                            radius=33, outline=ORANGE + (255,), width=3)
    elif hover == 'cancel':
        d.rounded_rectangle([379 - 47 + 20, 385 - 200 + 20, 641 - 47 + 20, 448 - 200 + 20],
                            radius=33, outline=ORANGE + (255,), width=3)
    for txt, cx, col in (('Lanjutkan', 220, DARK), ('Nggak perlu', 510, ORANGE)):
        bb = d.textbbox((0, 0), txt, font=MED)
        tw, th = bb[2] - bb[0], bb[3] - bb[1]
        d.text((cx - 47 + 20 - tw / 2, 416 - 200 + 20 - th / 2 - bb[1]), txt,
               font=MED, fill=col)
    return lay


DIALOG_SETTLED = (47, 200, 674, 480)   # x0, y0, x1, y1
# measured dialog bbox per frame (360x640), largest red component;
# f26-29, f31-34, f36-39, f41-49 linearly interpolated between measured frames
DIALOG_BOX_MEASURED = {
0: (70, 290, 266, 369), 1: (66, 293, 238, 342), 2: (63, 297, 215, 321),
3: (60, 300, 196, 304), 4: (57, 303, 180, 290), 5: (54, 306, 167, 279),
6: (51, 309, 156, 270), 7: (49, 311, 147, 263), 8: (47, 313, 140, 257),
9: (44, 316, 134, 253), 10: (42, 317, 130, 250), 11: (40, 319, 127, 249),
12: (39, 321, 124, 248), 13: (37, 323, 122, 247), 14: (35, 324, 120, 247),
15: (34, 326, 118, 246), 16: (33, 327, 116, 245), 17: (32, 328, 114, 244),
18: (31, 330, 113, 245), 19: (29, 331, 112, 244), 20: (29, 332, 110, 243),
21: (28, 333, 109, 243), 22: (27, 333, 108, 242), 23: (26, 334, 107, 241),
24: (26, 335, 106, 241), 25: (25, 335, 105, 240), 30: (23, 337, 102, 239),
35: (23, 338, 102, 239), 40: (23, 338, 102, 239), 50: (23, 338, 102, 239),
}
def _interp_box(i):
    if i in DIALOG_BOX_MEASURED:
        return DIALOG_BOX_MEASURED[i]
    lo = max(k for k in DIALOG_BOX_MEASURED if k < i)
    hi = min(k for k in DIALOG_BOX_MEASURED if k > i)
    t = (i - lo) / (hi - lo)
    a, b = DIALOG_BOX_MEASURED[lo], DIALOG_BOX_MEASURED[hi]
    return tuple(int(round(a[j] + (b[j] - a[j]) * t)) for j in range(4))


DIALOG_ENTRY = (141, 540, 579, 740)    # f0 smear


def dialog_box(i):
    # v2.1: the dialog box IS the measured reference bbox per frame
    # (interpolated where unmeasured). The reference keeps creeping until
    # ~f33 (top 110 at f20, 102 at f33); any ease-out curve settles too
    # early and leaves the top rows frozen f20-f33. Blur only f0-f2.
    x0, x1, y0, y1 = _interp_box(i)
    blur = (6, 4, 2, 0)[i] if i < 4 else 0
    return (x0 * 2, y0 * 2, x1 * 2, y1 * 2), blur


# ---------- chroma key (green screen) with real despill ----------
def key_frame(path):
    a = np.asarray(Image.open(path).convert('RGB')).astype(int)
    r, g, b = a[:, :, 0], a[:, :, 1], a[:, :, 2]
    green = (g > 100) & ((g - r) > 40) & ((g - b) > 30)
    alpha = np.where(green, 0, 255).astype(np.uint8)
    # despill: clamp green to max(r,b) on kept pixels (no slack)
    g2 = np.minimum(g, np.maximum(r, b))
    rgb = np.stack([r, g2, b], axis=2).astype(np.uint8)
    # erode the mask 1px to kill the green halo, then soften
    alpha_img = Image.fromarray(alpha)
    alpha_img = alpha_img.filter(ImageFilter.MinFilter(3))
    alpha_img = alpha_img.filter(ImageFilter.GaussianBlur(1.0))
    rgba = Image.merge('RGBA', (*[Image.fromarray(rgb[:, :, j]) for j in range(3)],
                                alpha_img))
    return rgba


# ---------- cursor ----------
def make_cursor():
    c = Image.new('RGBA', (60, 60), (0, 0, 0, 0))
    cd = ImageDraw.Draw(c)
    pts = [(8, 2), (8, 44), (20, 34), (26, 48), (33, 45), (27, 31), (40, 30)]
    cd.polygon(pts, fill=(255, 255, 255, 255), outline=(30, 30, 30, 255))
    return c


CURSOR = make_cursor()
# cursor tip waypoints, 720x1280 coords (measured x2 from 360-wide frames).
# v2: the reference cursor SNAPS — linear glide from the right to Confirm
# in 6 frames (f6-f12), then DEAD STILL (v1's slow 12-frame ease-out glide
# + sine wobble read as lazy/shaking).
CURSOR_IN = (614, 494)
CONFIRM_TIP = (330, 436)  # v2.2: raised 20px per Z
CANCEL_TIP = (500, 420)  # v2.2: raised 20px per Z


def cursor_tip(i):
    """Returns (x, y) tip or None."""
    if i < 6:
        return None
    if i < 12:
        t = (i - 6) / 6
        return (lerp(CURSOR_IN[0], CONFIRM_TIP[0], t),
                lerp(CURSOR_IN[1], CONFIRM_TIP[1], t))
    if i < 33:
        return CONFIRM_TIP
    if i < 40:
        t = ease_in_out((i - 33) / 6)
        return (lerp(CONFIRM_TIP[0], CANCEL_TIP[0], t),
                lerp(CONFIRM_TIP[1], CANCEL_TIP[1], t))
    return CANCEL_TIP


def hover_state(i):
    if i < 33:
        return 'confirm' if i >= 12 else None
    return 'cancel'


BG = make_bg()
LABEL = make_label()
DLG_CONFIRM = make_dialog('confirm')
DLG_CANCEL = make_dialog('cancel')
DLG_NONE = make_dialog(None)

# figure anchor: face centre, canvas (343, 659) == asset (360, 260)
# (v2 window f48: face centre ~x360, y260 at 720. v2.3a: canvas y raised
# 609 -> 659 — the v2 head is proportionally taller above the face than
# the reference head, so at y609 the hair covered the dialog buttons;
# +50px puts the head top just below the dialog like the reference,
# face centre ~10px low, within tolerance.)
ANCHOR_CANVAS = (343, 659)
ANCHOR_ASSET = (360, 260)

for i in range(N):
    frame = BG.copy()
    # --- dialog (behind figure) ---
    (x0, y0, x1, y1), blur = dialog_box(i)
    dlg = {'confirm': DLG_CONFIRM, 'cancel': DLG_CANCEL, None: DLG_NONE}[hover_state(i)]
    dw, dh = x1 - x0, y1 - y0
    dlg_r = dlg.resize((int(dw * (667 / 627)), int(dh * (320 / 280))), Image.LANCZOS)
    if blur > 0.3:
        dlg_r = dlg_r.filter(ImageFilter.GaussianBlur(blur))
    # layer is 667x320 incl. shadow margin; paste so the box lands at (x0,y0)
    frame.alpha_composite(dlg_r, (int(x0 - 20 * (dw / 627)), int(y0 - 20 * (dh / 280))))
    # --- figure ---
    # v2.3: CONSTANT scale 0.85. The v2 video's own push-in (~16% over the
    # 51-frame window) supplies the growth the reference has (shoulders
    # 250->296); adding the old 0.845->1.0 render scale on top would
    # double it to ~37%.
    s = 0.85
    fig = key_frame(os.path.join(REPO,'assets','12e',f'asset{i + 1:03d}.jpg'))
    fig = fig.resize((int(720 * s), int(1280 * s)), Image.LANCZOS)
    px = int(ANCHOR_CANVAS[0] - ANCHOR_ASSET[0] * s)
    py = int(ANCHOR_CANVAS[1] - ANCHOR_ASSET[1] * s)
    frame.alpha_composite(fig, (px, py))
    # --- BODY2.MP4 label on top (kept readable) ---
    frame.alpha_composite(LABEL, (28, 1040))
    # --- cursor ---
    tip = cursor_tip(i)
    if tip is not None:
        frame.alpha_composite(CURSOR, (int(tip[0] - 8), int(tip[1] - 2)))
    frame.convert('RGB').save(f'{OUT}/out{i:03d}.jpg', quality=90)
    print(f'f{i} done', flush=True)
print('done', N, 'frames')
