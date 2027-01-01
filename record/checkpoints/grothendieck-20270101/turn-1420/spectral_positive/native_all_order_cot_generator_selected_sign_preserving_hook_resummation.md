# Actual all-insertion-order cot-level generator of the sign-preserving matched source library

**Literal and precise scope.** Main fa83288b, original N=41^n, τ=10^-80, true W6, genuine Haar rank-one reflection and its actual cot-level Lévy phase measure dφ/(2sin²(φ/2)). Use the same variable-duration arbitrary upper/lower permutation library and exact fermionic hook transform of sibling `signed_cycle/native_balanced_variable_duration_fermionic_hook_exact_triangular_compensation.md` (85c209db), with the exact two-shore sign twist, wedge formula and physical contraction correspondence in `native_both_shore_sign_preserving_Haar_split_hook_phase_compensation.md`. We now resum **ALL** insertion degrees in the cot-level integral exactly, using a beta identity, not a formal fixed-order series. On the genuine selected geometric library of resulting total clock m on each shore, all sign-preserving Haar contractions contribute a relative factor 4π(t²−t) to the positive base pair, t=m/N, hence cancel at leading order at Heisenberg m=N. The relative error is O(1/M_c)+o(1) at chart scale; absolute residual is not controlled to zero. Mixed-sign Haar cycles have a smaller resulting total clock and are not part of this m-library; they remain in the full native generator. No phase-flatness, absolute nonzero Fourier cancellation, marked self-inversion, or full BGS result is claimed.

## 1. Exact cot integration of the common-Haar insertion expansion

With w=e^(iφ), x=w−1,y=bar w−1, the rank-one insertion expansions in the two previous sources are exact finite polynomials for p_m(V_w) and its conjugate. For j≥2 a pure one-sided term has cot integral zero exactly:

    ∫_0^(2π) x^j dφ/[2sin²(φ/2)] = −2∫_0^(2π) w x^(j−2) dφ =0,

because y=−x/w and xy=4sin²(φ/2), and the last polynomial has no constant mode. The same holds for pure conjugate terms. The j=1 one-sided principal-value integral is −2π, since its real integrand is −1 and its imaginary part cancels by symmetric principal value. For j,l≥1 both sides regularize the Levy singularity and ordinary integration gives

    ∫ x^j y^l dφ/[2sin²(φ/2)]
      = 4π (−1)^(j+l−2) binom(j+l−2,j−1).                (1)

Indeed this is twice the integral of x^(j−1)y^(l−1); its constant circle coefficient is the binomial convolution. Multiply the exact sign-preserving Haar factor (j−1)!(l−1)!/(N)_(j+l) from the two-sided source. The factorials cancel and standard beta integration gives

    4π (−1)^(j+l) (j+l−2)!/(N)_(j+l)
      = (4π/N) ∫_0^1 (1−u)^N (−u)^(j+l) du/u².        (2)

Thus ALL finite insertion degrees (up to m on each shore) can be summed inside this exact beta integral. For an actual ordered primitive collection on a shore its insertion polynomial is ∏(T^(d_C)−1), T=1+x, with exact geometric degree weights (binomials). At x=y=−u this becomes ∏[(1−u)^(d_C)−1] on each shore. No probability weight or artificial phase is introduced. Every target collection has at least one cycle, hence the product of the two collections is O(u²) at zero and the beta integral is absolutely convergent at each N. This is the decisive difference from a bound on all fixed derivatives near the identity: here no high insertion orders are dropped.

The genuine j=1 one-sided physical term at m is t times the base pair, as exactly proved by Haar mean; the two one-sided terms together contribute −4π t P_(m,c). All higher one-sided terms are killed coefficient-by-coefficient by the first displayed identity, regardless of their primitive representation and before taking physical approximations.

## 2. Exact same-source hook formula for the integrated two-shore response

Use the sibling 85c209db parameters R=loglog N, ε=R^−γ, 2/3<γ<1, K=floor(A_*R^(2−2γ)), z=εt and M_c=−Z_(2,c) z²≍R^(2−2γ)→∞, with actual D_c≍R². Every complete source list d_i≥L=ceil[(1−ε)m/k], Σ d_i=m, s=m−kL, satisfies d_max≤C m/k since εK→0. The number of lists is nDur=binom(s+k−1,k−1). Use the same ordered pair of arbitrary permutation collections with true no-common-successor condition and the same exact once-counting k!, same local proper cell colors and same true W6 phase correction. Both grouped shores have total physical clock m.

