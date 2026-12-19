"""Inside Out ep04 drawing kit: a generic flying-wing stealth bomber, radar, heat and contrails, blueprint style.

The bomber is a simplified flying wing with the public outline proportions of the B-2 (172 ft span, 69 ft long,
17 ft tall, four buried engines). No markings, no interior detail beyond what is public. Numbers drawn on screen come
from the sources listed in meta.json.
"""
import math
import random

import skia
from engine import *
from scenekit import *
from bp import *

BLUE = '#5fb4ff'
GREEN = '#39d27a'
RED = '#ff5a4f'
HOT = '#ffd9a0'
DARK = '#041a33'
NIGHT0, NIGHT1 = '#051a33', '#020b18'


def glow(c, pth, a=1.0, fill_a=0.30, w=4, color=OR):
    """bp.glow with a lighter fill (a heavy orange fill over navy reads as grey-brown)."""
    if a <= 0:
        return
    c.drawPath(pth, P(color, 0.45 * a, stroke=w * 4, blur=14))
    c.drawPath(pth, P(color, min(fill_a, 0.10) * a))
    c.drawPath(pth, P(color, a, stroke=w))


def zp(st, a=0.03, d=6.0):
    return 1.0 + a * eio(min(st, d) / d)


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


def radio(c, x, y, t, who, quote, a=1.0, size=52):
    """crewmate line: a pill with a headset icon, level bars and the quote."""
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
    text(c, quote, hx + 70, y + 46, size, 'black', WH, a, align='left')


def ray(c, t, quote, a=1.0, y=740, size=52):
    radio(c, 960, y, t, 'RAY · MISSION COMMANDER', quote, a, size)


# ======================================================================= the bomber, top view (feet, y up, nose +y)
def _sym(right):
    """right half from nose to tail centre -> closed outline (right side then mirrored left side)."""
    left = [(-x, y) for (x, y) in reversed(right[1:-1])]
    return right + left


B2_RIGHT = [(0, 34.5), (86, -21.0), (85.0, -23.4), (58, -33.5), (32, -19.0), (0, -34.5)]
B2_TOP = _sym(B2_RIGHT)
B2_EDGES = [((0, 34.5), (86, -21.0)), ((85.0, -23.4), (58, -33.5)), ((32, -19.0), (0, -34.5)),
            ((58, -33.5), (32, -19.0))]
ENG_X = [14.0, 20.0]           # engine centre lines (each side)
ENG_Y = (12.5, -6.5)          # front / back of each engine
INLET = (17.0, 15.5, 7.0)     # inlet centre x, y, half-width (top surface)
BAYS = [(-6.5, -1.0, 9.0, -6.0), (1.0, 6.5, 9.0, -6.0)]     # x0, x1, y0, y1
EXH = (17.0, -9.0, 6.5)      # exhaust slot centre x, y, half-width
COCKPIT = [(-4.5, 27.5), (4.5, 27.5), (3.4, 24.0), (-3.4, 24.0)]


def _tp(x, y, s):
    return lambda q: (x + q[0] * s, y - q[1] * s)


