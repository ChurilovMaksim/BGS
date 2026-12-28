# Actual bare arithmetic cluster weak-law stability through the larger super-Planck window: summed Cayley cut inertia

**Registry:** BGS-TRACE-1994. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Native scope and result.** For N=41^n, M_N the native zero-character bare map, A_N the actual unchanged Hermitian kick generator, and U_N(t)=exp(iNtA_N)M_N, set u=N²|t|. Uniformly for any deterministic real parameter window
\[
                    0\le u\le b_N=o(\sqrt N/\log N),          \tag{1}
\]
the original common-uniform-origin unfolded (in turns, to circumference N) eigenvalue process of U_N(t) converges weakly to the arithmetic cluster process of the bare M_N,
\[
 \Xi=\sum_{j\in\mathbb Z}8(1+v_{41}(H+j))\,\delta_{(41/5)j-R},  \tag{2}
\]
with H the uniform 41-adic digits and R independent uniform on [0,41/5). This improves the earlier weak corridor u=o(N^{1/3}) to nearly the exponent 1/2, by a different counting argument, not a stronger eigenvalue RMS matching. In particular its one-spacing void is 36/41. The window includes every |t|≤N^{-2+η} for fixed η<1/2. Neither factorial moment convergence nor the canonical pair target V_N follows from this new weak window alone, and no implication at the fixed literal τ=10^-80 is asserted.

## 1. Exact gap-binned native Frobenius mass

Write T=5N/41 (odd), a=N/T=41/5. TRACE1458 gives the bare eigenangles θ_l=θ_*+2π l/T, l∈Z/T, with multiplicities r_l from the exact dilation comb. Let P_l denote their orthogonal spectral projections, and use the **unnormalized** Hilbert--Schmidt norm throughout the following counting estimate:
\[
 F_d=\sum_{l-l'=d\ (\bmod T)}\|P_l A_N P_{l'}\|_{HS}^2.     \tag{3}
\]
These are nonnegative. For Q=Ad M_N and C(h)=N^{-1}Tr(A_N^*Q^h A_N), the exact spectral Fourier identity is
\[
 C(h)=N^{-1}\sum_{d\in\mathbb Z/T}e^{2\pi i hd/T}F_d,
 \qquad F_d=\frac NT\sum_{h\in\mathbb Z/T}e^{-2\pi i hd/T}C(h).\tag{4}
\]
The actual A_N is a Hermitian finite Weyl sum with fixed bounded nonzero labels, bounded coefficients, and no scalar component. As in TRACE1973 §1, each original label is primitive modulo 41; by TRACE1458 and exact bare Egorov (odd trace source equations (10.1)–(10.2)), its modular orbit under S has exact length T. For each ordered pair of original labels the equation S^h v=w modulo N (or the inverse orientation) therefore has at most one residue solution h modulo T. Exact Weyl orthogonality proves that C(h) is supported on at most O(1) residues, independent of N, and uniformly bounded in absolute value. No phase sign needs to be removed inside the trace. Hence (4) gives the crucial native bound
\[
                        0\le F_d\le C                          \tag{5}
\]
uniformly for every gap d and large N. This is a gap-binned mass, not a per-entry estimate or assumed flatness of actual perturbed eigenvectors.

## 2. Finite Cayley inertia bound at every cut

