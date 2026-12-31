# FILE: scenes.py
import math
import skia
from engine import *
from scenekit import *


def scene_intro(C):
    def draw(c, t):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='amber')
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.0 + 0.04 * math.sin(t * 1.5))
        rrect(c, W * 0.35, H * 0.3, W * 0.65, H * 0.75, 40, P(color='#D4A373', a=0.9))
        rrect(c, W * 0.38, H * 0.33, W * 0.62, H * 0.72, 30, P(color='#FAEDCD', a=0.95))
        c.restore()
        scale_bar(c, 1400, 180, 420, 0.99, 'AGE', '3,000 YEARS', color=GOLD)
        if t >= C.L(0):
            callout(c, W * 0.5, H * 0.4, W * 0.7, 260, 'PHARAOH VAULT', 'PERFECTLY EDIBLE', color=GOLD, t_rel=t - C.L(0))
    return draw


def scene_c1(C):
    def shot_tomb(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='amber')
        rrect(c, W * 0.35, H * 0.25, W * 0.65, H * 0.8, 30, P(color='#BC6C25', a=0.9))
        scale_bar(c, 1200, 180, 520, clamp(st / 5.0), 'SEALED VAULT', '3,000 YRS', color=GOLD)
        callout(c, W * 0.5, H * 0.45, W * 0.25, 280, 'ROYAL TOMB', 'ALABASTER JARS', color=WHITE, t_rel=st)

    def shot_jar(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='teal')
        rrect(c, W * 0.4, H * 0.2, W * 0.6, H * 0.8, 50, P(color='#E9C46A', a=0.95))
        depth_meter(c, 1650, 180, 620, 3000.0, max_m=5000.0, label='YEARS', color=GOLD)
        callout(c, W * 0.5, H * 0.5, W * 0.75, 280, 'MICROBIAL SPORES', 'ZERO GROWTH', color=MINT, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='indigo')
        rrect(c, W * 0.3, H * 0.2, W * 0.7, H * 0.8, 40, P(color='#F4A261', a=0.95))
        callout(c, W * 0.5, H * 0.4, W * 0.75, 280, 'TIMELESS FOOD', 'ANCIENT CHEMISTRY', color=GOLD, t_rel=st)

    shots = [
        (0.0, shot_tomb),
        (C.cut(5), shot_jar),
        (C.cut(10), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c2(C):
    def shot_nectar(c, t, st):
        bp = C.beat_pulse(t)
        sky_atmo_bg(c, t, alt_km=2.0)
        scale_bar(c, 1200, 180, 520, 0.8, 'WATER CONTENT', '80% WET', color=CYAN)
        callout(c, W * 0.5, H * 0.45, W * 0.25, 280, 'FLORAL NECTAR', 'HIGH MOISTURE', color=SKY, t_rel=st)

    def shot_evap(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='amber')
        scale_bar(c, 1200, 180, 520, clamp(st / 5.0), 'EVAPORATION', 'FANNING BEES', color=GOLD)
        callout(c, W * 0.5, H * 0.5, W * 0.75, 280, 'WING FANNING', 'DRIVES OUT WATER', color=AMBER, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='teal')
        scale_bar(c, 1200, 180, 520, 0.17, 'FINAL RATIO', '< 18% WATER', color=GREEN)
        callout(c, W * 0.5, H * 0.4, W * 0.75, 280, 'OSMOTIC PRESSURE', 'DEHYDRATES GERMS', color=MINT, t_rel=st)

    shots = [
        (0.0, shot_nectar),
        (C.cut(5), shot_evap),
        (C.cut(10), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c3(C):
    def shot_glands(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='teal')
        scale_bar(c, 1200, 180, 520, clamp(st / 4.0), 'ENZYME ADDITION', 'ACTIVE', color=TEAL)
        callout(c, W * 0.5, H * 0.45, W * 0.25, 280, 'HYPOPHARYNGEAL', 'GLAND SECRETION', color=MINT, t_rel=st)

    def shot_reaction(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='indigo')
        scale_bar(c, 1200, 180, 520, 0.9, 'GLUCOSE-OXIDASE', 'SPLITTING', color=INDIGO)
        callout(c, W * 0.5, H * 0.5, W * 0.75, 280, 'GLUCOSE', 'TO GLUCONIC ACID', color=PURPLE, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='coral')
        scale_bar(c, 1200, 180, 520, 1.0, 'DEFENSE', 'H2O2 PRODUCED', color=CORAL)
        callout(c, W * 0.5, H * 0.4, W * 0.75, 280, 'HYDROGEN PEROXIDE', 'NATURAL ANTISEPTIC', color=RED, t_rel=st)

    shots = [
        (0.0, shot_glands),
        (C.cut(5), shot_reaction),
        (C.cut(10), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c4(C):
    def shot_acid(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='coral')
        scale_bar(c, 1200, 180, 520, 0.39, 'PH LEVEL', 'pH 3.9', color=RED)
        callout(c, W * 0.5, H * 0.45, W * 0.25, 280, 'ACIDITY BARRIER', 'HARSH TO BACTERIA', color=CORAL, t_rel=st)

    def shot_scale(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='amber')
        scale_bar(c, 1200, 180, 520, clamp(st / 5.0), 'GROWTH STOP', 'ZERO SURVIVAL', color=GOLD)
        callout(c, W * 0.5, H * 0.5, W * 0.75, 280, 'PATHOGENS CANNOT', 'SURVIVE ACID', color=YEL, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='teal')
        scale_bar(c, 1200, 180, 520, 1.0, 'SHIELD', 'ACTIVE', color=MINT)
        callout(c, W * 0.5, H * 0.4, W * 0.75, 280, 'CHEMICAL LOCKDOWN', 'COMPLETE PROTECTION', color=GREEN, t_rel=st)

    shots = [
        (0.0, shot_acid),
        (C.cut(5), shot_scale),
        (C.cut(10), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c5(C):
    def shot_sponge(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='teal')
        scale_bar(c, 1200, 180, 520, clamp(st / 5.0), 'HYGROSCOPIC', 'ABSORBS AIR', color=CYAN)
        callout(c, W * 0.5, H * 0.45, W * 0.25, 280, 'WATER SPONGE', 'PULLS HUMIDITY', color=SKY, t_rel=st)

    def shot_seal(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='amber')
        scale_bar(c, 1200, 180, 520, 0.9, 'CONTAINMENT', 'SEALED', color=GOLD)
        callout(c, W * 0.5, H * 0.5, W * 0.75, 280, 'MUST STAY SEALED', 'OR DILUTES', color=AMBER, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='indigo')
        scale_bar(c, 1200, 180, 520, 1.0, 'BALANCE', 'PROTECTED', color=INDIGO)
        callout(c, W * 0.5, H * 0.4, W * 0.75, 280, 'AIRTIGHT WAX', 'PREVENTS SPOILAGE', color=PURPLE, t_rel=st)

    shots = [
        (0.0, shot_sponge),
        (C.cut(5), shot_seal),
        (C.cut(10), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c6(C):
    def shot_crystals(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='amber')
        scale_bar(c, 1200, 180, 520, clamp(st / 5.0), 'CRYSTALLIZATION', 'FORMING', color=GOLD)
        callout(c, W * 0.5, H * 0.45, W * 0.25, 280, 'GLUCOSE SEEDING', 'TURNS CLOUDY', color=YEL, t_rel=st)

    def shot_solid(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='teal')
        scale_bar(c, 1200, 180, 520, 0.95, 'MATRIX', 'SOLID', color=MINT)
        callout(c, W * 0.5, H * 0.5, W * 0.75, 280, 'PHYSICAL CHANGE', 'NOT SPOILED', color=GREEN, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='indigo')
        scale_bar(c, 1200, 180, 520, 1.0, 'TIMELESS', 'STABLE', color=INDIGO)
        callout(c, W * 0.5, H * 0.4, W * 0.75, 280, 'GENTLE WARMTH', 'RESTORES LIQUID', color=PURPLE, t_rel=st)

    shots = [
        (0.0, shot_crystals),
        (C.cut(5), shot_solid),
        (C.cut(10), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c7(C):
    def shot_bees(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='amber')
        scale_bar(c, 1200, 180, 520, clamp(st / 5.0), 'HIVE ENGINEERING', 'PRECISE', color=GOLD)
        callout(c, W * 0.5, H * 0.45, W * 0.25, 280, 'WORKER BEES', 'MASTER BUILDERS', color=YEL, t_rel=st)

    def shot_vault(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='teal')
        scale_bar(c, 1200, 180, 520, 0.9, 'CAPPINGS', 'AIRTIGHT', color=MINT)
        callout(c, W * 0.5, H * 0.5, W * 0.75, 280, 'BEESWAX SEALS', 'LOCK OUT AIR', color=GREEN, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='indigo')
        scale_bar(c, 1200, 180, 520, 1.0, 'VAULT', 'SECURE', color=INDIGO)
        callout(c, W * 0.5, H * 0.4, W * 0.75, 280, 'PERFECT PRESERVATION', 'MILLENNIA SAFE', color=PURPLE, t_rel=st)

    shots = [
        (0.0, shot_bees),
        (C.cut(5), shot_vault),
        (C.cut(10), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c8(C):
    def shot_eternal(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='amber')
        scale_bar(c, 1200, 180, 520, 1.0, 'EXPIRATION', 'NEVER', color=GOLD)
        callout(c, W * 0.5, H * 0.45, W * 0.25, 280, 'THE ONLY FOOD', 'THAT NEVER EXPIRES', color=YEL, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='teal')
        scale_bar(c, 1200, 180, 520, 1.0, 'NATURE', 'TIMELESS', color=MINT)
        callout(c, W * 0.5, H * 0.4, W * 0.75, 280, 'EVOLUTIONARY TRIUMPH', 'AGELESS CHEMISTRY', color=GREEN, t_rel=st)

    shots = [
        (0.0, shot_eternal),
        (C.cut(5), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_outro(C):
    def draw(c, t):
        bp = C.beat_pulse(t)
        sky_atmo_bg(c, t, alt_km=10.0 + t * 2.0)
        pill(c, 'NEXT: INSIDE THE BEEHIVE ->', W * 0.5, 220, size=44, bg='#0B1324', fg='#FFFFFF', accent=GOLD)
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
