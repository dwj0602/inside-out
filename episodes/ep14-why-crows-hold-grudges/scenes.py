# FILE: scenes.py
import math
import skia
from engine import *
from scenekit import *


def scene_intro(C):
    def draw(c, t):
        bp = C.beat_pulse(t)
        sky_atmo_bg(c, t, alt_km=2.0 + t * 0.5)
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.0 + 0.05 * math.sin(t * 2.0))
        # Draw dynamic crow silhouette / animated creature
        rrect(c, W * 0.45, H * 0.35, W * 0.55, H * 0.65, 40, P(color='#111827'))
        c.restore()
        depth_meter(c, 1680, 180, 620, 17.0, max_m=20.0, label='YEARS', color=ORANGE)
        if t >= C.L(0):
            callout(c, W * 0.5, H * 0.4, W * 0.72, 260, 'MEMORY SPAN', '17 YEARS', color=ORANGE, t_rel=t - C.L(0))
    return draw


def scene_c1(C):
    def shot_lab(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='teal')
        rrect(c, W * 0.35, H * 0.3, W * 0.65, H * 0.7, 24, P(color='#0F172A'))
        scale_bar(c, 1180, 180, 560, clamp(st / 4.0), 'MASK RECOGNITION', '99% ACCURACY', color=ORANGE)
        callout(c, W * 0.5, H * 0.45, W * 0.25, 300, 'CAVEMAN MASK', 'ANGER TARGET', color=CYAN, t_rel=st)

    def shot_xray(c, t, st):
        bp = C.beat_pulse(t)
        blueprint_grid(c)
        strokes = [
            [(600, 300), (1320, 300), (1320, 800), (600, 800), (600, 300)],
            [(700, 400), (900, 400), (900, 600), (700, 600), (700, 400)],
            [(1000, 400), (1200, 400), (1200, 600), (1000, 600), (1000, 400)]
        ]
        blueprint(c, strokes, t, C.beats, start=C.L(1) + 1.5, color=WHITE, width=4)
        callout(c, W * 0.5, H * 0.35, W * 0.75, 250, 'NEURAL MAPPING', 'ACTIVE', color=ORANGE, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='indigo')
        rrect(c, W * 0.3, H * 0.25, W * 0.7, H * 0.75, 30, P(color='#1E1B4B'))
        callout(c, W * 0.5, H * 0.5, W * 0.75, 290, 'GRUDGE HOLD', '17 YEARS', color=ORANGE, t_rel=st)

    shots = [
        (0.0, shot_lab),
        (C.cut(4), shot_xray),
        (C.cut(9), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c2(C):
    def shot_main(c, t, st):
        bp = C.beat_pulse(t)
        earth_strata_bg(c, t)
        rrect(c, W * 0.3, H * 0.3, W * 0.7, H * 0.7, 24, P(color='#090D16'))
        scale_bar(c, 1180, 180, 560, clamp(st / 5.0), 'NIDOPALLIUM', 'HIGH DENSITY', color=ORANGE)
        callout(c, W * 0.5, H * 0.45, W * 0.25, 300, 'FOREBRAIN', 'COMPLEX', color=CYAN, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        earth_strata_bg(c, t)
        rrect(c, W * 0.3, H * 0.25, W * 0.7, H * 0.75, 30, P(color='#090D16'))
        callout(c, W * 0.5, H * 0.5, W * 0.75, 290, 'NEURON COUNT', '1.5 BILLION', color=ORANGE, t_rel=st)

    shots = [
        (0.0, shot_main),
        (C.cut(7), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c3(C):
    def shot_main(c, t, st):
        bp = C.beat_pulse(t)
        sky_atmo_bg(c, t, alt_km=5.0)
        rrect(c, W * 0.3, H * 0.3, W * 0.7, H * 0.7, 24, P(color='#090D16'))
        scale_bar(c, 1180, 180, 560, clamp(st / 5.0), 'MOBBING CALL', '95 dB', color=ORANGE)
        callout(c, W * 0.5, H * 0.45, W * 0.25, 300, 'SOCIAL TRANSMISSION', 'ACTIVE', color=CYAN, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        sky_atmo_bg(c, t, alt_km=8.0)
        rrect(c, W * 0.3, H * 0.25, W * 0.7, H * 0.75, 30, P(color='#090D16'))
        callout(c, W * 0.5, H * 0.5, W * 0.75, 290, 'FLOCK WARNING', 'INSTANT', color=ORANGE, t_rel=st)

    shots = [
        (0.0, shot_main),
        (C.cut(7), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c4(C):
    def shot_main(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='indigo')
        rrect(c, W * 0.3, H * 0.3, W * 0.7, H * 0.7, 24, P(color='#090D16'))
        scale_bar(c, 1180, 180, 560, clamp(st / 5.0), 'FACIAL BLINDNESS', 'INVERTED', color=ORANGE)
        callout(c, W * 0.5, H * 0.45, W * 0.25, 300, 'TEST ACTIVE', 'RUNNING', color=CYAN, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='indigo')
        rrect(c, W * 0.3, H * 0.25, W * 0.7, H * 0.75, 30, P(color='#090D16'))
        callout(c, W * 0.5, H * 0.5, W * 0.75, 290, 'RECOGNITION', 'MATCHED', color=ORANGE, t_rel=st)

    shots = [
        (0.0, shot_main),
        (C.cut(7), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c5(C):
    def shot_main(c, t, st):
        bp = C.beat_pulse(t)
        earth_strata_bg(c, t)
        rrect(c, W * 0.3, H * 0.3, W * 0.7, H * 0.7, 24, P(color='#090D16'))
        scale_bar(c, 1180, 180, 560, clamp(st / 5.0), 'TERRITORY', '10 SQ KM', color=ORANGE)
        callout(c, W * 0.5, H * 0.45, W * 0.25, 300, 'CITY BLOCKS', 'MAPPED', color=CYAN, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        earth_strata_bg(c, t)
        rrect(c, W * 0.3, H * 0.25, W * 0.7, H * 0.75, 30, P(color='#090D16'))
        callout(c, W * 0.5, H * 0.5, W * 0.75, 290, 'PERIMETER', 'SECURE', color=ORANGE, t_rel=st)

    shots = [
        (0.0, shot_main),
        (C.cut(7), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c6(C):
    def shot_main(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='teal')
        rrect(c, W * 0.3, H * 0.3, W * 0.7, H * 0.7, 24, P(color='#090D16'))
        scale_bar(c, 1180, 180, 560, clamp(st / 5.0), 'BRAIN RATIO', 'EQUIVALENT', color=ORANGE)
        callout(c, W * 0.5, H * 0.45, W * 0.25, 300, 'PRIMATE LEVEL', 'MATCHED', color=CYAN, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='teal')
        rrect(c, W * 0.3, H * 0.25, W * 0.7, H * 0.75, 30, P(color='#090D16'))
        callout(c, W * 0.5, H * 0.5, W * 0.75, 290, 'INTELLIGENCE', 'SUPERIOR', color=ORANGE, t_rel=st)

    shots = [
        (0.0, shot_main),
        (C.cut(7), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c7(C):
    def shot_main(c, t, st):
        bp = C.beat_pulse(t)
        sky_atmo_bg(c, t, alt_km=15.0)
        rrect(c, W * 0.3, H * 0.3, W * 0.7, H * 0.7, 24, P(color='#090D16'))
        scale_bar(c, 1180, 180, 560, clamp(st / 5.0), 'GLOBAL NETWORK', 'SYNCED', color=ORANGE)
        callout(c, W * 0.5, H * 0.45, W * 0.25, 300, 'DATA SHARING', 'ACTIVE', color=CYAN, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        sky_atmo_bg(c, t, alt_km=20.0)
        rrect(c, W * 0.3, H * 0.25, W * 0.7, H * 0.75, 30, P(color='#090D16'))
        callout(c, W * 0.5, H * 0.5, W * 0.75, 290, 'DATABASE', 'GLOBAL', color=ORANGE, t_rel=st)

    shots = [
        (0.0, shot_main),
        (C.cut(7), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c8(C):
    def shot_main(c, t, st):
        bp = C.beat_pulse(t)
        earth_strata_bg(c, t)
        rrect(c, W * 0.3, H * 0.3, W * 0.7, H * 0.7, 24, P(color='#090D16'))
        scale_bar(c, 1180, 180, 560, clamp(st / 5.0), 'ROOFTOP WATCH', '24/7', color=ORANGE)
        callout(c, W * 0.5, H * 0.45, W * 0.25, 300, 'EVALUATION', 'CONSTANT', color=CYAN, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        earth_strata_bg(c, t)
        rrect(c, W * 0.3, H * 0.25, W * 0.7, H * 0.75, 30, P(color='#090D16'))
        callout(c, W * 0.5, H * 0.5, W * 0.75, 290, 'THE WATCHERS', 'AWARE', color=ORANGE, t_rel=st)

    shots = [
        (0.0, shot_main),
        (C.cut(7), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_outro(C):
    def draw(c, t):
        bp = C.beat_pulse(t)
        sky_atmo_bg(c, t, alt_km=12.0 + t * 2.0)
        pill(c, 'NEXT: SPACE SURVIVORS ->', W * 0.5, 220, size=44, bg='#0B1324', fg='#FFFFFF', accent=ORANGE)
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
