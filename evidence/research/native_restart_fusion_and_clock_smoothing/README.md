# Exact replay: natural cuts and the free clock

Primary proof: [natural restart fusion and cutoff smoothing](../../../mathematics/fixed-map/native_restart_fusion_and_clock_smoothing.md).

The analytic proof does not depend on the replay. The committed Python
verifier checks 102 finite instances of the fusion identity with signed,
noncommuting integer 2×2 matrices (70 have more than one nonzero restart
order), plus 572 exact residue-by-residue clock mass and first-moment
identities over effective orders 2–14. Both commands produced the same
counts:

- `python computations/verification/native_restart_fusion_exact.py`
- `python -OO computations/verification/native_restart_fusion_exact.py`

SHA-256 of the verifier used: `22fd1472e30ce4aacddd6c750a087186d2677adef57332acaab461e0d8695f78`.

An independent finite replay compared the derivative of an explicit
bivariate determinant against exhaustive lower-word placements in 279
additional cases, including periodic upper words. The scope of the
arithmetic checks is the signed identity and the cutoff distribution.
They are not a computation of the native eigenphases, and do not verify
a sign or asymptotic value for the central cubic or the full form factor.
