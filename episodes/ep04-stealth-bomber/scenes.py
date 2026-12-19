"""Inside Out ep04 - How a Stealth Bomber Actually Hides From Radar. Blueprint style.

One imagined training flight told from the pilot's seat ("you"), with a fictional mission commander (Ray) in the right
seat and his coffee thermos as the recurring object. The bomber is a generic flying wing with the public outline
proportions of the B-2. Every engineering number is from a public source (see meta.json). Nothing here goes beyond
public, museum-level explanations of how stealth works.
"""
import math
import os

from engine import *
from scenekit import *
from bp import *
from stealth import *


def fl(st, t0, d=0.4):
    return eout(clamp((st - t0) / d))


def moving_paper(c, st, vx=-140.0, vy=0.0, dark=0.0):
    paper(c)
    c.save()
    c.translate((st * vx) % 200 - 200, (st * vy) % 200 - 200)
    grid(c)
    c.restore()
    darken(c, dark)


def clouds_scroll(c, st, speed=260, a=1.0, y0=760, seed=2):
    for j in range(5):
        x = (j * 520 - st * speed) % 2600 - 300
        y = y0 + 60 * math.sin(j * 1.9 + seed)
        cloud_blob(c, x, y, 0.9 + 0.3 * math.sin(j + seed), a)


def bomber_fly_top(c, st, x, y, s, rot=90.0, bob=6.0, **kw):
    b2_top(c, x + bob * math.sin(st * 0.9), y + bob * math.sin(st * 1.3), s, rot, t=st, **kw)


def ground(c, y, a=1.0):
    c.drawLine(-50, y, W + 50, y, P(LB, 0.8 * a, stroke=4))
    for i in range(0, 40):
        x = i * 60
        c.drawLine(x, y, x - 24, y + 24, P(LB2, 0.35 * a, stroke=3))


def crew_cabin(c, st, t, thermos_level=0.7, pour=0.0, labels=1.0, warn=0.0, ray_turn=0.0, a=1.0):
    """two-seat cockpit seen from behind: windscreen with stars, two seats, Ray's thermos on the right."""
    # windscreen
    ws = poly([(340, 150), (1580, 150), (1720, 520), (200, 520)])
    c.drawPath(ws, P(NIGHT1, 0.95 * a))
    c.save()
    c.clipPath(ws, doAntiAlias=True)
    twinkles(c, t, 40, 9, 0.8 * a, (200, 150, 1720, 520))
    c.restore()
    c.drawPath(ws, P(LB, a, stroke=6))
    c.drawLine(960, 150, 960, 520, P(LB, a, stroke=8))
    # panel
    pnl = poly([(160, 520), (1760, 520), (1700, 640), (220, 640)])
    c.drawPath(pnl, P(HULLF, a))
    c.drawPath(pnl, P(LB, a, stroke=5))
    for i in range(8):
        x = 320 + i * 180
        rrect(c, x, 545, x + 120, 615, 8, P(BG1, a))
        rrect(c, x, 545, x + 120, 615, 8, P(LB2, a, stroke=3))
        lvl = 0.3 + 0.6 * abs(noise1(t * 0.7 + i, 3))
        c.drawRect(skia.Rect(x + 14, 600 - 40 * lvl, x + 40, 600), P(GREEN, 0.7 * a))
    if warn > 0:
        on = 1.0 if (t * 3) % 1 < 0.55 else 0.25
        rrect(c, 900, 548, 1020, 612, 10, P(OR, warn * on * a))
        text(c, 'CHECK', 960, 592, 30, 'black', BG1, warn * a)
    # seats (from behind) and heads
    for sx, who in ((620, 'YOU'), (1300, 'RAY')):
        seat = poly([(sx - 150, 900), (sx - 130, 640), (sx + 130, 640), (sx + 150, 900)])
        c.drawPath(seat, P(HULLF, a))
        c.drawPath(seat, P(LB, a, stroke=5))
        hx = sx + (35 * ray_turn if who == 'RAY' else 0)
        c.drawCircle(hx, 610, 70, P(GRAY_D, a))
        c.drawCircle(hx, 610, 70, P(LB, a, stroke=4))
        if labels > 0:
            tag(c, who, sx, 820, 46, labels * a, color=OR if who == 'RAY' else WH)
    thermos(c, 1560, 860, 1.0, thermos_level, a, tilt=-35 * pour, steam=0.6 if pour > 0 else 0.0, t=t)


def mini_bomber_icon(c, x, y, s, a=1.0, color=LB):
    b2_top(c, x, y, s, 0, a, w=2, color=color)


def dam_icon(c, x, y, s, t, a=1.0):
    wall = skia.Path()
    wall.moveTo(x - 300 * s, y - 260 * s)
    wall.quadTo(x, y - 200 * s, x + 300 * s, y - 260 * s)
    wall.lineTo(x + 220 * s, y + 140 * s)
    wall.quadTo(x, y + 170 * s, x - 220 * s, y + 140 * s)
    wall.close()
    water = poly([(x - 300 * s, y - 250 * s), (x - 290 * s, y - 250 * s), (x - 230 * s, y + 130 * s), (x - 300 * s, y + 130 * s)])
    c.drawPath(water, P(BLUE, 0.25 * a))
    for k in range(5):
        yy = y - 200 * s + k * 70 * s
        off = 20 * math.sin(t * 2 + k)
        pass
    for sg in (-1, 1):
        rock = poly([(x + sg * 300 * s, y - 300 * s), (x + sg * 420 * s, y - 330 * s), (x + sg * 470 * s, y + 200 * s),
                     (x + sg * 220 * s, y + 200 * s), (x + sg * 220 * s, y + 140 * s)])
        c.drawPath(rock, P(BG1, 0.9 * a))
        c.drawPath(rock, P(LB2, a, stroke=4))
    c.drawPath(wall, P(HULLF, a))
    c.drawPath(wall, P(LB, a, stroke=5))
    for k in range(3):
        yy = y + 150 * s + k * 18 * s
        c.drawLine(x - 200 * s, yy, x + 200 * s, yy, P(BLUE, 0.5 * a, stroke=3))
    for k in range(1, 5):
        yy = y - 220 * s + k * 75 * s
        c.drawLine(x - 280 * s + k * 15 * s, yy, x + 280 * s - k * 15 * s, yy, P(LB2, 0.6 * a, stroke=2))


TAGS = ['THE RADAR', 'THE MATH', 'THE SHAPE', 'THE EDGES', 'THE SKIN', 'THE ENGINES', 'THE HEAT', 'THE CONTRAIL',
        'THE LONG HAUL']


# ======================================================================= OPEN
def scene_open(C):
    def A(c, t, st):   # 172 feet of bomber, a radar staring at it
        moving_paper(c, st, -60, 40)
        s = 8.0 + 0.4 * eio(clamp(st / 5))
        bomber_fly_top(c, st, 960, 500, s, 0, bob=4)
        k = fl(st, 0.6, 0.8)
        dim_h(c, 960 - 86 * s, 960 + 86 * s, 190, '172 FT', k, OR, 50)
        u = clamp((st - 2.6) / 0.5)
        if u > 0:
            radar_site(c, 230, 900, 0.55, t, u)
            pulses(c, 230, 760, t, -40, 40, 900, 4, 0.6, u, OR, 7)

    def B(c, t, st):   # imagine a training flight: cross the radar unseen
        moving_paper(c, st, -40, 0, 0.25)
        ground(c, 860)
        for i, x in enumerate((420, 960, 1500)):
            radar_site(c, x, 860, 0.42, t + i * 0.3, 1.0)
            for j in range(3):
                f = ((st * 0.5 + j / 3.0 + i * 0.2) % 1.0)
                pulse_arc(c, x, 735, 60 + f * 520, -90, 70, 0.5 * (1 - f), OR, 5)
        bx = -200 + st * 260
        b2_side(c, bx, 260, 4.5)
        flow(c, [(60, 250), (1860, 250)], t, WH, 120, 90, 12, 0.6, 3, 0.2, clamp(st / 1.0))
        tag(c, 'TRAINING FLIGHT (IMAGINED)', 1300, 140, 40, fl(st, 0.4))
        tag(c, 'GOAL: CROSS UNSEEN', 640, 440, 44, fl(st, 2.0), color=WH)

    def Cq(c, t, st):  # how do you hide something this big from radar?
        bp_open(c, 960, 480, zp(st, 0.06, 3))
        b2_top(c, 960, 480, 7.5, 0, hi={'body': 0.6 + 0.3 * math.sin(st * 4)})
        bp_close(c)
        q = back(clamp((st - 0.3) / 0.4))
        if q > 0:
            text(c, '?', 960, 560, 320 * q, 'anton', OR, 1.0, shadow=0.5)

    def D(c, t, st):   # only 20 fly, each over $1 billion
        bp_open(c, 960, 540, zp(st, 0.03, 4))
        for i in range(20):
            r, k_ = divmod(i, 5)
            x, y = 330 + k_ * 150, 260 + r * 140
            p = pop(st, 0.1 + i * 0.07, 0.3)
            if p > 0:
                mini_bomber_icon(c, x, y, 0.75 * p)
        bp_close(c)
        counter(c, '20', 1400, 420, 230, OR, fl(st, 0.2), label='IN THE FLEET', lsize=44)
        counter(c, '$1 BILLION+', 1400, 740, 110, WH, fl(st, 1.6), label='EACH (1998 DOLLARS)', lsize=36)

    def E(c, t, st):   # the hardest thing to hide isn't on radar at all
        moving_paper(c, st, -80, 0, 0.35)
        scope(c, 470, 470, 260, t, [], 1.0, 0.6)
        lab(c, 'NO CONTACT', 470, 830, 46, GREEN, fl(st, 0.3), align='center')
        pts = [(860 + k * 22, 330) for k in range(30)]
        contrail(c, pts, t, clamp(st / 2.4), 0.8, 18)
        b2_top(c, 1540, 330, 1.4, 90)
        text(c, '?', 1300, 640, 200, 'anton', OR, fl(st, 1.6), shadow=0.4)

    def F(c, t, st):   # this is how a stealth bomber works, from the inside out
        bp_open(c, 960, 560, zp(st, 0.05, 5))
        k = clamp(st / 1.2)
        b2_top(c, 960, 560, 8.2, 0, xray=k, hi={'engines': ss(1.0, 1.8, st), 'inlets': ss(1.6, 2.4, st),
                                                 'exhaust': ss(2.2, 3.0, st)}, exhaust=ss(2.2, 3.0, st), t=t)
        bp_close(c)
        text(c, 'HOW A STEALTH BOMBER WORKS', 1110, 120, 64, 'anton', WH, fl(st, 0.3), shadow=0.4)

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cq), (C.cut(3), D), (C.cut(4), E), (C.cut(5), F)]
    return lambda c, t: run_shots(c, t, shots)


