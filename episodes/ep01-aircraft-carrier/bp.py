"""Blueprint toolkit for Inside Out ep01 (aircraft carrier): background, labels, flow arrows and the carrier drawings."""
import math
import random

import skia
from engine import *
from scenekit import *

BG0, BG1 = '#0b3a6e', '#062546'
LB = '#cfe8ff'      # main line art
LB2 = '#86b2df'     # secondary lines
OR = '#FF8A1F'      # accent
WH = '#ffffff'
HULLF = '#0f3d70'   # object fill (slightly lighter than the paper)
SEA = '#031a35'

# ---------------------------------------------------------------- paper
_G = {}


def _grid():
    if 'g' not in _G:
        mi, ma = skia.Path(), skia.Path()
        for x in range(-2000, 4000, 40):
            pth = ma if x % 200 == 0 else mi
            pth.moveTo(x, -1600)
            pth.lineTo(x, 2800)
        for y in range(-1600, 2800, 40):
            pth = ma if y % 200 == 0 else mi
            pth.moveTo(-2000, y)
            pth.lineTo(4000, y)
        _G['g'] = (mi, ma)
    return _G['g']


def paper(c):
    vgrad(c, [BG0, BG1])
    c.drawRect(skia.Rect(0, 0, W, H), P(shader=rad(960, 420, 1100, [('#2a64a3', 0.28), ('#2a64a3', 0.0)])))


def grid(c, a=1.0):
    mi, ma = _grid()
    c.drawPath(mi, P(WH, 0.05 * a, stroke=1))
    c.drawPath(ma, P(WH, 0.11 * a, stroke=1.4))


def bp_open(c, fx=960, fy=540, z=1.0, ox=0.0, oy=0.0, grid_a=1.0):
    paper(c)
    c.save()
    cam(c, fx, fy, z, ox, oy)
    grid(c, grid_a)


def bp_close(c, vig=0.42):
    c.restore()
    vignette(c, vig)


# ---------------------------------------------------------------- text and marks
def lab(c, s, x, y, size=28, color=LB, a=1.0, align='left', f='black'):
    if a > 0:
        text(c, s, x, y, size, f, color, clamp(a), align=align)


def callout(c, px, py, lx, ly, s, u, color=WH, size=28, sub=None, sub_col=LB):
    """dot at (px,py), leader to (lx,ly), underline + label. u = 0..1 progress."""
    if u <= 0:
        return
    e = eout(clamp(u / 0.6))
    c.drawCircle(px, py, 6, P(color, e))
    c.drawCircle(px, py, 13, P(color, 0.45 * e, stroke=2))
    mx, my = lerp(px, lx, e), lerp(py, ly, e)
    c.drawLine(px, py, mx, my, P(color, 0.9, stroke=2.5))
    k = clamp((u - 0.45) / 0.4)
    if k > 0:
        w = max(tw(s, size, 'black'), tw(sub, size * 0.72, 'bold') if sub else 0)
        right = lx >= px
        ux = lx + (w + 18) * (1 if right else -1)
        c.drawLine(lx, ly, lerp(lx, ux, eout(k)), ly, P(color, 0.9, stroke=2.5))
        tx = lx + (9 if right else -9)
        al = 'left' if right else 'right'
        text(c, s, tx, ly - 12, size, 'black', color, k, align=al)
        if sub:
            text(c, sub, tx, ly + size * 0.95, size * 0.72, 'bold', sub_col, k, align=al)


def dim_h(c, x0, x1, y, s, u=1.0, color=WH, size=34, below=False, tick=18):
    """horizontal dimension line with end ticks, growing from the centre."""
    if u <= 0:
        return
    e = eout(clamp(u))
    xm = (x0 + x1) / 2
    a0, a1 = lerp(xm, x0, e), lerp(xm, x1, e)
    c.drawLine(a0, y, a1, y, P(color, 0.95, stroke=3))
    for xx, sg in ((a0, 1), (a1, -1)):
        c.drawLine(xx, y - tick, xx, y + tick, P(color, 0.95, stroke=3))
        pth = skia.Path()
        pth.moveTo(xx, y)
        pth.lineTo(xx + sg * 18, y - 8)
        pth.lineTo(xx + sg * 18, y + 8)
        pth.close()
        c.drawPath(pth, P(color, 0.95))
    k = clamp((u - 0.5) / 0.4)
    if k > 0:
        w = tw(s, size, 'black')
        ty = y + size * 1.25 if below else y - 14
        if not below:
            rrect(c, xm - w / 2 - 12, y - size - 8, xm + w / 2 + 12, y - 2, 6, P(BG1, 0.85 * k))
        text(c, s, xm, ty, size, 'black', color, k)


