# Finite Gaussian-multiplier controls for the complete-turn estimate

From the repository root run `python computations/verification/replay_native_critical_gaussian.py`
without optimized Python. Compare stdout to `exact.txt`. Standard-library
exact rational tests check 384 moving symplectic Riccati transfers and
critical two-sided products, 3,840 Gaussian Hermite recurrences and 3,840
normalized triangular jets. Removing the frame endpoint factors fails on
336 right and 384 left nontrivial cases. These finite synthetic controls
are not numerical samples of the physical map. The logarithmic modulus
and the signed complete-turn bound require the analytic proof.
