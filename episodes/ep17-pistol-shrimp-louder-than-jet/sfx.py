# FILE: sfx.py
def cues(m):
    L, D, put = m.L, m.D, m.put
    put(m.rumble(4.0), L('intro', 0), 0.5)
    put(m.whoosh(1.2, 0.8), L('intro', 1), 0.4)

    put(m.splash(), L('c1', 0) + 1.0, 0.4)
    put(m.whoosh(1.0, 1.0), L('c1', 3), 0.5)
    put(m.boom(1.2), L('c1', 7), 0.6)
    put(m.ding(1319, 1.0), L('c1', 11), 0.5)

    put(m.whoosh(1.4, 0.7), L('c2', 0), 0.4)
    put(m.popfx(), L('c2', 4), 0.5)
    put(m.boom(1.0), L('c2', 8), 0.55)
    put(m.ding(1568, 1.0), L('c2', 12), 0.5)

    put(m.whoosh(1.2, 0.6), L('c3', 0), 0.4)
    put(m.buzz(0.8), L('c3', 4), 0.4)
    put(m.boom(1.1), L('c3', 8), 0.5)

    put(m.whoosh(1.5, 0.8), L('c4', 0), 0.45)
    put(m.boom(1.3), L('c4', 5), 0.6)
    put(m.ding(1760, 1.0), L('c4', 10), 0.5)

    put(m.whoosh(1.1, 0.7), L('c5', 0), 0.4)
    put(m.popfx(), L('c5', 4), 0.5)
    put(m.ding(1319, 1.0), L('c5', 9), 0.5)

    put(m.whoosh(1.4, 0.6), L('c6', 0), 0.4)
    put(m.rumble(2.0), L('c6', 5), 0.45)
    put(m.ding(1568, 1.0), L('c6', 10), 0.5)

    put(m.whoosh(1.3, 0.7), L('c7', 0), 0.4)
    put(m.popfx(), L('c7', 5), 0.5)
    put(m.boom(1.2), L('c7', 10), 0.55)

    put(m.whoosh(1.2, 0.8), L('c8', 0), 0.4)
    put(m.ding(1760, 1.0), L('c8', 6), 0.5)
    put(m.boom(1.4), L('c8', 11), 0.6)

    put(m.whoosh(1.0, 0.5), L('outro', 0), 0.4)
