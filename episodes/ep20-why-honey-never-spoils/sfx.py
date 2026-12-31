# FILE: sfx.py
"""Episode 20 sound cues. Loaded by engine/mix.py."""


def cues(m):
    L, D, put = m.L, m.D, m.put
    put(m.rumble(4.0), L('intro', 0), 0.5)
    put(m.whoosh(1.0, 0.8), L('intro', 1), 0.45)

    put(m.splash(), L('c1', 0), 0.4)
    put(m.whoosh(0.9, 1.2), L('c1', 5), 0.5)
    put(m.ding(1319, 1.0), L('c1', 10), 0.4)

    put(m.beep(880, 0.1), L('c2', 0), 0.3)
    put(m.whoosh(1.2, 0.8), L('c2', 5), 0.45)
    put(m.ding(1568, 1.0), L('c2', 10), 0.4)

    put(m.crackle(1.2), L('c3', 0), 0.4)
    put(m.buzz(0.5), L('c3', 5), 0.35)
    put(m.ding(1319, 1.0), L('c3', 10), 0.4)

    put(m.beep(1175, 0.08), L('c4', 0), 0.35)
    put(m.whoosh(1.4, 0.7), L('c4', 5), 0.5)
    put(m.boom(1.0), L('c4', 10), 0.55)

    put(m.whoosh(1.0, 1.0), L('c5', 0), 0.4)
    put(m.popfx(), L('c5', 5), 0.6)
    put(m.ding(1568, 1.0), L('c5', 10), 0.4)

    put(m.popfx(), L('c6', 0), 0.45)
    put(m.clunk(), L('c6', 5), 0.6)
    put(m.ding(1319, 1.0), L('c6', 10), 0.4)

    put(m.beep(988, 0.1), L('c7', 0), 0.35)
    put(m.whoosh(1.2, 0.8), L('c7', 5), 0.45)
    put(m.ding(1568, 1.0), L('c7', 10), 0.4)

    put(m.whoosh(1.4, 0.6), L('c8', 0), 0.5)
    put(m.boom(1.2), L('c8', 5), 0.6)

    put(m.popfx(), L('outro', 0))
    put(m.ding(1760, 1.0), L('outro', 1))
