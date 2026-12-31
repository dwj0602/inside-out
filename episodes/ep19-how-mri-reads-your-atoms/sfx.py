# FILE: sfx.py
def cues(m):
    L, D, put = m.L, m.D, m.put
    
    # Intro
    put(m.rumble(3.0), L('intro', 0), 0.5)
    put(m.whoosh(1.2, 0.8), L('intro', 1) - 0.2, 0.45)
    
    # C1
    put(m.whoosh(1.0, 0.7), L('c1', 0), 0.4)
    put(m.boom(1.0), L('c1', 3), 0.5)
    put(m.ding(1319, 0.8), L('c1', 7), 0.4)
    put(m.popfx(), L('c1', 10), 0.5)

    # C2
    put(m.crackle(2.0), L('c2', 0), 0.4)
    put(m.whoosh(1.2, 0.8), L('c2', 3), 0.5)
    put(m.ding(1568, 0.8), L('c2', 7), 0.4)
    put(m.popfx(), L('c2', 11), 0.5)

    # C3
    put(m.beep(880, 0.15), L('c3', 0), 0.4)
    put(m.whoosh(1.0, 0.6), L('c3', 4), 0.5)
    put(m.ding(1175, 1.0), L('c3', 8), 0.4)
    put(m.popfx(), L('c3', 12), 0.5)

    # C4
    put(m.buzz(0.8), L('c4', 0), 0.4)
    put(m.boom(1.2), L('c4', 3), 0.5)
    put(m.ding(1319, 0.9), L('c4', 7), 0.4)
    put(m.popfx(), L('c4', 11), 0.5)

    # C5
    put(m.whoosh(1.4, 0.7), L('c5', 0), 0.4)
    put(m.beep(1760, 0.2), L('c5', 4), 0.4)
    put(m.ding(1568, 1.0), L('c5', 8), 0.4)
    put(m.popfx(), L('c5', 12), 0.5)

    # C6
    put(m.whoosh(1.0, 0.8), L('c6', 0), 0.4)
    put(m.beep(1175, 0.15), L('c6', 4), 0.4)
    put(m.ding(1319, 1.0), L('c6', 8), 0.4)
    put(m.popfx(), L('c6', 12), 0.5)

    # C7
    put(m.rumble(2.5), L('c7', 0), 0.5)
    put(m.boom(1.5), L('c7', 4), 0.6)
    put(m.ding(1760, 1.0), L('c7', 8), 0.4)
    put(m.popfx(), L('c7', 12), 0.5)

    # Outro
    put(m.whoosh(1.2, 0.6), L('outro', 0), 0.5)
    put(m.ding(1319, 1.0), L('outro', 1), 0.4)
