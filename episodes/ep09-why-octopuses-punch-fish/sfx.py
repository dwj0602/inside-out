# FILE: sfx.py
"""Episode 9: Why Octopuses Hunt Fish In Spiteful Packs sound cues."""


def cues(m):
    L, D, put = m.L, m.D, m.put
    # Intro
    put(m.rumble(3.0), L('intro', 0), 0.5)
    put(m.whoosh(1.0, 0.8), L('intro', 1), 0.45)
    put(m.ding(1319, 1.0), L('intro', 2), 0.4)

    # C1: Packs
    put(m.splash(), L('c1', 0) + 0.5, 0.4)
    put(m.whoosh(0.9, 1.2), L('c1', 2), 0.5)
    put(m.rumble(2.0), L('c1', 5), 0.45)
    put(m.ding(1568, 1.0), L('c1', 9), 0.4)

    # C2: Punches
    for i in range(3):
        put(m.popfx(), L('c2', 0) + 0.2 + i * 0.5, 0.3)
    put(m.whoosh(1.2, 0.7), L('c2', 3), 0.5)
    put(m.boom(1.0), L('c2', 5), 0.55)
    put(m.ding(1319, 1.0), L('c2', 10), 0.4)

    # C3: Brains
    put(m.buzz(0.6), L('c3', 0) + 0.5, 0.35)
    put(m.beep(1760, 0.3), L('c3', 3), 0.3)
    put(m.ding(1568, 1.0), L('c3', 6), 0.4)
    put(m.whoosh(1.0, 1.0), L('c3', 10), 0.4)

    # C4: Nervous
    put(m.beep(1568, 0.04), L('c4', 1), 0.3)
    put(m.boom(1.2), L('c4', 6), 0.55)
    put(m.ding(1319, 1.0), L('c4', 10), 0.4)

    # C5: Stakes
    put(m.whoosh(1.4, 0.8), L('c5', 0), 0.45)
    put(m.buzz(0.5), L('c5', 3), 0.35)
    put(m.ding(1568, 1.0), L('c5', 10), 0.4)

    # C6: Evolution
    for i in range(3):
        put(m.popfx(), L('c6', 0) + 0.3 + i * 0.4, 0.45)
    put(m.clunk(), L('c6', 5), 0.6)
    put(m.ding(1319, 1.0), L('c6', 10), 0.4)

    # C7: Mystery
    for i in range(3):
        put(m.beep(880, 0.10), L('c7', 1) + i * 0.5, 0.35)
    put(m.whoosh(1.4, 0.7), L('c7', 7), 0.5)
    put(m.ding(1568, 1.0), L('c7', 10), 0.4)

    # C8: Summary
    put(m.popfx(), L('c8', 2), 0.5)
    put(m.boom(1.4), L('c8', 7), 0.6)
    put(m.ding(1760, 1.2), L('c8', 10), 0.4)

    # Outro
    put(m.whoosh(1.2, 0.8), L('outro', 0), 0.5)
    put(m.popfx(), L('outro', 1), 0.5)
