"""Episode 1 (aircraft carrier) sound cues. Loaded by engine/mix.py.

L(scene, i) = start time (s) of line i in that scene, D(scene, i) = its duration.
Chapter whooshes/booms, the title boom and fact-card dings are added automatically; only extras here.
"""


def DRIVE(L, D):
    # kick/hat drive under the cold-open landing and the EMALS launch
    return [(L('open', 0) + 0.4, L('open', 1) + D('open', 1)), (L('catapult', 9), L('catapult', 9) + 3.8)]


ARP_QUIET = ('wires', 7)


def cues(m):
    L, D, put = m.L, m.D, m.put
    # cold open: approach, touchdown, rollout on the wire, catch + launch
    put(m.whoosh(1.4, 0.7), L('open', 0) + 0.8, 0.6)
    put(m.clunk(), L('open', 0) + 2.6, 0.9)
    put(m.rumble(3.6), L('open', 0) + 2.6, 0.6)
    put(m.whoosh(1.0, 1.0), L('open', 2) + 0.9, 0.5)
    put(m.rumble(2.4), L('open', 4), 0.4)

    # hull: ship settles into the water, keel unit set down
    put(m.splash(), L('hull', 2) + D('hull', 2) * 0.4, 0.7)
    put(m.clunk(), L('hull', 8) + 2.7, 0.8)

    # reactors: turbines spin up, power flows to the base
    put(m.rumble(D('reactor', 4) + 0.5), L('reactor', 4), 0.45)
    put(m.crackle(D('reactor', 7) + 0.4), L('reactor', 7), 0.5)
    for i in range(3):
        put(m.popfx(), L('reactor', 8) + 0.3 + i * 0.6, 0.6)

    # propellers: launch off the bow
    put(m.whoosh(1.2, 0.9), L('props', 9) + 0.4, 0.6)

    # crew: water boiling, icons popping in
    put(m.splash(), L('crew', 3) + 0.4, 0.5)
    for i in range(5):
        put(m.popfx(), L('crew', 7) + D('crew', 7) * (0.08 + i * 0.17), 0.6)

    # island: radio to the jet
    for i in range(2):
        put(m.beep(1320, 0.12), L('island', 4) + 0.3 + i * 0.25, 0.4)

    # flight deck: launches and the bolter
    put(m.whoosh(1.0, 1.0), L('deck', 3) + 0.3, 0.5)
    put(m.whoosh(1.0, 1.0), L('deck', 3) + 1.0, 0.5)
    put(m.whoosh(1.6, 0.7), L('deck', 5) + 0.6, 0.5)

    # catapult: launch, energy burst, launch at 150 mph, ready again
    put(m.whoosh(1.2, 1.0), L('catapult', 0) + 0.9, 0.6)
    put(m.crackle(2.6), L('catapult', 8), 0.55)
    put(m.whoosh(2.0, 1.0), L('catapult', 9) + 1.5, 0.7)
    put(m.ding(1568, 1.4), L('catapult', 10) + 2.6, 0.6)

    # landing: touchdown, full power, bolter
    put(m.clunk(), L('landing', 7) + 2.8, 0.9)
    put(m.rumble(2.5), L('landing', 9), 0.55)
    put(m.whoosh(1.8, 0.8), L('landing', 10) + 0.5, 0.6)

    # wires: snag, rollout, cable rewinds, next launch
    put(m.clunk(), L('wires', 4) + 0.1, 0.9)
    put(m.rumble(4.2), L('wires', 7) + 0.2, 0.55)
    put(m.whoosh(0.6, 1.2), L('wires', 9) + 0.5, 0.4)
    put(m.whoosh(1.2, 1.0), L('wires', 10) + 0.3, 0.6)

    put(m.popfx(), L('close', 1))
    put(m.popfx(), L('close', 2) + 0.8)
