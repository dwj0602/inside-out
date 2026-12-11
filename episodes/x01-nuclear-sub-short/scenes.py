"""Extra Short x01 - How a Nuclear Submarine Works (USS Arkansas, SSN 800, finished first sea trials Dec 2026).

Public information only: Navy fact file, DOE/Navy propulsion report, HII release, University of Illinois.
Line map for c1:
 0 newest sub went to sea              1 longer than a football field, one reactor
 2 splitting uranium makes heat        3 pressurized water can't boil       4 second loop -> steam
 5 turbines turn the shaft + power     6 how often refuel? guess            7 never, 33 years
 8 dive: flood tanks                   9 surface: blow with air            10 no periscope, camera masts
11 132 people live inside. would you?
"""
import math
import random

from engine import *
from scenekit import *
from bp import *

WATER = '#3d8fe0'


def zp(st, a=0.03, d=6.0):
    return 1.0 + a * eio(min(st, d) / d)


def hull_path(cx, cy, k):
    p = skia.Path()
    p.moveTo(cx - 180 * k, cy)
    p.cubicTo(cx - 180 * k, cy - 22 * k, cx - 140 * k, cy - 20 * k, cx - 100 * k, cy - 20 * k)
    p.lineTo(cx + 120 * k, cy - 20 * k)
    p.cubicTo(cx + 175 * k, cy - 20 * k, cx + 185 * k, cy - 5 * k, cx + 185 * k, cy)
    p.cubicTo(cx + 185 * k, cy + 5 * k, cx + 175 * k, cy + 20 * k, cx + 120 * k, cy + 20 * k)
    p.lineTo(cx - 100 * k, cy + 20 * k)
    p.cubicTo(cx - 140 * k, cy + 20 * k, cx - 180 * k, cy + 22 * k, cx - 180 * k, cy)
    return p


def sub_side(c, cx, cy, L, a=1.0, reactor=0.0, mast=0.0, tanks=None):
    """side view, bow to the right. L = drawn length in px. tanks = water fill 0..1 of the ballast tanks."""
    k = L / 365.0
    art(c, hull_path(cx, cy, k), a, 4)
    sail = poly([(cx + 40 * k, cy - 20 * k), (cx + 50 * k, cy - 52 * k), (cx + 95 * k, cy - 52 * k), (cx + 100 * k, cy - 20 * k)])
    if mast > 0:
        mx = cx + 72 * k
        top = cy - 52 * k - 30 * k * eout(clamp(mast))
        c.drawRect(skia.Rect(mx - 3 * k, top, mx + 3 * k, cy - 52 * k), P(OR, a))
        rrect(c, mx - 9 * k, top - 10 * k, mx + 9 * k, top + 2 * k, 3 * k, P(OR, a))
        c.drawCircle(mx + 4 * k, top - 4 * k, 3 * k, P(BG1, a))
    art(c, sail, a, 4)
    # stern planes + rudder
    c.drawLine(cx - 180 * k, cy - 30 * k, cx - 180 * k, cy + 30 * k, P(LB, a, stroke=4))
    c.drawLine(cx - 168 * k, cy, cx - 196 * k, cy, P(LB, a, stroke=4))
    if tanks is not None:
        for (x0, x1) in ((cx + 128 * k, cx + 172 * k), (cx - 165 * k, cx - 125 * k)):
            rrect(c, x0, cy - 16 * k, x1, cy + 16 * k, 4 * k, P(LB2, a, stroke=2.5))
            lvl = cy + 16 * k - 32 * k * clamp(tanks)
            if tanks > 0.01:
                c.save()
                c.clipRect(skia.Rect(x0, lvl, x1, cy + 16 * k))
                rrect(c, x0, cy - 16 * k, x1, cy + 16 * k, 4 * k, P(WATER, 0.85 * a))
                c.restore()
    if reactor > 0:
        r = poly([(cx - 40 * k, cy - 13 * k), (cx - 5 * k, cy - 13 * k), (cx - 5 * k, cy + 13 * k), (cx - 40 * k, cy + 13 * k)])
        glow(c, r, a * reactor)


def sea_band(c, y, st, a=1.0):
    p = skia.Path()
    p.moveTo(-50, y)
    for x in range(-50, W + 60, 40):
        p.lineTo(x, y + 6 * math.sin(x * 0.02 + st * 2.0))
    p.lineTo(W + 60, H + 50)
    p.lineTo(-50, H + 50)
    p.close()
    c.drawPath(p, P(SEA, 0.55 * a))
    c.drawPath(p, P(LB2, 0.7 * a, stroke=2.5))


