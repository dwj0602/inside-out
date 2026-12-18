"""Inside Out ep03 drawing kit: a generic 2026-style F1 car and its power unit, blueprint style.

Everything is a simplified, generic layout (no team, livery or real driver). Numbers drawn on screen come from the
sources listed in meta.json (Mercedes-AMG W17 spec sheet, formula1.com / FIA, Honda, Motor Sport, RACER, ESPN).
"""
import math
import random

import skia
from engine import *
from scenekit import *
from bp import *

BLUE = '#5fb4ff'      # harvest / generator / cold air
GREEN = '#39d27a'
RED = '#ff5a4f'
HOT = '#ffd9a0'
DARK = '#041a33'


def zp(st, a=0.03, d=6.0):
    return 1.0 + a * eio(min(st, d) / d)


def fa(C, i, t, d=0.35, off=0.0):
    return clamp((t - C.L(i) - off) / d)


def tag(c, s, x, y, size=40, a=1.0, color=OR, bg=BG1):
    if a <= 0:
        return
    w = tw(s, size, 'black')
    rrect(c, x - w / 2 - 18, y - size * 0.95, x + w / 2 + 18, y + size * 0.35, 10, P(bg, 0.9 * a))
    rrect(c, x - w / 2 - 18, y - size * 0.95, x + w / 2 + 18, y + size * 0.35, 10, P(color, a, stroke=3))
    text(c, s, x, y, size, 'black', color, a)


def darken(c, a):
    if a > 0:
        c.drawRect(skia.Rect(-600, -600, W + 600, H + 600), P(DARK, a))


def rr_path(x0, y0, x1, y1, r):
    p = skia.Path()
    p.addRRect(skia.RRect.MakeRectXY(skia.Rect(x0, y0, x1, y1), r, r))
    return p


# ======================================================================= car, side view (nose right)
BODY = [(3, 4.6), (3, 8.6), (12, 9.8), (22, 12.2), (34, 13.6), (40, 16.6), (44.5, 17.2), (46.5, 13.2), (52, 11.2),
        (60, 9.6), (72, 7.6), (86, 5.3), (96, 3.9), (98.5, 2.7), (88, 2.2), (70, 2.5), (40, 2.2), (14, 3.0)]
WING_R = [(-2.5, 12.5), (8, 12.5), (8, 19.5), (-2.5, 19.5)]
WING_F = [(88, 0.8), (101, 0.8), (101, 2.4), (88, 2.4)]
HALO = [(47.5, 11.8), (50.5, 15.4), (58.5, 15.2), (61, 10.2)]
REAR_W, FRONT_W, WR = 12.5, 80.0, 6.9
ENGINE = (21, 4.6, 39, 12.0)
GEARBOX = (7.5, 4.0, 21, 8.0)
MGUK = (32.5, 3.0, 38.5, 6.0)
BATT = (40, 2.6, 47.5, 4.9)
FUEL = (40, 5.2, 47.5, 12.4)
TURBO = (19.0, 11.0, 1.9)
SIDEPOD = (27, 5.5, 45, 10.5)


