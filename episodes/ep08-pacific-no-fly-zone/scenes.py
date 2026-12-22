# FILE: scenes.py
import math
import skia
from engine import *
from scenekit import *
from sciencekit import *

# Authoritative Sources:
# 1. NOAA - Ocean Exploration: Point Nemo & Marine Biodiversity (https://oceanexplorer.noaa.gov/)
# 2. NASA Orbital Debris Program Office - Point Nemo Spacecraft Cemetery (https://orbitaldebris.jsc.nasa.gov/)
# 3. FAA / ICAO - ETOPS Regulations & Long-Range Operational Standards (https://www.faa.gov/regulations_policies)

def scene_intro(C):
    def draw(c, t):
        bp = C.beat_pulse(t)
        sky_atmo_bg(c, t, alt_km=11.0)
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.0 + 0.05 * math.sin(t * 1.5))
        draw_plane_globe(c, W * 0.5, H * 0.52, s=1.3, t=t, beat=bp)
        c.restore()
        depth_meter(c, 1680, 180, 620, 11000.0, max_m=12000.0, label='ALTITUDE', color=ORANGE)
        callout(c, W * 0.52, H * 0.38, W * 0.72, 240, 'POINT NEMO', '2,688 KM TO LAND', color=ORANGE, t_rel=t)
    return draw

