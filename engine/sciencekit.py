"""Vibrant 2D Illustrated Science & Animal-Mystery Visual Kit for Inside Out (2026 Overhaul).

Provides rich illustrated backgrounds (never empty dark navy), stylized rigged 2D creatures and
cutaway diagrams with bold outlines + shaded fills, animated depth/pressure/scale gauges,
non-overlapping callout badges, and engineered 25%/50%/75% auto-thumbnail payoff overlays.
"""
import math
import random
import skia

import engine as E
from engine import (
    W, H, P, lin, rad, col, mix, clamp, lerp, ss, eout, eio, back,
    rrect, text, tw, wrap, fill, noise1,
    YEL, RED, CORAL, ORANGE, AMBER, GOLD, GREEN, MINT, TEAL, CYAN, SKY, BLUE, INDIGO, PURPLE, PINK, WHITE, BLACK, SLATE, INK
)


# ---------------- Rich Illustrated Backgrounds ----------------

def ocean_depth_bg(c, t, depth_m=20.0, max_depth_m=4000.0, w=W, h=H):
    """Vibrant multi-stop ocean gradient with animated caustic light rays and drifting marine snow."""
    d = clamp(depth_m / max(1.0, float(max_depth_m)))
    top_col = mix('#0EA5E9', '#0B1E3D', clamp(d * 1.4))
    mid_col = mix('#0284C7', '#07152E', clamp(d * 1.2))
    bot_col = mix('#0C4A6E', '#040B1A', clamp(d * 1.1))
    c.drawRect(skia.Rect(0, 0, w, h), P(shader=lin(0, 0, 0, h, [top_col, mid_col, bot_col], [0.0, 0.52, 1.0])))

    # Soft central bioluminescent / sunlit radial glow so frame always has rich contrast
    glow_col = mix('#38BDF8', '#14B8A6', d)
    c.drawCircle(w * 0.5, h * 0.44, max(w, h) * 0.55,
                 P(shader=rad(w * 0.5, h * 0.44, max(w, h) * 0.55, [(glow_col, 0.24), (glow_col, 0.0)])))

    # Animated sunlit caustic shafts (fade out in abyssal depths)
    ray_alpha = max(0.04, 0.22 * (1.0 - d * 0.85))
    for i in range(6):
        rx = w * (0.08 + i * 0.17) + math.sin(t * 0.7 + i * 1.3) * 35
        rw = 85 + (i % 3) * 30
        p = skia.Path()
        p.moveTo(rx - rw * 0.4, 0)
        p.lineTo(rx + rw * 0.4, 0)
        p.lineTo(rx + rw * 1.4, h * 0.85)
        p.lineTo(rx - rw * 0.9, h * 0.85)
        p.close()
        c.drawPath(p, P(shader=lin(rx, 0, rx, h * 0.85, [('#BAE6FD', ray_alpha), ('#BAE6FD', 0.0)])))

    # Surface wave ribbon if near surface
    if d < 0.25:
        wave = skia.Path()
        y_surf = h * 0.09
        wave.moveTo(0, 0)
        wave.lineTo(w, 0)
        wave.lineTo(w, y_surf)
        for x in range(int(w), -40, -40):
            wy = y_surf + math.sin(x * 0.012 + t * 2.4) * 14 + math.cos(x * 0.025 - t * 1.5) * 6
            wave.lineTo(x, wy)
        wave.close()
        c.drawPath(wave, P('#7DD3FC', 0.26 * (1.0 - d * 4)))

    # Drifting bubbles / bioluminescent plankton
    rnd = random.Random(42)
    for i in range(34):
        bx = (rnd.random() * w + math.sin(t * 0.6 + i) * 28) % w
        by = (rnd.random() * h - t * (18 + rnd.random() * 28)) % h
        br = rnd.uniform(2.5, 8.5)
        pcol = '#67E8F9' if (d > 0.45 and i % 3 == 0) else '#E0F2FE'
        c.drawCircle(bx, by, br, P(pcol, 0.22 + 0.15 * math.sin(t * 2 + i)))


