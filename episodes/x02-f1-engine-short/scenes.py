"""Extra Short x02 - How a 2026 F1 engine works (built to be half electric). The 2026 champion got his trophy at the
FIA gala in Shanghai on Dec 12, 2026, closing the first season of the new power-unit rules.

Public information only: formula1.com (1.6 L turbo V6, MGU-H deleted, MGU-K 350 kW up from 120 kW, ~50% electric
vs ~20% before), The Race (theoretical 50/50 split), Honda (50:50 output ratio), Motor Sport (energy management
became a defining part of racing). 350 kW = about 470 hp. No people or team liveries are drawn.
Line map for c1:
 0 youngest-ever champion, trophy, 20   1 built to be half electric (fact card)   2 1.6 L V6, turbocharged
 3 turn one, brakes hard                4 motor flips into a generator             5 speed -> electricity -> battery
 6 straight: motor again, guess         7 350 kW                                   8 almost triple, ~470 hp
 9 drain it early -> slow straight     10 managing the battery decides races
"""
import math
import random

from engine import *
from scenekit import *
from bp import *

GREEN = '#39d27a'
BLUE = '#5fb4ff'


def zp(st, a=0.03, d=6.0):
    return 1.0 + a * eio(min(st, d) / d)


def tag(c, s, x, y, size=40, a=1.0, color=OR):
    if a <= 0:
        return
    w = tw(s, size, 'black')
    rrect(c, x - w / 2 - 18, y - size * 0.95, x + w / 2 + 18, y + size * 0.35, 10, P(BG1, 0.88 * a))
    rrect(c, x - w / 2 - 18, y - size * 0.95, x + w / 2 + 18, y + size * 0.35, 10, P(color, a, stroke=3))
    text(c, s, x, y, size, 'black', color, a)


# car side view, facing right; units: length 100, ground at y=0, up is +y
BODY = [(3, 5), (3, 9), (14, 10), (22, 12.5), (36, 14), (40, 17), (44, 17), (46, 13), (52, 11), (60, 9.5), (72, 7.5),
        (86, 5.2), (96, 3.8), (98, 2.6), (88, 2.2), (70, 2.6), (40, 2.4), (14, 3.2)]
WING_R = [(-2, 12), (8, 12), (8, 20), (-2, 20)]
WING_F = [(88, 0.8), (101, 0.8), (101, 2.4), (88, 2.4)]
HALO = [(47, 11.5), (50, 15.5), (58, 15.5), (61, 10)]
ENGINE = (18, 4, 40, 12)      # engine bay box (units)
MGUK = (14, 3.5, 19, 7.5)
BATT = (40, 3, 48, 6)
REAR_W, FRONT_W, WR = 12, 80, 7.2


def car(c, x, y, L, t=0.0, a=1.0, spin=0.0, engine=0.0, mguk=0.0, batt=None, brake=0.0, inner=0.0):
    F = Frame(x, y, L / 100.0)
    k = L / 100.0
    art(c, F.path(WING_R), a, 3)
    art(c, F.path(BODY), a, 4)
    art(c, F.path(WING_F), a, 3)
    c.drawPath(F.path(HALO, False), P(LB, a, stroke=5))
    for wx in (REAR_W, FRONT_W):
        cx, cy = F(wx, WR)
        c.drawCircle(cx, cy, WR * k, P('#082040', a))
        c.drawCircle(cx, cy, WR * k, P(LB, a, stroke=4))
        c.drawCircle(cx, cy, WR * k * 0.55, P(LB2, a, stroke=2.5))
        if brake > 0:
            c.drawCircle(cx, cy, WR * k * 0.42, P('#ff5a2a', 0.85 * brake * a, blur=6))
        for i in range(5):
            ang = spin + i * 1.2566
            c.drawLine(cx, cy, cx + math.cos(ang) * WR * k * 0.5, cy + math.sin(ang) * WR * k * 0.5, P(LB2, a, stroke=2))
    if inner > 0:
        art(c, F.rpath(*ENGINE), a * inner, 3, color=LB2, fill=None)
        for i in range(3):   # cylinders
            r = F.rect(20 + i * 6.5, 6, 24.5 + i * 6.5, 10.5)
            c.drawRect(r, P(LB2, a * inner, stroke=2.5))
        art(c, F.rpath(*MGUK), a * inner, 3, color=LB2, fill=None)
        art(c, F.rpath(*BATT), a * inner, 3, color=LB2, fill=None)
    if engine > 0:
        glow(c, F.rpath(*ENGINE), a * engine)
    if mguk > 0:
        glow(c, F.rpath(*MGUK), a * mguk, color=BLUE)
    if batt is not None:
        r = F.rect(*BATT)
        c.save()
        c.clipRect(skia.Rect(r.left(), r.top(), r.left() + r.width() * clamp(batt), r.bottom()))
        c.drawRect(r, P(GREEN if batt > 0.25 else '#ff5a4f', 0.9 * a))
        c.restore()
        c.drawRect(r, P(WH, a, stroke=3))
    return F