def b2_top(c, x, y, s, rot=0.0, a=1.0, w=4, color=LB, fill=HULLF, hi=None, xray=0.0, t=0.0, edges=0.0,
           bays_open=0.0, exhaust=0.0, inlet_flow=0.0):
    """top view. s = px per foot, rot degrees (0 = nose up). hi = dict of part -> 0..1 glow:
    'body', 'engines', 'inlets', 'bays', 'exhaust', 'cockpit', 'skin'."""
    if a <= 0:
        return
    hi = hi or {}
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    T = _tp(0, 0, s)
    body = poly([T(q) for q in B2_TOP])
    c.drawPath(body, P(fill, 0.96 * a))
    if hi.get('skin', 0) > 0:
        c.save()
        c.clipPath(body, doAntiAlias=True)
        k = hi['skin']
        for i in range(-60, 60):
            xx = i * 3.0 * s
            c.drawLine(xx - 80 * s, -60 * s, xx + 80 * s, 60 * s, P(OR, 0.22 * a * k, stroke=max(1.5, s * 0.5)))
        c.restore()
        glow(c, body, k * a, 0.18, w)
    if hi.get('body', 0) > 0:
        glow(c, body, hi['body'] * a, 0.25, w)
    c.drawPath(body, P(color, a, stroke=w))
    # centre body / cockpit hump line
    hump = poly([T((-7.5, 31.0)), T((-11.0, 10)), T((-9.0, -26.0)), T((0, -31.5)), T((9.0, -26.0)), T((11.0, 10)),
                 T((7.5, 31.0))], False)
    c.drawPath(hump, P(color, 0.45 * a, stroke=max(1.5, w * 0.6)))
    ck = poly([T(q) for q in COCKPIT])
    c.drawPath(ck, P(LB, 0.25 * a))
    if hi.get('cockpit', 0) > 0:
        glow(c, ck, hi['cockpit'] * a, 0.5, w)
    c.drawPath(ck, P(color, a, stroke=max(1.5, w * 0.7)))
    # inlets (top surface, jagged lips) both sides
    for sg in (-1, 1):
        ix, iy, hw = INLET
        lip = [(sg * (ix - hw), iy - 1.5), (sg * (ix - hw * 0.5), iy + 0.6), (sg * ix, iy - 0.9), (sg * (ix + hw * 0.5), iy + 0.6),
               (sg * (ix + hw), iy - 1.5), (sg * (ix + hw * 0.7), iy - 3.2), (sg * (ix - hw * 0.7), iy - 3.2)]
        ip = poly([T(q) for q in lip])
        c.drawPath(ip, P(DARK, 0.9 * a))
        if hi.get('inlets', 0) > 0:
            glow(c, ip, hi['inlets'] * a, 0.45, w)
        c.drawPath(ip, P(color, a, stroke=max(1.5, w * 0.7)))
        if inlet_flow > 0:
            for j in range(3):
                fx = sg * (ix - hw * 0.6 + j * hw * 0.6)
                flow(c, [T((fx, iy + 14)), T((fx, iy + 1))], t, BLUE, speed=90, gap=36, size=max(6, s * 1.6),
                     a=inlet_flow * a, width=max(2, s * 0.5))
        # exhaust trench
        ex, ey, ew = EXH
        tr = poly([T((sg * (ex - ew), ey)), T((sg * (ex + ew), ey)), T((sg * (ex + ew * 1.35), ey - 9.5)),
                   T((sg * (ex - ew * 1.35), ey - 9.5))])
        c.drawPath(tr, P(DARK, 0.75 * a))
        if hi.get('exhaust', 0) > 0:
            glow(c, tr, hi['exhaust'] * a, 0.4, w)
        c.drawPath(tr, P(color, 0.8 * a, stroke=max(1.5, w * 0.6)))
        if exhaust > 0:
            for j in range(5):
                f = ((t * 1.3 + j / 5.0) % 1.0)
                yy = ey - 1 - f * 14
                spread = ew * (1.0 + f * 0.8)
                c.drawLine(*T((sg * (ex - spread), yy)), *T((sg * (ex + spread), yy)),
                           P(mix(OR, LB, f), exhaust * a * (1 - f) * 0.8, stroke=max(2, s * 0.8)))
    # buried engines (x-ray)
    if xray > 0 or hi.get('engines', 0) > 0:
        ka = max(xray, hi.get('engines', 0))
        for sg in (-1, 1):
            for ex_ in ENG_X:
                ep = skia.Path()
                ep.addRoundRect(skia.Rect(*T((sg * ex_ - 2.4, ENG_Y[0])), *T((sg * ex_ + 2.4, ENG_Y[1]))), 2 * s, 2 * s)
                if hi.get('engines', 0) > 0:
                    glow(c, ep, hi['engines'] * a, 0.4, w)
                c.drawPath(ep, P(OR if hi.get('engines', 0) > 0.5 else LB, ka * a, stroke=max(1.5, w * 0.7)))
                # S-duct from inlet to engine face
                d = poly([T((sg * INLET[0], INLET[1] - 3)), T((sg * (INLET[0] * 0.5 + ex_ * 0.5), ENG_Y[0] + 3)),
                          T((sg * ex_, ENG_Y[0]))], False)
                c.drawPath(d, P(BLUE, 0.6 * ka * a, stroke=max(1.5, w * 0.6)))
    # weapons bays
    if xray > 0 or hi.get('bays', 0) > 0 or bays_open > 0:
        for (x0, x1, y0, y1) in BAYS:
            bp_ = skia.Path()
            bp_.addRect(skia.Rect(*T((x0, y0)), *T((x1, y1))))
            if hi.get('bays', 0) > 0:
                glow(c, bp_, hi['bays'] * a, 0.35, w)
            c.drawPath(bp_, P(LB, max(xray, hi.get('bays', 0), bays_open) * a, stroke=max(1.5, w * 0.6)))
    if edges > 0:
        for (p0, p1) in B2_EDGES:
            for sg in (-1, 1):
                q0, q1 = (sg * p0[0], p0[1]), (sg * p1[0], p1[1])
                c.drawLine(*T(q0), *T(q1), P(OR, edges * a, stroke=w * 1.6))
                c.drawLine(*T(q0), *T(q1), P(OR, edges * a * 0.5, stroke=w * 5, blur=8))
    c.restore()


