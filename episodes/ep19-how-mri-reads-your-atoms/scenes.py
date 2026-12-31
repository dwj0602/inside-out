# FILE: scenes.py
import math
import skia
from engine import *
from scenekit import *


def scene_intro(C):
    def draw(c, t):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='teal')
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.0 + 0.04 * math.sin(t * 1.6))
        # Draw a stylized MRI bore / superconducting coil
        rrect(c, W * 0.3, H * 0.2, W * 0.7, H * 0.8, 30, P(color='#0B1324'))
        rrect(c, W * 0.35, H * 0.25, W * 0.65, H * 0.75, 40, P(color=CYAN, a=0.3))
        dashed_circle(c, W * 0.5, H * 0.5, 220, color=ORANGE, a=0.9, width=6, rot=t * 1.5)
        c.restore()
        depth_meter(c, 1680, 180, 620, 3.0 + t * 0.5, max_m=7.0, label='TESLA', color=ORANGE)
        if t >= C.L(0):
            callout(c, W * 0.55, H * 0.44, W * 0.72, 260, 'MAGNETIC FIELD', '3.0 TESLA', color=YEL, t_rel=t - C.L(0))
    return draw


def scene_c1(C):
    def shot_lab(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='teal')
        rrect(c, W * 0.25, H * 0.2, W * 0.75, H * 0.8, 30, P(color='#0F172A'))
        dashed_circle(c, W * 0.5, H * 0.5, 250, color=SKY, a=0.8, width=5, rot=t * 2.0)
        scale_bar(c, 1180, 180, 560, clamp(st / 5.0), 'FIELD STRENGTH', '60,000x EARTH', color=ORANGE)
        callout(c, W * 0.48, H * 0.46, W * 0.24, 300, 'SUPERCONDUCTOR', 'ZERO RESISTANCE', color=SKY, t_rel=st)

    def shot_coil(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='indigo')
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.05)
        rrect(c, W * 0.3, H * 0.25, W * 0.7, H * 0.75, 25, P(color='#1E1B4B'))
        for i in range(5):
            dashed_circle(c, W * 0.5, H * 0.5, 120 + i * 30, color=AMBER, a=0.7, width=4, rot=-t * (i + 1))
        c.restore()
        pressure_gauge(c, 1620, 420, 140, 3.0, max_atm=7.0, label='TESLA')
        callout(c, W * 0.48, H * 0.50, W * 0.72, 250, 'COIL WINDINGS', 'NIOBIUM-TITANIUM', color=YEL, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='teal')
        rrect(c, W * 0.25, H * 0.2, W * 0.75, H * 0.8, 40, P(color='#090D16'))
        dashed_circle(c, W * 0.5, H * 0.5, 280, color=GREEN, a=0.9, width=8, rot=t * 3.0)
        callout(c, W * 0.52, H * 0.44, W * 0.75, 290, 'GIANT MAGNET', 'CLINICAL GRADE', color=YEL, t_rel=st)

    shots = [
        (0.0, shot_lab),
        (C.cut(5), shot_coil),
        (C.cut(10), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c2(C):
    def shot_cryo(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='indigo')
        rrect(c, W * 0.25, H * 0.2, W * 0.75, H * 0.8, 30, P(color='#0B0F19'))
        dashed_circle(c, W * 0.5, H * 0.5, 220, color=SKY, a=0.8, width=5, rot=t)
        scale_bar(c, 1180, 180, 560, clamp(st / 4.0), 'LIQUID HELIUM', '4.2 KELVIN', color=SKY)
        callout(c, W * 0.48, H * 0.46, W * 0.24, 300, 'TEMPERATURE', '-269 C', color=SKY, t_rel=st)

    def shot_boil(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='teal')
        rrect(c, W * 0.3, H * 0.25, W * 0.7, H * 0.75, 25, P(color='#111827'))
        particles(c, t, 60, 42, (600, 300, 1320, 780), color=SKY, a=0.8, rmin=2, rmax=5, vy=-12)
        callout(c, W * 0.48, H * 0.50, W * 0.72, 250, 'THERMAL JACKET', 'VACUUM SEALED', color=YEL, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='indigo')
        rrect(c, W * 0.25, H * 0.2, W * 0.75, H * 0.8, 40, P(color='#05070D'))
        dashed_circle(c, W * 0.5, H * 0.5, 260, color=ORANGE, a=0.9, width=7, rot=-t * 2)
        callout(c, W * 0.52, H * 0.44, W * 0.75, 290, 'ABSOLUTE ZERO', 'SUPERCOOLING', color=YEL, t_rel=st)

    shots = [
        (0.0, shot_cryo),
        (C.cut(5), shot_boil),
        (C.cut(10), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c3(C):
    def shot_spin(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='teal')
        rrect(c, W * 0.25, H * 0.2, W * 0.75, H * 0.8, 30, P(color='#0B1324'))
        dashed_circle(c, W * 0.5, H * 0.5, 200, color=YEL, a=0.9, width=6, rot=t * 4)
        scale_bar(c, 1180, 180, 560, clamp(st / 4.0), 'RADIO FREQUENCY', '64 MEGAHERTZ', color=YEL)
        callout(c, W * 0.48, H * 0.46, W * 0.24, 300, 'HYDROGEN', 'SPIN PROTONS', color=YEL, t_rel=st)

    def shot_pulse(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='indigo')
        rrect(c, W * 0.3, H * 0.25, W * 0.7, H * 0.75, 25, P(color='#1E1B4B'))
        dashed_circle(c, W * 0.5, H * 0.5, 240, color=PINK, a=0.9, width=6, rot=-t * 3)
        callout(c, W * 0.48, H * 0.50, W * 0.72, 250, '90 DEGREE FLIP', 'RESONANCE PULSE', color=PINK, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='teal')
        rrect(c, W * 0.25, H * 0.2, W * 0.75, H * 0.8, 40, P(color='#09111F'))
        dashed_circle(c, W * 0.5, H * 0.5, 270, color=GREEN, a=0.9, width=8, rot=t * 5)
        callout(c, W * 0.52, H * 0.44, W * 0.75, 290, 'ENERGY ECHO', 'SIGNAL EMISSION', color=GREEN, t_rel=st)

    shots = [
        (0.0, shot_spin),
        (C.cut(5), shot_pulse),
        (C.cut(10), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c4(C):
    def shot_grad(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='teal')
        rrect(c, W * 0.25, H * 0.2, W * 0.75, H * 0.8, 30, P(color='#0B1324'))
        dashed_circle(c, W * 0.5, H * 0.5, 210, color=AMBER, a=0.9, width=6, rot=t * 6 + math.sin(t * 20) * 0.1)
        scale_bar(c, 1180, 180, 560, clamp(st / 4.0), 'GRADIENT COILS', 'RAPID SWITCHING', color=AMBER)
        callout(c, W * 0.48, H * 0.46, W * 0.24, 300, 'LORENTZ FORCE', 'ACOUSTIC KNOCK', color=AMBER, t_rel=st)

    def shot_noise(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='indigo')
        rrect(c, W * 0.3, H * 0.25, W * 0.7, H * 0.75, 25, P(color='#111827'))
        particles(c, t, 40, 99, (600, 300, 1320, 780), color=AMBER, a=0.9, rmin=3, rmax=7, vx=20, vy=15)
        callout(c, W * 0.48, H * 0.50, W * 0.72, 250, 'SOUND WAVES', '100+ DECIBELS', color=AMBER, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='teal')
        rrect(c, W * 0.25, H * 0.2, W * 0.75, H * 0.8, 40, P(color='#05070D'))
        dashed_circle(c, W * 0.5, H * 0.5, 280, color=RED, a=0.9, width=8, rot=t * 4)
        callout(c, W * 0.52, H * 0.44, W * 0.75, 290, 'SPACE ENCODING', '3D MAPPING', color=YEL, t_rel=st)

    shots = [
        (0.0, shot_grad),
        (C.cut(5), shot_noise),
        (C.cut(10), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c5(C):
    def shot_fourier(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='indigo')
        rrect(c, W * 0.25, H * 0.2, W * 0.75, H * 0.8, 30, P(color='#0B1324'))
        dashed_circle(c, W * 0.5, H * 0.5, 220, color=CYAN, a=0.9, width=6, rot=t * 2)
        scale_bar(c, 1180, 180, 560, clamp(st / 4.0), 'FOURIER TRANSFORM', 'FREQUENCY DECODE', color=CYAN)
        callout(c, W * 0.48, H * 0.46, W * 0.24, 300, 'RAW DATA', 'K-SPACE MATRIX', color=CYAN, t_rel=st)

    def shot_matrix(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='teal')
        rrect(c, W * 0.3, H * 0.25, W * 0.7, H * 0.75, 25, P(color='#1E1B4B'))
        dashed_circle(c, W * 0.5, H * 0.5, 250, color=LIME, a=0.9, width=6, rot=-t * 2)
        callout(c, W * 0.48, H * 0.50, W * 0.72, 250, 'ALGORITHM', 'VOXEL RECONSTRUCTION', color=LIME, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='indigo')
        rrect(c, W * 0.25, H * 0.2, W * 0.75, H * 0.8, 40, P(color='#09111F'))
        dashed_circle(c, W * 0.5, H * 0.5, 280, color=GREEN, a=0.9, width=8, rot=t * 3)
        callout(c, W * 0.52, H * 0.44, W * 0.75, 290, 'TOMOGRAPHY', 'SLICES RENDERED', color=YEL, t_rel=st)

    shots = [
        (0.0, shot_fourier),
        (C.cut(5), shot_matrix),
        (C.cut(10), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c6(C):
    def shot_fmri(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='teal')
        rrect(c, W * 0.25, H * 0.2, W * 0.75, H * 0.8, 30, P(color='#0B1324'))
        dashed_circle(c, W * 0.5, H * 0.5, 220, color=PINK, a=0.9, width=6, rot=t * 2.5)
        scale_bar(c, 1180, 180, 560, clamp(st / 4.0), 'BLOOD OXYGEN', 'BOLD SIGNAL', color=PINK)
        callout(c, W * 0.48, H * 0.46, W * 0.24, 300, 'NEURONS ACTIVE', 'OXYGEN CONSUMPTION', color=PINK, t_rel=st)

    def shot_brain(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='indigo')
        rrect(c, W * 0.3, H * 0.25, W * 0.7, H * 0.75, 25, P(color='#111827'))
        particles(c, t, 50, 77, (600, 300, 1320, 780), color=PINK, a=0.9, rmin=3, rmax=6, vy=-8)
        callout(c, W * 0.48, H * 0.50, W * 0.72, 250, 'HEMOGLOBIN', 'MAGNETIC SHIFT', color=YEL, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='teal')
        rrect(c, W * 0.25, H * 0.2, W * 0.75, H * 0.8, 40, P(color='#05070D'))
        dashed_circle(c, W * 0.5, H * 0.5, 280, color=GOLD, a=0.9, width=8, rot=t * 4)
        callout(c, W * 0.52, H * 0.44, W * 0.75, 290, 'THOUGHT MAPPED', 'REAL-TIME ACTIVITY', color=YEL, t_rel=st)

    shots = [
        (0.0, shot_fmri),
        (C.cut(5), shot_brain),
        (C.cut(10), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c7(C):
    def shot_safety(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='indigo')
        rrect(c, W * 0.25, H * 0.2, W * 0.75, H * 0.8, 30, P(color='#1E1B4B'))
        dashed_circle(c, W * 0.5, H * 0.5, 220, color=RED, a=0.9, width=6, rot=t * 3)
        scale_bar(c, 1180, 180, 560, clamp(st / 4.0), 'PROJECTILE RISK', '40+ MPH TANK', color=RED)
        callout(c, W * 0.48, H * 0.46, W * 0.24, 300, 'QUENCH BUTTON', 'HELIUM ESCAPE', color=RED, t_rel=st)

    def shot_quench(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='teal')
        rrect(c, W * 0.3, H * 0.25, W * 0.7, H * 0.75, 25, P(color='#0B1324'))
        particles(c, t, 70, 11, (600, 300, 1320, 780), color=SKY, a=0.9, rmin=2, rmax=6, vy=-15)
        callout(c, W * 0.48, H * 0.50, W * 0.72, 250, 'EMERGENCY', 'MAGNET DECAY', color=YEL, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='indigo')
        rrect(c, W * 0.25, H * 0.2, W * 0.75, H * 0.8, 40, P(color='#05070D'))
        dashed_circle(c, W * 0.5, H * 0.5, 280, color=GREEN, a=0.9, width=8, rot=t * 4)
        callout(c, W * 0.52, H * 0.44, W * 0.75, 290, 'CLINICAL SAFETY', 'ZERO FERROUS', color=YEL, t_rel=st)

    shots = [
        (0.0, shot_safety),
        (C.cut(5), shot_quench),
        (C.cut(10), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_outro(C):
    def draw(c, t):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='teal')
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.0 + 0.05 * math.sin(t * 2))
        rrect(c, W * 0.25, H * 0.2, W * 0.75, H * 0.8, 30, P(color='#0B1324'))
        dashed_circle(c, W * 0.5, H * 0.5, 240, color=ORANGE, a=0.9, width=6, rot=t * 3)
        c.restore()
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
    'outro': scene_outro
}
