# Verification scope: spectral observation and absolute height

These are separate proofs: [height from consecutive intensities](../../../../mathematics/fixed-map/consecutive_form_factor_heights.md) is a quantitative local/adelic theorem for arbitrary nonzero nodes, and [exact unique phase recovery](../../../../mathematics/fixed-map/frozen_unique_intensity_readout.md) gives identification at multiplicative B3 targets.

Actually rerun from root under Python optimization:

~~~sh
python -O computations/verification/spectral_height_replay.py
python -O computations/verification/adelic_sharpness_replay.py
python -O computations/verification/replay_unique_intensity_readout.py
~~~

The height replay checks 495 exact disk windows, 1,815 kernel tests,
9,790 recurrence controls, 15 high-spread windows, 15,884 good and
18,296 bad finite-place cases including 6,472 strict losses.
The sharpness replay separately evaluates 12 exact Gaussian-rational
configurations with 2-adic and complex comparison. Arithmetic controls
are not extrapolated to a large dimension or to transcendental nodes.

The unique replay recovers 80 directed gaps in ten exact rational
unit-circle fixtures and tests 150 adjacency choices; an exhaustive
26,527 anchored multisets including 4,198 with ties gives exactly
22 predicted solutions. The circularized Bloom example is a negative
control with no repeated nontrivial directed gap. These are algorithm
checks, not a numerically conditioned inversion claim.

Pinned Lean/Mathlib compiled SpectralHeightBudget and FormFactorReadoutStar
with only standard axioms as printed. These check arithmetic budgets
and the abstract graph, not the analytic, valuation or field extension
arguments. The 43 literal cases use the prior exact Galois and
relation-ideal certificates, not extrapolated groups or a numerical
phase experiment.
