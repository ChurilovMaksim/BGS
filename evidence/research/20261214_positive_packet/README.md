# Positive deck quantization and thinning: replay record

The commutator bounds, Haar current estimate and deterministic selection inequality are analytic. The small-mass condition in T3 is not a verified property of the physical spectrum. In particular the numerical packet below uses a short, fixed interaction cutoff, not the full limiting holonomy.

## Checks on 14 December 2026

Run each Python file from the repository root with python PATH and python -OO PATH. Both modes produced identical output on Python 3.12.16. The probe requires mpmath and the other two replays use only the standard library. Lean 4.33.1 compiled the standalone guard directly, not a full Lake build.

* Literal kick at 180 digits: N = 5, 7, 9, 11 with time cutoff 10 in each direction. The replay tests unitarity and four near-products per dimension after removing the known seam and Weyl phase. The largest Frobenius residual divided by the fixed kick is below 95.57. This rescaled, phase-adjusted diagnostic is not a bound on the unadjusted defect in T1.
* In those same four cells, the positive packet for the degree-one product Fejér test has numerical eigenvalues between 0.337 and 0.663. Its Frobenius distance from the corresponding linear Fejér quantization is below 0.170. This test uses an explicit trigonometric polynomial with values between 1/8 and 7/8, not the asymptotic rare packet.
* The discrete replay checks 679 exact Fejér difference multiplicities for degrees 1 through 7, and 44 exact sampling second moments by exhaustive rational Bernoulli sums for 3, 5, 7 and 9 labels. The phases are arithmetic fixtures, not spectral data.
* The same cutoff probe checks the principal trace-log sign by expanding around the known bare commutator phase through quadratic order. For the chosen test of mean one half, the residual of Tr(PY) against Tr(Y)/2 divided by tau is below 0.306 in all four cells. This is a finite check, not a uniform Haar estimate or a direct comparison of Tr(Y) with its large-N limit.
* A separate rational guard checks 896 signed-power inequalities for finite two-by-two unitary examples, including inverse powers, and the fixed-point second derivative coefficient and linear trace margin. These small examples are algebraic controls, not the physical matrices.
* Lean checks Pell-field Perron identities, the mixed seam identity and the cleared two-label Bernoulli covariance formula. It does not formalize the analytic operator-norm estimate, the pressure argument or the conditional spectral implications.

## Source SHA-256

```text
9ab6913b7a4f6d4518c334d384b71b7b5067407e6da9341ac8bfa5b4f6a21236  computations/verification/replay_native_rough_positive_packet_probe.py
7a10f5a2a7d224e5464d96d1c526d2eedb592440030bbb10a3e6a73a5a129f29  computations/verification/replay_native_rough_positive_packet_discrete.py
0e1937d6b0d260f084dcbbae2a893bbab49c31e5ab54bfbfe1bd231a4d3a44d2  computations/verification/replay_native_rough_packet_bott_finite.py
9464dadbdabb27434883fce70a3c8e0d3237816aa102ced2ce9c7f73281aa929  formalization/Bgs/NativeRoughPositivePacketGuard.lean
```