# ======================================================================= C1 THE RADAR
def scene_c1(C):
    def A(c, t, st):   # a stealth bomber's real enemy is an echo
        moving_paper(c, st, -30, 0, 0.2)
        ground(c, 860)
        radar_site(c, 300, 860, 0.6, t, 1.0, hi=0.6)
        bx, by = 1500, 330
        b2_side(c, bx - 140, by, 4.0)
        ang = math.degrees(math.atan2(by - 680, bx - 300))
        pulses(c, 300, 680, t, ang, 24, 1180, 3, 0.55, 1.0, OR, 7)
        for j in range(3):
            f = ((st * 0.55 + j / 3.0 + 0.5) % 1.0)
            pulse_arc(c, bx, by, 30 + f * 1100, ang + 180, 18, 0.6 * (1 - f) * fl(st, 1.0), BLUE, 6)
        lab(c, 'PULSE', 760, 430, 46, OR, fl(st, 1.6), align='center')
        lab(c, 'ECHO', 980, 660, 46, BLUE, fl(st, 2.2), align='center')

    def B(c, t, st):   # forty thousand feet, night, a wall of radar
        moving_paper(c, st, -120, 0, 0.45)
        twinkles(c, t, 40, 4, 0.6, (0, 0, W, 500))
        ground(c, 870)
        for i in range(6):
            x = (180 + i * 340 - st * 60) % 2100 - 90
            radar_site(c, x, 870, 0.3, t + i * 0.4, 0.9)
            for j in range(2):
                f = ((st * 0.6 + j / 2.0 + i * 0.17) % 1.0)
                pulse_arc(c, x, 780, 40 + f * 420, -90, 60, 0.45 * (1 - f), OR, 4)
        b2_side(c, 760, 210, 6.0)
        dim_v(c, 1600, 230, 860, '40,000 FT', fl(st, 0.4), WH, 44)
        tag(c, 'WALL OF RADAR', 960, 640, 44, fl(st, 1.5))

    def Cc(c, t, st):  # Ray pours coffee from his thermos
        paper(c)
        grid(c)
        crew_cabin(c, st, t, 0.75 - 0.1 * clamp(st / 3), pour=ss(1.4, 2.2, st) * (1 - ss(3.6, 4.4, st)))
        vignette(c, 0.42)

    def D(c, t, st):   # radar works like shouting in a canyon
        bp_open(c, 960, 520, zp(st, 0.04, 3))
        left = poly([(60, 900), (60, 260), (180, 320), (260, 520), (330, 900)])
        right = poly([(1860, 900), (1860, 220), (1700, 300), (1600, 520), (1560, 900)])
        for p_ in (left, right):
            c.drawPath(p_, P(HULLF, 1))
            c.drawPath(p_, P(LB, 1, stroke=5))
        scale_person(c, 420, 880, 230)
        for j in range(3):
            f = ((st * 0.45 + j / 3.0) % 1.0)
            pulse_arc(c, 470, 700, 30 + f * 1100, 0, 40, 0.7 * (1 - f), OR, 7)
            g = ((st * 0.45 + j / 3.0 + 0.5) % 1.0)
            pulse_arc(c, 1580, 640, 30 + g * 1050, 180, 34, 0.55 * (1 - g) * fl(st, 1.0), BLUE, 6)
        bp_close(c)
        lab(c, 'HEY!', 560, 560, 60, OR, fl(st, 0.2), align='center')
        lab(c, '...HEY', 1380, 520, 54, BLUE, fl(st, 1.3), align='center')

    def E(c, t, st):   # fires a pulse, listens for the echo; echo at the speed of light
        bp_open(c, 960, 520, zp(st, 0.03))
        ground(c, 860)
        radar_site(c, 280, 860, 0.55, t, 1.0)
        tail_jet_side(c, 1380, 330, 5.0)
        T = 2.4
        f = (st % T) / T
        out_u = clamp(f / 0.45)
        back_u = clamp((f - 0.5) / 0.45)
        if f < 0.5:
            ray_line(c, [(280, 690), (1560, 330)], out_u, OR, 1.0, 7)
        else:
            ray_line(c, [(1560, 330), (280, 690)], back_u, BLUE, 1.0, 7)
        bp_close(c)
        lab(c, 'PULSE OUT', 560, 470, 46, OR, fl(st, 0.3), align='center')
        lab(c, 'ECHO BACK', 1080, 640, 46, BLUE, fl(st, 1.6), align='center')
        tag(c, 'SPEED OF LIGHT', 960, 200, 54, fl(st, C.L(5) - C.L(4) + 0.1), color=WH)

    def F(c, t, st):   # from 100 miles out, back in about a thousandth of a second
        bp_open(c, 960, 520, zp(st, 0.03))
        ground(c, 860)
        radar_site(c, 260, 860, 0.5, t, 1.0)
        tail_jet_side(c, 1500, 330, 4.0)
        dim_h(c, 260, 1640, 220, '100 MILES', fl(st, 0.2, 0.8), WH, 50)
        u = clamp(st / 1.6)
        ray_line(c, [(260, 700), (1640, 330)], u, OR, 1.0, 6)
        if st > 1.6:
            ray_line(c, [(1640, 330), (260, 700)], clamp((st - 1.6) / 1.6), BLUE, 1.0, 6)
        bp_close(c)
        ms = 1.07 * clamp(st / 3.2)
        counter(c, '%.4f S' % (ms / 1000.0 * 1.0), 960, 640, 120, OR, fl(st, 0.3), label='ROUND TRIP', lsize=40)

    def G(c, t, st):   # time the echo and the radar knows where you are
        bp_open(c, 960, 520, 1.0)
        bp_close(c)
        scope(c, 700, 480, 330, t, [(-35, 0.72, 1.0)], 1.0, 0.7)
        bx = 700 + math.cos(math.radians(-35)) * 0.72 * 330
        by = 480 + math.sin(math.radians(-35)) * 0.72 * 330
        k = fl(st, 1.0)
        if k > 0:
            c.drawCircle(bx, by, 44, P(OR, k, stroke=4))
            c.drawLine(bx - 70, by, bx + 70, by, P(OR, k, stroke=3))
            c.drawLine(bx, by - 70, bx, by + 70, P(OR, k, stroke=3))
        lab(c, 'RANGE: 100 MI', 1180, 420, 56, WH, fl(st, 1.4))
        lab(c, 'BEARING: LOCKED', 1180, 520, 56, OR, fl(st, 2.0))

    def Hh(c, t, st):  # Ray: so we just don't echo?
        paper(c)
        grid(c)
        crew_cabin(c, st, t, 0.65, labels=0.0, ray_turn=fl(st, 0.2))
        darken(c, 0.35)
        ray(c, t, 'So we just don\'t echo?', fl(st, 0.2), y=420)
        vignette(c, 0.42)

    def I(c, t, st):   # not quite; everything echoes a little; a loophole
        bp_open(c, 960, 520, 1.0)
        bp_close(c)
        scope(c, 560, 480, 300, t, [(20, 0.55, 0.12), (150, 0.4, 0.08), (250, 0.7, 0.1)], 1.0, 0.7)
        lab(c, 'EVERYTHING ECHOES', 1340, 400, 58, WH, fl(st, 0.3), align='center')
        lab(c, 'A LITTLE', 1340, 480, 58, WH, fl(st, 0.6), align='center')
        tag(c, 'THE LOOPHOLE?', 1340, 680, 64, fl(st, C.L(10) - C.L(9)))

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cc), (C.cut(3), D), (C.cut(4), E), (C.cut(6), F), (C.cut(7), G),
             (C.cut(8), Hh), (C.cut(9), I)]
    return lambda c, t: run_shots(c, t, shots)


