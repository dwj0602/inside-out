"""Episode 4 (stealth bomber) sound cues. Loaded by engine/mix.py.

L(scene, i) = start time (s) of line i in that scene, D(scene, i) = its duration.
Chapter whooshes/booms, the title boom and fact-card dings are added automatically; only extras here.
"""


def DRIVE(L, D):
    # double-time hats under "feeling invisible" and the B-21 reveal
    return [(L('c7', 7), L('c7', 7) + D('c7', 7) + 0.2),
            (L('c9', 8), L('c9', 9) + D('c9', 9) + 0.3)]


def STOPS(L, D):
    # silent beats before the guess reveal, "Classified." and the "Better." moment
    return [(L('c2', 6) - 0.4, L('c2', 6) + 0.1), (L('c2', 9) - 0.4, L('c2', 9) + 0.1),
            (L('c8', 8) - 0.3, L('c8', 8) + 0.1)]


ARP_QUIET = ('c9', 7)


def cues(m):
    L, D, put = m.L, m.D, m.put
    # cold open: engine rumble, radar pings, the question, the fleet pop-ins, the title scan
    put(m.rumble(4.4), L('open', 0) + 0.1, 0.4)
    for i in range(3):
        put(m.beep(1320, 0.08), L('open', 0) + 2.7 + i * 0.6, 0.25)
    put(m.whoosh(1.0, 0.8), L('open', 2) - 0.2, 0.45)
    put(m.popfx(), L('open', 3) + 0.3, 0.4)
    put(m.whoosh(1.6, 0.6), L('open', 5) + 0.2, 0.45)

    # the radar: pings, thermos pour, canyon shout, round-trip tick, lock-on beeps
    for i in range(3):
        put(m.beep(1320, 0.08), L('c1', 0) + 0.6 + i * 0.9, 0.25)
    put(m.splash(), L('c1', 2) + 1.6, 0.3)
    put(m.whoosh(0.8, 1.2), L('c1', 3) + 0.2, 0.4)
    put(m.beep(988, 0.12), L('c1', 6) + 3.2, 0.3)
    put(m.beep(1175, 0.08), L('c1', 7) + 1.0, 0.35)
    put(m.beep(1175, 0.08), L('c1', 7) + 1.15, 0.35)

    # the math: shrinking blip, out-and-back, the guess, the reveal, the stamp
    put(m.whoosh(1.2, 0.6), L('c2', 0) + 1.2, 0.35)
    put(m.whoosh(0.9, 1.2), L('c2', 1) + 0.2, 0.4)
    put(m.popfx(), L('c2', 5), 0.6)
    put(m.boom(1.0), L('c2', 6), 0.5)
    put(m.clunk(), L('c2', 9) + 0.05, 0.8)

    # the shape: corner flash, light ray, rays out, computer error, diamond, edges flash
    put(m.ding(1568, 0.8), L('c3', 2) + 0.6, 0.3)
    put(m.whoosh(1.0, 1.0), L('c3', 3) + 0.6, 0.35)
    put(m.whoosh(1.2, 0.7), L('c3', 4) + 0.2, 0.4)
    put(m.buzz(0.5), L('c3', 6) + 2.4, 0.3)
    put(m.popfx(), L('c3', 7) + 0.5, 0.45)
    put(m.ding(1760, 0.8), L('c3', 9) + 0.8, 0.3)

    # the edges: knife glint, beams, the open panel, rays bending away
    put(m.ding(2093, 1.0), L('c4', 1) + 0.8, 0.3)
    put(m.whoosh(1.0, 1.0), L('c4', 3) + 0.2, 0.35)
    put(m.clunk(), L('c4', 8) + 0.4, 0.6)
    put(m.beep(988, 0.12), L('c4', 8) + 0.9, 0.3)

    # the skin: wave absorbed, hangar door, people, tools, would you
    put(m.whoosh(1.4, 0.5), L('c5', 2) + 0.2, 0.35)
    put(m.rumble(1.6), L('c5', 4) + 0.2, 0.3)
    for i in range(3):
        put(m.popfx(), L('c5', 6) + 0.3 + i * 0.8, 0.35)
    put(m.boom(1.2), L('c5', 8) + 0.1, 0.4)

    # the engines: spool-up, SUVs, fan glint, air in, frown
    put(m.rumble(D('c6', 1)), L('c6', 1), 0.4)
    for i in range(4):
        put(m.popfx(), L('c6', 2) + 0.2 + i * 0.25, 0.3)
    put(m.ding(1568, 0.8), L('c6', 4) + 0.3, 0.3)
    put(m.whoosh(1.4, 0.6), L('c6', 6) + 0.2, 0.35)
    put(m.crackle(2.4), L('c6', 9) + 0.3, 0.35)

    # the heat: torch glow, cool air rush, tiles, warning light
    put(m.crackle(2.0), L('c7', 0) + 0.4, 0.35)
    put(m.whoosh(1.6, 0.6), L('c7', 1) + 0.4, 0.4)
    put(m.popfx(), L('c7', 3) + 1.2, 0.35)
    for i in range(3):
        put(m.beep(880, 0.14), L('c7', 8) + 0.2 + i * 0.33, 0.35)

    # the contrail: wind, freeze, alert beeps, climb, "Better."
    put(m.whoosh(2.4, 0.5), L('c8', 0) + 0.4, 0.35)
    put(m.ding(2349, 1.0), L('c8', 2) + 1.8, 0.3)
    for i in range(3):
        put(m.beep(988, 0.12), L('c8', 6) + 0.4 + i * 0.33, 0.35)
    put(m.whoosh(1.6, 0.8), L('c8', 7) + 0.6, 0.4)

    # the long haul: clock ticks, snore-free cot, tanker boom clunk, empty thermos, B-21 reveal
    for i in range(6):
        put(m.beep(1760, 0.04), L('c9', 0) + 0.4 + i * 0.5, 0.2)
    put(m.clunk(), L('c9', 5) + 0.6, 0.5)
    put(m.splash(), L('c9', 6) + 0.3, 0.3)
    put(m.boom(1.4), L('c9', 8) + 0.6, 0.45)
