# FILE: sfx.py
"""Episode 21: Inside How Dolphins Sleep With Half Their Brain Awake sound cues. Loaded by engine/mix.py."""


def cues(m):
    L, D, put = m.L, m.D, m.put

    # intro
    put(m.rumble(4.0), L('intro', 0), 0.5)
    put(m.whoosh(1.2, 0.8), L('intro', 1), 0.4)
    put(m.ding(1319, 1.0), L('intro', 2), 0.4)

    # c1
    put(m.whoosh(1.0, 0.6), L('c1', 0), 0.4)
    put(m.splash(), L('c1', 2), 0.45)
    put(m.beep(880, 0.1), L('c1', 5), 0.3)
    put(m.boom(1.0), L('c1', 10), 0.5)

    # c2
    put(m.whoosh(1.2, 0.7), L('c2', 0), 0.4)
    put(m.beep(988, 0.12), L('c2', 4), 0.3)
    put(m.boom(1.1), L('c2', 9), 0.55)

    # c3
    put(m.crackle(1.5), L('c3', 0), 0.35)
    put(m.clunk(), L('c3', 3), 0.5)
    put(m.ding(1568, 1.0), L('c3', 8), 0.4)

    # c4
    put(m.beep(1760, 0.2), L('c4', 0), 0.3)
    put(m.rumble(2.0), L('c4', 5), 0.4)
    put(m.boom(1.2), L('c4', 10), 0.6)

    # c5
    put(m.whoosh(1.4, 0.8), L('c5', 0), 0.45)
    put(m.buzz(0.5), L('c5', 4), 0.35)
    put(m.ding(1319, 1.0), L('c5', 9), 0.4)

    # c6
    put(m.popfx(), L('c6', 0), 0.4)
    put(m.whoosh(1.2, 0.6), L('c6', 5), 0.45)
    put(m.boom(1.0), L('c6', 10), 0.5)

    # c7
    put(m.beep(660, 0.15), L('c7', 1), 0.3)
    put(m.buzz(0.6), L('c7', 6), 0.35)
    put(m.ding(1175, 1.0), L('c7', 11), 0.4)

    # c8
    put(m.rumble(3.0), L('c8', 0), 0.5)
    put(m.whoosh(1.5, 0.7), L('c8', 5), 0.5)
    put(m.boom(1.4), L('c8', 10), 0.6)

    # outro
    put(m.popfx(), L('outro', 0), 0.4)
    put(m.ding(1760, 1.2), L('outro', 1), 0.5)
