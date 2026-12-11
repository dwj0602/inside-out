"""Inside Out ep02 - How a Nuclear Submarine Actually Works. Blueprint style.

Public information only (US Navy fact file, DOE Naval Reactors, HII, NOAA, AP, Submarine Force Museum).
Drawings are a simplified, generic Virginia-class layout. Nothing here is an instruction for anything.
"""
import os

from engine import *
from scenekit import *
from bp import *
from sub import *


def fa(C, i, t, d=0.35, off=0.0):
    """fade-in alpha that starts at line i (+off s)."""
    return clamp((t - C.L(i) - off) / d)


def man(c, x, y, h=300, **kw):
    person(c, x, y, h, band=False, **kw)


def darken(c, a):
    if a > 0:
        c.drawRect(skia.Rect(-400, -400, W + 400, H + 400), P(DARK, a))


# ======================================================================= OPEN
def scene_open(C):
    def A(c, t, st):   # 800 ft down, 25 tons per square foot
        bp_open(c, 960, 520, zp(st, 0.05))
        darken(c, 0.45)
        F = sub_frame(1150, 900 + 30 * st, 540)
        sub_side(c, F, t, inner=0.0)
        k = clamp((st - 1.2) / 0.6)
        press_arrows(c, *F(188, 2), 0, t, a=k, n=18, L=80, rx=650, ry=150)
        bp_close(c, 0.5)
        d = 800 * eout(clamp(st / 1.6))
        counter(c, '%d FT' % d, 360, 240, 110, WH, clamp(st / 0.3), label='DEPTH', lsize=32)
        tons = 25 * eout(clamp((st - 1.6) / 1.4))
        counter(c, '%d TONS' % tons, 1520, 240, 110, OR, clamp((st - 1.6) / 0.3), label='ON EVERY SQUARE FOOT', lsize=32)

    def B(c, t, st):   # 145 people inside
        bp_open(c, 960, 500, zp(st, 0.04))
        darken(c, 0.3)
        F = sub_frame(1700, 960, 470)
        sub_side(c, F, t, inner=1.0, people=eout(clamp((st - 0.2) / 2.4)), hi={'berth': 0.6})
        bp_close(c)
        n = int(145 * eout(clamp((st - 0.2) / 2.4)))
        counter(c, '%d PEOPLE' % n, 960, 760, 110, OR, clamp(st / 0.3))
        text(c, 'EAT  ·  SLEEP  ·  WORK', 960, 210, 56, 'black', WH, clamp((st - 1.2) / 0.4))

    def Cq(c, t, st):  # breathe? sink? get back up?
        bp_open(c, 960, 540, zp(st, 0.03))
        sea_fill(c, 380, t, deep=700)
        F = sub_frame(1000, 960, 640 + 10 * math.sin(st * 1.5))
        sub_side(c, F, t, inner=0.0)
        bp_close(c)
        items = [('BREATHE?', 420), ('SINK?', 960), ('GET BACK UP?', 1500)]
        d3 = C.ld[2]
        for i, (s, x) in enumerate(items):
            k = pop(st, 0.15 + i * d3 * 0.28, 0.35)
            if k <= 0:
                continue
            c.save()
            c.translate(x, 230)
            c.scale(k, k)
            text(c, s, 0, 0, 78, 'anton', OR if i == 1 else WH, 1, shadow=0.4)
            c.restore()
            if i == 0:
                bubbles(c, x, 380, t, n=8, spread=50, rise=120, a=k, seed=3, size=9)
            elif i == 1:
                y = 300 + 40 * ((st * 1.2) % 1.0)
                c.drawLine(x, 290, x, y + 30, P(OR, k, stroke=7))
                arrowhead(c, x, y + 40, math.pi / 2, 26, OR, k)
            else:
                y = 360 - 40 * ((st * 1.2) % 1.0)
                c.drawLine(x, 380, x, y - 10, P(WH, k, stroke=7))
                arrowhead(c, x, y - 22, -math.pi / 2, 26, WH, k)

    def D(c, t, st):   # reactor that never needs air
        u = eio(clamp(st / 2.5))
        F = sub_frame(1700, 960, 520)
        rx, ry = F(177, -1)
        z = lerp(1.0, 1.8, u)
        bp_open(c, rx, ry, z, ox=lerp(0, 960 - rx, u), oy=lerp(0, 520 - ry, u))
        darken(c, 0.25)
        sub_side(c, F, t, inner=1.0, hi={'reactor': 1.0, 'shaft': 0.5, 'engine': 0.5})
        bp_close(c)
        callout(c, 960, 520, 1260, 790, 'NUCLEAR REACTOR', clamp((st - 1.0) / 1.0), OR, 46, sub='NEEDS NO AIR', sub_col=WH)

    def E(c, t, st):   # up through solid ice
        bp_open(c, 960, 540, zp(st, 0.04))
        darken(c, 0.35)
        c.drawRect(skia.Rect(-200, -200, 2200, 300), P('#9cc8ff', 0.10))
        rise = eio(clamp(st / (C.ld[4] + 0.2)))
        F = sub_frame(1500, 960, lerp(860, 560, rise))
        sub_side(c, F, t, inner=0.0)
        sx, sy = F(274, SAIL[2])
        crack = clamp((rise - 0.82) / 0.18)
        ice_sheet(c, 400, t, crack=crack, cx=sx, thick=90)
        bubbles(c, sx, sy + 20, t, n=10, spread=120, rise=200, a=0.6, seed=5)
        bp_close(c)

    def Ttl(c, t, st):
        bp_open(c, 960, 540, zp(st, 0.02))
        F = sub_frame(1500, 960, 770)
        hull = hull_path(F)
        u = clamp(st / 2.0)
        meas = skia.PathMeasure(hull, False)
        Lh = meas.getLength()
        p = P(LB, 0.6, stroke=3)
        p.setPathEffect(skia.DashPathEffect.Make([Lh * u + 0.1, Lh + 10], 0))
        c.drawPath(hull, p)
        c.drawPath(sail_path(F), P(LB, 0.6 * clamp((st - 1.0) / 0.6), stroke=3))
        vx, vy = F(177, -1)
        c.drawCircle(vx, vy, 40, P(OR, 0.6 * clamp((st - 1.4) / 0.5), blur=18))
        bp_close(c, 0.5)
        a1 = eout(st / 0.5)
        text(c, 'HOW A', 960, 190 + (1 - a1) * 30, 70, 'black', LB, a1)
        sc = lerp(1.2, 1.0, eout((st - 0.2) / 0.45))
        c.save()
        c.translate(960, 360)
        c.scale(sc, sc)
        text(c, 'NUCLEAR SUBMARINE', 0, 0, 160, 'anton', WH, clamp((st - 0.2) / 0.25), shadow=0.5)
        c.restore()
        text(c, 'WORKS', 960, 455, 80, 'black', WH, clamp((st - 0.45) / 0.3))
        bw = 600 * eout((st - 0.7) / 0.5)
        c.drawRect(skia.Rect(960 - bw / 2, 492, 960 + bw / 2, 500), P(OR, 1))
        text(c, 'FROM THE INSIDE OUT', 960, 560, 46, 'black', OR, clamp((st - 0.9) / 0.4))

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cq), (C.cut(3), D), (C.cut(4), E), (C.cut(5), Ttl)]
    return lambda c, t: run_shots(c, t, shots)


# ======================================================================= 1 THE HULL
def ring_section(c, cx, cy, r, t, a=1.0, hi=0.0, seq=None, squeeze=0.0):
    rr = r * (1 - 0.012 * squeeze * (0.5 + 0.5 * math.sin(t * 5)))
    outer = skia.Path()
    outer.addCircle(cx, cy, rr)
    inner = skia.Path()
    inner.addCircle(cx, cy, rr * 0.86)
    ring = skia.Path()
    ring.addCircle(cx, cy, rr)
    ring.addCircle(cx, cy, rr * 0.86)
    ring.setFillType(skia.PathFillType.kEvenOdd)
    c.drawPath(ring, P(HULLF, a))
    c.drawPath(outer, P(LB, a, stroke=4))
    c.drawPath(inner, P(LB, a, stroke=3))
    c.save()
    c.clipPath(inner, doAntiAlias=True)
    for yy in (-0.35, 0.05, 0.42):
        c.drawLine(cx - rr, cy + yy * rr, cx + rr, cy + yy * rr, P(LB2, 0.7 * a, stroke=2.5))
    c.restore()
    if hi > 0:
        c.drawPath(ring, P(OR, 0.35 * hi * a))
        c.drawCircle(cx, cy, rr * 0.93, P(OR, 0.4 * hi * a, stroke=rr * 0.14, blur=10))
    if seq is not None:
        for i in range(24):
            an0 = i * 15
            v = 0.5 + 0.5 * math.sin(seq - i * 0.5)
            rect = skia.Rect(cx - rr * 0.93, cy - rr * 0.93, cx + rr * 0.93, cy + rr * 0.93)
            c.drawArc(rect, an0, 13, False, P(OR, (0.35 + 0.65 * v) * a, stroke=rr * 0.1))


def scene_c1(C):
    def A(c, t, st):   # a steel tube the ocean is trying to crush
        bp_open(c, 960, 500, zp(st, 0.05))
        darken(c, 0.3)
        k = clamp((st - 0.3) / 0.5)
        ring_section(c, 960, 500, 230, t, hi=0.5 * clamp((st - 1.4) / 1.0), squeeze=k)
        press_arrows(c, 960, 500, 230, t, a=k, n=16, L=90)
        bp_close(c)
        callout(c, 960 + 230 * 0.7, 500 - 230 * 0.7, 1420, 240, 'STEEL PRESSURE HULL', clamp((st - 1.6) / 1.0), WH, 40)
        text(c, 'CROSS SECTION', 960, 860, 30, 'black', LB, clamp(st / 0.4))

    def B(c, t, st):   # longer than a football field
        bp_open(c, 960, 500, zp(st, 0.03))
        F = sub_frame(1500, 960, 430)
        sub_side(c, F, t, inner=0.0)
        x0, _ = F(0, 0)
        x1, _ = F(LEN, 0)
        dim_h(c, x0, x1, 590, '377 FT', clamp((st - 0.4) / 0.9), size=50)
        fw = 360 * F.k
        u = eout(clamp((st - 1.6) / 0.6))
        y0 = 660 + (1 - u) * 50
        if u > 0:
            rrect(c, x0, y0, x0 + fw, y0 + 150, 6, P('#1f6f43', 0.5 * u))
            rrect(c, x0, y0, x0 + fw, y0 + 150, 6, P(WH, 0.9 * u, stroke=3))
            for i in range(1, 12):
                xx = x0 + fw * i / 12
                c.drawLine(xx, y0, xx, y0 + 150, P(WH, (0.8 if i in (1, 11) else 0.45) * u, stroke=2))
            text(c, 'FOOTBALL FIELD, END ZONES INCLUDED: 360 FT', x0 + fw / 2, y0 + 92, 40, 'black', WH, u)
        bp_close(c)

    def Cc(c, t, st):  # Arkansas went to sea for the first time
        bp_open(c, 960, 540, zp(st, 0.04))
        sea_fill(c, 560, t, deep=500)
        x = lerp(820, 1080, eio(clamp(st / 5.0)))
        F = sub_frame(1150, x, 580 + 3 * math.sin(st * 1.6))
        sub_side(c, F, t, inner=0.0)
        bx, by = F(LEN, 12)
        for i in range(6):
            ph = (st * 0.8 + i / 6) % 1.0
            wx = bx - 30 - ph * 900
            c.drawLine(wx, 566 + (i % 3) * 7, wx + 70, 566 + (i % 3) * 7, P(WH, 0.5 * (1 - ph), stroke=3))
        callout(c, *F(270, SAIL[2]), x + 200, 230, 'ARKANSAS (SSN 800)', clamp((st - 0.5) / 1.0), OR, 46,
                sub='27TH VIRGINIA-CLASS SUB', sub_col=WH)
        bp_close(c)
        tag(c, 'FIRST TIME AT SEA  ·  DEC 2026', 560, 770, 44, eout(clamp((st - 1.6) / 0.4)), color=WH)

    RY0, RY1 = 170, 850          # ruler: 0 ft -> 1000 ft
    fy = lambda ft: lerp(RY0, RY1, ft / 1000.0)

    def Dd(c, t, st):  # deeper than 800 ft, the real limit is secret
        bp_open(c, 960, 520, 1.0)
        c.drawRect(skia.Rect(0, RY0, W, RY1 + 300), P(shader=lin(0, RY0, 0, RY1, [(SEA, 0.3), (DARK, 0.95)])))
        sea_fill(c, RY0, t, wave=4)
        depth_ruler(c, 300, RY0, RY1, 1000, 50, label_every=200)
        dd = 800 * eio(clamp((st - 0.2) / max(1.0, C.ld[3] - 0.4)))
        F = sub_frame(560, 1000, fy(dd))
        sub_side(c, F, t, inner=0.0)
        bubbles(c, F(30, 0)[0], fy(dd), t, n=6, spread=20, rise=80, a=0.5, seed=2)
        k = clamp((st - 1.6) / 0.6)
        pd = P(OR, k, stroke=3)
        pd.setPathEffect(skia.DashPathEffect.Make([18, 12], 0))
        c.drawLine(320, fy(800), 1700, fy(800), pd)
        bp_close(c)
        lab(c, '800+ FT  (OFFICIAL)', 1340, fy(800) - 18, 40, OR, k, 'left', 'anton')
        if t > C.L(4) - 0.1:
            redact(c, 1000, fy(925), 900, 74, (t - C.L(4)) / 0.8, 'REAL LIMIT: SECRET', 46)

    def E(c, t, st):   # every 33 ft adds an atmosphere; deeper = harder
        bp_open(c, 960, 520, 1.0)
        c.drawRect(skia.Rect(0, RY0, W, RY1 + 300), P(shader=lin(0, RY0, 0, RY1, [(SEA, 0.3), (DARK, 0.95)])))
        sea_fill(c, RY0, t, wave=4)
        y8 = fy(800)
        n = int(24 * clamp((t - C.L(5) - 0.4) / (C.ld[5] + C.ld[6] - 0.4)))
        for i in range(24):
            ya, yb = lerp(RY0, y8, i / 24), lerp(RY0, y8, (i + 1) / 24)
            on = i < n
            c.drawRect(skia.Rect(240, ya + 1, 560, yb - 1), P(OR if on else LB2, (0.55 if on else 0.18)))
        lab(c, 'EACH BAND = 33 FT', 590, RY0 + 50, 30, WH, clamp(st / 0.4), 'left')
        md = 800 * n / 24
        F = sub_frame(330, 400, fy(md) + 4)
        sub_side(c, F, t, inner=0.0, w=3)
        sp = 0.2 + 0.8 * n / 24
        press_arrows(c, 400, fy(md) + 4, 0, t, a=1, n=12, L=30 + 70 * sp, w=3 + 4 * sp, rx=190, ry=40)
        bp_close(c)
        counter(c, '%d' % (1 + n), 1260, 470, 260, OR, 1)
        text(c, 'ATMOSPHERES OF PRESSURE', 1260, 560, 44, 'black', WH, 1)
        text(c, 'AIR + WATER ABOVE THE SUB', 1260, 615, 32, 'bold', LB, 1)
        lab(c, 'DEPTH: %d FT' % round(md), 1260, 760, 54, WH, 1, 'center', 'anton')
        if t > C.L(6):
            tag(c, 'DEEPER = HARDER SQUEEZE', 1260, 860 - 0, 40, eout(fa(C, 6, t, 0.4)))

    def Fg(c, t, st):  # 25 tons per square foot = 4 elephants on a floor tile
        bp_open(c, 960, 540, zp(st, 0.03))
        bp_close(c)
        tx, ty = 960, 800
        tsz = 150
        rrect(c, tx - tsz, ty, tx + tsz, ty + 40, 6, P(HULLF))
        rrect(c, tx - tsz, ty, tx + tsz, ty + 40, 6, P(WH, 1, stroke=4))
        lab(c, '1 FLOOR TILE = 1 SQ FT', tx, ty + 84, 30, LB, 1, 'center')
        if t < C.L(8) - 0.12:
            s_ = t - C.cut(7)
            tons = 25 * eout(clamp((s_ - 0.2) / 1.6))
            counter(c, '%d TONS' % tons, 960, 330, 170, OR, clamp(s_ / 0.3))
            for i in range(5):
                xx = tx - 120 + i * 60
                L = 120 + 20 * math.sin(t * 5 + i)
                c.drawLine(xx, ty - 20 - L, xx, ty - 30, P(OR, 1, stroke=8))
                arrowhead(c, xx, ty - 20, math.pi / 2, 26, OR, 1)
            text(c, 'AT 800 FT', 960, 160, 54, 'black', WH, clamp(s_ / 0.4))
        else:
            s_ = t - C.L(8)
            for i in range(4):
                k = pop(s_, 0.1 + i * 0.45, 0.35)
                if k <= 0:
                    continue
                c.save()
                c.translate(tx + (10 if i % 2 else -10), ty - i * 140)
                c.scale(k, k)
                elephant(c, 0, 0, 0.82, 1, LB, HULLF)
                c.restore()
            lab(c, '4 ELEPHANTS', 1440, 420, 80, OR, clamp((s_ - 1.6) / 0.3), 'center', 'anton')
            lab(c, 'ABOUT 25 TONS', 1440, 480, 40, WH, clamp((s_ - 1.6) / 0.3), 'center')

    def G(c, t, st):   # a circle spreads the squeeze evenly
        bp_open(c, 960, 500, zp(st, 0.04))
        darken(c, 0.25)
        ring_section(c, 960, 480, 250, t, seq=st * 6)
        press_arrows(c, 960, 480, 250, t, a=1, n=24, L=70, w=5)
        bp_close(c)
        text(c, 'A CIRCLE SPREADS THE LOAD', 960, 860, 54, 'anton', WH, clamp((st - 1.2) / 0.4), shadow=0.4)
        text(c, 'EVENLY', 1480, 500, 72, 'anton', OR, clamp((st - 2.0) / 0.4))
        text(c, 'ALL AROUND', 1480, 570, 44, 'black', WH, clamp((st - 2.2) / 0.4))

    def Hq(c, t, st):  # how do you sink it on purpose?
        bp_open(c, 960, 540, zp(st, 0.04))
        sea_fill(c, 420, t, deep=600)
        F = sub_frame(1150, 960, 440 + 4 * math.sin(st * 1.5))
        sub_side(c, F, t, inner=0.0)
        k = clamp((st - 0.6) / 0.4)
        y = 640 + 60 * ((st * 0.9) % 1.0)
        c.drawLine(960, 600, 960, y + 40, P(OR, k, stroke=10))
        arrowhead(c, 960, y + 60, math.pi / 2, 40, OR, k)
        bp_close(c)
        text(c, 'SINK ON PURPOSE?', 960, 250, 110, 'anton', WH, eout(clamp((st - 0.2) / 0.4)), shadow=0.4)

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cc), (C.cut(3), Dd), (C.cut(5), E), (C.cut(7), Fg), (C.cut(9), G),
             (C.cut(10), Hq)]
    return lambda c, t: run_shots(c, t, shots)