def lab_cutaway_bg(c, t, theme='teal', w=W, h=H):
    """Vibrant illustrated science-poster canvas (teal, coral, indigo, emerald) with soft glow and subtle grid."""
    palettes = {
        'teal':   ('#0F2A3A', '#134E5E', '#0A1E2B', '#22D3EE'),
        'coral':  ('#2D1624', '#4A1D32', '#170B14', '#FF6B57'),
        'indigo': ('#141B3A', '#1E2A5E', '#0B1024', '#38BDF8'),
        'emerald':('#0D2B24', '#134E4A', '#071A16', '#34D399'),
    }
    c0, c1, c2, glow = palettes.get(theme, palettes['teal'])
    c.drawRect(skia.Rect(0, 0, w, h), P(shader=lin(0, 0, w, h, [c0, c1, c2], [0.0, 0.5, 1.0])))
    gx = w * 0.5 + math.sin(t * 0.4) * 40
    gy = h * 0.45 + math.cos(t * 0.35) * 25
    c.drawCircle(gx, gy, max(w, h) * 0.52, P(shader=rad(gx, gy, max(w, h) * 0.52, [(glow, 0.22), (glow, 0.0)])))
    # Crisp subtle technical grid
    step = 64
    gp = P('#E2F1FF', 0.055, stroke=1.2)
    for x in range(0, int(w) + 1, step):
        c.drawLine(x, 0, x, h, gp)
    for y in range(0, int(h) + 1, step):
        c.drawLine(0, y, w, y, gp)


def sky_atmo_bg(c, t, alt_km=10.0, w=W, h=H):
    """Crisp illustrated sky / stratosphere background with drifting layered clouds."""
    d = clamp(alt_km / 35.0)
    top_c = mix('#0284C7', '#0F172A', d)
    bot_c = mix('#7DD3FC', '#1E3A8A', d)
    c.drawRect(skia.Rect(0, 0, w, h), P(shader=lin(0, 0, 0, h, [top_c, bot_c])))
    # Layered illustrated clouds
    for i in range(6):
        cx = ((i * 380 + t * (22 + i * 5)) % (w + 320)) - 160
        cy = h * (0.22 + (i % 3) * 0.22)
        sc = 0.8 + (i % 3) * 0.35
        E.cloud(c, cx, cy, sc, a=0.22 * (1.0 - d * 0.6), color='#F0F9FF')


def earth_strata_bg(c, t, w=W, h=H):
    """Rich illustrated geological cross-section layers (sky, crust, mantle, magma glow)."""
    bands = [
        (0.00, 0.14, '#38BDF8', '#7DD3FC'),
        (0.14, 0.32, '#854D0E', '#713F12'),
        (0.32, 0.62, '#57534E', '#44403C'),
        (0.62, 0.84, '#9A3412', '#7C2D12'),
        (0.84, 1.00, '#EA580C', '#FACC15'),
    ]
    for y0, y1, ca, cb in bands:
        c.drawRect(skia.Rect(0, h * y0, w, h * y1), P(shader=lin(0, h * y0, 0, h * y1, [ca, cb])))
    # Subtle animated magma glow at bottom
    pulse_a = 0.22 + 0.08 * math.sin(t * 2.5)
    c.drawCircle(w * 0.5, h * 0.96, w * 0.45, P(shader=rad(w * 0.5, h * 0.96, w * 0.45, [('#FDE047', pulse_a), ('#EA580C', 0.0)])))


# ---------------- Stylized 2D Rigged Creatures & Cutaways ----------------