def car_side(c, x, y, L, t=0.0, a=1.0, spin=0.0, inner=0.0, hi=None, batt=None, brake=0.0, rbrake=None, w=4,
             exhaust=0.0, intake=0.0, fill=HULLF, helmet=True, ghost_body=0.0):
    """(x, y) = rear end on the ground line; L = car length in px. hi: dict part -> 0..1 glow.
    parts: engine, turbo, mguk, batt, fuel, gearbox, sidepod, wheels. batt = 0..1 fill (drawn green/red)."""
    if a <= 0:
        return None
    hi = hi or {}
    H_ = hi.get
    F = Frame(x, y, L / 100.0)
    k = L / 100.0
    ep_ = F.path([(-2.5, 9.5), (8, 9.5), (8, 20), (-2.5, 20)])
    c.drawPath(ep_, P(fill, 0.55 * a))
    c.drawPath(ep_, P(LB2, a, stroke=w * 0.6))
    for (x0_, y0_, x1_, y1_) in ((-1.5, 17.2, 7.5, 18.6), (-2.0, 14.0, 4.5, 16.2)):
        c.drawPath(F.path([(x0_, y0_), (x1_, y0_ + 0.6), (x1_, y1_), (x0_ + 1, y1_)]), P(LB, a, stroke=w * 0.8))
    c.drawLine(*F(3.0, 14.0), *F(4.5, 8.4), P(LB, a, stroke=w * 0.7))
    body = F.path(BODY)
    art(c, body, a * (1 - 0.7 * ghost_body), w, fill=fill, fill_a=0.92 * (1 - 0.85 * ghost_body))
    art(c, F.path(WING_F), a, w * 0.7, fill=fill)
    c.drawPath(F.path(HALO, False), P(LB, a, stroke=w * 1.2))
    if helmet:
        hx, hy = F(52.5, 13.6)
        c.drawCircle(hx, hy, 2.3 * k, P(fill, a))
        c.drawCircle(hx, hy, 2.3 * k, P(LB, a, stroke=w * 0.7))
        c.drawLine(hx + 0.4 * k, hy - 0.5 * k, hx + 2.2 * k, hy - 0.5 * k, P(LB2, a, stroke=w * 0.6))
    ia = inner * a
    if ia > 0:
        # sidepod (radiators) as a dashed outline, then the power unit parts
        sp = F.rpath(*SIDEPOD)
        pd = P(LB2, 0.6 * ia, stroke=2)
        pd.setPathEffect(skia.DashPathEffect.Make([10, 8], 0))
        c.drawPath(sp, pd)
        for key, box in (('gearbox', GEARBOX), ('engine', ENGINE), ('fuel', FUEL), ('batt', BATT), ('mguk', MGUK)):
            rp = F.rpath(*box)
            c.drawPath(rp, P(BG1, 0.85 * ia))
            c.drawPath(rp, P(LB2, ia, stroke=2.5))
        for i in range(3):   # cylinders of the near bank
            r = F.rect(22.8 + i * 5.4, 6.4, 26.8 + i * 5.4, 11.2)
            c.drawRect(r, P(LB2, ia, stroke=2))
            py_ = 7.6 + 1.6 * (0.5 + 0.5 * math.sin(spin * 2 + i * 2.1))
            c.drawRect(F.rect(23.2 + i * 5.4, py_ - 0.9, 26.4 + i * 5.4, py_), P(LB, ia))
        # MGU-K rotor
        mx, my = F((MGUK[0] + MGUK[2]) / 2, (MGUK[1] + MGUK[3]) / 2)
        rr_ = 1.2 * k
        c.drawCircle(mx, my, rr_, P(LB2, ia, stroke=2))
        for j in range(3):
            an = spin * 3 + j * 2.094
            c.drawLine(mx, my, mx + math.cos(an) * rr_, my + math.sin(an) * rr_, P(LB2, ia, stroke=2))
        # turbo
        tx, ty = F(TURBO[0], TURBO[1])
        c.drawCircle(tx, ty, TURBO[2] * k, P(BG1, 0.9 * ia))
        c.drawCircle(tx, ty, TURBO[2] * k, P(LB2, ia, stroke=2.5))
        for j in range(5):
            an = spin * 8 + j * 1.2566
            c.drawLine(tx, ty, tx + math.cos(an) * TURBO[2] * k * 0.8, ty + math.sin(an) * TURBO[2] * k * 0.8,
                       P(LB2, ia, stroke=1.6))
        # exhaust pipe to the tail
        ex = poly([F(21, 10.5), F(17.5, 9.8), F(10, 9.6), F(4.5, 9.0)], False)
        c.drawPath(ex, P(LB2, 0.8 * ia, stroke=3))
        # glows
        for key, box in (('engine', ENGINE), ('mguk', MGUK), ('batt', BATT), ('fuel', FUEL), ('gearbox', GEARBOX),
                         ('sidepod', SIDEPOD)):
            v = H_(key, 0)
            if v > 0:
                glow(c, F.rpath(*box), v * a, 0.3, 3, BLUE if (key == 'mguk' and H_('gen', 0) > 0.5) else OR)
        if H_('turbo', 0) > 0:
            pth = skia.Path()
            pth.addCircle(tx, ty, TURBO[2] * k)
            glow(c, pth, H_('turbo') * a, 0.35, 3)
        if batt is not None:
            r = F.rect(*BATT)
            c.save()
            c.clipRect(skia.Rect(r.left(), r.top(), r.left() + r.width() * clamp(batt), r.bottom()))
            c.drawRect(r, P(GREEN if batt > 0.25 else RED, 0.9 * a))
            c.restore()
            c.drawRect(r, P(WH, a, stroke=2.5))
    if exhaust > 0:
        flow(c, [F(21, 10.5), F(17.5, 9.8), F(10, 9.6), F(3, 9.0), F(-6, 8.6)], t, OR, speed=160, gap=36, size=9,
             a=exhaust * a, width=3)
    if intake > 0:
        flow(c, [F(44.5, 18.5), F(42, 15.5), F(36, 13.2), F(28, 12.6)], t, BLUE, speed=140, gap=34, size=9, a=intake * a,
             width=3)
    for wi, wx in enumerate((REAR_W, FRONT_W)):
        cx, cy = F(wx, WR)
        c.drawCircle(cx, cy, WR * k, P('#082040', a))
        c.drawCircle(cx, cy, WR * k, P(LB if H_('wheels', 0) < 0.5 else OR, a, stroke=w))
        c.drawCircle(cx, cy, WR * k * 0.62, P(LB2, a, stroke=w * 0.6))
        bv = brake if (rbrake is None or wi == 1) else rbrake
        if bv > 0:
            c.drawCircle(cx, cy, WR * k * 0.5, P(mix(OR, '#ffcf8a', bv), 0.9 * bv * a, blur=6 * k / 10 + 2))
            c.drawCircle(cx, cy, WR * k * 0.5, P(mix(OR, '#fff0d0', bv), bv * a, stroke=w * 0.8))
        for i in range(5):
            ang = spin + i * 1.2566
            c.drawLine(cx, cy, cx + math.cos(ang) * WR * k * 0.55, cy + math.sin(ang) * WR * k * 0.55, P(LB2, a, stroke=w * 0.5))
    return F


# ======================================================================= car, top view (nose right, y up = car's left)
def _sym(pts):
    return pts + [(x_, -y_) for (x_, y_) in reversed(pts)]


TOP_BODY = _sym([(10, 3.5), (14, 6.0), (26, 9.5), (32, 13.0), (46, 13.0), (52, 7.0), (62, 5.2), (88, 2.6), (96, 1.6)])
TOP_WF = [(91, -19), (99.5, -19), (99.5, 19), (91, 19)]
TOP_WR = [(-2.5, -13), (5.5, -13), (5.5, 13), (-2.5, 13)]


def car_top(c, x, y, L, rot=0.0, a=1.0, color=LB, fill=HULLF, w=3, hi=0.0, glow_col=OR, mark=None):
    """(x, y) = car centre; L = length in px; rot in degrees (0 = nose right)."""
    if a <= 0:
        return
    k = L / 100.0
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.translate(-50 * k, 0)
    T = lambda q: (q[0] * k, -q[1] * k)
    for (x0, x1, y0, y1) in ((6, 20, 10.5, 19.5), (74, 86, 11.5, 18.5)):
        for sg in (1, -1):
            r = skia.Rect(x0 * k, min(-y0 * k * sg, -y1 * k * sg), x1 * k, max(-y0 * k * sg, -y1 * k * sg))
            c.drawRoundRect(r, 1.5 * k, 1.5 * k, P('#082040', a))
            c.drawRoundRect(r, 1.5 * k, 1.5 * k, P(color, a, stroke=w))
    for sg in (1, -1):
        c.drawLine(*T((80, 12 * sg)), *T((66, 4.5 * sg)), P(color, 0.8 * a, stroke=w * 0.7))
        c.drawLine(*T((13, 11 * sg)), *T((24, 7 * sg)), P(color, 0.8 * a, stroke=w * 0.7))
    body = poly([T(q) for q in TOP_BODY])
    c.drawPath(body, P(fill, 0.97 * a))
    if hi > 0:
        glow(c, body, hi * a, 0.3, w, glow_col)
    c.drawPath(body, P(color, a, stroke=w))
    for q in (TOP_WF, TOP_WR):
        pth = poly([T(p_) for p_ in q])
        c.drawPath(pth, P(fill, a))
        c.drawPath(pth, P(color, a, stroke=w))
    c.drawOval(skia.Rect(46 * k, -3.6 * k, 58 * k, 3.6 * k), P(BG1, a))
    c.drawOval(skia.Rect(46 * k, -3.6 * k, 58 * k, 3.6 * k), P(color, a, stroke=w * 0.8))
    c.drawCircle(51.5 * k, 0, 2.4 * k, P(color, 0.9 * a))
    c.drawLine(18 * k, 0, 44 * k, 0, P(color, 0.5 * a, stroke=w * 0.6))
    if mark:
        c.drawCircle(51.5 * k, 0, 2.4 * k, P(mark, a))
    c.restore()


