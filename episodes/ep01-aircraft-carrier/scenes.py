"""Inside Out ep01 - How an Aircraft Carrier Actually Works. Blueprint style."""
from engine import *
from scenekit import *
from bp import *
import os


def zp(st, a=0.03, d=6.0):
    """gentle camera push that never exceeds 1 + a."""
    return 1.0 + a * eio(min(st, d) / d)


def tp(p, fx, fy, z):
    return ((p[0] - fx) * z + fx, (p[1] - fy) * z + fy)


def side_frame(k=1.5, cx=960, wl=600):
    """carrier side frame with the ship centred horizontally; wl = screen y of the waterline."""
    return Frame(cx - 546 * k, wl, k)


def top_frame(k=1.45, cx=960, cy=560):
    return Frame(cx - 546 * k, cy - 22 * k, k)


# ======================================================================= OPEN
def scene_open(C):
    T_td = C.L(0) + 2.6          # touchdown
    D_ro = 4.0                  # rollout time (starts at the approach speed, eases to a stop)
    F = Frame(600, 650 + 62 * 2.4, 2.4)

    def jet_state(t):
        if t < T_td:
            x = 185 - 150 * (T_td - t)
            y = 62 + (185 - x) * math.tan(math.radians(3.5))
            return x, y, 150.0, 0.0
        u = clamp((t - T_td) / D_ro)
        x = 185 + 300 * (1 - (1 - u) ** 2)
        return x, 62, 150 * (1 - u), u

    def A(c, t, st):
        z = zp(st, 0.04)
        bp_open(c, 960, 600, z)
        carrier_side(c, F, t, inner=0.55, jets=False, hi={'aag': 0.0}, spin=0.4, island='ghost')
        # wires (side view: small posts at the deck)
        for wx in WIRES_S:
            px, py = F(wx, 62)
            c.drawCircle(px, py - 3, 5, P(LB, 1))
        x, y, v, u = jet_state(t)
        jx, jy = F(x, y)
        rot = -5 if t < T_td else lerp(-2, 0, clamp((t - T_td) / 0.4))
        burner = clamp(1 - abs(t - T_td - 0.5) / 0.6) if t > T_td else 0.0
        if t >= T_td:
            # pendant pulled out from the deck sheaves to the hook
            hx = jx - 29 * F.k
            wx0, wy0 = F(185, 62)
            c.drawLine(wx0 - 10, wy0 - 3, hx, jy - 4, P(OR, 1, stroke=3.5))
            c.drawLine(wx0 + 10, wy0 - 3, hx, jy - 4, P(OR, 0.6, stroke=2.5))
        jet_side(c, jx, jy, F.k, rot, hook=1.0, hook_hi=1.0 if t > T_td - 0.8 else 0.0, burner=burner, t=t, w=3.5)
        # 300 ft rollout dimension
        if t > C.L(1):
            ux0, uy = F(185, 62)
            ux1, _ = F(485, 62)
            dim_h(c, ux0, ux1, uy - 130, '300 FT', C.p(1, t) * 1.6, size=46)
        bp_close(c, 0.38)
        spd = '%d MPH' % round(v)
        a = clamp((t - 0.3) / 0.4)
        counter(c, spd, 1500, 250, 120, OR, a, 'SPEED', 30)

    tl = [(0, 0, 0), (0, 0, 0)]

    def B(c, t, st):
        Ft = top_frame(1.4, 960, 540)
        bp_open(c, 960, 540, zp(st, 0.03))
        carrier_top(c, Ft, t, hi={'cats': 0.6, 'landing': 0.5}, jets=True, jet_list=PARKED[:6])
        # landing jet along the angled deck
        u = clamp(st / 2.4)
        s_ = lerp(-260, 330, 1 - (1 - u) ** 2)
        lx, ly = Ft(*ang_pt(s_, 0))
        jet_top(c, lx, ly, Ft.k, -9, LB, 1.0, hi=1.0)
        # launching jet from the bow catapult
        v = clamp((st - 0.6) / 1.6)
        bx = lerp(780, 1250, v ** 2)
        px, py = Ft(bx, 22)
        if v > 0:
            c.drawLine(*Ft(780, 22), px - 20, py, P(OR, 0.8, stroke=6))
        jet_top(c, px, py, Ft.k, 0, LB, 1.0 if bx < 1180 else clamp((1250 - bx) / 70), hi=1.0)
        bp_close(c)
        k1 = clamp((t - C.L(2) - 0.3) / 0.3)
        k2 = clamp((t - C.L(2) - C.ld[2] * 0.55) / 0.3)
        lab(c, 'CATCH', 330, 300, 64, OR, k1, f='black')
        lab(c, 'LAUNCH', 1560, 300, 64, OR, k2, align='right', f='black')

    def Cc(c, t, st):
        Fs = side_frame(1.5, 960, 640)
        z = zp(st, 0.05)
        bp_open(c, 960, 600, z)
        hv = clamp((t - C.L(4)) / 0.5)
        pv = clamp((t - C.L(4) - C.ld[4] * 0.45) / 1.6)
        carrier_side(c, Fs, t, inner=1.0, hi={'reactor': hv}, people=pv)
        bp_close(c)
        ton = 100000 * eout(clamp((t - C.L(3)) / 1.6))
        counter(c, fmt(ton) + ' TONS', 960, 230, 120, OR, clamp((t - C.L(3)) / 0.3))
        if t > C.L(4):
            r = Fs((REACTORS[0][0] + REACTORS[1][2]) / 2, -36)
            rr = tp(r, 960, 600, z)
            callout(c, rr[0], rr[1] - 4, rr[0] - 160, 850, '2 NUCLEAR REACTORS', (t - C.L(4)) / 0.8, OR, 38)
            pp = clamp((t - C.L(4) - C.ld[4] * 0.45) / 0.4)
            counter(c, '4,500+ PEOPLE', 960, 360, 64, WH, pp)

    reveal_path = None

    def Ttl(c, t, st):
        Fs = side_frame(1.0, 960, 850)
        bp_open(c, 960, 540, zp(st, 0.02))
        hull = Fs.path(HULL_SIDE)
        u = clamp(st / 2.2)
        meas = skia.PathMeasure(hull, False)
        Lh = meas.getLength()
        p = P(LB, 0.55, stroke=3)
        p.setPathEffect(skia.DashPathEffect.Make([Lh * u + 0.1, Lh + 10], 0))
        c.drawPath(hull, p)
        b, m = island_paths(Fs)
        p2 = P(LB, 0.55 * clamp((st - 1.2) / 0.6), stroke=3)
        c.drawPath(b, p2)
        c.drawPath(m, p2)
        for (rx0, ry0, rx1, ry1) in REACTORS:
            glow(c, Fs.rpath(rx0, ry0, rx1, ry1), 0.6 * clamp((st - 1.6) / 0.5), 0.25, 3)
        bp_close(c, 0.5)
        a1 = eout(st / 0.5)
        text(c, 'HOW AN', 960, 200 + (1 - a1) * 30, 70, 'black', LB, a1)
        sc = lerp(1.2, 1.0, eout((st - 0.2) / 0.45))
        a2 = clamp((st - 0.2) / 0.25)
        c.save()
        c.translate(960, 360)
        c.scale(sc, sc)
        text(c, 'AIRCRAFT CARRIER', 0, 0, 170, 'anton', WH, a2, shadow=0.5)
        c.restore()
        text(c, 'WORKS', 960, 455, 80, 'black', WH, clamp((st - 0.45) / 0.3))
        bw = 600 * eout((st - 0.7) / 0.5)
        c.drawRect(skia.Rect(960 - bw / 2, 492, 960 + bw / 2, 500), P(OR, 1))
        text(c, 'FROM THE INSIDE OUT', 960, 560, 46, 'black', OR, clamp((st - 0.9) / 0.4))

    shots = [(0, A), (C.cut(2), B), (C.cut(3), Cc), (C.cut(5), Ttl)]
    return lambda c, t: run_shots(c, t, shots)


# ======================================================================= 1 HULL
SECTION = [(-128, 62), (128, 62), (128, 52), (82, 44), (71, 20), (67, 0), (65, -25), (55, -36), (40, -39), (-40, -39),
           (-55, -36), (-65, -25), (-67, 0), (-71, 20), (-82, 44), (-128, 52)]
BELOW = [(67, 0), (65, -25), (55, -36), (40, -39), (-40, -39), (-55, -36), (-65, -25), (-67, 0)]


def scene_hull(C):
    def A(c, t, st):
        z = zp(st, 0.04)
        bp_open(c, 960, 540, z)
        k = 3.1
        settle = 1 - eio(clamp((t - C.L(1)) / (C.E(2) - C.L(1))))
        dy = 50 * settle
        F = Frame(1010, 600 - dy * k, k)
        Fw = Frame(1010, 600, k)
        # sea
        c.drawRect(skia.Rect(-400, 600, 2400, 1500), P(SEA, 0.6))
        pth = skia.Path()
        xx = -400
        pth.moveTo(xx, 600)
        while xx < 2400:
            pth.lineTo(xx, 600 + 3 * math.sin(xx * 0.025 + t * 2))
            xx += 12
        c.drawPath(pth, P(LB, 0.8, stroke=2.5))
        sec = F.path(SECTION)
        art(c, sec, 1.0, 5)
        # decks inside the section
        c.save()
        c.clipPath(sec, doAntiAlias=True)
        for yy in (44, 30, 16, 2, -12, -26):
            c.drawLine(*F(-140, yy), *F(140, yy), P(LB2, 0.35, stroke=1.5))
        c.restore()
        if C.L(1) <= t < C.E(1) + 0.6:
            glow(c, sec, 0.9 * clamp((t - C.L(1)) / 0.3) * (1 - clamp((t - C.E(1)) / 0.6)), 0.15, 5)
        # displaced water block
        dv = clamp((t - C.L(2) - 0.5) / 0.8)
        if dv > 0:
            below = Fw.path(BELOW)
            glow(c, below, dv * 0.9, 0.35, 3)
            ox = -200 * eio(clamp((t - C.L(2) - 1.4) / 1.4))
            if ox < -1:
                c.save()
                c.translate(ox * k * 0.0 + ox * k, -40 * eio(clamp((t - C.L(2) - 1.4) / 1.4)) * k)
                glow(c, below, dv, 0.45, 3)
                c.restore()
                gx, gy = Fw(-200, -20)
                lab(c, '100,000 TONS', gx, gy - 70 - 40 * k + 40, 40, OR, clamp((t - C.L(2) - 2.4) / 0.4), 'center')
                lab(c, 'OF SEAWATER PUSHED ASIDE', gx, gy - 30 - 40 * k + 40, 26, WH, clamp((t - C.L(2) - 2.4) / 0.4), 'center')
        # weight / buoyancy arrows
        wa = clamp((t - C.L(0) - 0.4) / 0.5)
        cx, cy = F(0, 30)
        if wa > 0 and t < C.L(2) + 0.3:
            c.drawLine(cx, cy, cx, cy + 150, P(WH, wa, stroke=6))
            arrowhead(c, cx, cy + 165, math.pi / 2, 24, WH, wa)
            lab(c, '100,000 TONS OF STEEL', cx - 330, cy - 160, 36, WH, wa, 'left')
        ba = clamp((t - C.L(3)) / 0.5)
        if ba > 0:
            c.drawLine(cx, cy - 20, cx, cy + 150, P(WH, ba, stroke=6))
            arrowhead(c, cx, cy + 165, math.pi / 2, 24, WH, ba)
            lab(c, 'WEIGHT', cx + 22, cy + 120, 30, WH, ba)
            for i, bx in enumerate((-50, -25, 0, 25, 50)):
                L = 90 + 10 * math.sin(t * 3 + i)
                x0, y0 = Fw(bx, -42)
                yb = y0 + 120 - L * ba
                c.drawLine(x0, y0 + 120, x0, yb, P(OR, ba, stroke=6))
                arrowhead(c, x0, yb - 12, -math.pi / 2, 22, OR, ba)
            lab(c, 'WATER PUSHES UP', Fw(-70, 0)[0] - 40, 790, 36, OR, ba, 'right', 'anton')
            lab(c, 'WITH THE SAME FORCE', Fw(-70, 0)[0] - 40, 830, 26, WH, ba, 'right')
        bp_close(c)

    Fs = side_frame(1.5, 960, 640)

    def B(c, t, st):
        z = zp(st, 0.03)
        bp_open(c, 960, 540, z)
        carrier_side(c, Fs, t, inner=0.25)
        # football fields
        fa = C.p(6, t) * 1.5 if t > C.L(6) else 0
        for i in range(3):
            u = clamp((fa - i * 0.3) / 0.45)
            if u <= 0:
                continue
            x0 = Fs(i * 360, 0)[0]
            x1 = Fs(i * 360 + 360, 0)[0]
            yy = 830 + (1 - eout(u)) * 60
            rp = skia.Rect(x0 + 3, yy - 40, x1 - 3, yy + 40)
            c.drawRect(rp, P(OR, 0.18 * u))
            c.drawRect(rp, P(OR, u, stroke=3))
            for kk in range(1, 12):
                xx = lerp(x0, x1, kk / 12)
                c.drawLine(xx, yy - 40, xx, yy + 40, P(OR, 0.5 * u, stroke=1.5))
        bp_close(c)
        a4 = clamp((t - C.L(4)) / 0.4)
        lab(c, 'FORD CLASS', 960, 175, 64, WH, a4, 'center', 'anton')
        lab(c, 'NEWEST US NAVY CARRIER DESIGN', 960, 220, 28, LB, a4, 'center')
        if t > C.L(5):
            x0 = tp(Fs(0, 0), 960, 540, z)[0]
            x1 = tp(Fs(1092, 0), 960, 540, z)[0]
            dim_h(c, x0, x1, 300, '1,092 FEET', C.p(5, t) * 1.5, size=48)
        if t > C.L(6):
            lab(c, '3 FOOTBALL FIELDS', 960, 768, 34, OR, clamp((t - C.L(6) - 0.8) / 0.4), 'center')

    def Cc(c, t, st):
        F = top_frame(1.15, 860, 520)
        bp_open(c, 960, 520, zp(st, 0.02))
        carrier_top(c, F, t, hull_wl=clamp(st / 0.8), jets=False)
        u1 = clamp((st - 0.2) / 1.0)
        u2 = clamp((st - 1.6) / 1.0)
        xa, xb = F(1150, 0)[0], F(1250, 0)[0]
        for (yy, x0f, xe, u, colr) in ((150, 600, xa, u1, WH), (-106, 560, xa, u1, WH), (67, 800, xb, u2, LB), (-67, 800, xb, u2, LB)):
            if u > 0:
                pd = P(colr, 0.6 * u, stroke=2)
                pd.setPathEffect(skia.DashPathEffect.Make([10, 8], 0))
                c.drawLine(*F(x0f, yy), xe + 20, F(0, yy)[1], pd)
        dim_v(c, xa, F(0, 150)[1], F(0, -106)[1], '', u1, size=46)
        dim_v(c, xb, F(0, 67)[1], F(0, -67)[1], '', u2, color=LB, size=40)
        k1, k2 = clamp((u1 - 0.5) / 0.4), clamp((u2 - 0.5) / 0.4)
        lab(c, '256 FT', xa, F(0, 150)[1] - 26, 50, WH, k1, 'center', 'anton')
        lab(c, 'FLIGHT DECK', xa, F(0, 150)[1] - 86, 28, WH, k1, 'center')
        lab(c, '134 FT', xb, F(0, -67)[1] + 66, 44, LB, k2, 'center', 'anton')
        lab(c, 'HULL AT THE WATERLINE', xb - 20, F(0, -67)[1] + 104, 26, LB, k2, 'center')
        bp_close(c)

    def Dd(c, t, st):
        z = zp(st, 0.04)
        bp_open(c, 960, 540, z)
        k = 1.1
        F = Frame(960 - 546 * k, 700, k)
        # dry dock walls and floor
        wall = skia.Path()
        x0, yb = F(-60, -45)
        x1, _ = F(1150, -45)
        top = F(0, 30)[1]
        wall.moveTo(x0 - 20, top)
        wall.lineTo(x0 - 20, yb + 10)
        wall.lineTo(x1 + 20, yb + 10)
        wall.lineTo(x1 + 20, top)
        c.drawPath(wall, P(LB, 1, stroke=5))
        c.drawLine(x0 - 140, top, x0 - 20, top, P(LB, 1, stroke=5))
        c.drawLine(x1 + 20, top, x1 + 160, top, P(LB, 1, stroke=5))
        for xx in range(40, 1060, 45):
            bx, by = F(xx, -45)
            c.drawRect(skia.Rect(bx - 8, by - 12, bx + 8, by + 10), P(LB2, 0.9, stroke=2))
        # ghost of the finished ship (draws in on the last line)
        gu = clamp((t - C.L(10)) / 2.2)
        if gu > 0:
            hull = F.path(HULL_SIDE)
            meas = skia.PathMeasure(hull, False)
            Lh = meas.getLength()
            p = P(LB, 0.7, stroke=3)
            p.setPathEffect(skia.DashPathEffect.Make([Lh * gu + 0.1, Lh + 10], 0))
            c.drawPath(hull, p)
        # gantry crane
        cx0, _ = F(420, 0)
        cx1, _ = F(640, 0)
        ctop = F(0, 230)[1]
        for xx in (cx0, cx1):
            c.drawLine(xx, ctop, xx, top, P(LB, 1, stroke=5))
            c.drawLine(xx - 30, top, xx, ctop + 60, P(LB2, 1, stroke=3))
        c.drawRect(skia.Rect(cx0 - 60, ctop - 26, cx1 + 60, ctop + 4), P(HULLF, 1))
        c.drawRect(skia.Rect(cx0 - 60, ctop - 26, cx1 + 60, ctop + 4), P(LB, 1, stroke=4))
        drop = eio(clamp((t - C.L(8) - 0.3) / 2.4))
        ky = lerp(ctop + 120, F(0, -45)[1] - 14, drop)
        kx0, kx1 = F(460, 0)[0], F(600, 0)[0]
        c.drawLine((kx0 + kx1) / 2 - 30, ctop + 4, kx0 + 10, ky - 34, P(LB, 1, stroke=2.5))
        c.drawLine((kx0 + kx1) / 2 + 30, ctop + 4, kx1 - 10, ky - 34, P(LB, 1, stroke=2.5))
        kp = poly([(kx0, ky - 34), (kx1, ky - 34), (kx1 - 6, ky), (kx0 + 6, ky)])
        glow(c, kp, 1.0, 0.4, 3)
        bp_close(c)
        a8 = clamp((t - C.L(8)) / 0.4)
        lab(c, 'NEWPORT NEWS, VIRGINIA', 960, 205, 34, LB, a8, 'center')
        lab(c, 'KEEL LAID  ·  DEC 5, 2026', 960, 260, 50, WH, a8, 'center', 'anton')
        a9 = clamp((t - C.L(9)) / 0.4)
        lab(c, 'FUTURE USS DORIS MILLER  (CVN 81)', 960, 330, 40, OR, a9, 'center')
        a10 = clamp((t - C.L(10)) / 0.4)
        if a10 > 0:
            y = 860
            c.drawLine(560, y, 1360, y, P(LB, a10, stroke=4))
            for yr, xx in ((2026, 560), (2034, 1360)):
                c.drawCircle(xx, y, 10, P(OR if yr == 2034 else WH, a10))
                lab(c, str(yr), xx, y - 26, 34, WH, a10, 'center', 'anton')
            mx = lerp(560, 1360, eio(clamp((t - C.L(10)) / 2.0)))
            c.drawCircle(mx, y, 16, P(OR, a10 * 0.6, blur=6))
            lab(c, 'EXPECTED', 1400, y + 10, 28, OR, a10, 'left')

    shots = [(0, A), (C.cut(4), B), (C.cut(7), Cc), (C.cut(8), Dd)]
    return lambda c, t: run_shots(c, t, shots)


