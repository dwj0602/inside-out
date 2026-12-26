# FILE: sfx.py
"""Episode 16: Why Humans Stopped Digging at 7.6 Miles Down sound cues."""


def cues(m):
    L, D, put = m.L, m.D, m.put
    
    # Intro
    put(m.rumble(4.5), L('intro', 0), 0.5)
    put(m.whoosh(1.0, 0.8), L('intro', 1) - 0.2, 0.45)

    # C1: Kola Borehole
    put(m.boom(1.0), L('c1', 0), 0.5)
    put(m.whoosh(1.2, 0.6), L('c1', 3), 0.4)
    put(m.ding(1319, 1.0), L('c1', 7), 0.4)

    # C2: Plastic Rock
    put(m.crackle(2.0), L('c2', 0), 0.4)
    put(m.whoosh(1.4, 0.5), L('c2', 4), 0.5)
    put(m.boom(1.2), L('c2', 8), 0.5)

    # C3: Deep Water
    put(m.splash(), L('c3', 0), 0.4)
    put(m.beep(1175, 0.1), L('c3', 4), 0.3)
    put(m.ding(1568, 1.0), L('c3', 9), 0.4)

    # C4: Drill Physics
    put(m.clunk(), L('c4', 1), 0.5)
    put(m.whoosh(1.0, 0.7), L('c4', 5), 0.4)
    put(m.boom(1.0), L('c4', 10), 0.5)

    # C5: Untouched Earth
    put(m.whoosh(1.5, 0.6), L('c5', 0), 0.4)
    put(m.popfx(), L('c5', 5), 0.5)
    put(m.ding(1319, 1.0), L('c5', 9), 0.4)

    # C6: Thermal Wall
    put(m.buzz(0.8), L('c6', 1), 0.4)
    put(m.crackle(1.5), L('c6', 5), 0.4)
    put(m.boom(1.4), L('c6', 10), 0.6)

    # C7: Deep Microbes
    put(m.beep(988, 0.15), L('c7', 2), 0.3)
    put(m.popfx(), L('c7', 6), 0.5)
    put(m.ding(1568, 1.0), L('c7', 10), 0.4)

    # C8: Final Descent
    put(m.clunk(), L('c8', 1), 0.5)
    put(m.rumble(2.0), L('c8', 5), 0.4)
    put(m.boom(1.5), L('c8', 10), 0.6)

    # Outro
    put(m.whoosh(1.2, 0.8), L('outro', 0), 0.5)
    put(m.popfx(), L('outro', 1), 0.5)
