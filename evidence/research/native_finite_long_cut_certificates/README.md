# TRACE-992 finite signed long-cut replay

From the repository root, run
`OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python computations/verification/replay_native_finite_long_cut_certificates.py`.
The deterministic standard output is `expected.jsonl`. The maintained workflow repeats
the replay under `python -OO`.

The verifier constructs all 25 certified bare monomial traces using
exact integer compression and checked inverse residuals. The signed
window calculations use exact rational interval products and a directed
integer quadrature. The analytic one-sided certificate separately uses
the contour and elementary constants in the proof source; the replay
checks their signed consequence with the certified diagonal table.
The literal perturbation bounds use unreduced clock moments.

This is a finite (N=41) four-leg long-cut diagnostic. It neither models
the full (V_N) nor asserts an asymptotic sign or convergence.
