"""Inside Out ep03 - How an F1 Engine Actually Works. Blueprint style.

One imagined race told from the driver's seat ("you"), with a fictional race engineer (Sam) on the radio and the
battery bar on the steering wheel as the recurring object. Every engineering number is from a public source (see
meta.json). The car is a generic 2026-style shape, no team, livery or real driver.
"""
import math
import os

from engine import *
from scenekit import *
from bp import *
from f1 import *


def cpt(p, fx, fy, z):
    """screen position of a drawing point p under bp_open(c, fx, fy, z)."""
    return ((p[0] - fx) * z + fx, (p[1] - fy) * z + fy)


def road(c, y, t, speed, a=1.0, x0=-60, x1=W + 60):
    c.drawLine(x0, y, x1, y, P(LB2, 0.8 * a, stroke=3))
    off = (t * speed) % 160
    for i in range(-1, 15):
        x = i * 160 - off
        c.drawLine(x, y + 26, x + 80, y + 26, P(LB2, 0.5 * a, stroke=4))


def lanes(c, t, speed, y0=330, y1=750, a=1.0):
    """straight seen from above: edges + kerbs scrolling left (cars drive right)."""
    c.drawRect(skia.Rect(-100, y0, W + 100, y1), P('#0a2a52', 0.85 * a))
    for yy in (y0, y1):
        c.drawLine(-100, yy, W + 100, yy, P(LB, a, stroke=5))
        off = (t * speed) % 120
        for i in range(-1, 20):
            x = i * 120 - off
            c.drawLine(x, yy + (10 if yy == y1 else -10), x + 60, yy + (10 if yy == y1 else -10), P(RED, 0.8 * a, stroke=10, cap='butt'))
    off = (t * speed) % 260
    for i in range(-1, 10):
        x = i * 260 - off
        c.drawLine(x, (y0 + y1) / 2, x + 120, (y0 + y1) / 2, P(LB2, 0.35 * a, stroke=4))


def sam(c, t, quote, a=1.0, y=760, who='SAM · YOUR RACE ENGINEER', size=52):
    radio(c, 960, y, t, who, quote, a, size=size)


def gauge(c, x, y, r, v, vmax, ticks, label, a=1.0, unit='', red_from=None, colr=OR):
    if a <= 0:
        return
    a0, a1 = 150, 390
    c.drawCircle(x, y, r * 1.08, P(BG1, 0.92 * a))
    arc = skia.Path()
    arc.addArc(skia.Rect(x - r, y - r, x + r, y + r), a0, a1 - a0)
    c.drawPath(arc, P(LB, a, stroke=6))
    if red_from is not None:
        f0 = red_from / vmax
        ra = skia.Path()
        ra.addArc(skia.Rect(x - r, y - r, x + r, y + r), a0 + (a1 - a0) * f0, (a1 - a0) * (1 - f0))
        c.drawPath(ra, P(RED, a, stroke=12, cap='butt'))
    for tv, tl in ticks:
        an = math.radians(a0 + (a1 - a0) * tv / vmax)
        c.drawLine(x + math.cos(an) * r * 0.86, y + math.sin(an) * r * 0.86, x + math.cos(an) * r, y + math.sin(an) * r,
                   P(LB, a, stroke=4))
        text(c, tl, x + math.cos(an) * r * 0.70, y + math.sin(an) * r * 0.70 + 12, 30, 'black', LB, a)
    an = math.radians(a0 + (a1 - a0) * clamp(v / vmax))
    c.drawLine(x, y, x + math.cos(an) * r * 0.92, y + math.sin(an) * r * 0.92, P(colr, a, stroke=8))
    c.drawCircle(x, y, 14, P(colr, a))
    text(c, label, x, y + r * 0.55, 34, 'black', WH, a)


def rewind_icon(c, x, y, s, a=1.0):
    if a <= 0:
        return
    for k in (0, 1):
        dx = -k * 70 * s
        c.drawPath(poly([(x + dx + 30 * s, y - 45 * s), (x + dx + 30 * s, y + 45 * s), (x + dx - 40 * s, y)]), P(OR, a))


def lock_icon(c, x, y, s, closed=1.0, a=1.0):
    if a <= 0:
        return
    rrect(c, x - 40 * s, y - 10 * s, x + 40 * s, y + 55 * s, 8 * s, P(OR if closed > 0.5 else GREEN, a))
    p = skia.Path()
    lift = (1 - closed) * 26 * s
    p.addArc(skia.Rect(x - 28 * s, y - 52 * s - lift, x + 28 * s, y + 4 * s - lift), 180, 180)
    c.drawPath(p, P(OR if closed > 0.5 else GREEN, a, stroke=10 * s))
    c.drawLine(x - 28 * s, y - 24 * s - lift, x - 28 * s, y - 8 * s - (lift if closed < 0.5 else 0), P(OR if closed > 0.5 else GREEN, a, stroke=10 * s))
    c.drawLine(x + 28 * s, y - 24 * s - lift, x + 28 * s, y - 8 * s, P(OR if closed > 0.5 else GREEN, a, stroke=10 * s))


def checkered(c, x0, y0, x1, y1, n, t, a=1.0):
    cw = (x1 - x0) / n
    rows = int((y1 - y0) / cw)
    for i in range(n):
        for j in range(rows):
            if (i + j) % 2 == 0:
                wv = 6 * math.sin(t * 4 + i * 0.6)
                c.drawRect(skia.Rect(x0 + i * cw, y0 + j * cw + wv, x0 + (i + 1) * cw, y0 + (j + 1) * cw + wv), P(WH, 0.85 * a))


def hbar(c, x, y, w_, h_, f, colr, a=1.0, label=None, val=None, lsize=40):
    rrect(c, x, y - h_ / 2, x + w_, y + h_ / 2, 10, P(BG1, 0.9 * a))
    if f > 0:
        rrect(c, x, y - h_ / 2, x + w_ * clamp(f), y + h_ / 2, 10, P(colr, 0.9 * a))
    rrect(c, x, y - h_ / 2, x + w_, y + h_ / 2, 10, P(LB, a, stroke=3))
    if label:
        text(c, label, x, y - h_ / 2 - 16, lsize, 'black', WH, a, align='left')
    if val:
        text(c, val, x + w_ * clamp(f) + 20, y + lsize * 0.36, lsize * 1.2, 'anton', colr, a, align='left')


# ======================================================================= OPEN
def scene_open(C):
    def A(c, t, st):   # last lap, 200 mph, one second behind
        sx, sy = shake(t, 4, 3)
        c.save()
        c.translate(sx, sy)
        mph = int(196 + 4 * eout(clamp(st / 2)) + noise1(t * 3, 2))
        cockpit(c, t, speed=1300, ahead=(1.05 + 0.04 * math.sin(st * 1.3), 0.15 * math.sin(st * 0.8)), batt=0.14, flash=True,
                lap='58/58', mph=mph)
        c.restore()
        tag(c, 'LAST LAP', 330, 250, 64, eout(st / 0.4))
        tag(c, 'GAP +1.0 s', 1590, 250, 64, eout((st - 1.6) / 0.4), color=WH)

    def B(c, t, st):   # half your power from a battery, nearly empty
        bp_open(c, 900, 620, zp(st, 0.06))
        car_side(c, 140, 900, 1640, t, spin=t * 14, inner=1.0, batt=lerp(0.3, 0.1, clamp(st / 2.5)),
                 hi={'batt': 0.6 + 0.4 * math.sin(st * 9)})
        bp_close(c)
        x0, x1, y = 360, 1560, 300
        k = eout(clamp(st / 0.6))
        rrect(c, x0, y - 50, x1, y + 50, 16, P(BG1, 0.9 * k))
        mid = (x0 + x1) / 2
        rrect(c, x0, y - 50, lerp(x0, mid, k), y + 50, 16, P(OR, 0.9 * k))
        ef = lerp(1.0, 0.18, eio(clamp((st - 1.0) / 2.0)))
        rrect(c, mid, y - 50, lerp(mid, mid + (x1 - mid) * ef, k), y + 50, 16, P(GREEN if ef > 0.3 else RED, 0.9 * k))
        text(c, 'FUEL', (x0 + mid) / 2, y + 22, 64, 'anton', WH, k)
        text(c, 'BATTERY', (mid + x1) / 2, y + 22, 64, 'anton', WH, k)
        if ef < 0.3:
            tag(c, 'NEARLY EMPTY', 1300, 470, 52, clamp((0.3 - ef) / 0.1), color=RED)

    def Cq(c, t, st):  # can you still make the pass?
        bp_open(c, 960, 540, zp(st, 0.04))
        lanes(c, t, 1400)
        gapx = 560 + 20 * math.sin(st * 1.5)
        car_top(c, 1260, 470, 380, 0, hi=0.0)
        car_top(c, 1260 - gapx, 610, 380, 0, hi=0.6 + 0.4 * math.sin(st * 6))
        bp_close(c)
        q = 0.85 + 0.15 * math.sin(st * 7)
        text(c, '?', 960, 270 + 0 * q, 230 * q, 'anton', OR, eout(st / 0.3), shadow=0.4)
        lab(c, 'YOU', 1260 - gapx, 840, 44, OR, eout((st - 0.3) / 0.3), align='center')

    def D(c, t, st):   # a thousand horsepower, one small engine and one battery
        bp_open(c, 960, 540, zp(st, 0.04))
        sep = eout(clamp((st - 0.2) / 1.0))
        engine_icon(c, 960 - 360 * sep, 520, 1.5, hi=0.8)
        motor_cut(c, 960, 520 - 40 * sep, 95, t, mode=1.0, label=False)
        battery_pack(c, 960 + 380 * sep, 520, 260, 120, 0.85, cells=True)
        lab(c, 'ENGINE', 960 - 360 * sep, 690, 44, WH, sep, align='center')
        lab(c, 'MOTOR', 960, 690, 44, WH, sep, align='center')
        lab(c, 'BATTERY', 960 + 380 * sep, 690, 44, WH, sep, align='center')
        bp_close(c)
        n = 1000 * eout(clamp((st - 0.4) / 2.2))
        counter(c, '%s HP' % fmt(n), 960, 300, 150, OR, clamp((st - 0.3) / 0.3))

    def E(c, t, st):   # strangest trick: charging with your foot flat down
        bp_open(c, 960, 540, zp(st, 0.04))
        pedal(c, 520, 560, 1.4, eout(clamp(st / 0.6)))
        flow(c, [(760, 480), (1120, 480)], t, BLUE, speed=240, gap=60, size=20, width=8, u=clamp((st - 0.8) / 0.5))
        battery_pack(c, 1420, 480, 380, 180, lerp(0.15, 0.85, eio(clamp((st - 1.0) / 2.2))), col_=BLUE)
        bp_close(c)
        tag(c, 'CHARGING?!', 1420, 320, 64, eout((st - 1.3) / 0.3), color=BLUE)

    def Fz(c, t, st):  # title
        bp_open(c, 960, 640, zp(st, 0.05))
        scan = clamp((st - 0.3) / 2.2)
        car_side(c, 210, 930, 1500, t, spin=t * 4, inner=0.0)
        if scan > 0:
            xs = lerp(210 + 1560, 140, eio(scan))
            c.save()
            c.clipRect(skia.Rect(xs, 0, W, H))
            car_side(c, 210, 930, 1500, t, spin=t * 4, inner=1.0, hi={'engine': 0.6, 'mguk': 0.6, 'batt': 0.6, 'turbo': 0.6},
                     batt=0.7, ghost_body=0.6)
            c.restore()
            c.drawLine(xs, 420, xs, 960, P(OR, 0.9 * (1 - ss(0.95, 1.0, scan)), stroke=4))
        bp_close(c)
        text(c, 'HOW AN F1 ENGINE WORKS', 960, 250, 120, 'anton', WH, eout(st / 0.4), shadow=0.4)
        text(c, 'FROM THE INSIDE OUT', 960, 345, 60, 'black', OR, eout((st - 0.3) / 0.4))

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cq), (C.cut(3), D), (C.cut(4), E), (C.cut(5), Fz)]
    return lambda c, t: run_shots(c, t, shots)


