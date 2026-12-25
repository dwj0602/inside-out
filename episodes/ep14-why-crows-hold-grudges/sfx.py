# FILE: sfx.py
"""Episode 14 sound cues. Loaded by engine/mix.py."""


def cues(m):
    L, D, put = m.L, m.D, m.put
    put(m.rumble(4.6), L('intro', 0), 0.5)
    put(m.whoosh(1.0, 0.8), L('intro', 1), 0.45)

    put(m.splash(), L('c1', 0) + 1.0, 0.4)
    put(m.boom(1.0), L('c1', 4), 0.55)
    put(m.ding(1319, 1.0), L('c1', 9), 0.4)

    put(m.beep(988, 0.14), L('c2', 0), 0.3)
    put(m.boom(1.0), L('c2', 7), 0.55)

    put(m.crackle(1.2), L('c3', 0), 0.4)
    put(m.boom(1.0), L('c3', 7), 0.55)

    put(m.beep(1760, 0.3), L('c4', 0), 0.3)
    put(m.boom(1.0), L('c4', 7), 0.55)

    put(m.whoosh(1.4, 0.8), L('c5', 0), 0.45)
    put(m.boom(1.0), L('c5', 7), 0.55)

    put(m.popfx(), L('c6', 0), 0.45)
    put(m.boom(1.0), L('c6', 7), 0.55)

    put(m.beep(880, 0.10), L('c7', 0), 0.35)
    put(m.boom(1.0), L('c7', 7), 0.55)

    put(m.ding(1568, 1.0), L('c8', 0), 0.4)
    put(m.boom(1.2), L('c8', 7), 0.5)

    put(m.popfx(), L('outro', 0))
    put(m.popfx(), L('outro', 1) + 0.8)