# ======================================================================= C2 THE MATH
def scene_c2(C):
    def A(c, t, st):   # doesn't need to vanish, just shrink
        bp_open(c, 960, 520, 1.0)
        bp_close(c)
        k = 1.0 - 0.9 * eio(clamp((st - 1.2) / 2.0))
        scope(c, 620, 480, 320, t, [(-40, 0.6, k)], 1.0, 0.7)
        lab(c, 'VANISH?', 1360, 380, 70, WH, fl(st, 0.2) * (1 - 0.6 * fl(st, 1.6)), align='center')
        if st > 1.6:
            c.drawLine(1220, 356, 1500, 356, P(RED, fl(st, 1.6), stroke=8))
        lab(c, 'SHRINK THE ECHO', 1360, 560, 70, OR, fl(st, 2.0), align='center')

    def B(c, t, st):   # out, bounce, all the way back
        bp_open(c, 960, 540, zp(st, 0.03))
        ground(c, 860)
        radar_site(c, 280, 860, 0.5, t, 1.0)
        b2_side(c, 1300, 300, 6.0)
        u1 = clamp(st / 1.2)
        ray_line(c, [(280, 710), (1560, 300)], u1, OR, 1.0, 7)
        if st > 1.3:
            ray_line(c, [(1560, 300), (280, 710)], clamp((st - 1.3) / 1.4), BLUE, 1.0, 7)
        bp_close(c)
        lab(c, 'OUT', 760, 430, 54, OR, fl(st, 0.4), align='center')
        lab(c, 'BOUNCE', 1560, 230, 54, WH, fl(st, 1.2), align='center')
        lab(c, 'BACK', 960, 700, 54, BLUE, fl(st, 1.8), align='center')

    def Cc(c, t, st):  # double the distance, sixteen times weaker
        bp_open(c, 960, 520, 1.0)
        bp_close(c)
        for i, (lbl, dist, f) in enumerate((('1X DISTANCE', 0.42, 1.0), ('2X DISTANCE', 0.84, 1 / 16.0))):
            y = 330 + i * 300
            k = fl(st, 0.2 + i * 1.2)
            if k <= 0:
                continue
            c.drawCircle(220, y, 18, P(OR, k))
            c.drawLine(220, y, 220 + dist * 1000 * k, y, P(LB2, k, stroke=4, cap='butt'))
            mini_bomber_icon(c, 220 + dist * 1000 * k, y, 0.9, k)
            lab(c, lbl, 220, y - 50, 40, WH, k)
            bw = 420 * f * fl(st, 0.6 + i * 1.2, 0.8)
            rrect(c, 1380, y + 40, 1380 + 420, y + 90, 10, P(BG1, 0.9 * k))
            rrect(c, 1380, y + 40, 1380 + max(bw, 8), y + 90, 10, P(BLUE, k))
            lab(c, 'ECHO', 1380, y + 20, 34, BLUE, k)
        counter(c, '1/16 THE ECHO', 1590, 900 - 60, 70, OR, fl(st, 2.8))

    def D(c, t, st):   # works in your favor
        moving_paper(c, st, -80, 0, 0.2)
        rr = 360
        c.drawCircle(700, 520, rr, P(OR, 0.08))
        c.drawCircle(700, 520, rr, P(OR, 0.7, stroke=4))
        radar_site(c, 700, 600, 0.35, t, 1.0)
        b2_top(c, 1560, 360, 1.6, -90, t=st)
        lab(c, 'RADAR CAN SEE YOU HERE', 700, 860 - 20, 40, OR, fl(st, 0.2), align='center')

    def E(c, t, st):   # shrink 1,000x; guess; about 5.6x closer
        s6 = t - C.L(6)
        bp_open(c, 960, 540, 1.0)
        bp_close(c)
        r0 = 400
        r = r0 if s6 < 0 else lerp(r0, r0 / 5.6, eio(clamp(s6 / 1.6)))
        c.drawCircle(560, 540, r, P(OR, 0.10))
        c.drawCircle(560, 540, r, P(OR, 0.8, stroke=5))
        radar_site(c, 560, 600, 0.25, t, 1.0)
        c.drawCircle(560, 540, r0, P(LB2, 0.5 if s6 > 0 else 0, stroke=3))
        counter(c, '1,000x', 1380, 330, 150, WH, fl(st, 0.2), label='SMALLER ECHO', lsize=44)
        s5 = t - C.L(5)
        if s6 < 0:
            q = 0.9 + 0.1 * math.sin(st * 7)
            if s5 > 0:
                tag(c, 'GUESS', 1380, 690, int(90 * q), fl(s5, 0.0, 0.2))
        else:
            counter(c, '5.6x CLOSER', 1380, 720, 120, OR, fl(s6, 0.1))

    def F(c, t, st):   # a radar that saw you from far away now must be almost underneath you
        bp_open(c, 960, 520, 1.0)
        ground(c, 860)
        radar_site(c, 960, 860, 0.4, t, 1.0)
        k = eio(clamp((st - 0.8) / 2.0))
        R = lerp(820, 150, k)
        dome = skia.Path()
        dome.addArc(skia.Rect(960 - R, 860 - R, 960 + R, 860 + R), 180, 180)
        c.drawPath(dome, P(OR, 0.12))
        c.drawPath(dome, P(OR, 0.8, stroke=5))
        bx = -150 + st * 230
        b2_side(c, bx, 260, 3.0)
        bp_close(c)
        lab(c, 'BEFORE', 960, 120, 44, LB2, (1 - k) * fl(st, 0.2), align='center')
        lab(c, 'AFTER: ALMOST UNDERNEATH', 960, 640, 46, OR, k, align='center')

    def G(c, t, st):   # how small exactly? classified.
        bp_open(c, 960, 520, 1.0)
        bp_close(c)
        scope(c, 620, 480, 300, t, [(-30, 0.6, 0.15)], 1.0, 0.7)
        s9 = t - C.L(9)
        text(c, '?', 1360, 600, 260, 'anton', OR, fl(st, 0.2) * (1 - fl(s9, 0.0, 0.2)), shadow=0.4)
        if s9 > 0:
            stamp(c, 'CLASSIFIED', 1300, 480, s9, 110, RED)

    def Hh(c, t, st):  # it starts with the shape
        bp_open(c, 960, 520, zp(st, 0.05, 4))
        b2_top(c, 960, 520, 8.0, 0, edges=0.5 + 0.5 * clamp(st / 1.5))
        bp_close(c)
        lab(c, 'STEP 1: THE SHAPE', 1000, 150, 60, OR, fl(st, 0.5))

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cc), (C.cut(3), D), (C.cut(4), E), (C.cut(7), F), (C.cut(8), G),
             (C.cut(10), Hh)]
    return lambda c, t: run_shots(c, t, shots)


# ======================================================================= C3 THE SHAPE
FACET = [(0, 34), (8, 10), (30, -20), (20, -22), (12, -30), (0, -26)]


def faceted_jet_top(c, x, y, s, a=1.0, w=4, hi=0.0):
    pts = FACET + [(-px, py) for (px, py) in reversed(FACET[1:-1])]
    T = lambda q: (x + q[0] * s, y - q[1] * s)
    pth = poly([T(q) for q in pts])
    c.drawPath(pth, P(HULLF, 0.96 * a))
    if hi > 0:
        glow(c, pth, hi * a, 0.25, w)
    c.drawPath(pth, P(LB, a, stroke=w))
    for (p0, p1) in (((0, 34), (0, -26)), ((0, 18), (6, 4)), ((0, 18), (-6, 4)), ((6, 4), (18, -14)),
                     ((-6, 4), (-18, -14)), ((0, 2), (6, 4)), ((0, 2), (-6, 4))):
        c.drawLine(*T(p0), *T(p1), P(LB, 0.55 * a, stroke=w * 0.6))


def scene_c3(C):
    def A(c, t, st):   # no tail, on purpose
        bp_open(c, 960, 520, zp(st, 0.03))
        tail_jet_side(c, 700, 380, 12.0, hi_corner=fl(st, 1.0))
        b2_side(c, 600, 720, 14.0)
        bp_close(c)
        lab(c, 'ORDINARY JET', 1300, 210, 46, WH, fl(st, 0.2))
        tag(c, 'TAIL FIN', 940, 230, 40, fl(st, 1.0))
        lab(c, 'STEALTH BOMBER', 620, 900 - 80, 46, WH, fl(st, 0.6))
        tag(c, 'NO TAIL', 1650, 560, 48, fl(st, 1.6), color=OR)

    def B(c, t, st):   # one long smooth blade, nothing sticking up
        bp_open(c, 960, 540, zp(st, 0.05, 4))
        b2_front(c, 960, 500, 10.0, hi=0.3 * fl(st, 1.0))
        bp_close(c)
        dim_h(c, 100, 1820, 300, '172 FT WIDE', fl(st, 0.3, 0.8), WH, 50)
        dim_v(c, 1880, 432, 528, '', fl(st, 0.8), WH, 40)
        lab(c, 'NOTHING STICKING UP', 960, 700, 60, OR, fl(st, 1.8), align='center')

    def Cc(c, t, st):  # tail fin + body = a corner; corners throw radar straight back
        bp_open(c, 900, 520, zp(st, 0.04))
        tail_jet_side(c, 300, 600, 30.0, hi_corner=fl(st, 0.4))
        u = clamp((st - 0.6) / 2.0)
        ray_line(c, [(1850, 180), (610, 340), (560, 487), (1850, 330)], u, OR, 1.0, 8)
        bp_close(c)
        tag(c, 'CORNER', 520, 870 - 70, 52, fl(st, 0.4))
        lab(c, 'STRAIGHT BACK TO THE RADAR', 1300, 600, 44, OR, fl(st, 2.6), align='center')

    def D(c, t, st):   # tilted mirror and a flashlight
        bp_open(c, 960, 520, zp(st, 0.03))
        mx, my = 1100, 620
        mir = poly([(mx - 220, my + 60), (mx + 220, my - 60), (mx + 226, my - 44), (mx - 214, my + 76)])
        c.drawPath(mir, P(LB, 0.25))
        c.drawPath(mir, P(WH, 1, stroke=5))
        flashlight(c, 260, 620, 1.3, 0, 1.0, beam=0.0)
        u = clamp((st - 0.6) / 2.2)
        ray_line(c, [(360, 620), (mx, 620), (1703, 264)], u, '#fff3c4', 1.0, 9)
        bp_close(c)
        lab(c, 'TILTED MIRROR', 1100, 820, 50, WH, fl(st, 0.3), align='center')
        lab(c, 'NOT BACK AT YOU', 500, 420, 50, OR, fl(st, 3.0), align='center')

    def E(c, t, st):   # send the echo anywhere but home
        bp_open(c, 960, 520, zp(st, 0.04))
        b2_front(c, 960, 380, 8.0)
        for j, (ex, ang) in enumerate(((-400, 168), (-150, 150), (150, 30), (400, 12))):
            u = clamp((st - 0.2 - j * 0.25) / 1.4)
            x0 = 960 + ex
            end = (x0 + math.cos(math.radians(ang)) * 900, 395 + math.sin(math.radians(ang)) * 900)
            ray_line(c, [(960, 760), (x0, 395), end], u, OR, 0.95, 6)
        radar_site(c, 960, 860, 0.3, t, 1.0)
        bp_close(c)
        lab(c, 'ANYWHERE BUT HOME', 960, 200, 60, OR, fl(st, 1.6), align='center')

    def F(c, t, st):   # first stealth jet: flat panels like a cut gem; 1970s software only flat shapes
        s6 = t - C.L(6)
        bp_open(c, 960, 520, zp(st, 0.04))
        k = 1 - fl(s6, 0.0, 0.5) if s6 > 0 else 1.0
        faceted_jet_top(c, 700, 500, 11.0 * (0.7 + 0.3 * k), hi=0.4 * fl(st, 0.6))
        bp_close(c)
        lab(c, 'FIRST STEALTH JET', 700, 150, 50, WH, fl(st, 0.3) * k, align='center')
        lab(c, 'ALL FLAT PANELS', 1400, 420, 54, OR, fl(st, 1.0) * k, align='center')
        if s6 > 0:
            q = fl(s6, 0.1)
            rrect(c, 1000, 220, 1760, 760, 20, P('#06140c', 0.97 * q))
            rrect(c, 1000, 220, 1760, 760, 20, P(LB, q, stroke=5))
            lines_ = ['> ECHO CALC, 1970s', '> FLAT PANEL ...  OK', '> CURVED SURFACE ...', '  ERROR: CANNOT SOLVE']
            for i, s_ in enumerate(lines_):
                kk = fl(s6, 0.4 + i * 0.7, 0.2)
                text(c, s_, 1040, 320 + i * 100, 42, 'black', GREEN if i < 3 else RED, kk, align='left')

    def G(c, t, st):   # nickname: the Hopeless Diamond
        bp_open(c, 960, 520, zp(st, 0.05))
        ground(c, 800)
        c.drawLine(960, 800, 960, 560, P(LB, 1, stroke=10))
        dm = poly([(760, 470), (960, 380), (1160, 470), (960, 560)])
        c.drawPath(dm, P(HULLF, 1))
        glow(c, dm, 0.5, 0.2, 5)
        c.drawPath(dm, P(LB, 1, stroke=5))
        c.drawLine(760, 470, 1160, 470, P(LB, 0.6, stroke=3))
        radar_site(c, 300, 800, 0.4, t, 1.0)
        pulses(c, 300, 690, t, -15, 30, 600, 3, 0.6, 0.8, OR, 5)
        bp_close(c)
        tag(c, 'THE HOPELESS DIAMOND', 960, 250, 64, fl(st, 0.5))
        lab(c, 'TEST MODEL ON A RADAR RANGE', 1420, 700, 40, WH, fl(st, 1.2), align='center')

    def Hh(c, t, st):  # computers could handle curves; the wing got smooth
        bp_open(c, 960, 520, zp(st, 0.03))
        k = eio(clamp((st - 0.8) / 1.4))
        faceted_jet_top(c, 960, 520, 11.0, a=1 - k)
        b2_top(c, 960, 520, 7.4, 0, a=k, hi={'body': 0.4 * k})
        bp_close(c)
        lab(c, 'FLAT PANELS', 960, 140, 54, WH, (1 - k), align='center')
        lab(c, 'SMOOTH CURVES', 960, 140, 54, OR, k, align='center')

    def I(c, t, st):   # even a smooth wing has edges, and edges flash
        bp_open(c, 960, 520, zp(st, 0.05, 3))
        fsh = 0.4 + 0.6 * abs(math.sin(st * 5))
        b2_top(c, 960, 520, 8.0, 0, edges=fsh * fl(st, 0.8))
        bp_close(c)
        tag(c, 'EDGES', 960, 860 - 70, 60, fl(st, 1.0))

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cc), (C.cut(3), D), (C.cut(4), E), (C.cut(5), F), (C.cut(7), G),
             (C.cut(8), Hh), (C.cut(9), I)]
    return lambda c, t: run_shots(c, t, shots)


