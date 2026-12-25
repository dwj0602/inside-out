# FILE: sfx.py
"""Episode 15 sound cues. Loaded by engine/mix.py."""


def cues(m):
    L, D, put = m.L, m.D, m.put
    put(m.rumble(4.0), L('intro', 0), 0.5)
    put(m.whoosh(1.2, 0.8), L('intro', 1), 0.4)

    for i in range(3):
        put(m.popfx(), L('c1', i * 3) + 0.2, 0.4)
    put(m.ding(1319, 1.0), L('c1', 11), 0.5)

    put(m.whoosh(1.0, 0.6), L('c2', 0), 0.4)
    put(m.boom(1.0), L('c2', 11), 0.5)

    put(m.crackle(1.5), L('c3', 0), 0.4)
    put(m.ding(1568, 1.0), L('c3', 11), 0.5)

    put(m.whoosh(1.2, 0.5), L('c4', 0), 0.4)
    put(m.popfx(), L('c4', 11), 0.5)

    put(m.buzz(0.6), L('c5', 0), 0.4)
    put(m.ding(1760, 1.0), L('c5', 11), 0.5)

    put(m.whoosh(1.0, 0.7), L('c6', 0), 0.4)
    put(m.popfx(), L('c6', 11), 0.5)

    put(m.clunk(), L('c7', 0), 0.4)
    put(m.ding(1319, 1.0), L('c7', 11), 0.5)

    put(m.rumble(2.0), L('c8', 0), 0.4)
    put(m.boom(1.2), L('c8', 11), 0.5)

    put(m.whoosh(1.5, 0.8), L('outro', 0), 0.4)