# ======================================================================= C1 THE ENGINE
def scene_c1(C):
    def A(c, t, st):   # cylinders hold less than a big soda bottle
        bp_open(c, 960, 560, zp(st, 0.05))
        soda_bottle(c, 520, 800, 1.45, fill_=0.8 * eout(clamp((st - 3.2) / 1.0)))
        for i in range(6):
            fx = clamp((st - 1.3 - i * 0.28) / 0.4)
            small_cyl(c, 980 + (i % 3) * 190, 520 + (i // 3) * 230, 1.25, fill_=fx * (1 - ss(3.0, 3.6, st)))
        bp_close(c)
        lab(c, '2 LITRE BOTTLE', 520, 880, 46, WH, eout((st - 0.4) / 0.4), align='center')
        lab(c, '6 CYLINDERS = 1.6 LITRES', 1170, 880, 46, OR, eout((st - 1.0) / 0.4), align='center')
        if st > 3.2:
            flow(c, [(950, 300), (760, 260), (620, 330)], t, OR, speed=200, gap=50, size=16, width=6, a=1 - ss(4.2, 4.6, st))

    def B(c, t, st):   # rewind: it sits right behind your seat
        z = 1.0 + 0.9 * eio(clamp((st - 0.9) / 2.2))
        bp_open(c, 600, 760, z)
        F = car_side(c, 140, 900, 1640, t, spin=0.0, inner=clamp((st - 1.2) / 0.6), hi={'engine': ss(1.8, 2.4, st)})
        bp_close(c)
        ex, ey = cpt(F(30, 8.3), 600, 760, z)
        rewind_icon(c, 960, 300, 1.2, eout(st / 0.3) * (1 - ss(1.2, 1.5, st)))
        lab(c, 'REWIND', 960, 420, 60, OR, eout(st / 0.3) * (1 - ss(1.2, 1.5, st)), align='center')
        callout(c, ex, ey, 1240, 320, 'RIGHT BEHIND YOUR SEAT', clamp((st - 2.2) / 0.9), color=OR, size=46)

    def Cv(c, t, st):  # six cylinders, 1.6 L; small but absurdly busy
        s3 = t - C.L(3)
        rpm = 0.35 if s3 < 0 else lerp(0.35, 3.0, clamp(s3 / 1.2))
        bp_open(c, 760, 560, zp(st, 0.05))
        v6_front(c, 760, 700, 8.0, t, rpm=rpm, a=eout(clamp(st / 0.5)), angle_lab=clamp((st - 0.8) / 0.5))
        bp_close(c)
        lab(c, '90° V6', 1250, 500, 80, OR, eout((st - 0.4) / 0.4), align='left', f='black')
        lab(c, '1.6 LITRES · 1 TURBO', 1250, 580, 46, WH, eout((st - 0.8) / 0.4), align='left')
        if s3 > 0:
            tag(c, 'ABSURDLY BUSY', 1420, 760, 56, eout(s3 / 0.3))

    def D(c, t, st):   # 15,000 rpm -> 250 turns a second
        s5 = t - C.L(5)
        bp_open(c, 600, 560, zp(st, 0.04))
        v6_front(c, 560, 720, 6.8, t, rpm=4.0)
        bp_close(c)
        v = 15000 * eout(clamp((st - 0.3) / 2.6))
        gauge(c, 1380, 520, 270, v, 16000, [(0, '0'), (5000, '5'), (10000, '10'), (15000, '15')], 'x1000 RPM',
              red_from=15000)
        counter(c, '%s RPM' % fmt(v), 1380, 220, 96, OR, clamp(st / 0.3))
        if s5 > 0:
            k = eout(clamp(s5 / 0.4))
            rrect(c, 1080, 760, 1680, 860, 18, P(BG1, 0.92 * k))
            text(c, '%d TURNS / SECOND' % int(250 * k), 1380, 832, 62, 'anton', WH, k)

    def E(c, t, st):   # fuel sprays at up to 350 bar
        z = 1.0 + 1.1 * eio(clamp(st / 1.6))
        bp_open(c, 445, 400, z)
        v6_front(c, 760, 760, 8.0, t, rpm=0.5, spray=1.0)
        bp_close(c)
        n = 350 * eout(clamp((st - 0.6) / 1.6))
        kp = clamp((st - 0.5) / 0.3)
        rrect(c, 1080, 300, 1720, 560, 24, P(BG1, 0.92 * kp))
        rrect(c, 1080, 300, 1720, 560, 24, P(OR, kp, stroke=3))
        counter(c, '%d BAR' % n, 1400, 470, 170, OR, clamp((st - 0.5) / 0.3), label='INJECTION PRESSURE', lsize=44)
        ij = cpt((760 - 43.8 * 8, 760 - 43.8 * 8), 445, 400, z)
        callout(c, ij[0], ij[1], 760, 200, 'INJECTOR', clamp((st - 1.2) / 0.8), size=44)

    def F(c, t, st):   # the water pressure two miles down in the ocean
        bp_open(c, 960, 540, zp(st, 0.03))
        top, bot = 170, 860
        c.drawRect(skia.Rect(200, top, 1720, bot), P(SEA, 0.75))
        wl = skia.Path()
        xx = 200
        wl.moveTo(xx, top)
        while xx <= 1720:
            wl.lineTo(xx, top + 5 * math.sin(xx * 0.02 + t * 2))
            xx += 12
        c.drawPath(wl, P(LB, stroke=3))
        d = eout(clamp((st - 0.2) / 2.4))
        ry = lerp(top, bot - 40, d)
        dim_v(c, 330, top, bot - 40, '', u=clamp(st / 0.6), size=34)
        for f, lb_ in ((0.5, '1 MILE'), (1.0, '2 MILES')):
            yy = lerp(top, bot - 40, f)
            c.drawLine(300, yy, 420, yy, P(WH, stroke=3))
            lab(c, lb_, 440, yy + 14, 40, WH, clamp(st / 0.6))
        # a small submarine sinking with the depth line (callback to the last video)
        sx_ = 1050
        hull = poly([(sx_ - 130, ry - 18), (sx_ + 110, ry - 18), (sx_ + 140, ry), (sx_ + 110, ry + 18), (sx_ - 130, ry + 18),
                     (sx_ - 150, ry)])
        art(c, hull, 1.0, 3)
        art(c, poly([(sx_ - 20, ry - 18), (sx_ + 25, ry - 18), (sx_ + 18, ry - 46), (sx_ - 12, ry - 46)]), 1.0, 3)
        for j in range(10):
            an = j * math.pi / 5
            L = 30 + 8 * math.sin(t * 5 + j)
            px, py = sx_ + math.cos(an) * 210, ry + math.sin(an) * 90
            arrowhead(c, px - math.cos(an) * L * 0.2, py - math.sin(an) * L * 0.2, an + math.pi, 16, OR, d)
        bp_close(c)
        counter(c, '≈ 350 BAR', 1450, 330, 100, OR, clamp((st - 1.6) / 0.4), label='ABOUT 3,500 M DOWN', lsize=36)

    def G(c, t, st):   # burning fuel makes roughly half the power
        bp_open(c, 960, 560, zp(st, 0.04))
        car_side(c, 300, 880, 1320, t, spin=t * 10, inner=1.0, hi={'engine': 0.8}, exhaust=1.0, intake=1.0)
        bp_close(c)
        x0, x1, y = 360, 1560, 280
        k = eout(clamp(st / 0.8))
        mid = (x0 + x1) / 2
        rrect(c, x0, y - 50, x1, y + 50, 16, P(BG1, 0.9))
        rrect(c, x0, y - 50, lerp(x0, mid, k), y + 50, 16, P(OR, 0.9))
        pd = P(LB, 0.8, stroke=3)
        pd.setPathEffect(skia.DashPathEffect.Make([14, 10], 0))
        c.drawRoundRect(skia.Rect(mid, y - 50, x1, y + 50), 16, 16, pd)
        text(c, '~400 kW FROM FUEL', (x0 + mid) / 2, y + 20, 52, 'anton', WH, clamp((st - 0.6) / 0.3))
        text(c, 'THE OTHER HALF?', (mid + x1) / 2, y + 20, 52, 'anton', LB, clamp((st - 1.2) / 0.3))

    def H(c, t, st):   # Sam: two minutes, get the turbo ready
        bp_open(c, 960, 480, zp(st, 0.03))
        c.drawRect(skia.Rect(-100, 200, W + 100, 620), P('#0a2a52', 0.8))
        for j in range(5):
            x = 260 + j * 330
            c.drawLine(x, 260 + (j % 2) * 140, x + 120, 260 + (j % 2) * 140, P(WH, 0.7, stroke=6))
        car_top(c, 760, 400 + 0 * st, 420, 0, hi=0.5 + 0.3 * math.sin(st * 4))
        car_top(c, 1260, 330, 420, 0)
        bp_close(c)
        rem = max(0, 120 - st * 3)
        clock_text(c, '%d:%02d' % (rem // 60, rem % 60), 1560, 180, 80)
        sam(c, t, 'Two minutes. Get the turbo ready.', eout((st - 0.3) / 0.4))

    def I(c, t, st):   # this year, that turbo made clean starts harder
        z = 1.0 + 1.2 * eio(clamp(st / 1.6))
        bp_open(c, 460, 700, z)
        F = car_side(c, 140, 900, 1640, t, spin=0.0, inner=1.0, hi={'turbo': 0.6 + 0.4 * math.sin(st * 8)})
        bp_close(c)
        tx_, ty_ = cpt(F(TURBO[0], TURBO[1]), 460, 700, z)
        callout(c, tx_, ty_ - 30, 760, 330, 'THE TURBO', clamp((st - 1.2) / 0.8), color=OR, size=60)
        tag(c, 'CLEAN STARTS: HARDER', 1400, 330, 52, eout((st - 2.0) / 0.4), color=RED)

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cv), (C.cut(4), D), (C.cut(6), E), (C.cut(7), F), (C.cut(8), G),
             (C.cut(9), H), (C.cut(10), I)]
    return lambda c, t: run_shots(c, t, shots)


# ======================================================================= C2 THE TURBO
def scene_c2(C):
    def A(c, t, st):   # grids flash blue for five seconds
        bp_open(c, 960, 520, zp(st, 0.04))
        on = 1.0 if (st % 0.6) < 0.36 else 0.15
        gantry(c, 960, 330, 1.25, reds=0, blue=on)
        c.drawRect(skia.Rect(-100, 560, W + 100, 900), P('#0a2a52', 0.8))
        for j in range(4):
            c.drawLine(300 + j * 380, 640 + (j % 2) * 120, 420 + j * 380, 640 + (j % 2) * 120, P(WH, 0.6, stroke=6))
        car_top(c, 1000, 700, 400, 0)
        bp_close(c)
        n = max(1, 5 - int(clamp((st - 0.4) / 4.0) * 5))
        counter(c, '%d' % n, 1650, 560, 200, BLUE, clamp((st - 0.3) / 0.3), label='COUNTDOWN', lsize=40)

    def B(c, t, st):   # your turbo needs time to wake up
        z = 1.0 + 1.3 * eio(clamp(st / 1.4))
        bp_open(c, 430, 720, z)
        F = car_side(c, 140, 900, 1640, t, spin=0.0, inner=1.0, hi={'turbo': 0.8}, exhaust=0.5 + 0.5 * clamp(st / 2))
        bp_close(c)
        tx_, ty_ = cpt(F(TURBO[0], TURBO[1]), 430, 720, z)
        callout(c, tx_, ty_ - 40, 900, 300, 'TURBOCHARGER', clamp((st - 1.0) / 0.8), color=OR, size=60)

    def Cc(c, t, st):  # exhaust spins turbine, compressor crams in air
        bp_open(c, 960, 520, zp(st, 0.04))
        turbo_cut(c, 960, 500, 9.0, t, spin=1.0, hot=1.0, cold=1.0)
        # exhaust in from below-left into the turbine, out to the left
        flow(c, [(420, 860), (420, 700), (600, 560)], t, OR, speed=220, gap=60, size=18, width=7, u=clamp(st / 0.6))
        flow(c, [(560, 420), (380, 300), (180, 300)], t, OR, speed=220, gap=60, size=18, width=7, a=0.6, u=clamp((st - 0.4) / 0.6))
        # air in from the right into the compressor, out squeezed up toward the engine
        flow(c, [(1820, 500), (1560, 500)], t, BLUE, speed=220, gap=60, size=18, width=7, u=clamp((st - 1.2) / 0.6))
        flow(c, [(1320, 400), (1320, 200), (1100, 160)], t, BLUE, speed=260, gap=40, size=18, width=10, u=clamp((st - 1.8) / 0.6))
        bp_close(c)
        lab(c, 'TURBINE', 690, 760, 52, OR, eout((st - 0.4) / 0.4), align='center')
        lab(c, 'COMPRESSOR', 1230, 760, 52, BLUE, eout((st - 1.4) / 0.4), align='center')
        lab(c, 'HOT EXHAUST', 330, 860, 40, OR, eout((st - 0.2) / 0.4), align='center')
        lab(c, 'FRESH AIR', 1700, 450, 40, BLUE, eout((st - 1.2) / 0.4), align='center')
        lab(c, 'SAME SHAFT', 960, 380, 40, WH, eout((st - 2.6) / 0.4), align='center')

    def D(c, t, st):   # more air, more fuel, more power
        bp_open(c, 960, 560, zp(st, 0.04))
        car_side(c, 300, 900, 1320, t, spin=t * 10, inner=1.0, hi={'engine': ss(1.2, 2.0, st), 'turbo': 0.6}, exhaust=1.0,
                 intake=1.0)
        bp_close(c)
        for i, (s_, colr) in enumerate((('MORE AIR', BLUE), ('MORE FUEL', OR), ('MORE POWER', WH))):
            k = eout(clamp((st - 0.3 - i * 0.9) / 0.4))
            x = 420 + i * 540
            if k > 0:
                tag(c, s_, x, 270, 58, k, color=colr)
            if i < 2 and k > 0.9:
                arrowhead(c, x + 250, 250, 0, 26, WH, clamp((st - 0.9 - i * 0.9) / 0.3))

    def E(c, t, st):   # how fast? guess. faster. 150,000 rpm
        s5, s6 = t - C.L(5), t - C.L(6)
        spin = 1.0 if s5 < 0 else (3.0 if s6 < 0 else 6.0)
        bp_open(c, 620, 540, zp(st, 0.05))
        turbo_cut(c, 620, 520, 10.0, t, spin=spin, hot=1.0, cold=1.0)
        bp_close(c)
        if s6 < 0:
            q = 0.85 + 0.15 * math.sin(st * 7)
            counter(c, '? RPM', 1500, 560, 160 * q, WH, eout((st - 0.3) / 0.3))
            tag(c, 'GUESS', 1500, 300, 80, eout((st - 1.0) / 0.3))
            if s5 > 0:
                tag(c, 'FASTER', 1500, 760, 64, eout(s5 / 0.2), color=OR)
        else:
            n = 150000 * eout(clamp(s6 / 1.2))
            counter(c, fmt(n), 1460, 520, 170, OR, 1.0, label='RPM, AT MOST', lsize=46)
            lab(c, '2,500 TURNS EVERY SECOND', 1460, 760, 44, WH, clamp((s6 - 1.4) / 0.4), align='center')

    def F(c, t, st):   # an electric motor kept it spinning; F1 deleted it
        bp_open(c, 960, 520, zp(st, 0.04))
        dl = clamp((st - 2.4) / 0.9)
        turbo_cut(c, 960, 500, 9.0, t, spin=1.0, mguh=eout(clamp((st - 0.3) / 0.5)), deleted=dl)
        bp_close(c)
        lab(c, '2014-2025', 960, 230, 64, BLUE, eout((st - 0.3) / 0.4) * (1 - ss(2.4, 2.8, st)), align='center')
        if dl > 0.5:
            stamp(c, 'DELETED', 960, 820, st - 3.0, 100, RED)

    def G(c, t, st):   # turbo lag is back; nobody missed it
        bp_open(c, 960, 540, 1.0)
        x0, y0, x1, y1 = 300, 260, 1500, 780
        axes(c, x0, y0, x1, y1, 'TIME', 'POWER')
        u = clamp(st / 2.0)
        tx = lerp(x0, x1, 0.25)
        thr = [(x0, y1 - 20), (tx, y1 - 20), (tx, y0 + 60), (x1 - 20, y0 + 60)]
        trace(c, thr, u, LB, 1.0, 5)
        pts = []
        for i in range(80):
            f = i / 79
            x = lerp(tx, x1 - 20, f)
            v = 1 - math.exp(-max(0, f - 0.05) * 5)
            pts.append((x, lerp(y1 - 20, y0 + 70, v)))
        trace(c, [(x0, y1 - 20), (tx, y1 - 20)] + pts, clamp((st - 0.3) / 2.0), OR, 1.0, 8)
        k = clamp((st - 1.2) / 0.5)
        if k > 0:
            c.drawRect(skia.Rect(tx, y0 + 60, tx + 200, y1 - 20), P(RED, 0.18 * k))
            lab(c, 'LAG', tx + 100, y0 + 40, 64, RED, k, align='center')
        lab(c, 'YOU FLOOR IT', tx - 10, y1 + 52, 34, LB, clamp(st / 0.4), align='center')
        lab(c, 'THROTTLE', x1 - 30, y0 + 44, 34, LB, clamp((st - 0.4) / 0.4), align='right')
        lab(c, 'TURBO POWER', x1 - 30, y0 + 150, 38, OR, clamp((st - 1.6) / 0.4), align='right')
        bp_close(c)
        tag(c, 'NOBODY MISSED IT', 1500, 210, 50, eout((st - 1.8) / 0.3), color=WH)

    def H(c, t, st):   # the battery motor can't push until about 30 mph
        bp_open(c, 960, 520, zp(st, 0.03))
        bp_close(c)
        v = 31 * eio(clamp((st - 0.8) / 2.6))
        gauge(c, 620, 520, 280, v, 60, [(0, '0'), (15, '15'), (30, '30'), (45, '45'), (60, '60')], 'MPH')
        unlocked = v >= 30.5
        motor_cut(c, 1340, 470, 150, t, mode=1.0 if unlocked else 0.6, spin=1.0 if unlocked else 0.0, label=False)
        lock_icon(c, 1340, 470, 1.6, 0.0 if unlocked else 1.0)
        lab(c, 'ELECTRIC PUSH', 1340, 720, 50, OR if unlocked else WH, 1.0, align='center')
        lab(c, 'FROM ABOUT 30 MPH (50 KM/H)', 1340, 780, 36, LB, clamp((st - 1.0) / 0.4), align='center')

    def I(c, t, st):   # lights out; get away clean; turn one is coming
        reds = min(5, int(st / 0.45) + 1)
        out = st > 2.6
        go = clamp((st - 2.6) / 1.4)
        bp_open(c, 960, 540, zp(st, 0.03))
        gantry(c, 960, 230, 1.0, reds=0 if out else reds, blue=0)
        c.drawRect(skia.Rect(-100, 430, W + 100, 860), P('#0a2a52', 0.8))
        for j in range(5):
            c.drawLine(200 + j * 340, 520 + (j % 2) * 220, 320 + j * 340, 520 + (j % 2) * 220, P(WH, 0.6, stroke=6))
        car_top(c, 760 + 900 * ein(go), 740, 360, 0, hi=0.7)
        car_top(c, 1140 + 700 * ein(go), 520, 360, 0)
        bp_close(c)
        if out:
            tag(c, 'LIGHTS OUT', 960, 400, 70, eout((st - 2.6) / 0.25))

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cc), (C.cut(3), D), (C.cut(4), E), (C.cut(7), F), (C.cut(8), G),
             (C.cut(9), H), (C.cut(10), I)]
    return lambda c, t: run_shots(c, t, shots)


