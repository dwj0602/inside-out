# FILE: sfx.py
"""Episode 5: "Why Wild Orcas Keep Handing Us Dead Fish" sound cues."""


def cues(m):
    L, D, put = m.L, m.D, m.put
    put(m.rumble(4.0), L('intro', 0), 0.5)
    put(m.whoosh(1.0, 0.8), L('intro', 1) - 0.2, 0.45)

    put(m.splash(), L('c1', 0) + 1.0, 0.4)
    put(m.whoosh(0.9, 1.2), L('c1', 2) - 0.1, 0.5)
    put(m.ding(1319, 1.0), L('c1', 5), 0.4)

    put(m.whoosh(1.2, 0.7), L('c2', 0) + 0.4, 0.45)
    put(m.ding(1568, 1.0), L('c2', 6), 0.4)

    put(m.crackle(1.5), L('c3', 0) + 0.5, 0.35)
    put(m.ding(1319, 1.0), L('c3', 6), 0.4)

    put(m.beep(1760, 0.3), L('c4', 0) + 1.0, 0.3)
    put(m.boom(1.0), L('c4', 6), 0.55)

    put(m.whoosh(1.4, 0.8), L('c5', 0) + 0.3, 0.45)
    put(m.ding(1568, 1.0), L('c5', 6), 0.4)

    put(m.popfx(), L('c6', 0) + 0.3, 0.45)
    put(m.ding(1319, 1.0), L('c6', 6), 0.4)

    put(m.beep(880, 0.10), L('c7', 1) + 0.3, 0.35)
    put(m.ding(1568, 1.0), L('c7', 6), 0.4)

    put(m.whoosh(1.8, 0.6), L('c8', 2) + 0.3, 0.55)
    put(m.boom(1.2), L('c8', 6), 0.5)

    put(m.popfx(), L('outro', 0))
    put(m.popfx(), L('outro', 1) + 0.5)