# ======================================================================= car, rear view (for the driver's POV)
def car_rear(c, x, y, s, a=1.0, w=3, light=0.0, t=0.0):
    """(x, y) = ground centre; s = px per unit (car is ~38 units wide)."""
    if a <= 0:
        return
    T = lambda u, v: (x + u * s, y - v * s)
    for sg in (-1, 1):
        r = skia.Rect(min(T(12 * sg, 0)[0], T(20 * sg, 0)[0]), T(0, 13.5)[1], max(T(12 * sg, 0)[0], T(20 * sg, 0)[0]), y)
        c.drawRoundRect(r, 2 * s, 2 * s, P('#082040', a))
        c.drawRoundRect(r, 2 * s, 2 * s, P(LB, a, stroke=w))
    body = poly([T(-11, 2), T(11, 2), T(9, 8.5), T(4, 10.5), T(1.2, 17), T(-1.2, 17), T(-4, 10.5), T(-9, 8.5)])
    art(c, body, a, w)
    for sg in (-1, 1):
        c.drawLine(*T(12.5 * sg, 21), *T(12.5 * sg, 9.5), P(LB, a, stroke=w))
    wing = poly([T(-13.5, 18.5), T(13.5, 18.5), T(13.5, 22.5), T(-13.5, 22.5)])
    art(c, wing, a, w)
    c.drawLine(*T(-13.5, 20.3), *T(13.5, 20.3), P(LB2, a, stroke=w * 0.6))
    dif = poly([T(-10, 0.5), T(10, 0.5), T(8, 3.2), T(-8, 3.2)])
    art(c, dif, a, w * 0.8)
    lx, ly = T(0, 5.2)
    c.drawRect(skia.Rect(lx - 1.2 * s, ly - 0.7 * s, lx + 1.2 * s, ly + 0.7 * s), P(RED, a * (0.55 + 0.45 * light)))
    if light > 0:
        c.drawCircle(lx, ly, 3 * s, P(RED, 0.5 * light * a, blur=2 * s))


# ======================================================================= driver's view
def cockpit(c, t, speed=0.0, a=1.0, ahead=None, batt=None, flash=False, lap=None, gap=None, mph=None, curve=0.0,
            boards=0.0, kerb_speed=None, brake_light=0.0, wheel=True, deploy=None):
    """POV from the cockpit. speed (px/s of kerb scroll). ahead = (dist 0.2..3, xoff) car in front."""
    vx, vy = 960 + curve * 220, 430
    paper(c)
    c.drawRect(skia.Rect(0, vy, W, H), P(DARK, 0.45 * a))
    grid(c, 0.5)
    # road: edges converge to the vanishing point
    lx0, rx0 = 150, 1770
    road = poly([(lx0, 1080), (vx - 14, vy), (vx + 14, vy), (rx0, 1080)])
    c.drawPath(road, P('#0a2a52', 0.9 * a))
    if deploy is not None:
        c.drawPath(road, P(OR if deploy > 0 else BLUE, 0.16 * abs(deploy) * a))
    c.drawLine(lx0, 1080, vx - 14, vy, P(LB, a, stroke=4))
    c.drawLine(rx0, 1080, vx + 14, vy, P(LB, a, stroke=4))
    # kerb / distance stripes scroll towards the viewer (perspective)
    ks = speed if kerb_speed is None else kerb_speed
    for i in range(14):
        f = ((i / 14.0) + t * ks / 900.0) % 1.0
        z = f ** 2.2
        yy = lerp(vy, 1080, z)
        hh = 6 + 40 * z
        for side in (-1, 1):
            ex = lerp(vx + side * 14, (rx0 if side > 0 else lx0), z)
            c.drawLine(ex, yy, ex + side * (20 + 90 * z), yy, P(RED if i % 2 else WH, 0.75 * a, stroke=hh * 0.35))
    if boards > 0:
        for j, (lbl, f0) in enumerate((('150', 0.0), ('100', 0.33), ('50', 0.66))):
            f = clamp(boards - f0)
            if 0 < f < 1:
                z = f ** 2.2
                yy = lerp(vy, 900, z)
                bx = lerp(vx + 30, 1820, z)
                s_ = 10 + 120 * z
                rrect(c, bx - s_, yy - s_ * 1.6, bx + s_, yy - s_ * 0.4, 4, P(WH, a))
                text(c, lbl, bx, yy - s_ * 0.7, s_ * 0.75, 'anton', BG1, a)
    if ahead is not None:
        d, xo = ahead
        dd = max(d, 0.25)
        s = 4.6 / dd
        gy = vy + 125 / dd ** 0.6
        car_rear(c, vx + xo * s * 6 + (960 - vx) * clamp(0.3 / dd), gy, s, a, w=max(2, s * 0.4), light=brake_light, t=t)
    # halo centre pillar
    c.drawPath(poly([(930, -10), (990, -10), (978, 300), (942, 300)]), P('#06203f', 0.96 * a))
    c.drawPath(poly([(930, -10), (990, -10), (978, 300), (942, 300)]), P(LB, a, stroke=4))
    hp = skia.Path()
    hp.moveTo(-40, 170)
    hp.quadTo(960, -60, 1960, 170)
    c.drawPath(hp, P('#06203f', 0.96 * a, stroke=46))
    c.drawPath(hp, P(LB, a, stroke=4))
    if wheel:
        steering_wheel(c, 960, 762, 0.85, batt if batt is not None else 0.6, t, flash=flash, lap=lap, mph=mph, a=a)
    if gap is not None:
        tag(c, gap, 960 + 520, 300, 54, a, color=OR)


