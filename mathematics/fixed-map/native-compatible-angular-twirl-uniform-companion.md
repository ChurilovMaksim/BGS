# Uniform angular scalar-twirl approximation for full compatible spectral observables at arbitrary physical strength

**Companion to BGS-TRACE-1815.** All-m bounded conjugation-invariant angular-Lipschitz tests: uniform deck vs independent scalar Haar twirl O(L log(2N)/sqrtN) canonical, O(L/sqrtN) even. No radial Haar or pin conclusion.

**Companion to exact native scalar-deck covariance**, source `native-compatible-exact-scalar-deck-symmetry-revised.md` SHA256 `90b994dee28a68f725b8284568022d591927a2ab650ca8bac6804b0d0affb867`. All its full ordinary matrix-cover identities and finite quadratic scalar phase bound are retained, in either of the two explicitly chosen matrix gauges. New consequence: a quantitative comparison of the full uniform compatible deck-marked spectral law with its independent uniform scalar twirl, against the stated angular-Lipschitz conjugation-invariant tests (projective spectral data are unchanged exactly by scalar rotation), with no need to specify a phase at zero trace or divide by any event probability. Not Haar equidistribution of eigenvalue gaps, no pinned statement, not arbitrary point-dependent rephasing. Valid for literal physical β=Nτ and all other real β, uniformly all integer m≥1.

Let V be the actual sampled matrix with uniform h mod N, then uniform x∈F_h, N=41^n. Let Θ independent uniform [0,2π). Consider a bounded measurable conjugation-invariant function G on U(N) with uniform angular Lipschitz constant L:

  |G(e^{iθ}V)−G(e^{iφ}V)|≤ L d_circle(θ,φ)                        (1)

for all V, θ,φ, where d_circle is shortest arc distance. The function can depend on N and need not be smooth in any other directions. Then

  **|E G(V)−E G(e^{iΘ} V)| ≤ C L log(2N)/√N**                     (2)

in the canonical integer representative gauge, and **≤ C L/√N** in the even integer representative gauge. Constants uniform every compatible clock, all fixed/weak strengths and all such observables. Adding any scalar-invariant function to G costs zero (no dependence of (2) on its absolute sup norm). Example: spectral normalized empirical-circle averages against any fixed Lipschitz angular function obey (1), as do bounded Lipschitz tests of normalized spectral measures in circle-Wasserstein metric. This is a rotation comparison of full spectral observables, not total variation against a continuous unitary distribution. It does not assert anything about a single selected deck at generic clocks, and it cannot observe the pin.

## 1. Scalar charge estimate applies to every conjugation-invariant charged function

If F_k is bounded measurable, conjugation-invariant and F_k(e^{iθ}V)=e^{ikθ} F_k(V) for an integer k≠0, the proof of (11) in the exact source gives directly

  |E F_k(V)| ≤ C ||F_k||∞ p^{2v_p(k)} (log(2N))²/N,               (3)

and without log² for even integer gauge. Indeed conditional on starting coset h_0 and starting V_0, the actual sampled matrix is e_N(P_{m,h_0}(a)) conjugate of V_0 (times the canonical parity sign when applicable), with independent uniform residue a. Charge and conjugation invariance factor out F_k(V_0). The exact same quadratic Gauss average and parity Fourier expansion, averaged over cosets, give (3). No use of Tr V, its nonzero indicator, or phase normalization is necessary. For n≤2v_p(k) the bound follows trivially from p^{2v_p(k)}/N≥1, as in the revised source. This step is valid uniformly any bounded charged function, even if it is discontinuous in V outside the scalar orbit.

Define the angular Fourier coefficient

  G_k(V) = ∫_circle G(e^{iθ}V)e^{-ikθ} dθ/(2π).

It is conjugation-invariant and has scalar charge k by the integral change of variable. Also for k≠0, evaluate G_k(e^{iπ/k}V)=−G_k(V); integrating the difference and using (1) gives ||G_k||∞≤π L/(2|k|). The k=0 coefficient is exactly the conditional scalar-twirled mean; no approximation there.

## 2. Positive trigonometric kernel and p-adic harmonic summation

Work with normalized circle Haar and let F_H(θ)=H^-1 |Σ_{j=0}^{H−1} e^{ijθ}|² be the Fejér kernel, H≥2. It is positive of trigonometric degree H−1, integral1, and F_H(θ)≤C min(H,1/(H θ²)) on |θ|≤π. Also F_H(θ)≥cH for |θ|≤1/H by the sine formulas and small-angle lower chord inequality. The nonnegative unit-mass kernel K_H=F_H²/∫F_H² has trigonometric degree 2H−2, and all Fourier coefficients │Khat_H(k)│≤1 since K_H≥0 and integral1. The denominator ≥cH by the same small central arc. The numerator ∫|θ|F_H²≤C, since on |θ|≤1/H integrate C H²|θ|, and outside integrate C/(H²|θ|³). Thus

  ∫ d_circle(θ,0) K_H(θ) dθ/(2π) ≤ C/H.

By (1), the convolution G^{(H)}(V)=∫G(e^{iθ}V)K_H(θ)dθ/(2π) approximates G uniformly within C L/H. Since the kernel is a finite trigonometric polynomial, its exact finite expansion has k=0 term G_0 and all other terms coefficients of absolute modulus≤1 times G_k (up to the harmless Fourier sign convention). Bound their means by (3) and the difference estimate for G_k. Crucially, the p-adic weighted sum is only linear in H:

  Σ_{k=1}^H p^{2v_p(k)}/k
       = Σ_{j=0}^{floor log_p H} p^j Σ_{a≤H/p^j, p∤a} 1/a
       ≤ C_p H.                                                  (4)

Indeed the inner sum ≤1+log(H/p^j). Write j=floor(log_p H)−u so p^j≤H p^-u and the logarithm≤(u+1)log p. The resulting geometric series weighted by u+1 converges for fixed p=41. This improves the naive k² bound. Combining signed positive/negative Fourier components up to cutoff 2H−2 gives

  |E G(V)−E G_0(V)|≤C L[ H^-1 + H(log(2N))²/N ]

in canonical gauge, and the same without log² in even gauge. Choose H of order sqrt N/log(2N) in the former and sqrt N in the latter (for bounded small N increase C or use angular oscillation bound πL). This proves (2). All bounds derive from exact ordinary scalar covariance and elementary circle kernel and p-adic arithmetic. No statement about raw determinant phase at frequency N: functions having such angular oscillation have large L, so the estimate does not enforce Haar for them.

This uniform weak angular comparison is valid even when Tr V=0 with positive probability, since the charged Fourier functions are defined directly on the full spectral matrix and never use a trace phase. At generic 5∤m, the main source provides additionally pointwise trace nonzero at actual algebraic β and conditional phase equidistribution; neither that nonvanishing proof nor any tightness inputs are required for (2). Exact same coset projective laws and finite scalar subgroup at individual stabilized decks remain as stated in the primary source. No full Q–Haar or BGS result.