# ======================================================================= 2 REACTORS
def house(c, x, y, s, color, a=1.0, fill=None):
    pth = poly([(x - s, y), (x - s, y - s * 1.1), (x, y - s * 1.9), (x + s, y - s * 1.1), (x + s, y)])
    if fill:
        c.drawPath(pth, P(fill, a))
    c.drawPath(pth, P(color, a, stroke=2))


def scene_reactor(C):
    Fs = side_frame(1.5, 960, 600)
    foc = Fs(560, -20)

    def A(c, t, st):
        z = lerp(1.0, 3.1, eio(clamp(st / (C.cut(1) - 0.2))))
        bp_open(c, foc[0], foc[1], z)
        carrier_side(c, Fs, t, inner=1.0, hi={'reactor': clamp(st / 0.8)}, w=4 / z ** 0.5)
        c.restore()
        for i, (rx0, ry0, rx1, ry1) in enumerate(REACTORS):
            p = tp(Fs((rx0 + rx1) / 2, ry1), foc[0], foc[1], z)
            callout(c, p[0], p[1], p[0] + (-120 if i == 0 else 120), p[1] - 170, 'REACTOR', (st - 0.6 - i * 0.3) / 0.8, OR, 34)
        vignette(c, 0.42)

    # schematic coordinates
    V = (320, 300, 540, 720)       # reactor vessel
    SG = (760, 250, 890, 740)      # steam generator
    TB = (1180, 360, 1400, 520)    # propulsion turbine
    TG = (1180, 140, 1400, 270)    # turbine generator (electricity)
    CD = (1180, 600, 1400, 720)    # condenser

    def turbine(c, box, t, a, spin, hi=0.0):
        x0, y0, x1, y1 = box
        pth = poly([(x0, y0 + 25), (x1, y0), (x1, y1), (x0, y1 - 25)])
        art(c, pth, a, 4)
        if hi > 0:
            glow(c, pth, hi * a, 0.18, 4)
        cy = (y0 + y1) / 2
        for i in range(7):
            xx = lerp(x0 + 25, x1 - 25, i / 6)
            hh = lerp(40, (y1 - y0) / 2 - 12, i / 6)
            ph = (t * spin * 8 + i * 0.7) % 1.0
            for k in range(3):
                yy = cy - hh + ((ph + k / 3) % 1.0) * 2 * hh
                c.drawLine(xx - 8, yy - 6, xx + 8, yy + 6, P(LB, 0.8 * a, stroke=2.5))
            c.drawLine(xx, cy - hh, xx, cy + hh, P(LB2, 0.5 * a, stroke=1.5))
        c.drawLine(x0 - 30, cy, x1 + 30, cy, P(LB, a, stroke=4))

    def B(c, t, st):
        bp_open(c, 960, 540, zp(st, 0.02))
        a1 = clamp((t - C.L(1) + 0.3) / 0.4)
        x0, y0, x1, y1 = V
        vessel = skia.Path()
        vessel.addRRect(skia.RRect.MakeRectXY(skia.Rect(x0, y0, x1, y1), 90, 90))
        art(c, vessel, a1, 5)
        # core: fuel rods
        heat = clamp((t - C.L(1) - 0.4) / 1.0)
        for i in range(7):
            rx = lerp(372, 488, i / 6)
            r = skia.Rect(rx - 7, 430, rx + 7, 620)
            c.drawRect(r, P(OR, (0.25 + 0.6 * heat) * a1))
            c.drawRect(r, P(OR, a1, stroke=2))
        c.drawRect(skia.Rect(355, 420, 505, 630), P(OR, 0.35 * heat * a1, blur=26))
        # splitting atoms
        if heat > 0 and t < C.L(4):
            rnd = random.Random(7)
            for k in range(14):
                ph = (t * 1.3 + rnd.random()) % 1.0
                cx_, cy_ = rnd.uniform(380, 480), rnd.uniform(450, 600)
                rr = 4 + 30 * ph
                c.drawCircle(cx_, cy_, rr, P('#ffd9a8', (1 - ph) * 0.7 * heat * a1, stroke=2))
        lab(c, 'REACTOR', 430, 770, 34, WH, a1, 'center')
        # primary loop
        pa = clamp((t - C.L(1) - 1.0) / 0.8)
        hot = [(540, 360), (795, 360)]
        cold = [(795, 660), (540, 660)]
        flow(c, hot, t, OR, 150, 60, 14, pa, 10, 0.55)
        flow(c, cold, t, '#ffb66b', 150, 60, 14, pa, 10, 0.45)
        sealed = clamp((t - C.L(3)) / 0.5) * (1 - clamp((t - C.L(4) - 0.5) / 0.5))
        if sealed > 0:
            box = skia.Path()
            box.addRRect(skia.RRect.MakeRectXY(skia.Rect(290, 250, 905, 760), 30, 30))
            pd = P(OR, sealed, stroke=4)
            pd.setPathEffect(skia.DashPathEffect.Make([20, 12], t * 40))
            c.drawPath(box, pd)
            lab(c, 'SEALED LOOP', 600, 850, 40, OR, sealed, 'center', 'anton')
        lab(c, 'HIGH PRESSURE: NO BOILING', 600, 840, 32, OR, pa * (1 - clamp((t - C.L(3)) / 0.4)), 'center')
        # steam generator
        sa = clamp((t - C.L(2)) / 0.5)
        sx0, sy0, sx1, sy1 = SG
        sgp = skia.Path()
        sgp.addRRect(skia.RRect.MakeRectXY(skia.Rect(sx0, sy0, sx1, sy1), 60, 60))
        art(c, sgp, sa, 5)
        # U tube
        if sa > 0:
            u = skia.Path()
            u.moveTo(795, 360)
            yy = 360
            right = True
            while yy < 640:
                u.lineTo(865 if right else 795, yy)
                u.lineTo(865 if right else 795, yy + 28)
                yy += 28
                right = not right
            u.lineTo(795, 660)
            c.drawPath(u, P(OR, sa, stroke=4))
            # boiling bubbles in the second loop
            rnd = random.Random(3)
            for k in range(26):
                ph = (t * 0.8 + rnd.random()) % 1.0
                bx = rnd.uniform(775, 875)
                by = lerp(700, 300, ph)
                c.drawCircle(bx, by, 3 + 4 * ph, P(WH, 0.7 * sa * (1 - ph * 0.5), stroke=2))
        lab(c, 'STEAM GENERATOR', 825, 790, 34, WH, sa, 'center')
        # second loop: steam to turbines, back from condenser
        s2 = clamp((t - C.L(2) - 0.8) / 0.8)
        shi = clamp((t - C.L(3) - 1.6) / 0.4)
        steam = [(825, 250), (825, 200), (1060, 200), (1060, 440), (1180, 440)]
        steam2 = [(1060, 205), (1180, 205)]
        back = [(1290, 520), (1290, 600)]
        feed = [(1180, 690), (1000, 690), (1000, 640), (890, 640)]
        ta = clamp((t - C.L(4)) / 0.5)
        flow(c, steam, t, WH, 170, 60, 14, s2, 9, 0.4)
        flow(c, steam2, t, WH, 170, 60, 14, s2 * ta, 9, 0.4)
        flow(c, feed, t, LB, 120, 60, 13, s2, 8, 0.4)
        lab(c, 'STEAM', 960, 185, 30, WH, s2, 'center')
        # turbines, condenser, outputs
        turbine(c, TB, t, ta, 1.0, ta * 0.6)
        turbine(c, TG, t, ta, 1.0, ta * 0.6)
        flow(c, back, t, LB, 100, 50, 12, ta, 7, 0.4)
        cx0, cy0, cx1, cy1 = CD
        cdp = skia.Path()
        cdp.addRRect(skia.RRect.MakeRectXY(skia.Rect(cx0, cy0, cx1, cy1), 20, 20))
        art(c, cdp, s2, 4)
        for i in range(5):
            yy = lerp(620, 700, i / 4)
            c.drawLine(cx0 + 20, yy, cx1 - 20, yy, P(LB2, 0.8 * s2, stroke=2))
        lab(c, 'CONDENSER', 1290, 770, 26, LB, s2, 'center')
        if ta > 0:
            lab(c, 'TURBINES', 1290, 590 - 35, 30, WH, ta, 'center')
            # shaft to propeller
            c.drawLine(1430, 440, 1640, 440, P(OR, ta, stroke=8))
            for i in range(4):
                an = t * 7 + i * math.pi / 2
                c.drawLine(1660, 440, 1660 + math.cos(an) * 10, 440 + math.sin(an) * 70, P(OR, ta, stroke=10))
            lab(c, 'PROPELLERS', 1660, 560, 30, OR, ta, 'center')
            # generator + electricity
            c.drawRect(skia.Rect(1440, 170, 1540, 240), P(HULLF, ta))
            c.drawRect(skia.Rect(1440, 170, 1540, 240), P(LB, ta, stroke=4))
            lab(c, 'G', 1490, 222, 40, LB, ta, 'center', 'anton')
            for k in range(3):
                bolt(c, 1550, 205, 1720, 150 + k * 50, t, OR, ta, seed=k)
            lab(c, 'ELECTRICITY', 1640, 300, 30, OR, ta, 'center')
        bp_close(c)

    def Cc(c, t, st):
        bp_open(c, 960, 540, zp(st, 0.02))
        bp_close(c)
        lab(c, 'ELECTRICAL GENERATING CAPACITY', 960, 250, 40, WH, clamp(st / 0.4), 'center')
        u1 = eout(clamp((st - 0.3) / 0.8))
        u2 = eout(clamp((st - 1.0) / 1.4))
        unit = 380
        y1, y2 = 420, 620
        lab(c, 'EARLIER CARRIERS', 420, y1 + 15, 32, LB, clamp(st / 0.4), 'right')
        lab(c, 'FORD CLASS', 420, y2 + 15, 32, OR, clamp(st / 0.4), 'right')
        if u1 > 0:
            r = skia.Rect(450, y1 - 40, 450 + unit * u1, y1 + 40)
            c.drawRect(r, P(LB, 0.3))
            c.drawRect(r, P(LB, 1, stroke=3))
            lab(c, '1X', 470 + unit * u1, y1 + 18, 50, LB, u1, 'left', 'anton')
        if u2 > 0:
            r = skia.Rect(450, y2 - 40, 450 + 3 * unit * u2, y2 + 40)
            glow(c, poly([(r.left(), r.top()), (r.right(), r.top()), (r.right(), r.bottom()), (r.left(), r.bottom())]), 1, 0.35, 3)
            lab(c, 'ABOUT 3X', min(1840, 470 + 3 * unit * u2), y2 + 18, 50, OR, clamp((st - 2.0) / 0.4), 'right' if u2 > 0.95 else 'left', 'anton')

    def Dd(c, t, st):
        z = zp(st, 0.03)
        bp_open(c, 960, 540, z)
        k = 0.82
        F = Frame(60, 640, k)
        carrier_side(c, F, t, inner=0.35, hi={'reactor': 0.8}, sea_a=0.5)
        # pier
        px0, py = F(-40, 18)
        c.drawLine(40, py, 1880, py, P(LB, 1, stroke=4))
        for xx in range(60, 1880, 80):
            c.drawLine(xx, py, xx, py + 140, P(LB2, 0.6, stroke=2))
        # cable to shore and base
        cab = [F(560, 30), F(560, 18), (1150, py), (1250, py - 40)]
        pa = clamp((t - C.L(7)) / 0.4)
        flow(c, [F(560, 40), (F(560, 40)[0] + 80, py - 4), (1150, py - 4), (1230, py - 60)], t, OR, 260, 60, 14, max(0.25, pa), 6,
             0.6 if pa > 0 else 0.25)
        # substation + base buildings
        art(c, poly([(1230, py), (1230, py - 110), (1330, py - 110), (1330, py)]), 1, 4)
        for i in range(3):
            c.drawLine(1250 + i * 30, py - 110, 1250 + i * 30, py - 140, P(LB, 1, stroke=3))
        lab(c, 'NAVAL STATION NORFOLK', 1580, py + 60, 30, LB, 1, 'center')
        bld = [(1380, 160), (1480, 230), (1600, 120), (1700, 190)]
        for i, (bx, hh) in enumerate(bld):
            r = poly([(bx, py), (bx, py - hh), (bx + 80, py - hh), (bx + 80, py)])
            lit = pa * clamp(0.5 + 0.5 * math.sin(t * 3 + i))
            art(c, r, 1, 4)
            for wy in range(int(py - hh + 20), int(py - 20), 30):
                for wx in (bx + 16, bx + 46):
                    c.drawRect(skia.Rect(wx, wy, wx + 18, wy + 14), P(OR if pa > 0 else LB2, 0.4 + 0.6 * pa))
        # homes grid (line 8)
        ha = clamp((t - C.L(8)) / 0.3)
        if ha > 0:
            n_on = int(200 * eout(clamp((t - C.L(8)) / 2.2)))
            for i in range(200):
                r_, c_ = divmod(i, 25)
                hx, hy = 1010 + c_ * 34, 140 + r_ * 36
                house(c, hx, hy, 11, OR if i < n_on else LB2, ha * (1.0 if i < n_on else 0.4), fill=OR if i < n_on else None)
        bp_close(c)
        a6 = clamp((t - C.L(6)) / 0.4)
        lab(c, 'DEC 1, 2026', 360, 240, 60, WH, a6 * (1 - ha), 'center', 'anton')
        lab(c, 'USS JOHN F. KENNEDY (CVN 79)', 360, 300, 30, LB, a6 * (1 - ha), 'center')
        counter(c, 'UP TO 36 MW', 470, 440, 90, OR, pa, 'FROM THE SHIP TO THE BASE', 26)
        if ha > 0:
            lab(c, 'ABOUT 20,000 HOMES', 560, 235, 50, OR, ha, 'center', 'anton')
            lab(c, 'AT PEAK SUMMER DEMAND', 560, 280, 28, WH, ha, 'center')

    def E(c, t, st):
        bp_open(c, 960, 540, zp(st, 0.02))
        x0, x1, y = 300, 1620, 600
        u = clamp(st / (C.dur - C.cut(9) - 1.0))
        c.drawLine(x0, y, x1, y, P(LB, 1, stroke=4))
        for yr in range(0, 51, 10):
            xx = lerp(x0, x1, yr / 50)
            c.drawLine(xx, y - 14, xx, y + 14, P(LB, 1, stroke=3))
            lab(c, '%d' % yr, xx, y + 58, 34, WH, 1, 'center', 'anton')
        lab(c, 'YEARS IN SERVICE', 960, y + 110, 28, LB, 1, 'center')
        # fuel level
        pts = []
        for i in range(101):
            f = i / 100 * u
            yrs = f * 50
            lvl = 1 - (yrs % 25) / 25 if yrs < 50 else 0
            if abs(yrs - 25) < 0.3:
                lvl = 1.0
            pts.append((lerp(x0, x1, f), y - 60 - 260 * lvl))
        if len(pts) > 1:
            area = poly(pts + [(pts[-1][0], y), (x0, y)])
            c.drawPath(area, P(OR, 0.15))
            c.drawPath(poly(pts, False), P(OR, 1, stroke=5))
        lab(c, 'NUCLEAR FUEL', x0, y - 345, 28, OR, 1, 'left')
        if u > 0.5:
            xx = lerp(x0, x1, 0.5)
            k = clamp((u - 0.5) / 0.08)
            c.drawCircle(xx, y, 16, P(OR, k))
            lab(c, '1 REFUELING', xx, y - 360, 44, WH, k, 'center', 'anton')
        bp_close(c)

    shots = [(0, A), (C.cut(1), B), (C.cut(5), Cc), (C.cut(6), Dd), (C.cut(9), E)]
    return lambda c, t: run_shots(c, t, shots)