# ======================================================================= C4 THE EDGES
def scene_c4(C):
    def A(c, t, st):   # the edges all point the same few ways
        bp_open(c, 960, 500, zp(st, 0.04))
        b2_top(c, 960, 500, 8.0, 0, edges=fl(st, 0.6))
        bp_close(c)
        for j, sg in enumerate((1, -1)):
            k = fl(st, 1.6 + j * 0.6)
            if k <= 0:
                continue
            ang = math.atan2(0.649, -1.0 * sg)
            for i in range(3):
                x0 = 300 + i * 60 if sg > 0 else 1620 - i * 60
                y0 = 820
                dx, dy = 260 * math.cos(ang) * -sg * -1, -260 * 0.649 / math.hypot(1, 0.649)
                c.drawLine(x0, y0 - i * 30, x0 + sg * 220 * k, y0 - i * 30 - 143 * k, P(OR, k, stroke=5))
                arrowhead(c, x0 + sg * 220 * k, y0 - i * 30 - 143 * k, math.atan2(-143, sg * 220), 16, OR, k)
        lab(c, 'ONLY A FEW DIRECTIONS', 960, 940 - 100, 50, WH, fl(st, 2.4), align='center')

    def B(c, t, st):   # a knife blade in the sun
        bp_open(c, 960, 520, zp(st, 0.05))
        bl = poly([(420, 640), (1380, 420), (1500, 470), (1420, 520), (520, 690)])
        c.drawPath(bl, P(HULLF, 1))
        c.drawPath(bl, P(LB, 1, stroke=5))
        hd = poly([(300, 650), (420, 620), (450, 700), (330, 730)])
        c.drawPath(hd, P(HULLF, 1))
        c.drawPath(hd, P(LB, 1, stroke=5))
        sun_x, sun_y = 1600, 160
        c.drawCircle(sun_x, sun_y, 60, P(OR, 0.9))
        for j in range(12):
            an = j * math.pi / 6 + st * 0.3
            c.drawLine(sun_x + math.cos(an) * 80, sun_y + math.sin(an) * 80, sun_x + math.cos(an) * 110,
                       sun_y + math.sin(an) * 110, P(OR, 0.8, stroke=5))
        f = abs(math.sin(st * 2.2))
        gx, gy = 980, 512
        c.drawCircle(gx, gy, 30 + 60 * f, P(WH, 0.5 * f, blur=20))
        for j in range(4):
            an = j * math.pi / 4
            L = 40 + 120 * f
            c.drawLine(gx - math.cos(an) * L, gy - math.sin(an) * L, gx + math.cos(an) * L, gy + math.sin(an) * L,
                       P(WH, 0.9 * f, stroke=4))
        bp_close(c)
        lab(c, 'FLASH!', 980, 360, 64, WH, fl(st, 0.8), align='center')

    def Cc(c, t, st):  # line every edge up; flashes fire in a few narrow beams
        bp_open(c, 960, 520, zp(st, 0.03))
        b2_top(c, 960, 520, 4.0, 0, edges=0.8)
        k = fl(st, 3.8, 1.0)
        for ang in (-33 - 90 + 180, -33 - 90, 33 + 90, 33 - 90):
            pass
        dirs = [math.degrees(math.atan2(-1.0, 0.649)), math.degrees(math.atan2(-1.0, -0.649)),
                math.degrees(math.atan2(1.0, 0.649)), math.degrees(math.atan2(1.0, -0.649))]
        for d in dirs:
            L = 760 * k
            for wdt, al in ((40, 0.15), (16, 0.35), (5, 0.9)):
                c.drawLine(960, 520, 960 + math.cos(math.radians(d)) * L, 520 + math.sin(math.radians(d)) * L,
                           P(OR, al * k, stroke=wdt))
        bp_close(c)
        lab(c, 'EDGES LINED UP', 960, 140, 54, WH, fl(st, 0.3), align='center')
        lab(c, 'A FEW NARROW BEAMS', 960, 860 - 40, 54, OR, k, align='center')

    def D(c, t, st):   # miss those beams, and radar sees almost nothing
        bp_open(c, 960, 520, 1.0)
        R = 330
        c.drawCircle(960, 500, R, P(LB2, 0.6, stroke=3))
        b2_top(c, 960, 500, 2.6, 0)
        dirs = [math.degrees(math.atan2(-1.0, 0.649)), math.degrees(math.atan2(-1.0, -0.649)),
                math.degrees(math.atan2(1.0, 0.649)), math.degrees(math.atan2(1.0, -0.649))]
        for d in dirs:
            c.drawLine(960, 500, 960 + math.cos(math.radians(d)) * 480, 500 + math.sin(math.radians(d)) * 480,
                       P(OR, 0.3, stroke=14))
        ra = (st * 34 + 10) % 360
        rx, ry = 960 + math.cos(math.radians(ra)) * R, 500 + math.sin(math.radians(ra)) * R
        near = min(abs(((ra - d) + 180) % 360 - 180) for d in dirs)
        hit = clamp(1 - near / 6.0)
        c.drawCircle(rx, ry, 22, P(OR if hit > 0.2 else LB, 1))
        bp_close(c)
        lab(c, 'RADAR', rx, ry - 36, 32, WH, 1.0, align='center')
        lab(c, 'FLASH!' if hit > 0.2 else 'ALMOST NOTHING', 1560, 840, 52, OR if hit > 0.2 else GREEN, fl(st, 0.3),
            align='center')

    def E(c, t, st):   # the first stealth jet's panels were six-sided; every seam matched the wing's edge
        bp_open(c, 960, 520, zp(st, 0.05))
        te = poly([(120, 860), (1800, 200)], False)
        c.drawPath(poly([(120, 860), (1800, 200), (1800, 60), (120, 60)]), P(HULLF, 0.9))
        c.drawPath(te, P(LB, 1, stroke=8))
        ang = math.degrees(math.atan2(200 - 860, 1800 - 120))
        for i, (x, y) in enumerate(((720, 360), (1100, 250))):
            panel_hex(c, x, y, 130, fl(st, 0.4 + i * 0.4), LB, 4, hi=0.4 * fl(st, 1.4), rot=ang)
        k = fl(st, C.L(6) - C.L(5), 0.6)
        if k > 0:
            for (x, y) in ((720, 360), (1100, 250)):
                for sg in (-1, 1):
                    ox, oy = x + math.cos(math.radians(ang + 90)) * 112 * sg, y + math.sin(math.radians(ang + 90)) * 112 * sg
                    c.drawLine(ox - math.cos(math.radians(ang)) * 70, oy - math.sin(math.radians(ang)) * 70,
                               ox + math.cos(math.radians(ang)) * 70, oy + math.sin(math.radians(ang)) * 70,
                               P(OR, k, stroke=7))
        bp_close(c)
        lab(c, 'WING EDGE', 1350, 560, 44, WH, fl(st, 0.2), align='center')
        lab(c, 'SEAMS PARALLEL TO THE EDGE', 900, 860 - 60, 46, OR, k, align='center')

    def F(c, t, st):   # door hinges, gaps, even screws
        bp_open(c, 960, 520, zp(st, 0.06))
        rrect(c, 360, 220, 1560, 760, 10, P(HULLF, 1))
        rrect(c, 360, 220, 1560, 760, 10, P(LB, 1, stroke=5))
        door = poly([(560, 330), (1360, 330), (1360, 650), (560, 650)])
        c.drawPath(door, P(LB, 1, stroke=4))
        for i in range(10):
            x = 600 + i * 80
            c.drawCircle(x, 300, 8, P(LB, 1, stroke=3))
            c.drawCircle(x, 680, 8, P(LB, 1, stroke=3))
        for y in (380, 600):
            rrect(c, 520, y - 20, 560, y + 20, 6, P(LB, 1, stroke=3))
        bp_close(c)
        callout(c, 540, 380, 700, 150, 'HINGES', clamp(st / 0.8), OR, 46)
        callout(c, 1360, 480, 1560, 860 - 40, 'GAPS', clamp((st - 1.0) / 0.8), OR, 46)
        callout(c, 1160, 680, 1500, 140, 'SCREWS', clamp((st - 2.0) / 0.8), OR, 46)

    def G(c, t, st):   # one open panel could undo all of it
        bp_open(c, 960, 520, 1.0)
        b2_front(c, 760, 400, 7.0, flash=[(-30, -3, fl(st, 0.8) * (0.6 + 0.4 * abs(math.sin(st * 6))))])
        x0, y0 = 760 - 30 * 7.0, 400 + 3 * 7.0
        c.drawLine(x0 - 30, y0, x0 + 20, y0 + 60 * fl(st, 0.5), P(OR, 1, stroke=6))
        bp_close(c)
        scope(c, 1520, 620, 230, t, [(-20, 0.55, 0.9 * fl(st, 0.8))], 1.0, 0.8)
        tag(c, 'ONE OPEN PANEL', 760, 220, 54, fl(st, 0.3))

    def Hh(c, t, st):  # shape bends the echo away, skin swallows the rest
        bp_open(c, 960, 520, zp(st, 0.03))
        b2_front(c, 960, 420, 9.0, hi=0.4 * fl(st, 2.2))
        for j, ex in enumerate((-560, -260, 240, 540)):
            u = clamp((st - 0.2 - j * 0.15) / 1.2)
            x0 = 960 + ex
            end = (x0 + (-700 if ex < 0 else 700), 0)
            ray_line(c, [(x0, 940), (x0, 436), end], u, OR, 0.9, 6)
        for j, ex in enumerate((-100, 60)):
            u = clamp((st - 2.0 - j * 0.2) / 0.8)
            x0 = 960 + ex
            if u > 0:
                ray_line(c, [(x0, 940), (x0, 450)], u, BLUE, 1.0 - fl(st, 3.2, 0.8) * 0.8, 6)
        bp_close(c)
        lab(c, 'SHAPE: BENDS IT AWAY', 560, 220, 48, OR, fl(st, 0.8), align='center')
        lab(c, 'SKIN: SWALLOWS THE REST', 1400, 220, 48, BLUE, fl(st, 2.2), align='center')

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cc), (C.cut(4), D), (C.cut(5), E), (C.cut(7), F), (C.cut(8), G),
             (C.cut(9), Hh)]
    return lambda c, t: run_shots(c, t, shots)