def dim_v(c, x, y0, y1, s, u=1.0, color=WH, size=34, left=False, tick=18):
    if u <= 0:
        return
    e = eout(clamp(u))
    ym = (y0 + y1) / 2
    a0, a1 = lerp(ym, y0, e), lerp(ym, y1, e)
    c.drawLine(x, a0, x, a1, P(color, 0.95, stroke=3))
    for yy, sg in ((a0, 1), (a1, -1)):
        c.drawLine(x - tick, yy, x + tick, yy, P(color, 0.95, stroke=3))
        pth = skia.Path()
        pth.moveTo(x, yy)
        pth.lineTo(x - 8, yy + sg * 18)
        pth.lineTo(x + 8, yy + sg * 18)
        pth.close()
        c.drawPath(pth, P(color, 0.95))
    k = clamp((u - 0.5) / 0.4)
    if k > 0:
        text(c, s, x + (-24 if left else 24), ym + size * 0.35, size, 'black', color, k, align='right' if left else 'left')


def counter(c, s, x, y, size=120, color=OR, a=1.0, label=None, lsize=30, align='center', lcol=WH):
    if a <= 0:
        return
    text(c, s, x, y, size, 'anton', color, clamp(a), align=align, shadow=0.35)
    if label:
        text(c, label, x, y + lsize * 1.45, lsize, 'black', lcol, clamp(a), align=align)


def fmt(v):
    return '{:,}'.format(int(round(v)))


def poly(pts, close=True):
    p = skia.Path()
    p.moveTo(*pts[0])
    for q in pts[1:]:
        p.lineTo(*q)
    if close:
        p.close()
    return p


def glow(c, pth, a=1.0, fill_a=0.30, w=4, color=OR):
    if a <= 0:
        return
    c.drawPath(pth, P(color, 0.45 * a, blur=16))
    c.drawPath(pth, P(color, fill_a * a))
    c.drawPath(pth, P(color, a, stroke=w))


def art(c, pth, a=1.0, w=4, color=LB, fill=HULLF, fill_a=0.9):
    if a <= 0:
        return
    if fill:
        c.drawPath(pth, P(fill, fill_a * a))
    c.drawPath(pth, P(color, a, stroke=w))


def arrowhead(c, x, y, ang, size=14, color=OR, a=1.0):
    ca, sa = math.cos(ang), math.sin(ang)
    pth = skia.Path()
    pth.moveTo(x + ca * size, y + sa * size)
    pth.lineTo(x - ca * size * 0.7 - sa * size * 0.75, y - sa * size * 0.7 + ca * size * 0.75)
    pth.lineTo(x - ca * size * 0.3, y - sa * size * 0.3)
    pth.lineTo(x - ca * size * 0.7 + sa * size * 0.75, y - sa * size * 0.7 - ca * size * 0.75)
    pth.close()
    c.drawPath(pth, P(color, a))


def flow(c, pts, t, color=OR, speed=140, gap=70, size=13, a=1.0, width=4, base_a=0.35, u=1.0):
    """polyline with arrowheads travelling along it. u = how much of the line is drawn (0..1)."""
    if a <= 0 or u <= 0:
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
    for p0, p1, L in seg:
        if acc + L <= lim:
            pth.lineTo(*p1)
        else:
            f = (lim - acc) / max(L, 1e-6)
            pth.lineTo(lerp(p0[0], p1[0], f), lerp(p0[1], p1[1], f))
            break
        acc += L
    c.drawPath(pth, P(color, base_a * a, stroke=width, cap='round'))
    s = (t * speed) % gap
    while s < lim:
        acc = 0.0
        for p0, p1, L in seg:
            if s <= acc + L:
                f = (s - acc) / max(L, 1e-6)
                x, y = lerp(p0[0], p1[0], f), lerp(p0[1], p1[1], f)
                ang = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
                fade = clamp(s / 30) * clamp((lim - s) / 30)
                arrowhead(c, x, y, ang, size, color, a * fade)
                break
            acc += L
        s += gap