def scene_c1(C):
    def shot_surface(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=50.0 + st * 20.0)
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.0 + 0.04 * clamp(st / 5.0))
        draw_plane_globe(c, W * 0.5, H * 0.52, s=1.2, t=t, beat=bp)
        c.restore()
        scale_bar(c, 1180, 180, 560, clamp(st / 4.0), 'ISOLATION', 'MAXIMUM', color=ORANGE)
        callout(c, W * 0.48, H * 0.46, W * 0.24, 300, 'OCEANIC POLE', 'OF INACCESSIBILITY', color=SKY, t_rel=st)

    def shot_lab(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='teal')
        draw_submarine_cutaway(c, W * 0.48, H * 0.52, s=1.3, t=t, pressure_norm=clamp(st / 5.0), xray=0.9, beat=bp)
        pressure_gauge(c, 1620, 420, 140, 400.0 + st * 100.0, max_atm=1100.0, label='DEPTH ATM')
        callout(c, W * 0.48, H * 0.50, W * 0.72, 250, 'ABYSSAL PLAIN', '4,000 METERS', color=ORANGE, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=3800.0)
        draw_octopus(c, W * 0.50, H * 0.50, s=1.4, t=t, punch=clamp(st / 1.5), xray=0.85, beat=bp)
        callout(c, W * 0.52, H * 0.44, W * 0.75, 290, 'DEEP BIOME', 'PRISTINE & REMOTE', color=ORANGE, t_rel=st)

    shots = [
        (0.0, shot_surface),
        (C.cut(5), shot_lab),
        (C.cut(10), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw

def scene_c2(C):
    def shot_map(c, t, st):
        bp = C.beat_pulse(t)
        sky_atmo_bg(c, t, alt_km=10.0 + st * 0.5)
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.0 + 0.05 * math.sin(t * 1.2))
        draw_plane_globe(c, W * 0.5, H * 0.52, s=1.35, t=t, beat=bp)
        c.restore()
        scale_bar(c, 1180, 180, 560, clamp(st / 5.0), 'ETOPS RULE', '330 MIN LIMIT', color=ORANGE)
        callout(c, W * 0.48, H * 0.44, W * 0.22, 280, 'DIVERSION', 'SAFETY MARGIN', color=WHITE, t_rel=st)

    def shot_engine(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='indigo')
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.0)
        jet(c, W * 0.5, H * 0.52, s=1.5, rot=0.0)
        c.restore()
        pressure_gauge(c, 1620, 420, 140, 850.0, max_atm=1000.0, label='THRUST PSI')
        callout(c, W * 0.48, H * 0.50, W * 0.72, 250, 'TWIN ENGINES', 'REDUNDANCY', color=ORANGE, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        sky_atmo_bg(c, t, alt_km=12.0)
        draw_plane_globe(c, W * 0.50, H * 0.50, s=1.45, t=t, beat=bp)
        callout(c, W * 0.52, H * 0.44, W * 0.75, 290, 'SAFE CORRIDOR', 'CERTIFIED PATH', color=ORANGE, t_rel=st)

    shots = [
        (0.0, shot_map),
        (C.cut(5), shot_engine),
        (C.cut(10), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw

def scene_c3(C):
    def shot_atmo(c, t, st):
        bp = C.beat_pulse(t)
        sky_atmo_bg(c, t, alt_km=12.0 + st * 0.4)
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.0 + 0.04 * math.cos(t * 1.4))
        draw_plane_globe(c, W * 0.5, H * 0.52, s=1.3, t=t, beat=bp)
        c.restore()
        scale_bar(c, 1180, 180, 560, clamp(st / 5.0), 'JET STREAM', '400 KM/H', color=ORANGE)
        callout(c, W * 0.48, H * 0.45, W * 0.25, 290, 'WINDS', 'HIGH TROPOSPHERE', color=SKY, t_rel=st)

    def shot_lab(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='coral')
        jet(c, W * 0.5, H * 0.52, s=1.4, rot=15.0)
        pressure_gauge(c, 1620, 420, 140, 400.0, max_atm=500.0, label='AIRSPEED')
        callout(c, W * 0.48, H * 0.50, W * 0.72, 250, 'HEADWIND', 'FUEL DRAG', color=ORANGE, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        sky_atmo_bg(c, t, alt_km=13.0)
        draw_plane_globe(c, W * 0.5, H * 0.50, s=1.4, t=t, beat=bp)
        callout(c, W * 0.52, H * 0.44, W * 0.75, 290, 'ATMOSPHERE', 'GLOBAL DYNAMICS', color=ORANGE, t_rel=st)

    shots = [
        (0.0, shot_atmo),
        (C.cut(5), shot_lab),
        (C.cut(10), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw

def scene_c4(C):
    def shot_space(c, t, st):
        bp = C.beat_pulse(t)
        sky_atmo_bg(c, t, alt_km=90.0 + st * 5.0)
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.0 + 0.05 * math.sin(t * 1.1))
        iss(c, W * 0.5, H * 0.5, s=1.2, rot=t * 10)
        c.restore()
        scale_bar(c, 1180, 180, 560, clamp(st / 5.0), 'ORBITAL DUMP', '260+ CRAFT', color=ORANGE)
        callout(c, W * 0.48, H * 0.45, W * 0.25, 290, 'MIR & STATIONS', 'CONTROLLED ENTRY', color=WHITE, t_rel=st)

    def shot_ocean(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=3500.0 + st * 100.0)
        draw_submarine_cutaway(c, W * 0.48, H * 0.52, s=1.3, t=t, pressure_norm=0.8, xray=0.9, beat=bp)
        pressure_gauge(c, 1620, 420, 140, 950.0, max_atm=1100.0, label='SEAFLOOR')
        callout(c, W * 0.48, H * 0.50, W * 0.72, 250, 'TITANIUM GRAVE', 'REMOTE DEBRIS', color=ORANGE, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=4000.0)
        draw_octopus(c, W * 0.5, H * 0.5, s=1.4, t=t, punch=1.0, xray=0.9, beat=bp)
        callout(c, W * 0.52, H * 0.44, W * 0.75, 290, 'SPACECRAFT CEMETERY', 'DEEP SEAFLOOR', color=ORANGE, t_rel=st)

    shots = [
        (0.0, shot_space),
        (C.cut(5), shot_ocean),
        (C.cut(10), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw

def scene_c5(C):
    def shot_volcano(c, t, st):
        bp = C.beat_pulse(t)
        earth_strata_bg(c, t)
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.0 + 0.04 * math.sin(t * 1.3))
        draw_plane_globe(c, W * 0.5, H * 0.52, s=1.3, t=t, beat=bp)
        c.restore()
        scale_bar(c, 1180, 180, 560, clamp(st / 5.0), 'MAGMA MELT', '1100 DEG C', color=RED)
        callout(c, W * 0.48, H * 0.45, W * 0.25, 290, 'RING OF FIRE', 'SUBMARINE ASH', color=ORANGE, t_rel=st)

    def shot_turbine(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='coral')
        jet(c, W * 0.5, H * 0.52, s=1.4, rot=0.0)
        pressure_gauge(c, 1620, 420, 140, 1100.0, max_atm=1200.0, label='TEMP C')
        callout(c, W * 0.48, H * 0.50, W * 0.72, 250, 'GLASS TRANSITION', 'TURBINE FAILURE', color=RED, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        sky_atmo_bg(c, t, alt_km=10.0)
        draw_plane_globe(c, W * 0.5, H * 0.50, s=1.4, t=t, beat=bp)
        callout(c, W * 0.52, H * 0.44, W * 0.75, 290, 'VOLCANIC HAZARD', 'AVOIDANCE ZONES', color=ORANGE, t_rel=st)

    shots = [
        (0.0, shot_volcano),
        (C.cut(5), shot_turbine),
        (C.cut(10), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw

def scene_c6(C):
    def shot_mag(c, t, st):
        bp = C.beat_pulse(t)
        sky_atmo_bg(c, t, alt_km=15.0)
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.0 + 0.05 * math.sin(t * 1.5))
        draw_plane_globe(c, W * 0.5, H * 0.52, s=1.35, t=t, beat=bp)
        c.restore()
        scale_bar(c, 1180, 180, 560, clamp(st / 5.0), 'SOUTH PACIFIC', 'MAGNETIC DIP', color=PURPLE)
        callout(c, W * 0.48, H * 0.45, W * 0.25, 290, 'FIELD ANOMALY', 'RADIATION BELT', color=PINK, t_rel=st)

    def shot_lab(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='indigo')
        jet(c, W * 0.5, H * 0.52, s=1.4, rot=0.0)
        pressure_gauge(c, 1620, 420, 140, 200.0, max_atm=1000.0, label='TESLA FLUX')
        callout(c, W * 0.48, H * 0.50, W * 0.72, 250, 'AVOIDANCE', 'NAVIGATION SAFE', color=ORANGE, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        sky_atmo_bg(c, t, alt_km=12.0)
        draw_plane_globe(c, W * 0.5, H * 0.5, s=1.4, t=t, beat=bp)
        callout(c, W * 0.52, H * 0.44, W * 0.75, 290, 'MAGNETIC NULL', 'SATELLITE GLITCH', color=ORANGE, t_rel=st)

    shots = [
        (0.0, shot_mag),
        (C.cut(5), shot_lab),
        (C.cut(10), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw

def scene_c7(C):
    def shot_med(c, t, st):
        bp = C.beat_pulse(t)
        sky_atmo_bg(c, t, alt_km=11.0)
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.0 + 0.04 * math.sin(t * 1.2))
        draw_plane_globe(c, W * 0.5, H * 0.52, s=1.3, t=t, beat=bp)
        c.restore()
        scale_bar(c, 1180, 180, 560, clamp(st / 5.0), 'MEDICAL DIVERT', 'HIGH COST', color=RED)
        callout(c, W * 0.48, H * 0.45, W * 0.25, 290, 'EMERGENCY', 'OPEN OCEAN', color=ORANGE, t_rel=st)

    def shot_lab(c, t, st):
        bp = C.beat_pulse(t)
        lab_cutaway_bg(c, t, theme='teal')
        jet(c, W * 0.5, H * 0.52, s=1.4, rot=0.0)
        pressure_gauge(c, 1620, 420, 140, 600.0, max_atm=1000.0, label='FUEL LOAD')
        callout(c, W * 0.48, H * 0.50, W * 0.72, 250, 'DIVERSION TIME', 'HOURS AWAY', color=ORANGE, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        sky_atmo_bg(c, t, alt_km=12.0)
        draw_plane_globe(c, W * 0.5, H * 0.5, s=1.4, t=t, beat=bp)
        callout(c, W * 0.52, H * 0.44, W * 0.75, 290, 'SAFETY FIRST', 'ALTERNATE PORTS', color=ORANGE, t_rel=st)

    shots = [
        (0.0, shot_med),
        (C.cut(5), shot_lab),
        (C.cut(10), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw

def scene_c8(C):
    def shot_econ(c, t, st):
        bp = C.beat_pulse(t)
        sky_atmo_bg(c, t, alt_km=10.0)
        c.save()
        cam(c, W * 0.5, H * 0.5, 1.0 + 0.05 * math.sin(t * 1.4))
        draw_plane_globe(c, W * 0.5, H * 0.52, s=1.35, t=t, beat=bp)
        c.restore()
        scale_bar(c, 1180, 180, 560, clamp(st / 5.0), 'FUEL ECONOMY', 'MILLIONS SAVED', color=GREEN)
        callout(c, W * 0.48, H * 0.45, W * 0.25, 290, 'LOGIC', 'PRACTICAL ROUTES', color=ORANGE, t_rel=st)

    def shot_payoff(c, t, st):
        bp = C.beat_pulse(t)
        sky_atmo_bg(c, t, alt_km=12.0)
        draw_plane_globe(c, W * 0.5, H * 0.50, s=1.45, t=t, beat=bp)
        callout(c, W * 0.52, H * 0.44, W * 0.75, 290, 'OPTIMAL FLIGHT', 'ECONOMIC REALITY', color=ORANGE, t_rel=st)

    shots = [
        (0.0, shot_econ),
        (C.cut(5), shot_payoff),
    ]
    def draw(c, t):
        run_shots(c, t, shots)
    return draw

def scene_outro(C):
    def draw(c, t):
        bp = C.beat_pulse(t)
        ocean_depth_bg(c, t, depth_m=2000.0 + t * 100.0)
        draw_octopus(c, W * 0.5, H * 0.5, s=1.35, t=t, punch=1.0, xray=0.9, beat=bp)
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