# ======================================================================= 3 PROPELLERS
def scene_props(C):
    Fs = side_frame(1.5, 960, 600)
    foc = Fs(250, -34)

    def A(c, t, st):
        z = lerp(1.15, 2.1, eio(clamp(st / 3.5)))
        bp_open(c, foc[0], foc[1], z)
        carrier_side(c, Fs, t, inner=1.0, hi={'shafts': clamp(st / 0.6), 'props': clamp((st - 0.8) / 0.6),
                                                 'engines': clamp(st / 0.6) * 0.6}, spin=1.0, w=4 / z ** 0.4, island='ghost')
        c.restore()
        p = tp(Fs(300, -29), foc[0], foc[1], z)
        callout(c, p[0], p[1], p[0] + 100, p[1] + 180, '4 SHAFTS', (st - 0.8) / 0.8, OR, 36)
        vignette(c, 0.42)

    def B(c, t, st):
        bp_open(c, 960, 540, zp(st, 0.02))
        cx, cy, R = 760, 500, 310
        hub = 52
        for i in range(5):
            ang = t * 0.9 + i * 2 * math.pi / 5
            pth = skia.Path()
            ca, sa = math.cos(ang), math.sin(ang)
            pa_, pb = (-sa, ca)
            def Pt(r, wdt):
                return (cx + ca * r + pa_ * wdt, cy + sa * r + pb * wdt)
            pth.moveTo(*Pt(hub, -38))
            pth.cubicTo(*Pt(150, -95), *Pt(R - 20, -75), *Pt(R, -10))
            pth.cubicTo(*Pt(R + 4, 30), *Pt(250, 70), *Pt(hub, 40))
            pth.close()
            glow(c, pth, 0.9, 0.45, 4)
        c.drawCircle(cx, cy, hub + 8, P(HULLF, 1))
        c.drawCircle(cx, cy, hub + 8, P(OR, 1, stroke=5))
        c.drawCircle(cx, cy, R, P(LB, 0.35, stroke=2))
        # person for scale (6 ft) vs 21 ft diameter
        ground = cy + R
        kft = 2 * R / 21.0
        c.drawLine(380, ground, 1500, ground, P(LB, 0.8, stroke=3))
        scale_person(c, 1250, ground, 6 * kft)
        lab(c, '6 FT', 1250, ground - 6 * kft - 22, 28, LB, 1, 'center')
        dim_v(c, 1110, cy - R, cy + R, '21 FT', clamp(st / 1.0), size=50, left=False)
        bp_close(c)
        lab(c, 'BRONZE PROPELLER', 760, 140, 44, WH, clamp(st / 0.4), 'center', 'anton')
        if t > C.L(2):
            counter(c, '30 TONS', 1500, 300, 110, OR, clamp((t - C.L(2)) / 0.3), 'EACH', 30)

    def Cc(c, t, st):
        bp_open(c, 960, 540, 1.0)
        c.restore()
        # moving grid for speed
        paper(c)
        c.save()
        c.translate(-((t * 160) % 200), 0)
        grid(c)
        c.restore()
        c.save()
        F = Frame(120, 760, 1.0)
        carrier_side(c, F, t, inner=0.2, wake=1.0, spin=1.4)
        c.restore()
        # bow wave
        bx, by = F(1050, 0)
        for k in range(3):
            c.drawArc(skia.Rect(bx - 20 - k * 20, by - 20, bx + 60 + k * 30, by + 30), 200, 120, False, P(LB, 0.7, stroke=2))
        vignette(c, 0.42)
        # speed gauge
        gx, gy, gr = 1500, 330, 160
        v = 32 * eout(clamp((t - C.L(3)) / 2.0))
        c.drawArc(skia.Rect(gx - gr, gy - gr, gx + gr, gy + gr), 150, 240, False, P(LB, 1, stroke=6))
        for kk in range(0, 41, 5):
            an = math.radians(150 + 240 * kk / 40)
            r0 = gr - (26 if kk % 10 == 0 else 14)
            c.drawLine(gx + math.cos(an) * r0, gy + math.sin(an) * r0, gx + math.cos(an) * gr, gy + math.sin(an) * gr,
                       P(LB, 1, stroke=3))
            if kk % 10 == 0:
                lab(c, str(kk), gx + math.cos(an) * (gr - 52), gy + math.sin(an) * (gr - 52) + 10, 26, LB, 1, 'center')
        an = math.radians(150 + 240 * v / 40)
        c.drawLine(gx, gy, gx + math.cos(an) * (gr - 20), gy + math.sin(an) * (gr - 20), P(OR, 1, stroke=7))
        c.drawCircle(gx, gy, 12, P(OR, 1))
        lab(c, 'KNOTS', gx, gy + 70, 26, LB, 1, 'center')
        counter(c, '30+ KNOTS', 900, 260, 100, OR, clamp((t - C.L(3) - 1.2) / 0.4))
        lab(c, 'OVER 34 MPH', 900, 330, 40, WH, clamp((t - C.L(4)) / 0.4), 'center', 'anton')

    def Dd(c, t, st):
        bp_open(c, 960, 540, 1.0)
        # wind arrows from the right
        for i in range(8):
            yy = 170 + i * 95
            off = (t * 260 + i * 140) % 1900
            xs = 1950 - off
            flow(c, [(xs + 300, yy), (xs, yy)], t, LB, 0, 999, 18, 0.7, 3, 0.6)
            arrowhead(c, xs, yy, math.pi, 18, LB, 0.7)
        rot = lerp(40, 0, eio(clamp((t - C.L(6)) / 2.4)))
        c.save()
        c.translate(960, 500)
        c.rotate(-rot)
        F = Frame(-546 * 0.75, 22 * 0.75, 0.75)
        carrier_top(c, F, t, jets=True, w=3)
        c.restore()
        bp_close(c)
        lab(c, 'WIND', 1700, 120, 44, LB, 1, 'center', 'anton')
        ka = clamp((t - C.L(6)) / 0.4)
        if ka > 0:
            pill(c, 'TURN INTO THE WIND', 960, 868, 40, BG1, OR, ka, accent=OR)

    def E(c, t, st):
        bp_open(c, 960, 540, zp(st, 0.02))
        # airfoil, mirrored so the air comes from the right (the bow side, into the wind)
        c.save()
        c.translate(1920, 0)
        c.scale(-1, 1)
        cx, cy = 1060, 520
        af = skia.Path()
        af.moveTo(cx - 330, cy)
        af.cubicTo(cx - 320, cy - 80, cx - 100, cy - 110, cx + 330, cy - 10)
        af.cubicTo(cx + 100, cy + 20, cx - 300, cy + 40, cx - 330, cy)
        art(c, af, 1, 5)
        a1 = clamp((t - C.L(7)) / 0.4)
        for i in range(6):
            yy = cy - 230 + i * 90
            if abs(yy - cy) < 40:
                continue
            bend = -40 if yy < cy else 10
            pts = [(560, yy), (cx - 330, yy + (bend * 0.2)), (cx, yy + bend), (cx + 400, yy + bend * 0.6), (1700, yy + bend * 0.3)]
            flow(c, pts, t, WH, 300, 90, 16, a1, 4, 0.35)
        flow(c, [(220, 420), (420, 420)], t, LB, 200, 60, 16, a1, 6, 0.5)
        flow(c, [(220, 640), (420, 640)], t, OR, 200, 60, 16, a1, 6, 0.5)
        a2 = clamp((t - C.L(8)) / 0.4)
        L = 220 * eout(a2)
        if a2 > 0:
            c.drawLine(cx - 60, cy - 120, cx - 60, cy - 120 - L, P(OR, 1, stroke=8))
            arrowhead(c, cx - 60, cy - 135 - L, -math.pi / 2, 28, OR, 1)
        c.restore()
        # labels (not mirrored)
        mx = lambda x: 1920 - x
        lab(c, 'WIND', mx(300), 380, 36, LB, a1, 'center', 'anton')
        lab(c, '+', mx(300), 520, 60, WH, a1, 'center', 'anton')
        lab(c, 'SHIP SPEED', mx(300), 600, 36, OR, a1, 'center', 'anton')
        if a2 > 0:
            lab(c, 'LIFT', mx(cx - 60) + 40, cy - 160 - L * 0.6, 40, OR, a2, 'left', 'anton')
            lab(c, 'LESS SPEED NEEDED FROM THE JET', mx(1060), 800, 34, WH, a2, 'center')
        bp_close(c)

    def Fn(c, t, st):
        z = zp(st, 0.03)
        bp_open(c, 960, 540, z)
        F = Frame(-300, 700, 1.6)
        carrier_side(c, F, t, inner=0.2, jets=False, wake=1.0, spin=1.2)
        # runway dashes on the deck
        for xx in range(560, 1080, 40):
            p0 = F(xx, 63)
            c.drawLine(p0[0], p0[1] - 2, p0[0] + 26, p0[1] - 2, P(OR, 0.9, stroke=4))
        u = clamp((st - 0.4) / 2.0)
        x = lerp(780, 1250, u ** 2)
        y = 62 + max(0, x - 1092) * 0.12
        jx, jy = F(x, y)
        jet_side(c, jx, jy, F.k, -max(0, x - 1092) * 0.04, burner=1.0 if u > 0 else 0, t=t, w=3)
        bp_close(c)
        lab(c, 'THE SHIP IS PART OF THE RUNWAY', 960, 200, 52, WH, clamp(st / 0.4), 'center', 'anton')

    shots = [(0, A), (C.cut(1), B), (C.cut(3), Cc), (C.cut(5), Dd), (C.cut(7), E), (C.cut(9), Fn)]
    return lambda c, t: run_shots(c, t, shots)