# ======================================================================= C3 THE BRAKES
def scene_c3(C):
    def A(c, t, st):   # brakes glow at 1,200 C
        bp_open(c, 760, 540, zp(st, 0.05))
        heat = eio(clamp((st - 0.3) / 3.0))
        brake_disc(c, 720, 520, 300, heat, t, spin=t * lerp(4, 0.4, heat))
        bp_close(c)
        n = 1200 * heat
        counter(c, '%s °C' % fmt(n), 1460, 520, 150, mix(LB, OR, heat), clamp(st / 0.3), label='BRAKE DISC', lsize=44)

    def B(c, t, st):   # pedal at over 200 mph; body slams forward
        s2 = t - C.L(2)
        brake = ss(0.6, 1.2, st)
        mph = int(lerp(205, 75, eio(clamp((st - 0.8) / 4.6))))
        jolt = 0.0 if s2 < 0 else math.exp(-s2 * 3) * 18
        c.save()
        sx, sy = shake(t, 3 + jolt * 0.4, 5)
        c.translate(sx, sy + jolt)
        cockpit(c, t, speed=lerp(1300, 300, brake), boards=clamp(st / 2.4) * 1.0, mph=mph, batt=0.35, lap='12')
        c.restore()
        if s2 > 0:
            tag(c, 'BODY SLAMS FORWARD', 960, 360, 60, eout(s2 / 0.3), color=OR)

    def Cs(c, t, st):  # carbon discs glow, but they're not doing all the work
        bp_open(c, 960, 640, zp(st, 0.05))
        sp = lerp(10, 3, clamp(st / 3))
        road(c, 880, t, lerp(900, 250, clamp(st / 3)))
        F = car_side(c, 160, 880, 1600, t, spin=t * sp, brake=0.85)
        bp_close(c)
        callout(c, 1440, 790, 1560, 450, 'CARBON DISCS', clamp((st - 0.5) / 0.8), color=OR, size=48)
        tag(c, 'NOT DOING ALL THE WORK', 760, 300, 52, eout((st - 2.2) / 0.3), color=WH)

    def D(c, t, st):   # a motor bolted to the engine flips into a generator
        z = 1.0 + 0.9 * eio(clamp(st / 1.5))
        bp_open(c, 700, 820, z)
        flip = ss(2.0, 2.8, st)
        car_side(c, 140, 900, 1640, t, spin=t * 4, inner=1.0, hi={'mguk': 1.0, 'gen': flip})
        bp_close(c)
        motor_cut(c, 1500, 380, 150, t, mode=1 - flip)

    def E(c, t, st):   # rear wheels drive it: speed becomes electricity
        bp_open(c, 900, 700, 1.35)
        F = car_side(c, 140, 900, 1640, t, spin=t * 5, inner=1.0, hi={'mguk': 0.8, 'gen': 1.0, 'batt': 0.5},
                     batt=lerp(0.2, 0.8, eio(clamp((st - 0.8) / 3.4))), rbrake=0.3, brake=0.6)
        rw = F(REAR_W, WR)
        pts = [rw, F(14, 6.0), F(21, 5.0), F(33, 4.4), F(35.5, 4.5)]
        flow(c, pts, t, BLUE, speed=180, gap=40, size=12, width=5, u=clamp(st / 1.0))
        flow(c, [F(38.5, 4.0), F(40.5, 3.8)], t, BLUE, speed=120, gap=30, size=12, width=5, u=clamp((st - 0.8) / 0.4))
        bp_close(c)
        tag(c, 'SPEED BECOMES ELECTRICITY', 960, 250, 60, eout((st - 0.5) / 0.4), color=BLUE)

    def Fq(c, t, st):  # 350 kW, about 470 hp in reverse
        s7 = t - C.L(7)
        bp_open(c, 560, 520, zp(st, 0.04))
        motor_cut(c, 560, 500, 220, t, mode=0.0, spin=1.5)
        bp_close(c)
        n = 350 * eout(clamp(st / 1.2))
        counter(c, '%d kW' % n, 1370, 420, 180, BLUE, 1.0, label='CAN FLOW BACK INTO THE BATTERY', lsize=36)
        if s7 > 0:
            k = eout(clamp(s7 / 0.4))
            counter(c, '≈ 470 HP', 1370, 720, 120, OR, k)
            p = skia.Path()
            p.addArc(skia.Rect(1650, 590, 1760, 700), -200, 250)
            c.drawPath(p, P(OR, k, stroke=8))
            arrowhead(c, 1650, 650, math.pi / 2, 22, OR, k)
            lab(c, 'IN REVERSE', 1370, 800, 44, WH, clamp((s7 - 0.8) / 0.4), align='center')

    def G(c, t, st):   # drag helps slow the car, rear brakes get an easier job
        bp_open(c, 960, 540, zp(st, 0.03))
        car_side(c, 1000, 880, 820, t, spin=t * 6, inner=1.0, hi={'mguk': 1.0, 'gen': 1.0}, rbrake=lerp(0.8, 0.3, clamp(st / 2.4)),
                 brake=0.8)
        bp_close(c)
        k = eio(clamp((st - 0.4) / 2.2))
        hbar(c, 160, 420, 640, 70, lerp(1.0, 0.45, k), OR, label='REAR BRAKES', lsize=40)
        hbar(c, 160, 620, 640, 70, lerp(0.0, 0.55, k), BLUE, label='MOTOR DRAG', lsize=40)
        lab(c, 'SHARE OF REAR BRAKING (ILLUSTRATIVE)', 160, 760, 30, LB, clamp((st - 0.6) / 0.4))

    def H(c, t, st):   # over one lap, more than twice what the battery holds
        bp_open(c, 700, 520, zp(st, 0.03))
        zones = [(0.12, 0.17, BLUE, 1.0), (0.30, 0.34, BLUE, 1.0), (0.52, 0.57, BLUE, 1.0), (0.70, 0.75, BLUE, 1.0),
                 (0.86, 0.90, BLUE, 1.0)]
        track_map(c, 640, 520, 820, zones=zones)
        u = (st * 0.12) % 1.0
        x, y, ang = track_at(u, 640, 520, 820)
        car_top(c, x, y, 70, ang, hi=1.0, glow_col=BLUE)
        bp_close(c)
        f = eout(clamp((st - 0.6) / 3.0))
        stack_x, base = 1300, 820
        unit = 60
        for i in range(9):
            if f * 9 > i:
                hh = unit * clamp(f * 9 - i)
                c.drawRect(skia.Rect(stack_x, base - i * unit - hh, stack_x + 160, base - i * unit), P(BLUE, 0.85))
                c.drawRect(skia.Rect(stack_x, base - i * unit - hh, stack_x + 160, base - i * unit), P(BG1, 1, stroke=3))
        c.drawRect(skia.Rect(stack_x - 10, base - 4 * unit, stack_x + 170, base), P(WH, 1, stroke=5))
        lab(c, 'BATTERY HOLDS 4 MJ', stack_x + 200, base - 4 * unit + 20, 36, WH, 1.0)
        lab(c, 'HARVEST: UP TO 9 MJ A LAP', stack_x + 80, base - 9 * unit - 30, 40, BLUE, clamp((st - 2.4) / 0.4), align='center')

    def I(c, t, st):   # where does all that energy go?
        bp_open(c, 960, 540, zp(st, 0.05))
        battery_pack(c, 960, 560, 520, 240, 0.0, cells=False)
        for j in range(5):
            f = ((st * 0.9 + j / 5.0) % 1.0)
            x = 960 + (j - 2) * 80
            arrowhead(c, x, lerp(150, 430, f), math.pi / 2, 26, BLUE, 1 - f)
        bp_close(c)
        q = 0.85 + 0.15 * math.sin(st * 7)
        text(c, '?', 960, 650, 200 * q, 'anton', OR, eout((st - 0.4) / 0.3))

    shots = [(0, A), (C.cut(1), B), (C.cut(3), Cs), (C.cut(4), D), (C.cut(5), E), (C.cut(6), Fq), (C.cut(8), G),
             (C.cut(9), H), (C.cut(10), I)]
    return lambda c, t: run_shots(c, t, shots)


