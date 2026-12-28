# Independent source / constituent proof review: TRACE374
Baseline repository 35595543b04f887ce5dbb1e888a6b98b16cf9653. Exact source SHA256 d2496ad1bdff267992de8cc52dde56583f563dd9feca1bc3b0bcd81aa12aa641, `mathematics/fixed-map/marked_sparse_heisenberg_quantum_rate.md`. Candidate SHA256 6071296987e914ed0e427982cb3e894bb022372e93e9b8518c6efa049576f540. Imported Cauchy source `formalization/Bgs/Mathlib/TwoStepVariance.lean` SHA256 0b8ed6972b54732bb8a21e30053bfb376a9537cc9820fe4f1c2aaff95a7c6b84.

All eight statements are valid in their exact mathematical scopes:
1. Diagonal energy ≤ full entry energy termwise by nonnegativity.
2. Trace of diag(z)A is sum z_i A_ii, and imported complex Cauchy–Schwarz gives square bound since sum |z_i|² ≤ card. Works without Hermiticity or independence.
3. Divide squared inequality by positive card²; positive dimension hypothesis is essential for genuine normalized trace.
4. Diagonal conjugation by arbitrary modulus-one z leaves each diagonal invariant because z_i conj z_i=1.
5. Averaging arbitrary such conjugations leaves that diagonal invariant; positive m needed for genuine average.
6. Exact telescope by induction.
7. Triangle inequality of endpoint differences; m=0 is valid only under Lean's totalized division convention (actual averaging uses m>0).
8. Nonnegative weighted squared error bound by termwise norm comparison and sum distribution; if s nonempty the assumptions force nonnegative epsilon.

Source (1) uses 1–5 after choosing an orthonormal eigenbasis. Trace estimates hold uniformly in arbitrary eigenphase powers without long-time Egorov. (2) sparse-window transfer concerns L² root-energy norms (difference bounded by norm of difference), not absolute difference of squared energies without further uniform mass assumptions. (5) uses 6–7 for a finite orbit of expectations of B, while fixed-point coherent state, smooth approximation and log-time estimates remain independent analytic premises. Source limits take fixed R then N→∞ then R→∞. Existing historical audit agrees. No complete analytical theorem proved by the module.

API inspection: exact existing imported complex Cauchy signature matches univ and functions z and diag A; Matrix.diagonal_mul and Matrix.mul_diagonal appear in existing LineBTsum and LineDOrbitPairFull; Complex.norm_natCast and nsmul_eq_mul have numerous existing uses; Finset.single_le_sum standard. The direct Complex.mul_conj rewrite in lemma 4 is algebraically right; if elaboration fails, existing HardyIdentity proves the same identity by changing to z*(starRingEnd ℂ) z=1 and using Complex.mul_conj' and hz followed by simp. No mandatory proposed correction. Lean unavailable locally; not compiled.

TRACE106 supplementary re-read: mathematical row-energy proof holds for coisometry FFᴴ=I; trace cyclicity and self-adjoint specialization exact; finite localization inputs supplied separately; pair-swap and odd cancellation exact; alias split requires actual lattice condition as hypothesis, and weighted tail bound uses R>0; exponent balancing assumes x≥1. No additional block found. Most compiler-sensitive names are simp distribution Finset.smul_sum and the reverse uses of Finset.sum_mul_sum; existing repository uses Finset.sum_comm and Finset.sum_mul_sum. No change to proof or compilation claimed.

Replay root candidate freshly executed: 1000 exact rational matrix/orbit cases PASS; optimized mode rejected before calculation. No repository writes or dense work.