# ======================================================================= C5 THE SKIN
def layers(c, x0, y0, x1, y1, st, a=1.0, wave=0.0, t=0.0):
    specs = [('SPECIAL COATINGS', OR, 0.18), ('COMPOSITE SKIN', LB, 0.42), ('STRUCTURE', LB2, 0.40)]
    y = y0
    H_ = y1 - y0
    for i, (lbl, colr, f) in enumerate(specs):
        k = fl(st, 0.3 + i * 0.5)
        h = H_ * f
        if k > 0:
            c.drawRect(skia.Rect(x0, y, x0 + (x1 - x0) * k, y + h), P(colr, 0.22 * a))
            c.drawRect(skia.Rect(x0, y, x0 + (x1 - x0) * k, y + h), P(colr, a, stroke=3))
            text(c, lbl, x1 + 30, y + h / 2 + 14, 40, 'black', colr, k * a, align='left')
        y += h


def scene_c5(C):
    def A(c, t, st):   # skin made to soak up radar
        bp_open(c, 960, 520, zp(st, 0.04))
        b2_top(c, 960, 500, 7.6, 0, hi={'skin': fl(st, 0.8, 1.0)})
        for j in range(4):
            f = ((st * 0.6 + j / 4.0) % 1.0)
            y = 100 + f * 300
            c.drawLine(300, y, 1620, y, P(BLUE, 0.6 * (1 - f) * (1 - 0.7 * fl(st, 1.0)), stroke=5))
        bp_close(c)
        lab(c, 'SOAKS UP RADAR', 960, 860 - 40, 56, OR, fl(st, 1.4), align='center')

    def B(c, t, st):   # composites, then special coatings
        bp_open(c, 960, 520, zp(st, 0.03))
        layers(c, 240, 300, 1150, 760, st)
        bp_close(c)
        lab(c, 'SKIN CROSS-SECTION (SIMPLIFIED)', 240, 240, 40, WH, fl(st, 0.2))

    def Cc(c, t, st):  # partly absorbed, turned into a whisper of heat
        bp_open(c, 960, 520, 1.0)
        layers(c, 240, 300, 1150, 760, 9.0)
        pts = []
        for i in range(90):
            yy = 20 + i * 5
            amp = 70 if yy < 300 else 70 * math.exp(-(yy - 300) / 40.0)
            pts.append((560 + amp * math.sin(yy / 22.0 - t * 8), yy))
        trace(c, pts, clamp(st / 1.4), BLUE, 1.0, 6)
        heat_wiggle(c, 900, 290, t, fl(st, 1.6), 4, 120, OR, 60)
        bp_close(c)
        lab(c, 'RADAR WAVE', 380, 180, 44, BLUE, fl(st, 0.2), align='center')
        lab(c, 'A WHISPER OF HEAT', 1040, 150, 48, OR, fl(st, 2.0), align='center')

    def D(c, t, st):   # fussy skin; climate-controlled hangars
        bp_open(c, 960, 540, zp(st, 0.04))
        hg = skia.Path()
        hg.moveTo(260, 820)
        hg.lineTo(260, 420)
        hg.quadTo(960, 160, 1660, 420)
        hg.lineTo(1660, 820)
        c.drawPath(hg, P(HULLF, 0.8))
        c.drawPath(hg, P(LB, 1, stroke=6))
        ground(c, 820)
        b2_side(c, 600, 820 - 11.5 * 11.0, 11.0, gear=1.0)
        bp_close(c)
        k = fl(st, C.L(4) - C.L(3))
        tag(c, 'CLIMATE-CONTROLLED', 820, 380, 56, k)
        lab(c, 'TEMPERATURE', 420, 520, 40, WH, fl(st, C.L(4) - C.L(3) + 1.0), align='center')
        lab(c, 'HUMIDITY', 1500, 520, 40, WH, fl(st, C.L(4) - C.L(3) + 1.6), align='center')
        lab(c, 'FUSSY.', 820, 400, 70, OR, fl(st, 0.2) * (1 - k), align='center')

    def E(c, t, st):   # over 200 people keep it stealthy
        bp_open(c, 960, 540, 1.0)
        n = 0
        for r in range(4):
            for k_ in range(14):
                x, y = 220 + k_ * 70, 330 + r * 150
                p = pop(st, 0.1 + n * 0.012, 0.25)
                n += 1
                if p > 0:
                    scale_person(c, x, y + 60, 110 * p)
        bp_close(c)
        counter(c, '200+', 1520, 480, 210, OR, fl(st, 0.2), label='PEOPLE ON STEALTH UPKEEP', lsize=36)

    def F(c, t, st):   # paint guns, sanders, razor blades
        bp_open(c, 960, 540, zp(st, 0.04))
        for i, (kind, lbl) in enumerate((('gun', 'PAINT GUNS'), ('sander', 'SANDERS'), ('blade', 'RAZOR BLADES'))):
            p = pop(st, 0.3 + i * 0.8, 0.35)
            if p <= 0:
                continue
            x = 420 + i * 540
            c.save()
            c.translate(x, 470)
            c.scale(p, p)
            toolbox_icon(c, kind, 0, 0, 1.6, 1.0)
            c.restore()
            lab(c, lbl, x, 720, 50, WH, p, align='center')
        bp_close(c)

    def G(c, t, st):   # stealth is the bomber's only defense in combat
        bp_open(c, 960, 520, zp(st, 0.04))
        b2_side(c, 330, 520, 18.0)
        k = fl(st, 0.8, 0.8)
        sh = skia.Path()
        sh.addOval(skia.Rect(240, 330, 1680, 640))
        c.drawPath(sh, P(OR, 0.6 * k, stroke=6))
        c.drawPath(sh, P(OR, 0.25 * k, stroke=24, blur=12))
        bp_close(c)
        text(c, '"THE ONLY MEANS OF DEFENSE"', 960, 200, 60, 'anton', WH, fl(st, 1.4), shadow=0.4)
        lab(c, 'U.S. AIR FORCE, WHITEMAN AIR FORCE BASE', 960, 790, 36, LB, fl(st, 2.0), align='center')

    def Hh(c, t, st):  # would you bet your whole mission on a coat of paint?
        moving_paper(c, st, -40, 0, 0.3)
        b2_top(c, 960, 470, 6.0 + 0.6 * eio(clamp(st / 3)), 0, hi={'skin': 0.8})
        text(c, 'WOULD YOU?', 960, 820, 130, 'anton', OR, fl(st, 0.4), shadow=0.5)

    def I(c, t, st):   # so far nothing on radar; hardest part ahead: four very hot engines
        s10 = t - C.L(10)
        bp_open(c, 960, 520, 1.0)
        if s10 < 0:
            bp_close(c)
            scope(c, 640, 470, 300, t, [], 1.0, 0.7)
            lab(c, 'NO CONTACT', 640, 860 - 30, 50, GREEN, fl(st, 0.3), align='center')
            lab(c, 'SO FAR, SO GOOD', 1380, 420, 60, WH, fl(st, 0.8), align='center')
            lab(c, 'THE HARDEST PART', 1380, 560, 56, OR, fl(st, 2.2), align='center')
            lab(c, 'IS STILL AHEAD', 1380, 640, 56, OR, fl(st, 2.6), align='center')
        else:
            b2_top(c, 960, 500, 8.0, 0, xray=0.6, hi={'engines': fl(s10, 0.2)})
            heat_wiggle(c, 960 - 17 * 8, 330, t, fl(s10, 0.8), 3, 100, OR, 40)
            heat_wiggle(c, 960 + 17 * 8, 330, t, fl(s10, 0.8), 3, 100, OR, 40)
            bp_close(c)
            tag(c, '4 HOT ENGINES', 960, 860 - 40, 56, fl(s10, 0.3))

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cc), (C.cut(3), D), (C.cut(5), E), (C.cut(6), F), (C.cut(7), G),
             (C.cut(8), Hh), (C.cut(9), I)]
    return lambda c, t: run_shots(c, t, shots)


# ======================================================================= C6 THE ENGINES
def suv(c, x, y, s, a=1.0):
    body = poly([(x - 90 * s, y), (x - 90 * s, y - 50 * s), (x - 50 * s, y - 90 * s), (x + 50 * s, y - 90 * s),
                 (x + 80 * s, y - 50 * s), (x + 95 * s, y - 45 * s), (x + 95 * s, y)])
    c.drawPath(body, P(HULLF, a))
    c.drawPath(body, P(LB, a, stroke=4))
    for wx in (-55, 55):
        c.drawCircle(x + wx * s, y, 22 * s, P(BG1, a))
        c.drawCircle(x + wx * s, y, 22 * s, P(LB, a, stroke=4))


def fan_face(c, x, y, r, t, spin=1.0, a=1.0, glint=0.0):
    c.drawCircle(x, y, r * 1.08, P(HULLF, a))
    c.drawCircle(x, y, r * 1.08, P(LB, a, stroke=6))
    n = 22
    for j in range(n):
        an = j * 2 * math.pi / n + t * spin * 3.0
        x1, y1 = x + math.cos(an) * r, y + math.sin(an) * r
        c.drawLine(x + math.cos(an + 0.25) * r * 0.25, y + math.sin(an + 0.25) * r * 0.25, x1, y1, P(LB, a, stroke=5))
        g = glint * clamp(1 - abs(((an % (2 * math.pi)) - 5.5) / 0.6))
        if g > 0:
            c.drawLine(x + math.cos(an + 0.25) * r * 0.25, y + math.sin(an + 0.25) * r * 0.25, x1, y1, P(WH, g * a, stroke=10))
    c.drawCircle(x, y, r * 0.22, P(BG1, a))
    c.drawCircle(x, y, r * 0.22, P(LB, a, stroke=5))