# ======================================================================= C4 THE BATTERY
def scene_c4(C):
    def A(c, t, st):   # usable charge would run a microwave for about an hour
        bp_open(c, 960, 520, zp(st, 0.04))
        f = clamp((st - 0.5) / 4.2)
        microwave(c, 640, 480, 1.4, t, 60 * eio(f))
        battery_pack(c, 1420, 480, 380, 170, 1 - eio(f), cells=True)
        flow(c, [(1220, 480), (980, 480)], t, OR, speed=200, gap=60, size=18, width=7, u=clamp(st / 0.6))
        bp_close(c)
        lab(c, 'ONE F1 BATTERY (USABLE)', 1420, 650, 40, WH, eout(st / 0.4), align='center')
        lab(c, 'ABOUT 1 HOUR OF MICROWAVE', 640, 760, 46, OR, eout((st - 2.6) / 0.4), align='center')

    def B(c, t, st):   # on your steering wheel, a little bar shows what's left
        z = 1.0 + 0.25 * eio(clamp(st / 3))
        bp_open(c, 960, 520, 1.0)
        bp_close(c)
        c.save()
        cam(c, 960, 520, z)
        steering_wheel(c, 960, 520, 1.55, 0.72, t, mph=184, lap='23')
        c.restore()
        k = clamp((st - 1.0) / 0.5)
        x0_, y0_ = cpt((960 - 153 * 1.55, 520 + 6 * 1.55), 960, 520, z)
        x1_, y1_ = cpt((960 + 153 * 1.55, 520 + 38 * 1.55), 960, 520, z)
        if k > 0:
            pul = 0.6 + 0.4 * math.sin(st * 6)
            rrect(c, x0_ - 10, y0_ - 10, x1_ + 10, y1_ + 10, 12, P(OR, k * pul, stroke=6))
        tag(c, 'YOUR BATTERY BAR', 960, 862, 52, eout(k), color=OR)

    def Cb(c, t, st):  # lithium-ion like your phone; fills and drains more than twice a lap
        bp_open(c, 960, 520, zp(st, 0.03))
        # phone
        art(c, rr_path(260, 260, 480, 700, 30), 1.0, 5)
        battery_pack(c, 370, 470, 110, 54, 0.8, cells=False)
        lab(c, 'LITHIUM-ION', 370, 790, 46, WH, 1.0, align='center')
        k = clamp((st - 1.2) / 0.5)
        lvl = 0.5 + 0.45 * math.sin(max(0, st - 1.5) * 2.4) if st > 1.5 else 0.5
        battery_pack(c, 1200, 470, 560, 220, lvl, cells=True, col_=BLUE if math.cos(max(0, st - 1.5) * 2.4) > 0 else OR)
        bp_close(c)
        cyc = int(max(0, st - 1.5) * 2.4 / (2 * math.pi))
        lab(c, 'FILL', 980, 300, 48, BLUE, k, align='center')
        lab(c, 'DRAIN', 1420, 300, 48, OR, k, align='center')
        if st > 3.0:
            tag(c, 'MORE THAN TWICE A LAP', 1200, 760, 52, eout((st - 3.0) / 0.3))

    def D(c, t, st):   # usable charge: four megajoules
        bp_open(c, 760, 540, zp(st, 0.04))
        battery_pack(c, 760, 520, 820, 300, 1.0, cells=True)
        bp_close(c)
        counter(c, '4 MJ', 760, 560, 170, BG1, eout(clamp(st / 0.4)))
        lab(c, 'USABLE ENERGY ON TRACK', 760, 780, 46, WH, eout((st - 0.4) / 0.4), align='center')

    def E(c, t, st):   # flat out, how long does it last? guess. not long. about eleven seconds
        s6 = t - C.L(6)
        s5 = t - C.L(5)
        bp_open(c, 960, 540, zp(st, 0.03))
        secs = 0.0 if s6 < 0 else min(11.4, s6 * 9.0)
        stopwatch(c, 640, 480, 230, secs, label=None)
        battery_pack(c, 1380, 520, 420, 190, 1 - secs / 11.4, cells=True)
        bp_close(c)
        if s6 < 0:
            q = 0.85 + 0.15 * math.sin(st * 7)
            text(c, '?', 640, 550, 200 * q, 'anton', WH, eout(st / 0.3))
            tag(c, 'GUESS', 1380, 300, 80, eout((st - 1.2) / 0.3))
            tag(c, 'FLAT OUT: 350 kW', 1380, 760, 46, eout((st - 0.4) / 0.3), color=WH)
            if s5 > 0:
                tag(c, 'NOT LONG', 640, 850, 56, eout(s5 / 0.2), color=OR)
        else:
            counter(c, '%.0f SECONDS' % min(11, secs) if secs < 11.3 else '≈ 11 SECONDS', 1380, 800, 100, OR, 1.0)

    def F(c, t, st):   # a lap takes well over a minute
        bp_open(c, 960, 540, zp(st, 0.03))
        bp_close(c)
        x0, x1 = 200, 1720
        k = eout(clamp(st / 1.2))
        hbar(c, x0, 460, (x1 - x0), 90, k, LB2, label='ONE LAP: WELL OVER A MINUTE', lsize=44)
        hbar(c, x0, 660, (x1 - x0) * 11.4 / 90.0, 90, 1.0 if st > 1.0 else 0, OR, lsize=44)
        lab(c, 'FULL ELECTRIC: ~11 s', x0 + (x1 - x0) * 11.4 / 90.0 + 30, 676, 48, OR, clamp((st - 1.2) / 0.4))
        tag(c, "CAN'T FLOOR IT EVERYWHERE", 960, 840, 52, eout((st - 2.2) / 0.3), color=RED)

    def G(c, t, st):   # Sam: harvest here, deploy there
        bp_open(c, 960, 460, zp(st, 0.03))
        k1, k2 = clamp((st - 0.3) / 0.5), clamp((st - 1.3) / 0.5)
        zones = [(0.12, 0.17, BLUE, k1), (0.30, 0.34, BLUE, k1), (0.52, 0.57, BLUE, k1), (0.86, 0.90, BLUE, k1),
                 (0.93, 1.06, OR, k2), (0.20, 0.27, OR, k2), (0.60, 0.68, OR, k2)]
        track_map(c, 960, 400, 820, zones=zones)
        bp_close(c)
        sam(c, t, 'Harvest here. Deploy there.', eout((st - 0.1) / 0.3), y=790)

    def H(c, t, st):   # every lap is a budget; spend it wrong and someone gets past
        bp_open(c, 960, 540, zp(st, 0.03))
        lanes(c, t, 1300, 330, 750)
        pass_ = eio(clamp((st - 1.0) / 2.6))
        car_top(c, 900, 610, 380, 0, hi=0.4)
        car_top(c, lerp(380, 1420, pass_), 470, 380, 0)
        bp_close(c)
        steering_wheel(c, 300, 230, 0.55, lerp(0.15, 0.0, clamp(st / 2)), t, flash=True)
        tag(c, 'SPENT IN THE WRONG PLACE', 1250, 220, 50, eout((st - 0.4) / 0.3), color=RED)

    def I(c, t, st):   # the straight
        cockpit(c, t, speed=1500, mph=int(lerp(170, 200, clamp(st / 2.5))), batt=0.95, lap='24', deploy=0.8)
        tag(c, 'THE STRAIGHT', 960, 360, 72, eout((st - 0.3) / 0.3))

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cb), (C.cut(3), D), (C.cut(4), E), (C.cut(7), F), (C.cut(8), G),
             (C.cut(9), H), (C.cut(10), I)]
    return lambda c, t: run_shots(c, t, shots)