def steering_wheel(c, x, y, s, lvl, t, flash=False, lap=None, mph=None, a=1.0, boost=0.0, ot=0.0):
    """the recurring object: the battery bar on your wheel. Fits in y +-140*s."""
    if a <= 0:
        return
    sh = poly([(x - 380 * s, y - 70 * s), (x - 240 * s, y - 140 * s), (x + 240 * s, y - 140 * s), (x + 380 * s, y - 70 * s),
               (x + 400 * s, y + 70 * s), (x + 300 * s, y + 135 * s), (x - 300 * s, y + 135 * s), (x - 400 * s, y + 70 * s)])
    c.drawPath(sh, P('#06203f', 0.97 * a))
    c.drawPath(sh, P(LB, a, stroke=4 * s))
    for sg in (-1, 1):   # grips
        c.drawRoundRect(skia.Rect(x + sg * 330 * s - 50 * s, y - 60 * s, x + sg * 330 * s + 50 * s, y + 110 * s), 30 * s, 30 * s,
                        P(LB2, 0.35 * a))
        for j in range(3):
            bx_, by_ = x + sg * 230 * s, y - 40 * s + j * 60 * s
            c.drawCircle(bx_, by_, 17 * s, P(LB2, a, stroke=3 * s))
    # boost button (right) and overtake button (left)
    for sg, v, lbl in ((1, boost, 'BOOST'), (-1, ot, 'OT')):
        bx_, by_ = x + sg * 140 * s, y + 92 * s
        c.drawCircle(bx_, by_, 24 * s, P(OR if v > 0.5 else BG1, a))
        c.drawCircle(bx_, by_, 24 * s, P(OR, a, stroke=3 * s))
        if v > 0:
            c.drawCircle(bx_, by_, 40 * s, P(OR, 0.4 * v * a, blur=10 * s))
        text(c, lbl, bx_, by_ + 48 * s, 18 * s, 'black', OR, a)
    # screen
    sx0, sy0, sx1, sy1 = x - 175 * s, y - 115 * s, x + 175 * s, y + 55 * s
    rrect(c, sx0, sy0, sx1, sy1, 12 * s, P('#020c18', a))
    rrect(c, sx0, sy0, sx1, sy1, 12 * s, P(LB2, a, stroke=3 * s))
    if mph is not None:
        text(c, '%d' % mph, x - 85 * s, y - 52 * s, 64 * s, 'anton', WH, a)
        text(c, 'MPH', x - 85 * s, y - 26 * s, 20 * s, 'black', LB2, a)
    if lap is not None:
        text(c, lap, x + 85 * s, y - 52 * s, 44 * s, 'anton', WH, a)
        text(c, 'LAP', x + 85 * s, y - 26 * s, 20 * s, 'black', LB2, a)
    # battery bar
    bx0, by0, bx1, by1 = sx0 + 22 * s, y + 6 * s, sx1 - 22 * s, y + 38 * s
    rrect(c, bx0, by0, bx1, by1, 6 * s, P(BG1, a))
    on = 1.0
    if flash:
        on = 0.35 + 0.65 * (1 if (t * 3) % 1 < 0.5 else 0)
    fw = (bx1 - bx0 - 6 * s) * clamp(lvl)
    if fw > 1:
        rrect(c, bx0 + 3 * s, by0 + 3 * s, bx0 + 3 * s + fw, by1 - 3 * s, 4 * s, P(GREEN if lvl > 0.25 else RED, on * a))
    rrect(c, bx0, by0, bx1, by1, 6 * s, P(WH, a, stroke=2.5 * s))
    text(c, 'BATTERY', x, by0 - 8 * s, 20 * s, 'black', LB2, a)


# ======================================================================= power unit parts, big
def v6_front(c, x, y, s, t, rpm=1.0, a=1.0, hi=0.0, spray=0.0, angle_lab=0.0, w=4):
    """front cross-section of a 90-degree V6: crank at (x, y). s = px per unit (crank throw = 6 units)."""
    if a <= 0:
        return
    th = t * rpm * 2 * math.pi
    T = lambda u, v: (x + u * s, y - v * s)
    # crankcase
    case = poly([T(-34, -14), T(34, -14), T(40, 2), T(10, 14), T(-10, 14), T(-40, 2)])
    art(c, case, a, w)
    c.drawCircle(x, y, 10 * s, P(LB2, a, stroke=w * 0.6))
    for sg in (-1, 1):
        ang = math.radians(90 + sg * 45)   # bank axis direction
        ux, uy = math.cos(ang), math.sin(ang)
        nx, ny = -uy, ux
        # cylinder barrel from 14 to 52 units along the axis, bore 13 units
        def B(d, o):
            return T(ux * d + nx * o, uy * d + ny * o)
        bar = poly([B(14, -8), B(14, 8), B(54, 8), B(54, -8)])
        art(c, bar, a, w)
        head = poly([B(54, -11), B(54, 11), B(66, 9), B(66, -9)])
        art(c, head, a, w)
        if hi > 0:
            glow(c, bar, hi * a * 0.6, 0.2, w)
        # piston position (slider-crank), crank throw r=6, rod 22
        phase = th + (0 if sg > 0 else math.pi * 0.5)
        r_, l_ = 6.0, 22.0
        cxp = r_ * math.cos(phase - ang)
        syp = r_ * math.sin(phase - ang)
        dpist = cxp + math.sqrt(max(1e-6, l_ * l_ - syp * syp))
        pin = B(dpist + 14, 0)
        crank = T(r_ * math.cos(phase), r_ * math.sin(phase))
        c.drawLine(*crank, *pin, P(LB, a, stroke=w * 1.1))
        pst = poly([B(dpist + 10, -7.3), B(dpist + 10, 7.3), B(dpist + 20, 7.3), B(dpist + 20, -7.3)])
        art(c, pst, a, w * 0.8, fill='#1a4c86')
        # combustion glow near top dead centre
        burn = clamp(1 - (54 - (dpist + 20)) / 8.0) * (0.5 + 0.5 * math.cos(phase - ang)) if rpm > 0 else 0
        if burn > 0.2:
            gp = poly([B(dpist + 20.5, -7.5), B(dpist + 20.5, 7.5), B(54, 7.5), B(54, -7.5)])
            c.drawPath(gp, P(OR, 0.95 * burn * a))
            c.drawPath(gp, P('#ffd9a0', 0.5 * burn * a, blur=4))
        # injector in the head
        ij0, ij1 = B(68, 0), B(57, 0)
        c.drawLine(*ij0, *ij1, P(LB, a, stroke=w * 0.8))
        if spray > 0:
            for j in range(9):
                f = ((j / 9.0) + t * 4) % 1.0
                o = (j % 3 - 1) * 3.0 * f
                px, py = B(57 - f * 12, o)
                c.drawCircle(px, py, 2.2 * s / 4 + 1.5, P(OR, spray * a * (1 - f)))
    c.drawCircle(*T(6 * math.cos(th), 6 * math.sin(th)), 2.4 * s, P(LB, a))
    c.drawCircle(x, y, 3 * s, P(LB, a, stroke=w * 0.8))
    if angle_lab > 0:
        p = skia.Path()
        rr = 40 * s
        p.addArc(skia.Rect(x - rr, y - rr, x + rr, y + rr), -135, 90)
        c.drawPath(p, P(OR, angle_lab * a, stroke=4))
        text(c, '90°', x, y - rr - 16, 56, 'anton', OR, angle_lab * a)