def b2_pt(x, y, s, q, rot=0.0):
    """screen position of plane point q (feet) for b2_top(x, y, s, rot)."""
    r = math.radians(rot)
    px, py = q[0] * s, -q[1] * s
    return (x + px * math.cos(r) - py * math.sin(r), y + px * math.sin(r) + py * math.cos(r))


# ======================================================================= side view (nose right), feet
B2_SIDE_TOP = [(0, 0.0), (10, 1.2), (22, 2.6), (32, 4.6), (40, 6.4), (47, 7.0), (54, 6.4), (61, 4.2), (66, 2.0), (69, 0.4)]
B2_SIDE_BOT = [(69, 0.4), (67, -0.6), (60, -1.6), (46, -2.2), (30, -2.0), (14, -1.2), (0, 0.0)]


def b2_side(c, x, y, s, rot=0.0, a=1.0, w=4, color=LB, fill=HULLF, gear=0.0, hi=0.0, inner=0.0, t=0.0):
    """side profile, nose right. (x,y) = tail tip. rot degrees (+ = nose down)."""
    if a <= 0:
        return
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    T = lambda q: (q[0] * s, -q[1] * s)
    if gear > 0:
        for gx in (14.0, 50.0):
            gl = 9.5 * gear
            c.drawLine(gx * s, 1 * s, gx * s, gl * s, P(color, a, stroke=w))
            c.drawCircle(gx * s, (gl + 1.2) * s, 1.6 * s, P(fill, a))
            c.drawCircle(gx * s, (gl + 1.2) * s, 1.6 * s, P(color, a, stroke=w * 0.8))
    pth = poly([T(q) for q in B2_SIDE_TOP + B2_SIDE_BOT[1:]])
    c.drawPath(pth, P(fill, 0.97 * a))
    if hi > 0:
        glow(c, pth, hi * a, 0.3, w)
    c.drawPath(pth, P(color, a, stroke=w))
    win = poly([T((55.5, 6.0)), T((60.5, 4.3)), T((58.0, 3.6)), T((54.5, 4.9))])
    c.drawPath(win, P(LB, 0.3 * a))
    c.drawPath(win, P(color, a, stroke=w * 0.6))
    if inner > 0:
        ep = skia.Path()
        ep.addRoundRect(skia.Rect(*T((22, 2.4)), *T((44, -0.8))), 1.2 * s, 1.2 * s)
        c.drawPath(ep, P(OR, inner * a, stroke=w * 0.8))
        duct = poly([T((47, 6.4)), T((44, 3.0)), T((44, 1.6))], False)
        c.drawPath(duct, P(BLUE, inner * a, stroke=w * 0.8))
    c.restore()


def b2_front(c, x, y, s, a=1.0, w=4, color=LB, fill=HULLF, hi=0.0, flash=None):
    """head-on view. (x,y) = centre. Thin blade with a low hump; no tail."""
    if a <= 0:
        return
    T = lambda q: (x + q[0] * s, y - q[1] * s)
    top = [(-86, -2.0), (-40, 0.4), (-14, 2.4), (-7, 5.6), (0, 6.8), (7, 5.6), (14, 2.4), (40, 0.4), (86, -2.0)]
    bot = [(86, -2.0), (40, -1.4), (10, -2.6), (0, -2.8), (-10, -2.6), (-40, -1.4)]
    pth = poly([T(q) for q in top + bot])
    c.drawPath(pth, P(fill, 0.97 * a))
    if hi > 0:
        glow(c, pth, hi * a, 0.3, w)
    c.drawPath(pth, P(color, a, stroke=w))
    for sg in (-1, 1):
        c.drawLine(*T((sg * 6.5, 3.6)), *T((sg * 20, 1.6)), P(color, 0.5 * a, stroke=w * 0.6))
    if flash:
        for (fx, fy, k) in flash:
            c.drawCircle(*T((fx, fy)), 10 + 30 * k, P(OR, 0.5 * k * a, blur=12))


