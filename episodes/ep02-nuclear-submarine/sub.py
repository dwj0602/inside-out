"""Inside Out ep02 - submarine drawings (blueprint style). Side elevation in feet, bow to the right.

Frame F (from bp.py) maps feet -> px: F(x, y) with x = 0 at the stern tip, x = 377 at the bow, y = 0 on the axis.
Layout is a simplified, public-level Virginia-class arrangement: sonar in the bow, ballast tanks fore and aft,
operations compartment (3 decks) under the sail, reactor compartment amidships, engine room aft, one shaft.
"""
import math
import random

import skia
from engine import *
from scenekit import *
from bp import *

WATER = '#3d8fe0'
AIRC = '#e8f4ff'
RED = '#ff5a4f'
GREEN = '#5fe08a'
DARK = '#020c1c'

LEN = 377.0
R = 17.0
SAIL = (250.0, 300.0, 38.0)     # rear x, front x (at base, with fillet), top y
MASTS = (262.0, 276.0)
TANK_F = (322.0, 345.0)
TANK_A = (66.0, 100.0)
PH = (100.0, 322.0)             # pressure hull ends (bulkheads)
REACT = (160.0, 202.0)
ENGINE = (100.0, 160.0)
OPS = (202.0, 322.0)
DECKS = (6.0, -5.0)


def zp(st, a=0.03, d=6.0):
    return 1.0 + a * eio(min(st, d) / d)


def tp(p, fx, fy, z):
    return ((p[0] - fx) * z + fx, (p[1] - fy) * z + fy)


def sub_frame(L=1500, cx=960, cy=540):
    """frame with the hull's middle (x = 188.5) at (cx, cy) and the whole length L px."""
    k = L / LEN
    return Frame(cx - 188.5 * k, cy, k)


def hull_path(F):
    p = skia.Path()
    p.moveTo(*F(14, 5))
    p.cubicTo(*F(30, 9.5), *F(70, 17), *F(112, 17))
    p.lineTo(*F(338, 17))
    p.cubicTo(*F(362, 17), *F(377, 10), *F(377, 0))
    p.cubicTo(*F(377, -10), *F(362, -17), *F(338, -17))
    p.lineTo(*F(112, -17))
    p.cubicTo(*F(70, -17), *F(30, -9.5), *F(14, -5))
    p.close()
    return p


def sail_path(F):
    x0, x1, top = SAIL
    p = skia.Path()
    p.moveTo(*F(x0, 16.5))
    p.lineTo(*F(x0 + 1, top - 2))
    p.quadTo(*F(x0 + 1, top), *F(x0 + 4, top))
    p.lineTo(*F(x1 - 16, top))
    p.cubicTo(*F(x1 - 10, top), *F(x1 - 10, 24), *F(x1, 16.5))
    p.close()
    return p


def fin_paths(F):
    up = F.path([(22, 6.5), (40, 11.5), (38, 25), (25, 25)])
    dn = F.path([(22, -6.5), (40, -11.5), (38, -25), (25, -25)])
    return up, dn


def plane_path(F, x0, x1, y, ang, th=1.2):
    """horizontal plane seen from the side, pivot at its front third, ang in degrees (+ = trailing edge down)."""
    px = x0 + (x1 - x0) * 0.62
    a = math.radians(ang)
    pts = []
    for (xx, yy) in ((x0, y + th * 0.3), (x1, y + th), (x1, y - th), (x0, y - th * 0.3)):
        dx, dy = xx - px, yy - y
        rx = dx * math.cos(a) - dy * math.sin(a)
        ry = dx * math.sin(a) + dy * math.cos(a)
        pts.append((px + rx, y + ry))
    return F.path(pts)


def duct_paths(F):
    top = F.path([(0, 8.2), (17, 10.2), (17, 7.6), (1.5, 6.4)])
    bot = F.path([(0, -8.2), (17, -10.2), (17, -7.6), (1.5, -6.4)])
    return top, bot


def tank_rect(F, xs, fill=0.0):
    """ballast tank region clipped to the hull."""
    p = skia.Path()
    p.addRect(F.rect(xs[0], -17, xs[1], 17))
    return p


def _hatch(c, F, xs, a):
    pth = skia.Path()
    for yy in range(-16, 17, 4):
        pth.moveTo(*F(xs[0], yy))
        pth.lineTo(*F(xs[1], yy))
    c.drawPath(pth, P(LB2, 0.25 * a, stroke=1.2))


