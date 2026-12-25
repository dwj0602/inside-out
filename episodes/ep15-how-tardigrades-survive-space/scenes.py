# FILE: scenes.py
import math
import skia
from engine import *
from scenekit import *


def scene_intro(C):
    def draw(c, t):
        bp = C.beat_pulse(t)
        sky_atmo_bg(c, t, alt_km=200.0 + math.sin(t * 2.0) * 10.0)
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.0 + 0.08 * math.sin(t * 3.0))
        # Draw space rocket / capsule environment for the tardigrade space test
        rocket_f9(c, W * 0.5, H * 0.65, 300, flame=0.8, t=t)
        capsule(c, W * 0.5, H * 0.35, s=1.2, rot=math.sin(t * 2.0) * 0.1, heat=True)
        c.restore()
        depth_meter(c, 1680, 180, 620, 200.0 + t * 50.0, max_m=1000.0, label='ALTITUDE', color=CYAN)
        if t >= C.L(0):
            callout(c, W * 0.5, H * 0.45, W * 0.72, 260, 'SPACE VACUUM', '10 DAYS EXPOSED', color=YEL, t_rel=t - C.L(0))
    return draw


def scene_c1(C):
    def shot_surface(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='teal')
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.0 + 0.05 * math.sin(st * 1.5))
        # Draw stylized tardigrade cutaway
        rrect(c, W * 0.35, H * 0.35, W * 0.65, H * 0.65, 40, P(color='#34D399', a=0.85))
        c.restore()
        scale_bar(c, 1180, 180, 560, clamp(st / 6.0), 'DEHYDRATION', '99% WATER LOST', color=YEL)
        callout(c, W * 0.5, H * 0.4, W * 0.25, 300, 'TUN STATE', 'CRYPTOBIOSIS', color='#38BDF8', t_rel=st)

    def shot_lab(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='indigo')
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.1 + 0.04 * math.cos(st * 2.0))
        rrect(c, W * 0.3, H * 0.3, W * 0.7, H * 0.7, 50, P(color='#A855F7', a=0.85))
        c.restore()
        pressure_gauge(c, 1620, 420, 140, 50.0 + st * 45.0, max_atm=1000.0, label='METABOLISM')
        callout(c, W * 0.5, H * 0.5, W * 0.75, 250, 'TREHALOSE GLASS', 'ZERO ACTIVITY', color=YEL, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='coral')
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.2 + 0.06 * math.sin(st * 2.5))
        rrect(c, W * 0.25, H * 0.25, W * 0.75, H * 0.75, 60, P(color='#FF6B57', a=0.9))
        c.restore()
        callout(c, W * 0.5, H * 0.45, W * 0.75, 290, 'EXTREME SURVIVAL', 'MICROSCOPIC PELLET', color=YEL, t_rel=st)

    shots = [
        (0.0, shot_surface),
        (C.cut(4), shot_lab),
        (C.cut(8), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c2(C):
    def shot_orbit(c, t, st):
        bp = C.beat_pulse(t)
        sky_atmo_bg(c, t, alt_km=300.0 + st * 20.0)
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.0 + 0.05 * math.sin(st * 1.8))
        iss(c, W * 0.5 + math.sin(st * 1.2) * 50, H * 0.5, s=1.4, rot=st * 0.2)
        c.restore()
        depth_meter(c, 1680, 180, 620, 300.0 + st * 50.0, max_m=500.0, label='ORBIT KM', color=CYAN)
        callout(c, W * 0.5, H * 0.4, W * 0.25, 300, 'FOTON-M3', 'OPEN SPACE', color=YEL, t_rel=st)

    def shot_vacuum(c, t, st):
        bp = C.beat_pulse(t)
        sky_atmo_bg(c, t, alt_km=350.0 + st * 25.0)
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.1 + 0.04 * math.cos(st * 1.6))
        capsule(c, W * 0.5, H * 0.5, s=1.5, rot=st * 0.1, heat=True)
        c.restore()
        pressure_gauge(c, 1620, 420, 140, st * 100.0, max_atm=1000.0, label='RADIATION')
        callout(c, W * 0.5, H * 0.5, W * 0.75, 250, 'SOLAR WINDS', 'UV FLUX PASSED', color=YEL, t_rel=st)

    shots = [
        (0.0, shot_orbit),
        (C.cut(6), shot_vacuum),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c3(C):
    def shot_dna(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='teal')
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.0 + 0.07 * math.sin(st * 2.2))
        rrect(c, W * 0.3, H * 0.3, W * 0.7, H * 0.7, 45, P(color='#22D3EE', a=0.85))
        c.restore()
        scale_bar(c, 1180, 180, 560, clamp(st / 5.0), 'DSUP SHIELD', '40% LESS BREAKS', color=YEL)
        callout(c, W * 0.5, H * 0.4, W * 0.25, 300, 'PROTEIN ARMOR', 'DNA WRAPPED', color='#38BDF8', t_rel=st)

    def shot_shield(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='indigo')
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.1 + 0.06 * math.cos(st * 2.0))
        rrect(c, W * 0.25, H * 0.25, W * 0.75, H * 0.75, 50, P(color='#6366F1', a=0.9))
        c.restore()
        pressure_gauge(c, 1620, 420, 140, 200.0 + st * 80.0, max_atm=1000.0, label='X-RAY BLOCK')
        callout(c, W * 0.5, H * 0.5, W * 0.75, 250, 'FORCE FIELD', 'CHROMATIN WRAP', color=YEL, t_rel=st)

    shots = [
        (0.0, shot_dna),
        (C.cut(6), shot_shield),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c4(C):
    def shot_moss(c, t, st):
        bp = C.beat_pulse(t)
        earth_strata_bg(c, t)
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.0 + 0.05 * math.sin(st * 1.4))
        rrect(c, W * 0.3, H * 0.3, W * 0.7, H * 0.7, 40, P(color='#A3E635', a=0.85))
        c.restore()
        scale_bar(c, 1180, 180, 560, clamp(st / 6.0), 'ANTARCTICA', '30.5 YEARS', color=YEL)
        callout(c, W * 0.5, H * 0.4, W * 0.25, 300, 'FROZEN MOSS', '1984 SAMPLE', color='#38BDF8', t_rel=st)

    def shot_revival(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='emerald')
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.1 + 0.05 * math.cos(st * 1.8))
        rrect(c, W * 0.25, H * 0.25, W * 0.75, H * 0.75, 55, P(color='#34D399', a=0.9))
        c.restore()
        pressure_gauge(c, 1620, 420, 140, 400.0 + st * 50.0, max_atm=1000.0, label='REVIVAL RATE')
        callout(c, W * 0.5, H * 0.5, W * 0.75, 250, 'SUCCESSFUL HATCH', 'WALKING AGAIN', color=YEL, t_rel=st)

    shots = [
        (0.0, shot_moss),
        (C.cut(6), shot_revival),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c5(C):
    def shot_biotech(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='teal')
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.0 + 0.06 * math.sin(st * 2.0))
        rrect(c, W * 0.3, H * 0.3, W * 0.7, H * 0.7, 45, P(color='#14B8A6', a=0.85))
        c.restore()
        scale_bar(c, 1180, 180, 560, clamp(st / 5.0), 'VACCINE STABILITY', 'NO FRIDGE', color=YEL)
        callout(c, W * 0.5, H * 0.4, W * 0.25, 300, 'TDP PROTEINS', 'DRY PRESERVATION', color='#38BDF8', t_rel=st)

    def shot_medicine(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='coral')
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.1 + 0.05 * math.cos(st * 2.2))
        rrect(c, W * 0.25, H * 0.25, W * 0.75, H * 0.75, 50, P(color='#FF8A1F', a=0.9))
        c.restore()
        pressure_gauge(c, 1620, 420, 140, 500.0 + st * 60.0, max_atm=1000.0, label='THERAPY')
        callout(c, W * 0.5, H * 0.5, W * 0.75, 250, 'HUMAN CELLS', 'HEAT RESILIENT', color=YEL, t_rel=st)

    shots = [
        (0.0, shot_biotech),
        (C.cut(6), shot_medicine),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c6(C):
    def shot_antioxidant(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='indigo')
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.0 + 0.06 * math.sin(st * 1.9))
        rrect(c, W * 0.3, H * 0.3, W * 0.7, H * 0.7, 45, P(color='#A855F7', a=0.85))
        c.restore()
        scale_bar(c, 1180, 180, 560, clamp(st / 5.0), 'ROS FLUSH', '100% NEUTRALIZED', color=YEL)
        callout(c, W * 0.5, H * 0.4, W * 0.25, 300, 'ENZYMES', 'FREE RADICALS', color='#38BDF8', t_rel=st)

    def shot_engine(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='teal')
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.1 + 0.05 * math.cos(st * 2.1))
        rrect(c, W * 0.25, H * 0.25, W * 0.75, H * 0.75, 50, P(color='#38BDF8', a=0.9))
        c.restore()
        pressure_gauge(c, 1620, 420, 140, 300.0 + st * 70.0, max_atm=1000.0, label='DEFENSE')
        callout(c, W * 0.5, H * 0.5, W * 0.75, 250, 'CELLULAR ARMOR', 'FLUID PURGE', color=YEL, t_rel=st)

    shots = [
        (0.0, shot_antioxidant),
        (C.cut(6), shot_engine),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c7(C):
    def shot_repair(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='emerald')
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.0 + 0.07 * math.sin(st * 2.3))
        rrect(c, W * 0.3, H * 0.3, W * 0.7, H * 0.7, 45, P(color='#22C55E', a=0.85))
        c.restore()
        scale_bar(c, 1180, 180, 560, clamp(st / 5.0), 'DNA LIGASE', 'INSTANT STITCH', color=YEL)
        callout(c, W * 0.5, H * 0.4, W * 0.25, 300, 'QUICK STITCH', 'GENE RESCUE', color='#38BDF8', t_rel=st)

    def shot_stitch(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='teal')
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.1 + 0.05 * math.cos(st * 1.7))
        rrect(c, W * 0.25, H * 0.25, W * 0.75, H * 0.75, 50, P(color='#14B8A6', a=0.9))
        c.restore()
        pressure_gauge(c, 1620, 420, 140, 600.0 + st * 40.0, max_atm=1000.0, label='REBUILD')
        callout(c, W * 0.5, H * 0.5, W * 0.75, 250, 'REHYDRATION', 'FULL REPAIR', color=YEL, t_rel=st)

    shots = [
        (0.0, shot_repair),
        (C.cut(6), shot_stitch),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c8(C):
    def shot_impact(c, t, st):
        bp = C.beat_pulse(t)
        earth_strata_bg(c, t)
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.0 + 0.08 * math.sin(st * 2.5))
        rrect(c, W * 0.3, H * 0.3, W * 0.7, H * 0.7, 45, P(color='#FF4D5A', a=0.85))
        c.restore()
        scale_bar(c, 1180, 180, 560, clamp(st / 5.0), 'IMPACT SPEED', '3 KM/S LIMIT', color=YEL)
        callout(c, W * 0.5, H * 0.4, W * 0.25, 300, 'ASTEROID TEST', 'MAX THRESHOLD', color='#38BDF8', t_rel=st)

    def shot_limit(c, t, st):
        bp = C.beat_pulse(t)
        earth_strata_bg(c, t)
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.1 + 0.06 * math.cos(st * 2.0))
        rrect(c, W * 0.25, H * 0.25, W * 0.75, H * 0.75, 50, P(color='#FF8A1F', a=0.9))
        c.restore()
        pressure_gauge(c, 1620, 420, 140, 700.0 + st * 50.0, max_atm=1000.0, label='FORCE LIMIT')
        callout(c, W * 0.5, H * 0.5, W * 0.75, 250, 'PLANETARY CAP', 'EXTREME SHOCK', color=YEL, t_rel=st)

    shots = [
        (0.0, shot_impact),
        (C.cut(6), shot_limit),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_outro(C):
    def draw(c, t):
        bp = C.beat_pulse(t)
        sky_atmo_bg(c, t, alt_km=15.0 + t * 3.0)
        draw_plane_globe(c, W * 0.5, H * 0.5, s=1.35, t=t, beat=bp)
        pill(c, 'NEXT MYSTERY ->', W * 0.5, 220, size=44, bg='#0B1324', fg='#FFFFFF', accent=YEL)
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