def bolt(c, x0, y0, x1, y1, t, color=OR, a=1.0, seed=1, w=4):
    rnd = random.Random(seed + int(t * 12))
    pts = [(x0, y0)]
    n = 6
    for i in range(1, n):
        f = i / n
        jx = rnd.uniform(-1, 1) * 14
        pts.append((lerp(x0, x1, f) + jx, lerp(y0, y1, f) + rnd.uniform(-1, 1) * 14))
    pts.append((x1, y1))
    pth = poly(pts, False)
    c.drawPath(pth, P(color, 0.5 * a, stroke=w * 3, blur=6))
    c.drawPath(pth, P('#fff3e0', a, stroke=w * 0.7))


def scale_person(c, x, y, h, a=1.0, pose=None, flip=False):
    person(c, x, y, h, pose=pose, alpha=a, band=False, flip=flip)


# ---------------------------------------------------------------- coordinate frame (feet -> screen)
class Frame:
    def __init__(self, X, Y, k):
        self.X, self.Y, self.k = X, Y, k

    def __call__(self, x, y):
        return (self.X + x * self.k, self.Y - y * self.k)

    def path(self, pts, close=True):
        return poly([self(*q) for q in pts], close)

    def rect(self, x0, y0, x1, y1):
        a, b = self(x0, y0)
        cc, d = self(x1, y1)
        return skia.Rect(min(a, cc), min(b, d), max(a, cc), max(b, d))

    def rpath(self, x0, y0, x1, y1):
        p = skia.Path()
        p.addRect(self.rect(x0, y0, x1, y1))
        return p


# ---------------------------------------------------------------- jets
_JT = [(28, 0), (22, 2.4), (12, 3.4), (4, 4.6), (-3, 19.5), (-10, 20.5), (-8, 4.8), (-17, 4.4), (-22, 11.5), (-27.5, 11.5),
       (-26.5, 3.4), (-28.5, 2.2)]
JET_TOP = _JT + [(x, -y) for (x, y) in reversed(_JT)]
JET_SIDE = [(28, 2.2), (22, 3.6), (14, 5.6), (8, 8.6), (2, 9.0), (-4, 7.2), (-14, 6.4), (-21, 6.6), (-25, 15.5), (-29, 15.5),
            (-28, 4.6), (-29.5, 2.4), (-28, 0.2), (-12, -1.6), (8, -1.4), (20, 0.0)]
CANOPY = [(14, 5.6), (10, 8.2), (4, 9.4), (-1, 9.0), (-3, 7.4)]


def jet_top(c, x, y, s, rot=0.0, color=LB, a=1.0, fill=HULLF, w=3, hi=0.0):
    """top view of a generic fighter. s = px per ft, rot in degrees (0 = nose to the right)."""
    if a <= 0:
        return
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    pth = poly([(px * s, -py * s) for (px, py) in JET_TOP])
    c.drawPath(pth, P(fill, 0.95 * a))
    if hi > 0:
        glow(c, pth, hi * a, 0.35, w)
    c.drawPath(pth, P(color if hi < 0.5 else OR, a, stroke=w))
    c.drawLine(18 * s, 0, -24 * s, 0, P(color, 0.45 * a, stroke=max(1, w * 0.5)))
    c.restore()


def jet_side(c, x, y, s, rot=0.0, color=LB, a=1.0, hook=0.0, hook_hi=0.0, burner=0.0, t=0.0, gear=True, fill=HULLF, w=3,
             hi=0.0, bar=False):
    """side view, nose to the right. (x,y) = point between the wheels on the ground line. rot in degrees (+ = nose down)."""
    if a <= 0:
        return
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.translate(0, -6 * s)
    T = lambda q: (q[0] * s, -q[1] * s)
    if burner > 0:
        fl = 1 + 0.15 * noise1(t * 20, 3)
        L = 16 * s * burner * fl
        c.drawOval(skia.Rect(-29 * s - L, -4.5 * s, -27 * s, 0.5 * s), P(OR, 0.55 * a, blur=6))
        c.drawOval(skia.Rect(-29 * s - L * 0.6, -3.4 * s, -27.5 * s, -0.4 * s), P('#ffe2b8', 0.9 * a, blur=2))
    if gear:
        for gx, gl, r in ((16, 5.5, 1.4), (-6, 4.8, 1.9)):
            c.drawLine(gx * s, 1 * s, gx * s, gl * s, P(color, a, stroke=w))
            c.drawCircle(gx * s, gl * s + r * s * 0.2, r * s, P(fill, a))
            c.drawCircle(gx * s, gl * s + r * s * 0.2, r * s, P(color, a, stroke=w * 0.8))
    if hook > 0:
        ang = math.radians(lerp(8, 52, clamp(hook)))
        hx0, hy0 = -21 * s, 0.6 * s
        hx1, hy1 = hx0 - math.cos(ang) * 9 * s, hy0 + math.sin(ang) * 9 * s
        hc = OR if hook_hi > 0.5 else color
        if hook_hi > 0:
            c.drawLine(hx0, hy0, hx1, hy1, P(OR, 0.5 * hook_hi * a, stroke=w * 4, blur=6))
        c.drawLine(hx0, hy0, hx1, hy1, P(hc, a, stroke=w * 1.2))
        c.drawLine(hx1, hy1, hx1 - 1.2 * s, hy1 - 1.3 * s, P(hc, a, stroke=w * 1.2))
    pth = poly([T(q) for q in JET_SIDE])
    c.drawPath(pth, P(fill, 0.97 * a))
    if hi > 0:
        glow(c, pth, hi * a, 0.3, w)
    c.drawPath(pth, P(color, a, stroke=w))
    can = poly([T(q) for q in CANOPY], False)
    c.drawPath(can, P(LB, 0.25 * a))
    c.drawPath(can, P(color, a, stroke=w * 0.8))
    wing = poly([T((6, 1.5)), T((-8, 1.8)), T((-12, 1.0))], False)
    c.drawPath(wing, P(color, 0.6 * a, stroke=w * 0.7))
    if bar:
        c.drawLine(16 * s, 4.6 * s, 22 * s, 6.4 * s, P(OR, a, stroke=w))
    c.restore()


