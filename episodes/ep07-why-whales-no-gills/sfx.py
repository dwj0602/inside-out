# FILE: sfx.py
"""Episode 7: Why Haven't Whales Evolved Gills Inside the Ocean Realm sound cues."""


def cues(m):
    L, D, put = m.L, m.D, m.put
    
    # Intro
    put(m.rumble(4.6), L('intro', 0) + 0.1, 0.5)
    put(m.whoosh(1.0, 0.8), L('intro', 1) - 0.2, 0.45)
    
    # C1 Oxygen Math
    put(m.splash(), L('c1', 0) + 0.2, 0.4)
    put(m.whoosh(0.9, 1.2), L('c1', 1) - 0.1, 0.5)
    put(m.rumble(D('c1', 2)), L('c1', 2), 0.45)
    put(m.crackle(1.2), L('c1', 4) + 0.6, 0.4)
    put(m.beep(988, 0.14), L('c1', 6) + 0.8, 0.3)
    put(m.boom(1.0), L('c1', 8), 0.55)

    # C2 Mammalian Engine
    for i in range(3):
        put(m.beep(660, 0.10), L('c2', 0) + 0.4 + i * 0.8, 0.3)
    put(m.whoosh(2.0, 1.4), L('c2', 2) + 0.4, 0.45)
    put(m.popfx(), L('c2', 5), 0.6)
    put(m.clunk(), L('c2', 7) + 1.0, 0.7)

    # C3 Pakicetus
    put(m.crackle(2.4), L('c3', 0) + 0.8, 0.35)
    put(m.whoosh(1.4, 0.5), L('c3', 1) + 0.6, 0.5)
    put(m.ding(1319, 1.0), L('c3', 5) + 1.0, 0.4)

    # C4 Deep Dive
    put(m.beep(1760, 0.3), L('c4', 0) + 2.0, 0.3)
    put(m.boom(1.0), L('c4', 5), 0.55)
    put(m.whoosh(1.2, 0.8), L('c4', 8) + 1.0, 0.45)

    # C5 Hydrodynamics
    put(m.whoosh(1.4, 0.8), L('c5', 0) + 0.3, 0.45)
    put(m.buzz(0.5), L('c5', 2) + 1.3, 0.35)
    put(m.popfx(), L('c5', 6), 0.6)

    # C6 Thermal Power
    for i in range(3):
        put(m.popfx(), L('c6', 0) + 0.3 + i * 0.6, 0.45)
    put(m.clunk(), L('c6', 4), 0.6)

    # C7 Fossil Clues
    for i in range(3):
        put(m.beep(880, 0.10), L('c7', 1) + 0.3 + i * 0.66, 0.35)
    put(m.whoosh(1.4, 0.7), L('c7', 5) + 0.4, 0.5)

    # C8 Legacy
    put(m.ding(1568, 1.0), L('c8', 2) + 1.6, 0.4)
    put(m.boom(1.2), L('c8', 5) + 0.6, 0.5)

    # Outro
    put(m.popfx(), L('outro', 0))