def battery_icon(c, x, y, w, h, lvl, a=1.0, label=True):
    rrect(c, x - w / 2, y - h / 2, x + w / 2, y + h / 2, 14, P(BG1, 0.9 * a))
    rrect(c, x - w / 2, y - h / 2, x + w / 2, y + h / 2, 14, P(LB, a, stroke=5))
    rrect(c, x + w / 2, y - h * 0.18, x + w / 2 + 18, y + h * 0.18, 4, P(LB, a))
    fw = (w - 24) * clamp(lvl)
    if fw > 1:
        rrect(c, x - w / 2 + 12, y - h / 2 + 12, x - w / 2 + 12 + fw, y + h / 2 - 12, 8, P(GREEN if lvl > 0.25 else '#ff5a4f', a))
    if label:
        text(c, '%d%%' % int(round(100 * clamp(lvl))), x, y + h * 0.2, h * 0.5, 'anton', WH, a)


def motor_icon(c, x, y, r, mode, t, a=1.0):
    """mode 0 = generator (blue), 1 = motor (orange)."""
    col_ = mix(BLUE, OR, mode)
    c.drawCircle(x, y, r, P(BG1, 0.9 * a))
    c.drawCircle(x, y, r, P(col_, a, stroke=6))
    for i in range(6):
        ang = t * 6 + i * 1.047
        c.drawLine(x, y, x + math.cos(ang) * r * 0.7, y + math.sin(ang) * r * 0.7, P(col_, a, stroke=5))
    c.drawCircle(x, y, r * 0.2, P(col_, a))


def road(c, y, t, speed, a=1.0):
    c.drawLine(-50, y, W + 50, y, P(LB2, 0.8 * a, stroke=3))
    off = (t * speed) % 160
    for i in range(-1, 14):
        x = i * 160 - off
        c.drawLine(x, y + 24, x + 80, y + 24, P(LB2, 0.5 * a, stroke=4))


# ======================= OPEN =======================
def scene_open(C):
    def A(c, t, st):
        bp_open(c, 960, 540, zp(st, 0.03))
        car(c, 960 - 520 * eout(clamp(st / 0.8)) + 0, 860, 1040 * eout(clamp(st / 0.8)) + 1, t, clamp(st / 0.4),
            spin=st * 8, engine=ss(1.4, 2.4, st))
        bp_close(c)
        text(c, 'HOW AN F1 ENGINE', 960, 250, 110, 'anton', WH, eout(st / 0.4), shadow=0.4)
        text(c, 'RUNS ON ELECTRICITY', 960, 420, 130, 'anton', OR, eout((st - 0.2) / 0.4), shadow=0.4)
    return lambda c, t: run_shots(c, t, [(0, A)])