# ======================================================================= 2 DIVING
def scene_c2(C):
    def A(c, t, st):   # the sea pours into its tanks
        bp_open(c, 960, 500, zp(st, 0.03))
        F = sub_frame(1600, 960, 500)
        sea_fill(c, F(0, 13)[1], t, deep=500, wave=4)
        fill_ = eio(clamp((st - 0.6) / 2.6))
        sub_side(c, F, t, inner=1.0, tanks=(fill_, fill_), hi={'tanks': 0.25})
        for xs in (TANK_F, TANK_A):
            xm = (xs[0] + xs[1]) / 2
            for i in range(3):
                ph = (st * 1.4 + i / 3) % 1.0
                xx, yy = F(xm - 6 + 6 * i, -17)
                c.drawLine(xx, yy + 70 - 60 * ph, xx, yy + 40 - 60 * ph, P(WATER, (1 - ph) * (1 - fill_), stroke=6))
                arrowhead(c, xx, yy + 30 - 60 * ph, -math.pi / 2, 16, WATER, (1 - ph) * (1 - fill_))
        bp_close(c)
        tag(c, 'SEAWATER IN', 960, 220, 56, eout(clamp((st - 0.4) / 0.4)), color=WATER, fg=WH)

    def B(c, t, st):   # ballast tanks front and back / full of air = floats
        F = sub_frame(1600, 960, 470 + 4 * math.sin(st * 1.4))
        bp_open(c, 960, 500, zp(st, 0.03))
        sea_fill(c, F(0, 9)[1] - 0 * st, t, deep=500, wave=4)
        sub_side(c, F, t, inner=1.0, tanks=(0, 0), hi={'tanks': 0.7})
        for xs in (TANK_F, TANK_A):
            xm, ym = F((xs[0] + xs[1]) / 2, 0)
            text(c, 'AIR', xm, ym + 12, 34, 'black', AIRC, 1)
        k = clamp((t - C.L(1) - 0.2) / 1.0)
        callout(c, *F(334, -12), 1500, 780, 'BALLAST TANK', k, WH, 42)
        callout(c, *F(84, -12), 420, 780, 'BALLAST TANK', k, WH, 42)
        bp_close(c)
        if t > C.L(2) - 0.1:
            k2 = eout(fa(C, 2, t, 0.4))
            text(c, 'FULL OF AIR', 960, 190, 90, 'anton', WH, k2, shadow=0.4)
            text(c, 'IT FLOATS, LIKE AN EMPTY BOTTLE', 960, 255, 44, 'black', OR, k2)

    def Cc(c, t, st):  # vents open, air out, water in from below
        bp_open(c, 960, 520, zp(st, 0.03))
        x0, x1, y0, y1 = 560, 1360, 230, 800
        lvl = eio(clamp((st - 0.6) / 4.2))
        rr = skia.Rect(x0, y0, x1, y1)
        c.drawRect(rr, P(HULLF, 0.9))
        wl = lerp(y1, y0 + 40, lvl)
        c.save()
        c.clipRect(rr)
        c.drawRect(skia.Rect(x0, wl, x1, y1), P(WATER, 0.75))
        pw = skia.Path()
        pw.moveTo(x0, wl)
        xx = x0
        while xx < x1:
            xx += 10
            pw.lineTo(xx, wl + 5 * math.sin(xx * 0.05 + t * 6))
        c.drawPath(pw, P(WH, 0.8, stroke=3))
        c.restore()
        c.drawRect(rr, P(LB, 1, stroke=5))
        text(c, 'AIR', 960, lerp(560, y0 + 30, lvl) - 10, 60, 'anton', AIRC, 1 - lvl)
        # vent flap on top
        ov = clamp((st - 0.2) / 0.4)
        ang = -50 * ov
        c.save()
        c.translate(900, y0)
        c.rotate(ang)
        c.drawLine(0, 0, 120, 0, P(OR, 1, stroke=10))
        c.restore()
        if ov > 0.5:
            for i in range(10):
                ph = (st * 1.3 + i / 10) % 1.0
                ax = 960 + 30 * math.sin(i * 2.1) + 20 * ph * math.sin(i)
                ay = y0 - 20 - 170 * ph
                c.drawCircle(ax, ay, 9 + 8 * ph, P(AIRC, 0.8 * (1 - ph) * (1 - lvl * 0.6), stroke=3))
        # flood holes at the bottom
        for hx in (680, 860, 1060, 1240):
            c.drawRect(skia.Rect(hx - 30, y1 - 6, hx + 30, y1 + 6), P(BG1, 1))
            for i in range(2):
                ph = (st * 1.6 + i * 0.5) % 1.0
                yy = y1 + 70 - 90 * ph
                c.drawLine(hx, yy + 40, hx, yy, P(WATER, (1 - ph) * (1 - lvl * 0.8) + 0.1, stroke=7))
                arrowhead(c, hx, yy - 10, -math.pi / 2, 18, WATER, (1 - ph) * (1 - lvl * 0.8) + 0.1)
        bp_close(c)
        lab(c, 'VENT OPENS', 1100, 170, 44, OR, clamp((st - 0.4) / 0.4), 'left', 'anton')
        lab(c, 'AIR OUT', 1100, 214, 32, WH, clamp((st - 0.6) / 0.4), 'left')
        lab(c, 'FLOOD HOLES: WATER IN', 960, 880, 42, WATER, clamp((st - 1.4) / 0.4), 'center', 'anton')

    def Dd(c, t, st):  # as heavy as the water around it, slips under
        bp_open(c, 960, 520, zp(st, 0.03))
        u = eio(clamp((st - 0.3) / 3.0))
        F = sub_frame(1300, 960, 520)
        surf = lerp(F(0, 13)[1], 150, u)
        sea_fill(c, surf, t, deep=900, wave=5)
        sub_side(c, F, t, inner=1.0, tanks=(1, 1))
        if u > 0.6:
            bubbles(c, *F(330, 17), t, n=6, spread=30, rise=200, a=0.6, seed=7)
        bp_close(c)
        k = eout(clamp((st - 1.2) / 0.4))
        text(c, 'AS HEAVY AS THE WATER AROUND IT', 960, 820, 50, 'anton', WH, k, shadow=0.4)
        lab(c, 'SUB WEIGHT', 640, 240 + 0 * st, 36, OR, k, 'center', 'black')
        lab(c, '=', 960, 240, 60, WH, k, 'center', 'anton')
        lab(c, 'WATER PUSHED ASIDE', 1280, 240, 36, WATER, k, 'center', 'black')

    def E(c, t, st):   # trim tanks fine-tune the balance
        bp_open(c, 960, 520, 1.0)
        darken(c, 0.35)
        sh = math.sin(st * 1.6)
        pitch = -2.2 * sh
        c.save()
        c.translate(960, 520)
        c.rotate(pitch)
        c.translate(-960, -520)
        F = sub_frame(1600, 960, 520)
        sub_side(c, F, t, inner=0.55, tanks=(1, 1))
        # two trim tanks + pipe
        ta, tb = (196, 206), (304, 316)
        for xs in (ta, tb):
            c.drawRect(F.rect(xs[0], -16, xs[1], -10), P(BG1, 1))
            c.drawRect(F.rect(xs[0], -16, xs[1], -10), P(OR, 1, stroke=3))
        c.drawLine(*F(206, -15), *F(304, -15), P(OR, 0.8, stroke=3))
        fa_ = 0.5 + 0.45 * sh
        for xs, f in ((ta, fa_), (tb, 1 - fa_)):
            c.drawRect(F.rect(xs[0] + 0.4, -15.6, xs[1] - 0.4, -15.6 + 5.2 * f), P(WATER, 0.9))
        dirn = 1 if math.cos(st * 1.6) > 0 else -1
        for i in range(4):
            ph = (st * 1.5 + i / 4) % 1.0
            xx = lerp(F(210, 0)[0], F(300, 0)[0], ph if dirn > 0 else 1 - ph)
            arrowhead(c, xx, F(0, -15)[1], 0 if dirn > 0 else math.pi, 14, WATER, 0.9)
        c.restore()
        bp_close(c)
        callout(c, *F(201, -13), 600, 820, 'TRIM TANK', clamp((st - 0.5) / 1.0), OR, 40)
        callout(c, *F(310, -13), 1340, 820, 'TRIM TANK', clamp((st - 0.7) / 1.0), OR, 40)
        text(c, 'FINE-TUNING THE BALANCE', 960, 200, 60, 'anton', WH, clamp((st - 0.2) / 0.4), shadow=0.4)

    def Fp(c, t, st):  # planes tilt like airplane wings
        bp_open(c, 960, 520, 1.0)
        darken(c, 0.4)
        ang = 14 * eio(clamp((st - 0.6) / 1.0))
        pitch = 6 * eio(clamp((st - 1.2) / 1.6))
        c.save()
        c.translate(960, 500)
        c.rotate(pitch)
        c.translate(-960, -500)
        F = sub_frame(1500, 960, 500)
        sub_side(c, F, t, inner=0.0, bow_pl=-ang, st_pl=-ang, hi={'planes': 1.0})
        c.restore()
        for i in range(9):
            ph = (st * 0.9 + i / 9) % 1.0
            y = 260 + i * 60
            x = 1900 - 2100 * ph
            c.drawLine(x, y, x - 140, y, P(LB, 0.35 * (1 - abs(ph - 0.5) * 2), stroke=3))
        bp_close(c)
        text(c, 'PLANES', 960, 190, 100, 'anton', OR, clamp((st - 0.3) / 0.3), shadow=0.4)
        text(c, 'TILT LIKE AIRPLANE WINGS', 960, 250, 44, 'black', WH, clamp((st - 0.6) / 0.4))
        jet_top(c, 1560, 820, 3.0, 0, LB, clamp((st - 1.6) / 0.4))

    def G(c, t, st):   # two sailors fly it; fly-by-wire
        bp_open(c, 960, 520, zp(st, 0.03))
        bp_close(c)
        # console
        cx0, cx1, cy0 = 560, 1360, 560
        rrect(c, cx0, cy0, cx1, cy0 + 220, 18, P(HULLF))
        rrect(c, cx0, cy0, cx1, cy0 + 220, 18, P(LB, 1, stroke=4))
        for i in range(4):
            sx = cx0 + 40 + i * 190
            rrect(c, sx, 300, sx + 160, 420, 10, P(BG1))
            rrect(c, sx, 300, sx + 160, 420, 10, P(LB, 1, stroke=3))
            for j in range(4):
                yy = 330 + j * 22 + 4 * math.sin(t * 2 + i + j)
                c.drawLine(sx + 16, yy, sx + 144 - j * 20, yy, P(LB2, 0.8, stroke=3))
        for (px, flip) in ((760, False), (1160, True)):
            man(c, px, 880, 330, pose=POSE_SIT, alpha=1.0)
            jx = px + (70 if not flip else -70)
            c.drawLine(jx, cy0 + 10, jx + 6 * math.sin(t * 1.7 + px), cy0 - 50, P(OR, 1, stroke=8))
            c.drawCircle(jx + 6 * math.sin(t * 1.7 + px), cy0 - 56, 14, P(OR, 1))
        if t < C.L(8) - 0.12:
            s_ = t - C.cut(7)
            text(c, 'PILOT', 760, 250, 44, 'black', OR, clamp((s_ - 0.4) / 0.3))
            text(c, 'COPILOT', 1160, 250, 44, 'black', OR, clamp((s_ - 0.6) / 0.3))
            k = clamp((t - C.L(7) - C.ld[7] * 0.55) / 0.4)
            for i in range(5):
                gx = 220 + i * 70
                man(c, gx, 860, 150, alpha=0.35 * k)
            lab(c, 'OLDER SUBS: 5', 360, 650, 48, WH, k, 'center', 'anton')
            lab(c, 'NOW: 2', 1660, 650, 70, OR, clamp((s_ - 0.3) / 0.3), 'center', 'anton')
        else:
            s_ = t - C.L(8)
            text(c, 'FLY-BY-WIRE', 960, 210, 100, 'anton', OR, clamp(s_ / 0.3), shadow=0.4)
            for i, (x0, y0) in enumerate(((830, 500), (1090, 500))):
                pts = [(x0, y0), (x0, 470), (1700, 470), (1700, 300)]
                flow(c, pts, t, color=OR, speed=260, gap=60, u=clamp(s_ / 0.6), base_a=0.5)
            F2 = sub_frame(330, 1700, 260)
            sub_side(c, F2, t, inner=0.0, w=2.5, bow_pl=-12 * math.sin(t * 2), st_pl=-12 * math.sin(t * 2),
                     hi={'planes': 1.0}, a=clamp(s_ / 0.4))

    def Hp(c, t, st):  # staying down for months takes serious power
        bp_open(c, 960, 520, zp(st, 0.05))
        darken(c, 0.55)
        F = sub_frame(1600, 960, 520)
        sub_side(c, F, t, inner=1.0, tanks=(1, 1), hi={'reactor': clamp((st - 1.0) / 0.6), 'shaft': 0.6})
        bp_close(c)
        text(c, 'STAYING DOWN FOR MONTHS', 960, 200, 70, 'anton', WH, clamp(st / 0.4), shadow=0.4)
        k = clamp((st - 1.6) / 0.4)
        text(c, 'TAKES SERIOUS POWER', 960, 840, 64, 'anton', OR, k, shadow=0.4)

    shots = [(0, A), (C.cut(1), B), (C.cut(3), Cc), (C.cut(4), Dd), (C.cut(5), E), (C.cut(6), Fp), (C.cut(7), G),
             (C.cut(9), Hp)]
    return lambda c, t: run_shots(c, t, shots)