def scene_c6(C):
    def A(c, t, st):   # four jet engines inside its wing
        bp_open(c, 960, 500, zp(st, 0.06, 4))
        b2_top(c, 960, 500, 8.4, 0, xray=fl(st, 0.4), hi={'engines': fl(st, 1.2)})
        bp_close(c)
        for i, ex in enumerate((-20, -14, 14, 20)):
            x = 960 + ex * 8.4
            counter(c, str(i + 1), x, 860 - 40, 70, OR, fl(st, 1.6 + i * 0.3))

    def B(c, t, st):   # 17,300 pounds of thrust each
        bp_open(c, 900, 520, zp(st, 0.03))
        turbofan_cut(c, 760, 540, 70.0, t, spin=1.0, heat=0.6)
        flow(c, [(160, 540), (300, 540)], t, BLUE, 200, 60, 16, 1.0, 6)
        flow(c, [(1230, 540), (1500, 540)], t, OR, 260, 60, 16, 1.0, 6)
        bp_close(c)
        n = 17300 * eout(clamp((st - 0.6) / 1.4))
        counter(c, '%s LB' % fmt(n), 1500, 840, 110, OR, fl(st, 0.5), label=None)
        lab(c, 'THRUST, EACH ENGINE', 1500, 680, 40, WH, fl(st, 0.5), align='center')

    def Cc(c, t, st):  # about the weight of four family SUVs, times four engines
        bp_open(c, 960, 540, 1.0)
        for i in range(4):
            p = pop(st, 0.2 + i * 0.25, 0.3)
            if p > 0:
                suv(c, 260 + i * 230, 520, 1.0 * p)
        lab(c, '= ONE ENGINE', 640, 680, 50, WH, fl(st, 1.4), align='center')
        k = fl(st, 2.2)
        if k > 0:
            text(c, 'x4', 1340, 560, 220, 'anton', OR, k, shadow=0.4)
            lab(c, 'ENGINES', 1340, 680, 50, OR, k, align='center')
        bp_close(c)
        lab(c, 'ROUGH COMPARISON', 960, 860 - 20, 32, LB2, fl(st, 0.4), align='center')

    def D(c, t, st):   # a spinning fan is a radar mirror; hundreds of blades glinting
        bp_open(c, 960, 520, zp(st, 0.05))
        fan_face(c, 700, 450, 250, t, 1.0, 1.0, glint=fl(st, 1.0))
        for j in range(3):
            f = ((st * 0.6 + j / 3.0) % 1.0)
            pulse_arc(c, 700, 450, 280 + f * 900, 0, 30, 0.7 * (1 - f) * fl(st, 0.6), OR, 7)
        bp_close(c)
        lab(c, 'ENGINE FAN', 700, 860 - 20, 50, WH, fl(st, 0.2), align='center')
        lab(c, 'A RADAR MIRROR', 1460, 360, 60, OR, fl(st, 1.0), align='center')
        lab(c, 'GLINT', 1460, 620, 80, WH, fl(st, C.L(4) - C.L(3)) * (0.5 + 0.5 * abs(math.sin(st * 6))), align='center')

    def E(c, t, st):   # engines buried, fans deep inside; air slips in through openings on top
        z = 1.0 + 0.6 * eio(clamp((st - 0.4) / 2.0))
        bp_open(c, 1060, 470, z)
        b2_side(c, 220, 560, 24.0, inner=1.0)
        if st > 2.0:
            flow(c, [(220 + 47.5 * 24, 560 - 9.0 * 24), (220 + 47 * 24, 560 - 6.6 * 24), (220 + 44 * 24, 560 - 3.0 * 24),
                     (220 + 44 * 24, 560 - 1.4 * 24)], t, BLUE, 140, 40, 14, fl(st, 2.0), 5)
        bp_close(c)
        lab(c, 'ENGINE: BURIED IN THE WING', 960, 150, 50, OR, fl(st, 0.6), align='center')
        lab(c, 'AIR IN FROM ON TOP', 1500, 860 - 30, 46, BLUE, fl(st, C.L(6) - C.L(5)), align='center')

    def F(c, t, st):   # from below, radar never gets a straight look at those blades
        bp_open(c, 960, 520, zp(st, 0.04))
        b2_side(c, 160, 420, 24.0, inner=1.0)
        ground(c, 900)
        radar_site(c, 900, 900, 0.35, t, 1.0)
        u = clamp(st / 1.4)
        ray_line(c, [(900, 790), (980, 470), (1800, 760)], u, OR, 1.0, 6)
        bp_close(c)
        lab(c, 'BLADES HIDDEN', 1160, 330, 46, WH, fl(st, 1.2), align='center')
        lab(c, 'NO STRAIGHT LOOK', 1500, 560, 50, OR, fl(st, 1.8), align='center')

    def G(c, t, st):   # radar problem solved; Ray nods, then frowns
        paper(c)
        grid(c)
        crew_cabin(c, st, t, 0.45, labels=0.0, ray_turn=fl(st, 1.0))
        darken(c, 0.25)
        tag(c, 'RADAR: SOLVED', 960, 300, 64, fl(st, 0.2), color=GREEN)
        vignette(c, 0.42)

    def Hh(c, t, st):  # jet engines make heat, and heat glows
        bp_open(c, 900, 520, zp(st, 0.05))
        turbofan_cut(c, 760, 540, 70.0, t, spin=1.0, heat=1.0)
        hot_blob(c, 1420, 540, 300, 150, fl(st, 0.4) * (0.85 + 0.15 * math.sin(st * 9)))
        heat_wiggle(c, 760, 360, t, fl(st, 0.3), 5, 160, OR, 50)
        bp_close(c)
        lab(c, 'HEAT GLOWS', 1420, 860 - 20, 64, OR, fl(st, 1.4), align='center')

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cc), (C.cut(3), D), (C.cut(5), E), (C.cut(7), F), (C.cut(8), G),
             (C.cut(9), Hh)]
    return lambda c, t: run_shots(c, t, shots)


# ======================================================================= C7 THE HEAT
def bomber_heat(c, x, y, s, k_plume, smudge=0.0, a=1.0):
    """bomber silhouette in a thermal picture: dark body, plume that cools with k_plume (1 = hot)."""
    b2_top(c, x, y, s, 90, a, w=2, color='#6a4a8a', fill='#1a0f2a')
    if k_plume > 0:
        hot_blob(c, x - 34 * s - 60 * k_plume * s, y - 17 * s, 50 * s * k_plume + 20, 12 * s, k_plume, a)
        hot_blob(c, x - 34 * s - 60 * k_plume * s, y + 17 * s, 50 * s * k_plume + 20, 12 * s, k_plume, a)
    if smudge > 0:
        c.drawOval(skia.Rect(x - 40 * s, y - 30 * s, x + 20 * s, y + 30 * s), P('#4a1a7a', 0.4 * smudge * a, blur=20))


def scene_c7(C):
    def A(c, t, st):   # exhaust could glow like a torch on a heat camera
        bp_open(c, 960, 520, 1.0)
        bp_close(c)
        heat_view(c, 200, 150, 1720, 820)
        c.save()
        c.clipRect(skia.Rect(204, 154, 1716, 816))
        bomber_heat(c, 1150 + 20 * math.sin(st), 500, 5.0, 1.0 * fl(st, 0.4, 0.8))
        c.restore()
        lab(c, 'WITHOUT TRICKS (ILLUSTRATION)', 960, 790, 38, OR, fl(st, 1.2), align='center')

    def B(c, t, st):   # mixed with cool outside air
        bp_open(c, 960, 520, zp(st, 0.03))
        rrect(c, 260, 380, 1660, 640, 120, P(HULLF, 0.9))
        rrect(c, 260, 380, 1660, 640, 120, P(LB, 1, stroke=5))
        flow(c, [(200, 510), (900, 510), (1700, 510)], t, OR, 260, 60, 18, 1.0, 8)
        flow(c, [(500, 200), (500, 330), (700, 430), (1000, 460)], t, BLUE, 220, 60, 16, fl(st, 0.6), 7)
        flow(c, [(500, 820), (500, 690), (700, 590), (1000, 560)], t, BLUE, 220, 60, 16, fl(st, 0.6), 7)
        mixk = fl(st, 1.4, 1.0)
        c.drawRect(skia.Rect(1100, 400, 1640, 620), P(mix(OR, BLUE, 0.5), 0.25 * mixk))
        bp_close(c)
        lab(c, 'HOT EXHAUST', 400, 470, 40, OR, fl(st, 0.2), align='center')
        lab(c, 'COOL OUTSIDE AIR', 500, 160, 42, BLUE, fl(st, 0.6), align='center')
        lab(c, 'MIXED: COOLER', 1380, 360, 46, WH, mixk, align='center')

    def Cc(c, t, st):  # flattened, pushed out over the top of the wing
        bp_open(c, 960, 520, zp(st, 0.05))
        b2_top(c, 960, 380, 9.0, 0, exhaust=1.0, hi={'exhaust': 0.7}, t=t)
        bp_close(c)
        lab(c, 'FLATTENED', 560, 800, 46, OR, fl(st, 0.4), align='center')
        lab(c, 'OVER THE TOP OF THE WING', 1350, 800, 46, WH, fl(st, 1.0), align='center')

    def D(c, t, st):   # a titanium deck lined with heat-resistant tiles
        bp_open(c, 960, 520, zp(st, 0.06))
        deck = poly([(360, 300), (1560, 300), (1720, 760), (200, 760)])
        c.drawPath(deck, P(HULLF, 1))
        c.save()
        c.clipPath(deck, doAntiAlias=True)
        for i in range(-2, 22):
            for j in range(9):
                x0 = 200 + i * 80 + (j % 2) * 40
                y0 = 300 + j * 52
                k = fl(st, 1.2 + (i + j) * 0.03, 0.2)
                if k > 0:
                    rrect(c, x0 + 3, y0 + 3, x0 + 77, y0 + 49, 6, P(OR, 0.25 * k))
                    rrect(c, x0 + 3, y0 + 3, x0 + 77, y0 + 49, 6, P(LB, 0.8 * k, stroke=2))
        c.restore()
        c.drawPath(deck, P(LB, 1, stroke=6))
        for j in range(6):
            f = ((st * 0.8 + j / 6.0) % 1.0)
            y = 330 + j * 70
            c.drawLine(300 + f * 1200, y, 380 + f * 1200, y, P(mix(OR, LB, f), (1 - f), stroke=8))
        bp_close(c)
        tag(c, 'TITANIUM DECK', 960, 220, 56, fl(st, 0.3))
        lab(c, 'HEAT-RESISTANT TILES', 960, 860 - 20, 50, OR, fl(st, 1.4), align='center')

    def E(c, t, st):   # from below, the wing itself blocks the hottest part
        bp_open(c, 960, 520, zp(st, 0.03))
        ground(c, 880)
        b2_side(c, 300, 420, 18.0)
        for j in range(5):
            f = ((st + j / 5.0) % 1.0)
            c.drawLine(300 - f * 260, 420 - 30 - j * 4, 300 - f * 260 - 60, 420 - 30 - j * 4, P(OR, (1 - f), stroke=7))
        sx, sy = 520, 880
        rrect(c, sx - 40, sy - 50, sx + 40, sy, 8, P(HULLF, 1))
        rrect(c, sx - 40, sy - 50, sx + 40, sy, 8, P(LB, 1, stroke=4))
        u = clamp(st / 1.0)
        ray_line(c, [(sx, sy - 50), (330, 440)], u, LB, 0.9, 4)
        bp_close(c)
        lab(c, 'HEAT SENSOR', sx, 860 - 100, 40, WH, fl(st, 0.2), align='center')
        tag(c, 'BLOCKED BY THE WING', 1160, 640, 50, fl(st, 1.2))
        lab(c, 'EXHAUST ON TOP', 300, 200, 44, OR, fl(st, 0.6), align='center')

    def F(c, t, st):   # sawtooth edges stir the plume so it cools faster
        bp_open(c, 960, 520, zp(st, 0.05))
        pts = []
        for i in range(13):
            pts.append((300 + i * 110, 520 if i % 2 == 0 else 440))
        c.drawPath(poly(pts, False), P(LB, 1, stroke=7))
        for i in range(6):
            x = 355 + i * 220
            for j in range(3):
                an = st * 4 + j * 2.1
                r = 40 + j * 10
                p = skia.Path()
                p.addArc(skia.Rect(x - r, 640 - r, x + r, 640 + r), math.degrees(an), 220)
                c.drawPath(p, P(mix(OR, BLUE, fl(st, 1.0, 2.0)), 0.8, stroke=5))
        bp_close(c)
        tag(c, 'SAWTOOTH EDGE', 960, 300, 56, fl(st, 0.3))
        lab(c, 'STIRS THE PLUME, COOLS IT FASTER', 960, 860 - 20, 46, OR, fl(st, 1.0), align='center')

    def G(c, t, st):   # to a heat camera on the ground, a smudge
        bp_open(c, 960, 520, 1.0)
        bp_close(c)
        heat_view(c, 200, 150, 1720, 820)
        c.save()
        c.clipRect(skia.Rect(204, 154, 1716, 816))
        bomber_heat(c, 1100 + 20 * math.sin(st), 500, 3.0, 0.15, smudge=1.0)
        c.restore()
        lab(c, 'A SMUDGE', 960, 790, 50, OR, fl(st, 0.8), align='center')

    def Hh(c, t, st):  # radar, handled; heat, handled; feeling invisible
        moving_paper(c, st, -120, 0, 0.3)
        clouds_scroll(c, st, 200, 0.7, 760)
        bomber_fly_top(c, st, 960, 420, 5.5, 90)
        tag(c, 'RADAR: HANDLED', 600, 220, 52, fl(st, 0.3), color=GREEN)
        tag(c, 'HEAT: HANDLED', 1340, 220, 52, fl(st, 1.2), color=GREEN)

    def I(c, t, st):   # Ray glances at a warning light: we've got a problem
        paper(c)
        grid(c)
        crew_cabin(c, st, t, 0.4, labels=0.0, warn=fl(st, 0.2), ray_turn=fl(st, 0.6))
        darken(c, 0.2)
        ray(c, t, 'We\'ve got a problem.', fl(st, 1.6), y=320)
        vignette(c, 0.42)

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cc), (C.cut(3), D), (C.cut(4), E), (C.cut(5), F), (C.cut(6), G),
             (C.cut(7), Hh), (C.cut(8), I)]
    return lambda c, t: run_shots(c, t, shots)