# ======================================================================= 4 CREW
def icon(c, kind, x, y, s, color, a=1.0, t=0.0):
    p = P(color, a, stroke=max(2, s * 0.08))
    if kind == 'cart':
        c.drawPath(poly([(x - s * 0.5, y - s * 0.4), (x - s * 0.35, y - s * 0.4), (x - s * 0.2, y + s * 0.15), (x + s * 0.4, y + s * 0.15),
                         (x + s * 0.5, y - s * 0.25), (x - s * 0.28, y - s * 0.25)], False), p)
        c.drawCircle(x - s * 0.1, y + s * 0.33, s * 0.08, p)
        c.drawCircle(x + s * 0.32, y + s * 0.33, s * 0.08, p)
    elif kind == 'fork':
        c.drawLine(x - s * 0.2, y - s * 0.45, x - s * 0.2, y + s * 0.45, p)
        for dx in (-0.32, -0.2, -0.08):
            c.drawLine(x + dx * s, y - s * 0.45, x + dx * s, y - s * 0.15, p)
        c.drawPath(poly([(x + s * 0.2, y + s * 0.45), (x + s * 0.2, y - s * 0.45), (x + s * 0.35, y - s * 0.2), (x + s * 0.2, y - s * 0.05)],
                        False), p)
    elif kind == 'badge':
        c.drawPath(poly([(x, y - s * 0.5), (x + s * 0.4, y - s * 0.35), (x + s * 0.35, y + s * 0.15), (x, y + s * 0.5),
                         (x - s * 0.35, y + s * 0.15), (x - s * 0.4, y - s * 0.35)]), p)
        c.drawCircle(x, y - s * 0.02, s * 0.14, p)
    elif kind == 'bolt':
        c.drawPath(poly([(x + s * 0.1, y - s * 0.5), (x - s * 0.25, y + s * 0.05), (x, y + s * 0.05), (x - s * 0.1, y + s * 0.5),
                         (x + s * 0.25, y - s * 0.05), (x, y - s * 0.05)]), p)
    elif kind == 'plane':
        c.save()
        c.translate(x, y)
        c.rotate(-30)
        jet_top(c, 0, 0, s / 60, 0, color, a, w=max(2, s * 0.06))
        c.restore()
    elif kind == 'atom':
        for k in range(3):
            c.save()
            c.translate(x, y)
            c.rotate(k * 60)
            c.drawOval(skia.Rect(-s * 0.45, -s * 0.16, s * 0.45, s * 0.16), p)
            c.restore()
        c.drawCircle(x, y, s * 0.07, P(color, a))
    elif kind == 'pot':
        c.drawPath(poly([(x - s * 0.4, y - s * 0.1), (x - s * 0.35, y + s * 0.35), (x + s * 0.35, y + s * 0.35), (x + s * 0.4, y - s * 0.1)]), p)
        c.drawLine(x - s * 0.5, y - s * 0.1, x + s * 0.5, y - s * 0.1, p)
        for dx in (-0.15, 0.05, 0.25):
            ph = math.sin(t * 3 + dx * 10) * s * 0.04
            c.drawLine(x + dx * s + ph, y - s * 0.25, x + dx * s - ph, y - s * 0.45, p)
    elif kind == 'shower':
        c.drawPath(poly([(x - s * 0.3, y + s * 0.5), (x - s * 0.3, y - s * 0.45), (x + s * 0.15, y - s * 0.45), (x + s * 0.15, y - s * 0.3)],
                        False), p)
        c.drawLine(x - s * 0.05, y - s * 0.3, x + s * 0.35, y - s * 0.3, p)
        for k in range(4):
            yy = y - s * 0.2 + ((t * 0.9 + k * 0.25) % 1.0) * s * 0.6
            c.drawLine(x + s * (0.0 + k * 0.1), yy, x + s * (0.0 + k * 0.1), yy + s * 0.08, p)
    elif kind == 'washer':
        c.drawRect(skia.Rect(x - s * 0.38, y - s * 0.45, x + s * 0.38, y + s * 0.45), p)
        c.drawCircle(x, y + s * 0.05, s * 0.22, p)
        an = t * 4
        c.drawLine(x, y + s * 0.05, x + math.cos(an) * s * 0.18, y + s * 0.05 + math.sin(an) * s * 0.18, p)
        c.drawLine(x - s * 0.38, y - s * 0.28, x + s * 0.38, y - s * 0.28, p)
    elif kind == 'crate':
        c.drawRect(skia.Rect(x - s * 0.5, y - s * 0.5, x + s * 0.5, y + s * 0.5), p)
        c.drawLine(x - s * 0.5, y - s * 0.5, x + s * 0.5, y + s * 0.5, P(color, a * 0.6, stroke=max(1.5, s * 0.05)))
        c.drawLine(x + s * 0.5, y - s * 0.5, x - s * 0.5, y + s * 0.5, P(color, a * 0.6, stroke=max(1.5, s * 0.05)))


def scene_crew(C):
    Fs = side_frame(1.62, 960, 640)

    def A(c, t, st):
        z = zp(st, 0.05)
        bp_open(c, 960, 600, z)
        pv = clamp((t - C.L(0) - 0.2) / 2.6)
        carrier_side(c, Fs, t, inner=1.0, people=pv)
        bp_close(c)
        counter(c, fmt(4500 * eout(pv)), 960, 830, 110, OR, clamp(st / 0.3))
        lab(c, 'PEOPLE ON BOARD', 1110, 800, 34, WH, clamp(st / 0.3), 'left', 'anton')
        a1 = clamp((t - C.L(1)) / 0.4)
        lab(c, "SHIP'S CREW  ·  AIR WING  ·  STAFF", 540, 250, 30, WH, a1, 'center')

    def B(c, t, st):
        bp_open(c, 960, 540, zp(st, 0.02))
        # sea + intake
        c.drawRect(skia.Rect(-100, 760, 2100, 1200), P(SEA, 0.6))
        pth = skia.Path()
        xx = -100
        pth.moveTo(xx, 760)
        while xx < 2100:
            pth.lineTo(xx, 760 + 4 * math.sin(xx * 0.02 + t * 2))
            xx += 12
        c.drawPath(pth, P(LB, 0.8, stroke=2.5))
        a3 = clamp((t - C.L(3)) / 0.4)
        flow(c, [(260, 820), (260, 600), (430, 600)], t, LB, 140, 60, 14, max(0.25, a3), 7, 0.5)
        lab(c, 'SEAWATER IN', 260, 870, 30, LB, 1, 'center')
        # boiler
        b = skia.Path()
        b.addRRect(skia.RRect.MakeRectXY(skia.Rect(430, 450, 720, 700), 30, 30))
        art(c, b, 1, 5)
        hv = clamp((t - C.L(3) - 0.6) / 0.6)
        c.drawRect(skia.Rect(450, 640, 700, 690), P(OR, 0.25 + 0.6 * hv))
        c.drawRect(skia.Rect(450, 600, 700, 690), P(OR, 0.4 * hv, blur=20))
        rnd = random.Random(2)
        for k in range(18):
            ph = (t * 0.9 + rnd.random()) % 1.0
            c.drawCircle(rnd.uniform(460, 690), lerp(690, 470, ph), 3 + 5 * ph, P(WH, hv * (1 - ph) * 0.8, stroke=2))
        lab(c, 'BOIL', 575, 745, 32, OR, hv, 'center', 'anton')
        # steam pipe
        flow(c, [(575, 450), (575, 300), (1000, 300), (1000, 380)], t, WH, 160, 60, 14, hv, 8, 0.4)
        lab(c, 'STEAM', 790, 280, 30, WH, hv, 'center')
        # condenser
        ca = clamp((t - C.L(3) - 1.6) / 0.6)
        cd = skia.Path()
        cd.addRRect(skia.RRect.MakeRectXY(skia.Rect(880, 380, 1120, 560), 24, 24))
        art(c, cd, 1, 5)
        for i in range(6):
            yy = lerp(410, 530, i / 5)
            c.drawLine(900, yy, 1100, yy, P(LB, 0.8, stroke=3))
        lab(c, 'COOL', 1000, 605, 32, LB, ca, 'center', 'anton')
        # drops into tank
        for k in range(6):
            ph = (t * 1.2 + k / 6) % 1.0
            dx = 1220 + (k % 3) * 40
            c.drawCircle(dx, lerp(470, 560, ph), 7, P(LB, ca * (1 - ph * 0.3)))
        flow(c, [(1120, 470), (1210, 470)], t, LB, 120, 50, 12, ca, 6, 0.4)
        tk = skia.Rect(1180, 560, 1460, 760)
        c.drawRect(tk, P(LB, 1, stroke=5))
        lvl = 0.15 + 0.6 * clamp((t - C.L(3) - 2.0) / 3.0)
        c.drawRect(skia.Rect(1185, 760 - 195 * lvl, 1455, 755), P(LB, 0.35))
        lab(c, 'FRESH WATER', 1320, 820, 32, WH, ca, 'center', 'anton')
        flow(c, [(720, 670), (800, 670), (800, 820)], t, LB2, 80, 50, 12, hv, 5, 0.4)
        lab(c, 'SALT LEFT BEHIND', 820, 870, 24, LB2, hv, 'left')
        bp_close(c)

    def Cc(c, t, st):
        bp_open(c, 960, 540, zp(st, 0.02))
        bp_close(c)
        u = eout(clamp(st / 2.2))
        counter(c, fmt(400000 * u), 960, 260, 140, OR, clamp(st / 0.3), 'GALLONS OF FRESH WATER, EVERY DAY', 32)
        a5 = clamp((t - C.L(5)) / 0.4)
        if a5 > 0:
            x0, y0, x1, y1 = 460, 440, 1460, 840
            c.drawRect(skia.Rect(x0, y0, x1, y1), P(LB, a5, stroke=5))
            for i in range(1, 8):
                yy = lerp(y0, y1, i / 8)
                c.drawLine(x0 + 20, yy, x1 - 20, yy, P(LB2, 0.5 * a5, stroke=2))
            fl = 0.6 * eout(clamp((t - C.L(5) - 0.3) / 2.2))
            c.drawRect(skia.Rect(x0 + 4, y0 + 4, x0 + 4 + (x1 - x0 - 8) * fl, y1 - 4), P(LB, 0.35 * a5))
            c.drawLine(x0 + 4 + (x1 - x0 - 8) * fl, y0, x0 + 4 + (x1 - x0 - 8) * fl, y1, P(OR, a5, stroke=4))
            lab(c, 'OLYMPIC POOL', 960, y0 - 18, 32, WH, a5, 'center')
            lab(c, 'MORE THAN HALF', x0 + (x1 - x0) * fl - 14, (y0 + y1) / 2 + 14, 40, OR, clamp((t - C.L(5) - 1.6) / 0.4),
                'right', 'anton')

    def Dd(c, t, st):
        bp_open(c, 960, 540, zp(st, 0.02))
        tk = skia.Rect(160, 380, 400, 640)
        c.drawRect(tk, P(LB, 1, stroke=5))
        c.drawRect(skia.Rect(165, 450, 395, 635), P(LB, 0.35))
        lab(c, 'FRESH WATER', 280, 690, 28, WH, 1, 'center')
        items = [('atom', 'REACTOR PLANTS'), ('pot', 'KITCHENS'), ('shower', 'SHOWERS'), ('washer', 'LAUNDRY')]
        for i, (kind, name) in enumerate(items):
            yy = 200 + i * 175
            t0 = C.L(6) + C.ld[6] * (0.1 + i * 0.2)
            u = clamp((t - t0) / 0.5)
            flow(c, [(400, 510), (560, 510), (560, yy), (1060, yy)], t, LB, 160, 60, 13, u, 6, 0.45, u)
            k = pop(t, t0 + 0.3, 0.35)
            if k > 0:
                c.save()
                c.translate(1160, yy)
                c.scale(k, k)
                c.drawCircle(0, 0, 70, P(HULLF, 1))
                c.drawCircle(0, 0, 70, P(OR, 1, stroke=4))
                icon(c, kind, 0, 0, 90, WH, 1, t)
                c.restore()
                lab(c, name, 1260, yy + 14, 40, WH, clamp(k), 'left', 'anton')
        bp_close(c)

    def E(c, t, st):
        bp_open(c, 960, 540, zp(st, 0.02))
        bp_close(c)
        items = [('cart', 'STORE'), ('fork', 'RESTAURANT'), ('badge', 'POLICE STATION'), ('bolt', 'POWER PLANT'), ('plane', 'AIRPORT')]
        for i, (kind, name) in enumerate(items):
            t0 = C.L(7) + C.ld[7] * (0.08 + i * 0.17)
            k = pop(t, t0, 0.35)
            x = 260 + i * 350
            y = 330
            if k <= 0:
                continue
            c.save()
            c.translate(x, y)
            c.scale(k, k)
            rrect(c, -140, -130, 140, 130, 24, P(HULLF, 1))
            rrect(c, -140, -130, 140, 130, 24, P(OR, 1, stroke=4))
            icon(c, kind, 0, -10, 130, WH, 1, t)
            c.restore()
            lab(c, name, x, y + 185, 34, WH, clamp(k), 'center', 'anton')
        lab(c, 'ALL IN ONE SHIP', 960, 135, 44, LB, clamp((t - C.L(7)) / 0.4), 'center', 'anton')
        a8 = clamp((t - C.L(8)) / 0.4)
        if a8 > 0:
            n = int(26 * eout(clamp((t - C.L(8)) / 1.8)))
            for i in range(n):
                r_, c_ = divmod(i, 13)
                icon(c, 'crate', 450 + c_ * 78, 820 - r_ * 78, 64, LB, a8)
            lab(c, 'HUNDREDS OF THOUSANDS OF POUNDS OF FOOD', 960, 650, 32, OR, a8, 'center')

    shots = [(0, A), (C.cut(2), B), (C.cut(4), Cc), (C.cut(6), Dd), (C.cut(7), E)]
    return lambda c, t: run_shots(c, t, shots)


