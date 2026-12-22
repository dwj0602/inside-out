# FILE: scenes.py
import math
import skia
from engine import *
from scenekit import *


def scene_intro(C):
    def draw(c, t):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=15.0 + t * 30.0)
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.0 + 0.05 * math.sin(t * 2.0))
        draw_octopus(c, W * 0.52 + math.sin(t * 1.5) * 20, H * 0.52, s=1.4, t=t, punch=math.sin(t * 4.0), xray=0.5, beat=bp)
        c.restore()
        depth_meter(c, 1680, 180, 620, 15.0 + t * 30.0, max_m=100.0, label='DEPTH')
        if t >= C.L(0):
            callout(c, W * 0.55, H * 0.42, W * 0.72, 260, 'HUNTING PACK', 'INTERSPECIES', color=ORANGE, t_rel=t - C.L(0))
    return draw


def scene_c1(C):
    def shot_reef(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=20.0 + st * 10.0)
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.0 + 0.04 * clamp(st / 6.0))
        draw_octopus(c, W * 0.48, H * 0.52, s=1.35, t=t, punch=0.0, xray=0.2, beat=bp)
        c.restore()
        scale_bar(c, 1180, 180, 560, clamp(st / 5.0), 'SEAFLOOR FORAGE', 'ACTIVE', color=ORANGE)
        callout(c, W * 0.45, H * 0.45, W * 0.22, 300, 'PARTNER FISH', 'GROUP TACTICS', color=SKY, t_rel=st)

    def shot_hunt(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=35.0)
        draw_octopus(c, W * 0.52, H * 0.50, s=1.4, t=t, punch=clamp(st / 2.0), xray=0.8, beat=bp)
        callout(c, W * 0.52, H * 0.46, W * 0.72, 250, 'PREY FLUSH', 'COORDINATED', color=ORANGE, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=40.0)
        draw_octopus(c, W * 0.50, H * 0.50, s=1.5, t=t, punch=1.0, xray=0.9, beat=bp)
        payoff_hero_overlay(c, 'OCTOPUS-FISH ALLIANCE', badge='VERIFIED PACK', accent=ORANGE, strength=clamp(st))

    shots = [
        (0.0, shot_reef),
        (C.cut(4), shot_hunt),
        (C.cut(9), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c2(C):
    def shot_spite(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=25.0)
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.0 + 0.05 * math.sin(t * 1.8))
        draw_octopus(c, W * 0.5, H * 0.52, s=1.35, t=t, punch=1.0, xray=0.7, beat=bp)
        c.restore()
        scale_bar(c, 1180, 180, 560, clamp(st / 4.0), 'BALLISTIC STRIKE', 'HIGH SPEED', color=RED)
        callout(c, W * 0.48, H * 0.44, W * 0.25, 300, 'DISCIPLINE PUNCH', 'NON-PREY TARGET', color=ORANGE, t_rel=st)

    def shot_punch(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=28.0)
        draw_octopus(c, W * 0.52, H * 0.50, s=1.45, t=t, punch=math.sin(st * 6.0), xray=0.9, beat=bp)
        callout(c, W * 0.50, H * 0.48, W * 0.70, 260, 'EXPULSION STRIKE', 'ZERO CONSUMPTION', color=RED, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=30.0)
        draw_octopus(c, W * 0.50, H * 0.50, s=1.5, t=t, punch=1.0, xray=1.0, beat=bp)
        payoff_hero_overlay(c, 'PUNITIVE PUNCHES', badge='BEHAVIORAL SHOCK', accent=RED, strength=clamp(st))

    shots = [
        (0.0, shot_spite),
        (C.cut(5), shot_punch),
        (C.cut(10), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c3(C):
    def shot_brains(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='teal')
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.0 + 0.04 * clamp(st / 5.0))
        draw_octopus(c, W * 0.48, H * 0.52, s=1.35, t=t, punch=0.0, xray=0.95, beat=bp)
        c.restore()
        scale_bar(c, 1180, 180, 560, clamp(st / 4.0), 'NEURON DISTRIBUTION', '66% IN ARMS', color=CYAN)
        callout(c, W * 0.48, H * 0.45, W * 0.24, 300, 'NINE BRAINS', 'DECENTRALIZED', color=MINT, t_rel=st)

    def shot_network(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='indigo')
        draw_octopus(c, W * 0.52, H * 0.50, s=1.4, t=t, punch=0.5, xray=1.0, beat=bp)
        callout(c, W * 0.50, H * 0.48, W * 0.72, 250, 'ARM GANGLIA', 'AUTONOMOUS', color=CYAN, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='teal')
        draw_octopus(c, W * 0.50, H * 0.50, s=1.5, t=t, punch=0.8, xray=1.0, beat=bp)
        payoff_hero_overlay(c, 'DISTRIBUTED INTELLIGENCE', badge='NEUROSCIENCE', accent=CYAN, strength=clamp(st))

    shots = [
        (0.0, shot_brains),
        (C.cut(5), shot_network),
        (C.cut(10), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c4(C):
    def shot_arms(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=30.0)
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.0 + 0.05 * math.sin(t * 1.5))
        draw_octopus(c, W * 0.5, H * 0.52, s=1.35, t=t, punch=math.sin(t * 3.0), xray=0.9, beat=bp)
        c.restore()
        scale_bar(c, 1180, 180, 560, clamp(st / 5.0), 'MOTOR CONTROL', 'INDEPENDENT', color=LIME)
        callout(c, W * 0.48, H * 0.44, W * 0.25, 300, 'REFLEX LOOPS', 'LOCAL PROCESSING', color=GREEN, t_rel=st)

    def shot_action(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=35.0)
        draw_octopus(c, W * 0.52, H * 0.50, s=1.4, t=t, punch=1.0, xray=1.0, beat=bp)
        callout(c, W * 0.50, H * 0.48, W * 0.70, 260, 'FORAGING REFLEX', 'ZERO CENTRAL DELAY', color=LIME, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=40.0)
        draw_octopus(c, W * 0.50, H * 0.50, s=1.5, t=t, punch=1.0, xray=1.0, beat=bp)
        payoff_hero_overlay(c, 'AUTONOMOUS LIMBS', badge='BIOMECHANICS', accent=LIME, strength=clamp(st))

    shots = [
        (0.0, shot_arms),
        (C.cut(5), shot_action),
        (C.cut(10), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c5(C):
    def shot_stakes(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=45.0)
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.0 + 0.04 * clamp(st / 5.0))
        draw_octopus(c, W * 0.48, H * 0.52, s=1.35, t=t, punch=0.5, xray=0.6, beat=bp)
        c.restore()
        scale_bar(c, 1180, 180, 560, clamp(st / 4.0), 'METABOLIC COST', 'HIGH ENERGY', color=AMBER)
        callout(c, W * 0.48, H * 0.45, W * 0.24, 300, 'GROUP TAX', 'ENERGETIC STRAIN', color=ORANGE, t_rel=st)

    def shot_cost(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=50.0)
        draw_octopus(c, W * 0.52, H * 0.50, s=1.4, t=t, punch=0.8, xray=0.8, beat=bp)
        callout(c, W * 0.50, H * 0.48, W * 0.72, 250, 'NET REWARD', 'POSITIVE YIELD', color=AMBER, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=55.0)
        draw_octopus(c, W * 0.50, H * 0.50, s=1.5, t=t, punch=1.0, xray=0.9, beat=bp)
        payoff_hero_overlay(c, 'ENERGIZED FORAGING', badge='ECOLOGICAL STAKES', accent=AMBER, strength=clamp(st))

    shots = [
        (0.0, shot_stakes),
        (C.cut(5), shot_cost),
        (C.cut(10), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c6(C):
    def shot_reef_evo(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=15.0 + st * 5.0)
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.0 + 0.05 * math.sin(t * 1.6))
        draw_octopus(c, W * 0.5, H * 0.52, s=1.35, t=t, punch=0.2, xray=0.4, beat=bp)
        c.restore()
        scale_bar(c, 1180, 180, 560, clamp(st / 5.0), 'REEF PRESSURE', 'INTENSE', color=PURPLE)
        callout(c, W * 0.48, H * 0.44, W * 0.25, 300, 'RADICAL TACTICS', 'EVOLUTIONARY DRIVE', color=PINK, t_rel=st)

    def shot_adapt(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=22.0)
        draw_octopus(c, W * 0.52, H * 0.50, s=1.4, t=t, punch=0.6, xray=0.7, beat=bp)
        callout(c, W * 0.50, H * 0.48, W * 0.70, 260, 'PREDATOR STRATEGY', 'ADVANCED', color=PURPLE, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=25.0)
        draw_octopus(c, W * 0.50, H * 0.50, s=1.5, t=t, punch=1.0, xray=0.8, beat=bp)
        payoff_hero_overlay(c, 'REEF EVOLUTION', badge='SELECTION PRESSURE', accent=PURPLE, strength=clamp(st))

    shots = [
        (0.0, shot_reef_evo),
        (C.cut(5), shot_adapt),
        (C.cut(10), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c7(C):
    def shot_mystery(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=60.0)
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.0 + 0.04 * clamp(st / 5.0))
        draw_octopus(c, W * 0.48, H * 0.52, s=1.35, t=t, punch=0.4, xray=0.85, beat=bp)
        c.restore()
        scale_bar(c, 1180, 180, 560, clamp(st / 4.0), 'BEHAVIORAL GAP', 'UNKNOWN', color=TEAL)
        callout(c, W * 0.48, H * 0.45, W * 0.24, 300, 'MARINE MYSTERY', 'SHATTERING ASSUMPTIONS', color=SKY, t_rel=st)

    def shot_deep(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=70.0)
        draw_octopus(c, W * 0.52, H * 0.50, s=1.4, t=t, punch=0.7, xray=0.9, beat=bp)
        callout(c, W * 0.50, H * 0.48, W * 0.72, 250, 'ANIMAL COGNITION', 'REVOLUTIONARY', color=TEAL, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=80.0)
        draw_octopus(c, W * 0.50, H * 0.50, s=1.5, t=t, punch=1.0, xray=1.0, beat=bp)
        payoff_hero_overlay(c, 'DEEP FRONTIER', badge='UNSOLVED SCIENCE', accent=TEAL, strength=clamp(st))

    shots = [
        (0.0, shot_mystery),
        (C.cut(5), shot_deep),
        (C.cut(10), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_c8(C):
    def shot_summary(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=30.0)
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.0 + 0.05 * math.sin(t * 1.8))
        draw_octopus(c, W * 0.5, H * 0.52, s=1.35, t=t, punch=1.0, xray=0.9, beat=bp)
        c.restore()
        scale_bar(c, 1180, 180, 560, clamp(st / 4.0), 'TACTICAL DOMINANCE', 'FINAL VERDICT', color=GOLD)
        callout(c, W * 0.48, H * 0.44, W * 0.25, 300, 'BRAINS & MUSCLE', 'REEF MASTERY', color=ORANGE, t_rel=st)

    def shot_verdict(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=25.0)
        draw_octopus(c, W * 0.52, H * 0.50, s=1.45, t=t, punch=1.0, xray=1.0, beat=bp)
        callout(c, W * 0.50, H * 0.48, W * 0.70, 260, 'APEX STRATEGY', 'COMPLETED', color=GOLD, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=20.0)
        draw_octopus(c, W * 0.50, H * 0.50, s=1.5, t=t, punch=1.0, xray=1.0, beat=bp)
        payoff_hero_overlay(c, 'OCTOPUS PACK HUNTING', badge='MASTERED', accent=GOLD, strength=clamp(st))

    shots = [
        (0.0, shot_summary),
        (C.cut(5), shot_verdict),
        (C.cut(10), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw


def scene_outro(C):
    def draw(c, t):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=10.0 + t * 5.0)
        draw_octopus(c, W * 0.5, H * 0.50, s=1.4, t=t, punch=0.5, xray=1.0, beat=bp)
        pill(c, 'NEXT: THE 9-BRAINED ALIEN ->', W * 0.5, 220, size=44, bg='#0B1324', fg='#FFFFFF', accent=ORANGE)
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