# ---------------------------------------------------------------- carrier, side elevation (bow to the right), feet
HULL_SIDE = [(0, 62), (1092, 62), (1086, 52), (1072, 34), (1058, 14), (1049, 0), (1046, -14), (1054, -24), (1049, -35),
             (1028, -39), (180, -39), (120, -24), (70, -14), (40, -4), (32, 0), (24, 22), (12, 42), (0, 50)]
REACTORS = [(440, -36, 505, -8), (590, -36, 655, -8)]
ENGINES = [(368, -36, 432, -10), (518, -36, 582, -10)]
MAGS = [(205, -36, 330, -14), (760, -36, 905, -14)]
HANGAR = (290, 34, 830, 57)
ELEV_X = [(430, 500), (545, 615)]
PROPS = [(75, -29), (110, -29)]
ISL_X = 300


def island_paths(F, dx=0.0):
    x0 = ISL_X + dx
    body = F.path([(x0, 62), (x0 + 88, 62), (x0 + 88, 104), (x0 + 82, 128), (x0 + 74, 141), (x0 + 14, 141), (x0 + 6, 128),
                   (x0, 104)])
    mast = F.path([(x0 + 36, 141), (x0 + 52, 141), (x0 + 48, 186), (x0 + 40, 186)])
    return body, mast


def draw_island(c, F, dx=0.0, a=1.0, hi=0.0, ghost=False, wins=1.0, w=4, bridge_hi=0.0, prifly_hi=0.0):
    body, mast = island_paths(F, dx)
    x0 = ISL_X + dx
    if ghost:
        eff = skia.DashPathEffect.Make([14, 10], 0)
        p = P(LB, 0.7 * a, stroke=3)
        p.setPathEffect(eff)
        c.drawPath(body, p)
        c.drawPath(mast, p)
        return
    art(c, body, a, w)
    art(c, mast, a, w * 0.8)
    if hi > 0:
        glow(c, body, hi * a, 0.3, w)
        glow(c, mast, hi * a, 0.3, w * 0.8)
    for yy in (165, 176):
        c.drawLine(*F(x0 + 30, yy), *F(x0 + 58, yy), P(LB, a, stroke=w * 0.6))
    c.drawLine(*F(x0 + 44, 186), *F(x0 + 44, 200), P(LB, a, stroke=w * 0.5))
    # radar faces
    for (rx, ry) in ((x0 + 20, 82), (x0 + 50, 82)):
        c.drawPath(F.path([(rx, ry), (rx + 18, ry), (rx + 18, ry + 14), (rx, ry + 14)]), P(LB, 0.7 * a, stroke=w * 0.5))
    # bridge windows (y 116-122) and pri-fly windows (y 132-137)
    for i in range(7):
        bx = x0 + 10 + i * 10
        rr = F.rect(bx, 116, bx + 7, 122)
        c.drawRect(rr, P(OR if bridge_hi > 0.5 else LB, (0.55 + 0.45 * bridge_hi) * a * wins))
    for i in range(6):
        bx = x0 + 15 + i * 10
        rr = F.rect(bx, 131, bx + 7, 137)
        c.drawRect(rr, P(OR if prifly_hi > 0.5 else LB, (0.55 + 0.45 * prifly_hi) * a * wins))
    for hv, (ya, yb) in ((bridge_hi, (113, 125)), (prifly_hi, (128, 140))):
        if hv > 0:
            glow(c, F.path([(x0 + 4, ya), (x0 + 84, ya), (x0 + 84, yb), (x0 + 4, yb)]), hv * a, 0.18, 3)


