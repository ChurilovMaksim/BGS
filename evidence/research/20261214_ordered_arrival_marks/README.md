# Mixed high-count arrival marking: 14 December 2026

The replay `python3 -B computations/verification/replay_native_ordered_arrival.py`
and its `-OO` counterpart independently check 105 exact labelled
two-arrival identities and 56 exact co-isometry telescope identities.
A further independent finite comparison checks asymmetric couplings
depending on site, counts and gap length. Lean 4.33.1 checks the
pin-adjusted rank/clock arithmetic; it does not formalize the
oscillatory estimates or the combinatorial reductions.

The ordered-return bound and the two discarded sectors use actual
conditional pin counts. Only the FIRST triangular-weighted signed
subtotal is bounded for the chosen coupling. Absolute histogram
variation, all-ones coupling and Heisenberg scale are outside
the claim.
