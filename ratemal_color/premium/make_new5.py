#!/usr/bin/env python3
"""Premium 'Rate mal' Alltags-Shorts: Energydrink, zu wenig trinken, Handy im Bett, 10.000 Schritte.

Usage: python3 make_new5.py [--stills] [--hd] [name ...]   names: energy, wasser, handy, schritte
"""
import math
import os
import random
import sys
from functools import lru_cache

from PIL import Image, ImageChops, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
ARGS = sys.argv[1:]
import make_new4 as M4  # noqa: E402
import make_new3 as M3  # noqa: E402
import make_new2 as M2  # noqa: E402
import make_new as N  # noqa: E402
import make_hq as H  # noqa: E402
import fx  # noqa: E402
from fx import E as BX, P, place  # noqa: E402

E = H.E
text, ease_out, ease_io, back_out, prog = H.text, H.ease_out, H.ease_io, H.back_out, H.prog
FONT_XB = H.FONT_XB
W, H_ = H.W, H.H
YELLOW, WHITE, GREEN, NAVY = H.YELLOW, H.WHITE, H.GREEN, H.NAVY
CX, CY, PW, PH, PX0, PY0 = H.CX, H.CY, H.PW, H.PH, H.PX0, H.PY0
W_, card, put_panel, layer, pill, qmark, cap, label, badge = H.W_, H.card, H.put_panel, H.layer, H.pill, H.qmark, \
    H.cap, H.label, H.badge
spline, poly_mask, clip, noise_tex, glow_dot = H.spline, H.poly_mask, H.clip, H.noise_tex, H.glow_dot
fade, pulse, overlay = M2.fade, N.pulse, M4.overlay


def CAP(name, i, t):
    return SCRIPTS[name][i], t, HL[name][i]


def SEG():
    return H.M.SEG


def glow_bg(col, a=70, cy=0.5):
    lay = layer()
    lay.alpha_composite(fx.rad(PW, PH, PW / 2, PH * cy, PW * 0.6, [(0, col + (a,)), (1, col + (0,))]))
    return lay


# ================================================================== ENERGYDRINK
@lru_cache(None)
def can_sprite():
    w, h = 240, 440
    m = fx.mask(w, h, lambda d, k: (d.rounded_rectangle(BX((30, 40, 210, 420), k), int(26 * k), fill=255),
                                    d.ellipse(BX((40, 20, 200, 60), k), fill=255)))
    body = fx.lin(w, h, [(0, (30, 40, 90)), (0.2, (60, 80, 160)), (0.45, (140, 170, 240)), (0.6, (60, 80, 160)),
                         (1, (20, 25, 60))], 0)
    d = ImageDraw.Draw(body)
    d.polygon([(132, 120), (90, 230), (122, 230), (104, 330), (160, 200), (128, 200), (150, 120)],
              fill=(255, 220, 60, 255))
    d.rectangle((30, 360, 210, 378), fill=(255, 220, 60, 255))
    c = fx.shaded(m, body, depth=0.06, hi_a=0.5)
    top = fx.mask(w, h, lambda d2, k: d2.ellipse(BX((40, 20, 200, 60), k), fill=255))
    c = Image.alpha_composite(c, fx.shaded(top, fx.lin(w, h, [(0, (240, 240, 250)), (1, (160, 165, 180))]), depth=0.3))
    d = ImageDraw.Draw(c)
    d.rounded_rectangle((100, 30, 140, 46), 6, outline=(120, 120, 135, 255), width=3)
    d.rounded_rectangle((52, 80, 66, 400), 7, fill=(255, 255, 255, 80))
    return fx.drop_shadow(c, dy=14, blur=16, alpha=0.45)


@lru_cache(None)
def sugar_cube():
    s = 90
    lay = layer(s, s)
    d = ImageDraw.Draw(lay)
    top = [(45, 8), (82, 26), (45, 44), (8, 26)]
    left = [(8, 26), (45, 44), (45, 86), (8, 66)]
    right = [(45, 44), (82, 26), (82, 66), (45, 86)]
    for pts, c in ((top, (255, 255, 255)), (left, (225, 228, 238)), (right, (200, 205, 220))):
        d.polygon(pts, fill=c + (255,), outline=(180, 185, 200, 255))
    r = random.Random(1)
    for _ in range(40):
        x, y = r.uniform(12, 78), r.uniform(12, 80)
        d.point((x, y), fill=(170, 175, 190, 255))
    return fx.drop_shadow(lay, dy=6, blur=6, alpha=0.35)


def en_hook(img, t, gt, d):
    E.brand(img, t, gt, y=300)
    card(img)
    put_panel(img, glow_bg((120, 170, 255), 90, 0.55))
    place(img, can_sprite(), CX - 60, CY + 30, rot=6 * math.sin(gt * 1.5))
    H.sparkles(img, gt, 3, (PX0 + 100, PY0 + 60, PX0 + PW - 100, PY0 + PH - 60), n=14, col=(255, 230, 120))
    qmark(img, t, gt, 900, 560)
    cap(img, *CAP("energy", 0, t))