# ======================================================================= 5 ISLAND
def scene_island(C):
    Fs = side_frame(1.5, 960, 640)
    foc = Fs(ISL_X + 44, 110)

    def A(c, t, st):
        z = lerp(1.0, 2.4, eio(clamp(st / 3.2)))
        bp_open(c, foc[0], foc[1], z)
        carrier_side(c, Fs, t, inner=0.5, hi={'island': clamp((st - 0.8) / 0.6)}, w=4 / z ** 0.4)
        c.restore()
        p = tp(Fs(ISL_X + 88, 104), foc[0], foc[1], z)
        callout(c, p[0], p[1], p[0] + 200, p[1] - 160, 'THE ISLAND', (st - 1.2) / 0.8, OR, 40)
        vignette(c, 0.42)

    def B(c, t, st):
        F = top_frame(1.4, 960, 520)
        bp_open(c, 960, 520, zp(st, 0.03))
        carrier_top(c, F, t, hi={'island': 1.0})
        bp_close(c)
        p = F(ISL_X + 44, -98)
        callout(c, p[0], p[1], p[0] - 120, 860, 'STARBOARD (RIGHT) SIDE', clamp(st / 0.8), OR, 34)
        bx = F(1092, 0)[0]
        flow(c, [(1450, 860), (1700, 860)], t, WH, 0, 999, 22, clamp(st / 0.5), 5, 0.9)
        arrowhead(c, 1710, 860, 0, 22, WH, clamp(st / 0.5))
        lab(c, 'BOW', 1580, 835, 30, WH, clamp(st / 0.5), 'center')

    def Cc(c, t, st):
        z = zp(st, 0.04)
        bp_open(c, 960, 540, z)
        k = 4.4
        F = Frame(960 - (ISL_X + 44) * k, 800 + 62 * k, k)
        # deck line
        c.drawLine(-200, 800, 2200, 800, P(LB, 1, stroke=5))
        c.drawRect(skia.Rect(-200, 800, 2200, 900), P(HULLF, 0.9))
        bh = clamp((t - C.L(2)) / 0.4)
        ph = clamp((t - C.L(3)) / 0.4)
        draw_island(c, F, 0, 1.0, 0.0, w=5, bridge_hi=bh * (1 - 0.6 * ph), prifly_hi=ph)
        scale_person(c, F(ISL_X + 110, 62)[0], 800, 6 * k)
        lab(c, '6 FT', F(ISL_X + 110, 62)[0], 800 - 6 * k - 12, 22, LB, 1, 'center')
        # radio waves to a jet (line 4)
        ra = clamp((t - C.L(4)) / 0.4)
        sx, sy = F(ISL_X + 74, 136)
        if ra > 0:
            jx, jy = 1640, 300
            jet_side(c, jx + 30 * math.sin(t), jy, 4.0, -4, a=ra, w=3)
            for kk in range(4):
                ph_ = (t * 0.8 + kk / 4) % 1.0
                r = 40 + ph_ * 380
                c.drawArc(skia.Rect(sx - r, sy - r, sx + r, sy + r), -40, 40, False, P(OR, ra * (1 - ph_), stroke=4))
        bp_close(c)
        b = tp(F(ISL_X + 4, 119), 960, 540, z)
        callout(c, b[0], b[1], b[0] - 230, b[1] + 120, 'BRIDGE', (t - C.L(2)) / 0.8, WH, 34, 'STEERS THE SHIP')
        p = tp(F(ISL_X + 4, 134), 960, 540, z)
        callout(c, p[0], p[1], p[0] - 230, p[1] - 110, 'PRIMARY FLIGHT CONTROL', (t - C.L(3)) / 0.8, OR, 34, 'RUNS THE FLIGHT DECK')
        q = tp(F(ISL_X + 84, 132), 960, 540, z)
        callout(c, q[0], q[1], q[0] + 170, q[1] + 140, 'THE AIR BOSS', (t - C.L(4)) / 0.8, OR, 36, 'TALKS TO PILOTS BY RADIO')

    def Dd(c, t, st):
        F0 = top_frame(2.4, 960, 520)
        fx, fy = F0(ISL_X + 110, -40)
        F = Frame(F0.X + 960 - fx, F0.Y + 520 - fy, F0.k)
        bp_open(c, 960, 520, zp(st, 0.02))
        u = eio(clamp((st - 0.6) / 2.0))
        carrier_top(c, F, t, hi={'island': 1.0}, island_dx=140 * (1 - u), island_ghost=140, jets=False, elevs=False)
        bp_close(c)
        y = F(0, -98)[1] + 70
        x0 = F(ISL_X + 44, 0)[0]
        x1 = F(ISL_X + 44 + 140, 0)[0]
        dim_h(c, x0, x1, y, '140 FT AFT', clamp((st - 2.4) / 0.8), size=38, below=True)
        lab(c, 'OLDER DESIGN', x1, F(0, -60)[1] + 4, 24, LB, clamp(st / 0.4), 'center')
        if st > 0:
            pill(c, 'SMALLER, AND FURTHER BACK', 960, 200, 46, BG1, WH, clamp(st / 0.4), accent=LB)

    def E(c, t, st):
        F = top_frame(2.6, 960, 560)
        PIT = [(900, -50, 200), (980, -40, 200)]
        fx, fy = F(560, -40)
        z = 1.0
        bp_open(c, 960, 560, zp(st, 0.02))
        c.translate(960 - fx, 560 - fy)
        jl = [(900, -50, 200), (980, -40, 200)]
        carrier_top(c, F, t, jets=True, jet_list=jl, hi={'island': 0.4})
        fa = clamp((t - C.L(6)) / 0.5)
        zone = F.rpath(400, -100, 700, -20)
        glow(c, zone, fa * 0.7, 0.15, 3)
        # jets pulling into pit stop spots
        for i, (sx, sy) in enumerate(((450, -60), (560, -60), (670, -60))):
            t0 = C.L(7) + i * 0.6
            u = eout(clamp((t - t0) / 1.4))
            jx, jy = F(lerp(sx - 160, sx, u), lerp(sy + 60, sy, u))
            jet_top(c, jx, jy, F.k, lerp(-30, 0, u), LB, 1.0 if t > C.L(6) else 0.0, hi=0.6 if u > 0.99 else 0)
            if u > 0.99:
                k = clamp((t - t0 - 1.4) / 0.4)
                px, py = F(sx, sy - 30)
                # fuel drop + weapons box
                c.drawPath(poly([(px - 40, py + 24), (px - 50, py + 40), (px - 40, py + 50), (px - 30, py + 40)]), P(OR, k))
                c.drawRect(skia.Rect(px + 26, py + 24, px + 54, py + 48), P(OR, k, stroke=3))
                rr = 30
                c.drawArc(skia.Rect(px - rr, py - 90 - rr, px + rr, py - 90 + rr), -90, 360 * ((t - t0) * 0.4 % 1.0), False,
                          P(OR, k, stroke=5))
        bp_close(c)
        if fa > 0:
            pill(c, 'FREED-UP DECK SPACE', 960, 200, 44, BG1, OR, fa, accent=OR)
        k7 = clamp((t - C.L(7)) / 0.4)
        if k7 > 0:
            pill(c, 'REFUEL + REARM IN ONE STOP', 960, 862, 42, BG1, WH, k7, accent=LB)

    def Fn(c, t, st):
        bp_open(c, 960, 540, zp(st, 0.02))
        bp_close(c)
        lab(c, 'FLIGHTS PER DAY', 960, 250, 54, WH, clamp(st / 0.4), 'center', 'anton')
        u1 = eout(clamp((st - 0.2) / 0.8))
        u2 = eout(clamp((st - 0.8) / 1.0))
        unit = 900
        for (nm, y, f, u, colr) in (('NIMITZ CLASS', 430, 1.0, u1, LB), ('FORD CLASS', 620, 1.33, u2, OR)):
            lab(c, nm, 420, y + 15, 34, colr, clamp(st / 0.4), 'right', 'anton')
            if u > 0:
                r = poly([(450, y - 45), (450 + unit * f * u, y - 45), (450 + unit * f * u, y + 45), (450, y + 45)])
                if colr == OR:
                    glow(c, r, 1, 0.35, 3)
                else:
                    c.drawPath(r, P(LB, 0.3))
                    c.drawPath(r, P(LB, 1, stroke=3))
        lab(c, 'ABOUT 1/3 MORE', 1640, 760, 50, OR, clamp((st - 1.8) / 0.4), 'right', 'anton')
        lab(c, 'US NAVY ESTIMATE', 1640, 800, 24, LB, clamp((st - 1.8) / 0.4), 'right')

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cc), (C.cut(5), Dd), (C.cut(6), E), (C.cut(8), Fn)]
    return lambda c, t: run_shots(c, t, shots)


# ======================================================================= 6 FLIGHT DECK
def scene_deck(C):
    F = top_frame(1.45, 960, 540)

    def A(c, t, st):
        lz = eio(clamp((t - C.L(1)) / 1.6))
        fx, fy = F(200, 20)
        z = lerp(1.0, 1.9, lz)
        bp_open(c, lerp(960, fx, lz), lerp(540, fy, lz), z)
        da = clamp((t - C.L(0) - 0.2) / 0.6) * (1 - lz)
        carrier_top(c, F, t, hi={'deck': da}, jets=False)
        if lz > 0:
            s_ = lerp(-300, 40, clamp((t - C.L(1)) / 2.4))
            jx, jy = F(*ang_pt(s_, 0))
            jet_top(c, jx, jy, F.k, -9, LB, lz, hi=1.0)
        bp_close(c)
        counter(c, 'ABOUT 5 ACRES', 960, 210, 100, OR, da * (1 - clamp(lz * 4)))

    def B(c, t, st):
        bp_open(c, 960, 540, zp(st, 0.02))
        r2 = clamp((t - C.L(2)) / 0.4)
        r3 = clamp((t - C.L(3)) / 0.4)
        r4 = clamp((t - C.L(4)) / 0.4)
        carrier_top(c, F, t, hi={'cats': max(r3, r2 * 0.6), 'landing': max(r4, r2 * 0.6)}, jet_list=PARKED[:4] + PARKED[6:8])
        # launches on line 3
        if t > C.L(3):
            for i, (p0, p1) in enumerate((((760, 22), (1300, 22)), (ang_pt(430, 2), ang_pt(980, 30)))):
                u = clamp((t - C.L(3) - 0.3 - i * 0.7) / 1.4)
                if 0 < u < 1:
                    x = lerp(p0[0], p1[0], u ** 2)
                    y = lerp(p0[1], p1[1], u ** 2)
                    sx, sy = F(x, y)
                    ang = math.degrees(math.atan2(-(p1[1] - p0[1]), p1[0] - p0[0]))
                    jet_top(c, sx, sy, F.k, ang, LB, 1 - clamp((u - 0.85) / 0.15), hi=1.0)
        # landing on line 4
        if C.L(4) < t < C.L(5):
            u = clamp((t - C.L(4)) / (C.ld[4] + 0.3))
            s_ = lerp(-260, 300, 1 - (1 - u) ** 2)
            sx, sy = F(*ang_pt(s_, 0))
            jet_top(c, sx, sy, F.k, -9, LB, 1, hi=1.0)
        # bolter on line 5
        if t >= C.L(5):
            u = clamp((t - C.L(5)) / 3.0)
            s_ = lerp(-200, 1250, u)
            sx, sy = F(*ang_pt(s_, 0))
            sc = 1 + max(0, s_ - 720) / 900
            jet_top(c, sx, sy, F.k * sc, -9, LB, 1 - clamp((u - 0.85) / 0.15), hi=1.0)
            pd = P(WH, 0.7, stroke=3)
            pd.setPathEffect(skia.DashPathEffect.Make([16, 12], -t * 40))
            go = skia.Path()
            go.moveTo(*F(*ang_pt(720, 0)))
            go.cubicTo(*F(*ang_pt(1000, 30)), *F(*ang_pt(1100, 260)), *F(*ang_pt(800, 330)))
            c.drawPath(go, pd)
        bp_close(c)
        lab(c, 'LAUNCH', F(1000, 22)[0], F(0, 60)[1] - 60, 40, OR, r3, 'center', 'anton')
        lab(c, 'LAND', F(*ang_pt(80, 0))[0] - 40, F(*ang_pt(80, 60))[1] - 60, 40, OR, r4, 'center', 'anton')
        lab(c, 'TWO RUNWAYS', 960, 200, 50, WH, r2, 'center', 'anton')
        lab(c, 'MISSED? GO AROUND', 1500, 200, 36, WH, clamp((t - C.L(5)) / 0.4), 'center', 'anton')

    Fs = side_frame(1.5, 960, 600)
    foc = Fs(620, 48)

    def Cc(c, t, st):
        z = lerp(1.2, 2.0, eio(clamp(st / 2.0)))
        bp_open(c, foc[0], foc[1], z)
        ev = clamp((t - C.L(7) - 0.3) / 2.0)
        carrier_side(c, Fs, t, inner=1.0, hi={'hangar': clamp(st / 0.6), 'elev': clamp((t - C.L(7)) / 0.4)}, elev=(0, eio(ev)),
                     jets=True, deck_jets=[(130, 1), (205, 1), (700, -1), (930, 1)], w=4 / z ** 0.4)
        # jets parked in the hangar
        for jx in (330, 400, 620, 690, 760):
            x_, y_ = Fs(jx, 34)
            jet_side(c, x_, y_, Fs.k, 0, a=1, w=1.6)
        # jet riding the elevator
        ex = (ELEV_X[0][0] + ELEV_X[0][1]) / 2
        x_, y_ = Fs(ex, lerp(34, 62, eio(ev)))
        jet_side(c, x_, y_, Fs.k, 0, a=1, w=1.6, hi=1.0)
        c.restore()
        h = tp(Fs(600, 46), foc[0], foc[1], z)
        callout(c, h[0], h[1], h[0] + 160, h[1] + 230, 'HANGAR', (st - 0.4) / 0.8, OR, 36)
        e = tp(Fs(ex, 62), foc[0], foc[1], z)
        callout(c, e[0], e[1] - 40, e[0] + 230, e[1] - 230, '3 ELEVATORS', (t - C.L(7)) / 0.8, OR, 36, 'OLDER CARRIERS: 4')
        vignette(c, 0.42)

    def Dd(c, t, st):
        bp_open(c, 960, 540, zp(st, 0.02))
        # deck stack cross-section
        levels = [(170, 'FLIGHT DECK'), (330, 'HANGAR'), (800, 'MAGAZINES')]
        for y, nm in levels:
            c.drawLine(150, y, 1350, y, P(LB, 1, stroke=5 if nm != 'HANGAR' else 3))
            lab(c, nm, 160, y - 12 if nm != 'MAGAZINES' else y + 40, 26, LB, 1, 'left')
        for y in range(400, 780, 60):
            c.drawLine(150, y, 1350, y, P(LB2, 0.35, stroke=1.5))
        c.drawRect(skia.Rect(150, 690, 1350, 800), P(OR, 0.08))
        shafts = [(330 + i * 140, 330, 800) for i in range(7)] + [(400 + i * 280, 170, 330) for i in range(4)]
        for i, (x, top, bot) in enumerate(shafts):
            c.drawRect(skia.Rect(x - 28, top, x + 28, bot), P(LB, 1, stroke=3))
            ph = ((t - C.L(8)) * (0.3 if bot == 800 else 0.5) + i * 0.37) % 1.0
            y = lerp(bot - 6, top + 34, eio(ph))
            plat = poly([(x - 25, y - 30), (x + 25, y - 30), (x + 25, y), (x - 25, y)])
            glow(c, plat, 1.0, 0.4, 3)
            icon(c, 'crate', x, y - 15, 24, WH, 1)
        lab(c, '7 FROM THE MAGAZINES', 760, 860, 28, LB, clamp((t - C.L(8)) / 0.4), 'center')
        lab(c, '4 UP TO THE FLIGHT DECK', 820, 140, 28, LB, clamp((t - C.L(8)) / 0.4), 'center')
        bp_close(c)
        lab(c, '11 WEAPONS ELEVATORS', 1640, 260, 46, OR, clamp((t - C.L(8)) / 0.4), 'center', 'anton')
        a9 = clamp((t - C.L(9)) / 0.4)
        if a9 > 0:
            for (nm, val, y, colr) in (('OLDER', 10000, 480, LB), ('FORD', 24000, 640, OR)):
                u = eout(clamp((t - C.L(9) - (0 if nm == 'OLDER' else 0.6)) / 1.0))
                w = 360 * val / 24000 * u
                r = poly([(1450, y - 30), (1450 + w, y - 30), (1450 + w, y + 30), (1450, y + 30)])
                if colr == OR:
                    glow(c, r, a9, 0.35, 3)
                else:
                    c.drawPath(r, P(LB, 0.3 * a9))
                    c.drawPath(r, P(LB, a9, stroke=3))
                lab(c, nm, 1450, y - 44, 26, colr, a9, 'left')
                lab(c, '%s LB' % fmt(val), 1450, y + 76, 34, colr, a9 * clamp(u * 2), 'left', 'anton')

    def E(c, t, st):
        bp_open(c, 960, 540, zp(st, 0.02))
        bp_close(c)
        n = int(76 * eout(clamp(st / 2.4)))
        for i in range(76):
            r_, c_ = divmod(i, 19)
            x, y = 205 + c_ * 84, 360 + r_ * 120
            jet_top(c, x, y, 1.3, -90, OR if i < n else LB2, 1.0 if i < n else 0.25, w=2)
        counter(c, '75+ AIRCRAFT', 960, 250, 110, OR, clamp(st / 0.3))

    shots = [(0, A), (C.cut(2), B), (C.cut(6), Cc), (C.cut(8), Dd), (C.cut(10), E)]
    return lambda c, t: run_shots(c, t, shots)


