# FILE: scenes.py
import math
import skia
from engine import *
from scenekit import *

# Sources verified:
# 1. Versluis, M., et al. (2000). "How snapping shrimp snap: through cavitating bubbles." Science, 289(5487), 2114-2117.
# 2. Lohse, D., et al. (2001). "Snapping shrimp make cavitating bubbles." Nature, 413, 477-478.
# 3. Duffy, J. E. (1996). "Eusociality in a coral-reef shrimp." Nature, 381, 512-514.

def scene_intro(C):
    def draw(c, t):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=10.0 + t * 5.0)
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.0 + 0.05 * math.sin(t * 2.0))
        draw_octopus(c, W * 0.52 + math.sin(t * 3.0) * 20, H * 0.55, s=1.1, t=t, punch=bp, xray=0.4)
        c.restore()
        depth_meter(c, 1680, 180, 620, 15.0 + t * 5.0, max_m=100.0, label='DEPTH')
        if t >= C.L(0):
            callout(c, W * 0.55, H * 0.35, W * 0.72, 220, 'SOUND BLAST', '218 DECIBELS', color=ORANGE, t_rel=t - C.L(0))
    return draw

def scene_c1(C):
    def shot_surface(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=20.0 + st * 15.0)
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.0 + 0.04 * math.sin(st * 1.5))
        draw_octopus(c, W * 0.48, H * 0.52, s=1.2, t=t, punch=bp, xray=0.2)
        c.restore()
        scale_bar(c, 1180, 180, 560, clamp(st / 4.0), 'CLAW VELOCITY', '100 KM/H', color=YEL)
        callout(c, W * 0.5, H * 0.4, W * 0.25, 300, 'PEAK ACCELERATION', '20,000 G', color=CYAN, t_rel=st)

    def shot_lab(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='teal')
        draw_submarine_cutaway(c, W * 0.5, H * 0.52, s=1.25, t=t, pressure_norm=clamp(st / 5.0), xray=0.9, beat=bp)
        pressure_gauge(c, 1620, 420, 140, 1.0 + st * 200.0, max_atm=1100.0, label='CAVITATION')
        callout(c, W * 0.5, H * 0.45, W * 0.75, 260, 'BUBBLE TEMP', '4,700 KELVIN', color=ORANGE, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=80.0)
        draw_octopus(c, W * 0.5, H * 0.5, s=1.4, t=t, punch=clamp(st / 1.5), xray=0.95, beat=bp)
        callout(c, W * 0.5, H * 0.38, W * 0.72, 280, 'SHOCKWAVE', 'PLASMA FLASH', color=GOLD, t_rel=st)

    shots = [
        (0.0, shot_surface),
        (C.cut(5), shot_lab),
        (C.cut(10), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw

def scene_c2(C):
    def shot_mech(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='indigo')
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.0 + 0.05 * math.sin(st * 2.2))
        draw_submarine_cutaway(c, W * 0.5, H * 0.52, s=1.2, t=t, pressure_norm=clamp(st / 4.0), xray=0.6, beat=bp)
        c.restore()
        scale_bar(c, 1180, 180, 560, clamp(st / 3.0), 'LATCH SPRING', 'ENERGY STORAGE', color=YEL)
        callout(c, W * 0.48, H * 0.42, W * 0.22, 280, 'JOINT LOCK', 'BIOLOGICAL CATAPULT', color=GREEN, t_rel=st)

    def shot_fire(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=35.0 + st * 10.0)
        draw_octopus(c, W * 0.5, H * 0.5, s=1.3, t=t, punch=bp, xray=0.8)
        pressure_gauge(c, 1620, 420, 140, 500.0 + st * 100.0, max_atm=1100.0, label='PSI PEAK')
        callout(c, W * 0.5, H * 0.4, W * 0.75, 250, 'SNAP DURATION', '< 1 MILLISECOND', color=CORAL, t_rel=st)

    shots = [
        (0.0, shot_mech),
        (C.cut(7), shot_fire),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw

def scene_c3(C):
    def shot_sonar(c, t, st):
        bp = C.beat_pulse(t)
        sky_atmo_bg(c, t, alt_km=5.0 + st * 2.0)
        draw_plane_globe(c, W * 0.5, H * 0.5, s=1.25, t=t, beat=bp)
        scale_bar(c, 1180, 180, 560, clamp(st / 4.0), 'ACOUSTIC FOG', '200 KHZ NOISE', color=CYAN)
        callout(c, W * 0.5, H * 0.42, W * 0.25, 280, 'SONAR BLINDNESS', 'SUBMARINE SHIELD', color=ORANGE, t_rel=st)

    def shot_deep(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=150.0 + st * 25.0)
        draw_orca(c, W * 0.5, H * 0.52, s=1.3, t=t, xray=0.5, beat=bp)
        depth_meter(c, 1680, 180, 620, 150.0 + st * 25.0, max_m=1000.0, label='REEF NOISE')
        callout(c, W * 0.5, H * 0.4, W * 0.75, 260, 'AMPLITUDE', 'MILLIONS OF SNAPS', color=YEL, t_rel=st)

    shots = [
        (0.0, shot_sonar),
        (C.cut(7), shot_deep),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw

def scene_c4(C):
    def shot_hunt(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=45.0 + st * 10.0)
        draw_octopus(c, W * 0.5, H * 0.5, s=1.35, t=t, punch=bp, xray=0.7)
        scale_bar(c, 1180, 180, 560, clamp(st / 3.0), 'PREY STUN', 'PRESSURE DROP', color=RED)
        callout(c, W * 0.5, H * 0.42, W * 0.25, 280, 'LETHAL RADIUS', '2 CENTIMETERS', color=GOLD, t_rel=st)

    def shot_shock(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='coral')
        draw_submarine_cutaway(c, W * 0.5, H * 0.52, s=1.3, t=t, pressure_norm=clamp(st / 5.0), xray=0.95, beat=bp)
        pressure_gauge(c, 1620, 420, 140, 800.0 + st * 50.0, max_atm=1100.0, label='SHOCKWAVE')
        callout(c, W * 0.5, H * 0.4, W * 0.75, 260, 'IMPACT FORCE', 'INSTANT PARALYSIS', color=MINT, t_rel=st)

    shots = [
        (0.0, shot_hunt),
        (C.cut(7), shot_shock),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw

def scene_c5(C):
    def shot_colony(c, t, st):
        bp = C.beat_pulse(t)
        earth_strata_bg(c, t)
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.0 + 0.04 * math.sin(st * 2.0))
        draw_octopus(c, W * 0.5, H * 0.52, s=1.25, t=t, punch=bp, xray=0.4)
        c.restore()
        scale_bar(c, 1180, 180, 560, clamp(st / 4.0), 'SPONGE CASTLE', 'EUSOCIAL COLONY', color=MINT)
        callout(c, W * 0.5, H * 0.4, W * 0.25, 280, 'QUEEN SHRIMP', 'MONOGAMOUS DEFENSE', color=YEL, t_rel=st)

    def shot_defense(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=60.0 + st * 15.0)
        draw_orca(c, W * 0.5, H * 0.52, s=1.3, t=t, xray=0.6, beat=bp)
        callout(c, W * 0.5, H * 0.4, W * 0.75, 260, 'GUARD FORCE', 'SOLDIER CASTE', color=CYAN, t_rel=st)

    shots = [
        (0.0, shot_colony),
        (C.cut(7), shot_defense),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw

def scene_c6(C):
    def shot_evo(c, t, st):
        bp = C.beat_pulse(t)
        earth_strata_bg(c, t)
        c.save()
        cam(c, W * 0.5 + math.sin(st * 1.5) * 20, H * 0.5, 1.0 + 0.05 * math.sin(st * 1.8))
        draw_octopus(c, W * 0.5, H * 0.52, s=1.3, t=t, punch=bp, xray=0.5)
        c.restore()
        scale_bar(c, 1180, 180, 560, clamp(st / 4.0), 'FOSSIL RECORD', '50+ MILLION YEARS', color=GOLD)
        callout(c, W * 0.5, H * 0.4, W * 0.25, 280, 'ALPHEIDAE FAMILY', 'ANCIENT WEAPONRY', color=ORANGE, t_rel=st)

    def shot_branch(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=90.0 + st * 20.0)
        draw_whale_cutaway(c, W * 0.5, H * 0.52, s=1.3, t=t, xray=0.7, beat=bp)
        depth_meter(c, 1680, 180, 620, 90.0 + st * 20.0, max_m=500.0, label='DIVERSIFICATION')
        callout(c, W * 0.5, H * 0.4, W * 0.75, 260, 'SPECIES COUNT', '600+ VARIETIES', color=CYAN, t_rel=st)

    shots = [
        (0.0, shot_evo),
        (C.cut(7), shot_branch),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw

def scene_c7(C):
    def shot_bio(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='teal')
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.0 + 0.05 * math.sin(st * 2.0))
        draw_submarine_cutaway(c, W * 0.5, H * 0.52, s=1.25, t=t, pressure_norm=clamp(st / 4.0), xray=0.85, beat=bp)
        c.restore()
        scale_bar(c, 1180, 180, 560, clamp(st / 3.0), 'CAVITATION JETS', 'HULL CLEANING', color=MINT)
        callout(c, W * 0.5, H * 0.42, W * 0.25, 280, 'BIOMIMETICS', 'TOXIC PAINT ALTERNATIVE', color=YEL, t_rel=st)

    def shot_ind(c, t, st):
        bp = C.beat_pulse(t)
        sky_atmo_bg(c, t, alt_km=2.0 + st * 1.5)
        draw_plane_globe(c, W * 0.5, H * 0.5, s=1.3, t=t, beat=bp)
        pressure_gauge(c, 1620, 420, 140, 300.0 + st * 150.0, max_atm=1100.0, label='JET PRESSURE')
        callout(c, W * 0.5, H * 0.4, W * 0.75, 260, 'INDUSTRIAL TECH', 'ZERO CHEMICALS', color=GREEN, t_rel=st)

    shots = [
        (0.0, shot_bio),
        (C.cut(7), shot_ind),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw

def scene_c8(C):
    def shot_orch(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=30.0 + st * 12.0)
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.0 + 0.04 * math.sin(st * 2.0))
        draw_octopus(c, W * 0.5, H * 0.52, s=1.3, t=t, punch=bp, xray=0.5)
        c.restore()
        scale_bar(c, 1180, 180, 560, clamp(st / 4.0), 'REEF HEALTH', 'BIODIVERSITY INDEX', color=GOLD)
        callout(c, W * 0.5, H * 0.42, W * 0.25, 280, 'ACOUSTIC METER', 'ECOSYSTEM VITALITY', color=ORANGE, t_rel=st)

    def shot_sym(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=100.0 + st * 20.0)
        draw_orca(c, W * 0.5, H * 0.52, s=1.35, t=t, xray=0.7, beat=bp)
        depth_meter(c, 1680, 180, 620, 100.0 + st * 20.0, max_m=500.0, label='SYMPHONY')
        callout(c, W * 0.5, H * 0.4, W * 0.75, 260, 'GLOBAL IMPACT', 'CLIMATE BAROMETER', color=CYAN, t_rel=st)

    shots = [
        (0.0, shot_orch),
        (C.cut(7), shot_sym),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw

def scene_outro(C):
    def draw(c, t):
        bp = C.beat_pulse(t)
        sky_atmo_bg(c, t, alt_km=10.0 + t * 2.0)
        draw_plane_globe(c, W * 0.5, H * 0.50, s=1.35, t=t, beat=bp)
        pill(c, 'NEXT: CATS LANDING ON THEIR FEET ->', W * 0.5, 220, size=40, bg='#0B1324', fg='#FFFFFF', accent=ORANGE)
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