# ======================================================================= C5 THE MOTOR (MGU-K)
def scene_c5(C):
    def A(c, t, st):   # down the straight, an electric motor adds 470 hp
        bp_open(c, 960, 560, zp(st, 0.04))
        road(c, 880, t, 1400)
        F = car_side(c, 160, 880, 1600, t, spin=t * 16, inner=1.0, hi={'mguk': 1.0, 'batt': 0.5}, batt=lerp(0.9, 0.6, clamp(st / 4)))
        flow(c, [F(43.5, 3.8), F(38.5, 4.2)], t, OR, speed=140, gap=30, size=12, width=5, u=clamp(st / 0.4))
        flow(c, [F(32.5, 4.4), F(21, 5.0), F(14, 6.0), F(REAR_W, WR)], t, OR, speed=180, gap=40, size=12, width=5,
             u=clamp((st - 0.3) / 0.6))
        bp_close(c)
        counter(c, '+470 HP', 1400, 300, 150, OR, eout((st - 0.8) / 0.4), label='ELECTRIC', lsize=44)

    def B(c, t, st):   # same motor that harvested your braking; now it pushes
        bp_open(c, 960, 520, zp(st, 0.04))
        m = ss(1.2, 2.0, st)
        motor_cut(c, 960, 470, 200, t, mode=m, spin=lerp(-1.0, 1.5, m))
        bp_close(c)
        lab(c, 'BRAKING', 420, 470, 60, BLUE, 1 - m, align='center')
        lab(c, 'STRAIGHT', 1500, 470, 60, OR, m, align='center')

    def Cm(c, t, st):  # MGU-K, 60,000 rpm
        bp_open(c, 700, 520, zp(st, 0.05))
        motor_cut(c, 700, 500, 260, t, mode=1.0, spin=6.0, label=False)
        bp_close(c)
        lab(c, 'MGU-K', 1380, 300, 110, OR, eout(st / 0.4), align='center', f='black')
        lab(c, 'MOTOR GENERATOR UNIT - KINETIC', 1380, 370, 34, LB, eout((st - 0.3) / 0.4), align='center')
        n = 60000 * eout(clamp((st - 1.2) / 1.6))
        counter(c, fmt(n), 1380, 620, 150, WH, clamp((st - 1.1) / 0.3), label='RPM, AT MOST', lsize=40)

    def D(c, t, st):   # 120 kW last year, 350 now; almost triple
        s4 = t - C.L(4)
        bp_open(c, 960, 540, zp(st, 0.03))
        y0 = 800
        for i, (lab_, v, colr, t0) in enumerate((('2025: 120 kW', 120, LB2, 0.2), ('2026: 350 kW', 350, OR, 1.8))):
            x = 640 + i * 560
            k = eout(clamp((st - t0) / 0.9))
            h = v * 1.45 * k
            rrect(c, x - 130, y0 - h, x + 130, y0, 10, P(colr, 0.88))
            text(c, lab_, x, y0 + 64, 52, 'anton', WH, clamp((st - t0) / 0.3))
        c.drawLine(380, y0, 1480, y0, P(LB, stroke=3))
        bp_close(c)
        if s4 > 0:
            text(c, 'x3', 900, 420, 160, 'anton', OR, eout(s4 / 0.3), shadow=0.4)
            lab(c, 'ALMOST', 900, 270, 50, WH, eout(s4 / 0.3), align='center')

    def E(c, t, st):   # engine plus motor: around a thousand horsepower
        bp_open(c, 960, 540, zp(st, 0.03))
        x0, y, h = 260, 470, 140
        k1 = eout(clamp(st / 0.8))
        k2 = eout(clamp((st - 0.7) / 0.8))
        w1, w2 = 400 * 1.9, 350 * 1.9
        rrect(c, x0, y - h / 2, x0 + w1 * k1, y + h / 2, 12, P(OR, 0.9))
        rrect(c, x0 + w1, y - h / 2, x0 + w1 + w2 * k2, y + h / 2, 12, P(BLUE, 0.9))
        text(c, 'ENGINE ~400 kW', x0 + w1 / 2, y + 22, 54, 'anton', WH, k1)
        text(c, 'MOTOR 350 kW', x0 + w1 + w2 / 2, y + 22, 54, 'anton', WH, k2)
        bp_close(c)
        counter(c, '≈ 1,000 HP', 960, 760, 140, OR, eout((st - 1.4) / 0.4))

    def F(c, t, st):   # above about 180 mph the push fades; gone by about 220
        s7 = t - C.L(7)
        bp_open(c, 960, 540, 1.0)
        x0, y0, x1, y1 = 220, 330, 1150, 800
        axes(c, x0, y0, x1, y1, 'SPEED', 'ELECTRIC kW', size=30)
        sx = lambda kmh: lerp(x0, x1 - 40, kmh / 380.0)
        sy = lambda kw: lerp(y1, y0 + 60, kw / 350.0)
        curve = [(sx(v), sy(350 if v <= 290 else max(0, 350 * (355 - v) / 65.0))) for v in range(0, 381, 5)]
        u = clamp(st / 2.6) if s7 < 0 else 1.0
        trace(c, curve, u, OR, 1.0, 8)
        for kmh, lb_ in ((290, '180 MPH'), (355, '220 MPH')):
            k = clamp((st - (0.8 if kmh == 290 else 99)) / 0.4) if kmh == 290 else (eout(s7 / 0.4) if s7 > 0 else 0)
            pd = P(WH, 0.7 * k, stroke=3)
            pd.setPathEffect(skia.DashPathEffect.Make([12, 10], 0))
            c.drawLine(sx(kmh), y0 + 30, sx(kmh), y1, pd)
            lab(c, lb_, sx(kmh), y0 + 18, 34, WH, k, align='center')
        lab(c, '350', x0 - 20, sy(350) + 12, 32, OR, clamp(st / 0.5), align='right')
        bp_close(c)
        car_side(c, 1260, 820, 560, t, spin=t * 18, inner=1.0, hi={'mguk': (1.0 if s7 < 0 else 0.15)})
        tag(c, 'FADES' if s7 < 0 else 'GONE', 1540, 520, 70, eout((st - 1.0) / 0.3), color=OR if s7 < 0 else RED)

    def G(c, t, st):   # works hardest coming out of corners
        bp_open(c, 960, 540, zp(st, 0.04))
        k = 1.0
        # a hairpin seen from above: in from the top right, out to the right along the bottom
        pts = [(1900, 260), (900, 260), (600, 300), (480, 450), (600, 610), (900, 660), (1900, 660)]
        pth = poly(pts, False)
        c.drawPath(pth, P('#0a2a52', 0.9, stroke=150))
        c.drawPath(pth, P(LB, 0.9, stroke=4))
        exit_ = poly([(820, 650), (1300, 660), (1900, 660)], False)
        c.drawPath(exit_, P(OR, 0.35, stroke=150, cap='butt'))
        u = clamp(st / 3.6)
        if u < 0.45:
            f = u / 0.45
            x, y, ang = lerp(1700, 640, f), 260, 180
        elif u < 0.7:
            f = (u - 0.45) / 0.25
            an = math.pi / 2 + math.pi * f
            x, y, ang = 640 + math.cos(an) * 165, 460 - math.sin(an) * 200, 180 - 180 * f
        else:
            f = (u - 0.7) / 0.3
            x, y, ang = lerp(640, 1700, ein(f)), 660, 0
        car_top(c, x, y, 230, ang, hi=1.0 if u >= 0.7 else 0.0)
        bp_close(c)
        tag(c, 'CORNER EXIT: ELECTRIC WORKS HARDEST', 1140, 860, 48, eout((st - 1.6) / 0.3))

    def H(c, t, st):   # the strangest trick is still coming
        bp_open(c, 960, 540, zp(st, 0.04))
        pedal(c, 560, 560, 1.3, 1.0)
        battery_pack(c, 1360, 480, 380, 180, 0.35 + 0.2 * math.sin(st * 2), col_=BLUE)
        text(c, '?', 1360, 760, 140, 'anton', BLUE, 1.0)
        bp_close(c)
        tag(c, 'STILL TO COME', 960, 230, 70, eout(st / 0.3))

    def I(c, t, st):   # the thing every engine burns
        z = 1.0 + 0.8 * eio(clamp(st / 2))
        bp_open(c, 760, 760, z)
        car_side(c, 140, 900, 1640, t, spin=0, inner=1.0, hi={'fuel': 0.6 + 0.4 * math.sin(st * 5)})
        bp_close(c)
        drop_icon(c, 1500, 420, 1.3, eout((st - 0.8) / 0.4))
        lab(c, 'FUEL', 1500, 620, 64, OR, eout((st - 0.8) / 0.4), align='center')

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cm), (C.cut(3), D), (C.cut(5), E), (C.cut(6), F), (C.cut(8), G),
             (C.cut(9), H), (C.cut(10), I)]
    return lambda c, t: run_shots(c, t, shots)