# ======================= ONE LAP =======================
def scene_c1(C):
    def trophy(c, x, y, s, a=1.0):
        cup = poly([(x - 110 * s, y - 260 * s), (x + 110 * s, y - 260 * s), (x + 90 * s, y - 120 * s),
                    (x + 30 * s, y - 70 * s), (x + 30 * s, y - 20 * s), (x + 80 * s, y), (x - 80 * s, y),
                    (x - 30 * s, y - 20 * s), (x - 30 * s, y - 70 * s), (x - 90 * s, y - 120 * s)])
        glow(c, cup, a * 0.6, fill_a=0.12)
        art(c, cup, a, 4, fill=None)
        for sg in (-1, 1):
            p = skia.Path()
            p.moveTo(x + sg * 105 * s, y - 230 * s)
            p.cubicTo(x + sg * 190 * s, y - 230 * s, x + sg * 180 * s, y - 130 * s, x + sg * 85 * s, y - 140 * s)
            c.drawPath(p, P(LB, a, stroke=4))
        art(c, poly([(x - 120 * s, y), (x + 120 * s, y), (x + 120 * s, y + 50 * s), (x - 120 * s, y + 50 * s)]), a, 4)

    def A(c, t, st):   # line 0: youngest-ever champion, trophy, age 20
        bp_open(c, 700, 560, zp(st, 0.05))
        trophy(c, 620, 820, 1.7)
        callout(c, 620, 520, 980, 430, 'WORLD CHAMPION', clamp((st - 1.6) / 1.0), size=48, sub='TROPHY HANDED OVER DEC 12', sub_col=OR)
        bp_close(c)
        k = eout(clamp((st - 2.6) / 0.4))
        if k > 0:
            counter(c, '20', 1500, 760, 230, OR, k, label='YOUNGEST EVER', lsize=46)

    def B(c, t, st):   # line 1: built to be half electric (fact card)
        bp_open(c, 960, 600, zp(st, 0.03))
        road(c, 880, t, 900)
        car(c, 960 - 560, 880, 1120, t, spin=t * 14)
        bp_close(c)
        k = eout(clamp((st - 0.6) / 1.0))
        x0, x1, y = 360, 1560, 470
        rrect(c, x0, y - 50, x1, y + 50, 16, P(BG1, 0.9))
        mid = lerp(x0, (x0 + x1) / 2, k) if k < 1 else (x0 + x1) / 2
        rrect(c, x0, y - 50, mid, y + 50, 16, P(OR, 0.9))
        rrect(c, mid, y - 50, lerp(mid, x1, k), y + 50, 16, P(BLUE, 0.9))
        a2 = clamp((st - 1.4) / 0.4)
        text(c, 'FUEL', (x0 + mid) / 2, y + 22, 64, 'anton', WH, a2)
        text(c, 'ELECTRIC', (mid + x1) / 2, y + 22, 64, 'anton', WH, a2)
        tag(c, 'DESIGN TARGET: 50 / 50', 760, 340, 56, eout((st - 2.0) / 0.4))

    def Cv(c, t, st):  # line 2: 1.6 L V6, turbocharged
        z = 1.0 + 0.9 * eio(clamp(st / 1.4))
        bp_open(c, 700, 860, z)
        F = car(c, 960 - 560, 880, 1120, t, spin=t * 3, inner=1.0, engine=ss(1.2, 1.8, st))
        k = 1120 / 100.0
        # turbo: exhaust out (orange) -> turbine, fresh air in (blue)
        tx, ty = F(17, 11)
        c.drawCircle(tx, ty, 2.0 * k, P(BG1, 0.9))
        c.drawCircle(tx, ty, 2.0 * k, P(OR, 1.0, stroke=3))
        flow(c, [F(38, 7), F(30, 4.5), F(20, 5), F(17, 9)], st, OR, speed=120, gap=40, size=10, u=clamp((st - 1.6) / 0.8))
        flow(c, [F(17, 13), F(28, 13.2), F(36, 11)], st, BLUE, speed=120, gap=40, size=10, u=clamp((st - 2.0) / 0.8))
        bp_close(c)
        a = clamp((st - 1.4) / 0.4)
        counter(c, '1.6 L V6', 1450, 300, 150, OR, a, label='TURBOCHARGED', lsize=52)

    def D(c, t, st):   # lines 3-4: turn one, brakes hard; motor flips into a generator
        s4 = t - C.L(4)
        bp_open(c, 960, 600, zp(st, 0.03))
        v = 1.0 - 0.75 * ss(0.2, 1.6, st)
        road(c, 880, t, 900 * v)
        F = car(c, 960 - 560, 880, 1120, t, spin=t * 14 * v, inner=1.0, brake=ss(0.2, 0.6, st) * (1 - ss(3.0, 4.0, st)),
                mguk=ss(0.0, 0.5, s4) if s4 > 0 else 0.0)
        if s4 > 0:
            wx, wy = F(REAR_W, WR)
            mx, my = F(16.5, 5.5)
            flow(c, [(wx, wy), (mx, my)], st, BLUE, speed=160, gap=50, size=12, u=clamp(s4 / 0.6))
            callout(c, mx, my, mx - 40, 300, 'MOTOR', clamp((s4 - 0.3) / 0.8), color=OR, size=54)
            callout(c, mx, my, mx + 420, 300, 'GENERATOR', clamp((s4 - 1.4) / 0.8), color=BLUE, size=54)
        bp_close(c)
        if s4 < 0.1:
            tag(c, 'TURN 1: BRAKING', 960, 300, 64, eout(st / 0.3) * (1 - clamp(s4 / 0.1 + 1)))
        else:
            motor_icon(c, 1540, 520, 110, 1 - ss(1.2, 1.8, s4), t)

    def E(c, t, st):   # line 5: speed -> electricity -> battery
        bp_open(c, 960, 540, zp(st, 0.03))
        motor_icon(c, 520, 520, 150, 0.0, t)
        lab(c, 'GENERATOR', 520, 770, 60, BLUE, align='center')
        flow(c, [(700, 520), (1180, 520)], st, BLUE, speed=260, gap=70, size=22, width=8, u=clamp(st / 0.6))
        bolt(c, 760, 450, 1120, 450, t, BLUE, clamp(st / 0.6), seed=3)
        battery_icon(c, 1440, 520, 360, 200, lerp(0.35, 0.95, eio(clamp((st - 0.4) / 2.4))))
        lab(c, 'BATTERY', 1440, 700, 60, WH, align='center')
        bp_close(c)
        tag(c, 'SPEED BECOMES ELECTRICITY', 960, 230, 60, eout(st / 0.4), color=BLUE)

    def Fs(c, t, st):  # lines 6-7: on the straight, a motor again; guess -> 350 kW
        s7 = t - C.L(7)
        bp_open(c, 960, 540, zp(st, 0.03))
        battery_icon(c, 360, 420, 300, 170, lerp(0.95, 0.75, clamp(st / 4.0)))
        flow(c, [(540, 420), (740, 420)], st, OR, speed=300, gap=60, size=20, width=8, u=clamp(st / 0.5))
        motor_icon(c, 880, 420, 120, 1.0, t * 1.5)
        flow(c, [(1020, 420), (1240, 420)], st, OR, speed=300, gap=60, size=20, width=8, u=clamp((st - 0.3) / 0.5))
        lab(c, 'TO THE REAR WHEELS', 1130, 580, 40, OR, align='center')
        bp_close(c)
        if s7 < 0:
            q = 0.8 + 0.2 * math.sin(st * 7)
            counter(c, '? kW', 1460, 760, 160 * q, WH, eout((st - 1.2) / 0.3))
            if t > C.L(6) + C.ld[6] - 1.0:
                tag(c, 'GUESS', 760, 760, 70, clamp((t - C.L(6) - C.ld[6] + 1.0) / 0.25))
        else:
            n = 350 * eout(clamp(s7 / 0.8))
            counter(c, '%d kW' % n, 1300, 760, 190, OR, 1.0, label='ELECTRIC POWER', lsize=50)

    def G(c, t, st):   # line 8: almost triple the old one; about 470 hp
        bp_open(c, 960, 540, zp(st, 0.03))
        y0 = 820
        for i, (lab_, v, colr, t0) in enumerate((('OLD: 120 kW', 120, LB2, 0.0), ('2026: 350 kW', 350, OR, 0.5))):
            x = 640 + i * 520
            k = eout(clamp((st - t0) / 0.8))
            h = v * 1.45 * k
            rrect(c, x - 120, y0 - h, x + 120, y0, 10, P(colr, 0.85))
            text(c, lab_, x, y0 + 64, 52, 'anton', WH, clamp((st - t0) / 0.3))
        c.drawLine(380, y0, 1420, y0, P(LB, stroke=3))
        a = clamp((st - 1.0) / 0.4)
        if a > 0:
            text(c, 'x3', 900, 420, 140, 'anton', OR, a, shadow=0.4)
        bp_close(c)
        counter(c, '~470 HP', 1590, 500, 140, OR, clamp((st - 1.8) / 0.4), label='FROM ELECTRICITY', lsize=44)

    def H(c, t, st):   # line 9: drain the battery too early -> slow straight
        bp_open(c, 960, 540, zp(st, 0.03))
        lvl = lerp(0.55, 0.0, eio(clamp((st - 0.2) / 1.8)))
        battery_icon(c, 420, 360, 360, 190, lvl)
        # speed trace along a straight
        x0, x1, yb = 760, 1760, 760
        c.drawLine(x0, yb, x1, yb, P(LB2, stroke=3))
        c.drawLine(x0, yb, x0, 360, P(LB2, stroke=3))
        lab(c, 'SPEED', x0 - 20, 340, 40, LB, align='left')
        pts = []
        u = clamp(st / 2.8)
        for i in range(61):
            f = i / 60
            if f > u:
                break
            sp = 1 - math.exp(-f * 6)
            if f > 0.45:
                sp -= 0.55 * eio(clamp((f - 0.45) / 0.3))
            pts.append((lerp(x0, x1, f), yb - 360 * sp))
        if len(pts) > 1:
            c.drawPath(poly(pts, False), P(OR, stroke=7))
        if u > 0.55:
            tag(c, 'BATTERY EMPTY: SLOWER', 1320, 300, 52, clamp((u - 0.55) / 0.15), color='#ff5a4f')
        bp_close(c)

    def I(c, t, st):   # line 10: managing that battery became part of how races are won
        bp_open(c, 960, 540, zp(st, 0.04))
        # track loop with harvest (blue) and deploy (orange) zones
        cx, cy, rx, ry = 960, 560, 640, 250
        n = 120
        for i in range(n):
            a0 = i / n * 6.283
            a1 = (i + 1) / n * 6.283
            zone = BLUE if (i // 15) % 2 == 0 else OR
            c.drawLine(cx + rx * math.cos(a0), cy + ry * math.sin(a0), cx + rx * math.cos(a1), cy + ry * math.sin(a1),
                       P(zone, 0.9, stroke=14, cap='butt'))
        ang = st * 1.6
        px, py = cx + rx * math.cos(ang), cy + ry * math.sin(ang)
        c.drawCircle(px, py, 22, P(WH))
        c.drawCircle(px, py, 34, P(WH, 0.4, stroke=3))
        lab(c, 'HARVEST', 420, 920 - 70, 48, BLUE, align='center')
        lab(c, 'DEPLOY', 1500, 920 - 70, 48, OR, align='center')
        battery_icon(c, 960, 560, 260, 130, 0.5 + 0.35 * math.sin(st * 3.2), label=False)
        bp_close(c)
        tag(c, 'ENERGY MANAGEMENT', 960, 230, 70, eout(st / 0.4))

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cv), (C.cut(3), D), (C.cut(5), E), (C.cut(6), Fs), (C.cut(8), G),
             (C.cut(9), H), (C.cut(10), I)]
    return lambda c, t: run_shots(c, t, shots)


# ======================= CLOSE =======================
def scene_close(C):
    def A(c, t, st):
        bp_open(c, 960, 540, 1.0)
        bp_close(c)
        text(c, 'WHAT SHOULD WE', 960, 330, 110, 'anton', WH, eout(st / 0.4), shadow=0.4)
        text(c, 'TAKE APART NEXT?', 960, 480, 130, 'anton', OR, eout((st - 0.2) / 0.4), shadow=0.4)
        k = back(clamp((st - 0.6) / 0.35))
        if k > 0:
            c.save()
            c.translate(960, 650)
            c.scale(k, k)
            rrect(c, -340, -64, 340, 54, 30, P('#ffffff'))
            text(c, 'COMMENT BELOW', 0, 16, 58, 'black', '#14161c')
            c.restore()
        fill(c, '#000000', ss(C.dur - 0.6, C.dur, t))
    return lambda c, t: run_shots(c, t, [(0, A)])


BUILDERS = dict(open=scene_open, c1=scene_c1, close=scene_close)