def sub_side(c, F, t=0.0, a=1.0, inner=1.0, hi=None, tanks=(0.0, 0.0), masts=(0.0, 0.0), bow_pl=0.0, st_pl=0.0,
             spin=1.0, w=4, people=0.0, ctrl_old=0.0, food=0.0, sonar_lit=None, side_lit=None, glow_all=0.0,
             air_flow=0.0, fill_a=0.92, outline_only=False):
    """Virginia-class style side elevation. hi: dict(part -> 0..1) for orange highlights.
    parts: hull, tanks, trim, reactor, engine, shaft, prop, sonar, sides, sail, masts, control, berth, o2, planes"""
    if a <= 0:
        return
    hi = hi or {}
    H_ = lambda k: hi.get(k, 0.0) + glow_all
    hull = hull_path(F)
    sail = sail_path(F)
    fu, fd = fin_paths(F)
    dt, db = duct_paths(F)
    # appendages behind the hull outline
    for pth in (fu, fd):
        art(c, pth, a, w * 0.8, fill=HULLF, fill_a=fill_a)
    bp_ = plane_path(F, 18, 44, 0, st_pl, 1.4)
    art(c, bp_, a, w * 0.7, fill=HULLF, fill_a=fill_a)
    # masts (drawn before the sail so they slide out of it)
    for i, (mx, mv) in enumerate(zip(MASTS, masts)):
        if mv > 0:
            top = SAIL[2] + 2 + 22 * eout(clamp(mv))
            mp = F.path([(mx - 1.1, SAIL[2] - 4), (mx + 1.1, SAIL[2] - 4), (mx + 1.1, top), (mx - 1.1, top)])
            art(c, mp, a, w * 0.6, fill=HULLF)
            head = F.path([(mx - 2.2, top), (mx + 2.2, top), (mx + 2.0, top + 4.5), (mx - 2.0, top + 4.5)])
            if H_('masts') > 0:
                glow(c, head, H_('masts') * a, 0.4, w * 0.6)
                glow(c, mp, H_('masts') * a, 0.2, w * 0.5)
            else:
                art(c, head, a, w * 0.6)
            cx_, cy_ = F(mx + 1.2, top + 2.6)
            c.drawCircle(cx_, cy_, max(2.0, 0.9 * F.k), P(OR if i == 0 else '#ff3d8b', a))
    art(c, hull, a, w, fill=HULLF, fill_a=fill_a)
    if outline_only:
        art(c, sail, a, w, fill=HULLF, fill_a=fill_a)
        return
    if H_('hull') > 0:
        glow(c, hull, H_('hull') * a, 0.18, w)
    # ---- inside
    ia = inner * a
    if ia > 0:
        c.save()
        c.clipPath(hull, doAntiAlias=True)
        # ballast tanks
        for key, xs, lvl in (('f', TANK_F, tanks[0]), ('a', TANK_A, tanks[1])):
            rp = tank_rect(F, xs)
            c.drawPath(rp, P(BG1, 0.55 * ia))
            _hatch(c, F, xs, ia)
            if lvl > 0.003:
                yl = -17 + 34 * clamp(lvl)
                c.save()
                c.clipRect(F.rect(xs[0], -17, xs[1], yl))
                c.drawPath(rp, P(WATER, 0.75 * ia))
                c.restore()
                # wavy surface
                pw = skia.Path()
                x0p, ylp = F(xs[0], yl)
                x1p, _ = F(xs[1], yl)
                pw.moveTo(x0p, ylp)
                xx = x0p
                while xx < x1p:
                    xx = min(x1p, xx + 8)
                    pw.lineTo(xx, ylp + 2.5 * math.sin(xx * 0.08 + t * 6))
                c.drawPath(pw, P(WH, 0.7 * ia, stroke=2))
            if H_('tanks') > 0:
                glow(c, rp, H_('tanks') * ia, 0.12, 3)
        # pressure hull bulkheads
        for xb in PH:
            c.drawLine(*F(xb, -17), *F(xb, 17), P(LB, 0.85 * ia, stroke=3))
        # decks in the operations compartment
        for yy in DECKS:
            c.drawLine(*F(OPS[0], yy), *F(PH[1], yy), P(LB2, 0.6 * ia, stroke=1.8))
        c.drawLine(*F(ENGINE[0], -10), *F(ENGINE[1], -10), P(LB2, 0.45 * ia, stroke=1.5))
        c.drawLine(*F(REACT[0], -17), *F(REACT[0], 17), P(LB2, 0.7 * ia, stroke=2))
        c.drawLine(*F(REACT[1], -17), *F(REACT[1], 17), P(LB2, 0.7 * ia, stroke=2))
        # frames (ribs)
        ribs = skia.Path()
        for xx in range(106, 320, 12):
            ribs.moveTo(*F(xx, 17))
            ribs.lineTo(*F(xx, 15.5))
            ribs.moveTo(*F(xx, -17))
            ribs.lineTo(*F(xx, -15.5))
        c.drawPath(ribs, P(LB2, 0.5 * ia, stroke=1.4))
        # control room (middle deck under the sail) + old position ghost
        cr = F.rpath(248, DECKS[1], 300, DECKS[0])
        c.drawPath(cr, P(BG1, 0.4 * ia))
        c.drawPath(cr, P(LB2, 0.8 * ia, stroke=1.8))
        if H_('control') > 0:
            glow(c, cr, H_('control') * ia, 0.25, 3)
        for i in range(4):
            sx = 254 + i * 11
            c.drawRect(F.rect(sx, -1, sx + 7, 3), P(LB, 0.55 * ia, stroke=1.2))
        if ctrl_old > 0:
            og = F.rpath(252, DECKS[0], 296, 15.5)
            pg = P(LB, 0.8 * ctrl_old * ia, stroke=2.5)
            pg.setPathEffect(skia.DashPathEffect.Make([10, 8], 0))
            c.drawPath(og, pg)
        # berthing (bunks) forward, lower deck
        bv = H_('berth')
        for row in range(2):
            for i in range(6):
                bx = 302 + i * 3.2
                by = -9 - row * 3.6
                c.drawRect(F.rect(bx, by, bx + 2.6, by + 1.2), P(OR if bv > 0.5 else LB2, (0.6 + 0.4 * bv) * ia))
        for i in range(8):
            bx = 206 + i * 5
            c.drawRect(F.rect(bx, 9, bx + 4, 10.4), P(OR if bv > 0.5 else LB2, (0.5 + 0.5 * bv) * ia))
        # oxygen generator + scrubber (lower deck)
        ov = H_('o2')
        for (ox0, ox1) in ((214, 228), (232, 244)):
            op = F.rpath(ox0, -15, ox1, -7)
            c.drawPath(op, P(LB2, 0.8 * ia, stroke=1.6))
            if ov > 0:
                glow(c, op, ov * ia, 0.3, 3)
        # food stores (fills every spare space)
        if food > 0:
            rnd = random.Random(42)
            spots = []
            for x0f, x1f, y0f, y1f in ((206, 246, -15.5, -6), (250, 298, -15.5, -6), (204, 246, -4, 4.5), (300, 320, -4, 4)):
                for xx in range(int(x0f), int(x1f) - 2, 3):
                    for yy in range(int(y0f), int(y1f) - 1, 2):
                        spots.append((xx, yy))
            rnd.shuffle(spots)
            n = int(len(spots) * clamp(food))
            for (xx, yy) in spots[:n]:
                c.drawRect(F.rect(xx + 0.3, yy + 0.3, xx + 2.6, yy + 1.7), P(OR, 0.85 * ia))
        # reactor compartment
        rv = H_('reactor')
        vx, vy = (REACT[0] + REACT[1]) / 2 - 4, -1
        vr = F.rect(vx - 6, vy - 11, vx + 6, vy + 11)
        vp = skia.Path()
        vp.addRRect(skia.RRect.MakeRectXY(vr, 5 * F.k, 5 * F.k))
        c.drawPath(vp, P(BG1, 0.7 * ia))
        c.drawPath(vp, P(LB, 0.9 * ia, stroke=2))
        core = F.rpath(vx - 3.6, vy - 6, vx + 3.6, vy + 5)
        if rv > 0:
            pulse = 0.85 + 0.15 * math.sin(t * 4)
            glow(c, vp, rv * ia * pulse, 0.2, 3)
            c.drawPath(core, P(OR, 0.85 * rv * ia * pulse))
            c.drawCircle(*F(vx, vy), 9 * F.k, P(OR, 0.25 * rv * ia, blur=12))
        else:
            c.drawPath(core, P(LB2, 0.7 * ia, stroke=1.5))
        sg = F.rpath(vx + 9, -12, vx + 14, 10)
        c.drawPath(sg, P(LB2, 0.85 * ia, stroke=1.8))
        if rv > 0:
            glow(c, sg, 0.6 * rv * ia, 0.15, 2)
        # engine room: turbines, generators, reduction gear
        ev = H_('engine')
        for (tx0, tx1, ty0, ty1) in ((118, 150, -6, 8), (124, 146, -15, -9)):
            tpth = F.rpath(tx0, ty0, tx1, ty1)
            c.drawPath(tpth, P(BG1, 0.6 * ia))
            c.drawPath(tpth, P(LB2, 0.85 * ia, stroke=1.8))
            if ev > 0:
                glow(c, tpth, ev * ia, 0.25, 3)
            cx_, cy_ = F((tx0 + tx1) / 2, (ty0 + ty1) / 2)
            rr = (ty1 - ty0) * F.k * 0.36
            c.drawCircle(cx_, cy_, rr, P(LB2, 0.8 * ia, stroke=1.4))
            for kb in range(5):
                an = t * 7 * spin + kb * 2 * math.pi / 5
                c.drawLine(cx_, cy_, cx_ + math.cos(an) * rr, cy_ + math.sin(an) * rr, P(LB2, 0.8 * ia, stroke=1.3))
        gb = F.rpath(106, -5, 116, 5)
        c.drawPath(gb, P(LB2, 0.85 * ia, stroke=1.8))
        # shaft
        sv = H_('shaft')
        p0, p1 = F(116, 0), F(4, 0)
        c.drawLine(*p0, *p1, P(LB, 0.9 * ia, stroke=max(2.5, 1.1 * F.k)))
        if sv > 0:
            c.drawLine(*p0, *p1, P(OR, 0.45 * sv * ia, stroke=10, blur=6))
            c.drawLine(*p0, *p1, P(OR, sv * ia, stroke=max(3, 1.1 * F.k)))
            L_ = abs(p1[0] - p0[0])
            n = max(1, int(L_ / 26))
            for kk in range(n):
                f = ((kk + t * 3 * spin) % n) / n
                c.drawCircle(lerp(p0[0], p1[0], f), p0[1], 3.2, P('#fff3e0', sv * ia * 0.9))
        # sonar in the bow: arcs of hydrophones
        snv = H_('sonar')
        for j, rr_ in enumerate((10, 13.5)):
            for kk in range(-6, 7):
                an = kk * 0.2
                hx, hy = 377 - 25 + rr_ * math.cos(an), rr_ * math.sin(an)
                lit = 0.0
                if sonar_lit is not None:
                    lit = clamp(sonar_lit(kk, j))
                col_ = OR if (snv > 0.5 or lit > 0.3) else LB2
                c.drawCircle(*F(hx, hy), max(1.6, 0.55 * F.k), P(col_, (0.7 + 0.3 * max(snv, lit)) * ia))
                if lit > 0.05:
                    c.drawCircle(*F(hx, hy), max(3, 1.3 * F.k), P(OR, 0.45 * lit * ia, blur=4))
        # people
        if people > 0:
            pts = _crew_pts()
            n = int(len(pts) * clamp(people))
            for (px, py) in pts[:n]:
                x_, y_ = F(px, py)
                s_ = max(1.0, 0.42 * F.k)
                c.drawCircle(x_, y_ - 2.6 * s_, 0.95 * s_, P(WH, 0.92 * ia))
                c.drawRect(skia.Rect(x_ - 0.8 * s_, y_ - 1.5 * s_, x_ + 0.8 * s_, y_ + 0.9 * s_), P(WH, 0.92 * ia))
        # air flow loop
        if air_flow > 0:
            loop = [F(*q) for q in ((206, 12), (318, 12), (318, -2), (206, -2), (206, -12), (318, -12))]
            flow(c, loop, t, color=AIRC, a=air_flow * ia, speed=120, gap=55, size=11, width=3, base_a=0.25)
        c.restore()
    # sail on top of everything inside
    art(c, sail, a, w, fill=HULLF, fill_a=fill_a)
    if H_('sail') > 0:
        glow(c, sail, H_('sail') * a, 0.25, w)
    # bow plane (retracted into the hull's lower bow)
    pl = plane_path(F, 326, 342, -7.5, bow_pl, 1.1)
    art(c, pl, a, w * 0.6, fill=HULLF)
    pv = H_('planes')
    if pv > 0:
        glow(c, pl, pv * a, 0.5, w * 0.6)
        glow(c, bp_, pv * a, 0.5, w * 0.6)
    # side arrays (short dashes along the hull's flank)
    sdv = H_('sides')
    for i in range(3):
        x0s = 150 + i * 55
        lit = clamp(side_lit(i)) if side_lit is not None else 0.0
        v = max(sdv, lit)
        c.drawLine(*F(x0s, -12.5), *F(x0s + 34, -12.5), P(OR if v > 0.3 else LB2, (0.55 + 0.45 * v) * a, stroke=max(3, 1.0 * F.k)))
        if v > 0.05:
            c.drawLine(*F(x0s, -12.5), *F(x0s + 34, -12.5), P(OR, 0.5 * v * a, stroke=10, blur=6))
    # propulsor duct
    for pth in (dt, db):
        art(c, pth, a, w * 0.8, fill=HULLF, fill_a=fill_a)
        if H_('prop') > 0:
            glow(c, pth, H_('prop') * a, 0.4, w * 0.8)
    hb = F.path([(3, 3.2), (14, 4.8), (14, -4.8), (3, -3.2)])
    art(c, hb, a, w * 0.6, fill=HULLF)


