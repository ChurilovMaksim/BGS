# Exact arithmetic replay of the finite projected chronology at level 30

The map, the estimates preceding the arithmetic replay, and the precise
scope of the sign are stated in the [proof](../../../mathematics/fixed-map/native_hard_fejer_n30.md).

From the repository root, with Node.js:

```sh
node computations/verification/replay_native_hard_fejer_n30.cjs > /tmp/bgs-projected-n30.txt
cmp evidence/research/native_hard_fejer_n30/expected.txt /tmp/bgs-projected-n30.txt
node --no-opt computations/verification/replay_native_hard_fejer_n30.cjs | cmp evidence/research/native_hard_fejer_n30/expected.txt -
```

The 66 guards use integer and rational operations on BigInt values. Numeric
displays are truncated toward zero and are not used in the guards. The replay
checks inequalities deduced in the proof; it does not enumerate the spectrum,
reconstruct the full canonical statistic, or formalize the analytical proof.
It covers only the unpunctured hard projection at \(N=41^{30}\) with the
unmodified coupling and original causal inverse.

## Prerequisites and what is reproduced here

The links are pinned to repository commit 7f72eb80c37c2f0e1d090e26af90017873113754. “Inherited” identifies the precise public argument reused, not a numerically copied finite result.

| Annex input | Public locator and scope | Level-30 verification |
|---|---|---|
| Literal \(\tau\), raw modular Weyl convention, \(\exp(is A)M\), physical chirp | [FM-001 §1](https://github.com/ChurilovMaksim/BGS/blob/7f72eb80c37c2f0e1d090e26af90017873113754/mathematics/fixed-map/fixed_model_symmetry_theorem.md#1-the-unchanged-quantum-operator-and-the-physical-symbol), not its ordinary-midpoint symbol | Annex §1 writes the raw coefficient formula; guard generates the support and checks its integer data and the matching raw chirp/Egorov convention. |
| Pell depths, \(F\), \(X\), hard chord mask, exact bare reduction and scalar-arm trace | [TRACE-995, especially bare shifted diagonal, chronology and all-\(n\) bare scaling](https://github.com/ChurilovMaksim/BGS/blob/7f72eb80c37c2f0e1d090e26af90017873113754/mathematics/fixed-map/native_projected_central_signed_tower.md). [TRACE-1002, Unchanged true response](https://github.com/ChurilovMaksim/BGS/blob/7f72eb80c37c2f0e1d090e26af90017873113754/mathematics/fixed-map/native_hard_fejer_through29/level28_causal_closure.md#unchanged-true-response) gives the analytic inverse on \(Q\) and its true terminal phase. | Annex §1 derives the necessary bare ranks and moments and §5 proves the new whole signed terminal nuclear estimate. No finite sign from another level is used. |
| Two dynamical skew conjugations, exact quadratic correction, midpoint on one common seam | [TRACE-813 §§1, 4–5](https://github.com/ChurilovMaksim/BGS/blob/7f72eb80c37c2f0e1d090e26af90017873113754/mathematics/fixed-map/physical_native_41_n33_full_M_orbit_local_trace.md). Use its dynamical algebra and exact midpoint construction only. Uniform mode estimates and original coefficient arithmetic are in [TRACE-980 §§1, 3](https://github.com/ChurilovMaksim/BGS/blob/7f72eb80c37c2f0e1d090e26af90017873113754/mathematics/fixed-map/native_finite_scalar_erasure_flux_through29.md); see its [source verifier](https://github.com/ChurilovMaksim/BGS/blob/7f72eb80c37c2f0e1d090e26af90017873113754/computations/verification/replay_native_finite_erasure_flux_through29.py). | Annex §2 and the guard use the uniform mode bounds at \(n=30\), \(L=10^{18}\). No coefficient census, error bound, or gap theorem specialized to level 33 is imported. |
| Static cuts, common seam and physical Schatten-two output | [TRACE-1002 level-29 proof §§1–3](https://github.com/ChurilovMaksim/BGS/blob/7f72eb80c37c2f0e1d090e26af90017873113754/mathematics/fixed-map/native_hard_fejer_through29/level29_chronological_proof.md), following the exact identities in [level-28 power comparison](https://github.com/ChurilovMaksim/BGS/blob/7f72eb80c37c2f0e1d090e26af90017873113754/mathematics/fixed-map/native_hard_fejer_through29/level28_physical_power_comparison.md). | The weighted rail square-root cutoff is \(p^{15}\), giving \(\mathcal E_4=242\). Annex §2 includes the \(n=30\) inequalities to which the older algebra applies and the guard computes the resulting directed values. Neither the old row/nuclear estimates nor any level-29 scalar/causal sign are used. |
| Physical actual-bin square mass and Hilbert–Schmidt comparison for moved probes | Same bare generating formula and positional Poisson comparison as [TRACE-995](https://github.com/ChurilovMaksim/BGS/blob/7f72eb80c37c2f0e1d090e26af90017873113754/mathematics/fixed-map/native_projected_central_signed_tower.md) and [TRACE-1002 level-28 power comparison](https://github.com/ChurilovMaksim/BGS/blob/7f72eb80c37c2f0e1d090e26af90017873113754/mathematics/fixed-map/native_hard_fejer_through29/level28_physical_power_comparison.md); exact constants in the annex override preceding finite specializations. | Annex §3 proves the common shifted-grid and linearized-gauge bound, valid in every \(M\)-commuting probe basis. It checks \(I_*<82400\) with the actual projector norms, not only scalar angular matching. |
| Uniform \(T\)-color \(B_{P,j}^2\), true hard angle/mask, marked terminal | No inherited numerical cap. | Annex §§4–5 include the fixed-clock-pair signed derivative cancellation, its common color multiplier, the exact hard mask, the bare switched nuclear average, positive slot marginals, and actual physical terminal estimates. The guard uses only \(3.519\cdot10^{-8}\) for \(B_{P,j}^2/N\). |
| Actual radial inverse, true \(Q\) lift, phase correction, final sign | No inherited finite causal sign. | Annex §§6–7 contain the all-color radial trace-ideal comparison, compensating kernel estimate, complex low-rank Schur lift using a positive Fejér average, and genuinely phase-adapted sign. |