# ======================================================================= 7 CATAPULT
def scene_catapult(C):
    def A(c, t, st):
        z = zp(st, 0.03)
        bp_open(c, 960, 540, z)
        F = Frame(-850, 700, 2.2)
        carrier_side(c, F, t, inner=0.3, jets=False, hi={'cat': 0.7})
        u = clamp((st - 0.9) / 1.9)
        x = lerp(790, 1300, u ** 2)
        y = 62 + max(0, x - 1092) * 0.1
        jx, jy = F(x, y)
        jet_side(c, jx, jy, F.k, -max(0, x - 1092) * 0.04, burner=1.0, t=t, w=3.5, bar=u == 0)
        bp_close(c)
        lab(c, 'THE LAUNCH', 960, 230, 70, WH, clamp(st / 0.4), 'center', 'anton')

    def B(c, t, st):
        bp_open(c, 960, 540, zp(st, 0.02))
        # steam catapult: cylinder + piston
        y = 560
        x0, x1 = 200, 1500
        c.drawRect(skia.Rect(x0, y - 40, x1, y + 40), P(LB, 1, stroke=5))
        c.drawLine(x0, 470, x1 + 120, 470, P(LB, 1, stroke=5))
        lab(c, 'DECK', x1 + 130, 480, 26, LB, 1, 'left')
        u = ((st * 0.55) % 1.2) / 1.0
        u = clamp(u)
        px = lerp(x0 + 60, x1 - 60, u ** 2)
        c.drawRect(skia.Rect(x0 + 4, y - 36, px - 30, y + 36), P(WH, 0.25))
        rnd = random.Random(5)
        for k in range(30):
            sx = rnd.uniform(x0 + 10, max(x0 + 11, px - 40))
            c.drawCircle(sx, y + rnd.uniform(-26, 26), rnd.uniform(5, 14), P(WH, 0.35, stroke=2))
        piston = poly([(px - 30, y - 36), (px + 30, y - 36), (px + 30, y + 36), (px - 30, y + 36)])
        glow(c, piston, 1, 0.5, 3)
        c.drawLine(px, y - 36, px, 470, P(OR, 1, stroke=6))
        jet_side(c, px + 20, 470, 4.0, 0, w=2.5)
        flow(c, [(120, 700), (120, 560), (200, 560)], t, WH, 160, 60, 14, 1, 8, 0.4)
        lab(c, 'STEAM FROM THE REACTORS', 120, 760, 30, WH, 1, 'left')
        lab(c, 'STEAM CATAPULT', 200, 400, 54, WH, clamp(st / 0.4), 'left', 'anton')
        lab(c, 'OLDER CARRIERS', 200, 330, 30, LB, clamp(st / 0.4), 'left')
        bp_close(c)

    def Cc(c, t, st):
        bp_open(c, 960, 540, zp(st, 0.02))
        k = 3.3
        F = Frame(960 - 915 * k, 470 + 62 * k, k)
        carrier_side(c, F, t, inner=0.25, jets=False, water=False)
        # track coils under the deck
        n = 30
        for i in range(n):
            x = lerp(770, 1066, i / (n - 1))
            r = F.rect(x - 3.5, 54, x + 3.5, 59)
            c.drawRect(r, P(OR, 0.5))
            c.drawRect(r, P(OR, 1, stroke=2))
        bp_close(c)
        lab(c, 'EMALS', 960, 210, 90, OR, clamp(st / 0.4), 'center', 'anton')
        lab(c, 'ELECTROMAGNETIC AIRCRAFT LAUNCH SYSTEM', 960, 265, 30, WH, clamp(st / 0.4), 'center')
        x0 = F(770, 0)[0]
        x1 = F(1066, 0)[0]
        a3 = clamp((t - C.L(3)) / 0.4)
        if a3 > 0:
            dim_h(c, max(70, x0), min(1850, x1), F(0, 59)[1] + 60, 'ABOUT 300 FT', C.p(3, t) * 1.6, size=40, below=True)
            fx0, fx1 = max(80, x0), min(1840, x1)
            fy = 330
            r = skia.Rect(fx0, fy, fx1, fy + 90)
            c.drawRect(r, P(OR, 0.15 * a3))
            c.drawRect(r, P(OR, a3, stroke=3))
            for kk in range(1, 10):
                xx = lerp(fx0, fx1, kk / 10)
                c.drawLine(xx, fy, xx, fy + 90, P(OR, 0.5 * a3, stroke=1.5))
            lab(c, 'A FOOTBALL FIELD', (fx0 + fx1) / 2, fy + 58, 34, WH, a3, 'center', 'anton')

    def Dd(c, t, st):
        bp_open(c, 960, 540, 1.0)
        u = eio(clamp((st - 0.4) / 2.0))
        n = 24
        cx, cy, R = 960, 470, 230
        sp = 1400 / (n - 1)
        rot = (1 - u) * st * 0.6
        for i in range(n):
            th = rot + i * 2 * math.pi / n
            px0, py0 = cx + math.cos(th) * R, cy + math.sin(th) * R
            px1, py1 = 260 + i * sp, 600
            x, y = lerp(px0, px1, u), lerp(py0, py1, u)
            ang = lerp(math.degrees(th) + 90, 0, u)
            c.save()
            c.translate(x, y)
            c.rotate(ang)
            r = skia.Rect(-20, -16, 20, 16)
            c.drawRect(r, P(OR, 0.4))
            c.drawRect(r, P(OR, 1, stroke=3))
            c.restore()
        # rotor -> shuttle
        ra = 1 - u
        if ra > 0:
            c.drawCircle(cx, cy, R - 60, P(LB, ra, stroke=4))
            for kk in range(4):
                an = st * 2 + kk * math.pi / 2
                c.drawLine(cx, cy, cx + math.cos(an) * (R - 60), cy + math.sin(an) * (R - 60), P(LB, ra, stroke=3))
        if u > 0.5:
            sh = poly([(260, 545), (380, 545), (380, 572), (260, 572)])
            glow(c, sh, clamp((u - 0.5) * 2), 0.5, 3)
        bp_close(c)
        lab(c, 'ELECTRIC MOTOR', 960, 160, 46, WH, ra, 'center', 'anton')
        lab(c, 'UNROLLED FLAT: A LINEAR MOTOR', 960, 780, 46, OR, clamp((u - 0.6) * 3), 'center', 'anton')

    def E(c, t, st):
        bp_open(c, 960, 540, zp(st, 0.02))
        y = 620
        n = 22
        x0, x1 = 120, 1800
        c.drawLine(60, 470, 1860, 470, P(LB, 1, stroke=5))
        c.drawLine(60, 488, 1860, 488, P(LB2, 0.6, stroke=2))
        lab(c, 'FLIGHT DECK', 1790, 450, 26, LB, 1, 'right')
        hooked = t >= C.L(6)
        if not hooked:
            u = ((t - C.L(5)) / 2.6) % 1.0
        else:
            u = 0.08 + 0.02 * math.sin(t * 2)
        sx = lerp(x0 + 60, x1 - 100, u)
        for i in range(n):
            x = lerp(x0, x1, i / (n - 1))
            act = clamp(1 - abs(x - sx - 50) / 160)
            r = skia.Rect(x - 30, y - 34, x + 30, y + 34)
            c.drawRect(r, P(OR, 0.12 + 0.6 * act))
            c.drawRect(r, P(OR if act > 0.2 else LB, 1, stroke=3))
            if act > 0.2:
                for kk in range(2):
                    rr = 50 + kk * 26
                    c.drawArc(skia.Rect(x - rr, y - rr, x + rr, y + rr), 200, 140, False, P(OR, 0.5 * act, stroke=2))
        lab(c, 'COILS SWITCH ON IN SEQUENCE', 960, 790, 36, OR, clamp((t - C.L(5)) / 0.4), 'center', 'anton')
        sh = poly([(sx - 60, y - 70), (sx + 60, y - 70), (sx + 60, y - 44), (sx - 60, y - 44)])
        glow(c, sh, 1, 0.6, 3)
        c.drawLine(sx + 40, y - 70, sx + 40, 470, P(OR, 1, stroke=8))
        lab(c, 'SHUTTLE', sx, y - 92 if not hooked else y + 110, 30, WH, 1, 'center')
        if hooked:
            ha = clamp((t - C.L(6)) / 0.4)
            jet_side(c, sx + 40 - 20 * 6.0, 470, 6.0, 0, a=ha, w=3.5, bar=False)
            c.drawLine(sx + 40, 470, sx + 40 - 2 * 6.0, 470 - 4 * 6.0, P(OR, ha, stroke=7))
            callout(c, sx + 40, 460, sx + 300, 300, 'NOSE GEAR HOOKED ON', (t - C.L(6) - 0.2) / 0.8, OR, 34)
        bp_close(c)

    def Fr(c, t, st):
        bp_open(c, 960, 540, zp(st, 0.02))
        charge = clamp((t - C.L(7)) / C.ld[7])
        burst = clamp((t - C.L(8)) / 2.5)
        level = charge * (1 - burst)
        spin = 2 + 10 * charge * (1 - 0.7 * burst)
        for i in range(4):
            cx, cy = 360 + i * 400, 380
            R = 120
            c.drawCircle(cx, cy, R, P(HULLF, 1))
            c.drawCircle(cx, cy, R, P(LB, 1, stroke=5))
            for kk in range(6):
                an = t * spin * 0.5 + kk * math.pi / 3
                c.drawLine(cx, cy, cx + math.cos(an) * R, cy + math.sin(an) * R, P(LB, 0.9, stroke=3))
            c.drawArc(skia.Rect(cx - R - 18, cy - R - 18, cx + R + 18, cy + R + 18), -90, 360 * level, False, P(OR, 1, stroke=8))
            if burst > 0 and burst < 1:
                bolt(c, cx, cy + R + 10, cx + 40, 690, t, OR, 1 - burst * 0.6, seed=i)
        # track at the bottom
        c.drawLine(120, 720, 1800, 720, P(OR, 0.4 + 0.6 * (burst > 0 and burst < 1), stroke=10))
        bp_close(c)
        k8 = clamp((t - C.L(8)) / 0.4)
        lab(c, '4 SPINNING ROTORS STORE ENERGY', 960, 170, 42, WH, clamp((t - C.L(7)) / 0.4) * (1 - k8), 'center', 'anton')
        if t > C.L(8):
            secs = 2.5 * burst
            counter(c, '%.1f S' % secs, 960, 830, 90, OR, clamp((t - C.L(8)) / 0.3))
            lab(c, 'RELEASED IN 2 TO 3 SECONDS', 960, 170, 42, OR, k8, 'center', 'anton')

    def G(c, t, st):
        z = zp(st, 0.02)
        bp_open(c, 960, 540, z)
        F = Frame(-1000, 680, 2.4)
        carrier_side(c, F, t, inner=0.3, jets=False, hi={'cat': 0.8})
        T0 = C.L(9) + 0.3
        u = clamp((t - T0) / 3.0)
        x = lerp(780, 1066, u ** 2) if u < 1 else 1066 + (t - T0 - 3.0) * 190
        y = 62 + max(0, x - 1092) * 0.12
        jx, jy = F(x, y)
        a_jet = 1.0 if x < 1420 else clamp(1 - (x - 1420) / 60)
        jet_side(c, jx, jy, F.k, -max(0, x - 1092) * 0.04, burner=1.0 if u > 0 else 0.3, t=t, w=3.5, a=a_jet)
        # next jet rolls on (line 10)
        if t > C.L(10):
            v = eout(clamp((t - C.L(10)) / 2.0))
            nx, ny = F(lerp(640, 780, v), 62)
            jet_side(c, nx, ny, F.k, 0, w=3.5)
        bp_close(c)
        mph = 150 * clamp(u) if u < 1 else 150
        counter(c, '%d MPH' % round(mph), 1450, 260, 110, OR, clamp((t - C.L(9)) / 0.3), 'IN ABOUT 2 TO 3 SECONDS', 26)
        lab(c, '100,000 LB AIRCRAFT', 480, 230, 44, WH, clamp((t - C.L(9)) / 0.4), 'center', 'anton')
        if t > C.L(10):
            a = clamp((t - C.L(10)) / 0.4)
            cx, cy, R = 480, 400, 70
            c.drawCircle(cx, cy, R, P(LB, 0.4 * a, stroke=8))
            c.drawArc(skia.Rect(cx - R, cy - R, cx + R, cy + R), -90, 360 * clamp((t - C.L(10)) / 2.6), False, P(OR, a, stroke=8))
            lab(c, 'READY AGAIN', cx + 100, cy - 4, 38, WH, a, 'left', 'anton')
            lab(c, 'IN UNDER A MINUTE', cx + 100, cy + 38, 28, OR, a, 'left')

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cc), (C.cut(4), Dd), (C.cut(5), E), (C.cut(7), Fr), (C.cut(9), G)]
    return lambda c, t: run_shots(c, t, shots)