_CREW = []


def _crew_pts():
    if not _CREW:
        rnd = random.Random(145)
        zones = [(206, 318, 8.5), (206, 246, -3.5), (302, 318, -3.5), (206, 318, -14.8), (106, 156, 2.0)]
        while len(_CREW) < 145:
            x0, x1, y = rnd.choice(zones)
            x = rnd.uniform(x0, x1)
            if 248 < x < 300 and y == -3.5:
                continue
            _CREW.append((x, y + rnd.uniform(-0.3, 0.3)))
    return _CREW


# ---------------------------------------------------------------- sea, depth, ice
def sea_fill(c, y_surf, t, a=1.0, deep=None, x0=-600, x1=2600, y1=2400, wave=6):
    p = skia.Path()
    p.moveTo(x0, y_surf)
    xx = x0
    while xx <= x1:
        p.lineTo(xx, y_surf + wave * math.sin(xx * 0.02 + t * 2.0))
        xx += 20
    p.lineTo(x1, y1)
    p.lineTo(x0, y1)
    p.close()
    c.drawPath(p, P(SEA, 0.55 * a))
    if deep:
        c.drawRect(skia.Rect(x0, y_surf, x1, y1), P(shader=lin(0, y_surf, 0, y_surf + deep, [(DARK, 0.0), (DARK, 0.85)])))
    q = skia.Path()
    xx = x0
    q.moveTo(xx, y_surf)
    while xx <= x1:
        q.lineTo(xx, y_surf + wave * math.sin(xx * 0.02 + t * 2.0))
        xx += 20
    c.drawPath(q, P(LB, 0.8 * a, stroke=2.5))