# ======================================================================= 3 THE REACTOR
RX, RY = 380, 540
SGX, SGY = 820, 490
TX, TY = 1300, 490
PX = 1760


def plant(c, t, st, stage, a=1.0):
    rv = skia.Path()
    rv.addRRect(skia.RRect.MakeRectXY(skia.Rect(RX - 110, RY - 200, RX + 110, RY + 200), 90, 90))
    art(c, rv, a, 5)
    core = skia.Path()
    core.addRect(skia.Rect(RX - 60, RY - 60, RX + 60, RY + 120))
    glow(c, core, a * (0.7 + 0.3 * math.sin(st * 5)), fill_a=0.45)
    for i in range(5):
        xx = RX - 50 + i * 25
        c.drawLine(xx, RY - 50, xx, RY + 110, P(WH, 0.5 * a, stroke=3))
    lab(c, 'REACTOR', RX, RY - 225, 40, WH, a, align='center')
    lab(c, 'URANIUM FUEL', RX, RY + 250, 34, OR, a, align='center')
    if stage >= 1:
        u1 = clamp(st / 1.2) if stage == 1 else 1.0
        loop = [(RX + 110, RY - 120), (SGX - 90, RY - 120), (SGX - 90, RY + 140), (RX + 110, RY + 140)]
        flow(c, loop + [loop[0]], t, color=OR, u=u1, speed=160, a=a)
        sg = skia.Path()
        sg.addRRect(skia.RRect.MakeRectXY(skia.Rect(SGX - 90, SGY - 220, SGX + 90, SGY + 230), 60, 60))
        art(c, sg, clamp(u1 * 2) * a, 5)
        lab(c, 'STEAM', SGX, SGY - 282, 36, WH, clamp(u1 * 2) * a, align='center')
        lab(c, 'GENERATOR', SGX, SGY - 244, 36, WH, clamp(u1 * 2) * a, align='center')
        # pressurizer gauge
        gx, gy = 600, 300
        c.drawCircle(gx, gy, 46, P(HULLF, a))
        c.drawCircle(gx, gy, 46, P(LB, a, stroke=3))
        an = math.radians(200 + 130 * clamp(u1 * 1.4) + 3 * math.sin(t * 9))
        c.drawLine(gx, gy, gx + 34 * math.cos(an), gy + 34 * math.sin(an), P(OR, a, stroke=4))
        c.drawLine(gx, gy + 46, gx, RY - 120, P(LB, a, stroke=3))
    if stage >= 2:
        u2 = clamp(st / 1.0) if stage == 2 else 1.0
        for i in range(7):
            yy = SGY - 150 + i * 50
            c.drawLine(SGX - 60, yy, SGX + 60, yy + 18, P(OR, 0.6 * a, stroke=3))
        steam = [(SGX + 90, SGY - 160), (TX - 140, SGY - 160), (TX - 140, TY - 40)]
        flow(c, steam, t, color=WH, u=u2, speed=220, gap=60, base_a=0.5, a=a)
        ret = [(TX - 60, TY + 140), (TX - 60, SGY + 200), (SGX + 90, SGY + 200)]
        flow(c, ret, t, color=WATER, u=u2, speed=120, base_a=0.5, a=a)
        for i in range(8):
            ph = (st * 0.9 + i * 0.125) % 1.0
            c.drawCircle(lerp(SGX + 100, TX - 150, ph), SGY - 160 + 10 * math.sin(ph * 12 + i), 9, P(WH, 0.5 * (1 - ph) * a))
    if stage == 2:
        tb = poly([(TX - 140, TY - 90), (TX + 120, TY - 150), (TX + 120, TY + 150), (TX - 140, TY + 90)])
        art(c, tb, 0.4 * a, 4)
    if stage >= 3:
        tb = poly([(TX - 140, TY - 90), (TX + 120, TY - 150), (TX + 120, TY + 150), (TX - 140, TY + 90)])
        art(c, tb, a, 5)
        for i in range(7):
            ang = st * 9 + i * 2 * math.pi / 7
            xx = TX - 120 + i * 36
            hh = 70 + i * 9
            c.drawLine(xx, TY - hh * math.cos(ang) * 0.9, xx, TY + hh * math.cos(ang) * 0.9, P(LB, 0.9 * a, stroke=6))
        lab(c, 'TURBINES', TX - 10, TY - 190, 40, WH, a, align='center')
        c.drawLine(TX + 120, TY, PX, TY, P(LB, a, stroke=10))
        for i in range(6):
            xx = TX + 140 + ((st * 220 + i * 60) % 360)
            c.drawLine(xx, TY - 12, xx - 16, TY + 12, P(OR, 0.9 * a, stroke=4))
        lab(c, 'PROPELLER SHAFT', TX + 330, TY - 34, 34, OR, a, align='center')
        gy = TY + 270
        rrect(c, TX - 40, gy - 50, TX + 160, gy + 50, 14, P(HULLF, a))
        rrect(c, TX - 40, gy - 50, TX + 160, gy + 50, 14, P(LB, a, stroke=4))
        c.drawLine(TX + 30, TY + 150, TX + 30, gy - 50, P(LB, a, stroke=6))
        lab(c, 'GENERATOR', TX + 60, gy + 14, 34, WH, a, align='center')
        bolt(c, TX + 160, gy, TX + 420, gy, t, seed=3, a=a)
        lab(c, 'ELECTRICITY', TX + 420, gy + 66, 36, OR, a, align='center')


def atom_split(c, x, y, t0, a=1.0, s=1.0):
    """neutron hits a big nucleus, it splits into two plus neutrons; t0 = time since start, loops every 2.4 s."""
    ph = (t0 % 2.4) / 2.4
    if ph < 0.35:
        nx = lerp(x - 260 * s, x - 70 * s, ph / 0.35)
        c.drawCircle(nx, y, 12 * s, P(WH, a))
        c.drawCircle(x, y, 60 * s, P(LB, a, stroke=4))
        c.drawCircle(x, y, 60 * s, P(HULLF, 0.6 * a))
    else:
        u = eout((ph - 0.35) / 0.65)
        for sg in (-1, 1):
            c.drawCircle(x + sg * 70 * u * s, y + sg * 30 * u * s, 42 * s, P(HULLF, 0.7 * a))
            c.drawCircle(x + sg * 70 * u * s, y + sg * 30 * u * s, 42 * s, P(LB, a, stroke=4))
        for k in range(3):
            an = -0.8 + k * 0.8
            c.drawCircle(x + math.cos(an) * 200 * u * s, y + math.sin(an) * 200 * u * s, 10 * s, P(WH, a * (1 - u * 0.5)))
        c.drawCircle(x, y, 90 * u * s, P(OR, a * (1 - u) * 0.8, blur=14))
        c.drawCircle(x, y, 140 * u * s, P(OR, a * (1 - u), stroke=5))


def scene_c3(C):
    def A(c, t, st):   # one reactor splits uranium atoms to make heat
        F = sub_frame(1600, 960, 560)
        rx, ry = F(177, -1)
        u = eio(clamp(st / 2.2))
        z = lerp(1.0, 1.7, u)
        bp_open(c, rx, ry, z, ox=lerp(0, 700 - rx, u), oy=lerp(0, 560 - ry, u))
        darken(c, 0.3)
        sub_side(c, F, t, inner=1.0, hi={'reactor': clamp((st - 0.6) / 0.6)})
        bp_close(c)
        k = clamp((st - 1.8) / 0.4)
        if k > 0:
            c.drawCircle(1400, 520, 230, P(BG1, 0.85 * k))
            c.drawCircle(1400, 520, 230, P(OR, k, stroke=4))
            c.save()
            c.clipRect(skia.Rect(1170, 290, 1630, 750))
            atom_split(c, 1400, 520, st - 1.8, k, 0.9)
            c.restore()
            lab(c, 'SPLITTING ATOMS = HEAT', 1400, 820, 44, OR, k, 'center', 'anton')

    def B(c, t, st):   # stages: pressurized loop / second loop steam / turbines
        if t < C.L(2) - 0.12:
            stage, s0, f = 1, C.cut(1), (700, 500)
        elif t < C.L(3) - 0.12:
            stage, s0, f = 2, C.L(2) - 0.12, (930, 520)
        else:
            stage, s0, f = 3, C.L(3) - 0.12, (1080, 540)
        s_ = t - s0
        z = [1.0, 1.0, 1.0, 0.95][stage]
        bp_open(c, f[0], f[1], z * zp(s_, 0.03, 4.0), ox=960 - f[0], oy=540 - f[1])
        plant(c, t, s_, stage)
        bp_close(c)
        if stage == 1:
            tag(c, 'SO MUCH PRESSURE IT CAN\'T BOIL', 1000, 880, 44, eout(clamp((s_ - 1.0) / 0.4)))
        elif stage == 2:
            tag(c, 'SEALED LOOP  →  SEPARATE STEAM LOOP', 960, 880, 40, eout(clamp((s_ - 0.8) / 0.4)), color=WH)

    def Cc(c, t, st):  # burns nothing, never needs air
        bp_open(c, 960, 520, zp(st, 0.03))
        bp_close(c)
        c.drawLine(960, 180, 960, 820, P(LB, 0.5, stroke=3))
        # diesel
        k1 = eout(clamp(st / 0.4))
        bx = skia.Rect(260, 400, 660, 680)
        rrect(c, bx.left(), bx.top(), bx.right(), bx.bottom(), 16, P(HULLF, k1))
        rrect(c, bx.left(), bx.top(), bx.right(), bx.bottom(), 16, P(LB, k1, stroke=4))
        for i in range(3):
            px_ = 330 + i * 130
            yy = 470 + 50 * abs(math.sin(t * 8 + i))
            c.drawRect(skia.Rect(px_, yy, px_ + 80, yy + 60), P(LB, k1, stroke=3))
        flow(c, [(120, 300), (300, 300), (300, 400)], t, color=AIRC, a=k1, speed=180)
        lab(c, 'AIR IN', 150, 280, 34, AIRC, k1, 'left')
        for i in range(6):
            ph = (st * 0.8 + i / 6) % 1.0
            c.drawCircle(640 + 60 * ph, 390 - 200 * ph, 14 + 26 * ph, P(GRAY_L, 0.5 * (1 - ph) * k1))
        lab(c, 'EXHAUST', 720, 200, 34, GRAY_L, k1, 'left')
        text(c, 'DIESEL ENGINE', 460, 760, 50, 'anton', WH, k1)
        text(c, 'BURNS FUEL: NEEDS AIR', 460, 815, 32, 'black', RED, k1)
        # reactor
        k2 = eout(clamp((st - 1.2) / 0.4))
        rv = skia.Path()
        rv.addRRect(skia.RRect.MakeRectXY(skia.Rect(1360, 330, 1560, 690), 80, 80))
        art(c, rv, k2, 5)
        core = skia.Path()
        core.addRect(skia.Rect(1410, 440, 1510, 620))
        glow(c, core, k2 * (0.75 + 0.25 * math.sin(t * 5)), 0.45)
        c.drawLine(1180, 300, 1290, 300, P(AIRC, 0.6 * k2, stroke=4))
        c.drawLine(1180, 260, 1300, 340, P(RED, k2, stroke=7))
        c.drawLine(1180, 340, 1300, 260, P(RED, k2, stroke=7))
        lab(c, 'NO AIR', 1240, 230, 34, RED, k2, 'center')
        text(c, 'NUCLEAR REACTOR', 1460, 760, 50, 'anton', OR, k2)
        text(c, 'BURNS NOTHING: NEEDS NO AIR', 1460, 815, 32, 'black', WH, k2)

    def Dd(c, t, st):  # Nautilus, 62,000 miles = 2.5 trips around the Earth
        bp_open(c, 960, 540, zp(st, 0.03))
        gx, gy, gr = 960, 560, 230
        c.drawCircle(gx, gy, gr, P(HULLF))
        c.drawCircle(gx, gy, gr, P(LB, 1, stroke=4))
        for i in range(1, 6):
            yy = gy - gr + i * gr / 3
            hw = math.sqrt(max(0, gr ** 2 - (yy - gy) ** 2))
            c.drawLine(gx - hw, yy, gx + hw, yy, P(LB2, 0.6, stroke=2))
        rot = t * 0.4
        for i in range(6):
            ph = (i / 6 + rot / (2 * math.pi)) % 1.0
            ex = gr * math.cos(ph * 2 * math.pi)
            if math.sin(ph * 2 * math.pi) > 0:
                c.drawOval(skia.Rect(gx - abs(ex), gy - gr, gx + abs(ex), gy + gr), P(LB2, 0.5, stroke=2))
        miles = 62000 * eio(clamp((t - C.L(5) - 0.6) / (C.ld[5] + C.ld[6] - 0.6)))
        laps = miles / 24901.0
        pth = skia.Path()
        n = int(laps * 90)
        for i in range(n + 1):
            f = i / 90.0
            an = f * 2 * math.pi - math.pi / 2
            rr = gr + 30 + f * 26
            x_, y_ = gx + rr * math.cos(an), gy + rr * 0.5 * math.sin(an) - (f * 20)
            if i == 0:
                pth.moveTo(x_, y_)
            else:
                pth.lineTo(x_, y_)
        if n > 0:
            c.drawPath(pth, P(OR, 0.4, stroke=10, blur=5))
            c.drawPath(pth, P(OR, 1, stroke=4))
            Fm = sub_frame(70, x_, y_)
            sub_side(c, Fm, t, inner=0, w=2)
        bp_close(c)
        text(c, 'NAUTILUS, FIRST NUCLEAR SUB', 960, 160, 46, 'black', WH, clamp(st / 0.4))
        counter(c, '%s MILES' % fmt(miles), 960, 260, 90, OR, clamp(st / 0.3))
        lab(c, 'BEFORE ITS FIRST REFUELING', 960, 305, 30, LB, clamp(st / 0.3), 'center')
        if t > C.L(6):
            lab(c, '%.1f TRIPS AROUND THE EARTH' % min(2.5, laps), 960, 880, 54, WH, fa(C, 6, t, 0.3), 'center', 'anton')

    def E(c, t, st):   # guess -> never
        bp_open(c, 960, 540, zp(st, 0.03))
        F = sub_frame(900, 960, 660)
        sub_side(c, F, t, inner=1.0, hi={'reactor': 1.0})
        bp_close(c)
        if t < C.L(8) - 0.05:
            text(c, 'HOW OFTEN DOES IT REFUEL?', 960, 240, 92, 'anton', WH, eout(st / 0.4), shadow=0.4)
            k = back(clamp((st - 0.4) / 0.4))
            big(c, '?', 960, 470, 200, OR, 1 if k > 0 else 0, pop_k=k)
            text(c, 'GUESS', 960, 860, 50, 'black', LB, clamp((st - 1.2) / 0.3))
        else:
            s_ = t - C.L(8)
            k = back(clamp(s_ / 0.3))
            fill(c, '#000000', 0.35)
            big(c, 'NEVER.', 960, 430, 280, OR, 1, pop_k=k)

    def Fq(c, t, st):  # designed to last all 33 years
        bp_open(c, 960, 540, zp(st, 0.03))
        bp_close(c)
        n = 33 * eio(clamp((st - 0.3) / 2.6))
        counter(c, '%d YEARS' % n, 960, 330, 190, OR, clamp(st / 0.3))
        text(c, 'ONE CORE, DESIGNED FOR THE SUB\'S WHOLE LIFE', 960, 420, 44, 'black', WH, clamp((st - 0.4) / 0.4))
        x0, x1, y = 300, 1620, 640
        c.drawLine(x0, y, x1, y, P(LB, 1, stroke=4))
        for yr in range(0, 34, 3):
            xx = lerp(x0, x1, yr / 33)
            c.drawLine(xx, y - 12, xx, y + 12, P(LB, 1, stroke=3))
            if yr % 6 == 0:
                lab(c, 'YR %d' % yr, xx, y + 52, 28, LB, 1, 'center')
        xx = lerp(x0, x1, n / 33)
        Fm = sub_frame(190, xx, y - 52)
        sub_side(c, Fm, t, inner=0, w=2.5)
        # fuel gauge that never drops
        rrect(c, 560, 760, 1360, 800, 20, P(HULLF))
        rrect(c, 560, 760, 1360, 800, 20, P(LB, 1, stroke=3))
        rrect(c, 566, 766, 1354, 794, 14, P(OR, 0.9))
        lab(c, 'FUEL', 520, 792, 34, WH, 1, 'right', 'black')

    def G(c, t, st):   # turbines make noise
        bp_open(c, 960, 520, zp(st, 0.04))
        darken(c, 0.45)
        F = sub_frame(1500, 960, 520)
        sub_side(c, F, t, inner=1.0, hi={'engine': 1.0}, spin=2.0)
        ex, ey = F(134, 0)
        sound_rings(c, ex, ey, t, a=clamp((st - 0.5) / 0.4), n=5, rmax=700, speed=0.45, color=RED, w=4)
        bp_close(c)
        text(c, 'NOISE', 960, 220, 130, 'anton', RED, clamp((st - 0.8) / 0.3), shadow=0.4)
        text(c, 'GETS SUBMARINES CAUGHT', 960, 850, 56, 'anton', WH, clamp((t - C.L(10) - C.ld[10] * 0.45) / 0.4), shadow=0.4)

    shots = [(0, A), (C.cut(1), B), (C.cut(4), Cc), (C.cut(5), Dd), (C.cut(7), E), (C.cut(9), Fq), (C.cut(10), G)]
    return lambda c, t: run_shots(c, t, shots)