# ======================================================================= 8 LANDING
def scene_landing(C):
    def glide_frame():
        return Frame(1000, 640 + 62 * 1.3, 1.3)

    def A(c, t, st):
        F = glide_frame()
        bp_open(c, 960, 540, zp(st, 0.03))
        carrier_side(c, F, t, inner=0.25)
        tdx, tdy = F(185, 62)
        gx0, gy0 = tdx - 1300, tdy - 1300 * math.tan(math.radians(3.5)) * 3.2
        pd = P(WH, 0.6, stroke=3)
        pd.setPathEffect(skia.DashPathEffect.Make([18, 14], -t * 30))
        c.drawLine(gx0, gy0, tdx, tdy, pd)
        u = clamp(st / (C.cut(2) + 0.5))
        jx, jy = lerp(gx0 + 80, tdx - 520, u), lerp(gy0 + (tdy - gy0) * 80 / 1300, tdy - (tdy - gy0) * 520 / 1300, u)
        ang = math.degrees(math.atan2(tdy - gy0, tdx - gx0))
        jet_side(c, jx, jy, 2.6, -4, hook=1.0, w=3)
        bp_close(c)
        lab(c, 'GLIDE PATH', (gx0 + tdx) / 2 - 200, (gy0 + tdy) / 2 + 80, 32, WH, clamp((t - C.L(1)) / 0.4), 'center')

    def B(c, t, st):
        F = top_frame(2.4, 960, 560)
        fx, fy = F(*ang_pt(230, 30))
        bp_open(c, 960, 560, zp(st, 0.03))
        c.translate(960 - fx, 560 - fy)
        carrier_top(c, F, t, hi={'lens': 1.0}, jets=False)
        lx, ly = F(*ang_pt(250, 56))
        bp_close(c)
        lx, ly = lx + 960 - fx, ly + 560 - fy
        callout(c, lx, ly, lx - 200, ly - 180, 'THE MEATBALL', clamp(st / 0.8), OR, 40, 'OPTICAL LANDING SYSTEM, LEFT SIDE')

    def lens_state(t):
        # returns ball offset in cells (-2..2, + = high)
        if t < C.L(4):
            return 0.0, ''
        if t < C.L(4) + C.ld[4] * 0.5:
            return 1.6, 'HIGH'
        if t < C.L(5):
            return -1.6, 'LOW'
        return 0.0, 'ON GLIDE PATH'

    def Cc(c, t, st):
        bp_open(c, 960, 540, zp(st, 0.02))
        off, msg = lens_state(t)
        # smooth the ball movement
        prev = 0.0
        tt = t - 0.25
        p_off, _ = lens_state(tt)
        off = lerp(p_off, off, 0.6)
        cx, cy = 700, 520
        cell = 70
        # lens column
        for i in range(-2, 3):
            r = skia.Rect(cx - 50, cy - i * cell - cell / 2 + 4, cx + 50, cy - i * cell + cell / 2 - 4)
            c.drawRect(r, P(HULLF, 1))
            c.drawRect(r, P(LB, 1, stroke=3))
        by = cy - off * cell
        c.drawCircle(cx, by, 28, P('#ffb030', 1))
        c.drawCircle(cx, by, 70, P('#ffb030', 0.45, blur=24))
        # green datum lights
        for side in (-1, 1):
            for k in range(5):
                gx = cx + side * (110 + k * 60)
                c.drawCircle(gx, cy, 16, P('#5dff8a', 1))
                c.drawCircle(gx, cy, 34, P('#5dff8a', 0.35, blur=12))
        lab(c, 'AMBER BALL', cx, cy - 3 * cell - 20, 30, '#ffb030', clamp((t - C.L(3)) / 0.4), 'center')
        lab(c, 'GREEN LIGHTS', cx + 310, cy + 70, 26, '#5dff8a', clamp((t - C.L(3) - 0.6) / 0.4), 'center')
        # inset: glide path diagram
        ix0, iy0, ix1, iy1 = 1240, 300, 1800, 640
        c.drawRect(skia.Rect(ix0, iy0, ix1, iy1), P(BG1, 0.6))
        c.drawRect(skia.Rect(ix0, iy0, ix1, iy1), P(LB, 1, stroke=3))
        c.drawLine(ix0 + 20, iy1 - 40, ix1 - 20, iy1 - 40, P(LB, 1, stroke=4))
        pd = P(WH, 0.7, stroke=3)
        pd.setPathEffect(skia.DashPathEffect.Make([14, 10], 0))
        c.drawLine(ix0 + 30, iy0 + 70, ix1 - 120, iy1 - 40, pd)
        jx = ix0 + 170
        jy_path = lerp(iy0 + 70, iy1 - 40, (jx - ix0 - 30) / (ix1 - 120 - ix0 - 30))
        jet_side(c, jx, jy_path - off * 40 + 14, 2.4, 9, w=2.2)
        bp_close(c)
        if msg:
            colr = OR if msg != 'ON GLIDE PATH' else '#5dff8a'
            lab(c, msg, 1520, 760, 64, colr, 1, 'center', 'anton')

    def Dd(c, t, st):
        F = top_frame(2.4, 960, 560)
        fx, fy = F(*ang_pt(150, 30))
        bp_open(c, 960, 560, zp(st, 0.02))
        c.translate(960 - fx, 560 - fy)
        carrier_top(c, F, t, jets=False)
        px, py = F(*ang_pt(120, 52))
        c.drawRect(skia.Rect(px - 40, py - 40, px + 40, py + 10), P(LB, 1, stroke=3))
        for k in range(3):
            c.drawCircle(px - 22 + k * 22, py - 16, 7, P(WH, 1))
        jx, jy = F(*ang_pt(-300 + st * 40, 0))
        jet_top(c, jx, jy, F.k, -9, LB, 1, hi=0.6)
        for k in range(4):
            ph = (t * 0.8 + k / 4) % 1.0
            r = 30 + ph * 300
            c.drawArc(skia.Rect(px - r, py - r, px + r, py + r), 150, 60, False, P(OR, (1 - ph), stroke=4))
        bp_close(c)
        px, py = px + 960 - fx, py + 560 - fy
        callout(c, px, py - 40, px + 120, py - 200, 'LANDING SIGNAL OFFICERS', clamp(st / 0.8), OR, 36, 'WATCH EVERY APPROACH')

    def E(c, t, st):
        F = Frame(760, 700 + 62 * 2.0, 2.0)
        bp_open(c, 960, 540, zp(st, 0.02))
        carrier_side(c, F, t, inner=0.3, jets=False)
        tdx, tdy = F(185, 62)
        # airliner flare vs carrier jet
        a7 = clamp((t - C.L(7)) / 0.4)
        fl = skia.Path()
        fl.moveTo(tdx - 1100, tdy - 330)
        fl.cubicTo(tdx - 500, tdy - 110, tdx - 200, tdy - 14, tdx + 120, tdy - 4)
        pd = P(LB2, a7 * 0.9, stroke=3)
        pd.setPathEffect(skia.DashPathEffect.Make([16, 12], 0))
        c.drawPath(fl, pd)
        lab(c, 'AIRLINER: FLOATS DOWN', tdx - 1080, tdy - 352, 28, LB, a7, 'left')
        c.drawLine(tdx - 1100, tdy - 1100 * 0.18, tdx, tdy, P(OR, 0.8 * a7, stroke=3))
        lab(c, 'CARRIER JET: STRAIGHT IN', tdx - 900, tdy - 112, 30, OR, a7, 'left')
        T0 = C.L(7) + 0.4
        u = clamp((t - T0) / 2.4)
        if u < 1:
            jx, jy = lerp(tdx - 1000, tdx, u), lerp(tdy - 180, tdy, u)
            jet_side(c, jx, jy, F.k, -10, hook=1.0, w=3)
        else:
            v = clamp((t - T0 - 2.4) / 3.0)
            x = 185 + 200 * v
            jx, jy = F(x, 62)
            pw = clamp((t - C.L(9)) / 0.3)
            jet_side(c, jx, jy, F.k, 0, hook=1.0, burner=pw, t=t, w=3)
            if t - T0 - 2.4 < 0.5:
                sp = clamp(1 - (t - T0 - 2.4) / 0.5)
                rnd = random.Random(int(t * 30))
                for k in range(10):
                    c.drawLine(tdx, tdy, tdx - rnd.uniform(20, 70), tdy - rnd.uniform(5, 40), P(OR, sp, stroke=2))
        bp_close(c)
        if t > C.L(8):
            counter(c, '140-150 MPH', 780, 250, 100, OR, clamp((t - C.L(8)) / 0.3), 'TOUCHDOWN SPEED', 28)
        if t > C.L(9):
            a = clamp((t - C.L(9)) / 0.3)
            gx, gy = 1480, 250
            rrect(c, gx - 200, gy - 60, gx + 200, gy + 30, 16, P(HULLF, a))
            rrect(c, gx - 200, gy - 60, gx + 200, gy + 30, 16, P(LB, a, stroke=3))
            lv = eout(clamp((t - C.L(9)) / 0.35))
            c.drawRect(skia.Rect(gx - 180, gy - 30, gx - 180 + 360 * lv, gy), P(OR, a))
            lab(c, 'FULL POWER', gx, gy + 80, 44, OR, a, 'center', 'anton')

    def Fb(c, t, st):
        F = top_frame(1.45, 960, 540)
        bp_open(c, 960, 540, zp(st, 0.02))
        u = clamp(st / 3.4)
        s_ = lerp(-150, 1300, u)
        flash = [i for i, ws in enumerate(WIRES_S) if abs(s_ - ws) < 40]
        carrier_top(c, F, t, jet_list=PARKED[:4], hi={'wires': 1.0 if flash else 0.0})
        sx, sy = F(*ang_pt(s_, 0))
        sc = 1 + max(0, s_ - 720) / 800
        jet_top(c, sx, sy, F.k * sc, -9, LB, 1 - clamp((u - 0.9) / 0.1), hi=1.0)
        bp_close(c)
        if s_ > 400:
            stamp(c, 'BOLTER', 1460, 260, (s_ - 400) / 220, 110, OR, -6)
        lab(c, 'HOOK MISSED: GO AROUND', 960, 860, 40, WH, clamp((st - 1.2) / 0.4), 'center', 'anton')

    shots = [(0, A), (C.cut(2), B), (C.cut(3), Cc), (C.cut(6), Dd), (C.cut(7), E), (C.cut(10), Fb)]
    return lambda c, t: run_shots(c, t, shots)


