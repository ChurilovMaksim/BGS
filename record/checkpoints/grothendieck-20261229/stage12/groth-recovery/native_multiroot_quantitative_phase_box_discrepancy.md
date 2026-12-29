# Quantitative joint conditional circle-box discrepancy for populated native multiroot detectors

Use the exact original native harmonic result 396b90df7eee358a477673135421041fcb5670ec222a9c39a628af62a4779f6e: the exact one-anchor harmonic bound (1) in native_multiroot_phase_haar_exact_harmonic_cap.md. For clarity all definitions are as in that source: original odd N, true W6 b_X,z_X on G_m, arbitrary nonnegative correlated displacement detector s on G^{k-1}, mass Z_s and foreground ratio Q_s=Z_s/(N D_m^{(k-1)/2}||s||₂). For any d distinct selected coordinates from the k actual root phases let μ_v be their conditional angular law at the exact displacement data.

**Theorem.** For every fixed d≥1 there exists C_d depending only on d and the native fixed-map harmonic cap such that
\[
 \mathbb E_s\sup_{I_1,\ldots,I_d}
  \left|\mu_{\mathbf v}(I_1\times\cdots\times I_d)
                  -\prod_{j=1}^d|I_j|\right|
          \le \min\left(1,\frac{C_d}{\log(2+Q_s)}\right).              \tag{1}
\]
Arcs and endpoint conventions may be chosen after observing v. This is mean conditional **box discrepancy**, not TV of discrete phases against continuous Haar. No dimension of untested root list k enters except through the actual foreground ratio, and no independence of displacement data is presumed.

**Proof.** Use the already registered one-dimensional Selberg bracket in EXT-CHOI-2000-SELBERG-WINDOW, Choi (2000) §3 eqs. (3.9)–(3.14), printed pp.1081–1082, DOI 10.1090/S0002-9947-99-02275-8 (the periodic BV inequality there credits Vaaler Theorem 19). For degree L≥1 it gives real trigonometric U_j,L_j at each interval I_j, with L_j≤1_{I_j}≤U_j on the circle, U_j≥0, and
\[
     \int U_j=|I_j|+O(1/L),\qquad
     \int(U_j-L_j)=O(1/L)
\]
uniformly over intervals. If using the half-value endpoint formulation, enlarge the arc by arbitrarily small ε for the upper and shrink for lower so the pointwise open/closed endpoint variants are valid; degree and uniform estimates unchanged (then let ε↓0). Circular wrap is handled by translation or splitting. This is only the classical one-dimensional approximation input, not a quoted multidimensional phase theorem.

On the d-torus define
\[
 P^+=\prod_j U_j,\qquad
 P^-=\prod_j U_j-\sum_j(U_j-L_j)\prod_{i\ne j}U_i .
\]
The upper dominates the box indicator. The lower is below it: telescope the difference between the nonnegative product ∏U and ∏1_I and bound each difference term by (U_j−1_I)∏_{i≠j}U_i≤(U_j−L_j)∏_{i≠j}U_i. Their Haar means differ from the actual box volume by O_d(1/L). The individual U_j and U_j−L_j are nonnegative, so each Fourier coefficient has modulus at most its constant term ≤C. Each has degree ≤L. Hence the product-polynomial coefficients of P± at every vector h∈[-L,L]^d are bounded by C_d, uniformly in the chosen box; independently of its location or endpoint convention.

For any μ_v, bracket and integrate and subtract Haar. The constant term cancels, leaving pointwise discrepancy bound
\[
 C_d/L+C_d\sum_{0<\|\mathbf h\|_\infty≤L}|\widehat\mu_{\mathbf v}(\mathbf h)|.
\]
This deliberately weaker counting-coefficient version of the multidimensional Erdős–Turán–Koksma estimate suffices; no extra multidimensional theorem or optimal constant is needed. Take the supremum in all boxes and then average, applying the exact multi-root harmonic inequality (1) of 396b90df: every nonzero vector has h_*≤L, so the sum costs at most C_d(2L+1)^d L exp(C'L)/Q_s. For Q_s sufficiently large choose L=floor(log Q_s/(2(C'+1))), increasing constants to cover small values. Then the second term is O_d((log Q_s)^{d+1} Q_s^{-1/2}) and the first O(1/log Q_s). Together with trivial bound 1 this proves (1).

The one-dimensional version is compatible with the sharper standard weighted Erdős–Turán inequality (EXT-ERDOS-TURAN-1948-DISCREPANCY); no new basic discrepancy inequality is claimed. The result is a quantitative application to arbitrary fully correlated native root displacements with all fixed and growing Fourier harmonics supplied by the already proved exact TRACE625 cap. It does not bound the signed unmarked native spectral form factor at its natural normalization, or solve BGS.