def en_c1(img, t, gt, d):
    pill(img, "≈ 80 MG KOFFEIN", 420, YELLOW, fade(t, 0.2, 0.3))
    card(img)
    put_panel(img, glow_bg((255, 200, 120), 60))
    place(img, can_sprite(), CX - 220, CY + 20, scale=0.9)
    tk = W_("Kaffee", fallback=3.5) - 0.5
    a = fade(t, tk)
    text(img, "=", 120, CX, CY, fill=WHITE, stroke=8, sfill=NAVY, alpha=a)
    place(img, H.mug_sprite(), CX + 230, CY + 40, scale=1.0 * (0.6 + 0.4 * back_out(a)), alpha=a)
    H.steam(img, CX + 215, CY - 50, gt, a=a)
    text(img, "80 mg", 46, CX - 220, CY + 290, fill=YELLOW, stroke=6, sfill=NAVY, path=FONT_XB, alpha=fade(t, 0.6))
    text(img, "≈ 80 mg", 46, CX + 230, CY + 290, fill=YELLOW, stroke=6, sfill=NAVY, path=FONT_XB, alpha=a)
    cap(img, *CAP("energy", 1, t))


def en_c2(img, t, gt, d):
    pill(img, "IM GEHIRN", 420, (190, 170, 255), fade(t, 0.2, 0.3))
    card(img)
    put_panel(img, glow_bg((255, 160, 200), 60))
    place(img, H.brain_sprite(), CX, CY - 30, scale=1.0)
    tb = W_("blockiert", fallback=2.0) - 0.3
    k = fade(t, tb)
    ov = overlay()
    dd = ImageDraw.Draw(ov)
    r = random.Random(4)
    for i in range(12):
        q = (gt * 0.5 + i / 12) % 1
        x = CX - 330 + 660 * q
        y = CY - 30 + r.uniform(-140, 140)
        if k > 0.5 and abs(x - CX) < 60:
            continue
        a = 1.0 if x < CX or k < 0.5 else 0.0
        if a:
            dd.ellipse((x - 14, y - 14, x + 14, y + 14), fill=(150, 130, 230, 200))
    if k > 0.02:
        dd.rounded_rectangle((CX - 30, CY - 220, CX + 30, CY + 160), 26, fill=(255, 200, 60, int(220 * k)))
    img.alpha_composite(ov)
    text(img, "Zzz", 50, CX - 280, CY - 230, fill=(200, 190, 255), stroke=5, sfill=NAVY, path=FONT_XB,
         alpha=1 - 0.7 * k)
    label(img, "KOFFEIN BLOCKIERT", PX0 + 690, PY0 + 600, CX + 20, CY + 100, col=YELLOW, a=k)
    tw = W_("wach", fallback=5.0) - 0.3
    badge(img, "warm", PX0 + PW - 110, PY0 + 100, fade(t, tw), r=50)
    text(img, "WACH", 34, PX0 + PW - 110, PY0 + 190, fill=WHITE, stroke=5, sfill=NAVY, path=FONT_XB, alpha=fade(t, tw))
    cap(img, *CAP("energy", 2, t))