# ======================================================================= C6 THE FUEL
def scene_c6(C):
    def A(c, t, st):   # fuel made from waste, plants, even air
        bp_open(c, 960, 520, zp(st, 0.04))
        k = [eout(clamp((st - 0.3 - i * 0.6) / 0.4)) for i in range(3)]
        bin_icon(c, 380, 330, 1.0, k[0])
        leaf_icon(c, 380, 560, 1.0, k[1])
        air_icon(c, 380, 760, 0.9, t, k[2])
        for i, yy in enumerate((300, 530, 740)):
            if k[i] > 0.5:
                flow(c, [(520, yy), (900, 520), (1180, 520)], t, OR, speed=220, gap=60, size=16, width=6, u=clamp((st - 0.6 - i * 0.6) / 0.6))
        drop_icon(c, 1420, 520, 1.8, eout((st - 1.4) / 0.4))
        bp_close(c)
        lab(c, 'WASTE', 600, 260, 40, WH, k[0])
        lab(c, 'PLANTS', 600, 490, 40, WH, k[1])
        lab(c, 'AIR', 600, 700, 40, WH, k[2])
        lab(c, 'RACE FUEL', 1420, 800, 56, OR, eout((st - 1.6) / 0.4), align='center')

    def B(c, t, st):   # very fancy garbage
        bp_open(c, 960, 560, zp(st, 0.05))
        bin_icon(c, 960, 620, 2.0, 1.0)
        hk = eout(clamp((st - 1.2) / 0.4))
        hy = lerp(140, 300, hk)
        if hk > 0:
            c.drawRect(skia.Rect(880, hy - 120, 1040, hy), P(BG1, hk))
            c.drawRect(skia.Rect(880, hy - 120, 1040, hy), P(LB, hk, stroke=5))
            c.drawRect(skia.Rect(830, hy, 1090, hy + 18), P(LB, hk))
            c.drawRect(skia.Rect(880, hy - 30, 1040, hy - 10), P(OR, hk))
        for j in range(6):
            an = j * 1.047 + st
            r = 330 + 20 * math.sin(st * 4 + j)
            x, y = 960 + math.cos(an) * r, 560 + math.sin(an) * r * 0.6
            s_ = 14 * (0.6 + 0.4 * math.sin(st * 6 + j)) * clamp((st - 1.8) / 0.3)
            if s_ > 0:
                c.drawPath(poly([(x, y - s_ * 2), (x + s_ * 0.5, y - s_ * 0.5), (x + s_ * 2, y), (x + s_ * 0.5, y + s_ * 0.5),
                                 (x, y + s_ * 2), (x - s_ * 0.5, y + s_ * 0.5), (x - s_ * 2, y), (x - s_ * 0.5, y - s_ * 0.5)]), P(OR))
        bp_close(c)
        tag(c, '100% SUSTAINABLE FUEL', 960, 860 - 20, 50, eout((st - 0.2) / 0.3))

    def Cf(c, t, st):  # the rules limit energy flow, not fuel flow; every drop counts
        s3 = t - C.L(3)
        bp_open(c, 760, 540, zp(st, 0.03))
        c.drawLine(140, 560, 1300, 560, P(LB, stroke=26))
        c.drawLine(140, 560, 1300, 560, P(BG1, stroke=16))
        for j in range(10):
            f = ((j / 10.0) + st * 0.5) % 1.0
            drop_icon(c, lerp(160, 1280, f), 560, 0.12, 1.0, OR, 0.9)
        rrect(c, 560, 470, 760, 650, 14, P(BG1))
        rrect(c, 560, 470, 760, 650, 14, P(OR, stroke=4))
        lab(c, 'METER', 660, 690, 34, OR, 1.0, align='center')
        if s3 > 0:
            small_cyl(c, 1400, 720, 1.6, fill_=0.3 + 0.2 * math.sin(st * 4))
            for j in range(4):
                f = ((st * 1.2 + j / 4.0) % 1.0)
                drop_icon(c, 1400, lerp(320, 560, f), 0.2, 1 - f)
        bp_close(c)
        ga = eout((st - 0.6) / 0.4)
        gauge(c, 860, 310, 175, 2950 + 30 * math.sin(st * 3), 3300, [], 'ENERGY / HOUR', a=ga, red_from=3000)
        lab(c, 'LIMIT', 1060, 300, 40, RED, ga, align='left')
        if s3 > 0:
            tag(c, 'EVERY DROP COUNTS', 1300, 880 - 40, 52, eout(s3 / 0.3))

    def D(c, t, st):   # 2013: 160 kg in a race; now ~70. less than half
        s5 = t - C.L(5)
        bp_open(c, 960, 540, zp(st, 0.03))
        bp_close(c)
        k1 = eout(clamp((st - 0.3) / 1.2))
        k2 = eout(clamp((st - 3.4) / 1.0))
        hbar(c, 260, 420, 1300, 110, 160 / 170.0 * k1, LB2, label='2013: FUEL FOR ONE RACE', val='160 kg', lsize=46)
        hbar(c, 260, 680, 1300, 110, 70 / 170.0 * k2, OR, label='2026 TARGET', val='~70 kg', lsize=46)
        if s5 > 0:
            tag(c, 'LESS THAN HALF', 1250, 860 - 20, 60, eout(s5 / 0.25))

    def E(c, t, st):   # test bench: over half; road car about 30%
        s7 = t - C.L(7)
        bp_open(c, 960, 540, zp(st, 0.03))
        bp_close(c)
        k1 = eout(clamp((st - 0.3) / 1.2))
        hbar(c, 260, 400, 1300, 120, 0.5 * k1, OR, label='F1 ENGINE, LAST GENERATION (TEST BENCH)', val='50%+', lsize=44)
        if s7 > 0:
            k2 = eout(clamp(s7 / 0.8))
            hbar(c, 260, 680, 1300, 120, 0.3 * k2, LB2, label='TYPICAL ROAD CAR ENGINE', val='~30%', lsize=44)
        lab(c, "SHARE OF THE FUEL'S ENERGY TURNED INTO POWER", 960, 220, 40, WH, clamp(st / 0.4), align='center')

    def F(c, t, st):   # the rest leaves as heat
        bp_open(c, 960, 600, zp(st, 0.04))
        F_ = car_side(c, 160, 880, 1600, t, spin=t * 12, inner=1.0, hi={'sidepod': 0.5 + 0.3 * math.sin(st * 3)}, exhaust=1.0)
        for (ux, uy) in ((31, 11), (36, 11.5), (41, 12)):
            x, y = F_(ux, uy)
            heat_wiggle(c, x, y - 10, t + ux, clamp((st - 0.6) / 0.4), n=2, h=150, colr=RED)
        x, y = F_(-3, 10)
        heat_wiggle(c, x, y - 10, t, clamp((st - 0.2) / 0.4), n=3, h=170, colr=OR)
        bp_close(c)
        lab(c, 'EXHAUST', 190, 500, 46, OR, clamp((st - 0.4) / 0.4), align='center')
        lab(c, 'RADIATORS', 740, 500, 46, RED, clamp((st - 0.9) / 0.4), align='center')

    def G(c, t, st):   # four engines for the whole season
        bp_open(c, 960, 540, zp(st, 0.03))
        for i in range(4):
            k = pop(st, 0.3 + i * 0.35)
            if k > 0:
                c.save()
                c.translate(420 + i * 360, 470)
                c.scale(k, k)
                engine_icon(c, 0, 0, 1.4, hi=0.3)
                c.restore()
        bp_close(c)
        x0, x1 = 240, 1680
        for j in range(24):
            k = clamp((st - 1.8 - j * 0.05) / 0.2)
            xx = lerp(x0, x1, j / 23.0)
            c.drawCircle(xx, 760, 14, P(OR if (j // 6) % 2 == 0 else LB, k))
        lab(c, 'A WHOLE SEASON OF RACES', 960, 840, 40, WH, clamp((st - 2.4) / 0.4), align='center')
        counter(c, '4 ENGINES', 960, 250, 100, OR, eout((st - 1.2) / 0.4), label='PER DRIVER, PER SEASON', lsize=36)

    def H(c, t, st):   # the battery keeps running dry
        bp_open(c, 960, 520, 1.0)
        bp_close(c)
        z = 1.0 + 0.15 * eio(clamp(st / 4))
        c.save()
        cam(c, 960, 520, z)
        steering_wheel(c, 960, 520, 1.55, lerp(0.5, 0.05, eio(clamp((st - 0.5) / 3.0))), t, flash=st > 2.6, mph=192, lap='39')
        c.restore()
        tag(c, 'RUNNING DRY', 960, 180, 64, eout((st - 2.6) / 0.3), color=RED)

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cf), (C.cut(4), D), (C.cut(6), E), (C.cut(8), F), (C.cut(9), G),
             (C.cut(10), H)]
    return lambda c, t: run_shots(c, t, shots)


# ======================================================================= C7 LOW BATTERY
def speed_trace(c, x0, y0, x1, y1, u, cliff=0.45, a=1.0, label=True):
    axes(c, x0, y0, x1, y1, 'DOWN THE STRAIGHT', 'SPEED', a)
    pts = []
    for i in range(81):
        f = i / 80
        sp = 1 - math.exp(-f * 6)
        if f > cliff:
            sp -= 0.42 * eio(clamp((f - cliff) / 0.25))
        pts.append((lerp(x0 + 10, x1 - 30, f), lerp(y1 - 10, y0 + 60, sp)))
    trace(c, pts, u, OR, a, 8)
    return pts


def scene_c7(C):
    def A(c, t, st):   # foot flat on the floor, and the car slows down
        bp_open(c, 960, 540, zp(st, 0.03))
        pedal(c, 360, 560, 1.2, 1.0)
        pts = speed_trace(c, 700, 260, 1750, 760, clamp(st / 3.0))
        if st > 2.0:
            x, y = pts[int(80 * 0.6)]
            arrowhead(c, x + 10, y + 50, math.pi / 2, 28, RED, clamp((st - 2.0) / 0.3))
        bp_close(c)
        tag(c, 'SLOWING DOWN?!', 1260, 190, 60, eout((st - 2.2) / 0.3), color=RED)

    def B(c, t, st):   # lap 40, the bar is flashing red
        z = 1.0 + 0.2 * eio(clamp(st / 3))
        bp_open(c, 960, 520, 1.0)
        bp_close(c)
        c.save()
        cam(c, 960, 520, z)
        steering_wheel(c, 960, 520, 1.55, 0.04, t, flash=True, mph=int(lerp(205, 188, clamp(st / 3))), lap='40')
        c.restore()
        tag(c, 'LAP 40', 960, 180, 70, eout(st / 0.3))

    def Cc(c, t, st):  # clipping
        bp_open(c, 960, 540, 1.0)
        pts = speed_trace(c, 260, 260, 1500, 780, 1.0)
        k = clamp((st - 0.6) / 0.5)
        if k > 0:
            xa = lerp(260, 1500, 0.45)
            c.drawRect(skia.Rect(xa, 300, 1480, 760), P(RED, 0.15 * k))
            lab(c, 'BATTERY EMPTY', (xa + 1480) / 2, 350, 44, RED, k, align='center')
        bp_close(c)
        battery_pack(c, 1680, 460, 260, 120, 0.02, flash=True, t=t)
        tag(c, 'CLIPPING', 1680, 650, 70, eout((st - 1.2) / 0.3), color=RED)

    def D(c, t, st):   # Sam: lift and coast. save it.
        bp_open(c, 960, 440, zp(st, 0.03))
        lanes(c, t, 900, 200, 560)
        car_top(c, 960, 380, 420, 0, hi=0.4)
        bp_close(c)
        sam(c, t, 'Lift and coast. Save it.', eout(st / 0.3), y=760)

    def E(c, t, st):   # lift off early before the corner, let the motor recharge
        bp_open(c, 960, 520, zp(st, 0.03))
        pts = [(-100, 640), (1250, 640), (1500, 600), (1640, 450), (1620, 260)]
        pth = poly(pts, False)
        c.drawPath(pth, P('#0a2a52', 0.9, stroke=170))
        c.drawPath(pth, P(LB, 0.9, stroke=4))
        lift_x, brake_x = 640, 1060
        k1, k2 = clamp((st - 0.3) / 0.4), clamp((st - 0.9) / 0.4)
        for x, lb_, colr, k in ((lift_x, 'LIFT', BLUE, k1), (brake_x, 'BRAKE', RED, k2)):
            c.drawLine(x, 550, x, 730, P(colr, k, stroke=8))
            lab(c, lb_, x, 790, 52, colr, k, align='center')
        z = clamp((st - 1.3) / 0.5)
        c.drawRect(skia.Rect(lift_x, 560, brake_x, 720), P(BLUE, 0.25 * z))
        u = clamp(st / 4.0)
        x = lerp(80, 1160, u)
        car_top(c, x, 640, 260, 0, hi=1.0 if lift_x < x < brake_x + 60 else 0.0, glow_col=BLUE)
        bp_close(c)
        battery_pack(c, 1500, 220, 300, 120, lerp(0.05, 0.4, clamp((st - 1.6) / 2.5)), col_=BLUE)
        lab(c, 'RECHARGING', 1500, 330, 40, BLUE, z, align='center')

    def Fw(c, t, st):  # would you lift on purpose, with a car right on your tail?
        bp_open(c, 960, 540, zp(st, 0.05))
        lanes(c, t, 1200, 330, 750)
        wob = 6 * math.sin(st * 3)
        car_top(c, 1060, 540, 440, 0, hi=0.5)
        car_top(c, 560 + wob, 540 + 20 * math.sin(st * 1.7), 440, 0)
        bp_close(c)
        text(c, 'WOULD YOU LIFT?', 960, 250, 110, 'anton', OR, eout(st / 0.3), shadow=0.4)
        tag(c, 'GAP BEHIND: 0.3 s', 960, 860 - 20, 50, eout((st - 0.8) / 0.3), color=WH)

    def G(c, t, st):   # foot stays flat, the motor flips back to generator
        bp_open(c, 960, 540, zp(st, 0.04))
        pedal(c, 330, 560, 1.15, 1.0)
        flip = ss(1.6, 2.4, st)
        motor_cut(c, 960, 470, 170, t, mode=1 - flip, spin=1.5)
        battery_pack(c, 1560, 470, 340, 160, lerp(0.1, 0.55, clamp((st - 2.4) / 3)), col_=BLUE)
        if flip > 0.5:
            flow(c, [(1170, 470), (1370, 470)], t, BLUE, speed=220, gap=50, size=18, width=7)
        bp_close(c)
        tag(c, 'FOOT DOWN. STILL CHARGING.', 960, 220, 56, eout((st - 2.6) / 0.3), color=BLUE)

    def H(c, t, st):   # up to 250 kW from the rear wheels: super clipping
        bp_open(c, 960, 640, 1.0)
        road(c, 880, t, 1300)
        F = car_side(c, 160, 880, 1600, t, spin=t * 16, inner=1.0, hi={'mguk': 1.0, 'gen': 1.0, 'engine': 0.6},
                     batt=lerp(0.3, 0.8, clamp(st / 5)), exhaust=1.0)
        flow(c, [F(REAR_W, WR), F(14, 6.0), F(21, 5.0), F(33, 4.4), F(35.5, 4.5)], t, BLUE, speed=180, gap=40, size=12,
             width=5)
        flow(c, [F(38.5, 4.0), F(40.5, 3.8)], t, BLUE, speed=120, gap=30, size=12, width=5)
        bp_close(c)
        n = 250 * eout(clamp((st - 0.3) / 1.2))
        counter(c, 'UP TO %d kW' % n, 1300, 260, 110, BLUE, clamp(st / 0.3))
        tag(c, 'SUPER CLIPPING', 1300, 420, 64, eout((st - 2.4) / 0.3))

    def I(c, t, st):   # the car behind slips past; battery full again
        bp_open(c, 960, 540, zp(st, 0.03))
        lanes(c, t, 1100, 330, 750)
        p = eio(clamp((st - 0.2) / 2.8))
        car_top(c, 900, 610, 380, 0, hi=0.3)
        car_top(c, lerp(380, 1500, p), 470, 380, 0)
        bp_close(c)
        steering_wheel(c, 300, 230, 0.55, lerp(0.5, 1.0, clamp(st / 3)), t)
        tag(c, 'BATTERY FULL', 1500, 220, 56, eout((st - 2.4) / 0.3), color=GREEN)

    def J(c, t, st):   # F1 plans to cut electric power to 300 kW next year
        bp_open(c, 960, 540, zp(st, 0.03))
        y0 = 800
        for i, (lab_, v, colr, t0) in enumerate((('2026: 350 kW', 350, OR, 0.3), ('2027 PLAN: 300 kW', 300, LB2, 2.0))):
            x = 640 + i * 620
            k = eout(clamp((st - t0) / 0.9))
            h = v * 1.4 * k
            rrect(c, x - 140, y0 - h, x + 140, y0, 10, P(colr, 0.88))
            text(c, lab_, x, y0 + 64, 52, 'anton', WH, clamp((st - t0) / 0.3))
        c.drawLine(360, y0, 1560, y0, P(LB, stroke=3))
        bp_close(c)
        lab(c, 'MAX ELECTRIC POWER', 960, 200, 56, WH, eout(st / 0.4), align='center')
        lab(c, 'ENGINE GETS MORE FUEL FLOW INSTEAD', 960, 270, 36, LB, eout((st - 3.4) / 0.4), align='center')

    def K(c, t, st):   # last lap, one second behind, time for your secret weapon
        cockpit(c, t, speed=1300, ahead=(1.05, 0.1 * math.sin(st)), batt=1.0, mph=int(lerp(190, 200, clamp(st / 3))),
                lap='58/58')
        tag(c, 'LAST LAP', 330, 250, 64, eout(st / 0.3))
        tag(c, 'GAP +1.0 s', 1590, 250, 64, eout((st - 0.6) / 0.3), color=WH)

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cc), (C.cut(3), D), (C.cut(4), E), (C.cut(5), Fw), (C.cut(6), G),
             (C.cut(7), H), (C.cut(8), I), (C.cut(9), J), (C.cut(10), K)]
    return lambda c, t: run_shots(c, t, shots)