# ======================================================================= C8 THE CONTRAIL
def trail_pts(x_head, y, n=70, step=24, wob=0.0, t=0.0):
    return [(x_head - (n - i) * step, y + wob * math.sin(i * 0.3 + t)) for i in range(n)]


def scene_c8(C):
    def A(c, t, st):   # invisible to radar, still drawing on the sky
        moving_paper(c, st, -100, 0, 0.15)
        bx = 1200
        contrail(c, trail_pts(bx - 80, 400), t, clamp(st / 3.0), 0.95, 22)
        bomber_fly_top(c, st, bx, 400, 3.4, 90)
        scope(c, 1640, 640, 150, t, [], 1.0, 0.7)
        lab(c, 'RADAR: NOTHING', 1640, 850, 34, GREEN, fl(st, 0.6), align='center')

    def B(c, t, st):   # a white line stretching for miles: a contrail
        moving_paper(c, st, -60, 0, 0.15)
        bx = 1600 - 60 * st
        pts = trail_pts(bx - 40, 330, 90, 20)
        contrail(c, pts, t, 1.0, 1.0, 20)
        b2_top(c, bx, 330, 1.5, 90)
        dim_h(c, 160, bx - 60, 520, 'MILES OF CONTRAIL', fl(st, 0.6, 1.0), WH, 46)

    def Cc(c, t, st):  # water from the exhaust freezes into ice crystals
        bp_open(c, 960, 520, zp(st, 0.04))
        for i in range(6):
            x = 300 + i * 260
            k = fl(st, 0.3 + i * 0.25)
            f = fl(st, 1.6 + i * 0.25)
            if k > 0:
                c.drawCircle(x, 400, 36 * k * (1 - f), P(BLUE, 0.8))
            if f > 0:
                for j in range(6):
                    an = j * math.pi / 3
                    c.drawLine(x, 620, x + math.cos(an) * 60 * f, 620 + math.sin(an) * 60 * f, P(WH, f, stroke=6))
                    c.drawLine(x + math.cos(an) * 30 * f, 620 + math.sin(an) * 30 * f,
                               x + math.cos(an + 0.5) * 45 * f, 620 + math.sin(an + 0.5) * 45 * f, P(WH, f, stroke=4))
            if f > 0 and f < 1:
                arrowhead(c, x, 510, math.pi / 2, 18, LB, f * (1 - f) * 4)
        bp_close(c)
        lab(c, 'WATER FROM THE EXHAUST', 960, 280, 48, BLUE, fl(st, 0.3), align='center')
        lab(c, 'ICE CRYSTALS', 960, 800, 56, WH, fl(st, 1.8), align='center')

    def D(c, t, st):   # a bright white arrow, pointing straight at you
        moving_paper(c, st, -80, 0, 0.2)
        bx = 1300
        contrail(c, trail_pts(bx - 60, 450, 60, 22), t, 1.0, 0.95, 22)
        b2_top(c, bx, 450, 2.2, 90)
        k = fl(st, 0.3, 0.6)
        if k > 0:
            c.drawLine(240, 450, 240 + (bx - 340) * k, 450, P(OR, 0.9, stroke=10))
            arrowhead(c, 240 + (bx - 340) * k + 20, 450, 0, 40, OR, k)
        tag(c, 'YOU ARE HERE', bx, 300, 50, fl(st, 0.9))

    def E(c, t, st):   # radar can't see it, but anyone who looks up can
        moving_paper(c, st, -40, 0, 0.15)
        contrail(c, trail_pts(1250, 240, 60, 22), t, 1.0, 0.95, 18)
        b2_top(c, 1320, 240, 1.4, 90)
        ground(c, 880)
        scale_person(c, 700, 880, 260, pose=dict(larm=-10, rarm=-150, rarm2=-160))
        scope(c, 1560, 680, 150, t, [], 1.0, 0.7)
        lab(c, 'RADAR: NOTHING', 1560, 870, 34, GREEN, fl(st, 0.2), align='center')
        lab(c, 'EYES: EASY', 700, 560, 52, OR, fl(st, 0.8), align='center')

    def F(c, t, st):   # 1990s laser sensor; Pilot Alert System warns as a contrail starts
        z = 1.0 + 0.04 * eio(clamp(st / 8))
        bp_open(c, 960, 520, z)
        b2_side(c, 900, 430, 13.0)
        contrail(c, [(900 - (40 - i) * 22, 430 - 10) for i in range(40)], t, clamp((st - 4.0) / 2.0), 0.9, 16)
        sweep = math.sin(st * 2.5) * 8
        for j in range(10):
            f = ((st * 1.6 + j / 10.0) % 1.0)
            x = 900 - f * 820
            y = 410 + sweep * f * 10
            c.drawCircle(x, y, 5, P(RED, (1 - f)))
        c.drawLine(900, 410, 100, 410 + sweep * 10, P(RED, 0.35, stroke=3))
        bp_close(c)
        tag(c, '1990s: LASER SENSOR', 600, 220, 52, fl(st, 0.3))
        k = fl(st, C.L(6) - C.L(5))
        lab(c, 'PILOT ALERT SYSTEM', 1400, 680, 58, OR, k, align='center')
        if st > 4.2:
            on = 1.0 if (t * 3) % 1 < 0.55 else 0.3
            rrect(c, 1200, 740, 1600, 820, 14, P(OR, on))
            text(c, 'CONTRAIL', 1400, 796, 46, 'black', BG1, 1.0)

    def G(c, t, st):   # climb or drop until the line fades
        bp_open(c, 960, 520, 1.0)
        c.drawRect(skia.Rect(-100, 300, W + 100, 520), P(WH, 0.08))
        lab(c, 'CONTRAIL-FORMING AIR', 1500, 340, 38, LB, fl(st, 0.2), align='center')
        k = eio(clamp((st - 0.6) / 2.0))
        y = lerp(410, 640, k)
        bx = 1100
        pts = []
        for i in range(60):
            xx = bx - (60 - i) * 18
            yy = lerp(410, 640, eio(clamp((st - 0.6 - (60 - i) * 0.03) / 2.0)))
            pts.append((xx, yy))
        n_keep = [p for p in pts if p[1] < 520]
        contrail(c, n_keep, t, 1.0, 0.9 * (1 - fl(st, 2.6, 1.0) * 0.8), 16)
        b2_side(c, bx - 69 * 4.5, y, 4.5, rot=-6 * math.sin(math.pi * k))
        bp_close(c)
        tag(c, 'CLIMB OR DROP', 600, 760, 52, fl(st, 0.5))

    def Hh(c, t, st):  # Ray watches the line vanish. Better.
        moving_paper(c, st, -60, 0, 0.3)
        contrail(c, trail_pts(1180, 280, 50, 22), t, 1.0, 0.8 * (1 - fl(st, 0.2, 2.0)), 18)
        b2_top(c, 1250, 280, 1.8, 90)
        ray(c, t, 'Better.', fl(st, 1.2), y=640)

    def I(c, t, st):   # you're through; now the longest part, getting home
        bp_open(c, 960, 520, zp(st, 0.04))
        c.drawCircle(1500, 700, 18, P(OR, 1))
        lab(c, 'HOME', 1500, 820, 50, OR, fl(st, 0.3), align='center')
        tip = us_map_arc(c, 380, 300, 1500, 700, clamp(st / 3.0), 1.0, 160, OR, 6)
        if tip:
            b2_top(c, tip[0], tip[1], 1.2, 120)
        bp_close(c)
        tag(c, 'THE LONGEST PART', 760, 820, 52, fl(st, 1.2))

    shots = [(0, A), (C.cut(1), B), (C.cut(2), Cc), (C.cut(3), D), (C.cut(4), E), (C.cut(5), F), (C.cut(7), G),
             (C.cut(8), Hh), (C.cut(9), I)]
    return lambda c, t: run_shots(c, t, shots)