def tag(c, s, x, y, size=40, a=1.0, color=OR):
    if a <= 0:
        return
    w = tw(s, size, 'black')
    rrect(c, x - w / 2 - 18, y - size * 0.95, x + w / 2 + 18, y + size * 0.35, 10, P(BG1, 0.88 * a))
    rrect(c, x - w / 2 - 18, y - size * 0.95, x + w / 2 + 18, y + size * 0.35, 10, P(color, a, stroke=3))
    text(c, s, x, y, size, 'black', color, a)


# ======================= OPEN =======================
def scene_open(C):
    def A(c, t, st):
        bp_open(c, 960, 540, zp(st, 0.03))
        sub_side(c, 960, 700, 1100 * eout(clamp(st / 0.8)) + 1, clamp(st / 0.4), reactor=ss(1.0, 2.0, st))
        bp_close(c)
        text(c, 'HOW A NUCLEAR', 960, 250, 100, 'anton', WH, eout(st / 0.4), shadow=0.4)
        text(c, 'SUBMARINE WORKS', 960, 420, 150, 'anton', OR, eout((st - 0.2) / 0.4), shadow=0.4)
    return lambda c, t: run_shots(c, t, [(0, A)])


# ======================= SEA TRIALS =======================
def scene_c1(C):
    def A(c, t, st):   # line 0: newest sub goes to sea
        bp_open(c, 960, 540, zp(st, 0.04))
        sea_band(c, 600, st)
        x = lerp(700, 1050, eio(clamp(st / 6.0)))
        bob = 4 * math.sin(st * 1.6)
        sub_side(c, x, 610 + bob, 1050)
        for i in range(6):
            wx = x + 530 - i * 30
            c.drawLine(wx, 600 + i * 4, wx - 120 - i * 40, 600 + i * 4, P(WH, 0.35 - i * 0.05, stroke=3))
        callout(c, x + 70 * 1050 / 365, 610 - 52 * 1050 / 365 + bob, x + 380, 250, 'SSN 800', clamp((st - 1.4) / 1.2),
                size=40, sub='NEWEST ATTACK SUB', sub_col=OR)
        bp_close(c)
        tag(c, 'FIRST TIME AT SEA', 700, 230, 52, eout((st - 2.6) / 0.4))

    def B(c, t, st):   # line 1: longer than a football field, one reactor
        bp_open(c, 960, 520, zp(st, 0.03))
        k = 1300 / 365.0
        cx, cy = 860, 470
        sub_side(c, cx, cy, 1300, reactor=ss(2.6, 3.2, st))
        L0, L1 = cx - 180 * k, cx + 185 * k
        dim_h(c, L0, L1, cy + 20 * k + 50, '377 FT', clamp((st - 0.3) / 0.8), size=46, below=True)
        # football field, end zones included (360 ft), drawn to the same scale
        fw = 360 * k
        fx0 = L0
        a = eout(clamp((st - 1.0) / 0.5))
        rrect(c, fx0, 700, fx0 + fw, 840, 6, P('#1f6f43', 0.55 * a))
        rrect(c, fx0, 700, fx0 + fw, 840, 6, P(WH, 0.9 * a, stroke=3))
        for i in range(1, 12):
            xx = fx0 + fw * i / 12
            c.drawLine(xx, 700, xx, 840, P(WH, 0.5 * a, stroke=2))
        text(c, 'FOOTBALL FIELD, END ZONES INCLUDED: 360 FT', fx0 + fw / 2, 785, 40, 'black', WH, a)
        callout(c, cx - 22 * k, cy, cx - 260, cy - 190, 'ONE NUCLEAR REACTOR', clamp((st - 2.8) / 1.0), color=OR, size=40)
        bp_close(c)

    # reactor plant schematic coordinates (screen space at zoom 1)
    RX, RY = 380, 520          # reactor vessel centre
    SGX, SGY = 820, 470        # steam generator
    TX, TY = 1300, 470         # turbine
    PX = 1740                  # shaft end / propulsor

    def plant(c, t, st, stage):
        # stage: 0 heat, 1 primary loop, 2 steam, 3 turbines
        # reactor vessel
        rv = skia.Path()
        rv.addRRect(skia.RRect.MakeRectXY(skia.Rect(RX - 110, RY - 200, RX + 110, RY + 200), 90, 90))
        art(c, rv, 1, 5)
        core = skia.Path()
        core.addRect(skia.Rect(RX - 60, RY - 60, RX + 90 - 30, RY + 120))
        glow(c, core, 0.7 + 0.3 * math.sin(st * 5), fill_a=0.45)
        for i in range(5):
            xx = RX - 50 + i * 25
            c.drawLine(xx, RY - 50, xx, RY + 110, P(WH, 0.5, stroke=3))
        lab(c, 'REACTOR', RX, RY - 225, 40, WH, 1, align='center')
        lab(c, 'URANIUM CORE', RX, RY + 250, 34, OR, 1, align='center')
        if stage == 0:
            for i in range(10):
                ph = (st * 0.8 + i * 0.1) % 1.0
                ang = i * 0.63
                r = 80 + 140 * ph
                c.drawCircle(RX + r * math.cos(ang), RY + 30 + r * math.sin(ang), 6, P(OR, 1 - ph))
        if stage >= 1:
            u1 = clamp(st / 1.2) if stage == 1 else 1.0
            loop = [(RX + 110, RY - 120), (SGX - 90, RY - 120), (SGX - 90, RY + 140), (RX + 110, RY + 140)]
            flow(c, loop + [loop[0]], t, color=OR, u=u1, speed=160)
            # steam generator
            sg = skia.Path()
            sg.addRRect(skia.RRect.MakeRectXY(skia.Rect(SGX - 90, SGY - 220, SGX + 90, SGY + 230), 60, 60))
            art(c, sg, clamp(u1 * 2), 5)
            lab(c, 'STEAM', SGX, SGY - 280, 36, WH, clamp(u1 * 2), align='center')
            lab(c, 'GENERATOR', SGX, SGY - 240, 36, WH, clamp(u1 * 2), align='center')
        if stage >= 2:
            u2 = clamp(st / 1.0) if stage == 2 else 1.0
            for i in range(7):
                yy = SGY - 150 + i * 50
                c.drawLine(SGX - 60, yy, SGX + 60, yy + 18, P(OR, 0.6, stroke=3))
            steam = [(SGX + 90, SGY - 160), (TX - 140, SGY - 160), (TX - 140, TY - 40)]
            flow(c, steam, t, color=WH, u=u2, speed=220, gap=60, base_a=0.5)
            ret = [(TX - 60, TY + 140), (TX - 60, SGY + 200), (SGX + 90, SGY + 200)]
            flow(c, ret, t, color=WATER, u=u2, speed=120, base_a=0.5)
            for i in range(8):
                ph = (st * 0.9 + i * 0.125) % 1.0
                c.drawCircle(lerp(SGX + 100, TX - 150, ph), SGY - 160 + 10 * math.sin(ph * 12 + i), 9, P(WH, 0.5 * (1 - ph)))
        if stage == 2:
            tb = poly([(TX - 140, TY - 90), (TX + 120, TY - 150), (TX + 120, TY + 150), (TX - 140, TY + 90)])
            art(c, tb, 0.4, 4)
        if stage >= 3:
            # turbine
            tb = poly([(TX - 140, TY - 90), (TX + 120, TY - 150), (TX + 120, TY + 150), (TX - 140, TY + 90)])
            art(c, tb, 1, 5)
            for i in range(7):
                ang = st * 9 + i * 2 * math.pi / 7
                xx = TX - 120 + i * 36
                hh = 70 + i * 9
                c.drawLine(xx, TY - hh * math.cos(ang) * 0.9, xx, TY + hh * math.cos(ang) * 0.9, P(LB, 0.9, stroke=6))
            lab(c, 'TURBINES', TX - 10, TY - 190, 40, WH, 1, align='center')
            # shaft to propulsor
            c.drawLine(TX + 120, TY, PX, TY, P(LB, 1, stroke=10))
            for i in range(6):
                xx = TX + 140 + ((st * 220 + i * 60) % 360)
                c.drawLine(xx, TY - 12, xx - 16, TY + 12, P(OR, 0.9, stroke=4))
            lab(c, 'SHAFT', TX + 300, TY - 34, 36, OR, 1, align='center')
            # generator + electricity
            gy = TY + 260
            rrect(c, TX - 40, gy - 50, TX + 160, gy + 50, 14, P(HULLF))
            rrect(c, TX - 40, gy - 50, TX + 160, gy + 50, 14, P(LB, stroke=4))
            c.drawLine(TX + 30, TY + 150, TX + 30, gy - 50, P(LB, 1, stroke=6))
            lab(c, 'GENERATOR', TX + 60, gy + 14, 34, WH, 1, align='center')
            bolt(c, TX + 160, gy, TX + 420, gy, t, seed=3)
            lab(c, 'ELECTRICITY', TX + 420, gy + 70, 36, OR, 1, align='center')

    def Cp(c, t, st):  # lines 2-5: reactor plant
        if t < C.L(3) - 0.12:
            stage, s0, f = 0, C.cut(2), (RX + 120, RY)
        elif t < C.L(4) - 0.12:
            stage, s0, f = 1, C.L(3) - 0.12, (620, RY)
        elif t < C.L(5) - 0.12:
            stage, s0, f = 2, C.L(4) - 0.12, (960, 500)
        else:
            stage, s0, f = 3, C.L(5) - 0.12, (1080, 520)
        ss_ = t - s0
        z = [1.45, 1.2, 1.0, 0.95][stage]
        bp_open(c, f[0], f[1], z * zp(ss_, 0.03, 4.0), ox=960 - f[0], oy=540 - f[1])
        plant(c, t, ss_, stage)
        bp_close(c)
        if stage == 0:
            tag(c, 'SPLITTING ATOMS = HEAT', 1420, 420, 48, eout(clamp((ss_ - 0.6) / 0.4)))
        elif stage == 1:
            tag(c, 'PRESSURIZED: NO BOILING', 1600, 520, 40, eout(clamp((ss_ - 1.2) / 0.4)))
        elif stage == 2:
            tag(c, 'SECOND LOOP BOILS INTO STEAM', 1300, 820, 42, eout(clamp((ss_ - 0.9) / 0.4)), color=WH)

    def D(c, t, st):   # lines 6-7: guess, never, 33 years
        bp_open(c, 960, 540, zp(st, 0.03))
        bp_close(c)
        if t < C.L(7) - 0.12:
            text(c, 'HOW OFTEN DOES IT REFUEL?', 960, 260, 90, 'anton', WH, eout(st / 0.4), shadow=0.4)
            k = back(clamp((st - 0.4) / 0.4))
            if k > 0:
                c.save()
                c.translate(960, 600)
                c.scale(k, k)
                text(c, '?', 0, 110, 320, 'anton', OR, 1, shadow=0.4)
                c.restore()
        else:
            s = t - C.L(7)
            k = back(clamp(s / 0.35))
            c.save()
            c.translate(960, 330)
            c.scale(k, k)
            text(c, 'NEVER', 0, 60, 230, 'anton', OR, 1, shadow=0.4)
            c.restore()
            n = lerp(0, 33, eio(clamp((s - 1.0) / 1.6)))
            a = eout(clamp((s - 0.9) / 0.3))
            text(c, 'REACTOR DESIGNED TO LAST', 960, 560, 52, 'black', WH, a)
            counter(c, '%d YEARS' % int(n), 960, 760, 170, OR, a)
            # fuel bar that never empties
            rrect(c, 560, 800, 1360, 830, 15, P(HULLF, a))
            rrect(c, 560, 800, 1360, 830, 15, P(LB, a, stroke=3))
            rrect(c, 564, 804, lerp(564, 1356, 0.999), 826, 11, P(OR, 0.9 * a))

    def E(c, t, st):   # lines 8-9: dive (flood tanks), surface (blow air)
        bp_open(c, 960, 540, zp(st, 0.02))
        sea_band(c, 250, st)
        if t < C.L(9) - 0.12:
            s = t - C.cut(8)
            fill_ = clamp((s - 0.6) / 2.2)
            y = 330 + 300 * eio(clamp((s - 1.8) / 2.6))
            sub_side(c, 960, y, 1300, tanks=fill_)
            k = 1300 / 365.0
            for (x0, x1) in ((960 + 128 * k, 960 + 172 * k), (960 - 165 * k, 960 - 125 * k)):
                for i in range(3):
                    ph = (s * 1.5 + i * 0.33) % 1.0
                    if fill_ < 1:
                        c.drawLine((x0 + x1) / 2, y + 40 + 50 * (1 - ph), (x0 + x1) / 2, y + 30 + 50 * (1 - ph) - 20, P(WATER, 0.9 * (1 - ph), stroke=5))
            callout(c, 960 + 150 * k, y, 1350, y + 160, 'BALLAST TANK', clamp((s - 0.4) / 1.0), color=WH, size=40)
            tag(c, 'TANKS FLOOD: HEAVIER THAN THE SEA', 680, 200, 40, eout(clamp((s - 0.9) / 0.4)), color=WH)
            lab(c, 'DIVE', 300, 820, 90, OR, eout(clamp(s / 0.4)), align='center', f='anton')
        else:
            s = t - C.L(9)
            fill_ = 1 - clamp((s - 0.3) / 1.6)
            y = 630 - 300 * eio(clamp((s - 0.8) / 2.4))
            sub_side(c, 960, y, 1300, tanks=fill_)
            k = 1300 / 365.0
            for (x0, x1) in ((960 + 128 * k, 960 + 172 * k), (960 - 165 * k, 960 - 125 * k)):
                for i in range(6):
                    rnd = random.Random(i + int(x0))
                    ph = (s * 1.2 + i / 6) % 1.0
                    if fill_ > 0.02:
                        c.drawCircle((x0 + x1) / 2 + rnd.uniform(-30, 30), y + 60 + 120 * ph, 7 + 4 * ph, P(WH, 0.7 * (1 - ph), stroke=2.5))
            callout(c, 960 + 150 * k, y, 1350, y + 160, 'BALLAST TANK', 1.0, color=WH, size=40)
            tag(c, 'COMPRESSED AIR BLOWS THE WATER OUT', 680, 200, 40, eout(clamp((s - 0.3) / 0.4)), color=WH)
            lab(c, 'SURFACE', 300, 820, 90, OR, eout(clamp(s / 0.4)), align='center', f='anton')
        bp_close(c)

    def F(c, t, st):   # line 10: no periscope, camera masts
        bp_open(c, 960, 560, zp(st, 0.04, 4.0))
        sea_band(c, 420, st)
        k = 1800 / 365.0
        cx, cy = 700, 760
        sub_side(c, cx, cy, 1800, mast=clamp((st - 0.4) / 1.4))
        mx = cx + 72 * k
        top = cy - 52 * k - 30 * k * eout(clamp((st - 0.4) / 1.4))
        callout(c, mx + 4 * k, top - 4 * k, 1300, 220, 'PHOTONICS MAST', clamp((st - 1.6) / 1.0), color=OR, size=44,
                sub='VISIBLE + INFRARED CAMERAS', sub_col=WH)
        bp_close(c)
        a0 = eout(st / 0.3)
        text(c, 'PERISCOPE', 470, 260, 96, 'anton', WH, a0, shadow=0.4)
        c.drawLine(260, 228, 680, 228, P(OR, eout(clamp((st - 0.3) / 0.3)), stroke=10))
        text(c, 'CAMERAS INSTEAD', 470, 340, 52, 'black', OR, eout(clamp((st - 0.6) / 0.3)))

    def G(c, t, st):   # line 11: 132 people live inside. would you?
        bp_open(c, 960, 520, zp(st, 0.03))
        k = 1600 / 365.0
        cx, cy = 960, 470
        sub_side(c, cx, cy, 1600, reactor=0.6)
        n = int(lerp(0, 132, eio(clamp((st - 0.2) / 2.0))))
        for i in range(n):
            col_, row = i % 44, i // 44
            if col_ < 14:
                x = cx - 110 * k + col_ * (62 * k / 14)
            else:
                x = cx + 4 * k + (col_ - 14) * (140 * k / 30)
            y = cy - 10 * k + row * 9 * k
            c.drawCircle(x, y - 6, 4, P(WH, 0.9))
            rrect(c, x - 4, y - 1, x + 4, y + 9, 3, P(WH, 0.9))
        bp_close(c)
        counter(c, '%d' % n, 960, 780, 150, OR, 1, label='PEOPLE LIVE INSIDE', lsize=40)
        if st > 2.4:
            text(c, 'WOULD YOU?', 960, 220, 120, 'anton', WH, eout((st - 2.4) / 0.3), shadow=0.4)

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cp), (C.cut(6), D), (C.cut(8), E), (C.cut(10), F), (C.cut(11), G)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= CLOSE =======================
def scene_close(C):
    def A(c, t, st):
        bp_open(c, 960, 540, zp(st, 0.02))
        sub_side(c, 1320, 600, 820, reactor=0.8)
        bp_close(c)
        text(c, 'WOULD YOU LIVE ON ONE?', 960, 220, 96, 'anton', WH, eout(st / 0.4), shadow=0.4)
        text(c, 'FULL VIDEO SOON', 560, 470, 90, 'anton', OR, eout((st - 0.2) / 0.4), shadow=0.4)
        k = back(clamp((st - 0.6) / 0.4))
        if k > 0:
            c.save()
            c.translate(560, 620)
            c.scale(k, k)
            rrect(c, -190, -50, 190, 50, 14, P('#e0463d'))
            text(c, 'SUBSCRIBE', 0, 18, 52, 'black', WH)
            c.restore()
        fill(c, '#000000', ss(C.dur - 0.6, C.dur, t))
    return lambda c, t: run_shots(c, t, [(0, A)])


BUILDERS = dict(open=scene_open, c1=scene_c1, close=scene_close)
