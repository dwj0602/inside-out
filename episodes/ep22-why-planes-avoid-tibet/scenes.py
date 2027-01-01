# FILE: scenes.py
import math
import skia
from engine import *
from scenekit import *


def scene_intro(C):
    def draw(c, t):
        bp = C.beat_pulse(t)
        sky_atmo_bg(c, t, alt_km=11.0 + t * 0.5)
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.0 + 0.04 * math.sin(t * 1.5))
        draw_plane_globe(c, W * 0.52 + math.sin(t * 2.0) * 20, H * 0.52, s=1.3, t=t, beat=bp)
        c.restore()
        depth_meter(c, 1680, 180, 620, 29000.0 + t * 200.0, max_m=40000.0, label='ALTITUDE', color=SKY)
        if t >= C.L(0):
            callout(c, W * 0.55, H * 0.42, W * 0.72, 260, 'PEAK ELEVATION', '29,032 FT', color=GOLD, t_rel=t - C.L(0))
    return draw


def scene_c1(C):
    def shot_surface(c, t, st):
        bp = C.beat_pulse(t)
        earth_strata_bg(c, t)
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.0 + 0.05 * clamp(st / 6.0))
        draw_plane_globe(c, W * 0.5, H * 0.52, s=1.35, t=t, beat=bp)
        c.restore()
        scale_bar(c, 1180, 180, 560, clamp(st / 4.0), 'PLATEAU ELEVATION', '14,000+ FT', color=GOLD)
        callout(c, W * 0.48, H * 0.46, W * 0.24, 300, 'TIBETAN PLATEAU', 'FROZEN STONE', color=SKY, t_rel=st)

    def shot_lab(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='teal')
        jet(c, W * 0.48, H * 0.52, s=1.4, rot=math.sin(t) * 0.05)
        pressure_gauge(c, 1620, 420, 140, 560.0 + st * 45.0, max_atm=1100.0, label='CABIN PSI')
        callout(c, W * 0.48, H * 0.50, W * 0.72, 250, 'THIN AIR', 'CRITICAL ZONE', color=GOLD, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        sky_atmo_bg(c, t, alt_km=14.0)
        draw_plane_globe(c, W * 0.50, H * 0.50, s=1.45, t=t, beat=bp)
        callout(c, W * 0.52, H * 0.44, W * 0.75, 290, 'ROOF OF THE WORLD', 'BARRIER', color=GOLD, t_rel=st)

    shots = [
        (0.0, shot_surface),
        (C.cut(5), shot_lab),
        (C.cut(10), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c2(C):
    def shot_start(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='coral')
        jet(c, W * 0.5, H * 0.5, s=1.35, rot=0.0)
        pressure_gauge(c, 1620, 420, 140, 250.0 + st * 20.0, max_atm=1000.0, label='PRESSURE')
        callout(c, W * 0.48, H * 0.45, W * 0.22, 300, 'DECOMPRESSION', 'MASK DEPLOY', color=GOLD, t_rel=st)

    def shot_mid(c, t, st):
        bp = C.beat_pulse(t)
        sky_atmo_bg(c, t, alt_km=10.0 + st * 0.2)
        draw_plane_globe(c, W * 0.5, H * 0.5, s=1.3, t=t, beat=bp)
        scale_bar(c, 1180, 180, 560, clamp(st / 5.0), 'OXYGEN SUPPLY', '15 MINUTES', color=RED)
        callout(c, W * 0.52, H * 0.48, W * 0.74, 280, 'CHEMICAL GENERATORS', 'LIMITED AIR', color=GOLD, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        sky_atmo_bg(c, t, alt_km=12.0)
        draw_plane_globe(c, W * 0.5, H * 0.5, s=1.4, t=t, beat=bp)
        callout(c, W * 0.5, H * 0.42, W * 0.75, 290, 'EMERGENCY DESCENT', 'MANDATORY', color=RED, t_rel=st)

    shots = [
        (0.0, shot_start),
        (C.cut(5), shot_mid),
        (C.cut(10), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c3(C):
    def shot_start(c, t, st):
        bp = C.beat_pulse(t)
        earth_strata_bg(c, t)
        draw_plane_globe(c, W * 0.5, H * 0.5, s=1.3, t=t, beat=bp)
        depth_meter(c, 1680, 180, 620, 14000.0 + st * 100.0, max_m=30000.0, label='TERRAIN', color=AMBER)
        callout(c, W * 0.48, H * 0.45, W * 0.22, 300, 'GROUND TRAP', 'HIGH PEAKS', color=GOLD, t_rel=st)

    def shot_mid(c, t, st):
        bp = C.beat_pulse(t)
        sky_atmo_bg(c, t, alt_km=15.0)
        jet(c, W * 0.5, H * 0.5, s=1.35, rot=0.0)
        scale_bar(c, 1180, 180, 560, clamp(st / 5.0), 'MINIMUM SAFE ALTITUDE', '15,000 FT', color=GOLD)
        callout(c, W * 0.5, H * 0.5, W * 0.75, 260, 'CLEARANCE', 'HAZARD', color=SKY, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        earth_strata_bg(c, t)
        draw_plane_globe(c, W * 0.5, H * 0.5, s=1.4, t=t, beat=bp)
        callout(c, W * 0.5, H * 0.42, W * 0.75, 290, 'TERRAIN COLLISION', 'RISK', color=RED, t_rel=st)

    shots = [
        (0.0, shot_start),
        (C.cut(5), shot_mid),
        (C.cut(10), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c4(C):
    def shot_start(c, t, st):
        bp = C.beat_pulse(t)
        sky_atmo_bg(c, t, alt_km=12.0 + st * 0.1)
        jet(c, W * 0.5, H * 0.5, s=1.35, rot=math.sin(st * 3.0) * 0.08)
        scale_bar(c, 1180, 180, 560, clamp(st / 4.0), 'VERTICAL DRAFT', '5,000 FT/MIN', color=PURPLE)
        callout(c, W * 0.48, H * 0.45, W * 0.22, 300, 'MOUNTAIN WAVE', 'TURBULENCE', color=GOLD, t_rel=st)

    def shot_mid(c, t, st):
        bp = C.beat_pulse(t)
        sky_atmo_bg(c, t, alt_km=13.0)
        draw_plane_globe(c, W * 0.5, H * 0.5, s=1.3, t=t, beat=bp)
        pressure_gauge(c, 1620, 420, 140, 400.0 + st * 30.0, max_atm=1000.0, label='G-FORCE')
        callout(c, W * 0.5, H * 0.5, W * 0.72, 260, 'DOWNDRAFT', 'SEVERE', color=RED, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        sky_atmo_bg(c, t, alt_km=12.5)
        jet(c, W * 0.5, H * 0.5, s=1.4, rot=0.1)
        callout(c, W * 0.5, H * 0.42, W * 0.75, 290, 'STRUCTURAL STRESS', 'EXTREME', color=GOLD, t_rel=st)

    shots = [
        (0.0, shot_start),
        (C.cut(5), shot_mid),
        (C.cut(10), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c5(C):
    def shot_start(c, t, st):
        bp = C.beat_pulse(t)
        earth_strata_bg(c, t)
        draw_plane_globe(c, W * 0.5, H * 0.5, s=1.3, t=t, beat=bp)
        scale_bar(c, 1180, 180, 560, clamp(st / 5.0), 'AREA SPAN', '1,000,000 SQ MI', color=GOLD)
        callout(c, W * 0.48, H * 0.45, W * 0.22, 300, 'DIVERGENCE DESERT', 'ZERO AIRPORTS', color=RED, t_rel=st)

    def shot_mid(c, t, st):
        bp = C.beat_pulse(t)
        sky_atmo_bg(c, t, alt_km=11.0)
        jet(c, W * 0.5, H * 0.5, s=1.35, rot=0.0)
        depth_meter(c, 1680, 180, 620, 0.0, max_m=10.0, label='SAFE HARBORS', color=CYAN)
        callout(c, W * 0.5, H * 0.5, W * 0.72, 260, 'ALTERNATE AIRPORTS', 'ABSENT', color=GOLD, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        earth_strata_bg(c, t)
        draw_plane_globe(c, W * 0.5, H * 0.5, s=1.4, t=t, beat=bp)
        callout(c, W * 0.5, H * 0.42, W * 0.75, 290, 'ISOLATED VOID', 'NO ESCAPE', color=RED, t_rel=st)

    shots = [
        (0.0, shot_start),
        (C.cut(5), shot_mid),
        (C.cut(10), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c6(C):
    def shot_start(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='indigo')
        draw_plane_globe(c, W * 0.5, H * 0.5, s=1.3, t=t, beat=bp)
        scale_bar(c, 1180, 180, 560, clamp(st / 5.0), 'ETOPS RADIUS', '180 MINUTES', color=GOLD)
        callout(c, W * 0.48, H * 0.45, W * 0.22, 300, 'TWIN ENGINE MATH', 'COMPLIANCE', color=SKY, t_rel=st)

    def shot_mid(c, t, st):
        bp = C.beat_pulse(t)
        sky_atmo_bg(c, t, alt_km=12.0)
        jet(c, W * 0.5, H * 0.5, s=1.35, rot=0.0)
        pressure_gauge(c, 1620, 420, 140, 180.0, max_atm=360.0, label='MINUTES')
        callout(c, W * 0.5, H * 0.5, W * 0.72, 260, 'DIVERSION LIMIT', 'STRICT', color=GOLD, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='indigo')
        draw_plane_globe(c, W * 0.5, H * 0.5, s=1.4, t=t, beat=bp)
        callout(c, W * 0.5, H * 0.42, W * 0.75, 290, 'CERTIFICATION RULE', 'MANDATORY', color=GOLD, t_rel=st)

    shots = [
        (0.0, shot_start),
        (C.cut(5), shot_mid),
        (C.cut(10), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c7(C):
    def shot_start(c, t, st):
        bp = C.beat_pulse(t)
        earth_strata_bg(c, t)
        draw_plane_globe(c, W * 0.5, H * 0.5, s=1.3, t=t, beat=bp)
        scale_bar(c, 1180, 180, 560, clamp(st / 5.0), 'RADAR COVERAGE', '40% BLIND', color=RED)
        callout(c, W * 0.48, H * 0.45, W * 0.22, 300, 'MOUNTAIN SHADOW', 'BLIND SPOT', color=GOLD, t_rel=st)

    def shot_mid(c, t, st):
        bp = C.beat_pulse(t)
        sky_atmo_bg(c, t, alt_km=13.0)
        jet(c, W * 0.5, H * 0.5, s=1.35, rot=0.0)
        depth_meter(c, 1680, 180, 620, 60.0, max_m=100.0, label='SIGNAL', color=MINT)
        callout(c, W * 0.5, H * 0.5, W * 0.72, 260, 'ATC TRACKING', 'GAP', color=SKY, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        earth_strata_bg(c, t)
        draw_plane_globe(c, W * 0.5, H * 0.5, s=1.4, t=t, beat=bp)
        callout(c, W * 0.5, H * 0.42, W * 0.75, 290, 'RADIO SILENCE', 'HAZARD', color=RED, t_rel=st)

    shots = [
        (0.0, shot_start),
        (C.cut(5), shot_mid),
        (C.cut(10), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c8(C):
    def shot_start(c, t, st):
        bp = C.beat_pulse(t)
        sky_atmo_bg(c, t, alt_km=12.0)
        draw_plane_globe(c, W * 0.5, H * 0.5, s=1.3, t=t, beat=bp)
        scale_bar(c, 1180, 180, 560, clamp(st / 5.0), 'ANNUAL REROUTES', '50,000+', color=GOLD)
        callout(c, W * 0.48, H * 0.45, W * 0.22, 300, 'ROUTING AROUND', 'SAFE PATHS', color=SKY, t_rel=st)

    def shot_mid(c, t, st):
        bp = C.beat_pulse(t)
        sky_atmo_bg(c, t, alt_km=13.0)
        jet(c, W * 0.5, H * 0.5, s=1.35, rot=0.0)
        pressure_gauge(c, 1620, 420, 140, 50000.0, max_atm=100000.0, label='FLIGHTS')
        callout(c, W * 0.5, H * 0.5, W * 0.72, 260, 'GLOBAL MANAGEMENT', 'ACTIVE', color=GOLD, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        sky_atmo_bg(c, t, alt_km=14.0)
        draw_plane_globe(c, W * 0.5, H * 0.5, s=1.4, t=t, beat=bp)
        callout(c, W * 0.5, H * 0.42, W * 0.75, 290, 'AIRWAY BYPASS', 'COMPLETE', color=GOLD, t_rel=st)

    shots = [
        (0.0, shot_start),
        (C.cut(5), shot_mid),
        (C.cut(10), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_outro(C):
    def draw(c, t):
        bp = C.beat_pulse(t)
        sky_atmo_bg(c, t, alt_km=12.0 + t * 2.0)
        draw_plane_globe(c, W * 0.5, H * 0.50, s=1.35, t=t, beat=bp)
        pill(c, 'NEXT: Why Venomous Snakes Don\'t Die When They Bite Themselves ->', W * 0.5, 220, size=38, bg='#0B1324', fg='#FFFFFF', accent=GOLD)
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