# ======================================================================= 4 THE PROPULSOR
def propulsor_cut(c, cx, cy, s, t, a=1.0, spin=1.0, flow_a=1.0, noise=0.0):
    """big cutaway of a ducted pump-jet: water flows right -> left (sub moves to the right)."""
    # hub (tail cone) from the right
    hub = poly([(cx + 520 * s, cy - 150 * s), (cx + 80 * s, cy - 70 * s), (cx - 120 * s, cy - 40 * s), (cx - 220 * s, cy - 18 * s),
                (cx - 220 * s, cy + 18 * s), (cx - 120 * s, cy + 40 * s), (cx + 80 * s, cy + 70 * s), (cx + 520 * s, cy + 150 * s)])
    art(c, hub, a, 4)
    # duct (sectioned, top and bottom)
    for sg in (-1, 1):
        d = poly([(cx - 260 * s, cy + sg * 205 * s), (cx + 200 * s, cy + sg * 250 * s), (cx + 230 * s, cy + sg * 228 * s),
                  (cx + 200 * s, cy + sg * 196 * s), (cx - 250 * s, cy + sg * 178 * s)])
        c.drawPath(d, P(HULLF, a))
        c.drawPath(d, P(OR, a, stroke=4))
        pth = skia.Path()
        for i in range(8):
            xx = cx - 230 * s + i * 56 * s
            pth.moveTo(xx, cy + sg * 186 * s)
            pth.lineTo(xx + 30 * s, cy + sg * 236 * s)
        c.drawPath(pth, P(OR, 0.4 * a, stroke=2))
    # stator vanes (fixed) and rotor blades (spinning)
    for i in range(5):
        xx = cx + 120 * s + i * 4 * s
        c.drawLine(xx, cy - 180 * s, xx - 20 * s, cy - 70 * s, P(LB2, a, stroke=3))
        c.drawLine(xx, cy + 180 * s, xx - 20 * s, cy + 70 * s, P(LB2, a, stroke=3))
    for i in range(7):
        an = t * 6 * spin + i * 2 * math.pi / 7
        yy = math.sin(an)
        wid = 10 + 22 * abs(math.cos(an))
        x_ = cx - 40 * s
        y0 = cy + yy * 60 * s
        y1 = cy + yy * 178 * s
        col_ = OR if math.cos(an) > 0 else LB
        c.drawLine(x_, y0, x_ - wid * s * 0.6, y1, P(col_, a, stroke=max(3, wid * s * 0.4)))
    # flow
    if flow_a > 0:
        for row in range(-3, 4):
            if row == 0:
                continue
            yy = cy + row * 48 * s
            pts = [(cx + 700 * s, yy * 1.0 + (yy - cy) * 0.25), (cx + 220 * s, yy), (cx - 260 * s, yy), (cx - 760 * s, cy + (yy - cy) * 0.85)]
            flow(c, pts, t, color=WATER, a=flow_a * a, speed=260, gap=80, base_a=0.25, size=14)
    if noise > 0:
        sound_rings(c, cx - 40 * s, cy, t, a=noise * a, n=3, rmax=240 * s, speed=0.5, color=WH, w=2)


def scene_c4(C):
    def A(c, t, st):   # no ordinary propeller
        k = 7.5
        F = Frame(960 - 50 * k, 520, k)
        bp_open(c, 960, 520, zp(st, 0.04))
        darken(c, 0.35)
        sub_side(c, F, t, inner=0.0)
        g = clamp((st - 0.8) / 0.5)
        if g > 0:
            cx_, cy_ = F(-14, 0)
            for i in range(3):
                an = i * 2 * math.pi / 3 + t * 0.5
                pth = skia.Path()
                pth.addOval(skia.Rect(-30, -150, 30, 0))
                c.save()
                c.translate(cx_ - 180, cy_)
                c.rotate(math.degrees(an))
                pg = P(WH, 0.7 * g, stroke=3)
                pg.setPathEffect(skia.DashPathEffect.Make([12, 8], 0))
                c.drawPath(pth, pg)
                c.restore()
            c.drawLine(cx_ - 360, cy_ - 180, cx_, cy_ + 180, P(RED, g, stroke=9))
            c.drawLine(cx_ - 360, cy_ + 180, cx_, cy_ - 180, P(RED, g, stroke=9))
        callout(c, *F(8, 9.5), 1240, 230, 'DUCTED PROPULSOR', clamp((st - 1.6) / 1.0), OR, 44)
        bp_close(c)
        text(c, 'NO ORDINARY PROPELLER', 600, 860, 56, 'anton', WH, clamp((st - 1.0) / 0.4), shadow=0.4)

    def B(c, t, st):   # turbines turn one long shaft
        bp_open(c, 960, 520, zp(st, 0.03))
        darken(c, 0.3)
        F = sub_frame(1650, 960, 520)
        sub_side(c, F, t, inner=1.0, hi={'engine': 0.8, 'shaft': 1.0, 'prop': 0.6})
        bp_close(c)
        callout(c, *F(60, 0), 520, 780, 'ONE LONG SHAFT', clamp((st - 0.6) / 1.0), OR, 46)
        callout(c, *F(134, 8), 980, 230, 'TURBINES', clamp((st - 0.3) / 1.0), WH, 42)

    def Cc(c, t, st):  # pump-jet: blades in a duct; more efficient, harder to hear
        bp_open(c, 960, 500, zp(st, 0.03))
        darken(c, 0.25)
        propulsor_cut(c, 1000, 480, 1.0, t, noise=fa(C, 3, t, 0.6) * 0.5)
        bp_close(c)
        k = clamp((st - 0.6) / 1.0)
        callout(c, 1020, 270, 1400, 240, 'DUCT', k, OR, 42)
        callout(c, 960, 600, 640, 820, 'SPINNING BLADES', clamp((st - 1.2) / 1.0), WH, 42)
        callout(c, 1130, 320, 1500, 820, 'FIXED VANES', clamp((st - 1.8) / 1.0), LB, 36)
        lab(c, 'WATER', 1760, 440, 34, WATER, k, 'center', 'black')
        if t > C.L(3) - 0.1:
            k3 = eout(fa(C, 3, t, 0.4))
            tag(c, 'MORE EFFICIENT  ·  MUCH QUIETER', 900, 190, 42, k3, color=WH)

    def Dd(c, t, st):  # 25+ knots, real number secret
        bp_open(c, 960, 520, 1.0)
        darken(c, 0.4)
        F = sub_frame(1300, 960, 600 + 4 * math.sin(st * 2))
        for i in range(14):
            ph = (st * 1.6 + i / 14) % 1.0
            y = 380 + (i * 37) % 420
            x = 2000 - 2300 * ph
            c.drawLine(x, y, x + 180, y, P(LB, 0.35, stroke=3))
        sub_side(c, F, t, inner=0.0)
        bubbles(c, *F(2, 0), t, n=8, spread=20, rise=60, a=0.6, seed=4, speed=1.5)
        bp_close(c)
        kn = 25 * eout(clamp((st - 0.3) / 1.2))
        counter(c, '%d+ KNOTS' % kn, 960, 270, 150, OR, clamp(st / 0.3), label='TOP SPEED (OFFICIAL)', lsize=34)
        if t > C.L(5) - 0.1:
            redact(c, 960, 880, 760, 70, (t - C.L(5)) / 0.7, 'REAL NUMBER: SECRET', 44)

    def E(c, t, st):   # 28+ mph, faster than neighborhood speed limits
        bp_open(c, 960, 540, 1.0)
        bp_close(c)
        c.drawLine(0, 400, W, 400, P(LB, 1, stroke=4))
        for i in range(12):
            xx = (i * 200 - st * 260) % 2200 - 100
            c.drawLine(xx, 360, xx + 90, 360, P(LB, 0.6, stroke=4))
        sea_fill(c, 470, t, wave=5)
        # speed limit sign scrolls past slowly
        sx, sy = 1500 - 120 * st, 140
        rrect(c, sx - 90, sy - 70, sx + 90, sy + 120, 10, P(WH))
        rrect(c, sx - 82, sy - 62, sx + 82, sy + 112, 8, P('#111111', 1, stroke=4))
        text(c, 'SPEED', sx, sy - 22, 30, 'black', '#111111')
        text(c, 'LIMIT', sx, sy + 10, 30, 'black', '#111111')
        text(c, '25', sx, sy + 92, 80, 'anton', '#111111')
        c.drawLine(sx, sy + 120, sx, 390, P(LB, 1, stroke=6))
        # car at the speed limit falls behind the sub
        cxp = 900 - 45 * st
        car = poly([(cxp - 90, 390), (cxp - 90, 360), (cxp - 50, 356), (cxp - 30, 330), (cxp + 40, 330), (cxp + 60, 356),
                    (cxp + 95, 362), (cxp + 95, 390)])
        art(c, car, 1, 3)
        for wx in (cxp - 55, cxp + 60):
            c.drawCircle(wx, 392, 16, P(HULLF))
            c.drawCircle(wx, 392, 16, P(LB, 1, stroke=3))
        lab(c, '25 MPH', cxp, 310, 34, WH, 1, 'center', 'black')
        sxp = 700 + 60 * st
        F = sub_frame(820, sxp, 700)
        sub_side(c, F, t, inner=0.0)
        for i in range(8):
            ph = (st * 1.4 + i / 8) % 1.0
            y = 560 + (i * 41) % 260
            x = 1950 - 2200 * ph
            c.drawLine(x, y, x + 120, y, P(LB, 0.3, stroke=3))
        lab(c, '28+ MPH', sxp, 880, 64, OR, clamp(st / 0.3), 'center', 'anton')
        lab(c, 'UNDERWATER', sxp, 560, 34, WH, clamp((st - 0.6) / 0.3), 'center', 'black')

    def Fh(c, t, st):  # rubbery tiles soak up sound
        bp_open(c, 960, 520, zp(st, 0.04))
        darken(c, 0.25)
        k = 9.0
        F = Frame(960 - 230 * k, 760, k)
        hull = hull_path(F)
        art(c, hull, 1, 5)
        c.save()
        c.clipPath(hull, doAntiAlias=True)
        n_on = clamp((t - C.L(8) + 0.2) / (C.ld[8] * 0.9)) if t > C.L(8) - 0.2 else 0.0
        rnd = random.Random(8)
        cells = []
        for gy in range(140, 900, 46):
            for gx in range(-20, 1960, 64):
                cells.append((gx + (23 if (gy // 46) % 2 else 0), gy, rnd.random()))
        for (gx, gy, rv) in cells:
            if rv < n_on:
                rrect(c, gx, gy, gx + 58, gy + 40, 8, P('#203a5c', 1))
                rrect(c, gx, gy, gx + 58, gy + 40, 8, P(OR, 0.9, stroke=2))
        c.restore()
        for i in range(3):
            ph = (st * 0.6 + i / 3) % 1.0
            yy = lerp(1000, 620, ph)
            rect = skia.Rect(960 - 300, yy - 60, 960 + 300, yy + 60)
            c.drawArc(rect, 200, 140, False, P(WH, 0.7 * (1 - n_on) * ph, stroke=4))
        bp_close(c)
        text(c, 'THE HULL FIGHTS NOISE', 960, 200, 80, 'anton', WH, clamp(st / 0.4), shadow=0.4)
        if t > C.L(8):
            text(c, 'RUBBERY TILES SOAK UP SOUND', 960, 280, 52, 'black', OR, fa(C, 8, t, 0.4))

    def G(c, t, st):   # pings bounce off steel, tiles absorb
        bp_open(c, 960, 520, 1.0)
        bp_close(c)
        for row, (label, y, absorb) in enumerate((('BARE STEEL: ECHO', 330, False), ('WITH TILES: ABSORBED', 720, True))):
            wx = 500
            c.drawRect(skia.Rect(wx - 30, y - 150, wx, y + 150), P(HULLF))
            c.drawRect(skia.Rect(wx - 30, y - 150, wx, y + 150), P(LB, 1, stroke=4))
            if absorb:
                for i in range(7):
                    c.drawRect(skia.Rect(wx, y - 147 + i * 42, wx + 20, y - 111 + i * 42), P(OR, 0.9))
            for i in range(3):
                ph = ((st * 0.55) + i / 3) % 1.0
                if ph < 0.5:
                    x = lerp(1700, wx + 30, ph / 0.5)
                    rect = skia.Rect(x - 120, y - 120, x + 120, y + 120)
                    c.drawArc(rect, 140, 80, False, P(WH, 0.9, stroke=5))
                else:
                    q = (ph - 0.5) / 0.5
                    if not absorb:
                        x = lerp(wx + 30, 1500, q)
                        rect = skia.Rect(x - 120, y - 120, x + 120, y + 120)
                        c.drawArc(rect, -40, 80, False, P(RED, 0.9 * (1 - q), stroke=5))
                    else:
                        c.drawCircle(wx + 10, y, 40 * q + 10, P(OR, 0.6 * (1 - q), blur=8))
            lab(c, label, 1180, y - 170, 48, RED if not absorb else OR, clamp((st - 0.3 - row * 0.4) / 0.3), 'center', 'anton')
        lab(c, 'SONAR PING', 1700, 520, 32, WH, clamp(st / 0.3), 'center', 'black')

    def Hl(c, t, st):  # it listens
        bp_open(c, 960, 520, zp(st, 0.04))
        darken(c, 0.6)
        F = sub_frame(1300, 900, 600)
        sub_side(c, F, t, inner=0.0, hi={'sonar': 0.6})
        bx, by = F(LEN, 0)
        for i in range(3):
            ph = (st * 0.5 + i / 3) % 1.0
            x = lerp(1950, bx + 20, ph)
            rect = skia.Rect(x - 160, by - 160, x + 160, by + 160)
            c.drawArc(rect, 140, 80, False, P(WH, 0.8 * ph, stroke=4))
        bp_close(c)
        k = clamp((t - C.L(10) - C.ld[10] * 0.7) / 0.3)
        text(c, 'IT LISTENS', 960, 260, 140, 'anton', OR, k, shadow=0.4)

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cc), (C.cut(4), Dd), (C.cut(6), E), (C.cut(7), Fh), (C.cut(9), G),
             (C.cut(10), Hl)]
    return lambda c, t: run_shots(c, t, shots)


# ======================================================================= 5 SONAR
def scene_c5(C):
    RY0, RY1 = 150, 870
    fy = lambda ft: lerp(RY0, RY1, ft / 1000.0)

    def A(c, t, st):   # below 650 ft sunlight barely reaches
        bp_open(c, 960, 520, 1.0)
        c.drawRect(skia.Rect(0, RY0, W, H), P(shader=lin(0, RY0, 0, fy(700), [('#8cc4ff', 0.35), (DARK, 0.97)])))
        sea_fill(c, RY0, t, wave=4)
        for i in range(7):
            x0 = 600 + i * 170 + 20 * math.sin(t * 0.7 + i)
            pth = poly([(x0, RY0), (x0 + 50, RY0), (x0 - 60, fy(520)), (x0 - 120, fy(520))])
            c.drawPath(pth, P(shader=lin(0, RY0, 0, fy(520), [('#ffffff', 0.18), ('#ffffff', 0.0)])))
        depth_ruler(c, 300, RY0, RY1, 1000, 50, label_every=200)
        dd = lerp(300, 820, eio(clamp(st / 3.6)))
        F = sub_frame(560, 1150, fy(dd))
        sub_side(c, F, t, inner=0.0, a=lerp(1.0, 0.55, clamp((dd - 600) / 200)))
        k = clamp((st - 0.6) / 0.5)
        pd = P(OR, k, stroke=3)
        pd.setPathEffect(skia.DashPathEffect.Make([18, 12], 0))
        c.drawLine(320, fy(650), 1800, fy(650), pd)
        bp_close(c)
        lab(c, '650 FT: SUNLIGHT BARELY REACHES', 360, fy(650) - 16, 40, OR, k, 'left', 'anton')

    def B(c, t, st):   # no windows; finds its way by sound
        bp_open(c, 960, 520, zp(st, 0.04))
        c.drawRect(skia.Rect(-200, -200, 2200, 1400), P(DARK, 0.9))
        F = sub_frame(1300, 960, 520)
        sub_side(c, F, t, inner=0.0, a=0.6, hi={'sonar': 0.5})
        for i, (x, y) in enumerate(((300, 260), (1650, 300), (1500, 800))):
            sound_rings(c, x, y, t, a=0.5 * clamp((st - 0.8) / 0.5), n=3, rmax=420, speed=0.4, seed=i)
        bp_close(c, 0.6)
        text(c, 'NO WINDOWS', 960, 230, 110, 'anton', WH, clamp(st / 0.4), shadow=0.4)
        text(c, 'IT FINDS ITS WAY BY SOUND', 960, 830, 56, 'anton', OR, fa(C, 1, t, 0.4, C.ld[1] * 0.5), shadow=0.4)

    def Cc(c, t, st):  # passive sonar: ships, whales, waves
        bp_open(c, 960, 520, zp(st, 0.03))
        c.drawRect(skia.Rect(-200, 200, 2200, 1400), P(shader=lin(0, 200, 0, 900, [(SEA, 0.5), (DARK, 0.9)])))
        sea_fill(c, 200, t, wave=6)
        ship_side(c, 1450 - 20 * st, 200, 0.9)
        whale(c, 420 + 15 * st, 520, 0.9, t=t)
        F = sub_frame(820, 1000, 770)
        lit = lambda kk, j: 0.5 + 0.5 * math.sin(t * 6 - kk * 0.5)
        sub_side(c, F, t, inner=0.0, sonar_lit=lit if st > 1.0 else None)
        sa = clamp((st - 0.3) / 0.5)
        sound_rings(c, 1480 - 20 * st, 215, t, a=sa, n=4, rmax=560, speed=0.35, color=WH)
        sound_rings(c, 470 + 15 * st, 520, t, a=sa, n=4, rmax=520, speed=0.3, color=LB, seed=2)
        for x in (700, 1000):
            sound_rings(c, x, 205, t, a=0.4 * sa, n=2, rmax=300, speed=0.3, color=LB2, seed=x)
        bp_close(c)
        tag(c, 'PASSIVE SONAR: IT JUST LISTENS', 960, 885, 46, eout(clamp((st - 0.5) / 0.4)))
        if t > C.L(3):
            k3 = fa(C, 3, t, 0.3)
            lab(c, 'SHIP', 1460, 330, 40, WH, k3, 'center', 'anton')
            lab(c, 'WHALE', 420, 640, 40, LB, fa(C, 3, t, 0.3, 0.8), 'center', 'anton')
            lab(c, 'WAVES', 760, 300, 40, LB2, fa(C, 3, t, 0.3, 1.6), 'center', 'anton')

    def Dd(c, t, st):  # bow array of underwater microphones
        k = 10.0
        F = Frame(760 - 345 * k, 560, k)
        bp_open(c, 760, 560, zp(st, 0.03))
        darken(c, 0.5)
        bx = F(352, 0)[0]
        sub_side(c, F, t, inner=1.0, sonar_lit=lambda kk, j: 0.5 + 0.5 * math.sin(t * 7 - abs(kk) * 0.8 - j))
        for i in range(3):
            ph = (st * 0.45 + i / 3) % 1.0
            x = lerp(1950, F(377, 0)[0] + 20, ph)
            rect = skia.Rect(x - 240, 560 - 240, x + 240, 560 + 240)
            c.drawArc(rect, 135, 90, False, P(WH, 0.85 * ph, stroke=4))
        bp_close(c)
        callout(c, *F(364, -6), 1040, 860, 'ARRAY OF UNDERWATER MICROPHONES', clamp((st - 0.5) / 1.0), OR, 40)
        text(c, 'THE BOW', 380, 200, 64, 'anton', WH, clamp(st / 0.4), shadow=0.4)

    def E(c, t, st):   # older: air-filled sphere; newer: water-backed array, cheaper
        bp_open(c, 960, 520, zp(st, 0.02))
        bp_close(c)
        c.drawLine(960, 180, 960, 820, P(LB, 0.5, stroke=3))
        for side, (cx, label, sub_, ka) in enumerate(((480, 'OLDER SUBS', 'AIR-FILLED SPHERE', 0.0),
                                                       (1440, 'NEWER VIRGINIAS', 'WATER-BACKED ARRAY', 1.4))):
            k = eout(clamp((st - ka) / 0.4))
            if k <= 0:
                continue
            nose = skia.Path()
            nose.moveTo(cx - 380, 330)
            nose.lineTo(cx + 60, 330)
            nose.cubicTo(cx + 260, 330, cx + 330, 430, cx + 330, 520)
            nose.cubicTo(cx + 330, 610, cx + 260, 710, cx + 60, 710)
            nose.lineTo(cx - 380, 710)
            c.save()
            c.clipRect(skia.Rect(cx - 400, 200, cx + 400, 800))
            art(c, nose, k, 4)
            c.clipPath(nose, doAntiAlias=True)
            if side == 0:
                c.drawCircle(cx + 140, 520, 140, P(AIRC, 0.18 * k))
                c.drawCircle(cx + 140, 520, 140, P(WH, k, stroke=4))
                for kk in range(10):
                    an = kk * 0.63
                    c.drawCircle(cx + 140 + 110 * math.cos(an), 520 + 110 * math.sin(an), 7, P(WH, k))
            else:
                c.drawRect(skia.Rect(cx - 380, 340, cx + 330, 700), P(WATER, 0.25 * k))
                for j, rr in enumerate((150, 185)):
                    for kk in range(-7, 8):
                        an = kk * 0.17
                        c.drawCircle(cx + 60 + rr * math.cos(an), 520 + rr * math.sin(an), 7, P(OR, k))
            c.restore()
            text(c, label, cx, 230, 54, 'anton', WH, k)
            text(c, sub_, cx, 790, 42, 'black', OR if side else WH, k)
        k3 = eout(clamp((st - 3.2) / 0.4))
        tag(c, 'CHEAPER TO BUILD AND MAINTAIN', 1440, 870, 36, k3, color=GREEN, fg=WH)

    def Fs(c, t, st):  # side arrays like ears along the hull
        bp_open(c, 960, 520, zp(st, 0.04))
        darken(c, 0.55)
        F = sub_frame(1700, 960, 470)
        sub_side(c, F, t, inner=0.0, side_lit=lambda i: 0.5 + 0.5 * math.sin(t * 4 - i * 1.4), hi={'sonar': 0.6})
        for i in range(3):
            xm, ym = F(167 + i * 55, -12.5)
            sound_rings(c, xm, ym + 200, t, a=0.5, n=2, rmax=160, speed=0.6, arc=(225, 90), seed=i)
        bp_close(c)
        text(c, 'SIDE ARRAYS', 960, 220, 100, 'anton', OR, clamp(st / 0.4), shadow=0.4)
        text(c, 'LIKE EARS ALONG THE HULL', 960, 800, 56, 'anton', WH, clamp((st - 0.8) / 0.4), shadow=0.4)

    def G(c, t, st):   # computers + operators pick out ships from whales and waves
        bp_open(c, 960, 520, zp(st, 0.02))
        bp_close(c)
        x0, y0, x1, y1 = 360, 170, 1560, 820
        rrect(c, x0, y0, x1, y1, 20, P('#03101f'))
        rrect(c, x0, y0, x1, y1, 20, P(LB, 1, stroke=5))
        rnd = random.Random(int(t * 12))
        for i in range(260):
            xx = rnd.uniform(x0 + 20, x1 - 20)
            yy = rnd.uniform(y0 + 20, y1 - 20)
            c.drawCircle(xx, yy, 2, P(GREEN, 0.25))
        tracks = [('SHIP', 560, -0.25, WH, 0.4), ('WHALE', 980, 0.35, LB, 1.4), ('WAVES', 1330, 0.0, LB2, 2.4)]
        for (nm, xa, drift, col_, t0) in tracks:
            pth = skia.Path()
            for j in range(40):
                yy = y0 + 20 + j * (y1 - y0 - 40) / 39
                xx = xa + drift * (j * 16) + 6 * math.sin(j * 0.5 + t * 2 + xa)
                if j == 0:
                    pth.moveTo(xx, yy)
                else:
                    pth.lineTo(xx, yy)
            c.drawPath(pth, P(GREEN, 0.9, stroke=5))
            k = clamp((st - t0) / 0.4)
            if k > 0:
                c.drawPath(pth, P(OR, 0.4 * k, stroke=14, blur=6))
                tag(c, nm, xa + 40, y0 + 90, 40, k, color=OR, fg=WH)
        text(c, 'SONAR SCREEN', 960, 150, 36, 'black', LB, clamp(st / 0.3))

    def Hr(c, t, st):  # the coolest part is still coming: through solid ice
        bp_open(c, 960, 520, zp(st, 0.05))
        darken(c, 0.4)
        F = sub_frame(1300, 960, lerp(780, 690, eio(clamp(st / 4.0))))
        sub_side(c, F, t, inner=0.0)
        sx, _ = F(274, 0)
        ice_sheet(c, 360, t, crack=0.25 + 0.1 * math.sin(t * 3), cx=sx, thick=90)
        bp_close(c)
        tag(c, 'COMING UP: THROUGH SOLID ICE', 960, 520, 54, eout(clamp((st - 0.8) / 0.4)))

    def I(c, t, st):   # 145 people need something more basic: air
        bp_open(c, 960, 520, zp(st, 0.04))
        darken(c, 0.35)
        F = sub_frame(1650, 960, 470)
        sub_side(c, F, t, inner=1.0, people=1.0, hi={'o2': clamp((st - 2.4) / 0.5)})
        bp_close(c)
        counter(c, '145 PEOPLE', 960, 200, 80, WH, clamp(st / 0.3))
        k = back(clamp((t - C.L(9) - C.ld[9] * 0.8) / 0.35))
        big(c, 'AIR', 960, 820, 200, OR, 1 if k > 0 else 0, pop_k=k)

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cc), (C.cut(4), Dd), (C.cut(5), E), (C.cut(6), Fs), (C.cut(7), G),
             (C.cut(8), Hr), (C.cut(9), I)]
    return lambda c, t: run_shots(c, t, shots)


