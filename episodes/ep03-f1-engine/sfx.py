"""Episode 3 (F1 engine) sound cues. Loaded by engine/mix.py.

L(scene, i) = start time (s) of line i in that scene, D(scene, i) = its duration.
Chapter whooshes/booms, the title boom and fact-card dings are added automatically; only extras here.
"""


def DRIVE(L, D):
    # double-time hats under the start, the last straight and the pass
    return [(L('c2', 9) + D('c2', 9) * 0.5, L('c2', 10) + D('c2', 10) + 0.3),
            (L('c8', 7), L('c8', 8) + D('c8', 8) + 0.3)]


def STOPS(L, D):
    # silent beats before the two guess reveals and before "won it by slowing down"
    return [(L('c4', 6) - 0.5, L('c4', 6) + 0.2), (L('c2', 6) - 0.4, L('c2', 6) + 0.1),
            (L('c8', 9) - 0.4, L('c8', 9) + 0.1)]


ARP_QUIET = ('c8', 9)


def cues(m):
    L, D, put = m.L, m.D, m.put
    # cold open: engine roar, the low battery beeps, the charging fizz, the title scan
    put(m.rumble(4.6), L('open', 0) + 0.1, 0.5)
    for i in range(3):
        put(m.beep(988, 0.10), L('open', 1) + 1.6 + i * 0.35, 0.35)
    put(m.whoosh(1.0, 0.8), L('open', 2) - 0.2, 0.45)
    put(m.crackle(1.6), L('open', 4) + 1.0, 0.35)
    put(m.whoosh(1.6, 0.6), L('open', 5) + 0.2, 0.45)

    # the engine: bottle fill, rewind, rev up, injector spray, sub ping, radio
    put(m.splash(), L('c1', 0) + 3.2, 0.4)
    put(m.whoosh(0.9, 1.2), L('c1', 1) - 0.1, 0.5)
    put(m.rumble(D('c1', 3) + D('c1', 4)), L('c1', 3), 0.45)
    put(m.crackle(1.2), L('c1', 6) + 0.6, 0.4)
    put(m.beep(988, 0.14), L('c1', 7) + 0.8, 0.3)
    put(m.beep(1175, 0.08), L('c1', 9) + 0.1, 0.35)
    put(m.beep(1175, 0.08), L('c1', 9) + 0.25, 0.35)

    # the turbo: blue flashes, spool-up, DELETED stamp, start lights, launch
    for i in range(5):
        put(m.beep(660, 0.10), L('c2', 0) + 0.4 + i * 0.8, 0.3)
    put(m.whoosh(2.0, 1.4), L('c2', 2) + 0.4, 0.45)
    put(m.popfx(), L('c2', 5), 0.6)
    put(m.clunk(), L('c2', 7) + 2.9, 0.7)
    for i in range(5):
        put(m.beep(440, 0.12), L('c2', 10) - 0.12 + i * 0.45, 0.35)
    put(m.whoosh(1.2, 0.7), L('c2', 10) + 2.6, 0.55)

    # the brakes: heat crackle, braking boards, jolt, generator hum, the energy pouring in
    put(m.crackle(2.4), L('c3', 0) + 0.8, 0.35)
    put(m.whoosh(1.4, 0.5), L('c3', 1) + 0.6, 0.5)
    put(m.clunk(), L('c3', 2) + 0.05, 0.8)
    put(m.buzz(0.6), L('c3', 4) + 2.3, 0.35)
    put(m.ding(1319, 1.0), L('c3', 6) + 1.0, 0.4)
    put(m.whoosh(1.0, 1.0), L('c3', 10) + 0.4, 0.4)

    # the battery: microwave beep, stopwatch ticks, the 11-second reveal, radio
    put(m.beep(1760, 0.3), L('c4', 0) + 4.6, 0.3)
    for i in range(4):
        put(m.beep(1568, 0.04), L('c4', 4) + 0.6 + i * 0.5, 0.3)
    put(m.boom(1.0), L('c4', 6), 0.55)
    put(m.beep(1175, 0.08), L('c4', 8) + 0.1, 0.35)
    put(m.whoosh(1.2, 0.8), L('c4', 9) + 1.0, 0.45)

    # the MGU-K: push, motor flip, x3, the fade
    put(m.whoosh(1.4, 0.8), L('c5', 0) + 0.3, 0.45)
    put(m.buzz(0.5), L('c5', 1) + 1.3, 0.35)
    put(m.popfx(), L('c5', 4), 0.6)
    put(m.whoosh(1.6, 0.4), L('c5', 7) + 0.1, 0.4)
    put(m.popfx(), L('c5', 10) + 0.8, 0.5)

    # the fuel: icons popping, the top hat, bars, four engines
    for i in range(3):
        put(m.popfx(), L('c6', 0) + 0.3 + i * 0.6, 0.45)
    put(m.popfx(), L('c6', 1) + 1.2, 0.6)
    put(m.clunk(), L('c6', 5), 0.6)
    for i in range(4):
        put(m.popfx(), L('c6', 9) + 0.3 + i * 0.35, 0.45)

    # low battery: warning beeps, radio, the pass, the rule change
    for i in range(4):
        put(m.beep(880, 0.10), L('c7', 1) + 0.3 + i * 0.66, 0.35)
    put(m.beep(1175, 0.08), L('c7', 3) + 0.1, 0.35)
    put(m.buzz(0.6), L('c7', 6) + 1.6, 0.35)
    put(m.whoosh(1.4, 0.7), L('c7', 8) + 0.4, 0.5)
    put(m.clunk(), L('c7', 9) + 2.0, 0.5)

    # overtake: arming, the extra energy, radio, boost, the pass, the win
    put(m.ding(1568, 1.0), L('c8', 2) + 1.6, 0.4)
    put(m.popfx(), L('c8', 3) + 0.5, 0.5)
    put(m.beep(1175, 0.08), L('c8', 6) + 0.1, 0.35)
    put(m.boom(1.2), L('c8', 7) + 0.6, 0.5)
    put(m.whoosh(1.8, 0.6), L('c8', 8) + 0.3, 0.55)
    put(m.boom(1.4), L('c8', 9), 0.6)

    put(m.popfx(), L('close', 1))
    put(m.popfx(), L('close', 2) + 0.8)
