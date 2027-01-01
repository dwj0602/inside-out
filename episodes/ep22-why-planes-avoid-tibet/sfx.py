# FILE: sfx.py
def cues(m):
    L, D, put = m.L, m.D, m.put
    put(m.rumble(4.0), L('intro', 0) + 0.1, 0.5)
    for i in range(2):
        put(m.beep(880, 0.10), L('intro', 1) + 1.0 + i * 0.35, 0.3)
    put(m.whoosh(1.0, 0.8), L('intro', 2) - 0.2, 0.45)

    put(m.whoosh(1.0, 1.0), L('c1', 0), 0.4)
    put(m.boom(1.0), L('c1', 5), 0.5)
    put(m.ding(1200, 1.0), L('c1', 10), 0.4)

    put(m.whoosh(1.2, 0.8), L('c2', 0), 0.4)
    put(m.popfx(), L('c2', 5), 0.5)
    put(m.ding(1319, 1.0), L('c2', 10), 0.4)

    put(m.rumble(2.0), L('c3', 0), 0.4)
    put(m.whoosh(1.0, 0.6), L('c3', 5), 0.4)
    put(m.boom(1.1), L('c3', 10), 0.5)

    put(m.whoosh(1.4, 0.8), L('c4', 0), 0.4)
    put(m.buzz(0.5), L('c4', 5), 0.3)
    put(m.ding(1400, 1.0), L('c4', 10), 0.4)

    put(m.whoosh(1.0, 0.7), L('c5', 0), 0.4)
    put(m.popfx(), L('c5', 5), 0.5)
    put(m.boom(1.2), L('c5', 10), 0.5)

    put(m.clunk(), L('c6', 0), 0.6)
    put(m.whoosh(1.1, 0.6), L('c6', 5), 0.4)
    put(m.ding(1500, 1.0), L('c6', 10), 0.4)

    put(m.whoosh(1.3, 0.7), L('c7', 0), 0.4)
    put(m.beep(880, 0.15), L('c7', 5), 0.3)
    put(m.boom(1.0), L('c7', 10), 0.5)

    put(m.whoosh(1.2, 0.8), L('c8', 0), 0.4)
    put(m.popfx(), L('c8', 5), 0.5)
    put(m.ding(1600, 1.0), L('c8', 10), 0.4)

    put(m.popfx(), L('outro', 0))
    put(m.whoosh(1.5, 0.8), L('outro', 1))