def turbo_cut(c, x, y, s, t, spin=1.0, a=1.0, hot=1.0, cold=1.0, mguh=0.0, deleted=0.0, glow_a=0.0, w=4):
    """side cutaway: turbine (hot, left) - shaft - compressor (cold, right). (x, y) = shaft centre, s = px/unit."""
    if a <= 0:
        return
    T = lambda u, v: (x + u * s, y - v * s)
    # housings with bladed wheels seen face-on, spinning
    for cx, colr, ff in ((-30, OR, hot), (30, BLUE, cold)):
        hx, hy = T(cx, 0)
        R = 20 * s
        c.drawCircle(hx, hy, R, P(BG1, 0.9 * a))
        c.drawCircle(hx, hy, R, P(colr, 0.10 + 0.12 * ff * a))
        c.drawCircle(hx, hy, R, P(LB, a, stroke=w))
        rot = spin * t * 14 * (1 if cx < 0 else -1)
        bc = mix(LB, colr, 0.75 * ff)
        for j in range(9):
            an = rot + j * 2 * math.pi / 9
            p = skia.Path()
            p.moveTo(hx + math.cos(an) * R * 0.22, hy + math.sin(an) * R * 0.22)
            mx_ = hx + math.cos(an + 0.35) * R * 0.6
            my_ = hy + math.sin(an + 0.35) * R * 0.6
            p.quadTo(mx_, my_, hx + math.cos(an + 0.75) * R * 0.86, hy + math.sin(an + 0.75) * R * 0.86)
            c.drawPath(p, P(bc, a, stroke=w * 0.9))
        c.drawCircle(hx, hy, R * 0.2, P(bc, a))
        c.drawCircle(hx, hy, R * 0.9, P(LB2, 0.5 * a, stroke=2))
    # shaft (between the wheel faces)
    c.drawLine(*T(-10, 0), *T(10, 0), P(LB, a, stroke=w * 1.6))
    c.drawLine(*T(-30 + 20, 0), *T(-10, 0), P(LB, a, stroke=w * 1.6))
    # bearing housing / MGU-H in the middle
    bh = poly([T(-10, -7), T(10, -7), T(10, 7), T(-10, 7)])
    art(c, bh, a, w * 0.8)
    if mguh > 0:
        mh = poly([T(-8, -9), T(8, -9), T(8, 9), T(-8, 9)])
        c.drawPath(mh, P(BG1, mguh * a))
        c.drawPath(mh, P(BLUE, mguh * a, stroke=w))
        for j in range(4):
            c.drawLine(*T(-6 + j * 4, -7), *T(-6 + j * 4, 7), P(BLUE, mguh * a * 0.7, stroke=2))
        text(c, 'MGU-H', *T(0, 14), 34, 'black', BLUE, mguh * a * (1 - 0.6 * deleted))
    if deleted > 0:
        k = eout(clamp(deleted))
        p0, p1 = T(-14, -14), T(14, 14)
        c.drawLine(p0[0], p0[1], lerp(p0[0], p1[0], k), lerp(p0[1], p1[1], k), P(RED, a, stroke=10))
        q0, q1 = T(14, -14), T(-14, 14)
        k2 = eout(clamp(deleted * 2 - 1))
        if k2 > 0:
            c.drawLine(q0[0], q0[1], lerp(q0[0], q1[0], k2), lerp(q0[1], q1[1], k2), P(RED, a, stroke=10))
    if glow_a > 0:
        c.drawCircle(*T(0, 0), 60 * s, P(OR, 0.15 * glow_a * a, blur=30))


def brake_disc(c, x, y, r, heat, t, spin=0.0, a=1.0, w=4, caliper=True):
    """front view of a carbon disc with vent holes; heat 0..1 shifts blueprint -> orange -> white-hot."""
    if a <= 0:
        return
    col_ = mix(LB, OR, clamp(heat * 1.6)) if heat < 0.62 else mix(OR, '#fff2d6', clamp((heat - 0.62) / 0.38))
    if heat > 0.05:
        c.drawCircle(x, y, r * 1.08, P(OR, 0.45 * heat * a, blur=r * 0.18))
    ring = skia.Path()
    ring.addCircle(x, y, r)
    ring.addCircle(x, y, r * 0.55)
    ring.setFillType(skia.PathFillType.kEvenOdd)
    c.drawPath(ring, P(mix('#0f3d70', OR, heat * 0.85), a))
    c.drawCircle(x, y, r, P(col_, a, stroke=w))
    c.drawCircle(x, y, r * 0.55, P(col_, a, stroke=w))
    # vent holes in rings
    for ri, n in ((0.66, 36), (0.76, 44), (0.86, 52), (0.95, 60)):
        for j in range(n):
            an = spin + j * 2 * math.pi / n + ri * 3
            c.drawCircle(x + math.cos(an) * r * ri, y + math.sin(an) * r * ri, max(1.4, r * 0.012),
                         P(BG1 if heat < 0.5 else '#7a2a00', 0.9 * a))
    c.drawCircle(x, y, r * 0.4, P(BG1, a))
    c.drawCircle(x, y, r * 0.4, P(LB, a, stroke=w * 0.8))
    for j in range(6):
        an = spin + j * math.pi / 3
        c.drawCircle(x + math.cos(an) * r * 0.28, y + math.sin(an) * r * 0.28, r * 0.04, P(LB, a))
    if caliper:
        cal = skia.Path()
        cal.addArc(skia.Rect(x - r * 1.02, y - r * 1.02, x + r * 1.02, y + r * 1.02), -150, 70)
        c.drawPath(cal, P(BG1, a, stroke=r * 0.3, cap='butt'))
        c.drawPath(cal, P(LB, a, stroke=w * 0.8, cap='butt'))


