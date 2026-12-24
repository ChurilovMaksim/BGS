# Forced compensation of positive two-single prefix sectors and exact distinct-eigenlabel seam identity

**Stable claim:** BGS-TRACE-1225

Corollaries of audited actual primitive matched Toeplitz prefix Gram and exact two-single feedback. Literal U_N, N=41^n, τ=10^−80. These results make the compensation requirement in the unmatched matrix precise and remove same-eigenlabel terms from the amplified rank-one seam. No claim of cancellation in the full indefinite canonical triangular test.

## 1. Positive two-single early excess necessarily forces negative prefix compensation

Fix 0<a<b<B and ε>0. Let p≤BN and choose any set of periods d∈[aN,bN] with p−d≥εN and positive actual scalar α_d=|S_d|²−W_d>0, S_d=Σ_{γ:d}Tr Tγ, W_d=Σ_{γ:d}|Tr Tγ|². For every such d select the exact two-single balanced imbalance with positive γ and negative η distinct at period d, all common repetitions unrestricted. Denote its raw prefix Gram (on p indices) by M_p^{(2,d)}, and the actual remaining unmatched covariance by
               C_p=M_p−Σ_{d selected} M_p^{(2,d)}.
Then its total negative spectral mass satisfies
      Tr(C_p)_- ≥ c p + c_{a,ε,B} N Σ_{d selected} α_d − C_B,  (1)
uniformly p,N large with a nonempty eligible range. In particular selecting every eligible positive α_d gives the same lower bound with sum of positive parts, replaceable up to an O(1) remainder by NΣ_d (|Tr U^d|²/d²−1/d)_+. This is a precise actual forced compensation among unmatched Gram directions, not a lower bound on a signed spectral test.

