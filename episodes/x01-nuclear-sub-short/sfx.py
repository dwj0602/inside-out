"""Extra Short x01 sound cues (How a Nuclear Submarine Works). Loaded by engine/mix.py."""

ARP_QUIET = ('c1', 10)


def cues(m):
    L, D, put = m.L, m.D, m.put
    cut = lambda sid, i: L(sid, i) - 0.12  # noqa: E731

    put(m.splash(), L('c1', 0) + 0.4, 0.3)        # sub at sea
    put(m.whoosh(0.9), cut('c1', 1), 0.4)
    put(m.popfx(), L('c1', 1) + 2.8, 0.4)         # reactor callout
    put(m.rumble(2.5), cut('c1', 2), 0.3)          # core heat
    put(m.whoosh(0.7), cut('c1', 3), 0.35)
    put(m.whoosh(0.7), cut('c1', 4), 0.35)
    put(m.rumble(3.0), cut('c1', 5), 0.35)         # turbines spin up
    put(m.buzz(0.4), L('c1', 5) + 1.5, 0.25)       # electricity
    put(m.popfx(), L('c1', 6) + 0.4, 0.45)         # question mark
    put(m.boom(), L('c1', 7), 0.55)                # NEVER
    put(m.splash(), L('c1', 8) + 0.6, 0.35)        # tanks flood
    put(m.whoosh(1.2), L('c1', 9) + 0.3, 0.4)      # air blows
    put(m.clunk(), L('c1', 10) + 0.4, 0.5)         # mast rises
    put(m.ding(), L('c1', 11) + 2.3, 0.3)
