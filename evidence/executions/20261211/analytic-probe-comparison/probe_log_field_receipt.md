# Analytic-coupling replay, 11 December 2026

Independent follow-on for the changed explicit odd quantizations; the
frozen physical kick is not covered. The new statement concerns a jointly
coupled *dimension-limit coefficient field*: standard complex Gaussian
Fourier field plus a correlated random term analytic past the unit circle.
The corresponding true finite Fourier spectral statistics have the stated
dimension-first coalescing-angle limits. No untruncated quantum determinant
or fixed-matrix microscopic law is identified.

    python3 computations/verification/explicit_probe_log_field_replay_20261211.py
    lean formalization/Bgs/ExplicitProbeFieldRadius20261211.lean

Both exited zero. Checked 240 exact bare periodic-data variance decompositions
as a control on the splitting (not a bare action-relation assertion); four
analytic-radius guards by axiom-free Lean 4.33.1 kernel reductions; 91 finite
complex harmonic covariance comparisons, largest observed discrepancy from
the log-plus approximation 1.845419. The Wasserstein smoothing and analytic
coupling are mathematical arguments, not formally certified here.

SHA-256:
- proof a819e62ea9e450bdecc76071334e2f608341df4c81e6ff618d8611fe2059a8a9
- Python 5a5a5b2df8ed1f2890836a2f7c2e7d68bbffb837fe145e44251ebdc2e6cec65c
- Lean 1bf4b5f460a7d42f4076a1ce2e3fae4affb00bef12ee74b0b77dae46f8076136
