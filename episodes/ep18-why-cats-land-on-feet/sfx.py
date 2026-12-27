# FILE: sfx.py
def cues(m):
    L, D, put = m.L, m.D, m.put
    
    put(m.whoosh(1.0, 0.8), L('intro', 0), 0.45)
    put(m.boom(1.0), L('intro', 1), 0.5)

    put(m.whoosh(1.2, 0.7), L('c1', 0), 0.4)
    put(m.ding(1319, 1.0), L('c1', 5), 0.4)
    put(m.boom(1.2), L('c1', 10), 0.5)

    put(m.beep(880, 0.1), L('c2', 0), 0.3)
    put(m.ding(1568, 1.0), L('c2', 8), 0.4)

    put(m.whoosh(1.0, 0.6), L('c3', 0), 0.4)
    put(m.boom(1.1), L('c3', 8), 0.5)

    put(m.whoosh(1.4, 0.8), L('c4', 0), 0.4)
    put(m.ding(1319, 1.0), L('c4', 8), 0.4)

    put(m.beep(988, 0.12), L('c5', 0), 0.3)
    put(m.boom(1.2), L('c5', 8), 0.5)

    put(m.popfx(), L('c6', 0), 0.4)
    put(m.ding(1568, 1.0), L('c6', 8), 0.4)

    put(m.rumble(1.5), L('c7', 0), 0.4)
    put(m.boom(1.3), L('c7', 8), 0.5)

    put(m.beep(1175, 0.1), L('c8', 0), 0.3)
    put(m.ding(1760, 1.0), L('c8', 6), 0.4)

    put(m.whoosh(1.5, 0.8), L('outro', 0), 0.5)
    put(m.boom(1.5), L('outro', 1), 0.6)
