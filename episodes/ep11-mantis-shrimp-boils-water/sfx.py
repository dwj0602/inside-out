# FILE: sfx.py
def cues(m):
    L, D, put = m.L, m.D, m.put
    put(m.rumble(3.0), L('intro', 0), 0.5)
    put(m.whoosh(1.2, 0.8), L('intro', 1), 0.4)
    put(m.boom(1.0), L('intro', 2), 0.6)

    for sc in ['c1', 'c2', 'c3', 'c4', 'c5', 'c6', 'c7', 'c8']:
        put(m.splash(), L(sc, 0) + 0.2, 0.4)
        put(m.whoosh(1.0, 0.7), L(sc, 3) + 0.1, 0.45)
        put(m.popfx(), L(sc, 7) + 0.2, 0.5)
        put(m.ding(1319, 1.0), L(sc, 10) + 0.5, 0.4)
        put(m.boom(1.2), L(sc, 13) + 0.1, 0.6)

    put(m.whoosh(1.5, 0.8), L('outro', 0), 0.5)
    put(m.ding(1568, 1.2), L('outro', 1), 0.6)