def motor_cut(c, x, y, r, t, mode=1.0, spin=1.0, a=1.0, w=5, label=True):
    """motor-generator cross-section: stator teeth + spinning rotor. mode 1 = motor (orange), 0 = generator (blue)."""
    if a <= 0:
        return
    colr = mix(BLUE, OR, clamp(mode))
    c.drawCircle(x, y, r * 1.12, P(colr, 0.18 * a, blur=r * 0.15))
    c.drawCircle(x, y, r, P(BG1, 0.95 * a))
    c.drawCircle(x, y, r, P(LB, a, stroke=w))
    for j in range(12):
        an = j * math.pi / 6
        x0, y0 = x + math.cos(an) * r * 0.62, y + math.sin(an) * r * 0.62
        x1, y1 = x + math.cos(an) * r * 0.92, y + math.sin(an) * r * 0.92
        c.drawLine(x0, y0, x1, y1, P(colr, a, stroke=r * 0.12, cap='butt'))
    rot = t * spin * 8
    c.drawCircle(x, y, r * 0.5, P(BG1, a))
    c.drawCircle(x, y, r * 0.5, P(colr, a, stroke=w))
    for j in range(4):
        an = rot + j * math.pi / 2
        c.drawLine(x, y, x + math.cos(an) * r * 0.45, y + math.sin(an) * r * 0.45, P(colr, a, stroke=w * 1.2))
    c.drawCircle(x, y, r * 0.1, P(WH, a))
    if label:
        text(c, 'MOTOR' if mode > 0.5 else 'GENERATOR', x, y + r + 58, 46, 'black', colr, a)


def battery_pack(c, x, y, w_, h_, lvl, a=1.0, cells=True, flash=False, t=0.0, label=None, col_=None):
    if a <= 0:
        return
    rrect(c, x - w_ / 2, y - h_ / 2, x + w_ / 2, y + h_ / 2, 16, P(BG1, 0.95 * a))
    on = 1.0 if not flash else 0.35 + 0.65 * (1 if (t * 3) % 1 < 0.5 else 0)
    fw = (w_ - 24) * clamp(lvl)
    if fw > 1:
        rrect(c, x - w_ / 2 + 12, y - h_ / 2 + 12, x - w_ / 2 + 12 + fw, y + h_ / 2 - 12, 8,
              P(col_ or (GREEN if lvl > 0.25 else RED), 0.85 * on * a))
    if cells:
        n = max(4, int(w_ / 48))
        for i in range(1, n):
            xx = x - w_ / 2 + i * w_ / n
            c.drawLine(xx, y - h_ / 2 + 10, xx, y + h_ / 2 - 10, P(BG1, 0.6 * a, stroke=3))
    rrect(c, x - w_ / 2, y - h_ / 2, x + w_ / 2, y + h_ / 2, 16, P(LB, a, stroke=5))
    rrect(c, x + w_ / 2, y - h_ * 0.16, x + w_ / 2 + 16, y + h_ * 0.16, 4, P(LB, a))
    if label:
        text(c, label, x, y + h_ / 2 + 56, 44, 'black', WH, a)


# ======================================================================= track map
_TRACK = {}


def _chaikin(pts, n=4):
    for _ in range(n):
        out = []
        for i in range(len(pts)):
            p0, p1 = pts[i], pts[(i + 1) % len(pts)]
            out.append((0.75 * p0[0] + 0.25 * p1[0], 0.75 * p0[1] + 0.25 * p1[1]))
            out.append((0.25 * p0[0] + 0.75 * p1[0], 0.25 * p0[1] + 0.75 * p1[1]))
        pts = out
    return pts


TRACK_CTRL = [(-0.62, 0.36), (0.5, 0.36), (0.66, 0.30), (0.70, 0.12), (0.52, 0.02), (0.36, 0.06), (0.24, -0.08),
              (0.42, -0.24), (0.58, -0.30), (0.50, -0.38), (-0.10, -0.38), (-0.34, -0.22), (-0.52, -0.30),
              (-0.70, -0.20), (-0.72, 0.18)]


def track_pts():
    if 'p' not in _TRACK:
        pts = _chaikin(TRACK_CTRL, 4)
        acc = [0.0]
        for i in range(1, len(pts) + 1):
            p0, p1 = pts[i - 1], pts[i % len(pts)]
            acc.append(acc[-1] + math.hypot(p1[0] - p0[0], p1[1] - p0[1]))
        _TRACK['p'] = (pts, acc)
    return _TRACK['p']


def track_at(u, cx, cy, s):
    pts, acc = track_pts()
    L = acc[-1]
    d = (u % 1.0) * L
    lo, hi_ = 0, len(acc) - 1
    while hi_ - lo > 1:
        m = (lo + hi_) // 2
        if acc[m] <= d:
            lo = m
        else:
            hi_ = m
    p0, p1 = pts[lo % len(pts)], pts[(lo + 1) % len(pts)]
    f = (d - acc[lo]) / max(1e-9, acc[lo + 1] - acc[lo])
    px, py = lerp(p0[0], p1[0], f), lerp(p0[1], p1[1], f)
    ang = math.degrees(math.atan2(p1[1] - p0[1], p1[0] - p0[0]))
    return cx + px * s, cy + py * s, ang


def track_map(c, cx, cy, s, a=1.0, zones=None, width=10, u_draw=1.0):
    """zones: list of (u0, u1, color, alpha)."""
    if a <= 0:
        return
    pts, acc = track_pts()
    pth = skia.Path()
    n = len(pts)
    m = int(n * clamp(u_draw))
    if m < 2:
        return
    pth.moveTo(cx + pts[0][0] * s, cy + pts[0][1] * s)
    for p in pts[1:m]:
        pth.lineTo(cx + p[0] * s, cy + p[1] * s)
    if u_draw >= 1:
        pth.close()
    c.drawPath(pth, P(BG1, a, stroke=width * 2.6))
    c.drawPath(pth, P(LB, a, stroke=width))
    for (u0, u1, colr, za) in (zones or []):
        if za <= 0:
            continue
        zp_ = skia.Path()
        steps = 40
        for j in range(steps + 1):
            u = lerp(u0, u1, j / steps)
            px, py, _ = track_at(u, cx, cy, s)
            if j == 0:
                zp_.moveTo(px, py)
            else:
                zp_.lineTo(px, py)
        c.drawPath(zp_, P(colr, za * a, stroke=width * 1.8, cap='butt'))
    # start/finish line
    sx, sy, _ = track_at(0.0, cx, cy, s)
    c.drawLine(sx, sy - width * 2, sx, sy + width * 2, P(WH, a, stroke=5))