def en_c3(img, t, gt, d):
    pill(img, "≈ 27 G ZUCKER", 420, (255, 230, 200), fade(t, 0.2, 0.3))
    card(img)
    put_panel(img, glow_bg((255, 220, 180), 60))
    place(img, can_sprite(), PX0 + 160, CY + 20, scale=0.8)
    tw = W_("Würfel", fallback=3.5) - 1.2
    for i in range(9):
        p = ease_out(prog(t, tw + i * 0.12, 0.3))
        if p <= 0.02:
            continue
        x = CX + 30 + (i % 3) * 120
        y = CY - 140 + (i // 3) * 120 - 40 * (1 - p)
        place(img, sugar_cube(), x, y, scale=1.1, alpha=p)
    text(img, "9 Würfel", 56, CX + 150, CY + 250, fill=YELLOW, stroke=7, sfill=NAVY, path=FONT_XB,
         alpha=fade(t, tw + 1.2))
    cap(img, *CAP("energy", 3, t))


def en_c4(img, t, gt, d):
    pill(img, "HALBWERTSZEIT ≈ 5 H", 420, (190, 170, 255), fade(t, 0.2, 0.3))
    card(img)
    put_panel(img, M3.space_base(10, (60, 40, 120)).copy())
    tf = W_("fünf", fallback=1.0) - 0.3
    k = ease_io(prog(t, tf, 1.6))
    M3.clock(img, PX0 + 200, CY - 60, k * 5 * 2 * math.pi, a=fade(t, 0.3))
    text(img, f"+{int(round(5 * k))} h", 50, PX0 + 200, CY + 110, fill=WHITE, stroke=6, sfill=NAVY, path=FONT_XB,
         alpha=fade(t, tf))
    # caffeine bar halves
    x, y = CX + 160, CY - 60
    ov = overlay()
    dd = ImageDraw.Draw(ov)
    dd.rounded_rectangle((x - 60, y - 200, x + 60, y + 200), 30, fill=(14, 10, 34, 210), outline=(255, 255, 255, 140),
                         width=4)
    hgt = 380 * (1 - 0.5 * k)
    dd.rounded_rectangle((x - 46, y + 186 - hgt, x + 46, y + 186), 22, fill=(255, 200, 60, 255))
    img.alpha_composite(ov)
    text(img, f"{int(round(100 - 50 * k))} %", 44, x, y + 250, fill=YELLOW, stroke=6, sfill=NAVY, path=FONT_XB)
    tb = W_("schlechter", fallback=5.0) - 0.4
    a = fade(t, tb)
    place(img, M3.moon(False), PX0 + PW - 90, PY0 + 90, scale=1.3, alpha=a)
    text(img, "😴" if False else "Zzz?", 40, PX0 + PW - 90, PY0 + 170, fill=(200, 190, 255), stroke=5, sfill=NAVY,
         path=FONT_XB, alpha=a)
    cap(img, *CAP("energy", 4, t))


# ================================================================== ZU WENIG TRINKEN
BODY = [(150, 0), (190, 10), (205, 60), (190, 110), (260, 130), (300, 200), (320, 330), (290, 340), (270, 230),
        (250, 330), (260, 520), (230, 700), (190, 700), (175, 500), (160, 500), (145, 700), (105, 700), (75, 520),
        (85, 330), (65, 230), (45, 340), (15, 330), (35, 200), (75, 130), (145, 110), (125, 60), (130, 10)]


@lru_cache(None)
def body_mask():
    return poly_mask(340, 720, BODY, 5)


def body_water(img, x, y, level, gt, scale=0.8):
    w, h = 340, 720
    m = body_mask()
    lay = layer(w, h)
    lay.alpha_composite(fx.apply_mask(Image.new("RGBA", (w, h), (255, 255, 255, 50)), m))
    wl = h - h * level
    wave = [(xx, wl + 8 * math.sin(xx * 0.05 + gt * 3)) for xx in range(0, w + 10, 10)]
    wm = fx.mask(w, h, lambda d, k: d.polygon(P(wave + [(w, h), (0, h)], k), fill=255))
    water = fx.lin(w, h, [(0, (120, 200, 255)), (1, (30, 100, 210))])
    lay.alpha_composite(fx.apply_mask(water, ImageChops.multiply(wm, m)))
    ring = ImageChops.subtract(m.filter(ImageFilter.MaxFilter(7)), m)
    ol = Image.new("RGBA", (w, h), (255, 255, 255, 0))
    ol.putalpha(ring)
    lay.alpha_composite(ol)
    place(img, lay, x, y, scale=scale)


@lru_cache(None)
def water_glass():
    w, h = 200, 280
    g = fx.mask(w, h, lambda d, k: d.polygon(P([(20, 10), (180, 10), (160, 270), (40, 270)], k), fill=255))
    wa = fx.mask(w, h, lambda d, k: d.polygon(P([(30, 70), (170, 70), (158, 264), (42, 264)], k), fill=255))
    out = fx.apply_mask(fx.lin(w, h, [(0, (240, 250, 255, 90)), (1, (210, 230, 250, 120))], 0), g)
    out = Image.alpha_composite(out, fx.apply_mask(fx.lin(w, h, [(0, (150, 210, 255, 220)), (1, (60, 140, 230, 240))]),
                                                   wa))
    d = ImageDraw.Draw(out)
    d.line((20, 10, 40, 270), fill=(255, 255, 255, 220), width=4)
    d.line((180, 10, 160, 270), fill=(255, 255, 255, 220), width=4)
    d.line((44, 30, 56, 250), fill=(255, 255, 255, 140), width=8)
    return fx.drop_shadow(out, dy=10, blur=12, alpha=0.35)


def ws_hook(img, t, gt, d):
    E.brand(img, t, gt, y=300)
    card(img)
    put_panel(img, glow_bg((150, 210, 255), 80))
    lvl = 0.6 - 0.15 * ease_io(prog(t, 0.8, 2.0))
    body_water(img, CX - 120, CY + 10, lvl, gt, 0.85)
    place(img, water_glass(), CX + 220, CY + 140, scale=0.9)
    qmark(img, t, gt, 900, 560)
    cap(img, *CAP("wasser", 0, t))


def ws_c1(img, t, gt, d):
    pill(img, "ÜBER 50 % WASSER", 420, (150, 210, 255), fade(t, 0.2, 0.3))
    card(img)
    put_panel(img, glow_bg((150, 210, 255), 70))
    k = ease_io(prog(t, 0.4, 1.6))
    body_water(img, CX - 100, CY + 10, 0.6 * k, gt, 0.85)
    text(img, f"{int(60 * k)} %", 90, CX + 230, CY - 40, fill=(150, 210, 255), stroke=8, sfill=NAVY, path=FONT_XB,
         alpha=fade(t, 0.4))
    text(img, "Wasser", 40, CX + 230, CY + 50, fill=WHITE, stroke=5, sfill=NAVY, path=FONT_XB, alpha=fade(t, 0.4))
    cap(img, *CAP("wasser", 1, t))


def ws_c2(img, t, gt, d):
    pill(img, "SCHON −2 %", 420, (255, 140, 120), fade(t, 0.2, 0.3))
    card(img)
    put_panel(img, glow_bg((255, 160, 200), 60))
    place(img, H.brain_sprite(), CX, CY - 20, scale=0.95)
    tk = W_("konzentrieren", fallback=2.0) - 0.4
    a = fade(t, tk)
    ov = overlay()
    dd = ImageDraw.Draw(ov)
    for i in range(3):
        q = (gt * 0.6 + i / 3) % 1
        rr = 40 + 120 * q
        dd.ellipse((CX - 200 - rr, CY - 140 - rr * 0.6, CX - 200 + rr, CY - 140 + rr * 0.6),
                   outline=(255, 255, 255, int(120 * a * (1 - q))), width=4)
    img.alpha_composite(ov)
    text(img, "???", 60, CX - 200, CY - 140, fill=WHITE, stroke=6, sfill=NAVY, path=FONT_XB, alpha=a)
    th = W_("Kopfschmerzen", fallback=4.5) - 0.3
    if t > th:
        ah = fade(t, th)
        for (x, y, r, s) in ((CX + 180, CY - 220, 14, 0.9), (CX + 260, CY - 120, -10, 0.7)):
            place(img, H.bolt_sprite((255, 90, 80)), x, y, scale=s * (1 + 0.06 * math.sin(gt * 9)), rot=r, alpha=ah)
    cap(img, *CAP("wasser", 2, t))


def ws_c3(img, t, gt, d):
    pill(img, "HERZ ARBEITET MEHR", 420, (255, 140, 140), fade(t, 0.2, 0.3), size=38)
    card(img)
    lay = layer()
    lay.alpha_composite(fx.lin(PW, PH, [(0, (120, 20, 40)), (1, (70, 10, 25))]))
    d2 = ImageDraw.Draw(lay)
    d2.rounded_rectangle((-20, 200, PW + 20, 460), 120, fill=(170, 30, 50, 255))
    r = random.Random(3)
    thick = fade(t, 0.5, 1.2)
    sp = 1 - 0.5 * thick
    for i in range(30):
        q = (gt * 0.15 * sp + i / 30) % 1
        x = q * (PW + 80) - 40
        y = 330 + r.uniform(-90, 90)
        d2.ellipse((x - 22, y - 13, x + 22, y + 13), fill=(240, 70, 80, 255), outline=(150, 20, 40, 255), width=2)
    put_panel(img, lay)
    th = W_("Herz", fallback=2.0) - 0.3
    beat = pulse((gt * 1.8) % 1, 0.0, 0.08, 0.25)
    place(img, E.heart_sprite(160, beat=beat) if hasattr(E, "heart_sprite") else None, CX + 300, CY - 230,
          alpha=fade(t, th))
    text(img, "♥♥♥" if False else "SCHNELLER", 34, CX + 300, CY - 120, fill=WHITE, stroke=5, sfill=NAVY,
         path=FONT_XB, alpha=fade(t, th))
    label(img, "BLUT", PX0 + 140, PY0 + 100, PX0 + 220, PY0 + 300, col=(255, 150, 150), a=fade(t, 0.5))
    cap(img, *CAP("wasser", 3, t))


def ws_c4(img, t, gt, d):
    pill(img, "DER URIN-TEST", 420, YELLOW, fade(t, 0.2, 0.3))
    card(img)
    put_panel(img, glow_bg((255, 240, 180), 50))
    cols = [(250, 250, 210), (250, 240, 150), (245, 220, 90), (225, 180, 50), (190, 130, 30), (150, 90, 20)]
    th = W_("hellgelb", fallback=2.0) - 0.4
    tdk = W_("dunkel", fallback=4.5) - 0.4
    for i, c in enumerate(cols):
        p = fade(t, 0.3 + i * 0.12)
        x = PX0 + 120 + i * 136
        ov = overlay()
        dd = ImageDraw.Draw(ov)
        dd.rounded_rectangle((x - 54, CY - 160, x + 54, CY + 60), 26, fill=c + (int(255 * p),),
                             outline=(255, 255, 255, int(200 * p)), width=4)
        dd.rounded_rectangle((x - 40, CY - 140, x - 28, CY + 40), 6, fill=(255, 255, 255, int(90 * p)))
        img.alpha_composite(ov)
    for k_, (lab, kind, x, t0) in enumerate((("GENUG", "check", PX0 + 190, th), ("TRINKEN!", "warn", PX0 + 730, tdk))):
        badge(img, kind, x, CY + 140, fade(t, t0), r=46)
        text(img, lab, 34, x, CY + 220, fill=WHITE, stroke=5, sfill=NAVY, path=FONT_XB, alpha=fade(t, t0))
    tg = W_("Glas", fallback=6.0) - 0.4
    place(img, water_glass(), PX0 + PW - 90, PY0 + 110, scale=0.55 * (0.6 + 0.4 * back_out(fade(t, tg))),
          alpha=fade(t, tg))
    cap(img, *CAP("wasser", 4, t))


# ================================================================== HANDY IM BETT
@lru_cache(None)
def bedroom():
    lay = fx.lin(PW, PH, [(0, (20, 22, 60)), (1, (40, 30, 70))])
    d = ImageDraw.Draw(lay)
    d.rounded_rectangle((600, 60, 860, 280), 14, fill=(10, 14, 40, 255), outline=(120, 110, 160, 255), width=10)
    d.line((730, 60, 730, 280), fill=(120, 110, 160, 255), width=8)
    d.line((600, 170, 860, 170), fill=(120, 110, 160, 255), width=8)
    r = random.Random(3)
    for _ in range(20):
        x, y = r.uniform(612, 848), r.uniform(72, 268)
        d.ellipse((x - 1.5, y - 1.5, x + 1.5, y + 1.5), fill=(255, 255, 255, 220))
    place(lay, M3.moon(False), 800, 110, scale=1.0)
    # bed
    frame = fx.mask(PW, PH, lambda dd, k: dd.rounded_rectangle(BX((40, 400, 880, 600), k), int(30 * k), fill=255))
    lay.alpha_composite(fx.shaded(frame, fx.lin(PW, PH, [(0, (130, 90, 70)), (1, (80, 50, 40))]), depth=0.1))
    mat = fx.mask(PW, PH, lambda dd, k: dd.rounded_rectangle(BX((60, 370, 860, 460), k), int(30 * k), fill=255))
    lay.alpha_composite(fx.shaded(mat, fx.lin(PW, PH, [(0, (240, 240, 250)), (1, (200, 205, 225))]), depth=0.2))
    pil_ = fx.mask(PW, PH, lambda dd, k: dd.rounded_rectangle(BX((80, 310, 280, 400), k), int(40 * k), fill=255))
    lay.alpha_composite(fx.shaded(pil_, fx.lin(PW, PH, [(0, (255, 255, 255)), (1, (210, 215, 235))]), depth=0.3))
    return lay


@lru_cache(None)
def sleeper():
    w, h = PW, PH
    lay = layer(w, h)
    hm = fx.mask(w, h, lambda d, k: d.ellipse(BX((150, 270, 250, 370), k), fill=255))
    lay.alpha_composite(fx.shaded(hm, fx.lin(w, h, N.SKIN), depth=0.1))
    hair = fx.mask(w, h, lambda d, k: d.chord(BX((146, 262, 254, 360), k), 150, 330, fill=255))
    lay.alpha_composite(fx.shaded(hair, fx.lin(w, h, [(0, (110, 70, 45)), (1, (50, 30, 20))]), depth=0.2))
    bl = fx.mask(w, h, lambda d, k: d.polygon(P(spline([(230, 360), (420, 330), (620, 340), (860, 360), (860, 460),
                                                        (230, 460)], 8), k), fill=255))
    lay.alpha_composite(fx.shaded(bl, fx.lin(w, h, [(0, (120, 140, 220)), (1, (60, 70, 150))]), depth=0.12, hi_a=0.4))
    d = ImageDraw.Draw(lay)
    for x in range(300, 860, 70):
        d.arc((x - 40, 340, x + 40, 420), 200, 340, fill=(80, 90, 170, 200), width=4)
    return lay


def bed_scene(img, t, gt, phone=1.0, glow=1.0, eyes_open=True):
    lay = bedroom().copy()
    lay.alpha_composite(sleeper())
    d = ImageDraw.Draw(lay)
    if eyes_open:
        for ex in (214, 236):
            d.ellipse((ex - 4, 310, ex + 4, 318), fill=(30, 20, 20, 255))
    else:
        for ex in (214, 236):
            d.arc((ex - 6, 306, ex + 6, 318), 20, 160, fill=(30, 20, 20, 255), width=3)
    if phone > 0.02:
        gl = fx.rad(PW, PH, 300, 300, 260, [(0, (120, 180, 255, int(170 * glow))), (1, (120, 180, 255, 0))])
        lay.alpha_composite(gl)
        d.line((300, 380, 300, 330), fill=(255, 210, 180, 255), width=22)
        d.rounded_rectangle((276, 250, 324, 330), 10, fill=(20, 20, 30, 255))
        d.rounded_rectangle((280, 256, 320, 324), 8, fill=(170, 210, 255, int(255 * glow)))
    put_panel(img, lay)


def hd_hook(img, t, gt, d):
    E.brand(img, t, gt, y=300)
    card(img)
    bed_scene(img, t, gt, glow=0.85 + 0.15 * math.sin(gt * 3))
    text(img, "23:47", 44, PX0 + 730, PY0 + 330, fill=(255, 120, 120), stroke=5, sfill=NAVY, path=FONT_XB)
    qmark(img, t, gt, 900, 560)
    cap(img, *CAP("handy", 0, t))


def hd_c1(img, t, gt, d):
    pill(img, "SCHLAFHORMON MELATONIN", 420, (190, 170, 255), fade(t, 0.2, 0.3), size=36)
    card(img)
    put_panel(img, M3.space_base(11, (60, 40, 120)).copy())
    place(img, H.brain_sprite(), CX - 100, CY - 10, scale=0.85)
    tm = W_("Melatonin", fallback=2.5) - 0.4
    a = fade(t, tm)
    ov = overlay()
    dd = ImageDraw.Draw(ov)
    r = random.Random(5)
    for i in range(18):
        q = (gt * 0.3 + i / 18) % 1
        x = CX - 100 + r.uniform(-150, 150) + 200 * q
        y = CY - 10 + r.uniform(-120, 100) - 120 * q
        glow_dot(dd, x, y, 8, (200, 170, 255), a=a * (1 - q))
    img.alpha_composite(ov)
    tmu = W_("müde", fallback=4.5) - 0.3
    text(img, "Zzz", 70, PX0 + PW - 140, PY0 + 140, fill=(200, 190, 255), stroke=6, sfill=NAVY, path=FONT_XB,
         alpha=fade(t, tmu))
    cap(img, *CAP("handy", 1, t))


def hd_c2(img, t, gt, d):
    pill(img, "BLAUES LICHT", 420, (130, 190, 255), fade(t, 0.2, 0.3))
    card(img)
    put_panel(img, M3.space_base(11, (40, 60, 140)).copy())
    tb = W_("bremst", fallback=2.5) - 0.4
    k = fade(t, tb)
    ov = overlay()
    dd = ImageDraw.Draw(ov)
    px, py = PX0 + 180, CY
    dd.rounded_rectangle((px - 70, py - 130, px + 70, py + 130), 20, fill=(20, 20, 30, 255))
    dd.rounded_rectangle((px - 60, py - 118, px + 60, py + 118), 14, fill=(170, 210, 255, 255))
    for i in range(6):
        y = py - 100 + i * 40
        dd.line((px + 80, y, CX + 120, CY - 100 + i * 40), fill=(130, 190, 255, 120), width=10)
    img.alpha_composite(ov.filter(ImageFilter.GaussianBlur(2)))
    r = random.Random(5)
    ov2 = overlay()
    d2 = ImageDraw.Draw(ov2)
    for i in range(10):
        x, y = CX + 200 + r.uniform(-120, 120), CY + r.uniform(-160, 160)
        glow_dot(d2, x, y, 9, (200, 170, 255), a=1 - 0.75 * k)
        if k > 0.3:
            d2.line((x - 14, y - 14, x + 14, y + 14), fill=(255, 80, 80, int(255 * k)), width=5)
            d2.line((x - 14, y + 14, x + 14, y - 14), fill=(255, 80, 80, int(255 * k)), width=5)
    img.alpha_composite(ov2)
    label(img, "MELATONIN", PX0 + 760, PY0 + 70, CX + 200, CY - 120, col=(200, 170, 255), a=fade(t, 0.5))
    cap(img, *CAP("handy", 2, t))


def hd_c3(img, t, gt, d):
    pill(img, "„ES IST NOCH TAG“", 420, YELLOW, fade(t, 0.2, 0.3))
    card(img)
    tm = W_("Morgen", fallback=4.0) - 0.5
    morning = ease_io(prog(t, tm, 0.8))
    bed_scene(img, t, gt, phone=1 - morning, glow=1.0, eyes_open=True)
    tt = W_("Tag", fallback=1.3) - 0.3
    a = fade(t, tt) * (1 - morning)
    place(img, M2.sun_sprite(), PX0 + 400, PY0 + 150, scale=0.35, alpha=a)
    text(img, "?", 60, PX0 + 470, PY0 + 110, fill=WHITE, stroke=5, sfill=NAVY, alpha=a)
    ts = W_("später", fallback=2.5) - 0.3
    hh = 23 + int(2 * ease_io(prog(t, ts, 1.0)))
    text(img, f"{hh % 24:02d}:47" if morning < 0.5 else "06:30", 44, PX0 + 730, PY0 + 330,
         fill=(255, 120, 120), stroke=5, sfill=NAVY, path=FONT_XB, alpha=fade(t, ts - 0.4))
    if morning > 0.5:
        text(img, "MÜDE…", 50, PX0 + 230, PY0 + 210, fill=WHITE, stroke=6, sfill=NAVY, path=FONT_XB, alpha=morning)
    cap(img, *CAP("handy", 3, t))


def hd_c4(img, t, gt, d):
    pill(img, "DER TRICK", 420, YELLOW, fade(t, 0.2, 0.3))
    card(img)
    tw = W_("weglegen", fallback=3.0) - 0.4
    off = ease_io(prog(t, tw, 0.8))
    bed_scene(img, t, gt, phone=1 - off, glow=1 - off, eyes_open=off < 0.9)
    ts = W_("Stunde", fallback=1.4) - 0.4
    a = fade(t, ts)
    M3.clock(img, PX0 + 760, PY0 + 150, (1 - ease_io(prog(t, ts, 1.0))) * 2 * math.pi * 12, a=a)
    text(img, "− 1 h", 44, PX0 + 760, PY0 + 290, fill=YELLOW, stroke=5, sfill=NAVY, path=FONT_XB, alpha=a)
    if off > 0.9:
        text(img, "Zzz", 60, PX0 + 300, PY0 + 200, fill=(200, 190, 255), stroke=6, sfill=NAVY, path=FONT_XB,
             alpha=fade(t, tw + 0.8))
        badge(img, "check", PX0 + 120, PY0 + 100, fade(t, tw + 0.9), r=44)
    cap(img, *CAP("handy", 4, t))


# ================================================================== 10.000 SCHRITTE
@lru_cache(None)
def pedometer():
    w, h = 300, 380
    m = fx.mask(w, h, lambda d, k: d.ellipse(BX((20, 20, 280, 360), k), fill=255))
    b = fx.shaded(m, fx.lin(w, h, [(0, (255, 120, 110)), (1, (190, 40, 50))]), depth=0.08, hi_a=0.5)
    sm = fx.mask(w, h, lambda d, k: d.rounded_rectangle(BX((60, 110, 240, 200), k), int(14 * k), fill=255))
    b = Image.alpha_composite(b, fx.shaded(sm, fx.lin(w, h, [(0, (190, 220, 170)), (1, (140, 170, 120))]), depth=0.2))
    d = ImageDraw.Draw(b)
    d.ellipse((120, 250, 180, 310), fill=(240, 240, 250, 255), outline=(120, 120, 140, 255), width=4)
    d.rounded_rectangle((110, 0, 190, 30), 10, fill=(80, 80, 95, 255))
    return fx.drop_shadow(b, dy=12, blur=14)


def steps_path(img, t, gt, k, a=1.0):
    for i in range(int(14 * k)):
        x = PX0 + 120 + i * 50
        y = PY0 + PH - 120 - i * 28 + (20 if i % 2 else -20)
        place(img, N.footprint(), x, y, rot=-55 + (10 if i % 2 else -10), scale=0.85, alpha=a)


def st_hook(img, t, gt, d):
    E.brand(img, t, gt, y=300)
    card(img)
    put_panel(img, glow_bg((140, 255, 200), 70))
    steps_path(img, t, gt, ((t * 0.35) % 1.0))
    place(img, pedometer(), CX + 220, CY - 60, scale=0.7, rot=6 * math.sin(gt * 1.5))
    text(img, f"{int(10000 * min(1, t / 3.0)):05d}", 40, CX + 220, CY - 78, fill=(40, 60, 30), path=FONT_XB)
    qmark(img, t, gt, 180, 600, rot=-10)
    cap(img, *CAP("schritte", 0, t))


def st_c1(img, t, gt, d):
    pill(img, "JAPAN, 1965", 420, (255, 200, 140), fade(t, 0.2, 0.3))
    card(img)
    put_panel(img, glow_bg((255, 200, 160), 60))
    place(img, pedometer(), CX - 150, CY + 10, rot=4 * math.sin(gt))
    n = int(10000 * ease_io(prog(t, 0.4, 1.8)))
    text(img, f"{n:05d}", 54, CX - 150, CY - 15, fill=(40, 60, 30), path=FONT_XB)
    tw = W_("Werbung", fallback=2.5) - 0.4
    a = fade(t, tw)
    ov = overlay()
    dd = ImageDraw.Draw(ov)
    dd.rounded_rectangle((CX + 70, CY - 180, CX + 400, CY + 40), 30, fill=(255, 255, 255, int(235 * a)))
    dd.polygon([(CX + 90, CY + 20), (CX + 40, CY + 80), (CX + 140, CY + 40)], fill=(255, 255, 255, int(235 * a)))
    img.alpha_composite(ov)
    text(img, "WERBUNG", 44, CX + 235, CY - 110, fill=(220, 60, 60), path=FONT_XB, alpha=a)
    text(img, "„10.000 Schritte!“", 34, CX + 235, CY - 40, fill=(40, 34, 70), path=FONT_XB, alpha=a)
    cap(img, *CAP("schritte", 1, t))


def st_c2(img, t, gt, d):
    pill(img, "≈ 7 KILOMETER", 420, (140, 255, 200), fade(t, 0.2, 0.3))
    card(img)
    lay = layer()
    lay.alpha_composite(fx.lin(PW, PH, [(0, (150, 210, 140)), (1, (90, 160, 100))]))
    dd = ImageDraw.Draw(lay)
    for x in range(0, PW, 140):
        dd.line((x, 0, x + 60, PH), fill=(230, 230, 220, 255), width=14)
    for y in range(0, PH, 160):
        dd.line((0, y, PW, y + 40), fill=(230, 230, 220, 255), width=14)
    route = spline([(80, 580), (220, 470), (330, 500), (420, 360), (560, 330), (640, 200), (820, 120)], 10, False)
    k = ease_io(prog(t, 0.4, 2.4))
    n = max(2, int(len(route) * k))
    dd.line(route, fill=(255, 255, 255, 120), width=18, joint="curve")
    dd.line(route[:n], fill=(255, 90, 80, 255), width=12, joint="curve")
    x, y = route[n - 1]
    glow_dot(dd, x, y, 12, (255, 200, 60))
    put_panel(img, lay)
    text(img, f"{7 * k:.1f} km".replace(".", ","), 64, PX0 + 700, PY0 + PH - 80, fill=WHITE, stroke=7, sfill=NAVY,
         path=FONT_XB)
    cap(img, *CAP("schritte", 2, t))


def st_c3(img, t, gt, d):
    pill(img, "WAS STUDIEN ZEIGEN", 420, (140, 255, 200), fade(t, 0.2, 0.3))
    card(img)
    dk = layer()
    dk.alpha_composite(Image.new("RGBA", (PW, PH), (14, 10, 34, 170)))
    put_panel(img, dk)
    base = CY + 220
    tr = W_("Risiko", fallback=4.5) - 0.5
    bars = [("WENIG", 1.0, (255, 120, 120)), ("8–10 TSD.", 0.55, (110, 220, 140))]
    for i, (lab, v, col) in enumerate(bars):
        p = ease_io(prog(t, tr + i * 0.4, 0.8))
        x = CX - 180 + i * 360
        hgt = max(4, 380 * v * p)
        ov = overlay()
        d2 = ImageDraw.Draw(ov)
        d2.rounded_rectangle((x - 90, base - hgt, x + 90, base), int(min(22, hgt / 2)), fill=col + (235,))
        img.alpha_composite(ov)
        text(img, lab, 34, x, base + 40, fill=col, stroke=4, sfill=NAVY, path=FONT_XB, alpha=fade(t, tr))
    text(img, "Risiko, früh zu sterben", 34, CX, PY0 + 70, fill=WHITE, stroke=5, sfill=NAVY, path=FONT_XB,
         alpha=fade(t, tr))
    badge(img, "heart", CX + 180, base - 380 * 0.55 - 70, fade(t, tr + 1.0), r=40)
    cap(img, *CAP("schritte", 3, t))


def st_c4(img, t, gt, d):
    pill(img, "JEDER SCHRITT ZÄHLT", 420, (140, 255, 200), fade(t, 0.2, 0.3))
    card(img)
    put_panel(img, glow_bg((140, 255, 200), 60))
    tv = W_("viertausend", fallback=0.8) - 0.4
    k = ease_io(prog(t, tv, 1.4))
    place(img, pedometer(), CX - 180, CY + 10)
    text(img, f"{int(4000 * k):05d}", 54, CX - 180, CY - 15, fill=(40, 60, 30), path=FONT_XB)
    badge(img, "check", CX + 200, CY - 60, fade(t, tv + 1.4), r=70)
    text(img, "bringt schon was", 38, CX + 200, CY + 80, fill=WHITE, stroke=5, sfill=NAVY, path=FONT_XB,
         alpha=fade(t, tv + 1.4))
    steps_path(img, t, gt, fade(t, W_("zählt", fallback=3.5) - 0.4, 1.0), a=0.6)
    cap(img, *CAP("schritte", 4, t))


# ================================================================== registration
SCRIPTS = {
    "energy": ["Rate mal, was passiert, wenn du einen Energydrink trinkst.",
               "Eine kleine Dose hat etwa achtzig Milligramm Koffein. So viel wie eine Tasse Kaffee.",
               "Nach etwa einer halben Stunde blockiert das Koffein im Gehirn die Müdigkeitssignale. Du fühlst dich "
               "wach.",
               "Dazu kommen oft rund siebenundzwanzig Gramm Zucker. Das sind etwa neun Würfel Zucker.",
               "Und noch nach fünf Stunden ist die Hälfte des Koffeins in deinem Körper. Darum schläfst du abends "
               "schlechter."],
    "wasser": ["Rate mal, was passiert, wenn du zu wenig trinkst.",
               "Dein Körper besteht zu mehr als der Hälfte aus Wasser.",
               "Fehlen nur zwei Prozent davon, kannst du dich schlechter konzentrieren und bekommst schneller "
               "Kopfschmerzen.",
               "Dein Blut wird dicker, und dein Herz muss mehr arbeiten.",
               "Ein guter Test: Ist dein Urin hellgelb, trinkst du genug. Ist er dunkel, wird es Zeit für ein Glas "
               "Wasser."],
    "handy": ["Rate mal, was passiert, wenn du abends im Bett noch am Handy bist.",
              "Dein Gehirn bildet am Abend das Schlafhormon Melatonin. Es macht dich müde.",
              "Das helle, bläuliche Licht vom Display bremst dieses Hormon aus.",
              "Dein Körper denkt: Es ist noch Tag. Du schläfst später ein und bist am nächsten Morgen müder.",
              "Der Trick: Etwa eine Stunde vor dem Schlafen das Handy weglegen."],
    "schritte": ["Rate mal, was passiert, wenn du jeden Tag zehntausend Schritte gehst.",
                 "Die Zahl zehntausend kommt eigentlich aus einer Werbung für einen japanischen Schrittzähler.",
                 "Trotzdem lohnt es sich. Zehntausend Schritte sind etwa sieben Kilometer.",
                 "Studien zeigen: Wer täglich acht- bis zehntausend Schritte geht, hat ein deutlich geringeres "
                 "Risiko, früh zu sterben.",
                 "Und schon viertausend Schritte am Tag bringen messbar etwas. Jeder Schritt zählt."],
}
HL = {
    "energy": [("RATE", "MAL,", "ENERGYDRINK"), ("ACHTZIG", "KAFFEE."), ("WACH.",), ("NEUN", "ZUCKER."),
               ("HÄLFTE", "SCHLECHTER.")],
    "wasser": [("RATE", "MAL,", "TRINKST."), ("WASSER.",), ("ZWEI", "KOPFSCHMERZEN."), ("HERZ",),
               ("HELLGELB,", "DUNKEL,")],
    "handy": [("RATE", "MAL,", "HANDY"), ("MELATONIN.",), ("LICHT",), ("TAG.", "MÜDER."), ("STUNDE", "WEGLEGEN.")],
    "schritte": [("RATE", "MAL,", "ZEHNTAUSEND"), ("WERBUNG",), ("SIEBEN",), ("RISIKO,",), ("VIERTAUSEND",
                                                                                           "ZÄHLT.")],
}
NEW = {
    "energy": dict(bg=((10, 14, 50), (40, 70, 160), (80, 90, 160)), out="energydrink_hq",
                   scenes=[en_hook, en_c1, en_c2, en_c3, en_c4, H.outro]),
    "wasser": dict(bg=((6, 30, 60), (40, 120, 190), (60, 130, 200)), out="zu_wenig_trinken_hq",
                   scenes=[ws_hook, ws_c1, ws_c2, ws_c3, ws_c4, H.outro]),
    "handy": dict(bg=((10, 8, 34), (50, 40, 110), (70, 60, 140)), out="handy_im_bett_hq",
                  scenes=[hd_hook, hd_c1, hd_c2, hd_c3, hd_c4, H.outro]),
    "schritte": dict(bg=((6, 34, 30), (40, 130, 100), (60, 140, 100)), out="10000_schritte_hq",
                     scenes=[st_hook, st_c1, st_c2, st_c3, st_c4, H.outro]),
}
KEYS = {"en_c1": ("Kaffee", "pop"), "en_c2": ("wach", "ding"), "en_c3": ("Würfel", "pop"),
        "en_c4": ("schlechter", "thump"), "ws_c2": ("Kopfschmerzen", "thump"), "ws_c4": ("dunkel", "pop"),
        "ws_c1": ("Wasser", "pop"), "hd_c2": ("bremst", "thump"), "hd_c3": ("Morgen", "pop"),
        "hd_c4": ("weglegen", "ding"), "st_c1": ("Werbung", "pop"), "st_c3": ("Risiko", "pop"),
        "st_c4": ("zählt", "ding")}
N.NEW.update(NEW)
N.SCRIPTS.update(SCRIPTS)
N.KEYS.update(KEYS)

if __name__ == "__main__":
    names = [a for a in ARGS if not a.startswith("--")] or list(NEW)
    for nm in names:
        if "--stills" in ARGS:
            N.stills(nm)
        else:
            N.make(nm, uhd="--hd" not in ARGS)
