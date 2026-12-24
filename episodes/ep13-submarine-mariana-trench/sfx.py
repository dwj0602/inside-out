# FILE: sfx.py
"""Episode 13 sound cues. Loaded by engine/mix.py."""


def cues(m):
    L, D, put = m.L, m.D, m.put

    put(m.rumble(4.6), L('intro', 0) + 0.1, 0.5)
    put(m.whoosh(1.0, 0.8), L('intro', 1) - 0.2, 0.45)

    for i in range(3):
        put(m.splash(), L('c1', i * 4) + 0.5, 0.4)
    put(m.boom(1.2), L('c1', 13), 0.6)

    for i in range(3):
        put(m.clunk(), L('c2', i * 4) + 0.3, 0.5)
    put(m.ding(1319, 1.0), L('c2', 13), 0.4)

    for i in range(3):
        put(m.whoosh(1.2, 0.6), L('c3', i * 4) + 0.2, 0.4)
    put(m.popfx(), L('c3', 13), 0.5)

    for i in range(3):
        put(m.beep(880, 0.1), L('c4', i * 4) + 0.4, 0.35)
    put(m.ding(1568, 1.0), L('c4', 13), 0.4)

    for i in range(3):
        put(m.boom(1.0), L('c5', i * 4) + 0.1, 0.55)
    put(m.boom(1.4), L('c5', 13), 0.6)

    for i in range(3):
        put(m.whoosh(1.5, 0.5), L('c6', i * 4) + 0.3, 0.45)
    put(m.ding(1175, 1.0), L('c6', 13), 0.4)

    for i in range(3):
        put(m.rumble(1.5), L('c7', i * 4) + 0.2, 0.4)
    put(m.boom(1.2), L('c7', 13), 0.5)

    for i in range(3):
        put(m.beep(1200, 0.1), L('c8', i * 4) + 0.4, 0.35)
    put(m.ding(1760, 1.0), L('c8', 13), 0.4)

    put(m.whoosh(1.5, 0.8), L('outro', 0))
    put(m.popfx(), L('outro', 1) + 0.5)