# ======================================================================= small props
def stopwatch(c, x, y, r, secs, a=1.0, label=None, colr=OR, full=12.0):
    if a <= 0:
        return
    c.drawCircle(x, y, r, P(BG1, 0.95 * a))
    c.drawCircle(x, y, r, P(LB, a, stroke=6))
    c.drawRect(skia.Rect(x - r * 0.12, y - r * 1.22, x + r * 0.12, y - r * 1.02), P(LB, a))
    for j in range(12):
        an = j * math.pi / 6 - math.pi / 2
        c.drawLine(x + math.cos(an) * r * 0.82, y + math.sin(an) * r * 0.82, x + math.cos(an) * r * 0.94,
                   y + math.sin(an) * r * 0.94, P(LB2, a, stroke=4))
    f = clamp(secs / full)
    if f > 0:
        p = skia.Path()
        p.moveTo(x, y)
        p.arcTo(skia.Rect(x - r * 0.78, y - r * 0.78, x + r * 0.78, y + r * 0.78), -90, 360 * f, False)
        p.close()
        c.drawPath(p, P(colr, 0.35 * a))
    an = -math.pi / 2 + 2 * math.pi * f
    c.drawLine(x, y, x + math.cos(an) * r * 0.8, y + math.sin(an) * r * 0.8, P(colr, a, stroke=7))
    c.drawCircle(x, y, 10, P(colr, a))
    if label:
        text(c, label, x, y + r + 90, 90, 'anton', colr, a)


def microwave(c, x, y, s, t, mins, a=1.0, on=1.0):
    if a <= 0:
        return
    box = rr_path(x - 220 * s, y - 130 * s, x + 220 * s, y + 130 * s, 16 * s)
    art(c, box, a, 5)
    door = rr_path(x - 195 * s, y - 105 * s, x + 90 * s, y + 105 * s, 10 * s)
    c.drawPath(door, P(OR, 0.18 * on * a * (0.8 + 0.2 * math.sin(t * 6))))
    c.drawPath(door, P(LB, a, stroke=4))
    # turntable plate
    c.drawOval(skia.Rect(x - 150 * s, y + 40 * s, x + 50 * s, y + 80 * s), P(LB2, a, stroke=3))
    rrect(c, x + 110 * s, y - 100 * s, x + 200 * s, y - 50 * s, 6 * s, P('#020c18', a))
    m = int(mins)
    sec = int((mins - m) * 60)
    text(c, '%d:%02d' % (m, sec), x + 155 * s, y - 62 * s, 34 * s, 'anton', GREEN, a)
    for j in range(3):
        c.drawCircle(x + 155 * s, y + (j * 40 - 5) * s, 12 * s, P(LB2, a, stroke=3))


def gantry(c, x, y, s, reds=0, blue=0.0, a=1.0):
    """start lights: 5 columns of 2 red lights; blue flashing panels either side."""
    if a <= 0:
        return
    art(c, rr_path(x - 330 * s, y - 70 * s, x + 330 * s, y + 70 * s, 14 * s), a, 4, fill='#04162c')
    for i in range(5):
        lx = x - 240 * s + i * 120 * s
        for j in range(2):
            ly = y - 28 * s + j * 56 * s
            on = i < reds
            c.drawCircle(lx, ly, 22 * s, P(RED if on else '#1b2c44', a))
            if on:
                c.drawCircle(lx, ly, 34 * s, P(RED, 0.45 * a, blur=10 * s))
            c.drawCircle(lx, ly, 22 * s, P(LB2, a, stroke=2))
    for sg in (-1, 1):
        px = x + sg * 420 * s
        art(c, rr_path(px - 50 * s, y - 70 * s, px + 50 * s, y + 70 * s, 10 * s), a, 4, fill='#04162c')
        if blue > 0:
            c.drawRoundRect(skia.Rect(px - 38 * s, y - 58 * s, px + 38 * s, y + 58 * s), 8 * s, 8 * s, P(BLUE, blue * a))
            c.drawCircle(px, y, 80 * s, P(BLUE, 0.4 * blue * a, blur=20 * s))


def radio(c, x, y, t, who, quote, a=1.0, qa=1.0, size=52):
    """engineer radio: a pill with a speaker icon, animated level bars and the quote."""
    if a <= 0:
        return
    w = max(tw(quote, size, 'black') + 220, 560)
    rrect(c, x - w / 2, y - 70, x + w / 2, y + 88, 26, P(BG1, 0.93 * a))
    rrect(c, x - w / 2, y - 70, x + w / 2, y + 88, 26, P(OR, a, stroke=4))
    hx = x - w / 2 + 70
    c.drawCircle(hx, y + 8, 34, P(OR, a, stroke=5))
    c.drawLine(hx - 34, y + 8, hx - 34, y + 36, P(OR, a, stroke=7))
    c.drawLine(hx + 34, y + 8, hx + 34, y + 36, P(OR, a, stroke=7))
    for j in range(5):
        hgt = 8 + 26 * abs(noise1(t * 9 + j * 3.1, 5))
        bx = hx - 24 + j * 12
        c.drawLine(bx, y + 52 - hgt / 2 + 20, bx, y + 52 + hgt / 2 + 20, P(WH, 0.8 * a, stroke=5))
    text(c, who, hx + 70, y - 22, 28, 'black', OR, a, align='left')
    text(c, quote, hx + 70, y + 46, size, 'black', WH, a * qa, align='left')


def pedal(c, x, y, s, press, a=1.0, label=True):
    if a <= 0:
        return
    ang = lerp(-20, 12, clamp(press))
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    pd = rr_path(-55 * s, -170 * s, 55 * s, 10 * s, 18 * s)
    art(c, pd, a, 5)
    for j in range(4):
        c.drawLine(-35 * s, (-140 + j * 38) * s, 35 * s, (-140 + j * 38) * s, P(LB2, a, stroke=4))
    c.restore()
    c.drawLine(x, y, x - 10 * s, y + 90 * s, P(LB, a, stroke=8))
    if label:
        text(c, 'THROTTLE %d%%' % int(round(100 * clamp(press))), x, y + 160 * s, 46 * s, 'anton', OR if press > 0.95 else WH, a)


