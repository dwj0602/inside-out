# FILE: scenes.py
import math
import skia
from engine import *
from scenekit import *


def scene_intro(C):
    def draw(c, t):
        bp = C.beat_pulse(t)
        earth_strata_bg(c, t)
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.0 + 0.05 * math.sin(t * 1.5))
        # Draw drill/strata visualization for immediate visual action
        rrect(c, W * 0.45, H * 0.3, W * 0.55, H * 0.7, 16, P(color=NAVY, a=0.8))
        c.restore()
        depth_meter(c, 1680, 180, 620, 12262.0 + t * 500.0, max_m=12262.0, label='KOLA METER', color=ORANGE)
        if t >= C.L(0):
            callout(c, W * 0.55, H * 0.44, W * 0.72, 260, 'MAX DEPTH', '12,262 METERS', color=GOLD, t_rel=t - C.L(0))
    return draw


def scene_c1(C):
    def shot_surface(c, t, st):
        bp = C.beat_pulse(t)
        earth_strata_bg(c, t)
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.0 + 0.04 * clamp(st / 6.0))
        rrect(c, W * 0.4, H * 0.2, W * 0.6, H * 0.8, 20, P(color=SLATE, a=0.9))
        c.restore()
        scale_bar(c, 1180, 180, 560, clamp(st / 4.0), 'BOREHOLE DEPTH', '7.6 MILES', color=ORANGE)
        callout(c, W * 0.48, H * 0.46, W * 0.24, 300, 'KOLA DRILL', 'SUPERDEEP BORE', color=SKY, t_rel=st)

    def shot_lab(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='coral')
        pressure_gauge(c, 1620, 420, 140, 1200.0 + st * 250.0, max_atm=3000.0, label='BAR')
        callout(c, W * 0.48, H * 0.50, W * 0.72, 250, 'CRUSTAL ROCK', 'GRANITE CORE', color=GOLD, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        earth_strata_bg(c, t)
        callout(c, W * 0.52, H * 0.44, W * 0.75, 290, 'RECORD BREAKER', 'DEEPEST BY MAN', color=ORANGE, t_rel=st)

    shots = [
        (0.0, shot_surface),
        (C.cut(5), shot_lab),
        (C.cut(10), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c2(C):
    def shot_rock(c, t, st):
        bp = C.beat_pulse(t)
        earth_strata_bg(c, t)
        scale_bar(c, 1180, 180, 560, clamp(st / 4.0), 'TEMPERATURE', '180 DEG C', color=RED)
        callout(c, W * 0.48, H * 0.46, W * 0.24, 300, 'PLASTIC FLOW', 'ROCK MUD', color=AMBER, t_rel=st)

    def shot_stress(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='indigo')
        pressure_gauge(c, 1620, 420, 140, 2000.0 + st * 100.0, max_atm=3000.0, label='HEAT')
        callout(c, W * 0.48, H * 0.50, W * 0.72, 250, 'THERMAL WALL', 'MELTING BITS', color=RED, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        earth_strata_bg(c, t)
        callout(c, W * 0.52, H * 0.44, W * 0.75, 290, 'FLUID BEHAVIOR', 'EXTREME DUCTILITY', color=RED, t_rel=st)

    shots = [
        (0.0, shot_rock),
        (C.cut(5), shot_stress),
        (C.cut(10), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c3(C):
    def shot_water(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=4000.0 + st * 100.0)
        scale_bar(c, 1180, 180, 560, clamp(st / 4.0), 'PORE WATER', 'TRAPPED H2O', color=SKY)
        callout(c, W * 0.48, H * 0.46, W * 0.24, 300, 'SUBCRUSTAL', 'CRYSTALLINE', color=BLUE, t_rel=st)

    def shot_chem(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='teal')
        callout(c, W * 0.48, H * 0.50, W * 0.72, 250, 'HYDROGEN', 'MINERAL BOUND', color=TEAL, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=5000.0)
        callout(c, W * 0.52, H * 0.44, W * 0.75, 290, 'SHOCK DISCOVERY', 'DEEP AQUIFER', color=CYAN, t_rel=st)

    shots = [
        (0.0, shot_water),
        (C.cut(5), shot_chem),
        (C.cut(10), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c4(C):
    def shot_drill(c, t, st):
        bp = C.beat_pulse(t)
        earth_strata_bg(c, t)
        scale_bar(c, 1180, 180, 560, clamp(st / 4.0), 'TORQUE', 'MAX STRESS', color=ORANGE)
        callout(c, W * 0.48, H * 0.46, W * 0.24, 300, 'DRILL STRING', '7 MILE ROD', color=GOLD, t_rel=st)

    def shot_limit(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='coral')
        callout(c, W * 0.48, H * 0.50, W * 0.72, 250, 'TORSIONAL LOAD', 'TWIST FAILURE', color=RED, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        earth_strata_bg(c, t)
        callout(c, W * 0.52, H * 0.44, W * 0.75, 290, 'PHYSICAL CEILING', 'STEEL YIELD', color=ORANGE, t_rel=st)

    shots = [
        (0.0, shot_drill),
        (C.cut(5), shot_limit),
        (C.cut(10), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c5(C):
    def shot_radius(c, t, st):
        bp = C.beat_pulse(t)
        earth_strata_bg(c, t)
        scale_bar(c, 1180, 180, 560, clamp(st / 4.0), 'EARTH RADIUS', '3,950 MILES', color=GREEN)
        callout(c, W * 0.48, H * 0.46, W * 0.24, 300, 'MANTLE', 'UNTOUCHED', color=MINT, t_rel=st)

    def shot_scale(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='emerald')
        callout(c, W * 0.48, H * 0.50, W * 0.72, 250, 'SCRATCHING', '0.2 PERCENT', color=LIME, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        earth_strata_bg(c, t)
        callout(c, W * 0.52, H * 0.44, W * 0.75, 290, 'THE BLIND SPOT', 'WHOLE PLANET', color=GREEN, t_rel=st)

    shots = [
        (0.0, shot_radius),
        (C.cut(5), shot_scale),
        (C.cut(10), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c6(C):
    def shot_wall(c, t, st):
        bp = C.beat_pulse(t)
        earth_strata_bg(c, t)
        scale_bar(c, 1180, 180, 560, clamp(st / 4.0), 'HEAT WALL', '200 C', color=RED)
        callout(c, W * 0.48, H * 0.46, W * 0.24, 300, 'ELECTRONICS', 'FRIED', color=CORAL, t_rel=st)

    def shot_sensors(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='indigo')
        callout(c, W * 0.48, H * 0.50, W * 0.72, 250, 'SILICON CHIPS', 'THERmal DEATH', color=RED, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        earth_strata_bg(c, t)
        callout(c, W * 0.52, H * 0.44, W * 0.75, 290, 'HARD LIMIT', 'NO SILICON SURVIVES', color=RED, t_rel=st)

    shots = [
        (0.0, shot_wall),
        (C.cut(5), shot_sensors),
        (C.cut(10), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c7(C):
    def shot_microbes(c, t, st):
        bp = C.beat_pulse(t)
        earth_strata_bg(c, t)
        scale_bar(c, 1180, 180, 560, clamp(st / 4.0), 'FOSSIL PLANKTON', '4 MILES DEEP', color=TEAL)
        callout(c, W * 0.48, H * 0.46, W * 0.24, 300, 'EXTREMOFILES', 'CELLULAR LIFE', color=MINT, t_rel=st)

    def shot_void(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='teal')
        callout(c, W * 0.48, H * 0.50, W * 0.72, 250, 'BIOSPHERE', 'DEEP CRUST', color=CYAN, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        earth_strata_bg(c, t)
        callout(c, W * 0.52, H * 0.44, W * 0.75, 290, 'TENACIOUS LIFE', 'SURVIVES HELL', color=TEAL, t_rel=st)

    shots = [
        (0.0, shot_microbes),
        (C.cut(5), shot_void),
        (C.cut(10), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c8(C):
    def shot_gate(c, t, st):
        bp = C.beat_pulse(t)
        earth_strata_bg(c, t)
        scale_bar(c, 1180, 180, 560, clamp(st / 4.0), 'BOREHOLE CAP', 'WELDED SHUT', color=GRAY)
        callout(c, W * 0.48, H * 0.46, W * 0.24, 300, 'SEALED GATE', 'UNDERWORLD', color=GRAY_L, t_rel=st)

    def shot_end(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='teal')
        callout(c, W * 0.48, H * 0.50, W * 0.72, 250, 'ABANDONED', 'STEEL CAP', color=SLATE, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        earth_strata_bg(c, t)
        callout(c, W * 0.52, H * 0.44, W * 0.75, 290, 'FINAL DESCENT', 'PROJECT ENDED', color=ORANGE, t_rel=st)

    shots = [
        (0.0, shot_gate),
        (C.cut(5), shot_end),
        (C.cut(10), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_outro(C):
    def draw(c, t):
        bp = C.beat_pulse(t)
        sky_atmo_bg(c, t, alt_km=10.0 + t * 2.0)
        draw_plane_globe(c, W * 0.5, H * 0.50, s=1.35, t=t, beat=bp)
        pill(c, 'NEXT: INSIDE THE MANTLE ->', W * 0.5, 220, size=44, bg='#0B1324', fg='#FFFFFF', accent=ORANGE)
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