# ======================================================================= 6 AIR AND WATER
def o2_mol(c, x, y, s=1.0, a=1.0, color=AIRC):
    c.drawCircle(x - 14 * s, y, 16 * s, P(color, a, stroke=3))
    c.drawCircle(x + 14 * s, y, 16 * s, P(color, a, stroke=3))
    text(c, 'O2', x, y + 46 * s, 24 * s, 'black', color, a)


def co2_mol(c, x, y, s=1.0, a=1.0):
    c.drawCircle(x, y, 14 * s, P(GRAY_L, a))
    c.drawCircle(x - 24 * s, y, 11 * s, P(GRAY_L, 0.7 * a, stroke=3))
    c.drawCircle(x + 24 * s, y, 11 * s, P(GRAY_L, 0.7 * a, stroke=3))


def scene_c6(C):
    def A(c, t, st):   # makes its own oxygen from seawater
        bp_open(c, 960, 520, zp(st, 0.04))
        sea_fill(c, 330, t, deep=600)
        F = sub_frame(1300, 960, 560)
        sub_side(c, F, t, inner=0.0, hi={'o2': 1.0})
        k = clamp((st - 0.4) / 0.5)
        for i in range(6):
            ph = (st * 0.4 + i / 6) % 1.0
            x = 500 + i * 180
            o2_mol(c, x + 20 * math.sin(t + i), 760 - 280 * ph, 1.0, k * (1 - ph) * 0.9)
        bp_close(c)
        text(c, 'OXYGEN', 760, 235, 110, 'anton', AIRC, k, shadow=0.4)
        text(c, 'FROM SEAWATER', 1260, 235, 70, 'anton', WATER, clamp((st - 0.8) / 0.4), shadow=0.4)

    def B(c, t, st):   # distillers -> fresh water; drinking, cooking, showers
        bp_open(c, 960, 500, zp(st, 0.03))
        bp_close(c)
        # intake
        flow(c, [(80, 640), (360, 640)], t, color=WATER, speed=160)
        lab(c, 'SEAWATER', 220, 610, 34, WATER, 1, 'center', 'black')
        # boiler
        bl = skia.Path()
        bl.addRRect(skia.RRect.MakeRectXY(skia.Rect(370, 470, 620, 760), 40, 40))
        art(c, bl, 1, 4)
        c.drawRect(skia.Rect(380, 620, 610, 750), P(WATER, 0.5))
        for i in range(8):
            ph = (st * 1.2 + i / 8) % 1.0
            c.drawCircle(400 + i * 28, 740 - 120 * ph, 7, P(WH, 0.7 * (1 - ph), stroke=2))
        glow(c, poly([(390, 775), (600, 775), (600, 790), (390, 790)]), 0.8 + 0.2 * math.sin(t * 6), 0.5)
        lab(c, 'BOIL', 355, 540, 36, OR, 1, 'right', 'anton')
        # steam pipe -> condenser
        flow(c, [(495, 470), (495, 360), (900, 360), (900, 440)], t, color=WH, speed=200, gap=55)
        cd = skia.Path()
        cd.addRRect(skia.RRect.MakeRectXY(skia.Rect(800, 440, 1000, 640), 30, 30))
        art(c, cd, 1, 4)
        for i in range(5):
            yy = 470 + i * 34
            c.drawLine(820, yy, 980, yy + 14, P(WATER, 0.9, stroke=4))
        lab(c, 'COOL', 1020, 560, 36, WATER, 1, 'left', 'anton')
        # drips into tank
        for i in range(3):
            ph = (st * 1.4 + i / 3) % 1.0
            c.drawCircle(900, 650 + 120 * ph, 8, P(AIRC, 0.9))
        tk = skia.Rect(780, 780, 1020, 880)
        c.drawRect(tk, P(HULLF))
        c.drawRect(skia.Rect(782, 820, 1018, 878), P(AIRC, 0.45))
        c.drawRect(tk, P(LB, 1, stroke=4))
        lab(c, 'FRESH WATER', 1050, 840, 40, AIRC, 1, 'left', 'anton')
        text(c, 'DISTILLER', 700, 230, 80, 'anton', WH, clamp(st / 0.4), shadow=0.4)
        if t > C.L(2) - 0.1:
            for i, nm in enumerate(('DRINKING', 'COOKING', 'SHOWERS')):
                k = pop(t - C.L(2), 0.1 + i * C.ld[2] * 0.25, 0.35)
                if k <= 0:
                    continue
                x, y = 1500, 300 + i * 190
                c.save()
                c.translate(x, y)
                c.scale(k, k)
                rrect(c, -230, -70, 230, 70, 18, P(HULLF))
                rrect(c, -230, -70, 230, 70, 18, P(OR, 1, stroke=3))
                if i == 0:
                    c.drawPath(poly([(-190, -40), (-130, -40), (-140, 40), (-180, 40)]), P(AIRC, 1, stroke=4))
                elif i == 1:
                    c.drawRect(skia.Rect(-200, -10, -120, 40), P(AIRC, 1, stroke=4))
                    c.drawLine(-210, -10, -110, -10, P(AIRC, 1, stroke=4))
                else:
                    c.drawLine(-180, -45, -150, -30, P(AIRC, 1, stroke=5))
                    for j in range(4):
                        c.drawLine(-160 + j * 10, -20, -170 + j * 12, 40, P(WATER, 0.9, stroke=3))
                text(c, nm, 40, 16, 46, 'anton', WH, 1)
                c.restore()

    def Cc(c, t, st):  # electrolysis
        bp_open(c, 960, 500, zp(st, 0.03))
        bp_close(c)
        x0, y0, x1, y1 = 640, 420, 1280, 820
        c.drawRect(skia.Rect(x0, y0 + 60, x1, y1), P(WATER, 0.45))
        c.drawRect(skia.Rect(x0, y0, x1, y1), P(LB, 1, stroke=5))
        ex = (800, 1120)
        on = clamp((t - C.L(3) - 0.6) / 0.4)
        for i, xx in enumerate(ex):
            c.drawRect(skia.Rect(xx - 16, y0 - 60, xx + 16, y1 - 60), P(HULLF))
            c.drawRect(skia.Rect(xx - 16, y0 - 60, xx + 16, y1 - 60), P(OR if on > 0.5 else LB, 1, stroke=4))
        c.drawLine(800, y0 - 60, 800, 260, P(LB, 1, stroke=4))
        c.drawLine(1120, y0 - 60, 1120, 260, P(LB, 1, stroke=4))
        c.drawLine(800, 260, 900, 260, P(LB, 1, stroke=4))
        c.drawLine(1020, 260, 1120, 260, P(LB, 1, stroke=4))
        rrect(c, 900, 220, 1020, 300, 10, P(HULLF))
        rrect(c, 900, 220, 1020, 300, 10, P(OR, 1, stroke=4))
        if on > 0:
            bolt(c, 905, 260, 1015, 260, t, a=on, seed=7, w=3)
        lab(c, 'POWER', 960, 200, 36, OR, 1, 'center', 'anton')
        if t > C.L(4) - 0.1:
            k = fa(C, 4, t, 0.3)
            bubbles(c, 800, y1 - 80, t, n=14, spread=26, rise=y1 - y0 - 120, a=k, seed=1, size=7, speed=1.3)
            bubbles(c, 1120, y1 - 80, t, n=7, spread=26, rise=y1 - y0 - 120, a=k, seed=2, size=8, color=AIRC, speed=1.0)
            lab(c, 'HYDROGEN', 560, 600, 46, WH, k, 'right', 'anton')
            lab(c, 'OXYGEN', 1360, 600, 46, AIRC, k, 'left', 'anton')
            tag(c, 'ELECTROLYSIS', 960, 900 - 20, 48, fa(C, 4, t, 0.4, C.ld[4] * 0.55))
        if t > C.L(5) - 0.1:
            k = fa(C, 5, t, 0.4)
            flow(c, [(1160, 440), (1560, 440), (1560, 330)], t, color=AIRC, a=k, speed=180)
            lab(c, 'INTO THE AIR', 1560, 300, 40, AIRC, k, 'center', 'anton')
            flow(c, [(760, 440), (360, 440), (360, 330)], t, color=WH, a=fa(C, 5, t, 0.4, C.ld[5] * 0.45), speed=180)
            lab(c, 'SAFELY DISPOSED OF', 360, 300, 36, WH, fa(C, 5, t, 0.4, C.ld[5] * 0.45), 'center', 'anton')
        if t < C.L(4) - 0.1:
            text(c, 'ELECTRICITY THROUGH WATER', 960, 880, 50, 'anton', WH, clamp((st - 0.3) / 0.4), shadow=0.4)

    def Dd(c, t, st):  # CO2 out: scrubbers, squeezed, pumped overboard
        bp_open(c, 960, 520, zp(st, 0.03))
        bp_close(c)
        man(c, 380, 820, 420, alpha=1.0)
        for i in range(7):
            ph = (st * 0.5 + i / 7) % 1.0
            x = lerp(470, 880, ph)
            y = 430 + 30 * math.sin(ph * 7 + i)
            co2_mol(c, x, y, 1.0, 0.9 * (1 - ph * 0.3))
        lab(c, 'CO2', 520, 360, 48, GRAY_L, clamp(st / 0.3), 'left', 'anton')
        text(c, 'BREATHED OUT', 380, 290, 36, 'black', WH, clamp(st / 0.3))
        k = clamp((t - C.L(7)) / 0.4) if t > C.L(7) else 0.0
        sc = skia.Path()
        sc.addRRect(skia.RRect.MakeRectXY(skia.Rect(900, 320, 1180, 600), 24, 24))
        art(c, sc, 1, 4)
        if k > 0:
            glow(c, sc, k, 0.25, 4)
        for i in range(6):
            c.drawLine(930, 350 + i * 40, 1150, 350 + i * 40, P(LB2, 0.8, stroke=3))
        lab(c, 'SCRUBBER', 1040, 650, 40, OR if k > 0.5 else WH, 1, 'center', 'anton')
        if k > 0:
            flow(c, [(1180, 460), (1360, 460)], t, color=GRAY_L, a=k, speed=160)
            rrect(c, 1360, 400, 1500, 520, 14, P(HULLF))
            rrect(c, 1360, 400, 1500, 520, 14, P(LB, 1, stroke=4))
            for j in range(3):
                yy = 430 + j * 30 + 6 * math.sin(t * 10 + j)
                c.drawLine(1380, yy, 1480, yy, P(GRAY_L, k, stroke=4))
            lab(c, 'SQUEEZE', 1430, 380, 32, WH, k, 'center', 'black')
            c.drawLine(1640, 200, 1640, 860, P(LB, 1, stroke=6))
            lab(c, 'HULL', 1660, 860, 30, LB, 1, 'left', 'black')
            flow(c, [(1500, 460), (1800, 460)], t, color=GRAY_L, a=fa(C, 7, t, 0.4, C.ld[7] * 0.5), speed=200)
            lab(c, 'OVERBOARD', 1760, 420, 40, OR, fa(C, 7, t, 0.4, C.ld[7] * 0.5), 'center', 'anton')

    def E(c, t, st):   # every breath made by the ship
        bp_open(c, 960, 520, zp(st, 0.04))
        darken(c, 0.35)
        F = sub_frame(1650, 960, 500)
        sub_side(c, F, t, inner=1.0, people=1.0, hi={'o2': 1.0}, air_flow=clamp(st / 0.6))
        bp_close(c)
        text(c, 'EVERY BREATH', 960, 210, 100, 'anton', WH, clamp(st / 0.4), shadow=0.4)
        text(c, 'MADE BY THE SHIP', 960, 820, 80, 'anton', AIRC, clamp((st - 0.8) / 0.4), shadow=0.4)

    def Fw(c, t, st):  # would you?
        bp_open(c, 960, 540, zp(st, 0.05))
        bp_close(c, 0.6)
        # bunk-eye view: you, in a bunk, under an air vent
        bunk(c, 460, 600, 1000, 160)
        lying(c, 540, 668, 760, 1.0)
        vx = 1280
        rrect(c, vx - 110, 420, vx + 110, 470, 8, P(HULLF))
        rrect(c, vx - 110, 420, vx + 110, 470, 8, P(LB, 1, stroke=3))
        for i in range(6):
            c.drawLine(vx - 90 + i * 36, 430, vx - 90 + i * 36, 460, P(LB, 1, stroke=3))
        for i in range(5):
            ph = (st * 0.8 + i / 5) % 1.0
            y = 480 + 90 * ph
            c.drawLine(vx - 80 + i * 40, y, vx - 80 + i * 40, y + 30, P(AIRC, 0.8 * (1 - ph), stroke=4))
        d = int(90 * eio(clamp((st - 0.6) / 2.0)))
        counter(c, 'DAY %d' % max(1, d), 1550, 300, 80, OR, clamp(st / 0.3))
        text(c, 'WOULD YOU?', 760, 330, 150, 'anton', WH, clamp((st - 0.3) / 0.3), shadow=0.5)

    shots = [(0, A), (C.cut(1), B), (C.cut(3), Cc), (C.cut(6), Dd), (C.cut(8), E), (C.cut(9), Fw)]
    return lambda c, t: run_shots(c, t, shots)