def draw_orca(c, x, y, s=1.0, t=0.0, flip=False, xray=0.0, beat=0.0):
    """Stylized 2D illustrated Orca with animated tail fluke, pectoral fin, glossy highlight, and optional X-ray cutaway."""
    c.save()
    c.translate(x, y + math.sin(t * 2.2) * 12 * s)
    if flip:
        c.scale(-1, 1)
    bs = s * (1.0 + beat * 0.035)
    c.scale(bs, bs)
    tail_wag = math.sin(t * 3.6) * 26

    # Tail fluke (behind body)
    fluke = skia.Path()
    fluke.moveTo(-250, 5 + tail_wag * 0.35)
    fluke.cubicTo(-310, -40 + tail_wag, -365, -75 + tail_wag, -395, -55 + tail_wag)
    fluke.cubicTo(-360, -10 + tail_wag * 0.7, -340, 15 + tail_wag * 0.7, -385, 65 + tail_wag)
    fluke.cubicTo(-335, 72 + tail_wag * 0.8, -295, 40 + tail_wag * 0.5, -245, 22 + tail_wag * 0.3)
    fluke.close()
    c.drawPath(fluke, P('#0F172A'))
    c.drawPath(fluke, P('#38BDF8', 0.55, stroke=4))

    # Tall iconic dorsal fin
    dorsal = skia.Path()
    dorsal.moveTo(-45, -78)
    dorsal.cubicTo(-30, -195, -8, -230, 18, -222)
    dorsal.cubicTo(10, -155, 22, -105, 58, -74)
    dorsal.close()
    c.drawPath(dorsal, P('#0F172A'))
    c.drawPath(dorsal, P('#38BDF8', 0.45, stroke=4))

    # Main torpedo body
    body = skia.Path()
    body.moveTo(270, 8)
    body.cubicTo(260, -68, 120, -108, -35, -84)
    body.cubicTo(-150, -68, -215, -25, -260, 8 + tail_wag * 0.35)
    body.cubicTo(-215, 38 + tail_wag * 0.3, -125, 86, 20, 88)
    body.cubicTo(155, 90, 265, 56, 270, 8)
    body.close()
    c.drawPath(body, P(shader=lin(0, -100, 0, 90, ['#1E293B', '#0B1120'])))

    # Iconic bright white belly & flank sweep
    belly = skia.Path()
    belly.moveTo(246, 36)
    belly.cubicTo(175, 82, 40, 88, -65, 68)
    belly.cubicTo(-35, 38, -8, 16, -42, 22)
    belly.cubicTo(-105, 34, -150, 56, -180, 44)
    belly.cubicTo(-110, 74, 20, 88, 145, 76)
    belly.cubicTo(205, 68, 240, 50, 246, 36)
    belly.close()
    c.drawPath(belly, P('#F8FAFC'))

    # Iconic white eye patch
    c.save()
    c.translate(152, -16)
    c.rotate(-12)
    c.drawOval(skia.Rect(-38, -17, 38, 17), P('#FFFFFF'))
    c.restore()

    # Subtle grey saddle patch behind dorsal
    saddle = skia.Path()
    saddle.moveTo(-45, -76)
    saddle.cubicTo(-80, -56, -105, -26, -75, -18)
    saddle.cubicTo(-45, -18, -22, -48, -10, -78)
    saddle.close()
    c.drawPath(saddle, P('#94A3B8', 0.45))

    # Expressive eye + friendly smile line
    c.drawCircle(186, 4, 8, P('#020617'))
    c.drawCircle(189, 1, 3, P('#FFFFFF'))
    smile = skia.Path()
    smile.moveTo(264, 22)
    smile.quadTo(222, 34, 182, 26)
    c.drawPath(smile, P('#94A3B8', 0.85, stroke=3.5))

    # Animated pectoral fin
    fin_ang = math.sin(t * 2.8) * 10
    c.save()
    c.translate(65, 56)
    c.rotate(fin_ang)
    fin = skia.Path()
    fin.moveTo(0, 0)
    fin.cubicTo(30, 55, -22, 95, -58, 72)
    fin.cubicTo(-72, 52, -35, 16, -24, -4)
    fin.close()
    c.drawPath(fin, P('#0F172A'))
    c.drawPath(fin, P('#38BDF8', 0.45, stroke=3.5))
    c.restore()

    # Bold outer rim highlight
    c.drawPath(body, P('#E0F2FE', 0.85, stroke=4.5))

    # Optional X-ray cutaway (echolocation melon, large social brain, lungs)
    if xray > 0.02:
        xa = clamp(xray)
        # Cutaway window glow
        c.drawOval(skia.Rect(-95, -56, 175, 52), P('#0C4A6E', 0.82 * xa))
        c.drawOval(skia.Rect(-95, -56, 175, 52), P('#22D3EE', 0.95 * xa, stroke=4))
        # Glowing echolocation melon + waves
        c.drawCircle(215, -18, 22, P('#FFD21F', 0.85 * xa))
        for k in range(3):
            rr = 36 + ((t * 90 + k * 34) % 100)
            wa = (1.0 - rr / 136.0) * xa
            arc = skia.Rect(215 - rr, -18 - rr, 215 + rr, -18 + rr)
            c.drawArc(arc, -42, 84, False, P('#FFD21F', wa, stroke=4))
        # Large folded brain (limbic/social cortex)
        c.drawOval(skia.Rect(98, -36, 162, 16), P('#F472B6', 0.9 * xa))
        c.drawOval(skia.Rect(98, -36, 162, 16), P('#FFFFFF', 0.8 * xa, stroke=2.5))
        # Expanding pink lungs
        lp = 1.0 + 0.1 * math.sin(t * 4.0)
        c.drawOval(skia.Rect(-65 * lp, -30 * lp, 55 * lp, 34 * lp), P('#FF6B57', 0.88 * xa))
        c.drawOval(skia.Rect(-65 * lp, -30 * lp, 55 * lp, 34 * lp), P('#FFE4E6', 0.85 * xa, stroke=3))
        # Spine ribs
        for rx in range(-70, 85, 22):
            c.drawLine(rx, -42, rx - 8, 28, P('#BAE6FD', 0.55 * xa, stroke=3))
    c.restore()