# ======================================================================= ordinary airliner-style jet with a tail (contrast)
def tail_jet_side(c, x, y, s, a=1.0, w=4, color=LB, fill=HULLF, hi_corner=0.0):
    """generic jet side view with a tall fin (nose right). (x,y) = tail end of fuselage centre."""
    if a <= 0:
        return
    T = lambda q: (x + q[0] * s, y - q[1] * s)
    body = [(0, 1.5), (8, 3.6), (60, 3.8), (68, 2.8), (72, 0.6), (70, -1.6), (60, -2.4), (10, -2.2), (2, -0.2)]
    fin = [(2, 2.0), (-2, 13.5), (4, 13.5), (14, 3.6)]
    p1 = poly([T(q) for q in body])
    p2 = poly([T(q) for q in fin])
    c.drawPath(p1, P(fill, 0.96 * a))
    c.drawPath(p2, P(fill, 0.96 * a))
    c.drawPath(p1, P(color, a, stroke=w))
    c.drawPath(p2, P(color, a, stroke=w))
    if hi_corner > 0:
        cx, cy = T((9, 3.7))
        c.drawCircle(cx, cy, 14 * s / 8 + 18, P(OR, 0.45 * hi_corner * a, blur=10))
        cr = poly([T((4, 10)), T((9, 3.7)), T((22, 3.8))], False)
        c.drawPath(cr, P(OR, hi_corner * a, stroke=w * 1.6))


def tail_jet_front(c, x, y, s, a=1.0, w=4, color=LB, fill=HULLF, hi=0.0):
    T = lambda q: (x + q[0] * s, y - q[1] * s)
    c.drawLine(*T((-50, 0)), *T((50, 0)), P(color, a, stroke=w * 1.6))
    fus = skia.Path()
    fus.addCircle(*T((0, 0)), 6 * s)
    c.drawPath(fus, P(fill, a))
    c.drawPath(fus, P(color, a, stroke=w))
    fin = poly([T((-1.2, 5)), T((-0.6, 20)), T((0.6, 20)), T((1.2, 5))])
    c.drawPath(fin, P(fill, a))
    c.drawPath(fin, P(OR if hi > 0.5 else color, a, stroke=w))
    for sg in (-1, 1):
        e = skia.Path()
        e.addCircle(*T((sg * 18, -4)), 3 * s)
        c.drawPath(e, P(fill, a))
        c.drawPath(e, P(OR if hi > 0.5 else color, a, stroke=w))
    if hi > 0:
        for (fx, fy) in ((0, 0), (0, 12), (18, -4), (-18, -4)):
            c.drawCircle(*T((fx, fy)), 24 + 10 * hi, P(OR, 0.4 * hi * a, blur=12))