# ======================================================================= 7 THE MASTS
def periscope_icon(c, x, y, s=1.0, a=1.0, color=LB):
    c.drawLine(x, y + 160 * s, x, y - 120 * s, P(color, a, stroke=14 * s))
    c.drawLine(x, y - 120 * s, x + 60 * s, y - 120 * s, P(color, a, stroke=14 * s))
    c.drawLine(x, y + 160 * s, x - 60 * s, y + 160 * s, P(color, a, stroke=14 * s))
    c.drawCircle(x + 70 * s, y - 120 * s, 12 * s, P(color, a))


def camera_icon(c, x, y, s=1.0, a=1.0, color=OR):
    rrect(c, x - 90 * s, y - 55 * s, x + 90 * s, y + 55 * s, 14 * s, P(HULLF, a))
    rrect(c, x - 90 * s, y - 55 * s, x + 90 * s, y + 55 * s, 14 * s, P(color, a, stroke=5 * s))
    c.drawCircle(x, y, 34 * s, P(color, a, stroke=5 * s))
    c.drawCircle(x, y, 14 * s, P(color, a))
    c.drawRect(skia.Rect(x - 50 * s, y - 75 * s, x - 10 * s, y - 55 * s), P(color, a))


def scene_c7(C):
    def A(c, t, st):   # no periscope, cameras instead
        bp_open(c, 960, 540, zp(st, 0.03))
        bp_close(c)
        k1 = eout(clamp(st / 0.4))
        periscope_icon(c, 520, 480, 1.3, k1)
        x = clamp((st - 0.8) / 0.3)
        c.drawLine(330, 250, 710, 700, P(RED, x, stroke=12))
        c.drawLine(330, 700, 710, 250, P(RED, x, stroke=12))
        text(c, 'PERISCOPE', 520, 820, 70, 'anton', WH, k1)
        k2 = back(clamp((t - C.L(0) - C.ld[0] * 0.55) / 0.35))
        if k2 > 0:
            c.save()
            c.translate(1400, 470)
            c.scale(k2, k2)
            camera_icon(c, 0, 0, 1.6)
            c.restore()
            text(c, 'CAMERAS', 1400, 820, 70, 'anton', OR, clamp(k2))

    def B(c, t, st):   # two photonics masts slide up; visible + infrared
        k = 9.0
        F = Frame(960 - 270 * k, 830, k)
        bp_open(c, 960, 520, zp(st, 0.03))
        sea_fill(c, F(0, 46)[1], t, deep=500, wave=5)
        m1 = clamp((st - 0.4) / 1.6)
        m2 = clamp((st - 1.0) / 1.6)
        sub_side(c, F, t, inner=0.0, masts=(m1, m2), hi={'masts': 0.8})
        bp_close(c)
        text(c, '2 PHOTONICS MASTS', 960, 150, 80, 'anton', WH, clamp(st / 0.4), shadow=0.4)
        if t > C.L(2) - 0.1:
            for i, (nm, col_) in enumerate((('VISIBLE CAMERA', OR), ('INFRARED CAMERA', '#ff3d8b'))):
                mx = MASTS[i]
                top = SAIL[2] + 2 + 22 + 2.6
                px, py = F(mx + 1.2, top)
                u = fa(C, 2, t, 1.0, i * 0.6)
                if u > 0:
                    sg = 1 if i == 0 else -1
                    cone = poly([(px, py), (px + sg * 600, py - 120), (px + sg * 600, py + 80)])
                    c.drawPath(cone, P(col_, 0.12 * u))
                callout(c, px, py, 1500 if i == 0 else 420, 300 if i == 0 else 440, nm, u, col_, 40)
        text(c, 'TELESCOPING ARMS', 960, 880, 44, 'black', LB, clamp((st - 1.8) / 0.4))

    def Cc(c, t, st):  # control room moved down a deck, into a wider part
        F = sub_frame(4200, 420, 600)
        cx_, cy_ = F(274, 0)
        bp_open(c, 960, 540, zp(st, 0.03))
        darken(c, 0.25)
        u = eio(clamp((st - 1.6) / 1.6))
        sub_side(c, F, t, inner=1.0, ctrl_old=1.0, hi={'control': u})
        # old periscope well (ghost) through the hull
        g = clamp((st - 0.3) / 0.5) * (1 - 0.5 * u)
        pg = P(WH, 0.8 * g, stroke=6)
        pg.setPathEffect(skia.DashPathEffect.Make([16, 10], 0))
        c.drawLine(*F(270, SAIL[2]), *F(270, 7), pg)
        bp_close(c)
        lab(c, 'OLD: PERISCOPE POKED DOWN THROUGH THE HULL', *F(270, SAIL[2] + 3), 32, WH, g, 'center')
        k = clamp((st - 1.8) / 0.4)
        x2, y2 = F(300, 0)
        c.drawLine(x2 + 40, F(0, 12)[1], x2 + 40, F(0, 0)[1], P(OR, k, stroke=7))
        arrowhead(c, x2 + 40, F(0, 0)[1] + 10, math.pi / 2, 24, OR, k)
        tag(c, 'CONTROL ROOM: DOWN A DECK, INTO THE WIDER MIDDLE', 960, 870, 40, k)

    def Dd(c, t, st):  # screens in the control room
        bp_open(c, 960, 520, zp(st, 0.03))
        bp_close(c)
        for i, (x0, nm, ir) in enumerate(((200, 'VISIBLE', False), (720, 'INFRARED', True), (1240, 'VISIBLE', False))):
            k = pop(st, 0.1 + i * 0.25, 0.35)
            if k <= 0:
                continue
            y0 = 280
            rrect(c, x0, y0, x0 + 480, y0 + 300, 14, P('#000000' if ir else '#0a2a4f'))
            c.save()
            c.clipRect(skia.Rect(x0, y0, x0 + 480, y0 + 300))
            hz = y0 + 170 + 6 * math.sin(t + i)
            if not ir:
                c.drawRect(skia.Rect(x0, y0, x0 + 480, hz), P('#2a5d93'))
                c.drawRect(skia.Rect(x0, hz, x0 + 480, y0 + 300), P(SEA))
            else:
                c.drawRect(skia.Rect(x0, hz, x0 + 480, y0 + 300), P('#1a1a1a'))
            sx = x0 + 260 + 20 * math.sin(t * 0.3 + i)
            ship_side(c, sx, hz + 4, 0.55, 1, WH if ir else LB, '#e8e8e8' if ir else HULLF)
            if ir:
                c.drawCircle(sx - 60, hz - 30, 28, P(WH, 0.6, blur=10))
            c.restore()
            rrect(c, x0, y0, x0 + 480, y0 + 300, 14, P(LB, 1, stroke=5))
            lab(c, nm, x0 + 240, y0 + 350, 38, '#ff3d8b' if ir else OR, 1, 'center', 'anton')
            c.drawLine(x0 + 240, y0 + 300, x0 + 240, y0 + 320, P(LB, 1, stroke=6))
        text(c, 'ON SCREENS, NOT AN EYEPIECE', 960, 790, 56, 'anton', WH, clamp((st - 0.9) / 0.4), shadow=0.4)

    def E(c, t, st):   # guess: what aims the cameras? -> a video game controller
        bp_open(c, 960, 540, zp(st, 0.03))
        bp_close(c)
        if t < C.L(6) - 0.05:
            text(c, 'WHAT AIMS THE CAMERAS?', 960, 260, 96, 'anton', WH, eout(st / 0.4), shadow=0.4)
            k = back(clamp((st - 0.4) / 0.4))
            big(c, '?', 960, 640, 300, OR, 1 if k > 0 else 0, pop_k=k)
            text(c, 'GUESS', 960, 860, 50, 'black', LB, clamp((st - 1.2) / 0.3))
        else:
            s_ = t - C.L(6)
            k = back(clamp(s_ / 0.35))
            c.save()
            c.translate(960, 540)
            c.scale(k, k)
            gamepad(c, 0, 0, 1.9, 1, WH, HULLF, glow_a=1.0, t=t)
            c.restore()
            text(c, 'A VIDEO GAME CONTROLLER', 960, 220, 84, 'anton', OR, clamp(s_ / 0.3), shadow=0.4)

    def Fx(c, t, st):  # under $30 / less training / old setup $38,000
        bp_open(c, 960, 540, zp(st, 0.02))
        bp_close(c)
        gamepad(c, 520, 520, 1.35, 1, WH, HULLF, glow_a=0.6, t=t)
        counter(c, 'UNDER $30', 520, 830, 90, OR, clamp(st / 0.3))
        text(c, 'XBOX CONTROLLER', 520, 270, 56, 'anton', WH, clamp(st / 0.3))
        if t > C.L(8) - 0.1:
            k = fa(C, 8, t, 0.4)
            tag(c, 'YOUNGER SAILORS ALREADY KNOW IT', 960, 185, 40, k, color=GREEN, fg=WH)
        if t > C.L(9) - 0.1:
            k = eout(fa(C, 9, t, 0.4))
            x = 1400
            rrect(c, x - 220, 520, x + 220, 700, 16, P(HULLF, k))
            rrect(c, x - 220, 520, x + 220, 700, 16, P(LB, k, stroke=4))
            for i in range(3):
                for j in range(5):
                    c.drawCircle(x - 160 + j * 80, 560 + i * 50, 12, P(LB, 0.8 * k, stroke=3))
            hg = poly([(x - 30, 520), (x + 30, 520), (x + 40, 380), (x + 20, 330), (x - 20, 330), (x - 40, 380)])
            art(c, hg, k, 4)
            c.drawLine(x - 40, 380, x - 80, 400, P(LB, k, stroke=5))
            usd = 38000 * eout(clamp((t - C.L(9) - 0.3) / 1.4))
            counter(c, '$%s' % fmt(usd), x, 830, 90, RED, k)
            text(c, 'OLD HANDGRIP + PANEL', x, 290, 40, 'black', WH, k)

    def G(c, t, st):   # life inside is a whole other story
        u = eio(clamp(st / 3.0))
        F = sub_frame(1650, 960, 520)
        fx_, fy_ = F(300, -8)
        bp_open(c, fx_, fy_, lerp(1.0, 1.9, u), ox=lerp(0, 960 - fx_, u), oy=lerp(0, 520 - fy_, u))
        darken(c, 0.3)
        sub_side(c, F, t, inner=1.0, people=1.0, hi={'berth': 1.0})
        bp_close(c)
        text(c, 'LIFE INSIDE', 960, 820, 110, 'anton', WH, clamp((st - 1.2) / 0.4), shadow=0.4)

    shots = [(0, A), (C.cut(1), B), (C.cut(3), Cc), (C.cut(4), Dd), (C.cut(5), E), (C.cut(7), Fx), (C.cut(10), G)]
    return lambda c, t: run_shots(c, t, shots)