def draw_whale_cutaway(c, x, y, s=1.0, t=0.0, xray=0.85, show_gills=False, beat=0.0):
    """Stylized 2D Whale cutaway highlighting massive lungs vs hypothetical gills + oxygen flow."""
    c.save()
    c.translate(x, y + math.sin(t * 1.8) * 10 * s)
    bs = s * (1.0 + beat * 0.03)
    c.scale(bs, bs)
    body = skia.Path()
    body.moveTo(290, -10)
    body.cubicTo(270, -105, 80, -125, -80, -82)
    body.cubicTo(-190, -55, -260, -10, -310, 12)
    body.cubicTo(-250, 48, -140, 108, 45, 104)
    body.cubicTo(195, 100, 290, 58, 290, -10)
    body.close()
    c.drawPath(body, P(shader=lin(0, -110, 0, 105, ['#2563EB', '#1E3A8A', '#172554'])))
    c.drawPath(body, P('#93C5FD', 0.9, stroke=4.5))
    # Tail
    wag = math.sin(t * 2.5) * 18
    c.drawOval(skia.Rect(-395, -52 + wag, -295, 48 + wag), P('#1D4ED8'))
    # Eye
    c.drawCircle(215, 22, 9, P('#020617'))
    c.drawCircle(218, 19, 3.5, P('#FFFFFF'))
    # Blowhole mist
    for k in range(5):
        mt = (t * 1.4 + k * 0.2) % 1.0
        c.drawCircle(165 + math.sin(k * 2.1) * 28 * mt, -95 - mt * 85, 8 + mt * 18, P('#E0F2FE', (1 - mt) * 0.65))
    if xray > 0.05:
        xa = clamp(xray)
        rrect(c, -135, -62, 165, 68, 44, P('#0B1930', 0.85 * xa))
        rrect(c, -135, -62, 165, 68, 44, P('#22D3EE', 0.95 * xa, stroke=4))
        if not show_gills:
            # Giant pulsing mammalian lungs + heart
            lp = 1.0 + 0.12 * math.sin(t * 3.5)
            c.drawOval(skia.Rect(-95 * lp, -42 * lp, 68 * lp, 46 * lp), P('#FF6B57', 0.9 * xa))
            c.drawOval(skia.Rect(-95 * lp, -42 * lp, 68 * lp, 46 * lp), P('#FFF1F2', 0.9 * xa, stroke=3.5))
            # Oxygen particles flowing from blowhole to lungs
            for k in range(6):
                p_ = (t * 0.9 + k / 6.0) % 1.0
                px = lerp(162, 10, p_)
                py = lerp(-76, 4, p_)
                c.drawCircle(px, py, 7, P('#38BDF8', xa))
        else:
            # Hypothetical gills crossed out in red
            for gx in range(-60, 90, 26):
                c.drawArc(skia.Rect(gx, -42, gx + 22, 48), -75, 150, False, P('#F472B6', 0.9 * xa, stroke=6))
            c.drawLine(-85, -48, 115, 52, P(RED, 0.95 * xa, stroke=10))
            c.drawLine(115, -48, -85, 52, P(RED, 0.95 * xa, stroke=10))
    c.restore()


