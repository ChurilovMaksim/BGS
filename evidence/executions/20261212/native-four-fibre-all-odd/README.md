# All-odd exposed-edge interval replays

From the repository root with assertions enabled, run:

- `python computations/verification/replay_native_four_fibre_all_odd.py`
- `python computations/verification/replay_native_four_fibre_all_odd_independent.py`

Both use integer and rational arithmetic in all 519 small odd dimensions and no eigenvalue fit. The primary directed integer LDL solve and the independent Gershgorin/two-sided LDL solve use different scales and methods; the latter also reports over seven million pivots. The analytic calculation covers all larger odd dimensions. These replays do not formally check the 5-adic argument, Lindemann–Weierstrass, or the Fourier interpolation construction; those are independently reviewed analytic proofs. None estimates a scaled Heisenberg-time limit.