def ice_sheet(c, y_bot, t, a=1.0, crack=0.0, cx=960, x0=-200, x1=2200, thick=70, seed=3, open_w=0.0):
    """jagged ice from y_bot-thick to y_bot. crack 0..1 grows cracks from (cx, y_bot); open_w = px gap opened."""
    rnd = random.Random(seed)
    top = y_bot - thick
    jag = []
    xx = x0
    while xx <= x1:
        jag.append((xx, y_bot + rnd.uniform(-10, 14)))
        xx += 46
    gl, gr = cx - open_w / 2, cx + open_w / 2
    if open_w < 1:
        parts = [[(x0, top)] + jag + [(x1, top)]]
    else:
        parts = [[(x0, top)] + [q for q in jag if q[0] < gl] + [(gl, y_bot), (gl, top)],
                 [(gr, top), (gr, y_bot)] + [q for q in jag if q[0] > gr] + [(x1, top)]]
    for pts in parts:
        if len(pts) < 3:
            continue
        pth = poly(pts)
        c.drawPath(pth, P('#d9ecff', 0.18 * a))
        c.drawPath(pth, P(WH, 0.85 * a, stroke=3))
    # snow line on top
    c.drawLine(x0, top, gl, top, P(WH, 0.9 * a, stroke=4))
    c.drawLine(gr, top, x1, top, P(WH, 0.9 * a, stroke=4))
    if crack > 0:
        rc = random.Random(seed + 9)
        for k in range(7):
            ang = -math.pi / 2 + rc.uniform(-1.3, 1.3)
            L = (60 + rc.uniform(0, 160)) * eout(clamp(crack * 1.4 - k * 0.06))
            px, py = cx, y_bot
            pth = skia.Path()
            pth.moveTo(px, py)
            n = 5
            for i in range(1, n + 1):
                f = i / n
                px2 = cx + math.cos(ang) * L * f * 1.6 + rc.uniform(-8, 8)
                py2 = y_bot + math.sin(ang) * L * f * 0.45 + rc.uniform(-4, 4)
                pth.lineTo(px2, max(top, py2))
            c.drawPath(pth, P(WH, 0.9 * a, stroke=2.5))


