# Named small Weyl labels: actual same-geometric clean profile and the isolated zero-label spike

This is a scoped extension of the earlier native same-geometric Planck baseline 9c91098d (independently reviewed Half PASS), using the exact terminal shifted-root graph/half-density identities of TRACE766/1496/1524 and the localized cyclic Gibbs transfer there. It does NOT estimate the missing distinct-geometric signed sum. It identifies exactly why a collective clean Weyl norm average misses the canonical exceptional label.

## 1. Actual library and local terminal input

Let m lie in a fixed positive proportional corridor m~N of the literal map. Use the genuine corrected ordinary rooted period-m trace coefficients c_Z and the exact relative single-terminal Weyl factors F_(m,c,k)(Z) for the actual shifted trace Tr(W_k U^m). Here Z ranges over actual Fix F^m, c is a cyclic date, and k is the named ordinary physical Weyl label (with its actual phase convention). The trace term at root Z is c_Z F_(m,0,k)(Z), not an artificial independent label average. The antecedents give exact cyclic equality of unmarked coefficient for the different rootings of the same physical periodic orbit, and |c_Z|²=ν_m(Z) in the corrected calibrated convention, the native positive periodic stability weight. Sum_Z ν_m=1+O(e^-cm), and the proper-repeat sublibrary contributes exp(-c'm) (including any fixed polynomial factors). Use the same literal corrected stability convention as 9c91098d, not a termwise drop of the literal W6 ratio.

For ordinary small labels |k|≤N^kappa with a fixed sufficiently small kappa, the actual relative graph has forcing v=Jk/N, sup and localized l1 displacement O(|k|/N). The terminal character is e(k·Z_c). Its relative magnetic triangle and horizontal ribbon phase after factoring this character are O(N|v|²)=O(|k|²/N), and the relative half-density/vertical feedback log is O(|v|). Consequently, uniformly actual real roots,
    F_(m,c,k)(Z)=e(k·Z_c)[1+O((1+|k|)²/N)]          (k≠0).
At k=0 F is exactly one. This follows directly by the same small relative fixed point, scalar feedback and ordinary magnetic action calculation as the exact terminal source; the bound uses |k|²/N=o(1). For the cyclic pair mixing below, keep the full actual F, not just this pointwise approximation at every d. The same localized relative equations give finite-window approximation with error poly(1+|k|,N) exp(-c R) after retaining a radius R about the cut, in the actual periodic Gibbs coordinates. One can first approximate each shift displacement, ribbon and determinant/vertical local increment by the exponentially localized finite window; the phase derivative cost is at most polynomial in N and |k| in this small-label regime, and the real factors remain uniformly bounded. This is the existing local terminal-input premise of the reviewed Planck same-geometry proof. No arbitrary nonlocal history is inserted here.

Recall the native normalized cyclic periodic Gibbs transfer used in 9c91098d: for windows of length O(log N) about two cuts whose cyclic separation in both directions is at least C log N, the periodic joint expectation differs from the product of equilibrium window marginals by O(N^-J) for any prescribed fixed J, choosing C sufficiently large. One-point deviations from the equilibrium window law are exponentially small in m with the same polynomial window alphabet cost. This is the actual finite cyclic transfer/weak-Hölder perturbation estimate, not inference from mixing arbitrary long spanning observables. The underlying equilibrium measure is actual area. It applies to the bounded terminal factors after the finite-local-window approximation just stated. For short separation, the joint marginal of the involved local dates agrees with the actual equilibrium orbit joint law up to arbitrary inverse powers, because its total window length remains O(log N) and complement length proportional to N.

## 2. Exact same-geometric sector

In the squared shifted rooted trace define the same-geometric sector
    D_geo(m,k)=sum_(X,Y: X~Y) c_X F_(m,0,k)(X) overline(c_Y F_(m,0,k)(Y)),
where X~Y means different rooted points of the same primitive geometric orbit, not all unrelated fixed points. For primitive period m, cyclically enumerating Y=F^d X and using exact c_X=c_Y gives
    D_geo(m,k)=sum_Z ν_m(Z) sum_(d=0)^(m-1) F_(m,0,k)(Z)
                                        overline(F_(m,d,k)(Z))
                      + O(e^-cm)
since the overcount on proper repeats costs at most m times their exponentially small positive weight. This is an exact signed sector, not the total.

For k=0 it follows immediately that
    D_geo(m,0)=m+O(e^-c'm).
For k≠0 use the fully localized terminal factors. Their equilibrium mean mu_(m,k) is O((1+|k|)²/N), because their leading single-date e(kx) has exactly zero area mean and the real relative error has the displayed uniform bound (the localized equilibrium extension satisfies the same real bound; equivalently take its local limit). At cuts of cyclic separation at least C log N the total d contribution is
    O(m |mu_(m,k)|²)+O(m N^-J)
      = O((1+|k|)^4/N)+O(N^(1-J)).
This step uses signed equilibrium product factorization, not summing m times the pointwise terminal remainder. In particular it is essential for even a fixed nonzero k.

For the other cuts at d≤C log N from either end, compare the two full F factors to their leading characters. The accumulated relative comparison costs O(log N (1+|k|)²/N). The periodic equilibrium identification gives the actual classical signed correlation
    C_d(k)=∫_(T²) e(k·(x−F^d x)) dx,
with C_0(k)=1 and C_-d(k)=overline(C_d(k)) by true area invariance. The finite cyclic transfer discrepancy is again arbitrarily small. The genuine Gibbs exponential correlation bound gives
    |C_d(k)|≤min(1,C (1+|k|)^{C'} exp(-c d))
via the fixed Hölder norm of e(kx). Thus choosing the constant in C log N large enough gives a negligible infinite correlation tail uniformly |k|≤N^kappa.

It follows for every sufficiently small fixed 0<kappa<1/4 (decrease further if required by the maintained terminal expansion), uniformly all named labels 0<|k|≤N^kappa and proportional m, that
    D_geo(m,k)
      = 1+2 Re sum_(d≥1) C_d(k) + o(1).                    (1)
The rough explicit error from the identified two terminal sizes is
    O((1+|k|)^4/N + log N (1+|k|)²/N) + O(N^-J')
for any required mixing accuracy J'. This is an actual native signed classical correlation of the fixed map. No claim is made that the correlation sum equals zero or Haar independently of k. For each fixed nonzero k it converges to the corresponding zero-frequency classical spectral density, and uniformly on the stated named label range it is O(log(2+|k|)). It is nonnegative as the limit of the orbit-group squared norm (also by the usual stationary positive covariance identity). In particular the order-N same-geometry spike occurs at the exact zero label and is absent on every other named label in this polynomial neighborhood.

## 3. Complete clean norm and the missing distinct signed compensation

For the exact physical shifted traces p_m(k)=Tr(W_k U^m), finite normalized Weyl Parseval gives
    (1/N) sum_(k mod N) |p_m(k)|²=N
for every m and every physical unitary. The corrected library has the actual trace approximation in its maintained corridor. In the complete forward/opposite-clock two-root sewing, the joined stationary manifold is clean/degenerate: an exact opposite-shift paired root relation closes with identity total clock, not a hyperbolic ordinary target. The Hessian factor I+(A−I)^-1+(A^-1−I)^-1 vanishes identically; the complete norm has the exact algebraic value above without trying to apply nondegenerate isolated-root stationary phase. This average cannot resolve the single zero label's exceptional coherence profile (1).

At k=0 the same-geometric sector in the original high canonical band has normalized contribution
    N^-2 sum_m w(m/N) m  → ∫ t w(t) dt =4,
for the original tent-squared w(t)=16(1−4|t−3/2|)_+². This is the canonical 4 part, not the target 8/3. Thus the distinct-geometric sector must contribute −4/3 in that exact normalization to prove the claimed plateau. For positive proportional clocks beyond N the clean complete Weyl norm alone cannot imply this distinguished single-label compensation. Both the positivity of the total norm and the sharp actual same-geometric spike profile are consistent with many values of the distinct-geometric signed remainder. A genuine signed distinct-label estimate at the fixed pin, not a more accurate unweighted collective average of all k, is still needed.

This conclusion concerns the ordinary corrected trace library and its calibrated stability weights. Literal sector conversion, if required for a different determinant/secular representation, must use its exact preserved W6 factors; no selected decomposition is identified termwise with another representation without proof. Native V_N=8/3, J2 and Sine2 remain open.