# ======================================================================= radar
def radar_site(c, x, y, s, t, a=1.0, spin=0.6, w=4, color=LB, hi=0.0):
    """ground radar: lattice tower with a rotating dish on top. (x,y) = foot of the tower, s = scale (1 = 300 px tall)."""
    if a <= 0:
        return
    h = 300 * s
    bw = 90 * s
    c.drawLine(x - bw, y, x - bw * 0.35, y - h * 0.72, P(color, a, stroke=w))
    c.drawLine(x + bw, y, x + bw * 0.35, y - h * 0.72, P(color, a, stroke=w))
    for k in range(4):
        f0, f1 = k / 4.0, (k + 1) / 4.0
        xa0, xa1 = lerp(x - bw, x - bw * 0.35, f0), lerp(x - bw, x - bw * 0.35, f1)
        xb0, xb1 = lerp(x + bw, x + bw * 0.35, f0), lerp(x + bw, x + bw * 0.35, f1)
        y0, y1 = y - h * 0.72 * f0, y - h * 0.72 * f1
        c.drawLine(xa0, y0, xb1, y1, P(color, 0.6 * a, stroke=w * 0.6))
        c.drawLine(xb0, y0, xa1, y1, P(color, 0.6 * a, stroke=w * 0.6))
        c.drawLine(xa1, y1, xb1, y1, P(color, 0.6 * a, stroke=w * 0.6))
    # dish: an ellipse whose width follows the rotation
    ph = t * spin * 2 * math.pi
    ww = 110 * s * (0.25 + 0.75 * abs(math.cos(ph)))
    cy = y - h * 0.86
    dish = skia.Path()
    dish.addOval(skia.Rect(x - ww, cy - 46 * s, x + ww, cy + 46 * s))
    c.drawPath(dish, P(HULLF, a))
    if hi > 0:
        glow(c, dish, hi * a, 0.4, w)
    c.drawPath(dish, P(OR if hi > 0.5 else color, a, stroke=w))
    c.drawLine(x, cy + 30 * s, x, y - h * 0.72, P(color, a, stroke=w))
    c.drawCircle(x, cy, 8 * s, P(OR, a))


def pulse_arc(c, x, y, r, ang, spread, a=1.0, color=OR, w=6):
    """arc of a radio pulse centred at (x,y), radius r, pointing at ang (degrees), +-spread/2."""
    if a <= 0 or r <= 0:
        return
    p = skia.Path()
    p.addArc(skia.Rect(x - r, y - r, x + r, y + r), ang - spread / 2, spread)
    c.drawPath(p, P(color, a, stroke=w))


def pulses(c, x, y, t, ang, spread, rmax, n=4, speed=0.7, a=1.0, color=OR, w=6, phase=0.0):
    for j in range(n):
        f = ((t * speed + j / n + phase) % 1.0)
        pulse_arc(c, x, y, 40 + f * rmax, ang, spread * (0.6 + 0.4 * f), a * (1 - f) ** 0.7, color, w)


def scope(c, x, y, r, t, blips=(), a=1.0, sweep=0.5, label=None):
    """round radar screen with a sweeping line. blips = [(angle_deg, dist 0..1, strength 0..1)]."""
    if a <= 0:
        return
    c.drawCircle(x, y, r * 1.05, P(BG1, 0.96 * a))
    c.drawCircle(x, y, r, P('#082b1c', 0.9 * a))
    for k in (0.33, 0.66, 1.0):
        c.drawCircle(x, y, r * k, P(GREEN, 0.35 * a, stroke=2))
    c.drawLine(x - r, y, x + r, y, P(GREEN, 0.25 * a, stroke=2))
    c.drawLine(x, y - r, x, y + r, P(GREEN, 0.25 * a, stroke=2))
    sw = (t * sweep * 360) % 360
    for k in range(18):
        an = math.radians(sw - k * 2.2)
        c.drawLine(x, y, x + math.cos(an) * r, y + math.sin(an) * r, P(GREEN, a * 0.5 * (1 - k / 18.0), stroke=5))
    for (ang, d, st_) in blips:
        if st_ <= 0:
            continue
        age = ((sw - ang) % 360) / 360.0
        bx, by = x + math.cos(math.radians(ang)) * d * r, y + math.sin(math.radians(ang)) * d * r
        rr = 4 + 20 * st_
        c.drawCircle(bx, by, rr * 1.8, P(GREEN, a * (1 - age) * 0.5 * st_, blur=8))
        c.drawCircle(bx, by, rr, P('#b6ffcf', a * (1 - age * 0.8) * min(1, st_ * 1.4)))
    c.drawCircle(x, y, r * 1.05, P(LB, a, stroke=5))
    if label:
        text(c, label, x, y + r + 70, 40, 'black', WH, a)


