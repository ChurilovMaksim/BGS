# TRACE-849: the native physical Schur-return diagonal

[Analytic proof](../../../mathematics/fixed-map/physical_native_port_clock_diagonal_and_reversal.md). Preimage: independently checked merged main `ebfe400ecc5673a0c31f205e4445d44ddb01f0ce` with tree `e168025d6cfefe08f781f1e33953eac0b4aebb18`.

Independent internal audits checked the rational projected-contour transfer, the exact cutoff and intensity gap, the clock variance bound and physical root normalization, and the fixed-strength forward/reverse Fourier separation and literal reverse-coordinate trace. No part is a native large-clock computation or a Lean formalization.

Exact finite controls: local transfer bound, rotations, rational window and finite Walsh algebra.

~~~sh
python -B computations/verification/replay_bgs_native_port_clock_exact.py
python -B -OO computations/verification/replay_bgs_native_port_clock_exact.py
~~~

Identical output in both modes:

~~~text
three-slab transfer: 36864 states; 88868 edges; 468 boosts; max x400 969025289 / 1000000000
clock square-tent moments: 8/3, 4, 361/60, 363/40, 46117/3360
Exact finite controls only; no native computation or asymptotic verification.
~~~

The controls do not establish the analytic estimates or the original asymptotic.

Proof SHA-256: c7b155b25f0398e73eed6abd97a18ded4a377b89ea3232df77f6ff64f5b2b75c

Replay SHA-256: 693911627a41b585423eb72dfcc6b1f11fdbc7c5ccd6cf6ea427c2ae243876f7
