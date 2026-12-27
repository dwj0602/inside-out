# FILE: scenes.py
import math
import skia
from engine import *
from scenekit import *

def scene_intro(C):
    def draw(c, t):
        bp = C.beat_pulse(t)
        sky_atmo_bg(c, t, alt_km=2.0 + t * 3.0)
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.0 + 0.05 * math.sin(t * 2.0))
        # Draw falling cat representation using rigged/animated elements
        rrect(c, W * 0.45 + math.sin(t * 6.0) * 20, H * 0.4 + math.cos(t * 3.0) * 15, W * 0.55, H * 0.65, 40, P(color=ORANGE))
        c.restore()
        depth_meter(c, 1680, 180, 620, t * 15.0, max_m=100.0, label='FALL', color=YEL)
        if t >= C.L(0):
            callout(c, W * 0.5, H * 0.35, W * 0.72, 220, 'RIGHTING REFLEX', '0.2 SECONDS', color=YEL, t_rel=t - C.L(0))
    return draw

def scene_c1(C):
    def shot_fall(c, t, st):
        bp = C.beat_pulse(t)
        sky_atmo_bg(c, t, alt_km=5.0 + st * 5.0)
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.0 + 0.04 * st)
        rrect(c, W * 0.4, H * 0.3 + st * 20, W * 0.6, H * 0.6, 50, P(color=ORANGE))
        c.restore()
        scale_bar(c, 1180, 180, 560, clamp(st / 6.0), 'FREE FALL', 'ROTATION', color=YEL)
        callout(c, W * 0.5, H * 0.4, W * 0.25, 300, 'AIRBORNE', 'SPIN', color='#38BDF8', t_rel=st)

    def shot_mid(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='teal')
        rrect(c, W * 0.42, H * 0.35, W * 0.58, H * 0.65, 45, P(color=CORAL))
        pressure_gauge(c, 1620, 420, 140, 50.0 + st * 20.0, max_atm=100.0, label='TILT')
        callout(c, W * 0.5, H * 0.5, W * 0.72, 250, 'CONSERVATION', 'ANGULAR MOMENTUM', color=YEL, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        sky_atmo_bg(c, t, alt_km=20.0)
        rrect(c, W * 0.38, H * 0.3, W * 0.62, H * 0.7, 60, P(color=GOLD))
        callout(c, W * 0.5, H * 0.45, W * 0.75, 290, 'FOUR PAWS', 'LANDING', color=YEL, t_rel=st)

    shots = [
        (0.0, shot_fall),
        (C.cut(5), shot_mid),
        (C.cut(10), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw

def scene_c2(C):
    def shot_ear(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='teal')
        rrect(c, W * 0.4, H * 0.3, W * 0.6, H * 0.6, 40, P(color=BLUE))
        scale_bar(c, 1180, 180, 560, clamp(st / 5.0), 'VESTIBULAR', 'SENSORS', color=YEL)
        callout(c, W * 0.5, H * 0.4, W * 0.25, 300, 'INNER EAR', 'FLUID DYNAMICS', color='#38BDF8', t_rel=st)

    def shot_gyro(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='indigo')
        rrect(c, W * 0.4, H * 0.3, W * 0.6, H * 0.6, 40, P(color=PURPLE))
        pressure_gauge(c, 1620, 420, 140, 80.0, max_atm=100.0, label='BALANCE')
        callout(c, W * 0.5, H * 0.5, W * 0.72, 250, 'ORGANIC GYRO', 'ACCELERATION', color=YEL, t_rel=st)

    shots = [
        (0.0, shot_ear),
        (C.cut(8), shot_gyro),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw

def scene_c3(C):
    def shot_spine(c, t, st):
        bp = C.beat_pulse(t)
        earth_strata_bg(c, t)
        rrect(c, W * 0.4, H * 0.25, W * 0.6, H * 0.75, 30, P(color=TEAL))
        scale_bar(c, 1180, 180, 560, clamp(st / 5.0), 'VERTEBRAE', '53 BONES', color=YEL)
        callout(c, W * 0.5, H * 0.4, W * 0.25, 300, 'FLEXIBILITY', 'SPINAL ROTATION', color='#38BDF8', t_rel=st)

    def shot_twist(c, t, st):
        bp = C.beat_pulse(t)
        earth_strata_bg(c, t)
        rrect(c, W * 0.4, H * 0.25, W * 0.6, H * 0.75, 30, P(color=GREEN))
        callout(c, W * 0.5, H * 0.5, W * 0.72, 250, 'TWO HALVES', 'INDEPENDENT SPIN', color=YEL, t_rel=st)

    shots = [
        (0.0, shot_spine),
        (C.cut(8), shot_twist),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw

def scene_c4(C):
    def shot_velocity(c, t, st):
        bp = C.beat_pulse(t)
        sky_atmo_bg(c, t, alt_km=30.0 + st * 10.0)
        rrect(c, W * 0.4, H * 0.3, W * 0.6, H * 0.6, 40, P(color=ORANGE))
        scale_bar(c, 1180, 180, 560, clamp(st / 6.0), 'SPEED', '60 MPH', color=YEL)
        callout(c, W * 0.5, H * 0.4, W * 0.25, 300, 'DRAG', 'PARACHUTE EFFECT', color='#38BDF8', t_rel=st)

    def shot_highrise(c, t, st):
        bp = C.beat_pulse(t)
        sky_atmo_bg(c, t, alt_km=45.0)
        rrect(c, W * 0.4, H * 0.3, W * 0.6, H * 0.6, 40, P(color=RED))
        callout(c, W * 0.5, H * 0.5, W * 0.72, 250, 'HIGH-RISE SYNDROME', 'SURVIVAL CURVE', color=YEL, t_rel=st)

    shots = [
        (0.0, shot_velocity),
        (C.cut(8), shot_highrise),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw

def scene_c5(C):
    def shot_nasa(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='indigo')
        rrect(c, W * 0.4, H * 0.3, W * 0.6, H * 0.6, 40, P(color=BLUE))
        scale_bar(c, 1180, 180, 560, clamp(st / 5.0), 'ROBOTICS', 'ZERO-G', color=YEL)
        callout(c, W * 0.5, H * 0.4, W * 0.25, 300, 'SPACECRAFT', 'MANEUVERS', color='#38BDF8', t_rel=st)

    def shot_mech(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='teal')
        rrect(c, W * 0.4, H * 0.3, W * 0.6, H * 0.6, 40, P(color=MINT))
        callout(c, W * 0.5, H * 0.5, W * 0.72, 250, 'AEROSPACE', 'CAT REFLEX MODEL', color=YEL, t_rel=st)

    shots = [
        (0.0, shot_nasa),
        (C.cut(8), shot_mech),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw

def scene_c6(C):
    def shot_trick(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='coral')
        rrect(c, W * 0.4, H * 0.3, W * 0.6, H * 0.6, 40, P(color=PINK))
        scale_bar(c, 1180, 180, 560, clamp(st / 5.0), 'ILLUSION', 'VISION', color=YEL)
        callout(c, W * 0.5, H * 0.4, W * 0.25, 300, 'BRAIN TRICK', 'BALANCE TEST', color='#38BDF8', t_rel=st)

    def shot_override(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='coral')
        rrect(c, W * 0.4, H * 0.3, W * 0.6, H * 0.6, 40, P(color=PURPLE))
        callout(c, W * 0.5, H * 0.5, W * 0.72, 250, 'SENSORY CONFLICT', 'OVERRIDE', color=YEL, t_rel=st)

    shots = [
        (0.0, shot_trick),
        (C.cut(8), shot_override),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw

def scene_c7(C):
    def shot_shock(c, t, st):
        bp = C.beat_pulse(t)
        earth_strata_bg(c, t)
        rrect(c, W * 0.4, H * 0.3, W * 0.6, H * 0.6, 40, P(color=GREEN))
        scale_bar(c, 1180, 180, 560, clamp(st / 5.0), 'CUSHIONS', 'CARTILAGE', color=YEL)
        callout(c, W * 0.5, H * 0.4, W * 0.25, 300, 'SHOCK ABSORBER', 'IMPACT FORCE', color='#38BDF8', t_rel=st)

    def shot_joints(c, t, st):
        bp = C.beat_pulse(t)
        earth_strata_bg(c, t)
        rrect(c, W * 0.4, H * 0.3, W * 0.6, H * 0.6, 40, P(color=TEAL))
        callout(c, W * 0.5, H * 0.5, W * 0.72, 250, 'SKELETAL DESIGN', 'DISPERSED ENERGY', color=YEL, t_rel=st)

    shots = [
        (0.0, shot_shock),
        (C.cut(8), shot_joints),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw

def scene_c8(C):
    def shot_kitten(c, t, st):
        bp = C.beat_pulse(t)
        sky_atmo_bg(c, t, alt_km=2.0)
        rrect(c, W * 0.4, H * 0.3, W * 0.6, H * 0.6, 40, P(color=ORANGE))
        scale_bar(c, 1180, 180, 560, clamp(st / 5.0), 'DEVELOPMENT', '3 WEEKS', color=YEL)
        callout(c, W * 0.5, H * 0.4, W * 0.25, 300, 'KITTENS', 'INNATE REFLEX', color='#38BDF8', t_rel=st)

    def shot_survivor(c, t, st):
        bp = C.beat_pulse(t)
        sky_atmo_bg(c, t, alt_km=4.0)
        rrect(c, W * 0.4, H * 0.3, W * 0.6, H * 0.6, 40, P(color=GOLD))
        callout(c, W * 0.5, H * 0.5, W * 0.72, 250, 'EVOLUTION', 'ULTIMATE SURVIVOR', color=YEL, t_rel=st)

    shots = [
        (0.0, shot_kitten),
        (C.cut(6), shot_survivor),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw

def scene_outro(C):
    def draw(c, t):
        bp = C.beat_pulse(t)
        sky_atmo_bg(c, t, alt_km=10.0 + t * 4.0)
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.0 + 0.08 * math.sin(t * 3.0))
        rrect(c, W * 0.35 + math.sin(t * 4.0) * 15, H * 0.3, W * 0.65, H * 0.7, 50, P(color=ORANGE))
        c.restore()
        pill(c, 'NEXT: MRI MACHINE BRAIN SCAN ->', W * 0.5, 220, size=40, bg='#0B1324', fg='#FFFFFF', accent=YEL)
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
