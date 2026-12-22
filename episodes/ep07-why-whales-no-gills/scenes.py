# FILE: scenes.py
import math
import skia
from engine import *
from scenekit import *


def scene_intro(C):
    def draw(c, t):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=50.0 + t * 40.0)
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.0 + 0.05 * math.sin(t * 1.5))
        draw_orca(c, W * 0.52 + math.sin(t * 2.0) * 30, H * 0.52, s=1.4, t=t, xray=0.3, beat=bp)
        c.restore()
        depth_meter(c, 1680, 180, 620, 50.0 + t * 40.0, max_m=1000.0, label='DEPTH')
        if t >= C.L(0):
            callout(c, W * 0.55, H * 0.44, W * 0.72, 260, 'CALORIE BURN', '200,000 KCAL', color=ORANGE, t_rel=t - C.L(0))
    return draw


def scene_c1(C):
    def shot_surface(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=20.0 + st * 15.0)
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.0 + 0.04 * clamp(st / 5.0))
        draw_whale_cutaway(c, W * 0.5, H * 0.52, s=1.35, t=t, xray=0.2 + 0.7 * clamp(st / 3.0), beat=bp)
        c.restore()
        scale_bar(c, 1180, 180, 560, clamp(st / 4.0), 'OXYGEN RATIO', '10 PPM', color=CYAN)
        callout(c, W * 0.48, H * 0.46, W * 0.24, 300, 'GILLLESS', 'AIR BREATHERS', color=ORANGE, t_rel=st)

    def shot_lab(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='teal')
        draw_submarine_cutaway(c, W * 0.48, H * 0.52, s=1.35, t=t, pressure_norm=clamp(st / 5.0), xray=0.9, beat=bp)
        pressure_gauge(c, 1620, 420, 140, 50.0 + st * 80.0, max_atm=1100.0, label='DIFFUSION')
        callout(c, W * 0.48, H * 0.50, W * 0.72, 250, 'WATER BARRIER', 'DENSE MEDIUM', color=ORANGE, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=1500.0)
        draw_octopus(c, W * 0.50, H * 0.50, s=1.45, t=t, punch=clamp(st / 1.5), xray=0.85, beat=bp)
        callout(c, W * 0.52, H * 0.44, W * 0.75, 290, 'DIFFUSION LIMIT', 'CELLULAR WALL', color=YEL, t_rel=st)

    shots = [
        (0.0, shot_surface),
        (C.cut(4), shot_lab),
        (C.cut(8), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c2(C):
    def shot_one(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=40.0 + st * 10.0)
        draw_orca(c, W * 0.5, H * 0.52, s=1.3, t=t, xray=0.5, beat=bp)
        scale_bar(c, 1180, 180, 560, clamp(st / 5.0), 'METABOLIC RATE', '10X ENDOTHERM', color=RED)
        callout(c, W * 0.45, H * 0.45, W * 0.25, 280, 'FURNACE', 'WARM BLOODED', color=ORANGE, t_rel=st)

    def shot_two(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='indigo')
        draw_whale_cutaway(c, W * 0.5, H * 0.5, s=1.4, t=t, xray=0.8, beat=bp)
        callout(c, W * 0.5, H * 0.4, W * 0.7, 240, 'OXYGEN DEMAND', 'MASSIVE LUNGS', color=YEL, t_rel=st)

    shots = [
        (0.0, shot_one),
        (C.cut(6), shot_two),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c3(C):
    def shot_one(c, t, st):
        bp = C.beat_pulse(t)
        earth_strata_bg(c, t)
        person(c, W * 0.5, H * 0.6, h=280, suit=True, helmet=False)
        callout(c, W * 0.5, H * 0.35, W * 0.7, 240, 'PAKICETUS', '50 MYA ANCESTOR', color=AMBER, t_rel=st)

    def shot_two(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=10.0)
        draw_orca(c, W * 0.5, H * 0.5, s=1.35, t=t, xray=0.6, beat=bp)
        callout(c, W * 0.5, H * 0.4, W * 0.75, 250, 'EAR BONES', 'LAND ADAPTED', color=CYAN, t_rel=st)

    shots = [
        (0.0, shot_one),
        (C.cut(6), shot_two),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c4(C):
    def shot_surface(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=200.0 + st * 300.0)
        draw_whale_cutaway(c, W * 0.5, H * 0.5, s=1.35, t=t, xray=0.9, beat=bp)
        depth_meter(c, 1680, 180, 620, 200.0 + st * 300.0, max_m=3000.0, label='DIVE DEPTH')
        callout(c, W * 0.48, H * 0.45, W * 0.25, 280, 'CUVIER BEAKED', '3,000 METERS', color=ORANGE, t_rel=st)

    def shot_lab(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='coral')
        draw_submarine_cutaway(c, W * 0.48, H * 0.5, s=1.4, t=t, pressure_norm=clamp(st / 5.0), xray=0.8, beat=bp)
        pressure_gauge(c, 1620, 420, 140, 300.0 + st * 100.0, max_atm=1100.0, label='ATM')
        callout(c, W * 0.5, H * 0.4, W * 0.7, 240, 'COLLAPSIBLE RIBS', 'LUNG SEAL', color=YEL, t_rel=st)

    shots = [
        (0.0, shot_surface),
        (C.cut(6), shot_lab),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c5(C):
    def shot_one(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=15.0)
        draw_orca(c, W * 0.5, H * 0.5, s=1.4, t=t, xray=0.2, beat=bp)
        scale_bar(c, 1180, 180, 560, clamp(st / 5.0), 'SPEED', '25 KNOTS', color=LIME)
        callout(c, W * 0.5, H * 0.4, W * 0.7, 240, 'STREAMLINED', 'ELASTIC SKIN', color=CYAN, t_rel=st)

    def shot_two(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='emerald')
        draw_submarine_cutaway(c, W * 0.5, H * 0.5, s=1.35, t=t, pressure_norm=0.5, xray=0.9, beat=bp)
        callout(c, W * 0.5, H * 0.4, W * 0.7, 240, 'DRAG REDUCTION', 'LAMINAR FLOW', color=GOLD, t_rel=st)

    shots = [
        (0.0, shot_one),
        (C.cut(6), shot_two),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c6(C):
    def shot_one(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=5.0)
        draw_whale_cutaway(c, W * 0.5, H * 0.5, s=1.4, t=t, xray=0.7, beat=bp)
        scale_bar(c, 1180, 180, 560, clamp(st / 5.0), 'BLUBBER', '50 CM THICK', color=SKY)
        callout(c, W * 0.5, H * 0.4, W * 0.7, 240, 'THERMAL SHIELD', 'POLAR WATER', color=BLUE, t_rel=st)

    def shot_two(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='teal')
        draw_orca(c, W * 0.5, H * 0.5, s=1.35, t=t, xray=0.4, beat=bp)
        callout(c, W * 0.5, H * 0.4, W * 0.7, 240, 'HEAT RETENTION', 'COUNTERCURRENT', color=ORANGE, t_rel=st)

    shots = [
        (0.0, shot_one),
        (C.cut(6), shot_two),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c7(C):
    def shot_one(c, t, st):
        bp = C.beat_pulse(t)
        earth_strata_bg(c, t)
        draw_whale_cutaway(c, W * 0.5, H * 0.5, s=1.35, t=t, xray=0.95, beat=bp)
        callout(c, W * 0.5, H * 0.4, W * 0.7, 240, 'PELVIC BONES', 'ANCESTRAL VESTIGE', color=AMBER, t_rel=st)

    def shot_two(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='indigo')
        draw_orca(c, W * 0.5, H * 0.5, s=1.4, t=t, xray=0.8, beat=bp)
        callout(c, W * 0.5, H * 0.4, W * 0.7, 240, 'SKELETAL BLUEPRINT', 'FOUR LEGS', color=YEL, t_rel=st)

    shots = [
        (0.0, shot_one),
        (C.cut(6), shot_two),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c8(C):
    def draw(c, t):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=100.0)
        draw_whale_cutaway(c, W * 0.5, H * 0.5, s=1.5, t=t, xray=0.85, beat=bp)
        scale_bar(c, 1180, 180, 560, 1.0, 'LENGTH', '30 METERS', color=GOLD)
        callout(c, W * 0.5, H * 0.4, W * 0.7, 240, 'MASTERS OF DEEP', 'OUTSCALES DINOS', color=ORANGE, t_rel=t)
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