def depth_ruler(c, x, y0, y1, maxft, ticks, a=1.0, label_every=200, side='left', color=LB):
    """vertical ruler: y0 = 0 ft, y1 = maxft."""
    if a <= 0:
        return
    c.drawLine(x, y0, x, y1, P(color, a, stroke=3))
    ft = 0
    while ft <= maxft + 0.1:
        y = lerp(y0, y1, ft / maxft)
        big = ft % label_every == 0
        c.drawLine(x - (16 if big else 8), y, x + (16 if big else 8), y, P(color, a, stroke=2.5 if big else 1.5))
        if big:
            text(c, '%d FT' % ft, x + (-26 if side == 'left' else 26), y + 10, 28, 'black', color, a,
                 align='right' if side == 'left' else 'left')
        ft += ticks


def press_arrows(c, cx, cy, r, t, a=1.0, n=16, L=70, color=OR, pulse=1.0, w=6, rx=None, ry=None):
    """arrows pointing inward at an ellipse (rx, ry) or circle r."""
    if a <= 0:
        return
    rx = rx or r
    ry = ry or r
    for i in range(n):
        an = i * 2 * math.pi / n
        ph = 0.5 + 0.5 * math.sin(t * 4 - i * 0.6)
        Ld = L * (0.8 + 0.2 * ph * pulse)
        ex, ey = cx + math.cos(an) * (rx + 14), cy + math.sin(an) * (ry + 14)
        sx, sy = cx + math.cos(an) * (rx + 14 + Ld), cy + math.sin(an) * (ry + 14 + Ld)
        c.drawLine(sx, sy, ex + math.cos(an) * 14, ey + math.sin(an) * 14, P(color, a, stroke=w))
        arrowhead(c, ex, ey, an + math.pi, 18, color, a)