def soda_bottle(c, x, y, s, fill_=1.0, a=1.0):
    """2-litre bottle standing at (x, y) bottom centre; ~320*s tall."""
    if a <= 0:
        return
    pts = [(-55, 0), (55, 0), (58, -12), (58, -200), (40, -250), (18, -280), (18, -315), (-18, -315), (-18, -280),
           (-40, -250), (-58, -200), (-58, -12)]
    pth = poly([(x + px * s, y + py * s) for (px, py) in pts])
    if fill_ > 0:
        c.save()
        c.clipPath(pth, doAntiAlias=True)
        top = y - 260 * s * clamp(fill_)
        c.drawRect(skia.Rect(x - 70 * s, top, x + 70 * s, y), P(OR, 0.45 * a))
        c.restore()
    c.drawPath(pth, P(LB, a, stroke=5))
    c.drawRect(skia.Rect(x - 22 * s, y - 330 * s, x + 22 * s, y - 312 * s), P(LB, a))
    rrect(c, x - 58 * s, y - 170 * s, x + 58 * s, y - 110 * s, 4, P(LB2, 0.35 * a))


def small_cyl(c, x, y, s, fill_=0.0, a=1.0):
    """one engine cylinder (bore 80 x stroke 53 mm proportions), ~ 120*s tall."""
    if a <= 0:
        return
    r = rr_path(x - 40 * s, y - 120 * s, x + 40 * s, y, 8 * s)
    if fill_ > 0:
        c.save()
        c.clipPath(r, doAntiAlias=True)
        c.drawRect(skia.Rect(x - 50 * s, y - 120 * s * clamp(fill_), x + 50 * s, y), P(OR, 0.55 * a))
        c.restore()
    c.drawPath(r, P(LB, a, stroke=4))


def heat_wiggle(c, x, y, t, a=1.0, n=3, h=120, colr=OR, spread=36):
    if a <= 0:
        return
    for j in range(n):
        p = skia.Path()
        x0 = x + (j - (n - 1) / 2) * spread
        for k in range(20):
            yy = y - k * h / 19
            xx = x0 + 10 * math.sin(k * 0.8 - t * 6 + j)
            if k == 0:
                p.moveTo(xx, yy)
            else:
                p.lineTo(xx, yy)
        c.drawPath(p, P(colr, a * 0.8, stroke=5))


def axes(c, x0, y0, x1, y1, xl, yl, a=1.0, size=34):
    if a <= 0:
        return
    c.drawLine(x0, y1, x1, y1, P(LB, a, stroke=4))
    c.drawLine(x0, y1, x0, y0, P(LB, a, stroke=4))
    arrowhead(c, x1 + 6, y1, 0, 16, LB, a)
    arrowhead(c, x0, y0 - 6, -math.pi / 2, 16, LB, a)
    text(c, xl, x1, y1 + 52, size, 'black', LB, a, align='right')
    text(c, yl, x0 + 18, y0 + 10, size, 'black', LB, a, align='left')


def trace(c, pts, u, colr=OR, a=1.0, w=7):
    n = max(2, int(len(pts) * clamp(u)))
    if a <= 0 or u <= 0:
        return
    c.drawPath(poly(pts[:n], False), P(colr, a, stroke=w))


def bin_icon(c, x, y, s, a=1.0, colr=LB):
    body = poly([(x - 60 * s, y - 120 * s), (x + 60 * s, y - 120 * s), (x + 48 * s, y + 40 * s), (x - 48 * s, y + 40 * s)])
    art(c, body, a, 5, color=colr)
    c.drawRect(skia.Rect(x - 72 * s, y - 140 * s, x + 72 * s, y - 120 * s), P(colr, a))
    for j in (-25, 0, 25):
        c.drawLine(x + j * s, y - 95 * s, x + j * s * 0.8, y + 20 * s, P(colr, 0.7 * a, stroke=4))


def leaf_icon(c, x, y, s, a=1.0, colr=GREEN):
    p = skia.Path()
    p.moveTo(x, y + 60 * s)
    p.cubicTo(x - 90 * s, y - 20 * s, x - 40 * s, y - 120 * s, x + 70 * s, y - 120 * s)
    p.cubicTo(x + 80 * s, y - 20 * s, x + 30 * s, y + 40 * s, x, y + 60 * s)
    c.drawPath(p, P(colr, 0.2 * a))
    c.drawPath(p, P(colr, a, stroke=5))
    c.drawLine(x, y + 60 * s, x + 50 * s, y - 90 * s, P(colr, a, stroke=4))


def air_icon(c, x, y, s, t, a=1.0, colr=LB):
    for j in range(3):
        p = skia.Path()
        yy = y - 60 * s + j * 50 * s
        p.moveTo(x - 90 * s, yy)
        p.cubicTo(x - 30 * s, yy - 30 * s + 8 * math.sin(t * 3 + j), x + 30 * s, yy + 30 * s, x + 90 * s, yy)
        c.drawPath(p, P(colr, a, stroke=5))
    text(c, 'CO2', x, y + 110 * s, 44 * s, 'black', colr, a)


def drop_icon(c, x, y, s, a=1.0, colr=OR, fill_a=0.3):
    p = skia.Path()
    p.moveTo(x, y - 110 * s)
    p.cubicTo(x + 30 * s, y - 60 * s, x + 75 * s, y - 10 * s, x + 75 * s, y + 30 * s)
    p.cubicTo(x + 75 * s, y + 75 * s, x + 40 * s, y + 105 * s, x, y + 105 * s)
    p.cubicTo(x - 40 * s, y + 105 * s, x - 75 * s, y + 75 * s, x - 75 * s, y + 30 * s)
    p.cubicTo(x - 75 * s, y - 10 * s, x - 30 * s, y - 60 * s, x, y - 110 * s)
    c.drawPath(p, P(colr, fill_a * a))
    c.drawPath(p, P(colr, a, stroke=6))


def engine_icon(c, x, y, s, a=1.0, colr=LB, hi=0.0):
    """small generic engine block icon."""
    pth = poly([(x - 80 * s, y - 40 * s), (x - 40 * s, y - 80 * s), (x + 40 * s, y - 80 * s), (x + 80 * s, y - 40 * s),
                (x + 80 * s, y + 50 * s), (x - 80 * s, y + 50 * s)])
    if hi > 0:
        glow(c, pth, hi * a, 0.3, 4)
    art(c, pth, a, 5, color=colr)
    for j in range(3):
        c.drawRect(skia.Rect(x + (-55 + j * 40) * s, y - 60 * s, x + (-25 + j * 40) * s, y - 10 * s), P(colr, a, stroke=3))
    c.drawCircle(x, y + 22 * s, 16 * s, P(colr, a, stroke=4))
