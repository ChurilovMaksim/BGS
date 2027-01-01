# Actual both-shore sign-preserving Haar insertion compensation by the variable-duration fermionic hook transform

**Literal and precise scope.** Main fa83288b, original N=41^n, τ=10^-80, true W6, genuine Haar rank-one reflection and original common-origin neutral trace. Use the complete chart source library and exact arbitrary-permutation pseudo-orbit geometry of sibling `signed_cycle/native_balanced_variable_duration_fermionic_hook_exact_triangular_compensation.md` (source 85c209db), its verified variable-duration fermionic hook coefficient identity, and the earlier both trace/split phase derivatives from this folder. We retain all sign-preserving Haar contractions at each fixed pair of insertion degrees j,l; both shores can now split into arbitrary primitive pseudo-orbit collections, with their actual TWO correlated duration weights. There is a genuine relative all-fixed-order phase compensation on the SAME total-clock m source library; at t=m/N=1 its entire formal leading real-phase response is constant. Mixed-sign Haar cycles have a strictly smaller total positive and negative resulting clock and therefore cannot belong to this particular m-library. They are NOT deleted from the full physical problem. No absolute phase-mode cancellation, cot-level Lévy stationarity, or full BGS result is proved. In particular no marked self-inversion of the selected library is used.

## 1. Actual same-clock library and exact sign-twisted hook response

Use the sibling 85c209db parameter regime R=loglog(N+10), γ∈(2/3,1), ε=R^−γ, K=floor(A_*R^(2−2γ)), t=m/N in any fixed compact positive interval (canonical band or one containing 1), z=εt and M_c=−Z_(2,c) z²≍R^(2−2γ)→∞. Here D_c≍R², Z_2<0 and the exact loop log H_c(z)=exp Σ_{l≥2} Z_l z^l/l has bounded analytic log O(D_c) on a fixed disk. Thus D_c z³→0. Take the identical actual return-free source lists with d_i≥L=ceil[(1−ε)m/k], Σ d_i=m and residual s=m−kL=εm+O(k). Uniform k≤K gives the useful stronger duration comparison

    d_max≤(m/k)+s+1≤C m/k, since ε K=O(R^(2−3γ))→0.        (1)

Unlike the earlier fixed-ε result, this uniform bound holds for every admissible duration list, not just most lists. The sibling's once-counting for arbitrary upper/lower permutations, including disconnected cycles, gives exactly k! label choices. All connector product identities, adjacency exclusion, source goodness, literal ζ_N^m common phase, matched action and W6 relative error apply verbatim here at the same total positive and negative clocks. No direct or reflected determinant degree selection is imposed on this family: we compute an actual Haar-reflected trace insertion expansion.

Write w=e^(iφ), x=w−1, y=bar w−1, and view x,y as independent formal variables for coefficient extraction. The exact determinant-log expansion of the previous source gives

    p_m(V_w)=p_m+Σ_{j≥1} x^j (m/j) Σ_{d_1+…+d_j=m}∏ b_{d_i},

and its conjugate analog in y. For fixed j,l≥1, the common Haar-vector expansion is over permutations of j+l quadratic factors, with denominator (N)_(j+l). Restrict to sign-preserving permutations: every cycle lies entirely in the j positive or the l negative insertion labels. Grouping by the ordered cycles on each shore as in the one-sided source, the coefficient's geometric weight on an actual physical primitive cycle C on a shore is binom(d_C,a_C) where a_C≥1 counts the insertion labels assigned to it. Summing all assignments with Σ a_C=j gives exactly [X^j]∏_C[(1+X)^(d_C)−1]; similarly on the other shore at Y. The prefactor of the resulting unordered cycle collections is m² (j−1)!(l−1)!/(N)_(j+l), since ordering h cycles temporarily introduces 1/h! which cancels when returning to unordered primitive collections. This is the ACTUAL sign-preserving subset of the common Haar contraction, not two independent apertures; the denominator is (N)_(j+l), not (N)_j(N)_l.

