# FILE: scenes.py
import math
import skia
from engine import *
from scenekit import *


def scene_intro(C):
    def draw(c, t):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=15.0 + t * 25.0)
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.0 + 0.05 * math.sin(t * 1.5))
        draw_orca(c, W * 0.5 + math.sin(t * 2.0) * 30, H * 0.48, s=1.3, t=t, xray=0.2, beat=bp)
        c.restore()
        depth_meter(c, 1680, 150, 520, 15.0 + t * 25.0, max_m=500.0, label='DEPTH')
        if t >= C.L(0):
            callout(c, W * 0.5, H * 0.32, W * 0.72, 180, 'WILD GIFT', 'STINGRAY', color=YEL, t_rel=t - C.L(0))
    return draw


def scene_c1(C):
    def shot_surface(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=20.0 + st * 10.0)
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.0 + 0.04 * clamp(st / 6.0))
        draw_orca(c, W * 0.5, H * 0.48, s=1.3, t=t, xray=0.3 + 0.5 * clamp(st / 4.0), beat=bp)
        c.restore()
        scale_bar(c, 1180, 150, 560, clamp(st / 4.0), 'DOCUMENTS', '34 CASES', color=YEL)
        callout(c, W * 0.5, H * 0.30, W * 0.25, 220, 'PACIFIC PODS', 'OFFERING RAYS', color='#38BDF8', t_rel=st)

    def shot_lab(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='teal')
        draw_submarine_cutaway(c, W * 0.48, H * 0.5, s=1.3, t=t, pressure_norm=clamp(st / 5.0), xray=0.9, beat=bp)
        pressure_gauge(c, 1620, 380, 130, 80.0 + st * 70.0, max_atm=1100.0, label='PRESSURE')
        callout(c, W * 0.5, H * 0.30, W * 0.72, 210, 'OBSERVATION', 'HUMAN CONTACT', color=YEL, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=400.0)
        draw_octopus(c, W * 0.5, H * 0.5, s=1.4, t=t, punch=clamp(st / 1.5), xray=0.85, beat=bp)
        callout(c, W * 0.5, H * 0.30, W * 0.75, 210, 'BEHAVIOR SHIFT', 'ACTIVE GIFTING', color=YEL, t_rel=st)

    shots = [
        (0.0, shot_surface),
        (C.cut(5), shot_lab),
        (C.cut(10), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c2(C):
    def shot_migration(c, t, st):
        bp = C.beat_pulse(t)
        sky_atmo_bg(c, t, alt_km=8.0 + st * 0.5)
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.0 + 0.03 * clamp(st / 5.0))
        draw_plane_globe(c, W * 0.5, H * 0.48, s=1.3, t=t, beat=bp)
        c.restore()
        callout(c, W * 0.5, H * 0.30, W * 0.75, 210, 'CULTURE', 'POD TRADITIONS', color=YEL, t_rel=st)

    def shot_pod(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=50.0 + st * 10.0)
        draw_orca(c, W * 0.5, H * 0.48, s=1.3, t=t, xray=0.6, beat=bp)
        callout(c, W * 0.5, H * 0.30, W * 0.25, 210, 'TRANSMISSION', 'SOCIAL LEARNING', color=CYAN, t_rel=st)

    shots = [
        (0.0, shot_migration),
        (C.cut(7), shot_pod),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c3(C):
    def shot_school(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=30.0 + st * 15.0)
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.0 + 0.04 * clamp(st / 5.0))
        draw_whale_cutaway(c, W * 0.5, H * 0.48, s=1.3, t=t, xray=0.5, beat=bp)
        c.restore()
        callout(c, W * 0.5, H * 0.30, W * 0.75, 210, 'HUNTING PRACTICE', 'JUVENILE SKILLS', color=YEL, t_rel=st)

    def shot_boat(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='indigo')
        draw_submarine_cutaway(c, W * 0.5, H * 0.48, s=1.3, t=t, pressure_norm=0.3, xray=0.8, beat=bp)
        callout(c, W * 0.5, H * 0.30, W * 0.25, 210, 'SLOW BOATS', 'FLOATING STATIONS', color=MINT, t_rel=st)

    shots = [
        (0.0, shot_school),
        (C.cut(7), shot_boat),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c4(C):
    def shot_brain(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='coral')
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.0 + 0.05 * clamp(st / 6.0))
        draw_orca(c, W * 0.5, H * 0.48, s=1.3, t=t, xray=0.9, beat=bp)
        c.restore()
        callout(c, W * 0.5, H * 0.30, W * 0.75, 210, 'SPINDLE NEURONS', 'HIGH EMPATHY', color=YEL, t_rel=st)

    def shot_mirror(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=100.0)
        draw_octopus(c, W * 0.5, H * 0.48, s=1.3, t=t, punch=0.5, xray=0.9, beat=bp)
        callout(c, W * 0.5, H * 0.30, W * 0.25, 210, 'MIRROR SYSTEM', 'CROSS-SPECIES', color=PINK, t_rel=st)

    shots = [
        (0.0, shot_brain),
        (C.cut(7), shot_mirror),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c5(C):
    def shot_gibraltar(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=40.0 + st * 20.0)
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.0 + 0.04 * clamp(st / 6.0))
        draw_orca(c, W * 0.5, H * 0.48, s=1.3, t=t, xray=0.7, beat=bp)
        c.restore()
        scale_bar(c, 1180, 150, 560, clamp(st / 4.0), 'GIBRALTAR', 'BOAT INTERACTIONS', color=RED)
        callout(c, W * 0.5, H * 0.30, W * 0.75, 210, 'SAILBOAT RAMMING', 'NEW RULES', color=YEL, t_rel=st)

    def shot_shift(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='teal')
        draw_submarine_cutaway(c, W * 0.5, H * 0.48, s=1.3, t=t, pressure_norm=0.6, xray=0.85, beat=bp)
        callout(c, W * 0.5, H * 0.30, W * 0.25, 210, 'BEHAVIOR SHIFT', 'INCREASED RISK', color=AMBER, t_rel=st)

    shots = [
        (0.0, shot_gibraltar),
        (C.cut(7), shot_shift),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c6(C):
    def shot_law(c, t, st):
        bp = C.beat_pulse(t)
        sky_atmo_bg(c, t, alt_km=15.0)
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.0 + 0.03 * clamp(st / 5.0))
        draw_plane_globe(c, W * 0.5, H * 0.48, s=1.3, t=t, beat=bp)
        c.restore()
        callout(c, W * 0.5, H * 0.30, W * 0.75, 210, 'FEDERAL LAW', 'NO FEEDING', color=YEL, t_rel=st)

    def shot_dilemma(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=80.0)
        draw_orca(c, W * 0.5, H * 0.48, s=1.3, t=t, xray=0.4, beat=bp)
        callout(c, W * 0.5, H * 0.30, W * 0.25, 210, 'WILDLIFE PROTECTION', 'RESTRICTIONS', color=CYAN, t_rel=st)

    shots = [
        (0.0, shot_law),
        (C.cut(7), shot_dilemma),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c7(C):
    def shot_code(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=60.0 + st * 10.0)
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.0 + 0.04 * clamp(st / 5.0))
        draw_whale_cutaway(c, W * 0.5, H * 0.48, s=1.3, t=t, xray=0.6, beat=bp)
        c.restore()
        callout(c, W * 0.5, H * 0.30, W * 0.75, 210, 'ACOUSTIC DIALECTS', 'POD VARIATION', color=YEL, t_rel=st)

    def shot_decode(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='indigo')
        draw_submarine_cutaway(c, W * 0.5, H * 0.48, s=1.3, t=t, pressure_norm=0.4, xray=0.9, beat=bp)
        callout(c, W * 0.5, H * 0.30, W * 0.25, 210, 'CLICK PATTERNS', 'COMMUNICATION', color=MINT, t_rel=st)

    shots = [
        (0.0, shot_code),
        (C.cut(7), shot_decode),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c8(C):
    def shot_future(c, t, st):
        bp = C.beat_pulse(t)
        sky_atmo_bg(c, t, alt_km=10.0 + st * 0.5)
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.0 + 0.03 * clamp(st / 5.0))
        draw_plane_globe(c, W * 0.5, H * 0.48, s=1.3, t=t, beat=bp)
        c.restore()
        callout(c, W * 0.5, H * 0.30, W * 0.75, 210, 'COEXISTENCE', 'BOAT TRAFFIC', color=YEL, t_rel=st)

    def shot_coexist(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=50.0)
        draw_orca(c, W * 0.5, H * 0.48, s=1.3, t=t, xray=0.5, beat=bp)
        callout(c, W * 0.5, H * 0.30, W * 0.25, 210, 'GLOBAL OCEANS', 'EXPANDING TOURISM', color=SKY, t_rel=st)

    shots = [
        (0.0, shot_future),
        (C.cut(7), shot_coexist),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_outro(C):
    def draw(c, t):
        bp = C.beat_pulse(t)
        sky_atmo_bg(c, t, alt_km=12.0 + t * 1.5)
        draw_plane_globe(c, W * 0.5, H * 0.48, s=1.3, t=t, beat=bp)
        pill(c, 'NEXT: OCEAN END ->', W * 0.5, 150, size=40, bg='#0B1324', fg='#FFFFFF', accent=YEL)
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
    'outro': scene_outro,
}