# ======================================================================= 8 LIFE ABOARD
def clock_face(c, x, y, r, hours, t, a=1.0, color=LB, hand_speed=1.0):
    c.drawCircle(x, y, r, P(HULLF, a))
    c.drawCircle(x, y, r, P(color, a, stroke=5))
    for i in range(hours):
        an = i * 2 * math.pi / hours - math.pi / 2
        c.drawLine(x + math.cos(an) * r * 0.86, y + math.sin(an) * r * 0.86, x + math.cos(an) * r * 0.97,
                   y + math.sin(an) * r * 0.97, P(color, a, stroke=4))
    an = t * hand_speed - math.pi / 2
    c.drawLine(x, y, x + math.cos(an) * r * 0.75, y + math.sin(an) * r * 0.75, P(OR, a, stroke=6))
    an2 = t * hand_speed / 12 - math.pi / 2
    c.drawLine(x, y, x + math.cos(an2) * r * 0.5, y + math.sin(an2) * r * 0.5, P(WH, a, stroke=8))
    c.drawCircle(x, y, 10, P(OR, a))


def scene_c8(C):
    def A(c, t, st):   # 3 sailors, 2 beds; hot racking
        bp_open(c, 960, 520, zp(st, 0.03))
        bp_close(c)
        bx = 360
        bunk(c, bx, 330, 760, 130, warm=0.0)
        bunk(c, bx, 560, 760, 130, warm=0.0)
        cyc = 2.6
        ph = int(st / cyc) % 3
        f = (st % cyc) / cyc
        slots = [(bx + 70, 380), (bx + 70, 610)]
        occ = [(0, 1, 2), (2, 1, 0), (2, 0, 1)][ph]
        for i in range(2):
            lying(c, slots[i][0], slots[i][1], 600, 1.0)
        warm_i = ph % 2
        wa = 1 - clamp((f - 0.2) / 0.6)
        if wa > 0:
            c.drawRect(skia.Rect(bx, 330 if warm_i == 0 else 560, bx + 760, (330 if warm_i == 0 else 560) + 130),
                       P(OR, 0.25 * wa, blur=14))
        man(c, 1320 - 30 * math.sin(f * math.pi), 870, 380, pose=pose_walk(st, 0.8, 0.5), alpha=1.0)
        text(c, '3 SAILORS', 1560, 340, 80, 'anton', WH, clamp(st / 0.3))
        text(c, '2 BEDS', 1560, 440, 80, 'anton', OR, clamp((st - 0.3) / 0.3))
        if t > C.L(1) - 0.1:
            tag(c, 'HOT RACKING', 740, 210, 64, eout(fa(C, 1, t, 0.4)))
            text(c, 'THE BUNK IS STILL WARM', 740, 820, 50, 'anton', OR, fa(C, 1, t, 0.4, C.ld[1] * 0.45), shadow=0.4)

    def B(c, t, st):   # no sunrise, no sunset, just the clock
        bp_open(c, 960, 540, zp(st, 0.03))
        bp_close(c)
        k1 = eout(clamp(st / 0.4))
        c.drawCircle(360, 380, 70, P(OR, k1, stroke=6))
        for i in range(8):
            an = i * math.pi / 4
            c.drawLine(360 + math.cos(an) * 90, 380 + math.sin(an) * 90, 360 + math.cos(an) * 120, 380 + math.sin(an) * 120,
                       P(OR, k1, stroke=6))
        c.drawLine(240, 260, 480, 500, P(RED, clamp((st - 0.6) / 0.3), stroke=10))
        lab(c, 'NO SUNRISE', 360, 590, 50, WH, k1, 'center', 'anton')
        k2 = eout(clamp((st - 1.0) / 0.4))
        mp = skia.Path()
        mp.addCircle(1560, 380, 90)
        mp2 = skia.Path()
        mp2.addCircle(1600, 350, 80)
        moon = skia.Op(mp, mp2, skia.PathOp.kDifference_PathOp)
        if moon is not None:
            c.drawPath(moon, P(LB, k2, stroke=6))
        c.drawLine(1440, 260, 1680, 500, P(RED, clamp((st - 1.6) / 0.3), stroke=10))
        lab(c, 'NO SUNSET', 1560, 590, 50, WH, k2, 'center', 'anton')
        k3 = eout(clamp((st - 2.0) / 0.4))
        clock_face(c, 960, 430, 200, 12, t * 3, k3)
        lab(c, 'JUST THE CLOCK', 960, 720, 60, OR, k3, 'center', 'anton')

    def Cc(c, t, st):  # 18-hour days -> regular day
        bp_open(c, 960, 540, zp(st, 0.03))
        bp_close(c)
        if t < C.L(4) - 0.12:
            s_ = t - C.cut(3)
            clock_face(c, 960, 470, 260, 18, s_ * 2.2, eout(s_ / 0.3))
            text(c, '18-HOUR DAY', 960, 150, 100, 'anton', OR, eout(s_ / 0.3), shadow=0.4)
            text(c, 'FOR DECADES', 960, 820, 50, 'black', WH, clamp((s_ - 0.5) / 0.3))
        else:
            s_ = t - C.L(4)
            clock_face(c, 960, 470, 260, 24, s_ * 1.2, 1, color=GREEN)
            text(c, 'IT WORE PEOPLE OUT', 960, 150, 90, 'anton', RED, eout(s_ / 0.3), shadow=0.4)
            text(c, 'NOW: A REGULAR 24-HOUR DAY', 960, 820, 56, 'anton', GREEN, clamp((s_ - C.ld[4] * 0.45) / 0.3), shadow=0.4)

    def Dd(c, t, st):  # up to about 3 months underwater
        bp_open(c, 960, 540, zp(st, 0.03))
        darken(c, 0.35)
        F = sub_frame(900, 960 + 20 * st, 700)
        sub_side(c, F, t, inner=0.0)
        bp_close(c)
        d = int(90 * eio(clamp((st - 0.3) / 2.6)))
        counter(c, 'DAY %d' % d, 960, 330, 200, OR, clamp(st / 0.3))
        text(c, 'UP TO ABOUT 3 MONTHS UNDERWATER', 960, 450, 52, 'black', WH, clamp((st - 0.4) / 0.4))

    def E(c, t, st):   # the limit isn't air or fuel; it's food
        bp_open(c, 960, 540, zp(st, 0.03))
        bp_close(c)
        items = [('AIR', 1.0, 'MADE ON BOARD', AIRC), ('FUEL', 1.0, 'LASTS DECADES', AIRC), ('FOOD', None, 'THE LIMIT', RED)]
        for i, (nm, lvl, sub_, col_) in enumerate(items):
            x = 480 + i * 480
            k = pop(st, 0.1 + i * 0.5, 0.35)
            if k <= 0:
                continue
            if lvl is None:
                lvl = 1 - 0.85 * clamp((st - 1.4) / 1.4)
            rrect(c, x - 80, 260, x + 80, 700, 20, P(HULLF, k))
            rrect(c, x - 74, 700 - 434 * lvl, x + 74, 694, 14, P(col_ if nm != 'FOOD' else OR, 0.85 * k))
            rrect(c, x - 80, 260, x + 80, 700, 20, P(LB, k, stroke=4))
            text(c, nm, x, 780, 70, 'anton', WH, k)
            text(c, sub_, x, 840, 36, 'black', RED if nm == 'FOOD' else LB, k)
        if st > 2.2:
            stamp(c, 'FOOD', 1440, 220, st - 2.2, 90, RED)

    def Ff(c, t, st):  # food in every spare inch; 1,000+ lb of coffee; priorities
        bp_open(c, 960, 520, zp(st, 0.03))
        darken(c, 0.3)
        if t < C.L(8) - 0.12:
            F = sub_frame(1650, 960, 500)
            sub_side(c, F, t, inner=1.0, food=clamp(st / max(1.0, C.ld[7])))
            bp_close(c)
            text(c, 'FOOD IN EVERY SPARE INCH', 960, 200, 80, 'anton', OR, clamp(st / 0.4), shadow=0.4)
        else:
            bp_close(c)
            s_ = t - C.L(8)
            n = 0
            for i in range(16):
                k = pop(s_, 0.1 + i * 0.1, 0.3)
                if k <= 0:
                    continue
                n += 1
                row, col_ = i // 4, i % 4
                x = 700 + col_ * 170 + (85 if row % 2 else 0)
                y = 780 - row * 120
                c.save()
                c.translate(x, y)
                c.scale(k, k)
                sack = poly([(-70, 50), (70, 50), (60, -40), (30, -55), (-30, -55), (-60, -40)])
                art(c, sack, 1, 4, LB, HULLF)
                text(c, 'COFFEE', 0, 14, 26, 'black', OR, 1)
                c.restore()
            lb = 1000 * eout(clamp((s_ - 0.2) / 1.6))
            counter(c, '%s+ LB' % fmt(lb), 1580, 400, 110, OR, clamp(s_ / 0.3), label='OF COFFEE', lsize=40)
            if t > C.L(9) - 0.05:
                stamp(c, 'PRIORITIES.', 960, 230, t - C.L(9), 110, OR, rot=-6)

    def G(c, t, st):   # getting back up in a hurry
        bp_open(c, 960, 540, 1.0)
        darken(c, 0.4)
        c.save()
        c.translate(960, 560)
        c.rotate(-14)
        c.translate(-960, -560)
        F = sub_frame(1100, 960, 600 - 40 * st)
        sub_side(c, F, t, inner=0.0)
        c.restore()
        for i in range(10):
            ph = (st * 1.2 + i / 10) % 1.0
            x = 200 + i * 160
            c.drawLine(x, 1000 - 1200 * ph, x, 1060 - 1200 * ph, P(LB, 0.3, stroke=3))
        bp_close(c)
        text(c, 'BACK UP', 480, 300, 140, 'anton', WH, clamp((st - 0.4) / 0.3), shadow=0.4)
        text(c, 'IN A HURRY', 480, 390, 70, 'anton', OR, clamp((st - 1.6) / 0.3), shadow=0.4)

    shots = [(0, A), (C.cut(2), B), (C.cut(3), Cc), (C.cut(5), Dd), (C.cut(6), E), (C.cut(7), Ff), (C.cut(10), G)]
    return lambda c, t: run_shots(c, t, shots)


# ======================================================================= 9 SURFACING
def air_flasks(c, F, a=1.0, hi=0.0):
    for xs in ((104, 112), (312, 320)):
        for j, yy in enumerate((-15, -12.5)):
            r = F.rect(xs[0], yy, xs[1], yy + 2)
            rr = skia.Path()
            rr.addRRect(skia.RRect.MakeRectXY(r, 4, 4))
            if hi > 0:
                glow(c, rr, hi * a, 0.4, 2)
            else:
                art(c, rr, a, 2)