For fixed source durations define the exact continuum class response after the same positive-root transfer as 85c209db,

    P_k^+(T,T';d)= (1/k!) Σ_(σ,τ) f(σ^-1τ)
                   ∏_{C∈σ}(T^(d_C)−1) ∏_{C'∈τ}(T'^(d_C')−1),
    f(π)=∏_{cycles γ of π} Z_|γ|(F_c),   Z_1=0.            (2)

Here T=1+X,T'=1+Y. The product on each shore is (−1)^(#cycles) det(I−X(T)P_σ), with X(T)=diag(T^d_i). Since (−1)^(#cycles σ+#cycles τ)=sgn(σ^-1τ), twisting f by this sign simply replaces Z_l by (−1)^(l−1)Z_l. The Schur involution sends a hook to its transpose. Thus the exact variable-duration hook identity Eq. (4) of 85c209db gives

    P_k^+(T,T';d)=k! Σ_{r=0}^{k−1} s_(r+1,1^(k−r−1))(Z)/d_r²
                           Tr[M_r(T) M_r(T')^T],
    d_r=binom(k−1,r).                                      (3)

This is the key exact both-shore algebra. It includes the correlated physical durations on the two shores without a false independent duration averaging, and both numerator signs from nontrivial primitive splits. It is not marked self-inversion; it is the ordinary finite determinant expansion and real character convolution applied to the identical source integrations. With M_r^{[j]}=[X^j]M_r(1+X), the actual selected coefficient x^j y^l at this chart and clock is therefore

    W_(j,l;c)= (m²/N²) [(j−1)!(l−1)!/(N)_(j+l)]
               Σ_{k=3}^K N^−k #dur· k!
                  Σ_r s_(hook transpose r)/d_r² E_d Tr[M_r^{[j]}(M_r^{[l]})^T].    (4)

The input geometry and conjugate orientation use the same local connector; the real Schur cycle coefficients are unchanged. The physical coefficient errors are controlled in §5 below. Both j,l≥1 are fixed; the one-sided cases use the separate source `native_all_fixed_order_one_sided_Haar_phase_selected_split_cancellation.md`.

## 2. A new exact variable-duration coefficient bound for the hook matrices

Let W=R^k, u=(1,…,1)/√k, H=u^⊥, and X(T)=diag(T^d_i). Write

    A=P_H X|H,   b=P_H X u,   c=u^T X u.

The definition M_r from 85c209db gives the following exact identity on Λ^r H (second term absent for r=0):

    M_r(T)=(1−c) Λ^r A + b∧ Λ^(r−1)A · ι_b.              (5)

Here ι_b is the contraction linear in b (transpose, not an antilinear adjoint in the formal polynomial variable). Proof: apply Λ^(r+1)X to u∧g and contract with u. The identity ι_u(Xu∧Λ^r Xg)=c Λ^r Xg−Xu∧ι_uΛ^r Xg, followed by projection to u-free forms, produces cΛ^r A−b∧Λ^(r−1)Aι_b because g∈Λ^r H and X is symmetric. Subtract the u-free compression as in M_r definition. This is also valid at the two endpoint hooks. M_r(1)=0, A(1)=I, and b(1)=0, c(1)=1. Using polynomial Taylor coefficients of T^d_i, the fixed order p coefficient of Λ^r A has op norm ≤C_p (r+1)^p d_max^p: choose at most p tensor factors in its exterior-power expansion, use the fixed derivative bounds of each factor, and restrict to the exterior subspace. The second term of (5) has two nonzero-order b factors. Consequently for every fixed j≥1,

    ||M_r^{[j]}||op ≤ C_j d_max^j (r+1)^(j−1).            (6)

There is an exact complementary hook identity. Let * be the real Hodge isometry on H. Hodge duality on W=T_u⊕H exchanges the u-free and u-occupied exterior subspaces, and intertwines Λ^a X with det X Λ^(k−a) X^(-T). Since X diagonal symmetric and det X=T^m, this gives

    M_(k−1−r)(T)=−T^m * M_r(T^−1) *^−1.                 (7)

The minus sign comes from exchanging the two compressions in M_r. Combining (1),(6),(7), and expanding T^m and fixed-order T^−1 coefficients, yields for every hook

    ||M_r^{[j]}|| ≤ C_j m^j/k,
    ||M_0^{[j]}|| ≤ C_j (m/k)^j.                         (8)

For r≤(k−1)/2 the first follows immediately from (6); for the complementary r it follows by (7), summing contributions of at least one derivative on M_(k−1−r), each bounded by C m^j/k. The endpoint bounds are exact scalar formulas

    M_0(T)=1−(1/k)Σ_i T^d_i,
    M_(k−1)(T)=(1/k)Σ_i T^(m−d_i)−T^m.                  (9)

These improve the naive k^j derivative bound that would obscure the leading column-end compensation.

## 3. Absolute coefficient estimates on non-endpoint hooks and signed row contribution

In the shrinking-ε regime the sibling gives positive coefficient majorant H^+(z)=exp(M_c/2+o(1)); its degree law is the even Poisson main term (mean degree M_c) plus total higher intensity o(1). Thus for every fixed p>0,

    Σ_(k≥1) h_k^+ z^k/k^p ≤ C_p exp(M_c/2)/M_c^p.       (10)

Here h_k^+=h_k(|Z|). Also the derangement hook ratio bound from 85c209db extends to all non-endpoint hooks:

    Σ_(1≤r≤k−2) |s_(hook r)(Z)|/d_r ≤ C h_k^+/k.       (11)

Indeed its proof covers r≤.4k, and duality of hook characters covers r≥.6k; the intervening range has exponential ratio since for a derangement the numerator of the hook character polynomial has at most floor(k/2) cycle factors, so |χ_r|≤2^(k/2), while binom(k−1,r) grows at exponent H(.4)>log2/2. Frobenius with absolute cycle weights gives (11), also for transposed hook indices.

The exact duration count gives #dur·k!/N^k=(k/N) z^(k−1)[1+O(K²/(εN))] uniformly. The base complete direct selected pair at that input clock and chart is, by 85c209db,

    P_(m,c)=(1+o(1)) t²/(N z) · e^(M_c/2)/M_c.          (12)

For r=0 (original COLUMN hook after sign twist), (8) bounds the term in (4), for j+l≥3, by

    |W_(j,l;c,r=0)| ≤ C/(N z) Σ_k h_k^+ z^k/k^(j+l−1)
                       ≤ C/(N z) exp(M_c/2)/M_c^(j+l−1).    (13)

All fixed t and factorial prefactors are absorbed in C; m²/N² × (m^j m^l/(N)_(j+l)) is bounded. For non-endpoint hooks, the trace product is bounded by d_r C m^(j+l)/k² from (8). Combining k entropy, (11), and (10) gives

    |W_(j,l;c,1≤r≤k−2)| ≤ C/(N z) exp(M_c/2)/M_c².      (14)

The remaining r=k−1 (original ROW hook h_k(Z)) must be summed with its actual sign, not by h^+. From (9), write c_j=[X^j]M_(k−1)(1+X)=(1/k)Σ_i[binom(m−d_i,j)−binom(m,j)]. Its polynomial has no constant-in-d_i term. For fixed j,l, E_d c_j c_l is a sum of same-label and two-distinct-label duration moments, each an exact polynomial in L and residual sums with denominators (k)_B by the uniform composition Dirichlet-multinomial formula of the one-sided source. Replace L,s by their leading expressions (1−ε)m/k, εm and discard lower powers of m; the errors after normalization have O(N^−1) times fixed polynomial-in-k coefficient bounds (s≫1), as in that source. After factoring m^(j+l)/k² the leading exact coefficient is a rational function R_(j,l)(k;ε) bounded at infinity, with poles only fixed nonpositive integers k=0,−1,…, and coefficients bounded for 0≤ε≤1. To see the boundedness algebraically, each c_j contributes a power d_i^a with a≥1; the normalized duration moment of d_i^a d_h^b is O(k^(−a−b)) from the exact factorial formulas as k grows with ε fixed. Thus k² times every such normalized term has nonpositive degree at infinity. Partial fractions yield a finite constant plus fixed powers (k+c)^−q, c≥0; uniform coefficient boundedness follows from fixed degrees and bounded polynomial dependence on ε. This is an exact signed row reduction, not a hypothesis of independent durations on the two shores.

Consequently its series (4), up to negligible absolute errors, is a finite combination of logarithmic integrations (including shifted powers) of H(z)−1 with at least the displayed 1/k factor. As 85c209db shows, H(v)=exp(−[−Z_2]v²/2+O(D_c v³)) is positive and ≤1 on 0≤v≤z; near zero |H(v)−1|≤C D_c v². Therefore ∫_0^z(H(v)−1)dv/v=O(1+log(M_c+2)), and fixed repeated integrations give polynomial logarithmic bounds. Shifted positive powers c correspond to z^−c∫_0^z v^(c−1)F(v)dv and do not raise these bounds. Low omitted k terms cost a fixed polynomial in R; the high k cutoff tail is exponentially small by Cauchy at a fixed multiple of the shrinking ε radius, choose A_* large for fixed j,l. Thus

    |W_(j,l;c,r=k−1)| ≤ N^−1 poly_(j,l)(R),              (15)

which is negligible relative to (12). This step keeps the true entropy/degree weights before replacing duration factors; no unsigned cancellation of h_k is presumed.

## 4. Selected real phase response and its precise limitations

For j=l=1 the exact sign-preserving Haar contraction is the independent-cycle term |p_m|²/[N(N+1)] times m², so on the selected same-source family its ratio to the base pair is precisely m²/[N(N+1)]→t². For j+l≥3, combine (13)–(15) with (12): all selected sign-preserving fixed higher orders have ratio O_{j,l}(1/M_c)+o(1) to P_(m,c). The same ratio conclusion holds after summing charts, because the bounds are uniform and the base is positive per chart. Together with the one-sided fixed-j split-cancellation source (which holds also in the shrinking-ε regime by the explicit endpoint exponent M(u−1/2)+o(1); its polynomial-Beta integrations then gain O(1/M)), the selected full sign-preserving formal leading polynomial is

    1+t(w−1)+t(bar w−1)+t²(w−1)(bar w−1)
      = |1+t(w−1)|².                                    (16)

This is a fixed-order statement: every fixed Taylor coefficient in the independent variables x,y has the indicated limit after division by the selected base pair. At the Heisenberg time m=N it equals |w|²=1 for all physical real phases, so every fixed nonconstant real-phase derivative of the selected sign-preserving family is smaller than the selected base by o(1). This is a genuine two-shore split compensation, with the exact variable-duration fermionic signs and all sign-preserving Haar contractions, not an independence approximation.

However the full common-Haar contraction also contains permutations with a cycle mixing positive and negative insertion labels. Such a mixed cycle aggregates a signed clock L_+−L_− with L_+,L_->0; its contribution reduces the total positive AND total negative resulting clocks by min(L_+,L_−)>0, and a zero aggregated clock contributes p_0=N. Therefore those terms CANNOT correspond to the particular selected geometric library consisting of complete matched source blocks of total resulting clock m on each shore. They enter different input-clock libraries and remain necessary for any full phase coefficient. In particular we are not asserting that the sign-preserving selection approximates the full Haar phase statistic absolutely. Even within the selected m-library, (13)–(14) give relative bounds involving exp(M_c/2)/M_c², which can still be superconstant after summing the chart packing. They do not prove absolute cancellation of a fixed nonzero phase Fourier mode or the cot-level Lévy generator. A Taylor coefficient limit at every fixed order cannot be exchanged with the phase Fourier integral without uniform insertion-order control; none is proved. The physical finite triangle of 85c209db is an identity only after including the full determinant coefficients and is NOT applied as a coefficientwise self-inverse map to this marked reflection library. Thus the result is a genuine but scoped sign mechanism, not a claim of absolute universality.

## 5. Actual error budgets

The all-order source/target geometry in 85c209db already treats arbitrary collections of cycles on both shores with label quotient k!, matched total clock m, and exact connector product before degree weighting. In the present fixed insertion degrees, coefficient weights before normalization are at most fixed powers of m,k; the number of ordered allocations for fixed j,l grows at most polynomially in k. All choice entropy through k≤K is exp(O(K logN+K logK))=exp(o(√N)); minimum source durations L≫√N, so actual source-goodness, hard collar smoothing, product area integration and true finite-shadow errors remain exp(−c√N+o(√N)) even after these weights. The grouped true scalar ζ_N^m cancels exactly, and first-jet comparison on matched source dates and relative W6 modulus error are the same O(N^−1+o(1)) as in 85c209db. The positive absolute chart product budget at fixed clock is N^−1+o(1) after exact normalized prefactors, since the total permutation pair count/k!≤k!, color integrals have disjoint support and absolute mass ≤C^k Δ^(2k), duration count≤C^k N^(k−1)/(k−1)!, and all insertion degrees are fixed. The resulting corrected-to-W6 error is N^−2+o(1) per chart per clock. Coefficientwise duration-count replacement O(K²/(εN)) and the finite moment polynomial replacements in §3 cost N^−2+o(1) using the absolute Cauchy majorants on the fixed multiple shrinking disk. Across ≤CN charts these are N^−1+o(1), negligible against the selected direct superconstant leading sums. The warning about absolute residual in §4 concerns the surviving analytic hook terms, not these controlled approximation errors. No native full phase-flatness, no-vacuum bound, weak Sine₂, or J₂ conclusion is claimed.
