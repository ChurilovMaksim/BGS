# Logarithmic hard-core deletion of the inverse determinant while preserving native self-inverse numerator

**Stable claim:** BGS-TRACE-1236

**Independently audited scoped theorem.** Literal fixed-map unitary U_N, N=41^n and the exact W6 primitive determinant germ. Fix B>0 and any prescribed decay exponent kappa>0. One may remove all repeated **denominator** primitive markers on every period d>=D_N=ceil(C_{kappa,B} log N) through BN, with errors O(N^-kappa) uniformly at every represented output clock m<=BN, for the full mixed derivative and separately the identical-primitive matched derivative. Keep the complete physical numerator determinant and its exact finite-degree self-inverse closure unchanged. Thus the entire actual unmatched represented derivative is also stable, including every coupling of the deleted denominator repetitions to retained numerator and shorter-period markers. This improves the previous full numerator+denominator hard-core threshold of order N/log N to logarithmic scale for the inverse factors on both positive and negative sides. It does not delete numerator repeats and does not control the remaining actual unmatched phases.

## 1. Signed analytic denominator correction

Use Q(A,C)=D_U(C)/D_U(A), with exact W6 factors. For each selected geometric primitive gamma of period d, set beta_gamma=Tr T_gamma and replace only

    det(I-A^d T_gamma)^-1  by  1+A^d beta_gamma.          (1)

The product of full numerator factors det(I-C^d T_gamma) remains exact D_U(C). Every primitive outside D_N<=d<=BN retains its original factors. The new positive ratio is exactly, as analytic germs and thus formal series,

    Q_den(A,C)=Q(A,C) exp H_N(A),

    H_N(A)=sum_{gamma selected} [
        log(1+A^d beta_gamma)+log det(I-A^d T_gamma)] .    (2)