Proof. In the exact two-single raw prefix theorem, the selected per-period Gram germ is
 x^d D_d(T)D_d(T') Z_match α_d + error,
 D_d(T)=Σ_{j<d}T^j, with exponential coefficient ℓ¹ error through p≤BN (as proved by exact J/G aggregation and prefix division; d≥aN). For k=p−d≥1, [x^k]Z_match=(1−T)(1−T')J_k^{match}; here J_k^{match} is the matched positive prefix Gram of the previous theorem. Since D_d(T)(1−T)=1−T^d, the selected p-matrix equals
 M_p^{(2,d)}=α_d E_d J_k^{match}E_d^*+Err_{p,d},
where E_d:C^k→C^p sends polynomial v(T) to (1−T^d)v(T); coefficient realization in zero-extended arrays, and ||Err||_1≤exp(−c_aN) because the absolute matrix-unit coefficient sum bounds trace norm. This formula has no contribution from the constant x^0 of Z_match because k≥εN>0.

The embedding difference E_d has norm≤2, and its smallest singular value is bounded below by c_{a,B}>0: split input into residue classes mod d. Along each nonempty class the output is ordinary first difference of a chain of length at most ceil(p/d)≤ceil(B/a), with zero endpoint on either side. For each chain v=(v_0,…,v_{ell−1}), telescope from zero left endpoint and Cauchy–Schwarz gives Σ |v_j|²≤ell² Σ_{j=0}^{ell}|v_j−v_{j−1}|² with v_{−1}=v_ell=0. This yields E_d^*E_d≥c²I_k. By the audited matched Toeplitz theorem, ||J_k^{match}||≤C_B and at least k−O_B(1) eigenvalues are ≥c/2. Consequently B_{p,d}:=E_d J_k E_d^* is PSD with norm≤4C_B and trace Tr B_{p,d}≥c_{a,B}(k−O_B(1)), since Tr(J_k E_d^*E_d)≥c² Tr J_k. In particular Tr B_{p,d}−||B_{p,d}||≥c_{a,ε,B}N for large N.

Let P be orthogonal projection onto A_p-perpendicular, codimension≤1 (if A_p=0 take P=I). Exact full unmatched prefix identity gives P M_p P=−P J_p^{match}P. Its matched trace satisfies Tr(P J_p)≥c p−C_B by the same Toeplitz spectrum and norm bound. Hence
 −Tr(P C_p)=Tr(P J_p)+Σ_d α_d Tr(P B_{p,d})+Σ_d Tr(P Err_{p,d})
 ≥c p−C_B+c_{a,ε,B}N Σ_d α_d−O(N e^−c_aN).
We used α_d>0 and Tr(P B)≥Tr B−||B||. For any Hermitian C_p and orthogonal P, Tr(C_p)_−≥−Tr(P C_p), proving (1). Number of selected periods ≤BN, so errors summable. The actual trace replacement uses S_d=p_d/d+O(e^−cN), W_d=1/d+O(N^-2), and |p_d|/d≤1/a, so α_d differs from |p_d|²/d²−1/d by O(N^-2); positive-part map is 1-Lipschitz and multiplying the O(N) period error sum by N costs O(1). At distinguished d_*=(N−1)/2, this forces additional negative mass at least c (u_N−1)_+ when p−d_*≥εN, u_N=|p_d*|²/d_*, if it is positive. The triangular full kernel is indefinite, so no sign of its pairing follows from this negative-mass constraint.

## 2. The rank-one large seam is exclusively a distinct-eigenlabel interaction

Use actual simple spectrum λ_i=e^{iθ_i} (FM-008, applicable since 7 does not divide 41^n; also cited in exact_algebraic_native_pell_root_lift_rigidity.md). Set a_i=λ_i^−1 and
   b_i=−λ_i/D'(a_i),  1/D(z)=Σ_{i=1}^N b_i/(1−λ_i z).
This is the ordinary finite partial fraction identity: D has simple roots and reciprocal is proper. For p≥N and every 0≤r≤N, actual prefix A_{p,r}=Σ_{j≤r} c_j a_{p−j}^{(recip)} (superscript distinguishes reciprocal coefficients from roots) obeys
  A_{p,r}=Σ_i b_i λ_i^p D_{≤r}(a_i),  D_{≤r}(z)=Σ_{j≤r}c_j z^j.
For p in the canonical support w_p≠0, p>5N/4>N, so this applies to every valid seam index.

By unitarity D(z)=c_N z^N overline D(1/z) as formal polynomials (bar coefficients only), |c_N|=1. Differentiation at simple unit root a_i gives
   D'(a_i)=−c_N a_i^{N−2} overline{D'(a_i)},
hence exactly
                 overline{b_i}=−c_N a_i^N b_i.            (2)
At each root a_j, the complementary prefix relation is
 D_{≤N−r}(a_j)=−Σ_{k>N−r} c_k a_j^k
              =−c_N a_j^N Σ_{k<r} overline{c_k} a_j^−k.
Taking conjugate gives −bar c_N a_j^−N D_{≤r−1}(a_j), and similarly conjugate D_{≤N−r−1}(a_j)=−bar c_N a_j^−N D_{≤r}(a_j). This is purely exact self-inverse algebra.

In the large seam S_p of the prefix Gram note, for w_p≠0 both anti-diagonals r+s=N and r+s=N−2 lie in prefix dimension p. The matched Toeplitz component has exactly zero pairing: move (r,s) on N−2 to (r+1,s+1) on N, preserving offset r−s and derivative multiplier (N−r−1)(N−s−1)=(r+1)(s+1); missing N-diagonal endpoints r=0,N have zero multiplier. For actual rank-one A_p A_p*, the unweighted seam is therefore
   Seam_A(p)=Σ_{r=1}^{N−1} r(N−r)
        [A_{p,r} overline A_{p,N−r}−A_{p,r−1}overline A_{p,N−r−1}].
Insert the partial fractions and complementary relation above; by (2) the extra −bar c_N a_j^−N cancels bar b_j into b_j. Define the antisymmetric polynomial
 S_N(a,b)=Σ_{0≤k<r≤N−1} r(N−r)c_r c_k (a^r b^k−a^k b^r).
Then exact
 Seam_A(p)=Σ_{i,j} b_i b_j (λ_i/λ_j)^p S_N(a_i,a_j)
          =2i Σ_{i<j} b_i b_j sin(p(θ_i−θ_j)) S_N(a_i,a_j). (3)
Here the i in 2i is the imaginary unit, not an index. The formula is real overall by the original Hermitian seam test. In particular **all same-eigenlabel contributions vanish identically before summation**. For distinct eigenvalues S_N(a,b) is divisible as a polynomial by a−b, since each term is a^k b^k(a^{r−k}−b^{r−k}); the sine kernel is another vanishing factor at exact coincidence. The actual normalized canonical rank-one large seam is exactly
   (2i/N²) Σ_{i<j} b_i b_j S_N(a_i,a_j) Σ_m w(m/N) sin(m(θ_i−θ_j)).
This is a distinct spectral pair interaction, not a diagonal positive quantity. The Toeplitz matched background cancels its same-offset seam exactly, but the actual matched prefix error relative Toeplitz cannot be dropped (trace-norm O(1) times seam op norm O(N²) per p can matter). Also the barycentric weights b_i involve inverse derivatives and can amplify small gaps, so the polynomial and sine vanishing alone do NOT bound this expression or the actual full unmatched form factor. The identity establishes the exact self-inverse target for possible further cancellation analysis.

Independent audit requested.