def draw_prop_side(c, F, x, y, t, spin=1.0, a=1.0, hi=0.0, w=3):
    """propeller seen from the side: blades as ellipses that breathe as they turn."""
    r = 10.5
    for i in range(5):
        ang = t * spin * 9 + i * 2 * math.pi / 5
        yy = y + math.sin(ang) * r * 0.55
        wid = 2.2 + 2.0 * abs(math.cos(ang))
        cx, cy = F(x, yy)
        rx, ry = wid * F.k / 2, r * 0.5 * F.k * abs(math.sin(ang)) + 2
        pth = skia.Path()
        pth.addOval(skia.Rect(cx - rx, cy - ry, cx + rx, cy + ry))
        if hi > 0:
            glow(c, pth, hi * a, 0.5, w)
        else:
            art(c, pth, a, w)
    hx, hy = F(x, y)
    c.drawCircle(hx, hy, 2.4 * F.k, P(HULLF, a))
    c.drawCircle(hx, hy, 2.4 * F.k, P(OR if hi > 0.5 else LB, a, stroke=w))


_PEOPLE = []


def _people_pts():
    if not _PEOPLE:
        rnd = random.Random(4539)
        decks = [(-30, 120, 1010), (-20, 150, 1020), (-10, 110, 1035), (2, 80, 1040), (14, 60, 1045), (26, 40, 1060)]
        for _ in range(900):
            yy, xa, xb = rnd.choice(decks)
            x = rnd.uniform(xa, xb)
            if any(r[0] - 4 < x < r[2] + 4 for r in REACTORS) and yy < -5:
                continue
            _PEOPLE.append((x, yy + rnd.uniform(-2, 2)))
    return _PEOPLE


