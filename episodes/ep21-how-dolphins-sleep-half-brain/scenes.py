# FILE: scenes.py
import math
import skia
from engine import *
from scenekit import *
from sciencekit import *


def scene_intro(C):
    def draw(c, t):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=40.0 + t * 25.0)
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.0 + 0.05 * math.sin(t * 1.5))
        draw_orca(c, W * 0.52, H * 0.52, s=1.35, t=t, xray=0.85, beat=bp)
        c.restore()
        depth_meter(c, 1680, 180, 620, 40.0 + t * 25.0, max_m=500.0, label='DEPTH')
        if t >= C.L(0):
            callout(c, W * 0.55, H * 0.42, W * 0.72, 260, 'UNIHEMISPHERIC', '1 EYE OPEN', color=ORANGE, t_rel=t - C.L(0))
    return draw


def scene_c1(C):
    def shot_rest(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=50.0 + st * 10.0)
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.0 + 0.03 * clamp(st / 5.0))
        draw_orca(c, W * 0.5, H * 0.52, s=1.4, t=t, xray=0.4 + 0.5 * clamp(st / 3.0), beat=bp)
        c.restore()
        scale_bar(c, 1180, 180, 560, clamp(st / 4.0), 'BRAIN ACTIVITY', '50% REST', color=ORANGE)
        callout(c, W * 0.48, H * 0.46, W * 0.24, 300, 'LEFT CORTEX', 'SLOW WAVES', color=CYAN, t_rel=st)

    def shot_active(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='teal')
        draw_submarine_cutaway(c, W * 0.48, H * 0.52, s=1.35, t=t, pressure_norm=clamp(st / 5.0), xray=0.9, beat=bp)
        pressure_gauge(c, 1620, 420, 140, 50.0 + st * 40.0, max_atm=500.0, label='AWAKE')
        callout(c, W * 0.48, H * 0.50, W * 0.72, 250, 'RIGHT HEMISPHERE', 'FULLY ALERT', color=ORANGE, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=120.0)
        draw_orca(c, W * 0.50, H * 0.50, s=1.45, t=t, xray=0.95, beat=bp)
        callout(c, W * 0.52, H * 0.44, W * 0.75, 290, 'SURVIVAL STATE', 'ZERO UNCONSCIOUSNESS', color=GOLD, t_rel=st)

    shots = [
        (0.0, shot_rest),
        (C.cut(5), shot_active),
        (C.cut(10), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c2(C):
    def shot_pod(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=80.0 + st * 15.0)
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.0 + 0.04 * clamp(st / 5.0))
        draw_orca(c, W * 0.48, H * 0.52, s=1.35, t=t, xray=0.8, beat=bp)
        c.restore()
        scale_bar(c, 1180, 180, 560, clamp(st / 4.0), 'POD FORMATION', 'PERIMETER SCAN', color=ORANGE)
        callout(c, W * 0.48, H * 0.46, W * 0.24, 300, 'OPEN EYE', 'OUTWARD FACING', color=SKY, t_rel=st)

    def shot_radar(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='indigo')
        draw_submarine_cutaway(c, W * 0.5, H * 0.5, s=1.35, t=t, xray=0.95, beat=bp)
        pressure_gauge(c, 1620, 420, 140, 80.0 + st * 20.0, max_atm=200.0, label='THREAT')
        callout(c, W * 0.48, H * 0.50, W * 0.72, 250, 'PREDATOR RADAR', 'CONSTANT WATCH', color=RED, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=150.0)
        draw_orca(c, W * 0.50, H * 0.50, s=1.45, t=t, xray=0.9, beat=bp)
        callout(c, W * 0.52, H * 0.44, W * 0.75, 290, 'FLOCK PROTECTION', 'EDGES COVERED', color=GOLD, t_rel=st)

    shots = [
        (0.0, shot_pod),
        (C.cut(5), shot_radar),
        (C.cut(10), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c3(C):
    def shot_valve(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=30.0 + st * 10.0)
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.0 + 0.04 * clamp(st / 5.0))
        draw_whale_cutaway(c, W * 0.5, H * 0.52, s=1.35, t=t, xray=0.85, show_gills=False, beat=bp)
        c.restore()
        scale_bar(c, 1180, 180, 560, clamp(st / 4.0), 'BLOWHOLE SEAL', '100% TIGHT', color=ORANGE)
        callout(c, W * 0.48, H * 0.46, W * 0.24, 300, 'MUSCULAR VALVE', 'ACTIVE COMMAND', color=MINT, t_rel=st)

    def shot_brain(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='teal')
        draw_submarine_cutaway(c, W * 0.48, H * 0.52, s=1.35, t=t, pressure_norm=clamp(st / 5.0), xray=0.9, beat=bp)
        pressure_gauge(c, 1620, 420, 140, 10.0 + st * 10.0, max_atm=100.0, label='OXYGEN')
        callout(c, W * 0.48, H * 0.50, W * 0.72, 250, 'NEURAL TRIGGER', 'SURFACE REFLEX', color=ORANGE, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=60.0)
        draw_whale_cutaway(c, W * 0.50, H * 0.50, s=1.45, t=t, xray=0.95, beat=bp)
        callout(c, W * 0.52, H * 0.44, W * 0.75, 290, 'VOLUNTARY AIR', 'DROWN RISK', color=GOLD, t_rel=st)

    shots = [
        (0.0, shot_valve),
        (C.cut(5), shot_brain),
        (C.cut(10), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c4(C):
    def shot_calf(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=20.0 + st * 5.0)
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.0 + 0.04 * clamp(st / 5.0))
        draw_orca(c, W * 0.5, H * 0.52, s=1.35, t=t, xray=0.8, beat=bp)
        c.restore()
        scale_bar(c, 1180, 180, 560, clamp(st / 4.0), 'VIGIL DURATION', '120 HOURS', color=ORANGE)
        callout(c, W * 0.48, H * 0.46, W * 0.24, 300, 'NEWBORN SWIM', 'ZERO SHUTEYE', color=PINK, t_rel=st)

    def shot_mother(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='coral')
        draw_whale_cutaway(c, W * 0.48, H * 0.52, s=1.35, t=t, xray=0.85, beat=bp)
        pressure_gauge(c, 1620, 420, 140, 120.0, max_atm=120.0, label='HOURS')
        callout(c, W * 0.48, H * 0.50, W * 0.72, 250, 'MOTHER & CALF', 'CONTINUOUS MOTION', color=ORANGE, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=40.0)
        draw_orca(c, W * 0.50, H * 0.50, s=1.45, t=t, xray=0.95, beat=bp)
        callout(c, W * 0.52, H * 0.44, W * 0.75, 290, 'EXTREME ENDURANCE', '5-DAY MARATHON', color=GOLD, t_rel=st)

    shots = [
        (0.0, shot_calf),
        (C.cut(5), shot_mother),
        (C.cut(10), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c5(C):
    def shot_cortex(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='indigo')
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.0 + 0.04 * clamp(st / 5.0))
        draw_submarine_cutaway(c, W * 0.5, H * 0.52, s=1.35, t=t, pressure_norm=clamp(st / 5.0), xray=0.95, beat=bp)
        c.restore()
        scale_bar(c, 1180, 180, 560, clamp(st / 4.0), 'CALLOSUM GAP', 'MISSING BRIDGE', color=ORANGE)
        callout(c, W * 0.48, H * 0.46, W * 0.24, 300, 'CEREBRUM', 'ISOLATED HALVES', color=PURPLE, t_rel=st)

    def shot_waves(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=100.0)
        draw_orca(c, W * 0.48, H * 0.52, s=1.35, t=t, xray=0.9, beat=bp)
        pressure_gauge(c, 1620, 420, 140, 50.0, max_atm=100.0, label='EEG')
        callout(c, W * 0.48, H * 0.50, W * 0.72, 250, 'ASYMMETRIC EEG', 'DELTA VS WAKE', color=ORANGE, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='teal')
        draw_submarine_cutaway(c, W * 0.50, H * 0.50, s=1.45, t=t, pressure_norm=1.0, xray=0.98, beat=bp)
        callout(c, W * 0.52, H * 0.44, W * 0.75, 290, 'NEURAL ARCHITECTURE', 'SEPARATED SPLIT', color=GOLD, t_rel=st)

    shots = [
        (0.0, shot_cortex),
        (C.cut(5), shot_waves),
        (C.cut(10), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c6(C):
    def shot_seal(c, t, st):
        bp = C.beat_pulse(t)
        earth_strata_bg(c, t)
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.0 + 0.04 * clamp(st / 5.0))
        draw_orca(c, W * 0.5, H * 0.52, s=1.35, t=t, xray=0.85, beat=bp)
        c.restore()
        scale_bar(c, 1180, 180, 560, clamp(st / 4.0), 'FUR SEAL SLEEP', 'LAND VS SEA', color=ORANGE)
        callout(c, W * 0.48, H * 0.46, W * 0.24, 300, 'ICE REST', 'TWO HALVES CLOSED', color=SKY, t_rel=st)

    def shot_water(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=40.0)
        draw_orca(c, W * 0.48, H * 0.52, s=1.35, t=t, xray=0.9, beat=bp)
        pressure_gauge(c, 1620, 420, 140, 40.0, max_atm=100.0, label='OCEAN')
        callout(c, W * 0.48, H * 0.50, W * 0.72, 250, 'OPEN WATER', 'SWITCH TO HALF', color=ORANGE, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        earth_strata_bg(c, t)
        draw_orca(c, W * 0.50, H * 0.50, s=1.45, t=t, xray=0.95, beat=bp)
        callout(c, W * 0.52, H * 0.44, W * 0.75, 290, 'AMPHIBIOUS SWITCH', 'FLEXIBLE BRAIN', color=GOLD, t_rel=st)

    shots = [
        (0.0, shot_seal),
        (C.cut(5), shot_water),
        (C.cut(10), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c7(C):
    def shot_waste(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='indigo')
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.0 + 0.04 * clamp(st / 5.0))
        draw_submarine_cutaway(c, W * 0.5, H * 0.52, s=1.35, t=t, pressure_norm=clamp(st / 5.0), xray=0.9, beat=bp)
        c.restore()
        scale_bar(c, 1180, 180, 560, clamp(st / 4.0), 'GLYPHATIC SYSTEM', 'WASTE BUILDUP', color=ORANGE)
        callout(c, W * 0.48, H * 0.46, W * 0.24, 300, 'METABOLIC TOXINS', 'UNKNOWN CLEARANCE', color=RED, t_rel=st)

    def shot_mystery(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=300.0)
        draw_whale_cutaway(c, W * 0.48, H * 0.52, s=1.35, t=t, xray=0.95, beat=bp)
        pressure_gauge(c, 1620, 420, 140, 300.0, max_atm=1000.0, label='FLUID')
        callout(c, W * 0.48, H * 0.50, W * 0.72, 250, 'DEEP MYSTERY', 'UNMAPPED PATHWAY', color=ORANGE, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='teal')
        draw_submarine_cutaway(c, W * 0.50, H * 0.50, s=1.45, t=t, pressure_norm=1.0, xray=0.98, beat=bp)
        callout(c, W * 0.52, H * 0.44, W * 0.75, 290, 'NEUROLOGY GAP', 'ACTIVE RESEARCH', color=GOLD, t_rel=st)

    shots = [
        (0.0, shot_waste),
        (C.cut(5), shot_mystery),
        (C.cut(10), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c8(C):
    def shot_ancestor(c, t, st):
        bp = C.beat_pulse(t)
        earth_strata_bg(c, t)
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.0 + 0.04 * clamp(st / 5.0))
        draw_plane_globe(c, W * 0.5, H * 0.52, s=1.35, t=t, beat=bp)
        c.restore()
        scale_bar(c, 1180, 180, 560, clamp(st / 4.0), 'TETHYS SEA', '50M YEARS', color=ORANGE)
        callout(c, W * 0.48, H * 0.46, W * 0.24, 300, 'LAND WALKERS', 'OCEAN RETURN', color=AMBER, t_rel=st)

    def shot_adapt(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=100.0)
        draw_orca(c, W * 0.48, H * 0.52, s=1.35, t=t, xray=0.9, beat=bp)
        pressure_gauge(c, 1620, 420, 140, 50.0, max_atm=100.0, label='EVOLUTION')
        callout(c, W * 0.48, H * 0.50, W * 0.72, 250, 'BRAIN EVOLUTION', 'ULTIMATE DESIGN', color=ORANGE, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=150.0)
        draw_orca(c, W * 0.50, H * 0.50, s=1.45, t=t, xray=0.98, beat=bp)
        callout(c, W * 0.52, H * 0.44, W * 0.75, 290, 'MASTERY OF SLEEP', 'SURVIVAL WIN', color=GOLD, t_rel=st)

    shots = [
        (0.0, shot_ancestor),
        (C.cut(5), shot_adapt),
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