# ======================================================================= 9 WIRES
def scene_wires(C):
    def A(c, t, st):
        bp_open(c, 960, 540, zp(st, 0.03))
        c.drawLine(-100, 760, 2100, 760, P(LB, 1, stroke=5))
        hk = clamp((t - C.L(1)) / 0.8)
        jet_side(c, 1050, 700 + 6 * math.sin(t * 1.4), 13.0, -3, hook=hk, hook_hi=hk, w=4)
        bp_close(c)
        hx = 1050 - 21 * 13 - math.cos(math.radians(52)) * 9 * 13
        hy = 700 - 6 * 13 + 0.6 * 13 + math.sin(math.radians(52)) * 9 * 13
        callout(c, hx - 10, hy, hx - 160, hy + 120, 'TAILHOOK', (t - C.L(1) - 0.5) / 0.8, OR, 44)
        lab(c, 'SO HOW DOES IT STOP?', 960, 200, 60, WH, clamp(st / 0.4) * (1 - clamp((t - C.L(1)) / 0.4)), 'center', 'anton')

    def B(c, t, st):
        F = top_frame(2.6, 960, 560)
        fx, fy = F(*ang_pt(200, 0))
        bp_open(c, 960, 560, zp(st, 0.02))
        c.translate(960 - fx, 560 - fy)
        gh = clamp((t - C.L(3)) / 0.4)
        carrier_top(c, F, t, hi={'wires': clamp(st / 0.5)}, jets=False, wire_ghost=gh > 0)
        bp_close(c)
        p = F(*ang_pt(220, -38))
        px, py = p[0] + 960 - fx, p[1] + 560 - fy
        callout(c, px, py, px + 160, py + 170, 'STEEL CABLE', clamp(st / 0.8), OR, 40, 'JUST OVER 1 INCH THICK')
        g = F(*ang_pt(255, 38))
        gx, gy = g[0] + 960 - fx, g[1] + 560 - fy
        callout(c, gx, gy, gx + 120, gy - 140, 'OLDER CARRIERS: 4', gh * 1.2, LB, 32)
        lab(c, 'FORD: 3 WIRES', 960, 200, 54, OR, gh, 'center', 'anton')

    def Cc(c, t, st):
        bp_open(c, 960, 540, zp(st, 0.02))
        deck = 360
        c.drawLine(60, deck, 1400, deck, P(LB, 1, stroke=6))
        c.drawRect(skia.Rect(60, deck, 1400, deck + 14), P(LB2, 0.3))
        T0 = C.L(4)
        pull = eout(clamp((t - T0) / 4.5))
        # jet moving right, slowing
        jx = 380 + 520 * pull
        jet_side(c, jx, deck, 6.0, 0, hook=1.0, hook_hi=1.0, w=3)
        hx, hy = jx - 21 * 6 - 5.5 * 6, deck - 4
        # sheave at the deck edge, cable down to the machinery
        sx, sy = 300, deck + 8
        c.drawLine(hx, hy, sx, sy - 6, P(OR, 1, stroke=4))
        c.drawCircle(sx, sy + 20, 26, P(LB, 1, stroke=4))
        c.drawLine(sx - 26, sy + 20, sx - 26, 600, P(OR, 1, stroke=4))
        # drum
        dx, dy = 274, 640
        c.drawCircle(dx, dy, 50, P(HULLF, 1))
        c.drawCircle(dx, dy, 50, P(LB, 1, stroke=5))
        spin = (1 - pull) * 8
        for kk in range(4):
            an = t * spin + kk * math.pi / 2
            c.drawLine(dx, dy, dx + math.cos(an) * 50, dy + math.sin(an) * 50, P(LB, 1, stroke=3))
        c.drawLine(dx + 50, dy, 460, dy, P(LB, 1, stroke=8))
        # water twister
        wa = clamp((t - C.L(5)) / 0.4)
        tw_ = skia.Rect(460, 540, 760, 740)
        tp_ = poly([(460, 540), (760, 540), (760, 740), (460, 740)])
        art(c, tp_, 1, 5, fill=HULLF)
        c.drawRect(skia.Rect(465, 560, 755, 735), P(LB, 0.25))
        if wa > 0:
            glow(c, tp_, wa, 0.15, 5)
        rnd = random.Random(9)
        for k in range(16):
            ph = (t * (0.5 + 2.5 * (1 - pull)) + rnd.random()) % 1.0
            cx_, cy_ = rnd.uniform(500, 720), rnd.uniform(580, 710)
            rr = 10 + 20 * ph
            c.drawArc(skia.Rect(cx_ - rr, cy_ - rr, cx_ + rr, cy_ + rr), ph * 360, 220, False, P(WH, 0.7 * (1 - ph), stroke=2.5))
        for kk in range(6):
            an = t * spin * 0.7 + kk * math.pi / 3
            c.drawLine(610, 640, 610 + math.cos(an) * 80, 640 + math.sin(an) * 80, P(OR, 1, stroke=4))
        # electric motor
        c.drawLine(760, dy, 880, dy, P(LB, 1, stroke=8))
        mp = poly([(880, 570), (1120, 570), (1120, 710), (880, 710)])
        art(c, mp, 1, 5)
        if wa > 0:
            glow(c, mp, wa, 0.15, 5)
        for kk in range(7):
            xx = 905 + kk * 32
            c.drawLine(xx, 585, xx, 695, P(OR if wa > 0 else LB, 0.8, stroke=4))
        bp_close(c)
        lab(c, 'BELOW THE DECK', 80, 430, 28, LB, 1, 'left')
        lab(c, 'WATER TURBINE', 610, 812, 34, WH, wa, 'center', 'anton')
        lab(c, 'ELECTRIC MOTOR', 1000, 812, 34, WH, wa, 'center', 'anton')
        lab(c, 'ADVANCED ARRESTING GEAR', 790, 500, 34, OR, wa, 'center', 'anton')
        # weight setting dial (line 6)
        a6 = clamp((t - C.L(6)) / 0.4)
        if a6 > 0:
            gx, gy, R = 1540, 640, 120
            c.drawCircle(gx, gy, R, P(HULLF, a6))
            c.drawCircle(gx, gy, R, P(LB, a6, stroke=5))
            for kk in range(9):
                an = math.radians(140 + 260 * kk / 8)
                c.drawLine(gx + math.cos(an) * (R - 20), gy + math.sin(an) * (R - 20), gx + math.cos(an) * R, gy + math.sin(an) * R,
                           P(LB, a6, stroke=3))
            sel = lerp(0.2, 0.7, eio(clamp((t - C.L(6) - 0.5) / 1.2)))
            an = math.radians(140 + 260 * sel)
            c.drawLine(gx, gy, gx + math.cos(an) * (R - 30), gy + math.sin(an) * (R - 30), P(OR, a6, stroke=8))
            lab(c, 'SET FOR', gx, gy + R + 50, 30, WH, a6, 'center', 'anton')
            lab(c, "EACH JET'S WEIGHT", gx, gy + R + 90, 28, OR, a6, 'center')
            lab(c, 'LIGHT', gx - R - 10, gy + R - 10, 22, LB, a6, 'right')
            lab(c, 'HEAVY', gx + R + 10, gy + R - 10, 22, LB, a6, 'left')

    def Dd(c, t, st):
        F = top_frame(1.9, 960, 520)
        fx, fy = F(*ang_pt(330, 0))
        bp_open(c, 960, 520, 1.0)
        c.translate(960 - fx, 520 - fy)
        T0 = C.L(7) + 0.2
        u = clamp((t - T0) / 4.2)
        ro = 300 * (1 - (1 - u) ** 2)
        fa = clamp((t - C.L(8)) / 0.4)
        carrier_top(c, F, t, jets=False, wire_pull=(1, ro), marks=0.8)
        if fa > 0:
            pts = [F(*ang_pt(185, -80)), F(*ang_pt(485, -80)), F(*ang_pt(485, 80)), F(*ang_pt(185, 80))]
            fld = poly(pts)
            c.drawPath(fld, P(OR, 0.12 * fa))
            c.drawPath(fld, P(OR, fa, stroke=3))
            for kk in range(1, 10):
                a0 = F(*ang_pt(185 + 30 * kk, -80))
                a1 = F(*ang_pt(185 + 30 * kk, 80))
                c.drawLine(*a0, *a1, P(OR, 0.5 * fa, stroke=1.5))
        jx, jy = F(*ang_pt(185 + ro + 28, 0))
        jet_top(c, jx, jy, F.k, -9, LB, 1, hi=1.0)
        bp_close(c)
        counter(c, '%d MPH' % round(150 * (1 - u)), 420, 250, 100, OR, clamp((t - C.L(7)) / 0.3), 'SPEED', 28)
        counter(c, '%d FT' % round(ro), 1500, 250, 100, WH, clamp((t - C.L(7)) / 0.3), 'DISTANCE', 28, lcol=LB)
        if fa > 0:
            pill(c, '1 FOOTBALL FIELD', 960, 866, 44, BG1, OR, fa, accent=OR)

    def E(c, t, st):
        F = top_frame(1.45, 960, 540)
        bp_open(c, 960, 540, zp(st, 0.02))
        rw = clamp((t - C.L(9) - 0.4) / 0.8)
        pull = 300 * (1 - eio(rw))
        carrier_top(c, F, t, jet_list=PARKED[:4], wire_pull=(1, pull) if pull > 1 else None)
        # caught jet taxis clear
        tx = clamp((t - C.L(9) - 1.2) / 2.0)
        jx, jy = F(*ang_pt(513 + 40 * tx, -30 * eio(tx)))
        jet_top(c, jx, jy, F.k, -9 + 30 * eio(tx), LB, 1)
        # line 10: launch + catch again
        if t > C.L(10):
            v = clamp((t - C.L(10)) / 1.6)
            bx = lerp(780, 1250, v ** 2)
            px, py = F(bx, 22)
            jet_top(c, px, py, F.k, 0, LB, 1.0 if bx < 1180 else clamp((1250 - bx) / 70), hi=1.0)
            w = clamp((t - C.L(10) - 0.6) / 2.2)
            s_ = lerp(-260, 400, 1 - (1 - w) ** 2)
            sx, sy = F(*ang_pt(s_, 0))
            jet_top(c, sx, sy, F.k, -9, LB, 1 if w > 0 else 0, hi=1.0)
        bp_close(c)
        if t > C.L(9):
            lab(c, 'CABLE REWINDS', F(*ang_pt(185, 0))[0], 880 - 20, 36, LB, clamp((t - C.L(9)) / 0.4) * (1 - clamp((t - C.L(10)) / 0.4)),
                'center', 'anton')
        for i, wd in enumerate(('CATCH', 'LAUNCH', 'REPEAT')):
            a = clamp((t - C.L(10) - i * 0.45) / 0.3)
            lab(c, wd, 560 + i * 400, 200, 70, OR if i < 2 else WH, a, 'center', 'anton')

    shots = [(0, A), (C.cut(2), B), (C.cut(4), Cc), (C.cut(7), Dd), (C.cut(9), E)]
    return lambda c, t: run_shots(c, t, shots)


# ======================================================================= CLOSE
TAGS = ['THE HULL', 'THE REACTORS', 'PROPELLERS', 'THE CREW', 'THE ISLAND', 'FLIGHT DECK', 'THE CATAPULT', 'THE LANDING', 'THE WIRES']


def sub_outline(c, cx, cy, L, a=1.0):
    k = L / 360.0
    pth = skia.Path()
    pth.moveTo(cx - 180 * k, cy)
    pth.cubicTo(cx - 180 * k, cy - 22 * k, cx - 140 * k, cy - 20 * k, cx - 100 * k, cy - 20 * k)
    pth.lineTo(cx + 120 * k, cy - 20 * k)
    pth.cubicTo(cx + 175 * k, cy - 20 * k, cx + 185 * k, cy - 5 * k, cx + 185 * k, cy)
    pth.cubicTo(cx + 185 * k, cy + 5 * k, cx + 175 * k, cy + 20 * k, cx + 120 * k, cy + 20 * k)
    pth.lineTo(cx - 100 * k, cy + 20 * k)
    pth.cubicTo(cx - 140 * k, cy + 20 * k, cx - 180 * k, cy + 22 * k, cx - 180 * k, cy)
    art(c, pth, a, 4)
    sail = poly([(cx + 40 * k, cy - 20 * k), (cx + 50 * k, cy - 52 * k), (cx + 95 * k, cy - 52 * k), (cx + 100 * k, cy - 20 * k)])
    art(c, sail, a, 4)
    c.drawLine(cx - 180 * k, cy - 30 * k, cx - 180 * k, cy + 30 * k, P(LB, a, stroke=4))
    c.drawPath(poly([(cx - 30 * k, cy - 10 * k), (cx + 10 * k, cy - 10 * k), (cx + 10 * k, cy + 10 * k), (cx - 30 * k, cy + 10 * k)]),
               P(OR, a * 0.8, stroke=3))


def scene_close(C):
    def A(c, t, st):
        bp_open(c, 960, 540, zp(st, 0.02))
        bp_close(c)
        text(c, 'WHAT SHOULD WE TAKE APART NEXT?', 960, 170, 76, 'anton', WH, eout(st / 0.4), shadow=0.4)
        hi = int(st * 3) % 9
        for i, nm in enumerate(TAGS):
            r_, c_ = (0, i) if i < 5 else (1, i - 5)
            x = 260 + c_ * 350 + (175 if r_ == 1 else 0)
            y = 320 + r_ * 170
            k = pop(st, 0.2 + i * 0.07, 0.35)
            if k <= 0:
                continue
            c.save()
            c.translate(x, y)
            c.scale(k, k)
            on = i == hi
            rrect(c, -160, -60, 160, 60, 16, P(OR if on else HULLF, 1))
            rrect(c, -160, -60, 160, 60, 16, P(OR if on else LB, 1, stroke=3))
            text(c, nm, 0, 12, 34, 'anton', BG1 if on else WH)
            c.restore()
        if t > C.L(1):
            k = back((t - C.L(1)) / 0.35)
            c.save()
            c.translate(960, 760)
            c.scale(k, k)
            rrect(c, -300, -60, 300, 50, 30, P(WH))
            pth = poly([(-180, 40), (-220, 90), (-130, 45)])
            c.drawPath(pth, P(WH))
            text(c, 'COMMENT BELOW', 0, 14, 52, 'black', BG1)
            c.restore()

    def B(c, t, st):
        bp_open(c, 960, 540, zp(st, 0.02))
        sub_outline(c, 1320, 560, 820 * eout(clamp(st / 0.8)) + 1, clamp(st / 0.5))
        bp_close(c)
        text(c, 'NEXT TIME', 560, 245, 56, 'black', OR, eout(st / 0.4))
        text(c, 'HOW A', 560, 335, 70, 'anton', WH, eout(st / 0.4))
        text(c, 'NUCLEAR', 560, 495, 150, 'anton', WH, eout((st - 0.1) / 0.4), shadow=0.5)
        text(c, 'SUBMARINE', 560, 650, 150, 'anton', WH, eout((st - 0.2) / 0.4), shadow=0.5)
        text(c, 'WORKS', 560, 745, 70, 'anton', WH, eout((st - 0.3) / 0.4))
        k = back((st - 0.8) / 0.4)
        if k > 0:
            c.save()
            c.translate(1320, 790)
            c.scale(k, k)
            rrect(c, -190, -50, 190, 50, 14, P('#e0463d'))
            text(c, 'SUBSCRIBE', 0, 18, 52, 'black', WH)
            c.restore()
        fill(c, '#000000', ss(C.dur - 0.9, C.dur, t))

    shots = [(0, A), (C.cut(2), B)]
    return lambda c, t: run_shots(c, t, shots)


BUILDERS = dict(open=scene_open, hull=scene_hull, reactor=scene_reactor, props=scene_props, crew=scene_crew, island=scene_island,
                deck=scene_deck, catapult=scene_catapult, landing=scene_landing, wires=scene_wires, close=scene_close)


# ======================================================================= THUMBNAIL FRAMES
# engine/thumb.py renders two stills with render.py --still. Run it with IO_THUMB=1 to get purpose-built
# frames (exterior vs cutaway) instead of video frames: IO_THUMB=1 python3 engine/thumb.py episodes/ep01-aircraft-carrier
def thumb_left(c, t):
    paper(c)
    grid(c)
    k = 3.6
    F = Frame(960 - 262 * k, 570 + 62 * k, k)
    carrier_side(c, F, 0.3, inner=0.0, jets=False, w=6, island='solid')
    jx, jy = F(232, 62)
    wx, wy = F(185, 62)
    hx = jx - 29 * k
    c.drawLine(wx - 10, wy - 3, hx, jy - 5, P(OR, 1, stroke=6))
    c.drawLine(wx + 10, wy - 3, hx, jy - 5, P(OR, 0.6, stroke=4))
    jet_side(c, jx, jy, k, 0, hook=1.0, hook_hi=1.0, burner=1.0, t=0.4, w=5)
    vignette(c, 0.45)


def thumb_right(c, t):
    paper(c)
    grid(c)
    k = 2.7
    F = Frame(960 - 548 * k, 400 + 62 * k, k)
    carrier_side(c, F, 0.3, inner=1.0, hi={'reactor': 1.0, 'shafts': 1.0, 'hangar': 0.7, 'engines': 0.6}, people=0.5,
                 jets=True, deck_jets=[(480, -1), (560, -1), (640, -1)], w=6)
    for (rx0, ry0, rx1, ry1) in REACTORS:
        cx, cy = F((rx0 + rx1) / 2, (ry0 + ry1) / 2)
        c.drawCircle(cx, cy, 90, P(OR, 0.35, blur=40))
    vignette(c, 0.45)


if os.environ.get('IO_THUMB'):
    BUILDERS = dict(BUILDERS, hull=lambda C: thumb_left, wires=lambda C: thumb_right)