As proved in the two-sided source, sign-preserving Haar contractions at insertion degrees j,l have the exact physical signed response generating polynomial

    P_k^+(T,T';d)=k! Σ_{r=0}^{k−1} [s_(hook transpose r)(Z)/d_r²]
                               Tr[M_r(T) M_r(T')^T],       (3)

where d_r=binom(k−1,r). The sign twist Z_l→(−1)^(l−1)Z_l is exact: multiplying all primitive factors (T^d−1) instead of (1−T^d) on two shores multiplies the relative permutation by its sign, hence conjugates the Schur hook. No arbitrary marker family has been declared self-inverse. The durations may differ across sources; the same source durations appear on both shores and the exact matrix M_r(T) retains all subset-degree correlations. Pure one-sided terms are treated separately above.

For the actual selected two-sided sign-preserving contribution to the normalized cot-level generator of |Tr U^m/N|², combine (2),(3) and the true physical rooted weights to obtain

    J2_(m,c) = (4π m²/N³) Σ_{k=3}^K N^−k nDur·k!
                     Σ_r [s_(hook transpose r)/d_r²] E_d B_r(d),
    B_r(d)=∫_0^1 (1−u)^N Tr[M_r(1−u)^2] du/u².          (4)

All matrices are real symmetric for real T, so transpose has become equality. The corresponding selected direct pair is

    P_(m,c)= N^−2 Σ_{k=3}^K N^−k nDur·k!
                          Σ_r [s_(hook transpose r)/d_r²] (m/k)^2 d_r,       (5)

because M_r'(1)=−(m/k)I exactly, irrespective of variable durations. It is the positive actual complete chart pair of the sibling, with P_(m,c)∼t² e^(M_c/2)/(N z M_c). Formula (4) includes all insertion-order sign-preserving contractions, and the same m-library response is

    Jsp_(m,c)=−4π t P_(m,c)+J2_(m,c).                    (6)

The restriction to sign-preserving common-Haar permutations is genuine: every mixed-sign cycle sums positive and negative insertion clocks, reducing the total positive/negative output clock by their positive common minimum; zero output produces p_0=N. Thus mixed-sign terms cannot have both resulting totals equal to the original m, so they do not belong to this particular m0=m geometric source library. They may contribute strongly from m0<m and cannot be omitted in a full generator theorem.

## 3. Uniform full-u bounds for the actual hook matrices; endpoint asymptotics

For real 0≤T≤1 let X=diag(T^d_i), H=u0^⊥, A=P_H X|H, b=P_H X u0, c=u0^T X u0. (Here u0 is the fixed constant unit vector; the integration variable remains u.) The exact wedge identity proved in the two-sided source is

    M_r(T)=(1−c) Λ^r A + b∧Λ^(r−1)A · ι_b.

Since A positive contraction, both terms are positive semidefinite (wedge/contraction adjoint for real b). With T=1−u we have 0≤1−c≤min(1,u d_max) and ||b||≤||X−I||≤min(1,u d_max), giving

    0≤M_r(1−u)≤2 min(1,u d_max) I,
    B_r(d)≤ C d_r (m/k)^2/(N+1).                         (7)

The second follows integrating (1−u)^N and d_max≤Cm/k; it holds for every r and source duration list. No all-order factorial coefficient estimates are needed.

For endpoint r=0, M_0(T)=1−k^−1Σ T^d_i. Put v=−log(1−u), u=1−e^−v, du=e^−v dv, dbar=m/k. Then

    M_0(1−u)=dbar v + O(dbar dmax v²),     0≤M_0≤dbar v.

The inequality follows from 0≤t−(1−e^−t)≤t²/2. Also 1≤v/(1−e^−v)≤1+v by e^v≥1+v. Consequently squared integrals against e^−(N+1)v give, uniformly all admissible d,

    B_0(d)=dbar²/(N+1) [1+O((1+dmax)/N)]
          =dbar²/(N+1) [1+O(1/k)].                       (8)

For instance the square-error bound is C dbar² dmax v³, and the main factor (v/u)² differs from 1 by O(v+v²); integrating with the exponential weight gives the stated relative error. For k=O(R^(2−2γ)) these controls apply uniformly all native chart clocks.

For endpoint r=k−1 the exact scalar formula (also Hodge complement) is

    M_(k−1)(1−u)=e^−mv [k^−1 Σ e^(d_i v)−1].

Its bracket equals dbar v + O(dbar dmax v² e^(dmax v)), with bound dbar v e^(dmax v). For k above any sufficiently large fixed constant, dmax≤Cm/k gives N+2m+1−2dmax≥cN. The square-error integral with weight e^−(N+2m+1)v/u² is therefore bounded relative to dbar²/(N+2m+1) by O(dmax/N). Again using v/u between 1 and1+v gives the exact leading form

    B_(k−1)(d)=dbar²/(N+2m+1) [1+O(1/k)].                 (9)

The leading coefficient is independent of EACH individual duration list, which is essential to preserving the signed row Schur sum. Small fixed k can be bounded by (7) and are only polynomial in R at chart scale.

## 4. All-order signed chart estimates and exact leading Heisenberg cancellation

Use the sibling analytic shape at shrinking z: H^+(z)=exp(M_c/2+o(1)); G(z)∼exp(M_c/2)/M_c. Derangement hook bounds extended symmetrically in the two-sided source imply Σ_{1≤r≤k−2}|s_hook(Z)|/d_r≤C h_k^+/k and the inverse-moment bound Σ h_k^+ z^k/k²≤C exp(M_c/2)/M_c². Exact duration count gives nDur·k!/N^k=(k/N) z^(k−1)[1+O(K²/(εN))]. Therefore the non-endpoint contribution to (4), using (7), is bounded absolutely by

    C/(N z) exp(M_c/2)/M_c²,                              (10)

which is O(1/M_c) relative to P_(m,c).

At r=0 (original COLUMN hook after sign twist), (8) gives the leading scalar coefficient 4π m²/[N(N+1)] times the r0 term of (5). The error bound O(1/k) in (8) and the absolute h_k^+ majorant again cost only (10). The r0 term of (5) equals the full P_(m,c) up to a relative O(1/M_c)+o(1): for non-endpoint hooks use (5) and the same inverse-moment sum, for the remaining original row-end hook use the exact signed integral Σ h_k(Z) z^k/k =∫_0^z(H(v)−1)dv/v=O(1+log(M_c+2)) plus the harmless finite low k/cutoff tails. This last assertion holds also for variable durations because dbar is exact and the duration-count replacement cost is N^-1+o(1) after normalization using H^+.

At r=k−1 (original ROW hook h_k(Z)) in (4), the independent leading coefficient (9) similarly yields a multiple of the signed logarithmic integral of H_c rather than an absolute h_k^+ sum. Its O(1/k) duration-dependent error is bounded by (10), and the finite small k terms polynomial in R are exponentially negligible against P. Therefore altogether

    J2_(m,c) = [4π m²/(N(N+1)) + O(1/M_c)+o(1)] P_(m,c),
    Jsp_(m,c) = [4π(t²−t)+O(1/M_c)+o(1)] P_(m,c).      (11)

All estimates uniform across charts and fixed positive t intervals. At t=1 the leading selected sign-preserving cot-level generator vanishes, and at t>1 it has a genuine positive leading sign. These are ALL insertion orders, finite before integration, rather than a Taylor limit. The row/interior error exp(M/2)/M² can still be superconstant after summing the chart packing: no absolute cancellation is proved. Higher or mixed-sign primitive families may compensate this selected effect in the actual full generator. The phase-circle nonzero Fourier coefficients of a bounded ratio are not determined by (11).

## 5. Absolute physical transfer budget after exact cot integration

The all-order phase integration does not introduce huge insertion-count entropy: it was performed EXACTLY before geometric coefficient transfer, using the original primitive collections and their true integer durations. For each raw upper/lower collection pair, the resummed sign-preserving weight is (4π m²/N³) times

    ∫_0^1 (1−u)^N/u² · ∏_upper[(1−u)^(d_C)−1] ∏_lower[(1−u)^(d_C')−1] du.

Each product has at least one factor, and every d_C≤m. Thus its absolute value before the prefactor is at most ∫(1−u)^N min(1,m u)^2/u² du≤m²/(N+1). With m∼N, the normalized prefactor-weight is O(1), the very same scale as the original complete geometric library in the sibling 85c209db. The one-sided surviving term −4π t P likewise has bounded normalized weight. Therefore actual positive-envelope coefficient throughput per chart per clock remains N^−1+o(1) by the same label quotient, duration entropy, proper disjoint chart cells and positive root transfer. The number of physical collection choices and duration lists has entropy exp(O(K logN+K logK))≪exp(c√N); no number of insertion assignments enters this bound because it has been summed in the exact beta integral. Relative physical W6 correction O(N^−1+o(1)) remains valid as total clocks are m; absolute corrected/literal and root/collar errors are N^−2+o(1) per chart per clock, negligible even across all charts. The phase integral and true geometric cut recovery therefore apply to the actual selected W6 coefficients. No uncontrolled exchange of an asymptotic series with the infinite cot measure is involved: all insertion sums are finite for each physical m,N, the double sum has the two vanishing factors at u=0, and the one-sided principal value is taken by the stated exact identities.

**Scientific boundary.** Equation (11) is an actual all-order neutral phase response of a selected source library and a specific sign mechanism at the Heisenberg threshold. It does NOT prove the full cot-level generator of the literal matrix vanishes, does not locate the mixed-sign lower-clock families, and does not implement a coefficientwise finite self-inversion of a marked pseudo-orbit library. The complementary true signed sectors and an actual native no-vacuum bound remain open.