def carrier_side(c, F, t=0.0, a=1.0, inner=1.0, hi=None, water=True, island_dx=0.0, island_ghost=None, people=0.0,
                 elev=None, spin=0.6, wake=0.0, jets=True, w=4, deck_jets=None, sea_a=0.55, bridge_hi=0.0, prifly_hi=0.0,
                 island='solid'):
    """Ford-class side elevation drawn in frame F (ft -> px). hi = dict(part -> 0..1)."""
    hi = hi or {}
    H_ = hi.get
    hull = F.path(HULL_SIDE)
    if water:
        x0, y0 = F(-3000, 0)
        x1, y1 = F(4000, -600)
        c.drawRect(skia.Rect(x0, y0, x1, y1), P(SEA, sea_a * a))
    art(c, hull, a, w, fill=HULLF, fill_a=0.92)
    if H_('hull', 0) > 0:
        glow(c, hull, H_('hull') * a, 0.22, w)
    # inside
    ia = inner * a
    if ia > 0:
        c.save()
        c.clipPath(hull, doAntiAlias=True)
        lines = skia.Path()
        for yy in (24, 14, 4, -6, -16, -26):
            lines.moveTo(*F(0, yy))
            lines.lineTo(*F(1100, yy))
        lines.moveTo(*F(0, 58))
        lines.lineTo(*F(1092, 58))
        for xx in range(60, 1060, 55):
            lines.moveTo(*F(xx, -39))
            lines.lineTo(*F(xx, 34))
        c.drawPath(lines, P(LB2, 0.30 * ia, stroke=1.4))
        hx0, hy0, hx1, hy1 = HANGAR
        hp = F.rpath(hx0, hy0, hx1, hy1)
        c.drawPath(hp, P(BG1, 0.55 * ia))
        c.drawPath(hp, P(LB2, 0.8 * ia, stroke=2))
        if H_('hangar', 0) > 0:
            glow(c, hp, H_('hangar') * ia, 0.18, 3)
        for (rx0, ry0, rx1, ry1) in ENGINES:
            rp = F.rpath(rx0, ry0, rx1, ry1)
            c.drawPath(rp, P(BG1, 0.6 * ia))
            c.drawPath(rp, P(LB2, 0.85 * ia, stroke=2))
            if H_('engines', 0) > 0:
                glow(c, rp, H_('engines') * ia, 0.25, 3)
            # turbine symbol
            cx, cy = F((rx0 + rx1) / 2, (ry0 + ry1) / 2)
            rr = (rx1 - rx0) * F.k * 0.28
            c.drawCircle(cx, cy, rr, P(LB2, 0.8 * ia, stroke=1.6))
            for kb in range(6):
                an = t * 6 * spin + kb * math.pi / 3
                c.drawLine(cx, cy, cx + math.cos(an) * rr, cy + math.sin(an) * rr, P(LB2, 0.8 * ia, stroke=1.4))
        for i, (rx0, ry0, rx1, ry1) in enumerate(REACTORS):
            rp = F.rpath(rx0, ry0, rx1, ry1)
            c.drawPath(rp, P(BG1, 0.6 * ia))
            c.drawPath(rp, P(LB2, 0.85 * ia, stroke=2))
            cx, cy = F((rx0 + rx1) / 2, (ry0 + ry1) / 2)
            vr = skia.Rect(cx - 7 * F.k, cy - 11 * F.k, cx + 7 * F.k, cy + 11 * F.k)
            c.drawRoundRect(vr, 6 * F.k, 6 * F.k, P(LB2, 0.85 * ia, stroke=1.8))
            hv = H_('reactor', 0)
            if hv > 0:
                pulse = 0.85 + 0.15 * math.sin(t * 4 + i)
                glow(c, rp, hv * ia * pulse, 0.25, 3)
                c.drawRoundRect(vr, 6 * F.k, 6 * F.k, P(OR, 0.75 * hv * ia * pulse))
        for (mx0, my0, mx1, my1) in MAGS:
            mp = F.rpath(mx0, my0, mx1, my1)
            c.drawPath(mp, P(LB2, 0.55 * ia, stroke=1.6))
            if H_('mags', 0) > 0:
                glow(c, mp, H_('mags') * ia, 0.25, 3)
        # shafts
        sv = H_('shafts', 0)
        for (sx0, sy0), (px, py) in (((370, -30), PROPS[1]), ((370, -22), PROPS[1]), ((520, -27), PROPS[0]),
                                     ((520, -19), PROPS[0])):
            p0, p1 = F(sx0, sy0), F(px, py)
            c.drawLine(*p0, *p1, P(LB2, 0.9 * ia, stroke=3))
            if sv > 0:
                c.drawLine(*p0, *p1, P(OR, 0.45 * sv * ia, stroke=10, blur=6))
                c.drawLine(*p0, *p1, P(OR, sv * ia, stroke=4))
                L = math.hypot(p1[0] - p0[0], p1[1] - p0[1])
                n = int(L / 22)
                for kk in range(n):
                    f = ((kk + t * 3 * spin) % n) / n
                    xx, yy = lerp(p0[0], p1[0], f), lerp(p0[1], p1[1], f)
                    c.drawCircle(xx, yy, 3.2, P('#fff3e0', sv * ia * 0.9))
        # catapult track and arresting gear rooms
        cv = H_('cat', 0)
        cpth = F.path([(770, 59.5), (1066, 59.5)], False)
        c.drawPath(cpth, P(LB2, 0.8 * ia, stroke=2.5))
        if cv > 0:
            c.drawPath(cpth, P(OR, 0.5 * cv * ia, stroke=12, blur=6))
            c.drawPath(cpth, P(OR, cv * ia, stroke=4))
        av = H_('aag', 0)
        ap = F.rpath(150, 38, 272, 56)
        c.drawPath(ap, P(LB2, 0.7 * ia, stroke=1.6))
        if av > 0:
            glow(c, ap, av * ia, 0.3, 3)
        if people > 0:
            pts = _people_pts()
            n = int(len(pts) * clamp(people))
            for (px, py) in pts[:n]:
                x_, y_ = F(px, py)
                c.drawCircle(x_, y_ - 2.2, 1.6, P(WH, 0.9 * ia))
                c.drawRect(skia.Rect(x_ - 1.3, y_ - 0.6, x_ + 1.3, y_ + 2.6), P(WH, 0.9 * ia))
        c.restore()
    # stern gear: rudders + props
    for rx in (40,):
        rp = F.path([(rx - 8, -9), (rx + 8, -9), (rx + 8, -36), (rx - 8, -36)])
        art(c, rp, a, w * 0.8)
    for (px, py) in PROPS:
        draw_prop_side(c, F, px, py, t, spin, a, H_('props', 0), w * 0.75)
    # elevators (starboard deck edge)
    for i, (ex0, ex1) in enumerate(ELEV_X):
        ey = 62
        if elev is not None and elev[0] == i:
            ey = lerp(34, 62, clamp(elev[1]))
        ep = F.rpath(ex0, ey - 3, ex1, ey)
        art(c, ep, a, w * 0.7, fill=HULLF)
        if H_('elev', 0) > 0:
            glow(c, ep, H_('elev') * a, 0.4, 3)
    # island
    if island_ghost is not None:
        draw_island(c, F, island_ghost, a, ghost=True)
    if island == 'solid':
        draw_island(c, F, island_dx, a, H_('island', 0), w=w, bridge_hi=bridge_hi, prifly_hi=prifly_hi)
    elif island == 'ghost':
        draw_island(c, F, island_dx, 0.6 * a, ghost=True)
    # deck jets (side view, small)
    if jets:
        for (jx, flip) in (deck_jets or [(130, 1), (205, 1), (640, -1), (700, -1), (930, 1)]):
            x_, y_ = F(jx, 62)
            c.save()
            c.translate(x_, y_)
            c.scale(flip, 1)
            jet_side(c, 0, 0, F.k, color=LB, a=a, w=max(1.4, w * 0.45), gear=True)
            c.restore()
    if water:
        # waterline
        x0, _ = F(-3000, 0)
        x1, _ = F(4000, 0)
        pth = skia.Path()
        yb = F(0, 0)[1]
        xx = x0
        pth.moveTo(xx, yb)
        while xx <= x1:
            pth.lineTo(xx, yb + 3 * math.sin(xx * 0.03 + t * 2.0))
            xx += 12
        c.drawPath(pth, P(LB, 0.8 * a, stroke=2.5))
        if wake > 0:
            for kk in range(14):
                f = ((kk / 14.0) + t * 0.35) % 1.0
                wx, wy = F(30 - f * 700, 0)
                c.drawLine(wx, wy + 6 + kk % 3 * 5, wx + 60, wy + 6 + kk % 3 * 5, P(LB, wake * a * (1 - f) * 0.7, stroke=2))