# ======================================================================= small props
def thermos(c, x, y, s, level=1.0, a=1.0, tilt=0.0, steam=0.0, t=0.0):
    if a <= 0:
        return
    c.save()
    c.translate(x, y)
    c.rotate(tilt)
    rrect(c, -40 * s, -170 * s, 40 * s, 0, 18 * s, P(HULLF, a))
    if level > 0:
        c.save()
        c.clipRect(skia.Rect(-40 * s, -160 * s * level, 40 * s, 0))
        rrect(c, -36 * s, -166 * s, 36 * s, -4 * s, 14 * s, P(OR, 0.35 * a))
        c.restore()
    rrect(c, -40 * s, -170 * s, 40 * s, 0, 18 * s, P(LB, a, stroke=4))
    rrect(c, -30 * s, -200 * s, 30 * s, -170 * s, 8 * s, P(HULLF, a))
    rrect(c, -30 * s, -200 * s, 30 * s, -170 * s, 8 * s, P(LB, a, stroke=4))
    c.drawLine(-40 * s, -120 * s, 40 * s, -120 * s, P(LB2, a, stroke=3))
    c.restore()
    if steam > 0:
        for j in range(3):
            p = skia.Path()
            x0 = x + (j - 1) * 18 * s
            for k in range(14):
                yy = y - 210 * s - k * 8 * s
                xx = x0 + 8 * s * math.sin(k * 0.7 - t * 5 + j)
                if k == 0:
                    p.moveTo(xx, yy)
                else:
                    p.lineTo(xx, yy)
            c.drawPath(p, P(WH, steam * a * 0.5, stroke=4))


def flashlight(c, x, y, s, ang, a=1.0, beam=1.0, length=600):
    if a <= 0:
        return
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    if beam > 0:
        bp_ = poly([(60 * s, -22 * s), (60 * s + length, -110 * s), (60 * s + length, 110 * s), (60 * s, 22 * s)])
        c.drawPath(bp_, P('#fff3c4', 0.18 * beam * a))
    rrect(c, -90 * s, -18 * s, 40 * s, 18 * s, 6 * s, P(HULLF, a))
    rrect(c, -90 * s, -18 * s, 40 * s, 18 * s, 6 * s, P(LB, a, stroke=4))
    c.drawPath(poly([(40 * s, -18 * s), (64 * s, -30 * s), (64 * s, 30 * s), (40 * s, 18 * s)]), P(LB, a, stroke=4))
    c.restore()


def ray_line(c, pts, u, color='#fff3c4', a=1.0, w=6):
    """light/radar ray drawn progressively along pts with an arrowhead at the tip."""
    if u <= 0 or a <= 0:
        return
    seg = []
    tot = 0.0
    for p0, p1 in zip(pts[:-1], pts[1:]):
        L = math.hypot(p1[0] - p0[0], p1[1] - p0[1])
        seg.append((p0, p1, L))
        tot += L
    lim = tot * clamp(u)
    pth = skia.Path()
    pth.moveTo(*pts[0])
    acc = 0.0
    tip = pts[0]
    ang = 0.0
    for p0, p1, L in seg:
        ang = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
        if acc + L <= lim:
            pth.lineTo(*p1)
            tip = p1
        else:
            f = (lim - acc) / max(L, 1e-6)
            tip = (lerp(p0[0], p1[0], f), lerp(p0[1], p1[1], f))
            pth.lineTo(*tip)
            break
        acc += L
    c.drawPath(pth, P(color, 0.35 * a, stroke=w * 3, blur=6))
    c.drawPath(pth, P(color, a, stroke=w))
    arrowhead(c, tip[0], tip[1], ang, w * 3.2, color, a)


def night_sky(c, t, a=1.0, seed=3):
    vgrad(c, [NIGHT0, NIGHT1])
    twinkles(c, t, 60, seed, 0.7 * a)


def contrail(c, pts, t, u=1.0, a=1.0, width=26, seed=4):
    """puffy white trail along pts (oldest first), drawn up to fraction u."""
    if a <= 0 or u <= 0 or len(pts) < 2:
        return
    n = max(2, min(len(pts), int(len(pts) * clamp(u))))
    rnd = random.Random(seed)
    for i in range(n):
        x, y = pts[i]
        age = (n - i) / float(len(pts))
        r = width * (0.6 + 1.4 * age) + 4 * math.sin(i * 1.7 + t * 0.6)
        x += rnd.uniform(-1, 1) * 6 * age
        y += rnd.uniform(-1, 1) * 6 * age
        c.drawCircle(x, y, r, P(WH, a * (0.10 + 0.25 * (1 - age * 0.6)), blur=r * 0.5))