All selected d tend to infinity; the individual normalized logarithms are analytic on a fixed disk radius R>1 sufficiently close 1, from the W6 contraction ||T_gamma||<=.415^d and trace norm <=C rho_gamma with rho_gamma=Lambda_gamma^-1/2 exp(Cd/N²). The first-degree terms in (2) cancel. Their signed quadratic sum at each d is a combination of sum_gamma beta_gamma² and sum_gamma Tr T_gamma², with sign both negative here (one from each log), regardless of source C which is absent. The audited W17/Möbius bound in macro hard-core theorem valid for m_0=2d<=2BN and every divisor e|d gives each quadratic sum O(poly(N,d) exp(-c d)); the ground/transverse splitting controls their difference absolutely by C exp(-c' d) as previously. For d>=C_{kappa,B} log N with C_{kappa,B} sufficiently large, absorb the polynomial into a smaller exponential rate or keep it explicitly. Terms of degree k>=3 are absolutely summable over primitives and over k on radius R, as in that theorem: per primitive O(R^{3d} rho_gamma³), sum over fixed d costs O(exp(-c_2 d)) by inverse-stability sum and Lambda>=5^d. Thus on that fixed radius

    sup |H_N| <= C_B N^{C_B} exp(-c_B D_N).

By choosing a sufficiently large logarithmic cutoff constant, Cauchy on a smaller fixed radius still >1 gives

    ||exp H_N-1||_{ell^1} <= N^{-L}                     (3)

for any prescribed L. All powers of A nonnegative, constant of H zero. If D_N>BN the replacement is empty.

## 2. Exact triangular reflection for the modified denominator

Let a_j^den be the coefficients of D_U(A)^-1 exp H_N(A). The *unchanged physical numerator* has coefficients c_r, supported 0<=r<=N, with c_{N-r}=c_N conjugate(c_r), |c_N|=1. The coefficient pair of numerator degrees r,s on the positive and negative sides has c_r conjugate(c_s), unchanged by complement-and-swap (r,s)->(N-s,N-r). The denominator factors a_i^den conjugate(a_j^den) are unaffected by this transformation; the center condition i+r=j+s remains true because r-s is unchanged. Consequently the audited direct/reflected triangular identity holds exactly also for Q_den and its conjugate: use r+s<=N directly and reflect the same coefficient pair when r+s<N. No identity of the numerator with the newly modified denominator, no new unitary spectrum, and no self-inversive property of Q_den as a whole are needed. The identity uses only the unchanged finite numerator coefficient symmetry.

Set C=AT. At T=1 the Euler numerator derivative is exactly

    (T ∂_T Q_den(A,AT))|_{T=1}
       = exp H_N(A) A D'_U(A)/D_U(A)
       = - exp H_N(A) sum_{j>=1} p_j A^j,

where p_j=Tr U_N^j and |p_j|<=N by literal unitarity. Even though Q_den(A,A)=exp H_N(A) is not 1, the mixed derivative in the two independent numerator sources is exactly the product of the single numerator derivatives; it has no extra denominator-derivative terms because H_N(A) and its conjugate depend only on the independent denominator variables A and B. For coefficients at fixed formal center-balanced clock m this yields the p_m^den times conjugate(p_m^den) factor. Thus the complete centered and triangularly represented mixed derivative at m equals exactly |p_m^den|², where

    p_m^den=[A^m](exp H_N(A) sum_{j>=1} p_j A^j).

By (3), |p_m^den-p_m|<=N^{1-L} uniformly in m. Therefore the full derivative difference is O(N^{2-L}), simultaneously at every retained clock, without any bound on the individual secular coefficient magnitudes or inverse radius near unit circle. This is the key simplification over modifying both numerator and denominator: exact finite *numerator* reflection not destroyed. The modified first derivative is a convolution, not claimed to be a physical unitary trace sequence.

## 3. Matched sector unaffected at the same logarithmic cutoff

For a selected primitive put T_source=C/A, xi=A^d. Its modified ratio factor is

    det(I-T_source^d xi T_gamma)(1+xi beta_gamma).

Let P^den_{gamma,k}(T_source^d) be its xi^k coefficient, and P_{gamma,k} the original Fredholm ratio coefficients. At k=0,1 both agree exactly (1 and (1-T_source^d) beta_gamma). For k>=2 the same marker Cauchy estimate on small fixed tridisk |x|,|T_source|,|T'_source|<=R_*>1 yields O(C(c^-1 rho_gamma R_*^d)^k), for both types. For the modified factor this follows either directly from |Tr ∧^k T_gamma|<=||T_gamma||_1^k/k! or normalized Fredholm product bound on marker radius c/rho_gamma times R_*^-d; the extra first-degree factor is uniformly bounded there. The identical-primitive matched factors G_gamma and G_gamma^den therefore agree at k<=1 and differ by O(C R_*^{6d} rho_gamma^4) in the matched generating function on that tridisk (enlarge constants or shrink R_*). They are close to 1 for d>=D_N, so their logarithm difference is bounded by the same quantity. Sum over all selected primitives by inverse-stability sum and leftover factor Lambda^-1<=5^-d, giving O(exp(-c D_N)) on the fixed tridisk. Consequently the modified matched product is the original multiplied by exp of this analytic sum, with coefficient norm of correction minus one O(exp(-c D_N)) after shrinking radius by a fixed amount. No specialized margin of G_gamma^den at source 1 is claimed (modified denominator and original numerator no longer cancel locally).

The original matched product has total coefficient absolute norm O_B(N²) through x-degree BN: exact universal R whose truncated coefficient norm is O_B(N²), fixed-radius analytic light factor bounded in coefficient norm, and truncated exp(H_heavy) bounded (heavy norm O_B(1/N)). All powers nonnegative in x, support r,s<=p persists also for the modified factors. Therefore through x-degree BN the total coefficient norm of the matched product perturbation is O_B(N² exp(-c D_N)). Passing through the same represented triangular projection and mixed derivative costs at most 2N² in absolute sum (retained derivative weights <=N² on each direct/reflected image, output clock never below input). Hence uniformly m<=BN the matched derivative difference is O_B(N^4 exp(-c D_N)). Taking the logarithmic cutoff constant larger if required makes this O(N^-kappa) for any desired fixed A. The full estimate of §2 has the same desired rate by choosing L>kappa+2. Subtracting the two results proves actual unmatched represented derivative stability; all modifications at shorter d absent and larger d>BN irrelevant to those outputs.

**Scope note:** This deletes repetitions in the denominator factor det(I-A^d T)^-1 by replacing it by degree one, and likewise on the conjugate negative side; it does not imply that the *total* local marker degree (including numerator) is at most one. The previous N/log N theorem deleted both simultaneously; this result deliberately retains the exact native numerator closure to reach logarithmic scale. Matching refers to total local marker degree in the numerator+denominator ratio, and its perturbation bound covers interactions whose matches change under the deletion. There is no claim of smallness for the remaining unmatched canonical contribution or full BGS.
