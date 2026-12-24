# FILE: scenes.py
import math
import skia
from engine import *
from scenekit import *


def scene_intro(C):
    def draw(c, t):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=500.0 + t * 900.0)
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.0 + 0.05 * math.sin(t * 2.0))
        # Draw a steel cube being crushed instantly to satisfy bright action on frame 0
        rrect(c, W * 0.42, H * 0.35 + math.sin(t * 5.0) * 15, W * 0.58, H * 0.65 - math.sin(t * 5.0) * 15, 12, P(color='#8E97A6'))
        c.restore()
        depth_meter(c, 1680, 180, 620, 500.0 + t * 900.0, max_m=11000.0, label='MARIANA DEPTH')
        if t >= C.L(0):
            callout(c, W * 0.55, H * 0.44, W * 0.72, 260, 'STEEL CUBE', '11,000 METERS', color=YEL, t_rel=t - C.L(0))
    return draw


def scene_c1(C):
    def shot_surface(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=10.0 + st * 50.0)
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.0 + 0.03 * clamp(st / 6.0))
        draw_whale_cutaway(c, W * 0.5, H * 0.52, s=1.35, t=t, xray=0.25 + 0.65 * clamp(st / 3.0), beat=bp)
        c.restore()
        scale_bar(c, 1180, 180, 560, clamp(st / 4.0), 'SEA LEVEL', '1 ATM', color=YEL)
        callout(c, W * 0.48, H * 0.46, W * 0.24, 300, 'PRESSURE', '1 ATMOSPHERE', color='#38BDF8', t_rel=st)

    def shot_mid(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=500.0 + st * 400.0)
        draw_submarine_cutaway(c, W * 0.48, H * 0.52, s=1.35, t=t, pressure_norm=clamp(st / 5.0), xray=0.9, beat=bp)
        pressure_gauge(c, 1620, 420, 140, 500.0 + st * 150.0, max_atm=1100.0, label='PRESSURE')
        callout(c, W * 0.48, H * 0.50, W * 0.72, 250, 'MID OCEAN', '500 ATM', color=YEL, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=11000.0 + st * 10.0)
        draw_octopus(c, W * 0.50, H * 0.50, s=1.45, t=t, punch=clamp(st / 1.5), xray=0.85, beat=bp)
        pressure_gauge(c, 1620, 420, 140, 1100.0, max_atm=1100.0, label='PRESSURE')
        callout(c, W * 0.52, H * 0.44, W * 0.75, 290, 'TRENCH FLOOR', '1,100 ATM', color=YEL, t_rel=st)

    shots = [
        (0.0, shot_surface),
        (C.cut(5), shot_mid),
        (C.cut(10), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c2(C):
    def shot_alloy(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='teal')
        draw_submarine_cutaway(c, W * 0.5, H * 0.52, s=1.35, t=t, pressure_norm=0.4 + st * 0.1, xray=0.9, beat=bp)
        pressure_gauge(c, 1620, 420, 140, 400.0 + st * 80.0, max_atm=1100.0, label='PRESSURE')
        callout(c, W * 0.48, H * 0.46, W * 0.24, 300, 'GRADE 5', 'TITANIUM ALLOY', color=YEL, t_rel=st)

    def shot_sphere(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='indigo')
        draw_submarine_cutaway(c, W * 0.48, H * 0.52, s=1.4, t=t, pressure_norm=0.8, xray=0.95, beat=bp)
        pressure_gauge(c, 1620, 420, 140, 800.0 + st * 50.0, max_atm=1100.0, label='PRESSURE')
        callout(c, W * 0.48, H * 0.50, W * 0.72, 250, 'CREW SPHERE', 'MAX STRENGTH', color=CYAN, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=10900.0 + st * 5.0)
        draw_submarine_cutaway(c, W * 0.50, H * 0.50, s=1.45, t=t, pressure_norm=1.0, xray=1.0, beat=bp)
        pressure_gauge(c, 1620, 420, 140, 1100.0, max_atm=1100.0, label='PRESSURE')
        callout(c, W * 0.52, H * 0.44, W * 0.75, 290, 'ABYSS SHIELD', '1,100 ATM SAFE', color=YEL, t_rel=st)

    shots = [
        (0.0, shot_alloy),
        (C.cut(5), shot_sphere),
        (C.cut(10), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c3(C):
    def shot_foam(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='emerald')
        draw_submarine_cutaway(c, W * 0.5, H * 0.52, s=1.35, t=t, pressure_norm=0.5, xray=0.5, beat=bp)
        scale_bar(c, 1180, 180, 560, 0.6, 'MICRO-BALLOONS', '60% GLASS', color=LIME)
        callout(c, W * 0.48, H * 0.46, W * 0.24, 300, 'SYNTACTIC FOAM', 'EPOXY MATRIX', color=YEL, t_rel=st)

    def shot_depth(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=6000.0 + st * 400.0)
        draw_submarine_cutaway(c, W * 0.48, H * 0.52, s=1.4, t=t, pressure_norm=0.7, xray=0.7, beat=bp)
        depth_meter(c, 1680, 180, 620, 6000.0 + st * 400.0, max_m=11000.0, label='BUOYANCY')
        callout(c, W * 0.48, H * 0.50, W * 0.72, 250, 'DENSITY', 'LIGHTER THAN WATER', color=CYAN, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=10900.0 + st * 10.0)
        draw_submarine_cutaway(c, W * 0.50, H * 0.50, s=1.45, t=t, pressure_norm=1.0, xray=1.0, beat=bp)
        scale_bar(c, 1180, 180, 560, 1.0, 'ZERO COMPRESSION', 'LIFT SECURED', color=YEL)
        callout(c, W * 0.52, H * 0.44, W * 0.75, 290, 'SURFACE RETURN', 'POSITIVE LIFT', color=YEL, t_rel=st)

    shots = [
        (0.0, shot_foam),
        (C.cut(5), shot_depth),
        (C.cut(10), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c4(C):
    def shot_fish(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=7500.0 + st * 100.0)
        draw_orca(c, W * 0.5, H * 0.52, s=1.2, t=t, xray=0.4, beat=bp)
        scale_bar(c, 1180, 180, 560, 0.8, 'SNAILFISH', 'SOFT BONES', color=PINK)
        callout(c, W * 0.48, H * 0.46, W * 0.24, 300, 'TMAO PROTEIN', 'CELL STABILITY', color=YEL, t_rel=st)

    def shot_pressure(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=8000.0 + st * 100.0)
        draw_octopus(c, W * 0.48, H * 0.52, s=1.35, t=t, punch=0.5, xray=0.9, beat=bp)
        pressure_gauge(c, 1620, 420, 140, 8000.0 / 10.0 + st * 10.0, max_atm=1100.0, label='PRESSURE')
        callout(c, W * 0.48, H * 0.50, W * 0.72, 250, 'CELLULAR FLUID', 'NO AIR CAVITIES', color=CYAN, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=8200.0 + st * 10.0)
        draw_octopus(c, W * 0.50, H * 0.50, s=1.45, t=t, punch=1.0, xray=1.0, beat=bp)
        callout(c, W * 0.52, H * 0.44, W * 0.75, 290, 'ABYSS LIFE', 'PERFECT ADAPTATION', color=YEL, t_rel=st)

    shots = [
        (0.0, shot_fish),
        (C.cut(5), shot_pressure),
        (C.cut(10), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c5(C):
    def shot_breach(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=10000.0 + st * 50.0)
        draw_submarine_cutaway(c, W * 0.5, H * 0.52, s=1.35, t=t, pressure_norm=1.0, xray=0.2, beat=bp)
        pressure_gauge(c, 1620, 420, 140, 1000.0, max_atm=1100.0, label='PRESSURE')
        callout(c, W * 0.48, H * 0.46, W * 0.24, 300, 'HULL BREACH', 'MILLISECOND COLLAPSE', color=RED, t_rel=st)

    def shot_shock(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=10100.0 + st * 50.0)
        draw_submarine_cutaway(c, W * 0.48, H * 0.52, s=1.4, t=t, pressure_norm=1.0, xray=0.0, beat=bp)
        scale_bar(c, 1180, 180, 560, 1.0, 'SHOCKWAVE', 'SUPERSONIC JET', color=RED)
        callout(c, W * 0.48, H * 0.50, W * 0.72, 250, 'WATER INFLOW', 'EXTREME VELOCITY', color=YEL, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=10200.0 + st * 10.0)
        draw_submarine_cutaway(c, W * 0.50, H * 0.50, s=1.45, t=t, pressure_norm=1.0, xray=0.0, beat=bp)
        callout(c, W * 0.52, H * 0.44, W * 0.75, 290, 'TOTAL IMPLOSION', 'ZERO SURVIVAL', color=RED, t_rel=st)

    shots = [
        (0.0, shot_breach),
        (C.cut(5), shot_shock),
        (C.cut(10), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c6(C):
    def shot_sound(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=4000.0 + st * 200.0)
        draw_whale_cutaway(c, W * 0.5, H * 0.52, s=1.35, t=t, xray=0.6, beat=bp)
        scale_bar(c, 1180, 180, 560, 0.75, 'SOUND SPEED', '1,500 M/S', color=CYAN)
        callout(c, W * 0.48, H * 0.46, W * 0.24, 300, 'ACOUSTIC WAVE', 'COLD WATER DUCT', color=YEL, t_rel=st)

    def shot_echo(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=6000.0 + st * 200.0)
        draw_octopus(c, W * 0.48, H * 0.52, s=1.35, t=t, punch=0.5, xray=0.8, beat=bp)
        depth_meter(c, 1680, 180, 620, 6000.0 + st * 200.0, max_m=11000.0, label='ECHO DEPTH')
        callout(c, W * 0.48, H * 0.50, W * 0.72, 250, 'SOFAR CHANNEL', 'GLOBAL PROPAGATION', color=MINT, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=10000.0 + st * 10.0)
        draw_whale_cutaway(c, W * 0.50, H * 0.50, s=1.45, t=t, xray=0.9, beat=bp)
        callout(c, W * 0.52, H * 0.44, W * 0.75, 290, 'ABYSS WHISPERS', 'CANYON ECHO', color=YEL, t_rel=st)

    shots = [
        (0.0, shot_sound),
        (C.cut(5), shot_echo),
        (C.cut(10), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c7(C):
    def shot_mantle(c, t, st):
        bp = C.beat_pulse(t)
        earth_strata_bg(c, t)
        draw_plane_globe(c, W * 0.5, H * 0.52, s=1.35, t=t, beat=bp)
        scale_bar(c, 1180, 180, 560, 0.85, 'SUBDUCTION', '3B TERAGRAMS', color=ORANGE)
        callout(c, W * 0.48, H * 0.46, W * 0.24, 300, 'TECTONIC PLATES', 'WATER DRAG', color=YEL, t_rel=st)

    def shot_rock(c, t, st):
        bp = C.beat_pulse(t)
        earth_strata_bg(c, t)
        draw_submarine_cutaway(c, W * 0.48, H * 0.52, s=1.4, t=t, pressure_norm=0.9, xray=0.9, beat=bp)
        depth_meter(c, 1680, 180, 620, 11000.0, max_m=11000.0, label='MANTLE DEPTH')
        callout(c, W * 0.48, H * 0.50, W * 0.72, 250, 'ROCKY MANTLE', 'HYDRATED MINERALS', color=AMBER, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        earth_strata_bg(c, t)
        draw_plane_globe(c, W * 0.50, H * 0.50, s=1.45, t=t, beat=bp)
        callout(c, W * 0.52, H * 0.44, W * 0.75, 290, 'DEEP CYCLE', 'OCEAN INTO EARTH', color=YEL, t_rel=st)

    shots = [
        (0.0, shot_mantle),
        (C.cut(5), shot_rock),
        (C.cut(10), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c8(C):
    def shot_robot(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=9000.0 + st * 100.0)
        draw_submarine_cutaway(c, W * 0.5, H * 0.52, s=1.35, t=t, pressure_norm=1.0, xray=1.0, beat=bp)
        scale_bar(c, 1180, 180, 560, 0.95, 'SONAR MAPPING', '< 5% MAPPED', color=BLUE)
        callout(c, W * 0.48, H * 0.46, W * 0.24, 300, 'ROBOTIC LANDERS', 'AUTONOMOUS PROBES', color=YEL, t_rel=st)

    def shot_sonar(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=10000.0 + st * 100.0)
        draw_octopus(c, W * 0.48, H * 0.52, s=1.35, t=t, punch=0.8, xray=0.9, beat=bp)
        depth_meter(c, 1680, 180, 620, 10000.0 + st * 100.0, max_m=11000.0, label='SONAR DEPTH')
        callout(c, W * 0.48, H * 0.50, W * 0.72, 250, 'MULTIBEAM', 'ABYSSAL PLAINS', color=CYAN, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=11000.0 + st * 10.0)
        draw_submarine_cutaway(c, W * 0.50, H * 0.50, s=1.45, t=t, pressure_norm=1.0, xray=1.0, beat=bp)
        callout(c, W * 0.52, H * 0.44, W * 0.75, 290, 'FINAL FRONTIER', 'THE DEEP ABYSS', color=YEL, t_rel=st)

    shots = [
        (0.0, shot_robot),
        (C.cut(5), shot_sonar),
        (C.cut(10), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_outro(C):
    def draw(c, t):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=2000.0 + t * 200.0)
        draw_octopus(c, W * 0.5, H * 0.50, s=1.35, t=t, punch=math.sin(t * 3.0), xray=0.9, beat=bp)
        pill(c, 'NEXT: DEEP SEA GIANTS ->', W * 0.5, 220, size=44, bg='#0B1324', fg='#FFFFFF', accent=YEL)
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
