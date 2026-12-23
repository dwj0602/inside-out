# FILE: scenes.py
import math
import skia
from engine import *
from scenekit import *


def scene_intro(C):
    def draw(c, t):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=10.0 + t * 80.0)
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.0 + 0.08 * math.sin(t * 3.0))
        draw_octopus(c, W * 0.5 + math.sin(t * 4.0) * 25, H * 0.5 + math.cos(t * 3.5) * 15, s=1.4, t=t, punch=math.sin(t * 6.0), xray=0.4, beat=bp)
        c.restore()
        depth_meter(c, 1680, 180, 620, 10.0 + t * 80.0, max_m=1000.0, label='DEPTH')
        if t >= C.L(0):
            callout(c, W * 0.5, H * 0.35, W * 0.72, 220, 'STRIKE SPEED', '23 M/S', color=ORANGE, t_rel=t - C.L(0))
    return draw


def scene_c1(C):
    def shot_surf(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=15.0 + st * 10.0)
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.0 + 0.05 * math.sin(st))
        draw_octopus(c, W * 0.5 + math.sin(st * 2.0) * 30, H * 0.5, s=1.3, t=t, punch=0.2 * math.sin(st * 5.0), xray=0.2, beat=bp)
        c.restore()
        scale_bar(c, 1180, 180, 560, clamp(st / 5.0), 'ACCELERATION', '100,000 M/S^2', color=ORANGE)

    def shot_lab(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='coral')
        draw_submarine_cutaway(c, W * 0.48, H * 0.52, s=1.35, t=t, pressure_norm=clamp(st / 4.0), xray=0.9, beat=bp)
        pressure_gauge(c, 1620, 420, 140, 50.0 + st * 150.0, max_atm=1100.0, label='IMPACT')

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=50.0)
        draw_octopus(c, W * 0.5, H * 0.5, s=1.5, t=t, punch=1.0, xray=0.95, beat=bp)
        callout(c, W * 0.5, H * 0.35, W * 0.75, 260, 'SPRING MECHANISM', 'SADDLE JOINT', color=GOLD, t_rel=st)

    shots = [
        (0.0, shot_surf),
        (C.cut(5), shot_lab),
        (C.cut(10), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c2(C):
    def shot_one(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=100.0 + st * 20.0)
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.0 + 0.04 * math.cos(st * 1.5))
        draw_octopus(c, W * 0.5, H * 0.52 + math.sin(st * 3.0) * 20, s=1.35, t=t, punch=math.sin(st * 4.0), xray=0.5, beat=bp)
        c.restore()
        depth_meter(c, 1680, 180, 620, 100.0 + st * 20.0, max_m=1000.0, label='DEPTH')

    def shot_two(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='teal')
        draw_submarine_cutaway(c, W * 0.5, H * 0.5, s=1.4, t=t, pressure_norm=0.9, xray=0.8, beat=bp)
        scale_bar(c, 1180, 180, 560, clamp(st / 4.0), 'VAPOR PRESSURE', '0 ATM', color=CYAN)

    def shot_three(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=120.0)
        draw_octopus(c, W * 0.5, H * 0.5, s=1.45, t=t, punch=1.0, xray=0.9, beat=bp)
        callout(c, W * 0.5, H * 0.35, W * 0.75, 260, 'CAVITATION', 'BUBBLE COLLAPSE', color=ORANGE, t_rel=st)

    shots = [
        (0.0, shot_one),
        (C.cut(5), shot_two),
        (C.cut(10), shot_three),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c3(C):
    def shot_one(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='indigo')
        draw_submarine_cutaway(c, W * 0.5, H * 0.5, s=1.3, t=t, pressure_norm=clamp(st / 3.0), xray=0.7, beat=bp)
        pressure_gauge(c, 1620, 420, 140, 2000.0 + st * 500.0, max_atm=5000.0, label='TEMP C')

    def shot_two(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=200.0 + st * 10.0)
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.0 + 0.05 * math.sin(st * 2.0))
        draw_octopus(c, W * 0.5, H * 0.5, s=1.4, t=t, punch=math.sin(st * 4.0), xray=0.6, beat=bp)
        c.restore()
        scale_bar(c, 1180, 180, 560, clamp(st / 4.0), 'HEAT BURST', '4,700 C', color=GOLD)

    def shot_three(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='coral')
        draw_octopus(c, W * 0.5, H * 0.5, s=1.45, t=t, punch=1.0, xray=0.9, beat=bp)
        callout(c, W * 0.5, H * 0.35, W * 0.75, 260, 'SONOLUMINESCENCE', 'SOLAR HEAT', color=RED, t_rel=st)

    shots = [
        (0.0, shot_one),
        (C.cut(5), shot_two),
        (C.cut(10), shot_three),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c4(C):
    def shot_one(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=30.0 + st * 15.0)
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.0 + 0.06 * math.cos(st))
        draw_octopus(c, W * 0.5, H * 0.5, s=1.35, t=t, punch=0.3 * math.sin(st * 3.0), xray=0.7, beat=bp)
        c.restore()
        scale_bar(c, 1180, 180, 560, clamp(st / 5.0), 'COLOR RECEPTORS', '16 TYPES', color=MINT)

    def shot_two(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='teal')
        draw_submarine_cutaway(c, W * 0.5, H * 0.5, s=1.3, t=t, pressure_norm=0.5, xray=0.8, beat=bp)
        callout(c, W * 0.5, H * 0.35, W * 0.75, 260, 'POLARIZED LIGHT', 'CIRCULAR VISION', color=SKY, t_rel=st)

    def shot_three(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=40.0)
        draw_octopus(c, W * 0.5, H * 0.5, s=1.5, t=t, punch=1.0, xray=0.95, beat=bp)
        depth_meter(c, 1680, 180, 620, 40.0, max_m=1000.0, label='DEPTH')

    shots = [
        (0.0, shot_one),
        (C.cut(5), shot_two),
        (C.cut(10), shot_three),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c5(C):
    def shot_one(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=80.0 + st * 25.0)
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.0 + 0.05 * math.sin(st * 2.0))
        draw_octopus(c, W * 0.5, H * 0.5, s=1.35, t=t, punch=math.sin(st * 3.0), xray=0.4, beat=bp)
        c.restore()
        scale_bar(c, 1180, 180, 560, clamp(st / 4.0), 'MOLTING CYCLES', '20 TIMES', color=AMBER)

    def shot_two(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='indigo')
        draw_submarine_cutaway(c, W * 0.5, H * 0.5, s=1.4, t=t, pressure_norm=0.8, xray=0.9, beat=bp)
        pressure_gauge(c, 1620, 420, 140, 450.0 + st * 50.0, max_atm=1100.0, label='VULNERABLE')

    def shot_three(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=90.0)
        draw_octopus(c, W * 0.5, H * 0.5, s=1.45, t=t, punch=1.0, xray=0.9, beat=bp)
        callout(c, W * 0.5, H * 0.35, W * 0.75, 260, 'EXOSKELETON', 'MINERAL SHIELD', color=GOLD, t_rel=st)

    shots = [
        (0.0, shot_one),
        (C.cut(5), shot_two),
        (C.cut(10), shot_three),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c6(C):
    def shot_one(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=60.0 + st * 20.0)
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.0 + 0.05 * math.cos(st * 1.5))
        draw_octopus(c, W * 0.5, H * 0.5, s=1.35, t=t, punch=math.sin(st * 5.0), xray=0.5, beat=bp)
        c.restore()
        scale_bar(c, 1180, 180, 560, clamp(st / 4.0), 'TERRITORY', 'RITUAL COMBAT', color=PINK)

    def shot_two(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='teal')
        draw_submarine_cutaway(c, W * 0.5, H * 0.5, s=1.3, t=t, pressure_norm=0.6, xray=0.85, beat=bp)
        callout(c, W * 0.5, H * 0.35, W * 0.75, 260, 'DEFENSE', 'TELSAN SHIELD', color=TEAL, t_rel=st)

    def shot_three(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=70.0)
        draw_octopus(c, W * 0.5, H * 0.5, s=1.5, t=t, punch=1.0, xray=0.95, beat=bp)
        depth_meter(c, 1680, 180, 620, 70.0, max_m=1000.0, label='DEPTH')

    shots = [
        (0.0, shot_one),
        (C.cut(5), shot_two),
        (C.cut(10), shot_three),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c7(C):
    def shot_one(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='indigo')
        draw_submarine_cutaway(c, W * 0.5, H * 0.5, s=1.35, t=t, pressure_norm=clamp(st / 4.0), xray=0.9, beat=bp)
        pressure_gauge(c, 1620, 420, 140, 800.0 + st * 100.0, max_atm=1100.0, label='NEURONS')

    def shot_two(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=150.0 + st * 30.0)
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.0 + 0.07 * math.sin(st * 2.0))
        draw_octopus(c, W * 0.5, H * 0.5, s=1.4, t=t, punch=math.sin(st * 4.0), xray=0.8, beat=bp)
        c.restore()
        scale_bar(c, 1180, 180, 560, clamp(st / 4.0), 'EYE TRACKING', 'INDEPENDENT', color=PURPLE)

    def shot_three(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='coral')
        draw_octopus(c, W * 0.5, H * 0.5, s=1.45, t=t, punch=1.0, xray=0.95, beat=bp)
        callout(c, W * 0.5, H * 0.35, W * 0.75, 260, 'OPTIC LOBES', 'COMPLEX MAPPING', color=GOLD, t_rel=st)

    shots = [
        (0.0, shot_one),
        (C.cut(5), shot_two),
        (C.cut(10), shot_three),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c8(C):
    def shot_one(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=40.0 + st * 20.0)
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.0 + 0.05 * math.cos(st * 1.5))
        draw_octopus(c, W * 0.5, H * 0.5, s=1.35, t=t, punch=math.sin(st * 3.0), xray=0.6, beat=bp)
        c.restore()
        scale_bar(c, 1180, 180, 560, clamp(st / 4.0), 'ACIDIFICATION', 'PH DROP', color=RED)

    def shot_two(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='teal')
        draw_submarine_cutaway(c, W * 0.5, H * 0.5, s=1.3, t=t, pressure_norm=0.7, xray=0.85, beat=bp)
        pressure_gauge(c, 1620, 420, 140, 300.0 + st * 50.0, max_atm=1100.0, label='CALCIUM')

    def shot_three(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=50.0)
        draw_octopus(c, W * 0.5, H * 0.5, s=1.5, t=t, punch=1.0, xray=0.95, beat=bp)
        callout(c, W * 0.5, H * 0.35, W * 0.75, 260, 'SHELL INTEGRITY', 'CRITICAL RISK', color=ORANGE, t_rel=st)

    shots = [
        (0.0, shot_one),
        (C.cut(5), shot_two),
        (C.cut(10), shot_three),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_outro(C):
    def draw(c, t):
        bp = C.beat_pulse(t)
        sky_atmo_bg(c, t, alt_km=15.0 + t * 2.0)
        draw_plane_globe(c, W * 0.5, H * 0.5, s=1.35, t=t, beat=bp)
        pill(c, 'NEXT MYSTERY ->', W * 0.5, 220, size=44, bg='#0B1324', fg='#FFFFFF', accent=ORANGE)
    return draw


BUILDERS = {
    'intro': scene_intro,
    'c1': scene_c1,
    'c2': scene_c2,
    'c3': scene_c3,
    'c4': scene_c4,
    'c5': scene_c5,
    'c6': scene_c6,
    'c7': scene_c7,
    'c8': scene_c8,
    'outro': scene_outro
}