# ======================================================================= C8 OVERTAKE
def scene_c8(C):
    def A(c, t, st):   # within one second of the car ahead: extra energy
        bp_open(c, 960, 540, zp(st, 0.03))
        lanes(c, t, 1300, 330, 750)
        det = (W + 200) - ((st * 500) % (W + 400))
        c.drawLine(det, 330, det, 750, P(OR, 0.8, stroke=8))
        car_top(c, 1260, 540, 380, 0)
        car_top(c, 700, 540, 380, 0, hi=0.6 + 0.4 * math.sin(st * 6))
        dim_h(c, 890, 1070, 440, '1.0 s', u=clamp((st - 0.4) / 0.6), size=44)
        bp_close(c)
        tag(c, '+ EXTRA ENERGY', 960, 220, 64, eout((st - 1.6) / 0.3), color=OR)

    def B(c, t, st):   # overtake mode replaced DRS, the opening rear wing
        bp_open(c, 960, 520, zp(st, 0.03))
        x, y, s = 700, 760, 16
        car_rear(c, x, y, s)
        flap = 0.5 + 0.5 * math.sin(st * 3)
        fy = y - 21.5 * s
        c.drawLine(x - 13 * s, fy - flap * 40, x + 13 * s, fy - flap * 40, P(OR, 0.8, stroke=8))
        k = clamp((st - 1.4) / 0.5)
        if k > 0:
            c.drawLine(x - 300, y - 500, x + 300, y + 20, P(RED, k, stroke=14))
        bp_close(c)
        lab(c, 'DRS (2011-2025)', 700, 200, 56, WH, eout(st / 0.3), align='center')
        kk = back(clamp((st - 2.2) / 0.4))
        if kk > 0:
            c.save()
            c.translate(1420, 480)
            c.scale(kk, kk)
            c.drawCircle(0, 0, 150, P(OR, 0.35, blur=30))
            c.drawCircle(0, 0, 120, P(OR))
            text(c, 'OVERTAKE', 0, 0, 46, 'anton', BG1)
            text(c, 'MODE', 0, 52, 46, 'anton', BG1)
            c.restore()

    def Cc(c, t, st):  # start the last lap 0.9 behind: it arms
        bp_open(c, 960, 520, 1.0)
        bp_close(c)
        rrect(c, 360, 240, 1560, 420, 24, P(BG1, 0.95))
        rrect(c, 360, 240, 1560, 420, 24, P(LB, stroke=4))
        text(c, 'GAP TO CAR AHEAD', 520, 310, 40, 'black', LB, align='left')
        g = lerp(1.2, 0.9, eout(clamp(st / 1.4)))
        text(c, '%.1f s' % g, 1400, 370, 110, 'anton', OR if g < 1.0 else WH, align='right')
        arm = st > 1.6
        steering_wheel(c, 960, 690, 0.95, 0.9, t, mph=188, lap='58', ot=1.0 if arm else 0.0)
        if arm:
            tag(c, 'ARMED', 560, 780, 60, eout((st - 1.6) / 0.25))

    def D(c, t, st):   # half a megajoule extra, about 1.5 s more push
        bp_open(c, 960, 520, zp(st, 0.03))
        battery_pack(c, 760, 500, 640, 220, 1.0, cells=True)
        k = eout(clamp((st - 0.4) / 0.7))
        bx = 760 + 320 + 20 + 80 * (1 - k)
        rrect(c, bx, 400, bx + 120, 600, 12, P(OR, 0.9 * k))
        text(c, '+0.5', bx + 60, 520, 52, 'anton', BG1, k)
        lab(c, 'MJ', bx + 60, 660, 44, OR, k, align='center')
        bp_close(c)
        stopwatch(c, 1620, 480, 150, min(1.4, max(0, st - 1.8) * 1.2), full=12.0, colr=OR)
        counter(c, '+1.5 s', 1620, 800, 80, OR, clamp((st - 2.0) / 0.3), label='OF FULL ELECTRIC PUSH', lsize=30)

    def E(c, t, st):   # the battery bar you saved is full
        bp_open(c, 960, 520, 1.0)
        bp_close(c)
        z = 1.0 + 0.15 * eio(clamp(st / 2.5))
        c.save()
        cam(c, 960, 520, z)
        steering_wheel(c, 960, 520, 1.55, lerp(0.85, 1.0, clamp(st / 0.8)), t, mph=196, lap='58', ot=1.0)
        c.restore()
        tag(c, 'FULL', 960, 180, 70, eout((st - 0.6) / 0.3), color=GREEN)

    def F(c, t, st):   # push holds to about 210 mph instead of fading
        bp_open(c, 960, 540, 1.0)
        x0, y0, x1, y1 = 220, 330, 1150, 800
        axes(c, x0, y0, x1, y1, 'SPEED', 'ELECTRIC kW', size=30)
        sx = lambda kmh: lerp(x0, x1 - 40, kmh / 380.0)
        sy = lambda kw: lerp(y1, y0 + 60, kw / 350.0)
        norm = [(sx(v), sy(350 if v <= 290 else max(0, 350 * (355 - v) / 65.0))) for v in range(0, 381, 5)]
        pd = P(LB, 0.6, stroke=5)
        pd.setPathEffect(skia.DashPathEffect.Make([14, 10], 0))
        c.drawPath(poly(norm, False), pd)
        ot = [(sx(v), sy(350 if v <= 337 else max(0, 350 * (355 - v) / 18.0))) for v in range(0, 381, 5)]
        trace(c, ot, clamp((st - 0.4) / 2.6), OR, 1.0, 9)
        k = clamp((st - 2.4) / 0.4)
        pd2 = P(WH, 0.8 * k, stroke=3)
        pd2.setPathEffect(skia.DashPathEffect.Make([12, 10], 0))
        c.drawLine(sx(337), y0 + 30, sx(337), y1, pd2)
        lab(c, '210 MPH', sx(337), y0 + 18, 34, WH, k, align='center')
        lab(c, 'NORMAL', sx(300) - 16, sy(110), 32, LB, clamp(st / 0.4), align='right')
        lab(c, 'OVERTAKE MODE', sx(150), sy(350) + 60, 36, OR, clamp((st - 0.6) / 0.4), align='center')
        bp_close(c)
        car_top(c, 1520, 620, 420, 0, hi=0.8)

    def G(c, t, st):   # Sam: everything. use it all.
        bp_open(c, 960, 440, zp(st, 0.03))
        lanes(c, t, 1600, 200, 560)
        car_top(c, 1300, 380, 380, 0)
        car_top(c, 760, 380, 380, 0, hi=0.7)
        bp_close(c)
        sam(c, t, 'Everything. Use it all.', eout(st / 0.3), y=760)

    def H(c, t, st):   # last straight, hit boost, engine and motor together
        sx_, sy_ = shake(t, 3, 9)
        bp_open(c, 960, 600, zp(st, 0.05), sx_, sy_)
        road(c, 880, t, 1800)
        F = car_side(c, 160, 880, 1600, t, spin=t * 20, inner=1.0, hi={'engine': 1.0, 'mguk': 1.0, 'turbo': 0.8},
                     batt=lerp(1.0, 0.3, clamp(st / 4)), exhaust=1.0, intake=1.0)
        flow(c, [F(32.5, 4.4), F(21, 5.0), F(14, 6.0), F(REAR_W, WR)], t, OR, speed=220, gap=40, size=12, width=5)
        bp_close(c)
        mph = int(lerp(185, 208, eout(clamp(st / 3.6))))
        counter(c, '%d MPH' % mph, 1450, 260, 120, WH, clamp(st / 0.3))
        kk = back(clamp((st - 0.6) / 0.3))
        if kk > 0:
            c.save()
            c.translate(560, 260)
            c.scale(kk, kk)
            c.drawCircle(0, 0, 110, P(OR, 0.35, blur=24))
            c.drawCircle(0, 0, 90, P(OR))
            text(c, 'BOOST', 0, 18, 50, 'anton', BG1)
            c.restore()

    def I(c, t, st):   # gaining, gaining, past before the final corner
        bp_open(c, 960, 540, zp(st, 0.04))
        lanes(c, t, 1700, 330, 750)
        p = eio(clamp((st - 0.2) / 3.0))
        car_top(c, lerp(1300, 760, p), 470, 380, 0)
        car_top(c, lerp(560, 1320, p), 610, 380, 0, hi=0.8)
        bp_close(c)
        if p > 0.75:
            tag(c, 'P1', 1320, 860 - 30, 80, eout((p - 0.75) / 0.1), color=OR)

    def J(c, t, st):   # you won it by slowing down when it hurt
        bp_open(c, 960, 540, zp(st, 0.04))
        checkered(c, 60, 120, 1860, 880, 24, t, a=0.18)
        bp_close(c)
        text(c, 'WON BY', 960, 420, 110, 'anton', WH, eout(st / 0.3), shadow=0.4)
        text(c, 'SLOWING DOWN', 960, 580, 150, 'anton', OR, eout((st - 0.3) / 0.3), shadow=0.4)

    def K(c, t, st):   # tiny engine, fast turbo, eleven seconds of battery
        bp_open(c, 960, 700, zp(st, 0.03))
        hi = {'engine': ss(0.3, 0.8, st), 'turbo': ss(1.4, 1.9, st), 'batt': ss(2.6, 3.1, st), 'mguk': ss(4.2, 4.7, st)}
        F = car_side(c, 140, 900, 1640, t, spin=t * 3, inner=1.0, hi=hi, batt=0.8)
        bp_close(c)
        z = zp(st, 0.03)
        e_ = cpt(F(30, 12.0), 960, 700, z)
        u_ = cpt(F(TURBO[0], TURBO[1] + TURBO[2]), 960, 700, z)
        b_ = cpt(F(43.7, 3.7), 960, 700, z)
        callout(c, e_[0], e_[1], 700, 380, 'TINY ENGINE', clamp((st - 0.3) / 0.8), color=OR, size=46)
        callout(c, u_[0], u_[1], 330, 420, 'FAST TURBO', clamp((st - 1.4) / 0.8), color=OR, size=46)
        callout(c, b_[0], b_[1], 1160, 470, '11 SECONDS OF BATTERY', clamp((st - 2.6) / 0.8), color=GREEN, size=46)
        tag(c, "THAT'S HOW AN F1 ENGINE WORKS", 960, 200, 60, eout((st - 4.2) / 0.4))

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cc), (C.cut(3), D), (C.cut(4), E), (C.cut(5), F), (C.cut(6), G),
             (C.cut(7), H), (C.cut(8), I), (C.cut(9), J), (C.cut(10), K)]
    return lambda c, t: run_shots(c, t, shots)