def draw_octopus(c, x, y, s=1.0, t=0.0, punch=0.0, xray=0.0, beat=0.0):
    """Vibrant coral 2D Octopus with 8 undulating arms, expressive eyes, and optional 9-brain X-ray."""
    c.save()
    c.translate(x, y + math.sin(t * 2.4) * 10 * s)
    bs = s * (1.0 + beat * 0.04)
    c.scale(bs, bs)
    # 8 animated tentacles
    for i in range(8):
        ang = -0.85 + i * 0.24
        p = skia.Path()
        p.moveTo(math.sin(ang) * 45, 38)
        reach = 195 + (115 * punch if i == 6 else 0)
        wx = math.sin(t * 3.4 + i * 0.9) * 28
        ex = math.sin(ang) * reach + (120 * punch if i == 6 else wx)
        ey = 155 + math.cos(t * 2.6 + i) * 24 - (95 * punch if i == 6 else 0)
        p.cubicTo(math.sin(ang) * 90 + wx * 0.5, 95, ex * 0.7, ey * 0.85, ex, ey)
        c.drawPath(p, P('#EA580C', stroke=22))
        c.drawPath(p, P('#FF6B57', stroke=15))
        if xray > 0.05:
            c.drawCircle(ex * 0.55, ey * 0.65, 10, P('#22D3EE', clamp(xray)))
            c.drawCircle(ex * 0.55, ey * 0.65, 15, P('#22D3EE', clamp(xray) * 0.35))
    # Mantle head
    c.drawOval(skia.Rect(-92, -135, 92, 55), P(shader=rad(-20, -65, 140, ['#FB923C', '#EA580C', '#C2410C'])))
    c.drawOval(skia.Rect(-92, -135, 92, 55), P('#FFEDD5', 0.85, stroke=4.5))
    # Expressive eyes
    for ex in (-34, 34):
        c.drawCircle(ex, 6, 22, P('#FFFFFF'))
        c.drawCircle(ex, 6, 22, P('#0F172A', stroke=3.5))
        c.drawRoundRect(skia.Rect(ex - 11, 2, ex + 11, 10), 4, 4, P('#0F172A'))
    if xray > 0.05:
        c.drawCircle(0, -52, 34, P('#22D3EE', 0.88 * clamp(xray)))
        c.drawCircle(0, -52, 46, P('#22D3EE', 0.3 * clamp(xray)))
    c.restore()


