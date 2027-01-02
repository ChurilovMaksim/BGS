# Native true Planck coherent screened field from the leading complex Gaussian alone

**Candidate native theorem (peer needed).** Keep c089dbcc Planck complex kernel K_(N,y)(y−x) with true covariance A_y=I/2+i sym(P_s(y)J), and the actual finite-grid coherent probe ψ_x of TRACE556. The complete bounded-height normalized scalar Fourier field of ⟨ψ_x,U^m ψ_x⟩ is approximated in common-origin L¹, uniformly in coherent center, by the ordinary-root sums

    A_m(x)=Σ_(Fix F^m) beta_m(y) K_(N,y)(y−x),

without the three higher-order finite history corrections of c089dbcc. Retain the exact m<C0 logN modes and fixed smooth upper clock cutoff as before; in height differences the retained prefix is negligible and the actual high tail is uniformly controlled. This is a screened field result, NOT the per-clock O(N^-1) result of c089dbcc (which needs correction terms). Main new input is an operator-valued trace-ideal estimate at the Planck scale and the common terminal halo of af2ee02a. No positivity is attributed to the complex Gaussian and no signed correlation or universality value is concluded.

## 1. Planck-scaled ordinary Weyl trace-ideal lemma

Let b(A,B) be a Schwartz function valued in trace-class rectangular maps between fixed transverse–vertical Hilbert spaces, with finitely many Schwartz seminorms measured in nuclear norm. Define

    T_N=N^-1 Σ_(a,b_int∈Z) W_(a,b_int) ⊗ b(a/√N,b_int/√N).

Then ||T_N||_1≤C times finitely many such seminorms, uniformly N. The formula includes all ordinary integer aliases. To prove it, use exact position kernel W_(a,b_int) with phase exp(2πi b_int(j+a/2)/N) and input j+a mod N. For centered positions j,l put u=j/√N, v=l/√N, L=√N. The a-sum is over a=l−j+rN, so A=v−u+rL. Poisson summation on the b_int lattice gives the exact block kernel

    (T_N)_(j,l)=N^-1/2 Σ_(p,q∈Z) K(u+pL,v+qL),
    K(u',v')=∫_R b(v'−u',B) exp(2π i B (u'+v')/2) dB.

Indeed the reciprocal Fourier lift s gives u'=u−sL, v'=v+(r−s)L, and the midpoint becomes (u'+v')/2. This calculation uses the ordinary integer midpoint, so no additional modular half-phase is silently dropped. The integral and Poisson summation hold in trace norm by the Schwartz bounds. The kernel K has finite controlled nuclear Schwartz seminorms by differentiation and integration by parts in B.

