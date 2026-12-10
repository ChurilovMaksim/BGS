# Independent finite checks: recovery from consecutive form factors

Run from repository root with standard-library Python:

    python -B computations/verification/phase_recovery_independent_replay.py

The [recorded run](verified.json) completed in **0.147 s** on Python 3.12.16.
The verifier SHA-256 is `7e2ffb279499c6dc1ca8ad959744df3e22a1391276b04ebb6c65c4f0c754e574`.
It uses integers, residue fields and an exact cyclotomic basis. All failure
conditions are explicit exceptions and remain active under Python optimization.
The recorded wall time is illustrative, not part of the mathematical result.

- **Sharp block construction:** all 63 exact cross-residue tilings for
  \(2\le N\le64\). This checks that the two root-of-unity clusters supplying
  algebraic data through \(G-1\) fill every residue class exactly once.
- **Not uniqueness:** the two four-point sets with exponent lists
  \((0,1,4,6)\) and \((0,1,3,7)\) mod 12 have identical directed differences
  but are not related by any rotation or reflection. Their form factors agree
  at every integer time.
- **Consecutive vanishing:** exhaustive pairs of nonempty multisets of
  twelfth roots of unity of sizes 1–4 each, allowing repeats. The range
  includes 3,308,761 configurations and 39,705,132 start positions counted
  with multiplicity. Exact Fourier zero masks compress them to 4,332 distinct
  mask-pair/start checks. No full length-\(\lfloor N^2/4\rfloor\) block
  vanishes. This tests the normalized, disjoint-support step, not a universal
  polynomial inversion algorithm.
- **Good finite places:** for \(p=2,3,5,7,11\), \(2\le N\le\min(p,7)\),
  all 3,971 multisets of the prescribed atoms \(\{\pm p^{-1},\pm1,\pm p\}\),
  and four starts: 14,756 strict-spread block tests. In each, some normalized
  form factor is a unit. Twenty coefficient checks illustrate the failure
  in characteristic \(p<N\) for the repeated-node construction.

The [separate single-paragraph proof](valuation_norm_readout.md) proves the
good-place norm identity without finite bounds on \(M,N\). Neither the
examples nor this verifier proves a universal complex finiteness theorem
by computation, establishes uniqueness, or evaluates the kicked cat's
quantum pair law.