def tag(c, s, x, y, size=40, a=1.0, color=OR, fg=None):
    if a <= 0:
        return
    w = tw(s, size, 'black')
    rrect(c, x - w / 2 - 18, y - size * 0.95, x + w / 2 + 18, y + size * 0.35, 10, P(BG1, 0.88 * a))
    rrect(c, x - w / 2 - 18, y - size * 0.95, x + w / 2 + 18, y + size * 0.35, 10, P(color, a, stroke=3))
    text(c, s, x, y, size, 'black', fg or color, a)


def big(c, s, x, y, size=120, color=WH, a=1.0, pop_k=None):
    if a <= 0:
        return
    if pop_k is not None:
        c.save()
        c.translate(x, y)
        c.scale(pop_k, pop_k)
        text(c, s, 0, 0, size, 'anton', color, a, shadow=0.4)
        c.restore()
    else:
        text(c, s, x, y, size, 'anton', color, a, shadow=0.4)


def redact(c, x, y, w, h, u, s='CLASSIFIED', size=40):
    if u <= 0:
        return
    ww = w * eout(clamp(u / 0.5))
    rrect(c, x - ww / 2, y - h / 2, x + ww / 2, y + h / 2, 6, P('#000000', 0.92))
    k = clamp((u - 0.4) / 0.3)
    if k > 0:
        text(c, s, x, y + size * 0.36, size, 'anton', RED, k)


def bubbles(c, x, y, t, n=8, spread=40, rise=160, a=1.0, seed=1, size=7, color=WH, speed=1.0):
    rnd = random.Random(seed)
    for i in range(n):
        ph = (t * speed * (0.8 + 0.4 * rnd.random()) + rnd.random()) % 1.0
        bx = x + rnd.uniform(-spread, spread) + 6 * math.sin(ph * 9 + i)
        by = y - rise * ph
        c.drawCircle(bx, by, size * (0.6 + 0.6 * ph), P(color, a * (1 - ph) * 0.8, stroke=2.2))


def sound_rings(c, x, y, t, a=1.0, n=4, rmax=260, speed=0.6, color=WH, w=3, arc=None, seed=0):
    """expanding rings (or arcs: (start_deg, sweep_deg))."""
    for i in range(n):
        ph = (t * speed + i / n + seed * 0.13) % 1.0
        r = 10 + rmax * ph
        al = a * (1 - ph) * 0.9
        if al <= 0.01:
            continue
        if arc:
            rect = skia.Rect(x - r, y - r, x + r, y + r)
            c.drawArc(rect, arc[0], arc[1], False, P(color, al, stroke=w))
        else:
            c.drawCircle(x, y, r, P(color, al, stroke=w))


def ship_side(c, x, y, s=1.0, a=1.0, color=LB, fill=HULLF):
    """generic cargo ship on the surface line y (waterline), bow to the right."""
    if a <= 0:
        return
    hull = poly([(x - 160 * s, y - 34 * s), (x + 170 * s, y - 34 * s), (x + 150 * s, y + 10 * s), (x - 150 * s, y + 10 * s)])
    art(c, hull, a, 3, color, fill)
    house = poly([(x - 140 * s, y - 34 * s), (x - 140 * s, y - 80 * s), (x - 92 * s, y - 80 * s), (x - 92 * s, y - 34 * s)])
    art(c, house, a, 3, color, fill)
    for i in range(5):
        bx = x - 80 * s + i * 46 * s
        c.drawRect(skia.Rect(bx, y - 62 * s, bx + 40 * s, y - 34 * s), P(color, 0.8 * a, stroke=2))
    c.drawLine(x - 116 * s, y - 80 * s, x - 116 * s, y - 104 * s, P(color, a, stroke=3))


