# FILE: scenes.py
import math
import skia
from engine import *
from scenekit import *
from sciencekit import *


# Helper functions to draw custom biological diagrams and cells safely using only engine primitives
def draw_dna_helix(c, cx, cy, t, scale=1.0):
    c.save()
    c.translate(cx, cy)
    c.scale(scale, scale)
    for i in range(-5, 6):
        y = i * 40.0
        phase = t * 2.0 + i * 0.5
        x1 = math.sin(phase) * 120.0
        x2 = -math.sin(phase) * 120.0
        # Rungs
        p = P(color=CYAN, stroke=3, a=0.7)
        c.drawLine(x1, y, x2, y, p)
        # Base pairs
        glow_dot(c, x1, y, 8, color=TEAL, a=0.9)
        glow_dot(c, x2, y, 8, color=BLUE, a=0.9)
    c.restore()

def draw_cell_wall(c, cx, cy, r, t, health=1.0, active_p53=True):
    c.save()
    c.translate(cx, cy)
    # Outer membrane pulse
    pulse = math.sin(t * 3.0) * 8.0
    r_anim = r + pulse
    
    # Outer lipid bilayer glow
    p_mem = P(color=GREEN if active_p53 else CORAL, stroke=6, a=0.8)
    c.drawCircle(0, 0, r_anim, p_mem)
    
    # Inner cytoplasm
    fill(c, NAVY, a=0.9)
    c.drawCircle(0, 0, r_anim - 4, P(color=NAVY, stroke=None))

    # Nucleus
    n_r = r_anim * 0.4
    fill(c, INDIGO, a=0.8)
    c.drawCircle(0, 0, n_r, P(color=INDIGO, stroke=None))
    c.drawCircle(0, 0, n_r, P(color=CYAN, stroke=3, a=0.9))

    # p53 proteins patrolling
    if active_p53:
        for i in range(20):
            ang = t * 1.5 + i * (math.pi * 2.0 / 20.0)
            px = math.cos(ang) * (r_anim * 0.75)
            py = math.sin(ang) * (r_anim * 0.75)
            glow_dot(c, px, py, 7, color=GOLD, a=0.9)
    c.restore()

def scene_intro(C):
    def draw(c, t):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='indigo')
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.0 + 0.03 * math.sin(t * 2.0))
        draw_cell_wall(c, W * 0.5, H * 0.52, 240, t, active_p53=True)
        c.restore()
        scale_bar(c, 1180, 180, 560, 0.95, 'CELL COUNT', '100X HUMAN', color=ORANGE)
        if t >= C.L(0):
            callout(c, W * 0.55, H * 0.44, W * 0.72, 260, 'PETO\'S PARADOX', 'FATAL FLAW', color=ORANGE, t_rel=t - C.L(0))
    return draw