def draw_submarine_cutaway(c, x, y, s=1.0, t=0.0, pressure_norm=0.0, xray=0.85, beat=0.0):
    """Vibrant yellow/amber deep-sea submersible with pressure-sphere cutaway and inward pressure arrows."""
    c.save()
    c.translate(x, y + math.sin(t * 2.0) * 8 * s)
    bs = s * (1.0 + beat * 0.03)
    c.scale(bs, bs)
    # Outer fairing
    rrect(c, -210, -78, 195, 78, 72, P(shader=lin(0, -78, 0, 78, ['#FACC15', '#EA580C'])))
    rrect(c, -210, -78, 195, 78, 72, P('#FEF08A', 0.9, stroke=4.5))
    # Conning fin
    rrect(c, -65, -138, 45, -62, 18, P('#F59E0B'))
    rrect(c, -65, -138, 45, -62, 18, P('#FEF08A', 0.8, stroke=3.5))
    # Spinning rear propeller
    py_ = 46 * math.sin(t * 24)
    c.drawLine(-228, -py_, -228, py_, P('#E2E8F0', stroke=9))
    # Front headlight beam
    beam = skia.Path()
    beam.moveTo(190, 0)
    beam.lineTo(440, -110)
    beam.lineTo(440, 110)
    beam.close()
    c.drawPath(beam, P(shader=lin(190, 0, 440, 0, [('#FEF08A', 0.42), ('#FEF08A', 0.0)])))
    # Titanium cutaway sphere
    if xray > 0.05:
        xa = clamp(xray)
        c.drawCircle(65, 0, 62, P('#0F172A', 0.9 * xa))
        c.drawCircle(65, 0, 62, P('#22D3EE', xa, stroke=7))
        c.drawCircle(65, 0, 46, P('#38BDF8', 0.25 * xa))
        # Batteries / ballast tanks
        rrect(c, -155, -42, -25, 42, 14, P('#1E293B', 0.9 * xa))
        rrect(c, -155, -42, -25, 42, 14, P('#34D399', xa, stroke=3.5))
    # Inward crushing pressure arrows
    if pressure_norm > 0.05:
        pa = clamp(pressure_norm)
        acol = mix('#22D3EE', '#FF4D5A', pa)
        for ang_deg in range(0, 360, 45):
            ang = math.radians(ang_deg)
            pulse_r = 12 * math.sin(t * 6.0)
            r0 = 265 + pulse_r
            r1 = 200 + pulse_r
            c.drawLine(math.cos(ang) * r0, math.sin(ang) * r0 * 0.6,
                       math.cos(ang) * r1, math.sin(ang) * r1 * 0.6, P(acol, 0.9 * pa, stroke=6))
    c.restore()


def draw_plane_globe(c, x, y, s=1.0, t=0.0, beat=0.0):
    """Illustrated Pacific Ocean globe with glowing red no-fly zone and curved flight routes."""
    c.save()
    c.translate(x, y)
    bs = s * (1.0 + beat * 0.025)
    c.scale(bs, bs)
    R = 230
    c.drawCircle(0, 0, R + 18, P('#38BDF8', 0.18, blur=16))
    c.drawCircle(0, 0, R, P(shader=rad(-70, -70, R * 1.6, ['#38BDF8', '#0284C7', '#0C4A6E'])))
    c.drawCircle(0, 0, R, P('#BAE6FD', 0.85, stroke=4.5))
    # Stylized landmasses on edges (Asia/Australia left, Americas right)
    c.save()
    clip_p = skia.Path()
    clip_p.addCircle(0, 0, R - 2)
    c.clipPath(clip_p, doAntiAlias=True)
    for lx, ly, rx, ry in [(-200, -90, 95, 75), (-185, 115, 75, 55), (210, -85, 95, 90), (215, 110, 70, 95)]:
        c.drawOval(skia.Rect(lx - rx, ly - ry, lx + rx, ly + ry), P('#22C55E', 0.85))
        c.drawOval(skia.Rect(lx - rx, ly - ry, lx + rx, ly + ry), P('#BBF7D0', 0.5, stroke=3))
    # Glowing red danger zone (Point Nemo / Pacific dead zone)
    rp = 66 + math.sin(t * 4.0) * 6
    c.drawCircle(-10, 48, rp + 18, P(RED, 0.25))
    c.drawCircle(-10, 48, rp, P(RED, 0.55))
    c.drawCircle(-10, 48, rp, P('#FCA5A5', 0.95, stroke=4))
    # Curved route avoiding the red zone
    route = skia.Path()
    route.moveTo(-165, 95)
    route.quadTo(-20, -150, 175, 65)
    c.drawPath(route, P('#FFD21F', 0.95, stroke=6))
    # Moving airplane dot along curve
    u = (t * 0.28) % 1.0
    px = (1 - u) ** 2 * (-165) + 2 * (1 - u) * u * (-20) + u ** 2 * 175
    py = (1 - u) ** 2 * 95 + 2 * (1 - u) * u * (-150) + u ** 2 * 65
    c.drawCircle(px, py, 12, P('#FFFFFF'))
    c.drawCircle(px, py, 18, P('#FFD21F', 0.45))
    c.restore()
    c.restore()