def whale(c, x, y, s=1.0, a=1.0, color=LB, fill=HULLF, flip=False, t=0.0):
    if a <= 0:
        return
    c.save()
    c.translate(x, y)
    if flip:
        c.scale(-1, 1)
    p = skia.Path()
    p.moveTo(120 * s, 0)
    p.cubicTo(120 * s, -40 * s, 40 * s, -52 * s, -20 * s, -40 * s)
    p.cubicTo(-70 * s, -30 * s, -110 * s, -12 * s, -150 * s, -4 * s)
    tail = 10 * math.sin(t * 2.5)
    p.lineTo(-190 * s, -30 * s + tail * s)
    p.lineTo(-178 * s, 0 + tail * 0.4 * s)
    p.lineTo(-192 * s, 26 * s + tail * s)
    p.lineTo(-150 * s, 6 * s)
    p.cubicTo(-100 * s, 22 * s, -20 * s, 34 * s, 40 * s, 30 * s)
    p.cubicTo(90 * s, 26 * s, 120 * s, 20 * s, 120 * s, 0)
    p.close()
    art(c, p, a, 3, color, fill)
    c.drawLine(60 * s, 14 * s, 100 * s, 8 * s, P(color, 0.7 * a, stroke=2))
    c.drawCircle(78 * s, -6 * s, 3.5 * s, P(color, a))
    fin = poly([(10 * s, 24 * s), (-10 * s, 52 * s), (-28 * s, 50 * s), (-14 * s, 26 * s)])
    art(c, fin, a, 2.5, color, fill)
    c.restore()


def elephant(c, x, y, s=1.0, a=1.0, color=LB, fill=HULLF):
    """simple side-view elephant standing on y (feet), facing right. Body about 200*s wide."""
    if a <= 0:
        return
    p = skia.Path()
    p.moveTo(x - 90 * s, y - 70 * s)
    p.cubicTo(x - 100 * s, y - 150 * s, x - 20 * s, y - 175 * s, x + 50 * s, y - 160 * s)
    p.cubicTo(x + 95 * s, y - 175 * s, x + 130 * s, y - 140 * s, x + 118 * s, y - 100 * s)
    p.cubicTo(x + 126 * s, y - 70 * s, x + 132 * s, y - 40 * s, x + 140 * s, y - 20 * s)
    p.lineTo(x + 126 * s, y - 18 * s)
    p.cubicTo(x + 116 * s, y - 40 * s, x + 108 * s, y - 64 * s, x + 96 * s, y - 80 * s)
    p.lineTo(x + 86 * s, y - 80 * s)
    p.lineTo(x + 86 * s, y)
    p.lineTo(x + 56 * s, y)
    p.lineTo(x + 56 * s, y - 60 * s)
    p.lineTo(x - 40 * s, y - 60 * s)
    p.lineTo(x - 40 * s, y)
    p.lineTo(x - 70 * s, y)
    p.lineTo(x - 72 * s, y - 52 * s)
    p.cubicTo(x - 84 * s, y - 56 * s, x - 90 * s, y - 62 * s, x - 90 * s, y - 70 * s)
    p.close()
    art(c, p, a, 3, color, fill)
    ear = skia.Path()
    ear.moveTo(x + 62 * s, y - 150 * s)
    ear.cubicTo(x + 30 * s, y - 150 * s, x + 26 * s, y - 92 * s, x + 66 * s, y - 92 * s)
    c.drawPath(ear, P(color, a, stroke=3))
    c.drawCircle(x + 98 * s, y - 128 * s, 4 * s, P(color, a))
    c.drawLine(x - 90 * s, y - 100 * s, x - 108 * s, y - 70 * s, P(color, a, stroke=3))


def gamepad(c, x, y, s=1.0, a=1.0, color=WH, fill=HULLF, glow_a=0.0, t=0.0):
    """generic game controller outline (no brand marks)."""
    if a <= 0:
        return
    p = skia.Path()
    p.moveTo(x - 150 * s, y - 40 * s)
    p.cubicTo(x - 120 * s, y - 70 * s, x - 60 * s, y - 64 * s, x - 40 * s, y - 50 * s)
    p.lineTo(x + 40 * s, y - 50 * s)
    p.cubicTo(x + 60 * s, y - 64 * s, x + 120 * s, y - 70 * s, x + 150 * s, y - 40 * s)
    p.cubicTo(x + 190 * s, y + 20 * s, x + 200 * s, y + 110 * s, x + 150 * s, y + 120 * s)
    p.cubicTo(x + 110 * s, y + 130 * s, x + 90 * s, y + 60 * s, x + 60 * s, y + 50 * s)
    p.lineTo(x - 60 * s, y + 50 * s)
    p.cubicTo(x - 90 * s, y + 60 * s, x - 110 * s, y + 130 * s, x - 150 * s, y + 120 * s)
    p.cubicTo(x - 200 * s, y + 110 * s, x - 190 * s, y + 20 * s, x - 150 * s, y - 40 * s)
    p.close()
    if glow_a > 0:
        glow(c, p, glow_a * a, 0.2, 4)
    art(c, p, a, 4, color, fill)
    # sticks
    for (sx, sy) in ((-95, -2), (45, 35)):
        c.drawCircle(x + sx * s, y + sy * s, 22 * s, P(color, a, stroke=3))
        c.drawCircle(x + sx * s + 5 * s * math.sin(t * 3), y + sy * s + 4 * s * math.cos(t * 2), 11 * s, P(color, a))
    # d-pad
    c.drawRect(skia.Rect(x - 55 * s, y + 28 * s, x - 35 * s, y + 52 * s), P(color, a, stroke=2.5))
    c.drawRect(skia.Rect(x - 57 * s, y + 30 * s, x - 33 * s, y + 50 * s), P(color, a, stroke=2.5))
    # buttons
    for (bx, by) in ((100, -20), (120, 0), (80, 0), (100, 20)):
        c.drawCircle(x + bx * s, y + by * s, 9 * s, P(color, a, stroke=2.5))