For clarity, prove the trace norm bound for this periodized discretization directly. Split the real u',v' axes into integer unit intervals. On each square with indices p0,q0, extend K from the square by a smooth cutoff supported in a fixed larger square and expand it in a fixed-period Fourier series. The nuclear coefficient norms are bounded by C_M(1+|p0|+|q0|)^−M(1+|n|+|n'|)^−M using fixed finite Schwartz seminorms (take M≥4), uniformly in the square. For each such coefficient, its separated spatial factor is a rank-one matrix between the sets of lattice samples in the two intervals, then folded modulo N. Each interval contains O(√N) lifted samples, and for large N cannot contain two lifts of the same residue. Its Fourier vector has Euclidean norm O(N^1/4) after folding. The nuclear norm of the tensor rank-one coefficient, including N^-1/2, is therefore bounded by a fixed constant times that coefficient's nuclear norm. Sum the absolutely summable four indices p0,q0,n,n'. Finitely many small N can be incorporated separately, or only N large is needed. This proves the claimed trace-ideal bound without a heat inverse at the critical Gaussian width.

For the actual root multiplier use b(K)=e^{-π|K|²/2+iπ K·S_bare J K} K^ν T_K Jδ0, where S_bare is either uniformly bounded bare monodromy inverse or the fixed infinite bare −P_s^0, T_K=exp(S_K) exact real transverse displacement and Jδ0 the fixed-radius inclusion in E_N=(I⊗Jδ0)X_N. Reserve positive radius gaps as in TRACE765/1493; fixed finite derivatives of T_K Jδ0 in K have nuclear norm ≤C_M (1+|K|)^M exp(C_M|K|), because differentiation of the exact Weyl displacement inserts fixed polynomials in the generators across the positive gaps, and two Hilbert–Schmidt inclusions factor the trace-class map. For d=|ν| the finite seminorms used above are bounded by

    C_M C_*^d (d+1)^{d/2+C_M}.                               (1)

Indeed differentiate the monomial only a fixed number of times (polynomial degree factors), absorb exp(C_M|K|) into e^{π|K|²/8} at constant independent of d, and optimize the remaining |K|^{d+O(M)} Gaussian supremum. The fixed phase's real chirp derivatives are polynomial of bounded fixed order; only constants independent of d depend on packet radii. One can safely take C_*≤10² by retaining at least e^{-π|K|²/8} for optimization and using |K|_1≤√2|K|_2; any fixed derivative combinatorial factors grow polynomially in d. Thus the trace norm of this full Planck Gaussian multiplier composed with E_N is bounded by the same (1), multiplying X_N. A grid coherent center x is handled by exact guiding conjugation by W_x (the external symbol phase exp(-2πik·x)); nuclear norm is unchanged. No claim is made for trace norm of a single bare Fourier word without the Gaussian summation.

## 2. Localize the fixed Taylor coefficients at the seam

Use af2ee02a §1 (independently reviewed) in its fixed complex v-neighborhood version: the exponential singleton/periodization and exterior-halo replacement estimates hold with relative errors O(e^-cL |v|) for w and rates, O(e^-cL |v|²) for ribbon; this follows from the same weighted ℓ¹ contraction and quadratic local difference estimate, and for each fixed Taylor order one may use Cauchy on a smaller fixed v-disk. For c089dbcc the connector ribbon is actually cubic (full DF self-wedge cancels); the halo approximation is still exponentially small in that disk, so any finite coefficient obtained by differentiating cubic ribbon or w at zero has exponentially small A′ error. No h-dependent W6 analyticity is required. In particular S_m and each polynomial coefficient B_j(K;X) (degree ≤3j) of c089dbcc can be replaced by common-halo coefficients S^L, B_j^L with A′ coefficient error O(e^-cL), independent of m>8L. Here L=C1 logN. Any exponentially small finite amplitude denominator factor in these coefficients may be dropped as in af2ee02a; its fixed Taylor derivatives are still exponentially small by Cauchy. The halo S^L remains within 10^-15 of fixed bare −P_s^0 for large L (linear derivative at v=0 via the infinite Green comparison; same 10^-20 coefficient-sum horizontal bound). Increase the tiny allowance to 10^-14 if necessary. All comparisons are before evaluation on actual orbit and use only Banach contraction locality.

For each j=1,2,3 the signed corrected contribution of c089dbcc prior to replacing S_m by true −P_s is the Fourier sum with Gaussian coefficient N^-1 exp(-π|K|²/2) and external phase e(k·(X_0−x)), multiplied by ε^j exp(iπ K·S_m(X) J K) B_j(K;X), ε=N^-1/2. Replace S_m and B_j by their halo versions. The whole signed error per clock is polynomial times e^-cL, by the peeled external bound CN exp(C|K|), the A′ phase norm exp(10^-13|K|²), and Gaussian moments (difference of exponentials costs e^-cL |K|²). Choosing C1 large handles summation over O(N) clocks. Exact S_m-to-true −P_s replacement in c089dbcc is exponentially small in m after signed whole sum because it can be paid absolutely with tangent exponent H−small exceeding half-density exponent H/2+small. Therefore the original three correction sums are equivalent, at the needed field precision, to their common-halo versions.

## 3. Sum the nonlinear leading chirp as an absolutely convergent trace-class history expansion

Write S^L=S_bare+Δ(X), ||Δ||_rho≤10^-14. Expand

    exp(iπ K·Δ(X) J K)=Σ_(n≥0) (iπ)^n/n! [K·Δ(X) J K]^n.

The sum of A′ norms of the polynomial coefficients at order n is ≤(C 10^-14)^n/n! with C numerical (at most four matrix component factors and π). Multiply by the fixed B_j^L polynomial of degree ≤3j with bounded coefficient norm. For each monomial K^ν, degree d≤2n+3j, and history label string from these coefficient series, the Gaussian marked factor M_G E_N has trace norm bounded by (1), with the fixed bare chirp. The remaining history factors compose into the same short physical block as af2ee02a; TRACE1521 operator bound pays exp(rho Σ |history labels|), so summing each coefficient's history cost is exactly its A′ norm. Stirling (or n!≥(n/e)^n) shows

    Σ_n (C 10^-14)^n/n! × C_*^{2n+3j}(2n+3j+1)^{(2n+3j)/2+C_M}<∞.

Indeed after dividing by n!, the growth per n from the Gaussian moments is at most 2e C_*² × C times 10^-14<1, with only polynomial-in-n factors from the fixed j and derivatives. Fixed large packet-gap constants are independent of n, not repeated at each history monomial; the independent-date coefficient norms already pay the full chronological trace. This ensures absolutely summable nuclear blocks, not just pointwise A′ convergence. The resulting block B_(j,N,x) has ||B_j||_1≤C ε^j, independently of total m, and occupies h=2L+1 dates after cyclic rotation. Then the exact same actual outer band compression as af2ee02a gives

    Tr(B_j E_N^{m-h}) = Tr(D_{j,N,x} U^m)+ O(ε^j[N^-1+2^{-(m-h)}]),
    ||D_{j,N,x}||_1≤C ε^j,

where D_j is independent of m (multiply the compressed block by U^{-h}). Graph-to-beta conversion of Fourier histories is exponentially small as in TRACE1521; absolute convergence is valid since Gaussian moments and the nonlinear chirp coefficient series are summable for unit-modulus real history modes as well. This is the actual fixed signed spectral measure mechanism of af2ee02a, now at critical physical Gaussian width via the trace-ideal lemma rather than anti-Wick deconvolution.

## 4. Remove the corrections at the field level

The correction Tr(D_j U^m) is the Fourier sequence of μ_j(I)=Tr(D_j E_U(I)), total variation ≤C ε^j. Poisson/conjugate-Poisson radial kernels with fixed positive microscopic damping, smooth proportional clock cutoff and a fixed number of height derivatives have L¹ norm O(logN) at worst. Deleting the exact short prefix costs O(logN) bounded coefficients. Thus each correction has screened origin L¹ norm O(ε^j logN)→0. The band error above summed across O(N) clocks is O(ε^j). The O(N^-1) per-clock signed residual of c089dbcc with all three corrections has squared angular L² O(N^-1), hence vanishing L¹ as well. Combining proves that the true coherent scalar field is represented by the leading actual complex Gaussian alone in screened origin L¹, uniformly grid center. High tail of original spectral measure is controlled by its positivity and mass one as before. No arbitrary growing-rank determinant claim: this theorem is solely scalar coherent probes and bounded tests of finitely many such fixed-height fields (and their height differences/derivatives).

The result retains the local signed chirp determined by the true tangent projection; it eliminates only the finite higher-order history corrections at the field level. In particular it does not license replacing K by |K| or a positive isotropic Gaussian. The signed law of the leading complex Gaussian field, its mixed covariance, and J₂/Sine2 remain open.