# ======================================================================= C9 THE LONG HAUL
def scene_c9(C):
    def A(c, t, st):   # a mission that lasted 44 hours
        bp_open(c, 960, 520, 1.0)
        bp_close(c)
        hrs = 44 * eout(clamp((st - 0.3) / 3.2))
        stopwatch(c, 600, 500, 260, hrs, 1.0, full=48.0)
        counter(c, '%d HOURS' % int(hrs), 1340, 560, 150, OR, fl(st, 0.3), label='LONGEST B-2 MISSION (2001)', lsize=40)

    def B(c, t, st):   # two pilots, one cot, one very small toilet; slept in turns
        bp_open(c, 960, 520, zp(st, 0.03))
        rrect(c, 160, 220, 1760, 800, 40, P(HULLF, 0.7))
        rrect(c, 160, 220, 1760, 800, 40, P(LB, 1, stroke=5))
        for sx in (1300, 1560):
            seat = poly([(sx - 80, 760), (sx - 70, 420), (sx + 70, 420), (sx + 80, 760)])
            c.drawPath(seat, P(BG1, 1))
            c.drawPath(seat, P(LB, 1, stroke=4))
        cot = (420, 640, 980, 680)
        rrect(c, *cot, 10, P(BG1, 1))
        rrect(c, *cot, 10, P(LB, 1, stroke=4))
        for x in (440, 960):
            c.drawLine(x, 680, x, 760, P(LB, 1, stroke=4))
        slp = fl(st, C.L(2) - C.L(1))
        if slp > 0:
            person(c, 700, 640, 260, alpha=slp, rot=-90)
            for j in range(3):
                f = ((st * 0.5 + j / 3.0) % 1.0)
                text(c, 'Z', 820 + f * 80, 560 - f * 140, 40 + 30 * f, 'anton', WH, slp * (1 - f))
        rrect(c, 230, 560, 330, 760, 12, P(BG1, 1))
        rrect(c, 230, 560, 330, 760, 12, P(LB, 1, stroke=4))
        bp_close(c)
        callout(c, 1430, 430, 1430, 160, 'TWO PILOTS', clamp((st - 0.2) / 0.8), WH, 42)
        callout(c, 700, 650, 760, 160, 'ONE ARMY COT', clamp((st - 0.9) / 0.8), WH, 42)
        callout(c, 280, 600, 380, 860, 'ONE VERY SMALL TOILET', clamp((st - 1.6) / 0.8), OR, 42)

    def Cc(c, t, st):  # 6,000 nautical miles, farther than LA to Tokyo
        bp_open(c, 960, 540, 1.0)
        la, tk = (1560, 560), (380, 470)
        for (px, py, nm) in ((la[0], la[1], 'LOS ANGELES'), (tk[0], tk[1], 'TOKYO')):
            c.drawCircle(px, py, 16, P(WH, fl(st, 0.2)))
            lab(c, nm, px, py + 70, 44, WH, fl(st, 0.2) if nm == 'LOS ANGELES' else fl(st, C.L(4) - C.L(3)), align='center')
        u = clamp((st - (C.L(4) - C.L(3))) / 1.6)
        us_map_arc(c, la[0], la[1], tk[0], tk[1], u, 1.0, 200, OR, 6)
        bp_close(c)
        counter(c, '6,000 NM', 960, 220, 120, OR, fl(st, 0.3), label='ON A FULL TANK', lsize=40)
        lab(c, 'LA TO TOKYO: ABOUT 4,700 NM', 960, 860 - 20, 44, LB, u, align='center')

    def D(c, t, st):   # a tanker meets you in midair
        bp_open(c, 960, 520, zp(st, 0.03))
        bob = 6 * math.sin(st * 1.2)
        tanker_side(c, 820, 300 + bob, 14.0, boom=fl(st, 0.4, 0.8))
        b2_side(c, 140, 560 + bob * 0.8, 9.0)
        if st > 1.2:
            flow(c, [(820 + 6 * 14 - 18 * 14, 300 + 2.2 * 14 + 11 * 14), (720, 520)], t, OR, 120, 30, 12, 1.0, 4)
        bp_close(c)
        tag(c, 'TANKER', 1200, 180, 48, fl(st, 0.3), color=WH)
        tag(c, 'FILL UP IN MIDAIR', 960, 820, 52, fl(st, 1.2))

    def E(c, t, st):   # Ray shakes his thermos: empty. Worth it.
        bp_open(c, 960, 520, 1.0)
        thermos(c, 960, 760, 2.4, 0.0, 1.0, tilt=12 * math.sin(st * 14) * (1 - ss(1.2, 1.6, st)))
        bp_close(c)
        stamp(c, 'EMPTY', 1420, 400, st - 1.0, 110, OR)
        ray(c, t, 'Worth it.', fl(st, 1.8), y=170)

    def F(c, t, st):   # shape, edges, skin, buried engines, cool breath
        bp_open(c, 960, 500, zp(st, 0.03))
        steps = [('SHAPE', 'body'), ('EDGES', None), ('SKIN', 'skin'), ('BURIED ENGINES', 'engines'), ('COOL BREATH', 'exhaust')]
        hi = {}
        edges = 0.0
        for i, (lbl, key) in enumerate(steps):
            k = fl(st, 1.6 + i * 0.7, 0.3) * (1 - fl(st, 2.3 + i * 0.7, 0.3))
            if key:
                hi[key] = k
            else:
                edges = k
        b2_top(c, 960, 470, 7.0, 0, hi=hi, edges=edges, xray=0.4, exhaust=1.0, t=t)
        bp_close(c)
        for i, (lbl, key) in enumerate(steps):
            tag(c, lbl, 240 + i * 360, 860 - 20, 38, fl(st, 1.6 + i * 0.7), color=OR)

    def G(c, t, st):   # the next one: the B-21 Raider; built faster; first base 2027
        s9 = t - C.L(9)
        moving_paper(c, st, -120, 0, 0.1)
        clouds_scroll(c, st, 220, 0.6, 780)
        b21_top(c, 960 + 10 * math.sin(st), 530, 4.0 + 0.3 * eio(clamp(st / 4)), 90 + 2 * math.sin(st * 0.7), hi=0.3)
        tag(c, 'B-21 RAIDER', 960, 130, 64, fl(st, 0.6))
        lab(c, 'SILHOUETTE, SIMPLIFIED', 960, 195, 32, LB, fl(st, 1.0), align='center')
        if s9 > 0:
            counter(c, '+25%', 340, 640, 120, OR, fl(s9, 0.2), label='PRODUCTION CAPACITY (FEB 2026)', lsize=34)
            counter(c, '2027', 1580, 640, 120, OR, fl(s9, 2.6), label='FIRST AT ELLSWORTH AFB', lsize=34)

    shots = [(0, A), (C.cut(1), B), (C.cut(3), Cc), (C.cut(5), D), (C.cut(6), E), (C.cut(7), F), (C.cut(8), G)]
    return lambda c, t: run_shots(c, t, shots)


# ======================================================================= CLOSE
def scene_close(C):
    def A(c, t, st):
        bp_open(c, 960, 540, zp(st, 0.02))
        bp_close(c)
        text(c, 'WOULD YOU BET ON A COAT OF PAINT?', 960, 150, 64, 'anton', OR, eout(st / 0.4), shadow=0.4)
        text(c, 'WHAT SHOULD WE TAKE APART NEXT?', 960, 250, 66, 'anton', WH, eout((st - C.ld[0] * 0.5) / 0.4), shadow=0.4)
        hi_i = int(st * 3) % len(TAGS)
        for i, nm in enumerate(TAGS):
            r_, c_ = divmod(i, 3)
            x = 520 + c_ * 440
            y = 390 + r_ * 125
            k = pop(st, 0.2 + i * 0.06, 0.35)
            if k <= 0:
                continue
            c.save()
            c.translate(x, y)
            c.scale(k, k)
            on = i == hi_i
            rrect(c, -200, -48, 200, 48, 16, P(OR if on else HULLF, 1))
            rrect(c, -200, -48, 200, 48, 16, P(OR if on else LB, 1, stroke=3))
            size = 40
            while tw(nm, size, 'anton') > 360:
                size -= 2
            text(c, nm, 0, 14, size, 'anton', BG1 if on else WH)
            c.restore()
        if t > C.L(1):
            k = back((t - C.L(1)) / 0.35)
            c.save()
            c.translate(1560, 760)
            c.scale(k, k)
            rrect(c, -300, -60, 300, 50, 30, P(WH))
            c.drawPath(poly([(-180, 40), (-220, 90), (-130, 45)]), P(WH))
            text(c, 'COMMENT BELOW', 0, 14, 52, 'black', BG1)
            c.restore()

    def B(c, t, st):   # next time: the Hoover Dam
        bp_open(c, 960, 540, zp(st, 0.02))
        dam_icon(c, 1380, 560, 0.75 * eout(clamp(st / 0.6)) + 0.01, t, clamp(st / 0.5))
        bp_close(c)
        text(c, 'NEXT TIME', 560, 215, 56, 'black', OR, eout(st / 0.4))
        text(c, 'HOW THE', 560, 310, 70, 'anton', WH, eout(st / 0.4))
        text(c, 'HOOVER', 560, 470, 150, 'anton', WH, eout((st - 0.1) / 0.4), shadow=0.5)
        text(c, 'DAM', 560, 625, 150, 'anton', WH, eout((st - 0.2) / 0.4), shadow=0.5)
        text(c, 'WORKS', 560, 720, 70, 'anton', WH, eout((st - 0.3) / 0.4))
        kk = back((st - 0.8) / 0.4)
        if kk > 0:
            c.save()
            c.translate(1380, 200)
            c.scale(kk, kk)
            rrect(c, -190, -50, 190, 50, 14, P('#e0463d'))
            text(c, 'SUBSCRIBE', 0, 18, 52, 'black', WH)
            c.restore()
        fill(c, '#000000', ss(C.dur - 0.9, C.dur, t))

    shots = [(0, A), (C.cut(2), B)]
    return lambda c, t: run_shots(c, t, shots)


BUILDERS = dict(open=scene_open, c1=scene_c1, c2=scene_c2, c3=scene_c3, c4=scene_c4, c5=scene_c5, c6=scene_c6,
                c7=scene_c7, c8=scene_c8, c9=scene_c9, close=scene_close)


# ======================================================================= THUMBNAIL FRAMES
# IO_THUMB=1 python3 engine/thumb.py episodes/ep04-stealth-bomber  (thumb.py uses the centre 960x1080 of each frame)
def thumb_left(c, t):
    paper(c)
    grid(c)
    darken(c, 0.30)
    b2_top(c, 960, 470, 5.2, 0, w=7, edges=0.5)
    for j in range(3):
        pulse_arc(c, 960, 1180, 420 + j * 120, -90, 50, 0.7 - j * 0.15, OR, 9)
    vignette(c, 0.45)


def thumb_right(c, t):
    paper(c)
    grid(c)
    darken(c, 0.15)
    b2_top(c, 960, 470, 5.2, 0, w=7, xray=1.0, hi={'engines': 1.0, 'exhaust': 0.8, 'inlets': 0.8}, exhaust=1.0, t=0.4)
    vignette(c, 0.45)


if os.environ.get('IO_THUMB'):
    BUILDERS = dict(BUILDERS, c3=lambda C: thumb_left, c6=lambda C: thumb_right)
