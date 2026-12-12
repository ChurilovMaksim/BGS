# Annular clock and bare deck-action replays (12 December 2026)

Reproduce from repository root with

```sh
python computations/verification/replay_native_two_short_once_counting.py
python computations/verification/replay_native_bare_deck_ribbon_control.py
```

Compare the exact output with `clock_replay.txt` and `bare_deck.json`.
The first standard-library replay checks 45,277 allowed schedules at integer
periods 16–86, including 2,778,947 tracked sites and 666,213 integer switch
slides. It separately checks 9,216 exact rational wedge and annular fixtures.
The second solves the integer affine return problem for both orbits and checks
576 exact rational ribbon identities modulo one and 1,728 independent deck
relabelings. These are finite bare-model and clock identities, not samples
of the nonlinear physical map. The Lean guard is a separate rational sublemma
source; only the managed Lean build can certify its compilation. Neither
replay nor guard proves the analytic comparison or a spectral limit.