# ---------------- Animated Science Gauges & Non-Overlapping Callouts ----------------

def depth_meter(c, x, y, h, depth_m, max_m=4000.0, label='DEPTH', color=CYAN):
    """Animated vertical depth / altitude gauge with glowing fill and live numeric readout."""
    frac = clamp(depth_m / max(1.0, float(max_m)))
    w = 34
    rrect(c, x - 12, y - 58, x + w + 150, y + h + 46, 18, P('#050A14', 0.72))
    rrect(c, x - 12, y - 58, x + w + 150, y + h + 46, 18, P(color, 0.55, stroke=2.5))
    text(c, label.upper(), x + w + 14, y - 22, 22, 'black', color, align='left')
    # Track
    rrect(c, x, y, x + w, y + h, 14, P('#1E293B', 0.95))
    fh = max(16, h * frac)
    rrect(c, x + 4, y + 4, x + w - 4, y + fh, 10, P(shader=lin(0, y, 0, y + h, [CYAN, AMBER, RED])))
    # Live readout
    val_str = '%s m' % ('{:,}'.format(int(round(depth_m))))
    text(c, val_str, x + w + 14, y + clamp(fh, 36, h - 10), 34, 'anton', '#FFFFFF', align='left', stroke=4, stroke_col='#05070D')


def pressure_gauge(c, x, y, r, atm, max_atm=1100.0, label='PRESSURE'):
    """Animated circular dial gauge with color-shifting arc and needle."""
    frac = clamp(atm / max(1.0, float(max_atm)))
    acol = mix(CYAN, RED, frac)
    c.drawCircle(x, y, r + 14, P('#050A14', 0.78))
    c.drawCircle(x, y, r + 14, P(acol, 0.75, stroke=3.5))
    rect = skia.Rect(x - r, y - r, x + r, y + r)
    c.drawArc(rect, 135, 270, False, P('#1E293B', stroke=14))
    c.drawArc(rect, 135, 270 * frac, False, P(acol, stroke=14))
    ang = math.radians(135 + 270 * frac)
    c.drawLine(x, y, x + math.cos(ang) * (r - 18), y + math.sin(ang) * (r - 18), P('#FFFFFF', stroke=5))
    c.drawCircle(x, y, 9, P(GOLD))
    text(c, '%d ATM' % int(round(atm)), x, y + r * 0.52, 34, 'anton', '#FFFFFF')
    text(c, label.upper(), x, y + r * 0.86, 20, 'black', acol)


def scale_bar(c, x, y, w, val_frac, title, value_text, color=GOLD):
    """Animated comparison bar with crisp non-overlapping label."""
    frac = clamp(val_frac)
    rrect(c, x, y, x + w, y + 66, 16, P('#050A14', 0.76))
    rrect(c, x, y, x + w, y + 66, 16, P(color, 0.65, stroke=2.5))
    text(c, title.upper(), x + 18, y + 26, 20, 'black', '#CBD5E1', align='left')
    text(c, value_text, x + w - 18, y + 28, 24, 'anton', color, align='right')
    rrect(c, x + 18, y + 38, x + w - 18, y + 54, 8, P('#1E293B'))
    bw = max(14, (w - 36) * frac)
    rrect(c, x + 18, y + 38, x + 18 + bw, y + 54, 8, P(color))