# ======================================================================= CLOSE
TAGS = ['THE ENGINE', 'THE TURBO', 'THE BRAKES', 'THE BATTERY', 'THE MOTOR', 'THE FUEL', 'LOW BATTERY', 'OVERTAKE']


def scene_close(C):
    def A(c, t, st):
        bp_open(c, 960, 540, zp(st, 0.02))
        bp_close(c)
        text(c, 'WOULD YOU LIFT OFF ON PURPOSE?', 960, 150, 66, 'anton', OR, eout(st / 0.4), shadow=0.4)
        text(c, 'WHAT SHOULD WE TAKE APART NEXT?', 960, 250, 70, 'anton', WH, eout((st - C.ld[0] * 0.5) / 0.4), shadow=0.4)
        hi_i = int(st * 3) % 8
        for i, nm in enumerate(TAGS):
            r_, c_ = (0, i) if i < 4 else (1, i - 4)
            x = 380 + c_ * 385
            y = 400 + r_ * 150
            k = pop(st, 0.2 + i * 0.07, 0.35)
            if k <= 0:
                continue
            c.save()
            c.translate(x, y)
            c.scale(k, k)
            on = i == hi_i
            rrect(c, -170, -55, 170, 55, 16, P(OR if on else HULLF, 1))
            rrect(c, -170, -55, 170, 55, 16, P(OR if on else LB, 1, stroke=3))
            size = 40
            while tw(nm, size, 'anton') > 310:
                size -= 2
            text(c, nm, 0, 14, size, 'anton', BG1 if on else WH)
            c.restore()
        if t > C.L(1):
            k = back((t - C.L(1)) / 0.35)
            c.save()
            c.translate(960, 790)
            c.scale(k, k)
            rrect(c, -300, -60, 300, 50, 30, P(WH))
            c.drawPath(poly([(-180, 40), (-220, 90), (-130, 45)]), P(WH))
            text(c, 'COMMENT BELOW', 0, 14, 52, 'black', BG1)
            c.restore()

    def B(c, t, st):   # next time: stealth aircraft
        bp_open(c, 960, 540, zp(st, 0.02))
        k = eout(clamp(st / 0.6))
        jet_top(c, 1380, 600, 9.0 * k + 0.01, -20, LB, clamp(st / 0.5), w=4)
        for j in range(4):
            f = ((st * 0.6 + j / 4.0) % 1.0)
            r = 80 + f * 520
            p = skia.Path()
            p.addArc(skia.Rect(1380 - r, 600 - r, 1380 + r, 600 + r), 200, 70)
            c.drawPath(p, P(BLUE, (1 - f) * 0.6 * k, stroke=5))
        bp_close(c)
        text(c, 'NEXT TIME', 560, 215, 56, 'black', OR, eout(st / 0.4))
        text(c, 'HOW', 560, 310, 70, 'anton', WH, eout(st / 0.4))
        text(c, 'STEALTH', 560, 470, 150, 'anton', WH, eout((st - 0.1) / 0.4), shadow=0.5)
        text(c, 'AIRCRAFT', 560, 625, 150, 'anton', WH, eout((st - 0.2) / 0.4), shadow=0.5)
        text(c, 'HIDE FROM RADAR', 560, 720, 70, 'anton', WH, eout((st - 0.3) / 0.4))
        kk = back((st - 0.8) / 0.4)
        if kk > 0:
            c.save()
            c.translate(1380, 230)
            c.scale(kk, kk)
            rrect(c, -190, -50, 190, 50, 14, P('#e0463d'))
            text(c, 'SUBSCRIBE', 0, 18, 52, 'black', WH)
            c.restore()
        fill(c, '#000000', ss(C.dur - 0.9, C.dur, t))

    shots = [(0, A), (C.cut(2), B)]
    return lambda c, t: run_shots(c, t, shots)


BUILDERS = dict(open=scene_open, c1=scene_c1, c2=scene_c2, c3=scene_c3, c4=scene_c4, c5=scene_c5, c6=scene_c6, c7=scene_c7,
                c8=scene_c8, close=scene_close)


# ======================================================================= THUMBNAIL FRAMES
# IO_THUMB=1 python3 engine/thumb.py episodes/ep03-f1-engine  (thumb.py uses the centre 960x1080 of each frame)
def _thumb_car(c, xray=False):
    x, y, L = 960, 470, 820
    k = L / 100.0
    car_top(c, x, y, L, -90, w=7, hi=0.0)
    if not xray:
        return
    c.save()
    c.translate(x, y)
    c.rotate(-90)
    c.translate(-50 * k, 0)
    R = lambda u0, v0, u1, v1: skia.Rect(u0 * k, -v1 * k, u1 * k, -v0 * k)
    eng = skia.Path()
    eng.addRoundRect(R(18, -5.5, 40, 5.5), 1.2 * k, 1.2 * k)
    glow(c, eng, 1.0, 0.45, 6)
    for i in range(3):
        for sg in (-1, 1):
            c.drawRect(R(20 + i * 6.5, sg * 1.0 - 2.0 + (2.5 if sg > 0 else -0.5), 25 + i * 6.5, sg * 1.0 + 2.0 + (2.5 if sg > 0 else -0.5)), P(HOT, 0.9, stroke=5))
    c.drawCircle(15.5 * k, 0, 2.6 * k, P(OR, 0.9))
    c.drawCircle(15.5 * k, 0, 2.6 * k, P(WH, 1, stroke=5))
    mg = skia.Path()
    mg.addRoundRect(R(32, 5.5, 39, 9.5), 1 * k, 1 * k)
    glow(c, mg, 1.0, 0.5, 6, BLUE)
    bt = skia.Path()
    bt.addRoundRect(R(40.5, -4.5, 47.5, 4.5), 1 * k, 1 * k)
    c.drawPath(bt, P(BG1, 1))
    c.drawRect(R(40.5, -4.5, 41.8, 4.5), P(RED, 1))
    c.drawPath(bt, P(RED, 1, stroke=7))
    c.drawPath(bt, P(RED, 0.5, blur=18))
    c.restore()


def thumb_left(c, t):
    paper(c)
    grid(c)
    darken(c, 0.30)
    _thumb_car(c, False)
    vignette(c, 0.45)


def thumb_right(c, t):
    paper(c)
    grid(c)
    darken(c, 0.15)
    _thumb_car(c, True)
    vignette(c, 0.45)


if os.environ.get('IO_THUMB'):
    BUILDERS = dict(BUILDERS, c1=lambda C: thumb_left, c7=lambda C: thumb_right)
