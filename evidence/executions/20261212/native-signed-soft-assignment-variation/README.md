# Signed soft assignment checks

Run `python computations/verification/replay_native_signed_soft_assignment_variation.py` from the repository root with assertions enabled. It checks 1,574 exact Chebyshev points, 384 Jackson normalizations, 4,096 capacity graphs, 2,816 rational grid offsets, and 44 flat-Walsh soft bins.

The rational grid and flat-Walsh tests are finite synthetic controls, not physical orbit samples. Independent proof review checks the uniform radius sandwich, capacity rounding, exact positive normalization, and the original all-character trace bound. The numerical replay does not test the signed asymptotic or turn the soft mask into a hard estimate.

The Lean module `Bgs.NativeSignedSoftBinGuard` states and proves the finite algebra under assumed character caps and coefficient budgets: the bilinear norm inequality, binomial partition and nonnegativity, exact sum, and total bin variation. It does not formalize the geometrical or Fourier analytic inputs. Compilation is tracked by the repository's formalization workflow.
