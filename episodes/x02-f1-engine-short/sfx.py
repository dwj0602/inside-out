"""Extra Short x02 sound cues (How a 2026 F1 engine works). Loaded by engine/mix.py."""


def DRIVE(L, D):
    return [(L('c1', 7), L('c1', 8) + D('c1', 8))]


ARP_QUIET = ('c1', 9)


def cues(m):
    L, D, put = m.L, m.D, m.put
    cut = lambda sid, i: L(sid, i) - 0.12  # noqa: E731

    put(m.popfx(), L('c1', 0) + 1.6, 0.4)          # champion callout
    put(m.boom(), L('c1', 0) + 2.6, 0.45)          # 20
    put(m.whoosh(1.2), cut('c1', 1), 0.45)         # car rolls in
    put(m.popfx(), L('c1', 1) + 0.7, 0.4)          # 50/50 bar
    put(m.whoosh(0.9), cut('c1', 2), 0.45)         # zoom into the engine
    put(m.rumble(2.5), L('c1', 2) + 1.0, 0.3)
    put(m.whoosh(0.7), cut('c1', 3), 0.4)
    put(m.crackle(0.8), L('c1', 3) + 0.2, 0.35)    # braking
    put(m.buzz(), L('c1', 4) + 0.3, 0.3)           # motor -> generator
    put(m.buzz(), L('c1', 4) + 1.4, 0.3)
    put(m.whoosh(0.8), cut('c1', 5), 0.4)
    put(m.ding(), L('c1', 5) + 2.0, 0.3)           # battery charged
    put(m.whoosh(0.8), cut('c1', 6), 0.4)
    put(m.popfx(), L('c1', 6) + 2.4, 0.4)          # GUESS
    put(m.boom(), L('c1', 7) + 0.05, 0.55)         # 350 kW
    put(m.whoosh(0.7), cut('c1', 8), 0.4)
    put(m.popfx(), L('c1', 8) + 1.0, 0.4)          # x3
    put(m.whoosh(0.7), cut('c1', 9), 0.4)
    put(m.clunk(), L('c1', 9) + 1.6, 0.5)          # battery empty
    put(m.whoosh(0.8), cut('c1', 10), 0.4)
    put(m.ding(), L('c1', 10) + 1.0, 0.3)