Put δ=Nt (signed), X=tan(δ A_N/2) by Hermitian functional calculus. Throughout (1), |δ| is eventually sufficiently small; X is finite and Hermitian. Then
\[
 U_N(t)=(I+iX)(I-iX)^{-1}M_N.
\]
For any real θ with z=e^{iθ} not equal to minus a bare eigenvalue, put
\[
 D(θ)=\sum_l\tan((θ-θ_l)/2)P_l.
\]
The exact algebraic Cayley identity is
\[
 (I-iX)(zI-U_N(t))(zI+M_N)^{-1}=i(D(θ)-X).                    \tag{6}
\]
Both outside factors are invertible. Thus multiplicities of actual eigenvalues at θ are exactly nullities of D(θ)−X. On an interval without a bare antipodal pole, \(D'(\theta)=\frac12\sum_l\sec^2((\theta-\theta_l)/2)P_l\succeq I/2\). Consequently every ordered eigenvalue of the Hermitian matrix D(θ)−X increases strictly by at least half the increase in θ, by the minmax principle. Denoting strictly negative inertia by n_-, the number of actual eigenangles in a half-open such arc (θ_-,θ_+] equals
\[
 n_-(D(θ_-)-X)-n_-(D(θ_+)-X).                                  \tag{7}
\]
Indeed each ordered eigenvalue crossing through zero gives one eigenangle, counted with its nullity even at degeneracy; a zero at the left endpoint is excluded and one at the right included. No pole cancellation, continuous t-eigenvalue branch choice or generic endpoint assumption is needed. The same holds for X=0 and the bare count.

At any cut θ which is also not a bare eigenvalue, D=D(θ) is invertible. Let J=sgn D, B=|D|^{-1/2}X|D|^{-1/2}. Hermitian congruence gives n_-(D−X)=n_-(J−B), n_-(D)=n_-(J). Truncate the spectral expansion of B into B_< with eigenvalues of absolute value strictly below one (and zero on the complement) and B_≥, with rank equal to the number of eigenvalues of absolute value at least one. Since ||B_<||op<1, n_-(J−B_<)=n_-(J) by minmax or the nonsingular straight path. A Hermitian rank-r perturbation changes strictly negative inertia by at most r, including when a new zero eigenvalue occurs (intersect a negative subspace with the perturbation kernel, in both directions). We conclude
\[
 |n_-(D(θ)-X)-n_-(D(θ))|
     \le\#\{s_j(B)\ge1\}\le\|B\|_{HS}^2.                     \tag{8}
\]
This is a nonrandom spectral crossing count bound, not a resolvent operator-norm smallness assertion.

## 3. Sum cut errors over the actual arithmetic grid

Fix 0<ε<a/8, in unfolded turns, and define two equally spaced families of cuts θ_j^±=θ_j±2π ε/N, indexed by j∈Z/T. Because T is odd, every bare antipode is halfway between teeth; hence the neighborhood arc (θ_j^-,θ_j^+] is pole-free, including endpoints, and each cut is separated from actual **bare** zeros. Periodic lifts cover wrapping at the common phase with the same formulas. For either chosen sign define the positive weight on Z/T
\[
 g(k)=|\cot(\pi(k/T\pm ε/N))|.
\]
The sign can be fixed separately in the following estimates. Then |D(θ_j^±)|^{-1}=Σ_l g(j−l)P_l. The sine distance inequality on the circle, the fact that ε/a<1/8, and harmonic sums over centered k give
\[
 \sum_k g(k)\le C N(ε^{-1}+\log(2N)),\qquad
 \sum_k g(k)^2\le C N^2(1+ε^{-2}).                             \tag{9}
\]
Specifically k=0 costs O(N/ε), and every centered nonzero k costs at most C N/|k| since the shift in grid units is less than 1/8. This upper bound also covers the small values near the tangent poles. Constants are absolute in the fixed spacing a.

For any operator L, the block expansion yields the exact positive identity
\[
 \sum_j\||D(θ_j^\pm)|^{-1/2}L|D(θ_j^\pm)|^{-1/2}\|_{HS}^2
  =\sum_{l,l'}\|P_lLP_{l'}\|_{HS}^2\sum_jg(j-l)g(j-l').         \tag{10}
\]
For L=A_N apply (5), group l−l' by d, and sum over d: the resulting total is at most C(Σg)^2. For the Hermitian correction E=X−δ A_N/2, Taylor's scalar bound for tan on a fixed neighborhood of zero gives ||E||op≤C|δ|³, hence ||E||HS²≤CN|δ|^6. By Cauchy in the inner sum of (10), the correction contribution is at most ||E||HS² Σg². Using ||Y+Z||HS²≤2||Y||HS²+2||Z||HS² in (10), (8) and (9) give for each sign
\[
 \begin{split}
 \sum_j|n_-(D(θ_j^\pm)-X)-n_-(D(θ_j^\pm))|
 &\le C\bigl[u^2(ε^{-1}+\log(2N))^2
               +u^6 N^{-3}(1+ε^{-2})\bigr].                \tag{11}
 \end{split}
\]
Here δ=u/N in absolute value, so the first part uses δ²N²=u², the correction uses δ^6N³=u^6/N³. This is a deterministic sum of integer count defects, even when some actual eigenvalues lie precisely at the cuts. It needs no gap of U_N(t) and no averaging over t.

## 4. Weak point-process transfer, without pair moment inference

Let c_j be the number of actual eigenangles in the half-open tooth neighborhood (θ_j^-,θ_j^+]; bare count there is r_j, including multiplicity. These neighborhoods are mutually disjoint. Equation (7) for U_N and for M_N followed by (11) gives
\[
 \sum_j|c_j-r_j|\le C\bigl[u^2(ε^{-1}+\log(2N))^2
                          +u^6 N^{-3}(1+ε^{-2})\bigr].        \tag{12}
\]
Match min(c_j,r_j) labels within each neighborhood to its bare tooth, with unfolded displacement at most ε. Match the remaining labels arbitrarily (both spectra have exactly N labels). The fraction of unmatched-in-neighborhood labels is at most N^{-1}Σ_j|c_j−r_j|. For a fixed compact Lipschitz g on R, periodize it on the unfolded circle; the exact common-origin coupling using this matching and the same uniform origin bounds the mean absolute difference of integrals against the two spectra by
\[
 C_g\left[\epsilon+\frac{u^2}{N}(\epsilon^{-1}+\log(2N))^2
                   +\frac{u^6}{N^4}(1+\epsilon^{-2})\right].    \tag{13}
\]
For good labels use the L¹ translation estimate ≤C_g ε after averaging the uniform origin; for all other labels use the exact bound 2||g||L¹ regardless of the unmatched angle. Thus no first-moment or RMS distance of the arbitrary remaining displacements is required. At u=0 the laws are identical. Uniformly on (1), first fix any ε in (0,a/8); the last two terms vanish because b_N² log²N/N→0 and b_N^6/N^4→0. Then let ε↓0. Equivalently for u>0 with u²/N small one may take ε=(u²/N)^{1/3} (capped by a/16), yielding a bound C_g[(u²/N)^{1/3}+u² log²(2N)/N+u^6/N^4·(1+(u²/N)^{-2/3})]. This argument only needs eventual uniform smallness and gives the same conclusion for all fixed η<1/2.

For nonnegative compact Lipschitz g, (13) also bounds Laplace-test differences by the elementary 1-Lipschitz bound on e^{-x} for x≥0. Uniform approximation extends to compact nonnegative continuous tests since both exact common-origin intensity measures equal Lebesgue measure. The point-process weak convergence follows, using the explicit bare coupling (native bare all-fixed local factorial window, §2): the bare local counts eventually equal (2) almost surely on every compact set, and the difference of each coupled Lipschitz test tends to zero in probability by (13). A countable dense family of compact test functions, with bounded local masses in probability by the exact intensity, determines vague weak convergence. The limit has probability zero of a label exactly at either fixed endpoint of an interval, by the uniform independent R; thus interval voids converge as well. In particular L=1 gives 1−1/a=36/41. This proof supplies no arrival count-moment bound and cannot use weak convergence to infer the distinct-label pair or canonical moment in the enlarged window.

**Dependencies and verification boundary.** TRACE1458 (actual arithmetic eigenangles and primitive orbit order); TRACE1973 §1 (finite native kick support and exact arithmetic lag orthogonality); explicit bare cluster limit companion (native_bare_all_fixed_local_factorial_window, §2). No external theorem beyond elementary Hermitian minmax, congruence inertia, and ordinary point-process convergence; the needed counting and summation are shown. Analytic review verifies the full theorem; finite numerical and Lean controls cover exact Cayley algebra, signed inertia/endpoint convention, finite cyclic weighted identity and normalization only. No fixed nonzero τ result.