def cloud_blob(c, x, y, s, a=1.0):
    for (dx, dy, r) in ((0, 0, 60), (55, 12, 48), (-55, 14, 46), (25, -28, 44), (-25, -22, 40)):
        c.drawCircle(x + dx * s, y + dy * s, r * s, P(LB, 0.10 * a))
        c.drawCircle(x + dx * s, y + dy * s, r * s, P(LB, 0.30 * a, stroke=2))


def turbofan_cut(c, x, y, s, t, spin=1.0, a=1.0, w=4, hi=0.0, heat=0.0):
    """side cutaway of a turbofan (air flows left to right). (x,y) = engine centre; s = px per ft (engine ~ 12 ft)."""
    if a <= 0:
        return
    T = lambda q: (x + q[0] * s, y - q[1] * s)
    nac = poly([T((-6.5, 2.4)), T((-4, 2.6)), T((4, 2.4)), T((6.5, 1.6)), T((6.5, -1.6)), T((4, -2.4)), T((-4, -2.6)),
                T((-6.5, -2.4))])
    c.drawPath(nac, P(HULLF, 0.95 * a))
    if hi > 0:
        glow(c, nac, hi * a, 0.2, w)
    c.drawPath(nac, P(LB, a, stroke=w))
    # fan disc (blades glinting)
    fx = -5.2
    for j in range(9):
        ph = (j / 9.0 + t * spin * 2.0) % 1.0
        yy = math.cos(ph * 2 * math.pi) * 2.2
        br = 0.4 + 0.6 * abs(math.sin(ph * 2 * math.pi))
        c.drawLine(*T((fx - 0.4, 0)), *T((fx + 0.4, yy)), P(LB if hi < 0.5 else OR, a * br, stroke=w * 0.8))
    c.drawLine(*T((fx, 2.3)), *T((fx, -2.3)), P(LB2, 0.5 * a, stroke=2))
    # compressor stages
    for k in range(7):
        xx = -3.6 + k * 0.55
        hh = 1.6 - k * 0.12
        c.drawLine(*T((xx, hh)), *T((xx, -hh)), P(LB2, 0.8 * a, stroke=w * 0.6))
    comb = skia.Path()
    comb.addRect(skia.Rect(*T((0.4, 1.1)), *T((2.2, -1.1))))
    c.drawPath(comb, P(OR, (0.3 + 0.5 * heat) * a))
    c.drawPath(comb, P(OR, a, stroke=w * 0.7))
    for k in range(3):
        xx = 2.8 + k * 0.6
        c.drawLine(*T((xx, 1.2)), *T((xx, -1.2)), P(OR, 0.8 * a, stroke=w * 0.6))
    c.drawLine(*T((-6, 0)), *T((5, 0)), P(LB, 0.6 * a, stroke=w * 0.6))


def heat_view(c, x0, y0, x1, y1, a=1.0):
    """frame for a thermal-camera picture (false colour)."""
    rrect(c, x0, y0, x1, y1, 18, P('#0a0610', 0.95 * a))
    rrect(c, x0, y0, x1, y1, 18, P(LB, a, stroke=4))
    text(c, 'HEAT CAMERA (ILLUSTRATION)', x0 + 24, y0 + 44, 30, 'black', LB, a, align='left')


def hot_blob(c, x, y, rx, ry, k, a=1.0):
    """false-colour heat spot: white core, yellow, red, purple edge."""
    if a <= 0 or k <= 0:
        return
    for (f, colr, al) in ((1.0, '#4a1a7a', 0.55), (0.75, '#d0303a', 0.7), (0.5, '#ffb020', 0.85), (0.25, '#fff6d0', 1.0)):
        c.drawOval(skia.Rect(x - rx * f, y - ry * f, x + rx * f, y + ry * f), P(colr, al * k * a, blur=max(rx, ry) * 0.25 * f + 2))


def panel_hex(c, x, y, r, a=1.0, color=LB, w=3, hi=0.0, rot=0.0):
    pts = [(x + r * math.cos(math.radians(rot + 60 * k)), y + r * math.sin(math.radians(rot + 60 * k))) for k in range(6)]
    pth = poly(pts)
    c.drawPath(pth, P(HULLF, 0.9 * a))
    if hi > 0:
        glow(c, pth, hi * a, 0.3, w)
    c.drawPath(pth, P(color, a, stroke=w))