def callout(c, ax, ay, lx, ly, title, value='', color=GOLD, t_rel=1.0, w_canvas=W, h_canvas=H):
    """Crisp elbow callout badge auto-clamped inside safe screen margins so text never clips or overlaps."""
    if t_rel <= 0:
        return
    a = clamp(t_rel / 0.25)
    sc = lerp(0.88, 1.0, eout(clamp(t_rel / 0.3)))
    t_w = max(tw(title.upper(), 24, 'black'), tw(str(value), 36, 'anton') if value else 0) + 44
    bw = max(160, min(420, t_w))
    bh = 86 if value else 52
    # Clamp badge box inside safe screen margins
    bx = clamp(lx - bw / 2, 48, w_canvas - bw - 48)
    by = clamp(ly - bh / 2, 130, h_canvas - bh - 160)
    # Leader line
    c.drawLine(ax, ay, bx + bw / 2, by + bh / 2, P(color, 0.9 * a, stroke=3.5))
    c.drawCircle(ax, ay, 8, P(color, a))
    c.drawCircle(ax, ay, 15, P(color, 0.35 * a))
    c.save()
    c.translate(bx + bw / 2, by + bh / 2)
    c.scale(sc, sc)
    rrect(c, -bw / 2, -bh / 2, bw / 2, bh / 2, 14, P('#060D1A', 0.9 * a))
    rrect(c, -bw / 2, -bh / 2, bw / 2, bh / 2, 14, P(color, a, stroke=3))
    if value:
        text(c, title.upper(), 0, -bh / 2 + 28, 22, 'black', color, a)
        text(c, str(value), 0, bh / 2 - 16, 36, 'anton', '#FFFFFF', a)
    else:
        text(c, title.upper(), 0, 10, 26, 'black', '#FFFFFF', a)
    c.restore()


# ---------------- Engineered 25%/50%/75% Auto-Thumbnail Payoff Boost ----------------

def _whole_words(text_val, max_words=4, max_chars=28):
    """Return whole uppercase words without ever clipping a word mid-text."""
    words = [w for w in str(text_val or '').upper().strip().split() if w]
    out = []
    for w in words[:max_words]:
        cand = ' '.join(out + [w])
        if out and len(cand) > max_chars:
            break
        out.append(w)
    return ' '.join(out)


def payoff_hero_overlay(c, headline, badge='SCIENCE REVEAL', accent=GOLD, strength=1.0):
    """High-contrast, clickable visual payoff framing applied around the 25%, 50%, and 75% timeline marks
    so YouTube's auto-thumbnail picker grabs an irresistible, full-frame, high-CTR thumbnail even while unverified.

    Max 3 visual elements (center hero subject >=40% height + top-left badge + bottom-left headline),
    strictly clear of the bottom-right YouTube timestamp corner (x: 1620..1920, y: 940..1080),
    and never clips words mid-text."""
    if strength <= 0.01:
        return
    a = clamp(strength)
    # Subtle top/bottom readability bands only (never darkens the center hero subject!)
    c.drawRect(skia.Rect(0, 0, W, 155), P(shader=lin(0, 0, 0, 155, [('#040914', 0.62 * a), ('#040914', 0.0)])))
    c.drawRect(skia.Rect(0, H - 230, W, H), P(shader=lin(0, H - 230, 0, H, [('#040914', 0.0), ('#040914', 0.80 * a)])))

    # Element 2: compact top-left pill badge (whole words only)
    btxt = _whole_words(badge or 'REVEAL', max_words=3, max_chars=22) or 'REVEAL'
    bw = tw(btxt, 38, 'anton') + 48
    rrect(c, 58, 42, 58 + bw, 112, 16, P(accent, 0.96 * a))
    text(c, btxt, 58 + bw / 2, 92, 38, 'anton', '#05070D', a)

    # Element 3: bold 2-4 word uppercase headline anchored bottom-left, clear of bottom-right timestamp corner
    hl = _whole_words(headline, max_words=4, max_chars=32)
    if hl:
        max_w = W - 430  # keeps right edge <= 1560 (well clear of 1620..1920 timestamp badge)
        sz = 138
        while tw(hl, sz, 'anton') > max_w and sz > 64:
            sz -= 6
        text(c, hl, 68, H - 64, sz, 'anton', '#FFFFFF', a, align='left', stroke=16, stroke_col='#040812', shadow=0.55)