# ---------------------------------------------------------------- carrier, top view (bow to the right, port = up), feet
DECK_TOP = [(0, -56), (0, 58), (30, 66), (300, 80), (380, 108), (470, 140), (640, 150), (720, 140), (790, 104), (860, 72),
            (1000, 56), (1092, 30), (1092, -30), (1010, -52), (880, -70), (700, -100), (640, -106), (420, -106), (300, -98),
            (180, -80), (60, -66)]
HULL_WL = [(30, -38), (30, 38), (120, 60), (300, 67), (800, 67), (950, 55), (1049, 0), (950, -55), (800, -67), (300, -67),
           (120, -60)]
ANG = math.radians(9.0)
AU = (math.cos(ANG), math.sin(ANG))
AN = (-math.sin(ANG), math.cos(ANG))
A0 = (10.0, 14.0)
WIRES_S = [150, 185, 220]
ISL_TOP = (300, -66, 388, -98)


def ang_pt(s, n=0.0):
    return (A0[0] + AU[0] * s + AN[0] * n, A0[1] + AU[1] * s + AN[1] * n)


def carrier_top(c, F, t=0.0, a=1.0, hi=None, island_dx=0.0, island_ghost=None, jets=True, wires=3, wire_ghost=False,
                marks=1.0, w=4, hull_wl=0.0, jet_list=None, lens=True, wire_pull=None, elevs=True):
    hi = hi or {}
    H_ = hi.get
    deck = F.path(DECK_TOP)
    art(c, deck, a, w, fill=HULLF, fill_a=0.95)
    if H_('deck', 0) > 0:
        glow(c, deck, H_('deck') * a, 0.25, w)
    ma = marks * a
    # angled landing area
    ld = H_('landing', 0)
    e1 = [F(*ang_pt(0, -40)), F(*ang_pt(700, -40))]
    e2 = [F(*ang_pt(0, 40)), F(*ang_pt(700, 40))]
    pe = P(WH, 0.55 * ma, stroke=2.5)
    pe.setPathEffect(skia.DashPathEffect.Make([22, 14], 0))
    c.drawLine(*e1[0], *e1[1], pe)
    c.drawLine(*e2[0], *e2[1], pe)
    pc = P(WH, 0.35 * ma, stroke=2)
    pc.setPathEffect(skia.DashPathEffect.Make([30, 22], 0))
    c.drawLine(*F(*ang_pt(0, 0)), *F(*ang_pt(700, 0)), pc)
    if ld > 0:
        lp = poly([F(*ang_pt(0, -40)), F(*ang_pt(700, -40)), F(*ang_pt(700, 40)), F(*ang_pt(0, 40))])
        glow(c, lp, ld * a, 0.22, 3)
    # bow centre line
    c.drawLine(*F(640, 0), *F(1080, 0), pc)
    # catapults
    cv = H_('cats', 0)
    cats = [((760, -22), (1075, -22)), ((760, 22), (1075, 22)), (ang_pt(430, 2), ang_pt(700, 6)), (ang_pt(440, 36), ang_pt(705, 40))]
    for (p0, p1) in cats:
        q0, q1 = F(*p0), F(*p1)
        c.drawLine(*q0, *q1, P(LB, 0.8 * ma, stroke=3))
        if cv > 0:
            c.drawLine(*q0, *q1, P(OR, 0.5 * cv * a, stroke=12, blur=6))
            c.drawLine(*q0, *q1, P(OR, cv * a, stroke=4))
    # arresting wires
    wv = H_('wires', 0)
    for i, s_ in enumerate(WIRES_S[:wires]):
        q0, q1 = F(*ang_pt(s_, -38)), F(*ang_pt(s_, 38))
        if wire_pull is not None and wire_pull[0] == i:
            mx, my = F(*ang_pt(s_ + wire_pull[1], 0))
            c.drawLine(*q0, mx, my, P(OR, a, stroke=3.5))
            c.drawLine(mx, my, *q1, P(OR, a, stroke=3.5))
            continue
        c.drawLine(*q0, *q1, P(LB if wv < 0.5 else OR, ma, stroke=3))
        if wv > 0:
            c.drawLine(*q0, *q1, P(OR, 0.5 * wv * a, stroke=11, blur=5))
    if wire_ghost:
        q0, q1 = F(*ang_pt(255, -38)), F(*ang_pt(255, 38))
        pg = P(LB, 0.8 * a, stroke=3)
        pg.setPathEffect(skia.DashPathEffect.Make([12, 10], 0))
        c.drawLine(*q0, *q1, pg)
    # elevators
    ev = H_('elev', 0)
    for (x0, y0, x1, y1) in ((440, -104, 505, -74), (560, -104, 625, -74), (650, 112, 715, 142)):
        if not elevs:
            break
        ep = F.rpath(x0, y0, x1, y1)
        c.drawPath(ep, P(LB2, 0.85 * ma, stroke=2.5))
        if ev > 0:
            glow(c, ep, ev * a, 0.35, 3)
    # lens (meatball) and LSO platform on the port side
    if lens:
        lx, ly = F(*ang_pt(250, 56))
        lv = H_('lens', 0)
        c.drawRect(skia.Rect(lx - 8, ly - 8, lx + 8, ly + 8), P(OR if lv > 0.5 else LB, a))
        if lv > 0:
            c.drawCircle(lx, ly, 26, P(OR, 0.5 * lv * a, blur=10))
    # island
    x0, y0, x1, y1 = ISL_TOP
    if island_ghost is not None:
        gp = F.rpath(x0 + island_ghost - 8, y0, x1 + island_ghost + 8, y1 - 6)
        pg = P(LB, 0.8 * a, stroke=3)
        pg.setPathEffect(skia.DashPathEffect.Make([14, 10], 0))
        c.drawPath(gp, pg)
    ip = F.rpath(x0 + island_dx, y0, x1 + island_dx, y1)
    art(c, ip, a, w * 0.9, fill=BG1)
    if H_('island', 0) > 0:
        glow(c, ip, H_('island') * a, 0.4, w * 0.9)
    cx_, cy_ = F(x0 + island_dx + 44, (y0 + y1) / 2)
    c.drawCircle(cx_, cy_, 6 * F.k, P(LB, 0.8 * a, stroke=2))
    if hull_wl > 0:
        hp = F.path(HULL_WL)
        ph = P(LB, 0.85 * hull_wl * a, stroke=3)
        ph.setPathEffect(skia.DashPathEffect.Make([16, 10], 0))
        c.drawPath(hp, ph)
    if jets:
        for (jx, jy, rot) in (jet_list if jet_list is not None else PARKED):
            x_, y_ = F(jx, jy)
            jet_top(c, x_, y_, F.k, rot, LB, a, w=max(1.4, w * 0.45))


PARKED = [(1000, -36, 200), (950, -48, 200), (900, -56, 200), (850, -64, 200), (240, -66, 90), (190, -60, 90),
          (760, -70, 160)]