def toolbox_icon(c, kind, x, y, s, a=1.0, colr=LB):
    if a <= 0:
        return
    if kind == 'gun':      # paint gun
        rrect(c, x - 60 * s, y - 30 * s, x + 40 * s, y + 10 * s, 10 * s, P(colr, a, stroke=5))
        c.drawLine(x + 40 * s, y - 10 * s, x + 80 * s, y - 10 * s, P(colr, a, stroke=6))
        c.drawLine(x - 30 * s, y + 10 * s, x - 40 * s, y + 80 * s, P(colr, a, stroke=10))
        rrect(c, x - 40 * s, y - 80 * s, x - 5 * s, y - 30 * s, 6 * s, P(colr, a, stroke=5))
        for j in range(4):
            c.drawCircle(x + 95 * s + j * 14 * s, y - 10 * s + (j % 2) * 10 * s - 5 * s, 4 * s, P(OR, a))
    elif kind == 'sander':
        rrect(c, x - 70 * s, y - 10 * s, x + 70 * s, y + 30 * s, 8 * s, P(colr, a, stroke=5))
        c.drawPath(poly([(x - 50 * s, y - 10 * s), (x - 30 * s, y - 60 * s), (x + 40 * s, y - 60 * s), (x + 55 * s, y - 10 * s)]),
                   P(colr, a, stroke=5))
        c.drawLine(x - 70 * s, y + 40 * s, x + 70 * s, y + 40 * s, P(OR, a, stroke=5))
    elif kind == 'blade':
        c.drawPath(poly([(x - 70 * s, y - 25 * s), (x + 70 * s, y - 25 * s), (x + 50 * s, y + 25 * s), (x - 50 * s, y + 25 * s)]),
                   P(colr, a, stroke=5))
        rrect(c, x - 20 * s, y - 8 * s, x + 20 * s, y + 8 * s, 6 * s, P(colr, a, stroke=4))
        c.drawLine(x - 70 * s, y - 25 * s, x + 70 * s, y - 25 * s, P(OR, a, stroke=6))


def tanker_side(c, x, y, s, a=1.0, w=4, boom=1.0):
    """generic tanker jet side view (nose right) with a refuelling boom hanging back-down. (x,y) = tail of fuselage."""
    tail_jet_side(c, x, y, s, a, w)
    if boom > 0:
        bx, by = x + 6 * s, y + 2.2 * s
        ex, ey = bx - 18 * s * boom, by + 11 * s * boom
        c.drawLine(bx, by, ex, ey, P(LB, a, stroke=w * 1.3))
        c.drawCircle(ex, ey, 4 + s * 0.3, P(OR, a))


def b21_top(c, x, y, s, rot=0.0, a=1.0, w=4, color=LB, fill=HULLF, hi=0.0):
    """a generic smaller flying wing, shown only as a silhouette (public outline is a two-point trailing edge)."""
    if a <= 0:
        return
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    T = _tp(0, 0, s)
    right = [(0, 30.0), (66, -14.0), (64.5, -16.6), (36, -28.0), (16, -14.5), (0, -22.0)]
    pth = poly([T(q) for q in _sym(right)])
    c.drawPath(pth, P(fill, 0.96 * a))
    if hi > 0:
        glow(c, pth, hi * a, 0.25, w)
    c.drawPath(pth, P(color, a, stroke=w))
    c.restore()


def us_map_arc(c, x0, y0, x1, y1, u, a=1.0, lift=180, color=OR, w=6):
    """dashed great-circle style arc between two points, drawn up to u."""
    if u <= 0 or a <= 0:
        return
    mx, my = (x0 + x1) / 2, min(y0, y1) - lift
    pts = []
    n = 60
    for i in range(n + 1):
        f = i / float(n)
        xx = (1 - f) ** 2 * x0 + 2 * (1 - f) * f * mx + f * f * x1
        yy = (1 - f) ** 2 * y0 + 2 * (1 - f) * f * my + f * f * y1
        pts.append((xx, yy))
    m = max(2, int(len(pts) * clamp(u)))
    for i in range(0, m - 1, 2):
        c.drawLine(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], P(color, a, stroke=w))
    return pts[m - 1]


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