def scene_c9(C):
    def A(c, t, st):   # emergency: blast itself to the surface
        bp_open(c, 960, 540, 1.0)
        darken(c, 0.5)
        c.save()
        c.translate(960, 560)
        c.rotate(-22)
        c.translate(-960, -560)
        F = sub_frame(1150, 900 + 30 * st, 600)
        sub_side(c, F, t, inner=0.0)
        c.restore()
        for i in range(16):
            ph = (st * 1.6 + i / 16) % 1.0
            x = 120 + (i * 117) % 1700
            c.drawLine(x, 1100 - 1300 * ph, x + 20, 1180 - 1300 * ph, P(LB, 0.35, stroke=3))
        bubbles(c, 520, 860, t, n=16, spread=140, rise=500, a=0.8, seed=8, size=10, speed=1.4)
        bp_close(c)
        if int(st * 3) % 2 == 0 or st > 1.6:
            text(c, 'EMERGENCY', 960, 200, 140, 'anton', RED, clamp(st / 0.2), shadow=0.4)

    def B(c, t, st):   # normally calm: planes tilt up; compressed air pushes water out
        bp_open(c, 960, 520, zp(st, 0.02))
        darken(c, 0.3)
        pitch = -4 * eio(clamp(st / 1.5))
        rise = 90 * eio(clamp((st - 1.0) / 8.0))
        c.save()
        c.translate(960, 560)
        c.rotate(pitch)
        c.translate(-960, -560)
        F = sub_frame(1650, 960, 560 - rise)
        blow = clamp((t - C.L(2) - 0.3) / (C.ld[2] - 0.3)) if t > C.L(2) else 0.0
        sub_side(c, F, t, inner=1.0, tanks=(1 - blow, 1 - blow), bow_pl=12, st_pl=12,
                 hi={'planes': 1.0 if t < C.L(2) else 0.0, 'tanks': blow})
        air_flasks(c, F, 1.0, hi=1.0 if blow > 0 else 0.0)
        if blow > 0:
            for (x0, x1) in ((112, 128), (312, 330)):
                pts = [F(x0, -13.5), F(x1, -13.5)]
                flow(c, pts, t, color=AIRC, speed=200, gap=40, size=14, width=5)
            for xs in (TANK_F, TANK_A):
                xm = (xs[0] + xs[1]) / 2
                bubbles(c, *F(xm, -19), t, n=8, spread=40, rise=-120, a=1 - blow * 0.5, seed=int(xm), size=9, color=WATER)
        c.restore()
        bp_close(c)
        if t < C.L(2) - 0.1:
            text(c, 'NORMAL SURFACING', 960, 190, 90, 'anton', WH, clamp(st / 0.4), shadow=0.4)
            lab(c, 'PLANES TILT UP', 960, 860, 48, OR, clamp((st - 0.8) / 0.4), 'center', 'anton')
        else:
            k = fa(C, 2, t, 0.4)
            text(c, 'COMPRESSED AIR IN, WATER OUT', 960, 190, 70, 'anton', WH, k, shadow=0.4)
            lab(c, 'LIGHTER THAN THE SEA', 960, 860, 54, AIRC, fa(C, 2, t, 0.4, C.ld[2] * 0.55), 'center', 'anton')

    def Cc(c, t, st):  # emergency blow: all at once; races for the surface
        if t < C.L(4) - 0.12:
            bp_open(c, 960, 520, zp(st, 0.04))
            darken(c, 0.35)
            F = sub_frame(1650, 960, 520)
            blow = clamp((st - 0.6) / 1.0)
            sub_side(c, F, t, inner=1.0, tanks=(1 - blow, 1 - blow), hi={'tanks': 1.0})
            air_flasks(c, F, 1.0, hi=1.0)
            for xs in (TANK_F, TANK_A):
                xm = (xs[0] + xs[1]) / 2
                bubbles(c, *F(xm, -19), t, n=16, spread=60, rise=-260, a=1.0, seed=int(xm), size=12, color=WATER, speed=2.2)
                for i in range(3):
                    p0 = F(xm, 30)
                    c.drawLine(p0[0] - 40 + i * 40, p0[1] - 60, p0[0] - 40 + i * 40, p0[1] + 10, P(OR, blow, stroke=9))
                    arrowhead(c, p0[0] - 40 + i * 40, p0[1] + 26, math.pi / 2, 26, OR, blow)
            bp_close(c)
            text(c, 'ALL TANKS, ALL AT ONCE', 960, 170, 90, 'anton', RED, clamp(st / 0.3), shadow=0.4)
        else:
            s_ = t - C.L(4)
            bp_open(c, 960, 540, 1.0)
            surf = 330
            sea_fill(c, surf, t, deep=700)
            dur = C.ld[4] + 0.3
            u = clamp(s_ / dur)
            yb = lerp(1100, 330, u ** 1.6)
            ang = -24 * (1 - 0.4 * clamp((u - 0.85) / 0.15))
            c.save()
            c.translate(960, yb)
            c.rotate(ang)
            c.translate(-960, -yb)
            F = sub_frame(1200, 900, yb)
            sub_side(c, F, t, inner=0.0)
            c.restore()
            bubbles(c, 700, yb + 160, t, n=18, spread=140, rise=400, a=0.8, seed=11, size=10, speed=1.6)
            if u > 0.82:
                sp = clamp((u - 0.82) / 0.18)
                ar = math.radians(ang)
                # where the hull's axis crosses the surface (pivot is the hull's middle at x = 900 + 60)
                d = (surf - yb) / math.sin(ar) if abs(math.sin(ar)) > 1e-3 else 0.0
                d = min(d, 560)
                sx_ = 960 + d * math.cos(ar)
                for i in range(14):
                    an = -math.pi / 2 + (i - 7) * 0.16
                    L = 220 * sp * (0.6 + 0.4 * math.sin(i * 3.1))
                    c.drawLine(sx_, surf, sx_ + math.cos(an) * L, surf + math.sin(an) * L, P(WH, 0.9 * (1 - sp * 0.5), stroke=5))
            bp_close(c)
            text(c, 'RACING FOR THE SURFACE', 960, 200, 80, 'anton', WH, clamp(s_ / 0.3), shadow=0.4)

    def Dd(c, t, st):  # Arctic: up through the ice (USS Delaware, March 2026)
        bp_open(c, 960, 540, zp(st, 0.03))
        c.drawRect(skia.Rect(-200, -200, 2200, 280), P('#9cc8ff', 0.10))
        darken(c, 0.25)
        ice_bot = 420
        if t < C.L(6) - 0.12:
            rise = 0.55 * eio(clamp(st / 3.0))
            crack, open_w = 0.0, 0.0
        else:
            s_ = t - C.L(6)
            rise = lerp(0.55, 1.0, eio(clamp(s_ / 2.2)))
            crack = clamp((s_ - 1.2) / 1.0)
            open_w = 230 * eout(clamp((s_ - 1.6) / 1.2))
        F = sub_frame(1500, 900, lerp(900, ice_bot + 38 * 3.98 - 30, rise))
        sub_side(c, F, t, inner=0.0)
        sx, _ = F(274, 0)
        ice_sheet(c, ice_bot, t, crack=crack, cx=sx, thick=100, open_w=open_w)
        if open_w > 0:
            for i in range(6):
                rnd = random.Random(i)
                ph = clamp(open_w / 230)
                bx = sx + (i - 2.5) * 70
                by = ice_bot - 110 - 60 * ph * rnd.random()
                c.save()
                c.translate(bx, by)
                c.rotate(rnd.uniform(-40, 40) * ph)
                c.drawRect(skia.Rect(-30, -14, 30, 14), P('#d9ecff', 0.3))
                c.drawRect(skia.Rect(-30, -14, 30, 14), P(WH, 0.9, stroke=3))
                c.restore()
        bp_close(c)
        if t < C.L(6) - 0.1:
            text(c, 'THE ARCTIC', 960, 230, 110, 'anton', WH, clamp(st / 0.4), shadow=0.4)
        else:
            k = fa(C, 6, t, 0.4)
            tag(c, 'USS DELAWARE  ·  MARCH 2026', 960, 770, 54, k)
            text(c, '3 WEEKS OF ARCTIC RESEARCH AND TESTING', 960, 860, 44, 'black', WH, fa(C, 6, t, 0.4, C.ld[6] * 0.5))

    def E(c, t, st):   # imagine stepping out onto a frozen ocean
        bp_open(c, 960, 540, zp(st, 0.04))
        darken(c, 0.3)
        rnd = random.Random(3)
        for i in range(80):
            x, y = rnd.uniform(0, W), rnd.uniform(0, 500)
            c.drawCircle(x, y, rnd.uniform(1, 2.6), P(WH, 0.3 + 0.3 * math.sin(t * 2 + i)))
        ice_y = 700
        c.drawRect(skia.Rect(-200, ice_y, 2200, 1300), P('#d9ecff', 0.12))
        c.drawLine(-200, ice_y, 2200, ice_y, P(WH, 0.9, stroke=4))
        k = 18.0
        F = Frame(1050 - 274 * k, ice_y + 17 * k + 30, k)
        c.save()
        c.clipRect(skia.Rect(-200, -200, 2200, ice_y + 6))
        art(c, sail_path(F), 1, 5)
        c.restore()
        for i in range(7):
            bx = 820 + i * 80 + (30 if i % 2 else 0)
            c.save()
            c.translate(bx, ice_y - 6)
            c.rotate(-25 + i * 9)
            c.drawRect(skia.Rect(-34, -16, 34, 16), P('#d9ecff', 0.3))
            c.drawRect(skia.Rect(-34, -16, 34, 16), P(WH, 0.9, stroke=3))
            c.restore()
        u = clamp((st - 0.6) / 2.4)
        px = lerp(1200, 1440, eio(u))
        hy = F(0, SAIL[2])[1]
        py = lerp(hy, ice_y, eio(clamp(u * 2.0))) if u < 0.5 else ice_y
        man(c, px, py, 230, pose=pose_walk(st, 0.9) if u > 0.4 else None, alpha=1.0)
        particles(c, t, 40, 5, (0, 0, W, 900), color=WH, a=0.5, rmin=1.5, rmax=3, vx=-20, vy=40)
        bp_close(c)
        text(c, 'IMAGINE STEPPING OUT', 960, 235, 100, 'anton', WH, clamp((st - 0.3) / 0.4), shadow=0.4)
        text(c, 'ONTO A FROZEN OCEAN', 960, 320, 60, 'anton', AIRC, clamp((st - 1.0) / 0.4), shadow=0.4)

    def Fz(c, t, st):  # recap: sink, breathe, come back up
        bp_open(c, 960, 540, zp(st, 0.02))
        bp_close(c)
        names = [('SINK', 'ON PURPOSE'), ('BREATHE', 'AIR MADE FROM SEAWATER'), ('RISE', 'BACK UP THROUGH ICE')]
        for i, (nm, sub_) in enumerate(names):
            k = pop(st, 0.1 + i * C.ld[8] * 0.3, 0.35)
            if k <= 0:
                continue
            x = 360 + i * 600
            c.save()
            c.translate(x, 500)
            c.scale(k, k)
            rrect(c, -270, -300, 270, 300, 24, P(HULLF))
            rrect(c, -270, -300, 270, 300, 24, P(OR, 1, stroke=4))
            if i == 0:
                c.drawRect(skia.Rect(-120, -170, 120, 30), P(LB, 1, stroke=4))
                lvl = 0.5 + 0.4 * math.sin(t * 2)
                c.drawRect(skia.Rect(-117, 27 - 194 * lvl, 117, 27), P(WATER, 0.8))
                c.drawLine(0, 60, 0, 120, P(OR, 1, stroke=8))
                arrowhead(c, 0, 132, math.pi / 2, 26, OR, 1)
            elif i == 1:
                for j in range(4):
                    ph = (t * 0.5 + j / 4) % 1.0
                    o2_mol(c, -90 + j * 60, 80 - 220 * ph, 1.0, 1 - ph)
            else:
                c.drawRect(skia.Rect(-220, -150, 220, -100), P('#d9ecff', 0.25))
                c.drawLine(-220, -150, 220, -150, P(WH, 1, stroke=4))
                for sg in (-1, 1):
                    c.drawLine(0, -100, sg * 90, -150, P(WH, 1, stroke=3))
                c.drawLine(0, 120, 0, -60, P(WH, 1, stroke=8))
                arrowhead(c, 0, -72, -math.pi / 2, 26, WH, 1)
            text(c, nm, 0, 210, 80, 'anton', OR, 1)
            text(c, sub_, 0, 262, 30, 'black', WH, 1)
            c.restore()

    def G(c, t, st):   # that's how a nuclear submarine works
        bp_open(c, 960, 520, zp(st, 0.04))
        darken(c, 0.2)
        F = sub_frame(1650, 960, 560)
        sub_side(c, F, t, inner=1.0, people=1.0, tanks=(0.5, 0.5), masts=(1, 1),
                 hi={'reactor': 1.0, 'shaft': 0.8, 'sonar': 0.8, 'o2': 0.8, 'masts': 0.8}, air_flow=0.6)
        bp_close(c)
        text(c, 'HOW A NUCLEAR SUBMARINE WORKS', 960, 200, 80, 'anton', WH, clamp(st / 0.4), shadow=0.4)

    shots = [(0, A), (C.cut(1), B), (C.cut(3), Cc), (C.cut(5), Dd), (C.cut(7), E), (C.cut(8), Fz), (C.cut(9), G)]
    return lambda c, t: run_shots(c, t, shots)


# ======================================================================= CLOSE
TAGS = ['THE HULL', 'DIVING', 'THE REACTOR', 'THE PROPULSOR', 'SONAR', 'AIR AND WATER', 'THE MASTS', 'LIFE ABOARD',
        'SURFACING']


def scene_close(C):
    def A(c, t, st):
        bp_open(c, 960, 540, zp(st, 0.02))
        bp_close(c)
        text(c, 'WOULD YOU BREATHE MACHINE-MADE AIR?', 960, 150, 62, 'anton', OR, eout(st / 0.4), shadow=0.4)
        text(c, 'WHAT SHOULD WE TAKE APART NEXT?', 960, 250, 70, 'anton', WH, eout((st - C.ld[0] * 0.5) / 0.4),
             shadow=0.4)
        hi_i = int(st * 3) % 9
        for i, nm in enumerate(TAGS):
            r_, c_ = (0, i) if i < 5 else (1, i - 5)
            x = 230 + c_ * 365 + (182 if r_ == 1 else 0)
            y = 390 + r_ * 150
            k = pop(st, 0.2 + i * 0.07, 0.35)
            if k <= 0:
                continue
            c.save()
            c.translate(x, y)
            c.scale(k, k)
            on = i == hi_i
            rrect(c, -170, -55, 170, 55, 16, P(OR if on else HULLF, 1))
            rrect(c, -170, -55, 170, 55, 16, P(OR if on else LB, 1, stroke=3))
            size = 36
            while tw(nm, size, 'anton') > 310:
                size -= 2
            text(c, nm, 0, 13, size, 'anton', BG1 if on else WH)
            c.restore()
        if t > C.L(1):
            k = back((t - C.L(1)) / 0.35)
            c.save()
            c.translate(960, 790)
            c.scale(k, k)
            rrect(c, -300, -60, 300, 50, 30, P(WH))
            pth = poly([(-180, 40), (-220, 90), (-130, 45)])
            c.drawPath(pth, P(WH))
            text(c, 'COMMENT BELOW', 0, 14, 52, 'black', BG1)
            c.restore()

    def B(c, t, st):
        bp_open(c, 960, 540, zp(st, 0.02))
        f1_car(c, 1340, 700, 1.25 * eout(clamp(st / 0.6)) + 0.01, clamp(st / 0.5), hi=clamp((st - 1.6) / 0.5), t=t)
        if st > 1.6:
            k = clamp((st - 1.6) / 0.5)
            flow(c, [(1500, 700), (1260, 700), (1220, 640)], t, color=OR, a=k, speed=200)
            lab(c, 'BRAKING ENERGY', 1360, 800, 34, OR, k, 'center', 'black')
        bp_close(c)
        text(c, 'NEXT TIME', 560, 215, 56, 'black', OR, eout(st / 0.4))
        text(c, 'HOW A', 560, 310, 70, 'anton', WH, eout(st / 0.4))
        text(c, 'FORMULA 1', 560, 470, 150, 'anton', WH, eout((st - 0.1) / 0.4), shadow=0.5)
        text(c, 'ENGINE', 560, 625, 150, 'anton', WH, eout((st - 0.2) / 0.4), shadow=0.5)
        text(c, 'WORKS', 560, 720, 70, 'anton', WH, eout((st - 0.3) / 0.4))
        k = back((st - 0.8) / 0.4)
        if k > 0:
            c.save()
            c.translate(1340, 290)
            c.scale(k, k)
            rrect(c, -190, -50, 190, 50, 14, P('#e0463d'))
            text(c, 'SUBSCRIBE', 0, 18, 52, 'black', WH)
            c.restore()
        fill(c, '#000000', ss(C.dur - 0.9, C.dur, t))

    shots = [(0, A), (C.cut(2), B)]
    return lambda c, t: run_shots(c, t, shots)


BUILDERS = dict(open=scene_open, c1=scene_c1, c2=scene_c2, c3=scene_c3, c4=scene_c4, c5=scene_c5, c6=scene_c6, c7=scene_c7,
                c8=scene_c8, c9=scene_c9, close=scene_close)


# ======================================================================= THUMBNAIL FRAMES
# IO_THUMB=1 python3 engine/thumb.py episodes/ep02-nuclear-submarine  (purpose-built frames; thumb.py uses the
# centre 960x1080 of each)
def thumb_left(c, t):
    paper(c)
    grid(c)
    darken(c, 0.45)
    k = 5.2
    F = Frame(960 - 268 * k, 600, k)
    sub_side(c, F, 0.3, inner=0.0, w=6, masts=(0.0, 0.0))
    press_arrows(c, 960, 600, 0, 0.4, a=1.0, n=22, L=110, rx=430, ry=230, w=9)
    vignette(c, 0.45)


def thumb_right(c, t):
    paper(c)
    grid(c)
    darken(c, 0.2)
    k = 4.3
    F = Frame(960 - 222 * k, 600, k)
    sub_side(c, F, 0.3, inner=1.0, people=1.0, tanks=(0.6, 0.6), masts=(1.0, 0.8),
             hi={'reactor': 1.0, 'shaft': 1.0, 'engine': 0.7, 'sonar': 1.0, 'masts': 1.0}, w=5)
    vx, vy = F(177, -1)
    c.drawCircle(vx, vy, 120, P(OR, 0.4, blur=40))
    vignette(c, 0.45)


if os.environ.get('IO_THUMB'):
    BUILDERS = dict(BUILDERS, c1=lambda C: thumb_left, c9=lambda C: thumb_right)