def scene_c1(C):
    def shot_math(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='teal')
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.0 + 0.04 * clamp(st / 6.0))
        draw_cell_wall(c, W * 0.5, H * 0.52, 220, t, active_p53=False)
        c.restore()
        scale_bar(c, 1180, 180, 560, clamp(st / 4.0), 'MUTATION RISK', '100%', color=RED)
        callout(c, W * 0.48, H * 0.46, W * 0.24, 300, 'CELLULAR DIVISION', 'UNCHECKED', color=RED, t_rel=st)

    def shot_tumor(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='coral')
        draw_dna_helix(c, W * 0.5, H * 0.52, t, scale=1.2)
        pressure_gauge(c, 1620, 420, 140, 50.0 + st * 25.0, max_atm=100.0, label='RISK FACTOR')
        callout(c, W * 0.48, H * 0.50, W * 0.72, 250, 'STATISTICAL DOOM', 'FATAL TUMOR', color=ORANGE, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='indigo')
        draw_cell_wall(c, W * 0.50, H * 0.50, 250, t, active_p53=True)
        callout(c, W * 0.52, H * 0.44, W * 0.75, 290, 'ELEPHANT GENETICS', 'IMPOSSIBLE FIX', color=GOLD, t_rel=st)

    shots = [
        (0.0, shot_math),
        (C.cut(5), shot_tumor),
        (C.cut(11), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw

def scene_c2(C):
    def shot_p53(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='teal')
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.0)
        draw_cell_wall(c, W * 0.5, H * 0.52, 240, t, active_p53=True)
        c.restore()
        scale_bar(c, 1180, 180, 560, 0.8, 'TP53 COPIES', '20 PAIRS', color=GOLD)
        callout(c, W * 0.48, H * 0.46, W * 0.24, 300, 'SECURITY GUARD', 'ACTIVE', color=GOLD, t_rel=st)

    def shot_guard(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='indigo')
        draw_dna_helix(c, W * 0.5, H * 0.52, t, scale=1.3)
        pressure_gauge(c, 1620, 420, 140, 20.0, max_atm=20.0, label='GENES')
        callout(c, W * 0.48, H * 0.50, W * 0.72, 250, 'DNA REPAIR', 'MAXIMUM', color=CYAN, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='teal')
        draw_cell_wall(c, W * 0.50, H * 0.50, 260, t, active_p53=True)
        callout(c, W * 0.52, H * 0.44, W * 0.75, 290, 'GENOMIC SHIELD', '20X DEFENSE', color=GOLD, t_rel=st)

    shots = [
        (0.0, shot_p53),
        (C.cut(5), shot_guard),
        (C.cut(11), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw

def scene_c3(C):
    def shot_lif6(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='coral')
        draw_cell_wall(c, W * 0.5, H * 0.52, 240, t, active_p53=True)
        scale_bar(c, 1180, 180, 560, 0.9, 'LIF6 GENE', 'KAMIKAZE', color=RED)
        callout(c, W * 0.48, H * 0.46, W * 0.24, 300, 'ZOMBIE GENE', 'AWAKENED', color=RED, t_rel=st)

    def shot_kamikaze(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='indigo')
        draw_dna_helix(c, W * 0.5, H * 0.52, t, scale=1.4)
        callout(c, W * 0.48, H * 0.50, W * 0.72, 250, 'MITOCHONDRIA', 'TARGETED', color=ORANGE, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='teal')
        draw_cell_wall(c, W * 0.50, H * 0.50, 250, t, active_p53=True)
        callout(c, W * 0.52, H * 0.44, W * 0.75, 290, 'MOLECULAR WEAPON', 'ZERO ESCAPE', color=GOLD, t_rel=st)

    shots = [
        (0.0, shot_lif6),
        (C.cut(5), shot_kamikaze),
        (C.cut(11), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw

def scene_c4(C):
    def shot_apoptosis(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='teal')
        draw_cell_wall(c, W * 0.5, H * 0.52, 230, t, active_p53=True)
        scale_bar(c, 1180, 180, 560, 0.85, 'APOPTOSIS RATE', '2X HUMAN', color=GREEN)
        callout(c, W * 0.48, H * 0.46, W * 0.24, 300, 'CELL SUICIDE', 'INSTANT', color=GREEN, t_rel=st)

    def shot_destroy(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='indigo')
        draw_dna_helix(c, W * 0.5, H * 0.52, t, scale=1.2)
        callout(c, W * 0.48, H * 0.50, W * 0.72, 250, 'MUTANT CELLS', 'PURGED', color=CYAN, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='teal')
        draw_cell_wall(c, W * 0.50, H * 0.50, 240, t, active_p53=True)
        callout(c, W * 0.52, H * 0.44, W * 0.75, 290, 'ORGANISM SAFETY', 'ABSOLUTE', color=GOLD, t_rel=st)

    shots = [
        (0.0, shot_apoptosis),
        (C.cut(5), shot_destroy),
        (C.cut(11), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw

def scene_c5(C):
    def shot_evolution(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='indigo')
        draw_dna_helix(c, W * 0.5, H * 0.52, t, scale=1.3)
        scale_bar(c, 1180, 180, 560, 0.75, 'TIMELINE', '50M YEARS', color=AMBER)
        callout(c, W * 0.48, H * 0.46, W * 0.24, 300, 'ANCESTOR SIZE', 'HYRAX', color=AMBER, t_rel=st)

    def shot_scaling(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='teal')
        draw_cell_wall(c, W * 0.5, H * 0.52, 240, t, active_p53=True)
        callout(c, W * 0.48, H * 0.50, W * 0.72, 250, 'GIGANTISM', 'SOLVED', color=GOLD, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='indigo')
        draw_dna_helix(c, W * 0.50, H * 0.50, t, scale=1.5)
        callout(c, W * 0.52, H * 0.44, W * 0.75, 290, 'NATURAL SELECTION', 'TRIUMPH', color=GOLD, t_rel=st)

    shots = [
        (0.0, shot_evolution),
        (C.cut(5), shot_scaling),
        (C.cut(11), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw

def scene_c6(C):
    def shot_translation(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='teal')
        draw_cell_wall(c, W * 0.5, H * 0.52, 240, t, active_p53=True)
        scale_bar(c, 1180, 180, 560, 0.8, 'HUMAN TRIAL', 'MICE MODEL', color=CYAN)
        callout(c, W * 0.48, H * 0.46, W * 0.24, 300, 'DRUG TARGET', 'P53 MIMIC', color=CYAN, t_rel=st)

    def shot_aging(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='coral')
        draw_dna_helix(c, W * 0.5, H * 0.52, t, scale=1.3)
        callout(c, W * 0.48, H * 0.50, W * 0.72, 250, 'PREMATURE AGING', 'RISK', color=RED, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='indigo')
        draw_cell_wall(c, W * 0.50, H * 0.50, 250, t, active_p53=True)
        callout(c, W * 0.52, H * 0.44, W * 0.75, 290, 'FUTURE THERAPY', 'ONCOLOGY', color=GOLD, t_rel=st)

    shots = [
        (0.0, shot_translation),
        (C.cut(5), shot_aging),
        (C.cut(11), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw

def scene_c7(C):
    def shot_mystery(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='indigo')
        draw_dna_helix(c, W * 0.5, H * 0.52, t, scale=1.3)
        scale_bar(c, 1180, 180, 560, 0.85, 'INFRASOUND', 'FOOT PADS', color=PURPLE)
        callout(c, W * 0.48, H * 0.46, W * 0.24, 300, 'SENSORY ARRAY', 'VIBRATION', color=PURPLE, t_rel=st)

    def shot_hearing(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='teal')
        draw_cell_wall(c, W * 0.5, H * 0.52, 240, t, active_p53=True)
        callout(c, W * 0.48, H * 0.50, W * 0.72, 250, 'SEISMIC WAVE', 'DETECTED', color=CYAN, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='indigo')
        draw_cell_wall(c, W * 0.50, H * 0.50, 250, t, active_p53=True)
        callout(c, W * 0.52, H * 0.44, W * 0.75, 290, 'BIOLOGICAL WONDER', 'COMPLETE', color=GOLD, t_rel=st)

    shots = [
        (0.0, shot_mystery),
        (C.cut(5), shot_hearing),
        (C.cut(11), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw

def scene_c8(C):
    def shot_survivor(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='teal')
        draw_cell_wall(c, W * 0.5, H * 0.52, 240, t, active_p53=True)
        scale_bar(c, 1180, 180, 560, 0.9, 'VEGETATION', '300 LBS/DAY', color=GREEN)
        callout(c, W * 0.48, H * 0.46, W * 0.24, 300, 'TERRESTRIAL KING', 'MASTERY', color=GREEN, t_rel=st)

    def shot_master(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='indigo')
        draw_dna_helix(c, W * 0.5, H * 0.52, t, scale=1.4)
        callout(c, W * 0.48, H * 0.50, W * 0.72, 250, 'EVOLUTION', 'PERFECTED', color=GOLD, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='teal')
        draw_cell_wall(c, W * 0.50, H * 0.50, 260, t, active_p53=True)
        callout(c, W * 0.52, H * 0.44, W * 0.75, 290, 'ULTIMATE SURVIVOR', 'UNDFEATED', color=GOLD, t_rel=st)

    shots = [
        (0.0, shot_survivor),
        (C.cut(5), shot_master),
        (C.cut(11), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw

def scene_outro(C):
    def draw(c, t):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='indigo')
        draw_dna_helix(c, W * 0.5, H * 0.50, t, scale=1.4)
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
