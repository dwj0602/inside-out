# FILE: sfx.py
"""Episode 12 (Sharks Older Than Trees & Saturn Rings) sound cues. Loaded by engine/mix.py."""

def cues(m):
    L, D, put = m.L, m.D, m.put
    
    # Intro
    put(m.rumble(4.0), L('intro', 0), 0.5)
    put(m.splash(), L('intro', 0) + 0.5, 0.4)
    put(m.whoosh(1.2, 0.7), L('intro', 1), 0.45)
    
    # Chapter 1: Ancient Blueprint
    put(m.splash(), L('c1', 0), 0.4)
    put(m.ding(1200, 0.8), L('c1', 4), 0.4)
    put(m.whoosh(1.0, 0.5), L('c1', 8), 0.4)
    
    # Chapter 2: Sensory Supremacy
    put(m.beep(880, 0.12), L('c2', 0), 0.3)
    put(m.buzz(0.5), L('c2', 4), 0.35)
    put(m.ding(1400, 0.9), L('c2', 8), 0.4)
    
    # Chapter 3: Hydrodynamic Armor
    put(m.crackle(1.5), L('c3', 0), 0.35)
    put(m.whoosh(1.4, 0.6), L('c3', 4), 0.45)
    put(m.ding(1319, 1.0), L('c3', 8), 0.4)
    
    # Chapter 4: Extinction Survivors
    put(m.rumble(3.0), L('c4', 0), 0.5)
    put(m.boom(1.0), L('c4', 5), 0.55)
    put(m.whoosh(1.2, 0.7), L('c4', 9), 0.45)
    
    # Chapter 5: Saturn and Trees
    put(m.whoosh(1.5, 0.8), L('c5', 0), 0.45)
    put(m.beep(1175, 0.1), L('c5', 5), 0.35)
    put(m.ding(1500, 1.0), L('c5', 9), 0.4)
    
    # Chapter 6: Regenerative Power
    put(m.popfx(), L('c6', 0), 0.45)
    put(m.popfx(), L('c6', 4), 0.45)
    put(m.ding(1350, 0.8), L('c6', 8), 0.4)
    
    # Chapter 7: Modern Crisis
    put(m.buzz(0.6), L('c7', 2), 0.35)
    put(m.beep(750, 0.15), L('c7', 6), 0.35)
    put(m.boom(1.2), L('c7', 10), 0.5)
    
    # Chapter 8: Enduring Legacy
    put(m.whoosh(1.6, 0.6), L('c8', 0), 0.45)
    put(m.ding(1568, 1.0), L('c8', 6), 0.4)
    put(m.boom(1.4), L('c8', 10), 0.6)
    
    # Outro
    put(m.whoosh(1.0, 0.5), L('outro', 0), 0.4)
    put(m.popfx(), L('outro', 1), 0.5)