def bunk(c, x, y, w=260, h=60, a=1.0, warm=0.0, color=LB):
    r = skia.Rect(x, y, x + w, y + h)
    if warm > 0:
        c.drawRect(r, P(OR, 0.35 * warm * a, blur=10))
    c.drawRect(r, P(HULLF, 0.9 * a))
    c.drawRect(r, P(color, a, stroke=3))
    c.drawRect(skia.Rect(x + 8, y + h - 18, x + w - 8, y + h - 6), P(color, 0.6 * a, stroke=2))
    c.drawRect(skia.Rect(x + 10, y + h - 34, x + 56, y + h - 18), P(color, 0.6 * a, stroke=2))


def lying(c, x, y, L=220, a=1.0, color=GRAY_L):
    """a faceless gray person lying down (head left). (x, y) = head centre."""
    if a <= 0:
        return
    c.drawCircle(x, y, L * 0.055, P(color, a))
    rrect(c, x + L * 0.07, y - L * 0.04, x + L * 0.6, y + L * 0.05, L * 0.035, P(color, a))
    rrect(c, x + L * 0.58, y - L * 0.02, x + L * 0.97, y + L * 0.045, L * 0.025, P(color, a))
    # blanket
    rrect(c, x + L * 0.2, y - L * 0.005, x + L * 0.92, y + L * 0.065, L * 0.02, P('#7f8fab', 0.95 * a))
    c.drawLine(x + L * 0.2, y + L * 0.005, x + L * 0.92, y + L * 0.005, P(WH, 0.5 * a, stroke=2))


def f1_car(c, x, y, s=1.0, a=1.0, color=LB, fill=HULLF, hi=0.0, t=0.0):
    """generic open-wheel race car, side view, nose right; (x, y) = ground under the middle."""
    if a <= 0:
        return
    body = poly([(x - 230 * s, y - 50 * s), (x - 150 * s, y - 58 * s), (x - 60 * s, y - 80 * s), (x - 20 * s, y - 92 * s),
                 (x + 20 * s, y - 82 * s), (x + 60 * s, y - 60 * s), (x + 240 * s, y - 40 * s), (x + 250 * s, y - 28 * s),
                 (x + 60 * s, y - 24 * s), (x - 230 * s, y - 22 * s)])
    art(c, body, a, 3.5, color, fill)
    wing = poly([(x - 260 * s, y - 110 * s), (x - 205 * s, y - 110 * s), (x - 205 * s, y - 78 * s), (x - 260 * s, y - 78 * s)])
    art(c, wing, a, 3, color, fill)
    c.drawLine(x - 232 * s, y - 78 * s, x - 226 * s, y - 52 * s, P(color, a, stroke=3))
    c.drawLine(x + 220 * s, y - 18 * s, x + 280 * s, y - 18 * s, P(color, a, stroke=4))
    eng = poly([(x - 140 * s, y - 56 * s), (x - 40 * s, y - 70 * s), (x - 40 * s, y - 30 * s), (x - 140 * s, y - 28 * s)])
    if hi > 0:
        glow(c, eng, hi * a, 0.35, 3)
    else:
        c.drawPath(eng, P(color, 0.6 * a, stroke=2))
    c.drawCircle(x - 5 * s, y - 100 * s, 14 * s, P(color, a, stroke=3))
    for wx in (x - 170 * s, x + 150 * s):
        c.drawCircle(wx, y - 34 * s, 34 * s, P(fill, a))
        c.drawCircle(wx, y - 34 * s, 34 * s, P(color, a, stroke=4))
        c.drawCircle(wx, y - 34 * s, 14 * s, P(color, a, stroke=2.5))
        an = t * 12
        c.drawLine(wx, y - 34 * s, wx + 14 * s * math.cos(an), y - 34 * s + 14 * s * math.sin(an), P(color, a, stroke=2.5))
