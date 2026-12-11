"""Episode 2 (nuclear submarine) sound cues. Loaded by engine/mix.py.

L(scene, i) = start time (s) of line i in that scene, D(scene, i) = its duration.
Chapter whooshes/booms, the title boom and fact-card dings are added automatically; only extras here.
"""


def DRIVE(L, D):
    # kick/hat drive under the emergency blow and the race to the surface
    return [(L('c9', 3), L('c9', 4) + D('c9', 4) + 0.4)]


ARP_QUIET = ('c9', 6)


def cues(m):
    L, D, put = m.L, m.D, m.put
    # cold open: deep-water pressure, people, the ice crack
    put(m.rumble(3.8), L('open', 0) + 0.3, 0.45)
    for i in range(3):
        put(m.popfx(), L('open', 2) + 0.15 + i * D('open', 2) * 0.28, 0.5)
    put(m.crackle(1.2), L('open', 4) + D('open', 4) * 0.8, 0.6)

    # hull: Arkansas at sea, the redaction, the elephants landing
    put(m.splash(), L('c1', 2) + 0.4, 0.5)
    put(m.clunk(), L('c1', 4) + 0.1, 0.7)
    for i in range(4):
        put(m.clunk(), L('c1', 8) + 0.1 + i * 0.45, 0.45)

    # diving: tanks flood, vent opens, sub slips under
    put(m.splash(), L('c2', 0) + 0.6, 0.6)
    put(m.whoosh(1.2, 0.6), L('c2', 3) + 0.2, 0.5)
    put(m.splash(), L('c2', 3) + 1.2, 0.5)
    put(m.whoosh(1.6, 0.5), L('c2', 4) + 0.4, 0.45)

    # reactor: atoms split, turbines spin, NEVER
    put(m.crackle(1.0), L('c3', 0) + 2.0, 0.45)
    put(m.rumble(D('c3', 3) + 0.4), L('c3', 3), 0.4)
    put(m.boom(1.2), L('c3', 8), 0.55)

    # propulsor: the redaction stamp, the noise-absorbing tiles
    put(m.clunk(), L('c4', 5) + 0.1, 0.7)
    for i in range(3):
        put(m.beep(1175, 0.10), L('c4', 9) + 0.3 + i * 1.8, 0.35)

    # sonar: pings and listening
    for i in range(3):
        put(m.beep(988, 0.14), L('c5', 2) + 0.4 + i * 1.3, 0.35)
    for i in range(3):
        put(m.popfx(), L('c5', 7) + 0.4 + i * 1.0, 0.45)
    put(m.popfx(), L('c5', 9) + D('c5', 9) * 0.8, 0.6)

    # air and water: boiling, electrolysis fizz, scrubber
    put(m.splash(), L('c6', 1) + 0.4, 0.4)
    put(m.crackle(D('c6', 4)), L('c6', 4), 0.35)
    put(m.whoosh(1.0, 0.8), L('c6', 7) + D('c6', 7) * 0.5, 0.45)

    # masts: masts slide up, guess, the controller reveal
    put(m.whoosh(1.4, 0.7), L('c7', 1) + 0.3, 0.45)
    put(m.popfx(), L('c7', 6), 0.7)
    put(m.ding(1568, 1.2), L('c7', 9) + 1.4, 0.45)

    # life aboard: clock ticks, food stamp, PRIORITIES
    for i in range(4):
        put(m.beep(1760, 0.05), L('c8', 2) + 2.0 + i * 0.5, 0.3)
    put(m.clunk(), L('c8', 6) + 0.9, 0.6)
    put(m.clunk(), L('c8', 9), 0.8)

    # surfacing: blow, breach, ice
    put(m.whoosh(1.8, 0.5), L('c9', 2) + 0.5, 0.45)
    put(m.rumble(D('c9', 3) + 0.6), L('c9', 3) + 0.4, 0.6)
    put(m.splash(), L('c9', 4) + D('c9', 4) + 0.1, 0.8)
    put(m.crackle(1.4), L('c9', 6) + 1.2, 0.7)
    put(m.clunk(), L('c9', 6) + 1.7, 0.6)

    put(m.popfx(), L('close', 1))
    put(m.popfx(), L('close', 2) + 0.8)
