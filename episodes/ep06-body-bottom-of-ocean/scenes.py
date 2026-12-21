# FILE: scenes.py
import math
import skia
from engine import *
from scenekit import *

def scene_intro(C):
    def draw(c, t):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=3800.0 + t * 30.0)
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.05 + 0.03 * math.sin(t * 1.5))
        draw_submarine_cutaway(c, W * 0.5, H * 0.52, s=1.4, t=t, pressure_norm=0.95, xray=0.4, beat=bp)
        c.restore()
        depth_meter(c, 1680, 180, 620, 3800.0 + t * 30.0, max_m=4000.0, label='DEPTH')
        if t >= C.L(0):
            callout(c, W * 0.5, H * 0.44, W * 0.72, 260, 'ABYSSAL PRESSURE', '400 ATM', color=RED, t_rel=t - C.L(0))
    return draw

def scene_c1(C):
    def shot_crush(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=3000.0 + st * 150.0)
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.0 + 0.05 * clamp(st / 6.0))
        draw_submarine_cutaway(c, W * 0.5, H * 0.52, s=1.4, t=t, pressure_norm=clamp(st / 5.0), xray=0.9, beat=bp)
        c.restore()
        pressure_gauge(c, 1620, 420, 140, 400.0 + st * 120.0, max_atm=1100.0, label='ATM')
        callout(c, W * 0.48, H * 0.48, W * 0.25, 280, 'STEEL HULL', 'CRUSH LIMIT', color=RED, t_rel=st)

    def shot_depth(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=3800.0)
        draw_octopus(c, W * 0.5, H * 0.52, s=1.4, t=t, punch=clamp(st / 2.0), xray=0.8, beat=bp)
        scale_bar(c, 1180, 180, 560, clamp(st / 5.0), 'WATER COLUMN', '1,000 ATM', color=ORANGE)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=4000.0)
        draw_whale_cutaway(c, W * 0.5, H * 0.5, s=1.4, t=t, xray=0.9, show_gills=False, beat=bp)
        callout(c, W * 0.52, H * 0.44, W * 0.75, 290, 'TOTAL FORCE', 'ZERO AIR', color=GOLD, t_rel=st)

    shots = [
        (0.0, shot_crush),
        (C.cut(5), shot_depth),
        (C.cut(10), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw

def scene_c2(C):
    def shot_scavengers(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=2500.0 + st * 20.0)
        draw_orca(c, W * 0.5, H * 0.52, s=1.3, t=t, xray=0.3, beat=bp)
        callout(c, W * 0.5, H * 0.45, W * 0.25, 280, 'SCENT TRAIL', 'MILES AWAY', color=CYAN, t_rel=st)

    def shot_rush(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=2600.0)
        draw_octopus(c, W * 0.5, H * 0.5, s=1.4, t=t, punch=clamp(st / 2.0), xray=0.8, beat=bp)
        scale_bar(c, 1180, 180, 560, clamp(st / 4.0), 'FEEDING FRENZY', 'HOURS', color=ORANGE)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=2700.0)
        draw_whale_cutaway(c, W * 0.5, H * 0.5, s=1.4, t=t, xray=0.9, show_gills=True, beat=bp)
        callout(c, W * 0.52, H * 0.44, W * 0.75, 290, 'ORGANIC DROP', 'CONSUMED', color=GOLD, t_rel=st)

    shots = [
        (0.0, shot_scavengers),
        (C.cut(5), shot_rush),
        (C.cut(10), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw

def scene_c3(C):
    def shot_titanic(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=3800.0 + st * 10.0)
        draw_submarine_cutaway(c, W * 0.5, H * 0.52, s=1.4, t=t, pressure_norm=0.9, xray=0.8, beat=bp)
        callout(c, W * 0.5, H * 0.45, W * 0.25, 280, 'WRECK SITE', '3,800 M', color=CYAN, t_rel=st)

    def shot_leather(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='teal')
        draw_octopus(c, W * 0.5, H * 0.5, s=1.3, t=t, punch=clamp(st / 2.0), xray=0.5, beat=bp)
        scale_bar(c, 1180, 180, 560, clamp(st / 4.0), 'TANNIN PRESERVATION', 'DECADES', color=GOLD)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=3850.0)
        draw_whale_cutaway(c, W * 0.5, H * 0.5, s=1.4, t=t, xray=0.9, show_gills=False, beat=bp)
        callout(c, W * 0.52, H * 0.44, W * 0.75, 290, 'LEATHER SHOES', 'INTACT', color=GOLD, t_rel=st)

    shots = [
        (0.0, shot_titanic),
        (C.cut(5), shot_leather),
        (C.cut(10), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw

def scene_c4(C):
    def shot_worms(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=3000.0 + st * 15.0)
        draw_octopus(c, W * 0.5, H * 0.52, s=1.4, t=t, punch=clamp(st / 2.0), xray=0.8, beat=bp)
        callout(c, W * 0.5, H * 0.45, W * 0.25, 280, 'OSEDAY WORMS', 'ACID ROOTS', color=RED, t_rel=st)

    def shot_bone(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=3100.0)
        draw_whale_cutaway(c, W * 0.5, H * 0.5, s=1.4, t=t, xray=0.9, show_gills=False, beat=bp)
        scale_bar(c, 1180, 180, 560, clamp(st / 4.0), 'BONE DIGESTION', 'NO MOUTH', color=ORANGE)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=3200.0)
        draw_orca(c, W * 0.5, H * 0.5, s=1.4, t=t, xray=0.5, beat=bp)
        callout(c, W * 0.52, H * 0.44, W * 0.75, 290, 'SKELETON DISSOLVED', 'COMPLETE', color=GOLD, t_rel=st)

    shots = [
        (0.0, shot_worms),
        (C.cut(5), shot_bone),
        (C.cut(10), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw

def scene_c5(C):
    def shot_ice(c, t, st):
        bp = C.beat_pulse(t)
        sky_atmo_bg(c, t, alt_km=2.0 + st * 0.5)
        draw_plane_globe(c, W * 0.5, H * 0.52, s=1.3, t=t, beat=bp)
        callout(c, W * 0.5, H * 0.45, W * 0.25, 280, 'POLAR ICE', 'FREEZING', color=SKY, t_rel=st)

    def shot_bacteria(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='indigo')
        draw_submarine_cutaway(c, W * 0.5, H * 0.5, s=1.4, t=t, pressure_norm=0.2, xray=0.9, beat=bp)
        scale_bar(c, 1180, 180, 560, clamp(st / 4.0), 'BACTERIAL HALT', '0% GROWTH', color=MINT)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        sky_atmo_bg(c, t, alt_km=5.0)
        draw_orca(c, W * 0.5, H * 0.5, s=1.4, t=t, xray=0.8, beat=bp)
        callout(c, W * 0.52, H * 0.44, W * 0.75, 290, 'PERFECT PRESERVATION', 'COLD TRAP', color=GOLD, t_rel=st)

    shots = [
        (0.0, shot_ice),
        (C.cut(5), shot_bacteria),
        (C.cut(10), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw

def scene_c6(C):
    def shot_buoyancy(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=500.0 + st * 50.0)
        draw_whale_cutaway(c, W * 0.5, H * 0.52, s=1.4, t=t, xray=0.8, show_gills=False, beat=bp)
        callout(c, W * 0.5, H * 0.45, W * 0.25, 280, 'GAS ACCUMULATION', 'LIFT', color=CYAN, t_rel=st)

    def shot_gases(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=200.0)
        draw_octopus(c, W * 0.5, H * 0.5, s=1.4, t=t, punch=clamp(st / 2.0), xray=0.9, beat=bp)
        scale_bar(c, 1180, 180, 560, clamp(st / 4.0), 'BUOYANCY FORCE', 'POSITIVE', color=GREEN)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=50.0)
        draw_submarine_cutaway(c, W * 0.5, H * 0.5, s=1.4, t=t, pressure_norm=0.1, xray=0.9, beat=bp)
        callout(c, W * 0.52, H * 0.44, W * 0.75, 290, 'SURFACE FLOAT', 'RISEN', color=GOLD, t_rel=st)

    shots = [
        (0.0, shot_buoyancy),
        (C.cut(5), shot_gases),
        (C.cut(10), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw

def scene_c7(C):
    def shot_forensics(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=2000.0 + st * 30.0)
        draw_submarine_cutaway(c, W * 0.5, H * 0.52, s=1.4, t=t, pressure_norm=0.6, xray=0.9, beat=bp)
        callout(c, W * 0.5, H * 0.45, W * 0.25, 280, 'ROV EXPLORATION', 'HD CAMERAS', color=TEAL, t_rel=st)

    def shot_robots(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='coral')
        draw_octopus(c, W * 0.5, H * 0.5, s=1.4, t=t, punch=clamp(st / 2.0), xray=0.9, beat=bp)
        scale_bar(c, 1180, 180, 560, clamp(st / 4.0), 'EVIDENCE RECOVERY', 'EXTREME DEPTH', color=PINK)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=3500.0)
        draw_whale_cutaway(c, W * 0.5, H * 0.5, s=1.4, t=t, xray=0.9, show_gills=False, beat=bp)
        callout(c, W * 0.52, H * 0.44, W * 0.75, 290, 'DEEP RECOVERY', 'MAPPING', color=GOLD, t_rel=st)

    shots = [
        (0.0, shot_forensics),
        (C.cut(5), shot_robots),
        (C.cut(10), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw

def scene_c8(C):
    def shot_recap(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=3000.0 + st * 20.0)
        draw_whale_cutaway(c, W * 0.5, H * 0.52, s=1.4, t=t, xray=0.9, show_gills=False, beat=bp)
        callout(c, W * 0.5, H * 0.45, W * 0.25, 280, 'ELEMENTAL CYCLE', 'RECYCLED', color=PURPLE, t_rel=st)

    def shot_abyss(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=4000.0)
        draw_octopus(c, W * 0.5, H * 0.5, s=1.4, t=t, punch=clamp(st / 2.0), xray=0.9, beat=bp)
        scale_bar(c, 1180, 180, 560, clamp(st / 4.0), 'GLOBAL OCEAN', '60% EARTH', color=BLUE)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=3800.0)
        draw_submarine_cutaway(c, W * 0.5, H * 0.5, s=1.4, t=t, pressure_norm=0.95, xray=0.9, beat=bp)
        callout(c, W * 0.52, H * 0.44, W * 0.75, 290, 'THE FINAL ABYSS', 'COMPLETE', color=GOLD, t_rel=st)

    shots = [
        (0.0, shot_recap),
        (C.cut(5), shot_abyss),
        (C.cut(10), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw

def scene_outro(C):
    def draw(c, t):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=2000.0 + t * 50.0)
        draw_octopus(c, W * 0.5, H * 0.5, s=1.4, t=t, punch=clamp(t / 2.0), xray=0.9, beat=bp)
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
