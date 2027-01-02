# Canonical Heisenberg variance is unstable under O(1/N) isospace perturbations preserving exact logarithmic trace data

**Deterministic near-native comparison, not a perturbation of the fixed literal Hamiltonian.** Let U_N be any actual sequence of N-dimensional unitary matrices with angular empirical interval discrepancy Delta_N=O(1/log N), in particular the frozen native sequence along a tower of simple spectra. Fix a sufficiently small constant kappa>0 and L=floor(kappa log N). There exist deterministic simple unitary matrices U'_N such that:

* U'_N has exactly the same chosen orthonormal eigenbasis as U_N, and ||U'_N-U_N||op=O(1/N).
* Tr((U'_N)^m)=Tr(U_N^m) **exactly** for every integer |m|<=L; hence every short power-vector Gram built from these traces is exactly unchanged. Its angular discrepancy is still O(1/log N).
* For the original canonical weight w(t)=16(1-4|t-3/2|)_+², it can have

      liminf_N N^-2 Σ_m w(m/N)|Tr((U'_N)^m)|² >=16,

  which is strictly larger than the native target 8/3. More generally the lower bound may exceed any prescribed finite constant by choosing a fixed denser family of forced coherent high clocks, still with operator distance O_C(1/N).

Thus the exact short traces/Gram, all individual eigenvector observables, and approximate fixed-time dynamical statements with an O(1/N) error cannot alone pin the post-Heisenberg scalar plateau. This does not say anything against an argument using the exact literal kick, precise O(N^-2) fixed-time Egorov remainders, genuine long-time signed dynamics, or stronger microscopic rigidity. The comparison is constructed from the actual eigenvalues but intentionally changes the physical propagator. It is not the fixed-bare algebraic-family construction of the earlier comparison barriers; it has no claim of preserving the exact fixed-coupling arithmetic path.

## 1. Select a sparse reservoir with controlled empirical Gram

Write the eigenangles of U_N in nondecreasing principal order theta_j, choosing an orthonormal eigenbasis. Along simple spectra this order has no ties; in general one may first split any repeated angles by arbitrarily superpolynomially small amounts in the same chosen eigenbasis and take their trace discrepancy into the subsequent correction (or simply restrict to the necessary simple tower). For clarity the proof below directly assumes simple input.

Let b_N=ceil(N^(1/4)), and put every b_N-th index in a reservoir, of size M=ceil(N/b_N)+O(1)=N^(3/4)(1+o(1)); the remaining indices form the core. The reservoir empirical angular measure mu_res has interval discrepancy relative to uniform

    Delta_res <= Delta_N+C/M.

Indeed for any circular arc, its included indices form one or two consecutive intervals in the sorted list, and the number of sampled indices in such intervals differs from their lengths divided by b_N by at most a fixed constant. Normalizing the sampled and full counts gives the stated bound. Thus Delta_res=O(1/log N), while the reservoir fraction M/N tends to zero.

Let mathcal I={-L,...,-1,1,...,L}. For conjugate-symmetric coefficients c=(c_l), c_-l=conjugate(c_l), define the real trigonometric polynomial

    f_c(theta)=Σ_(l∈I) c_l exp(-i l theta)

and use the Euclidean coefficient norm. The reservoir moment Gram

    G_(m,l)=(1/M) Σ_(j∈reservoir) exp(i(m-l)theta_j)

is Hermitian and preserves that real subspace. By normalized Parseval of the uniform angular measure and discrepancy integration by parts,

    |c^*(G-I)c|
       = |∫ |f_c|² d(mu_res-u)|
       <= C Delta_res ∫ |(|f_c|²)'| du
       <= C' Delta_res L ||c||_2².

Here use Cauchy--Schwarz and the exact Fourier derivative bound ||f'_c||_2<=L||f_c||_2. The integration of a periodic C1 function against a signed empirical-minus-uniform measure is controlled by its angular discrepancy times the total variation (constant normalization absorbed). Choose kappa small using the uniform Delta_N log N bound so that ||G-I||op<=1/4 eventually. In particular G is uniformly invertible on the conjugate-symmetric real subspace. This linear algebra argument uses the L² derivative bound, not an entrywise Gershgorin sum that loses another logarithm.

## 2. Nearly coherent core rounding with very small short trace defect

Let R be the closest integer to 3N/2, in the canonical band. We will move all core eigenangles to tiny neighborhoods of the uniform R-grid. For each original core angle, take its two bracketing points in the lifted grid 2pi/R times the integers; choose one of the endpoints with probabilities such that the angular increment delta_j has mean zero. These independent choices are only a finite existence proof for a deterministic comparator. The selected spectrum at the end is deterministic. Every such increment satisfies |delta_j|<=2pi/R=O(1/N), including at the circular wrap when using the lifted endpoints.

Let D_m denote the trace difference from rounding the core, with the sign chosen so that the reservoir correction must add D_m to restore the original trace. For m>0,

    D_m/(i m)= -Σ_(j∈core) exp(i m theta_j) delta_j + O(m Σ_j delta_j²)

up to an irrelevant orientation of the sign, by the real exponential Taylor remainder bound |e^(ix)-1-ix|<=x²/2. Independence and zero mean give the first sum second moment O(1/N), while the second term is bounded deterministically by C m/N. Therefore

    E Σ_(m=1)^L |D_m/(i m)|² <= C (L/N+L³/N²)=O(L/N).

There exists a deterministic choice of all rounded core angles for which the displayed sum is O(L/N). Split possible equal rounded angles by distinct very small displacements of absolute size <=N^-2 (allow an open interval of such perturbations for the later generic simplicity argument). This changes the displayed vector by at most C sqrt(L) N^-1 in Euclidean norm, since the trace change divided by m is at most the sum of those angular deviations. Uniformly throughout this small open box, the required complex correction vector r_m=D_m/(i m), extended by r_-m=conjugate(r_m), has ||r||_2=O(sqrt(L/N)).

All core angles are thus in tiny neighborhoods of the R-grid and within C/N of their original positions. At clock R their total trace is (N-M)+O(N^-1), regardless of the choice of bracketing endpoint or tiny splits.

## 3. Exact nonlinear reservoir correction with shifts o(1/N)

For each reservoir angle theta_j choose the real corrective angular displacement

    eta_j(c)=f_c(theta_j)/M

on the above real coefficient space, and define the normalized moment map

    F_m(c)=(1/(i m)) Σ_(j∈reservoir)
               [exp(i m(theta_j+eta_j(c)))-exp(i m theta_j)],   m∈I.

It preserves conjugate symmetry and satisfies F(0)=0, D F(0)=G exactly. For a variation v, differentiate without approximation:

    D F(c)[v]_m = (1/M) Σ_j exp(i m theta_j) exp(i m eta_j(c)) f_v(theta_j).

By |e^(ix)-1|<=|x|, Cauchy--Schwarz on the reservoir empirical measure, and its Gram bound,

    |[D F(c)-G]v|_m
      <= C L ||eta(c)||inf ||v||_2
      <= C L^(3/2) ||c||_2 ||v||_2 / M.

Summing over the O(L) output coordinates gives

    ||D F(c)-G||op <= C L² ||c||_2 / M.                         (2)

On the coefficient ball of radius 2||G^-1|| ||r||_2=O(sqrt(L/N)), this tends to zero. Apply the contraction map

    c -> G^-1 [ r - (F(c)-G c) ]

on that closed real ball. Its value at zero has norm at most half the radius; (2) gives Lipschitz constant less than 1/2 for all large N. Thus it has a unique fixed point there and F(c)=r exactly. This is a finite-dimensional real deterministic implicit correction with a uniform quantitative radius. It changes each reservoir angle by at most

    ||eta(c)||inf <= sqrt(2L)||c||_2/M
                      = O(L/(M sqrt N))=o(1/N),

using M of order N^(3/4). All traces through L are restored exactly by construction, including negative clocks by conjugation.

The reservoir phase map theta -> theta+f_c(theta)/M is strictly increasing on the real circle lift for large N: its derivative error is at most C L^(3/2)||c||_2/M=o(1). Thus originally simple reservoir phases remain distinct. Core phases can be chosen distinct within their tiny split intervals, and can avoid all core-reservoir coincidences while maintaining the exact moment correction. To see the latter carefully, the fixed-point solution varies real-analytically with the core split phases in their open box since D F(c) stays uniformly invertible. Differentiating r with respect to a single core angle gives vector norm O(sqrt L). Hence the corresponding derivative of c is O(sqrt L), and the derivative of any adjusted reservoir angle with respect to this one core angle is O(L/M)=o(1). The difference between that core angle and a given adjusted reservoir angle consequently has derivative 1+o(1) bounded away from zero in that core coordinate. Each possible equality modulo 2pi describes a closed nowhere dense condition locally; there are finitely many pairs. Generic tiny core split values avoid all collisions. This choice does not change any of the uniform rounding, correction or coherence estimates.

Define U'_N on the original eigenbasis with these exact corrected phases. The maximum angular displacement is O(1/N), so the claimed operator norm bound is immediate, as is exact equality of the chosen eigenvector basis. The angular discrepancy of the comparison differs from the original bound by at most O(1/N): enlarge/shrink each circular arc by the maximum angular displacement at both endpoints, comparing their uniform masses. This does not require a spacing bound on the actual original eigenangles.

## 4. Canonical spike and arbitrary larger fixed comparison lower bound

At the integer clock R, all rounded core center phases are integer turns and their tiny splits yield total trace (N-M)+O(1). The reservoir trace has absolute value at most M, irrespective of the exact restored low moments. Hence

    |Tr((U'_N)^R)| >= N-2M-O(N^-1)= N(1-o(1)).

Since R/N->3/2, the single nonnegative term of the canonical variance at this clock yields liminf V'_N>=16. This is independent of the original value or sign of its canonical connected residual.

More generally for a fixed positive integer D take R to be the closest integer to N/D. The rounding displacements are O_D(1/N), and the same proof of exact short trace correction works with constants depending on D: the small-defect variance is O_D(1/N) and the reservoir correction is still o(1/N). At every positive multiple m=jR in the canonical band, all core center phases agree; the tiny splits have the same O_D(1) trace cost there. Consequently

    liminf V'_N >= Σ_(j positive) w(j/D).

This finite sum grows like (8/3)D as D is chosen large, by ordinary Riemann summation. Thus the canonical comparison lower bound may be made as large as any prescribed finite constant while keeping operator distance O_D(1/N), exact actual short traces, and exactly the same eigenbasis. The actual original trace p_m is not assumed to be small or large at any of these forced clocks. If desired D can grow sufficiently slowly and the same quantitative estimates give divergent comparison variance at distance N^-1+o(1); the fixed-D conclusion already suffices and no uniform growing-D asymptotic is needed here.

## 5. Precise dynamical-information boundary

Since the eigenbasis is literally unchanged, every diagonal or off-diagonal matrix element of any independently fixed physical observable in that basis is preserved (only the eigenvalues are changed). All trace-dependent data through the fixed small logarithmic prefix, including its power-vector Gram, coincide exactly. For any bounded test operator A with norm O(1), the fixed-time conjugation difference between U'_N and U_N is O(1/N) by the unitary product telescope; for times j<=C log N the added difference is O(log N/N). Thus any statement of approximate transport whose error admits these sizes, together with the unchanged short spectral data and eigenvector basis, is insufficient by itself to determine the canonical plateau.

This does not preserve exact Egorov identities or a sharper O(N^-2) leading error, exact actual long-time dynamics, the literal fixed Hamiltonian, or exact all-character W6 arithmetic. No claim is made that the comparison obeys those constraints. It is not a counterexample to the native BGS problem: it is a specific operator-scale instability of its scalar canonical statistic under data-preserving approximate perturbations. A successful native proof must exploit additional exact or sufficiently long-time phase information beyond this invariant collection.
