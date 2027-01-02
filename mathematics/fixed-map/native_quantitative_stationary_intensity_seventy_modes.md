# Quantitative native stationary intensity overlap: seventy nonconstant modes at scale 1/N from diagonal semiclassical chirps

**Actual fixed-map theorem, limited mode count.** Keep the literal native odd tower N=41^n, τ=10^−80, zero boundary character, exact original position basis and the genuine eigenangles z_j of U_N. Let P_{xj}=|u_j(x)|², J=11ᵀ/N, and B_c=PPᵀ−J. There are, for all sufficiently large N on the tower, at least **70** eigenvalues of B_c which are ≥1/(16N). In particular Tr B_c≥70/(16N) and ||B_c||≥1/(16N). This is a true quantitative nonconstant stationary-overlap estimate, not the previously proved algebraic invertibility of P. The asymptotic onset may be astronomically large; no effective onset or a positive fraction of N eigenvalues is asserted. It does not settle the stronger global logarithmic contact obstruction requiring an extensive number of 1/N modes or the canonical high-band signed compensation.

The mechanism is that the **actual diagonal time-column vectors** for 70 distinct fixed positive powers become mutually orthogonal semiclassical oscillations of nonzero norm. The tiny fixed perturbation is used to separate even the folded diagonal branches that alias exactly in the bare arithmetic map; then take N→∞ at this unchanged τ. No approximation by the bare quantum matrix at these N is made.

## 1. Exact phases, controlled first-order branch separation

Use the original plane kernel and finite comb periodization of fixed_power_plane_comb_flatness.md §§1–3, and the exact Hamilton–Jacobi/amplitude source exact_amplitude.md §§1–2,8. Write h=(2πN)^−1, t=τ/(2π), L=S^−1. For m≥1 fixed put

    L^m=[[a_m,−b_m],[−c_m,a_m]], λ=3+2√2,
    a_m=(λ^m+λ^−m)/2, b_m=√2(λ^m−λ^−m)/2,
    F_{0,m}(Q,q)=−[a_m Q²−2Qq+a_m q²]/(2b_m).

The real one-step phase is F_t=F_0+G_t with the exact source's phase-strip bound ||G_t||_{.003}≤10|t|, ||D G_t||≤10⁴|t|, and entrywise second derivative ≤2·10⁷|t| on the smaller strip. The latter follows directly from its stated Cauchy bound. The Hamilton--Jacobi equation ∂_t F_t=a(Q,∂_Q F_t) and ||a_p||≤300 give, uniformly in real Q,q,

    |G_t(Q,q)−t a(Q,∂_Q F_0(Q,q))|≤1.5·10⁶ t².

Let F_{t,m} be the critical open action after summing the m one-step phases over the internal positions. Its stationary internal Hessian is the uniformly negative Dirichlet tridiagonal matrix of the bare action (eigenvalues in [−2,−1]) plus a tridiagonal perturbation of op norm≤10⁸|t|. The exact unique stationary point on the real chain is given by the open-chain proof. For fixed endpoints its difference δ from the bare stationary point has Euclidean norm≤2·10⁴ sqrt(m)|t|: solve the bare linear Hessian equation against the gradient of the perturbation, each internal component of that gradient bounded by 2·10⁴|t|. Thus, by the bare quadratic expansion, the perturbation gradient bound, and the one-step first-order estimate,

    |F_{t,m}(Q,q)−F_{0,m}(Q,q)−t Σ_{j=1}^m a(q_j,p_j)|
       ≤10⁹ m t²,                                                   (1)

where (q_j,p_j)=L^j(q,p_0) is the corresponding bare open orbit ending at Q. Indeed the bare quadratic difference costs ≤||δ||²; the change of summed G between the two internal points costs ≤2·10⁴ sqrt(m)|t|·||δ||; the remaining one-step Taylor errors sum to at most 1.5·10⁶m t². All inequalities in (1) hold uniformly over real endpoints, including the possibly enormous branch translations at m=70.

For the reduced endpoint Hessian, use the Schur complement of the internal Hessian in the full action Hessian. The bare full Hessian has norm≤2, the perturbed full Hessian norm≤3, and the internal inverse norms≤1 and≤2, respectively. Their difference in op norm is at most 2·10⁸|t| by the bounded tridiagonal rows. Resolvent identity and one product telescope in the Schur complement give the safe uniform bound

    ||D²_{Q,q} F_{t,m} − D²_{Q,q}F_{0,m}|| ≤10¹¹|t|.                 (2)

The perturbation Hessian can be evaluated at the perturbed root; its bound is uniform and the bare Hessian is constant. For m=1 there is no internal Schur complement. Consequently along a diagonal branch (Q,q)=(x,x+ℓ), the second derivative of the phase difference from bare is bounded by 10¹²|t|.

For m fixed, define the diagonal branch perturbation

    H_{m,ℓ}(x)=F_{t,m}(x,x+ℓ)−F_{0,m}(x,x+ℓ), 0≤ℓ<b_m.

It is periodic of period b_m. To verify this without an approximation, a one-step lattice shift of endpoints (Q,q)→(Q+3u−4v,q+u), u,v integers, shifts the bare ∂_QF_0 by the integer −2u+3v. The periodic Hamiltonian and uniqueness of the Hamilton--Jacobi solution therefore make G_t unchanged. In a multi-step lattice orbit all internal positions are shifted by the corresponding lattice translations; the bare internal stationary equations are unchanged under the homogeneous stationary increment, while the perturbations are invariant on each edge. Hence the actual internal critical point shifts exactly by this increment, and the reduced G_m is invariant under the induced endpoint shift. Choose the integer initial lattice displacement (u,v)=(b_m,a_m−1), for which the final position displacement is also b_m. This gives the claimed exact periodicity on x.

On the diagonal image q_0=x+ℓ, q_m=x the intermediate bare positions and momenta at j=1,…,m are explicitly

    q_j=((b_{m−j}+b_j)x+b_{m−j}ℓ)/b_m,
    p_j=((a_{m−j}−a_j)x+a_{m−j}ℓ)/b_m.                            (3)

Here a₀=1,b₀=0; these follow from L's hyperbolic addition identities (including a_jb_m−b_ja_m=b_{m−j}). At j=m, q_m=x and p_m=−(a_m−1)x/b_m+ℓ/b_m. The original correct plane symbol is

    a(q,p)=cos(14πq)+r(q)/10+r(q)sin(2πq)/100−1/10
                 +r(q+1/2)cos(2πp−α₀)/100,
    r(q)=(1−cos(14πq))(1+cos(2πq)), e^{iα₀}=(−3+4i)/5.

Its pure position frequencies satisfy |k|≤9, and momentum terms have |k|≤8, l=±1. The coefficient at (k,l)=(8,−1) has modulus 1/800, since the e^{2πi8q} coefficient of r(q+1/2) is −1/4.

Let ν_m=8+(a_m−1)/b_m, whose product with b_m is integer. In the first-order action sum of (1) on diagonal branch ℓ, the Fourier coefficient at frequency ν_m on the interval of length b_m is **exactly**

    a_{8,−1} exp(−2πiℓ/b_m).                                      (4)

Indeed the final j=m term gives it by (3). Its frequency is strictly between 8 and 9, so no pure position term gives it, and among final momentum terms it is the strictly largest positive frequency. At every earlier 1≤j<m, convexity of the bare b_j sequence gives (b_{m−j}+b_j)/b_m≤1/2 (for m≥2, b_{m−1}/b_m<1/λ and b₁/b_m≤1/6), and |a_{m−j}−a_j|/b_m≤a_m/b_m≤3/4. Thus all earlier frequencies in (3) have absolute value ≤9/2+3/4<ν_m. Every such frequency is an integral multiple of 1/b_m, making the coefficient isolation exact. This calculation includes the shifted momentum coefficient and uses the original nonlinear term; a bare or incorrectly midpoint-signed symbol would not establish (4).

For distinct ℓ,ℓ′ the leading coefficient difference in H_{m,ℓ}−H_{m,ℓ′} is at least |t|/(200b_m), by |e(ℓ/b)-e(ℓ′/b)|≥4/b for b≥2. The remainder coefficient difference of (1) is at most 2·10⁹m t². For every 1≤m≤70 this is strictly smaller than the leading difference, because b_m≤6^m, |t|<10^-80, and 4·10¹¹·70·6^70·10^-80<1. Hence the periodic phase differences H_{m,ℓ}−H_{m,ℓ′} are not constant at the **fixed actual coupling**. Since the bare within-m diagonal branch action difference is affine, the derivative of the full difference cannot be constant. This separates even aliases with integer bare first derivative on the N-grid. No lower bound after taking t→0 in place of fixed t is used.

For different positive clocks m≠n≤70, the bare diagonal action Hessians are −2(a_m−1)/b_m=−√2(1−λ^−m)/(1+λ^−m). They are strictly separated by at least 6^−70 between these finite clocks: use the exact difference for consecutive m,n and λ>5, λ<6. By (2) twice, the true Hessian difference remains nonzero, since 2·10¹² |t|<6^−70. Thus every cross-clock diagonal branch difference also has nonconstant derivative.

## 2. Open contour leading amplitudes and discrete oscillation

The exact open-chain kernel identity and finite comb formula of fixed_power_plane_comb_flatness.md give

    (U_N^m)_{xx}=ζ_N^m N⁻¹ Σ_{ℓ=0}^{b_m−1} K_m(x/N,x/N+ℓ),

a sum with the stated scalar phase |ζ_N|=1. For each of the finitely many fixed m≤70 and finitely many branch translations, the very same uniformly coercive centered open contour integral yields the leading stationary phase form, uniformly for x/N∈[0,1]:

    K_m(Q,q)= (2πh b_m)^−1/2 A_m(Q,q)
                 exp(i F_{t,m}(Q,q)/h)+o(h^−1/2).                (5)

Here A_m is a smooth complex amplitude of modulus between 1/2 and 2. To see the leading identification directly from the exact proof, rescale each internal centered contour coordinate by sqrt(h). The contour equals u−iu near the critical point, and the product amplitude tends uniformly on bounded rescaled variables to the product of the exact one-step B_{h=0}. The coercivity estimate of that proof bounds every rescaled factor by an integrable function independent of small h (for the far linear saturation part use the minimum of quadratic and a fixed positive multiple of absolute rescaled coordinate). Thus dominated convergence gives precisely the nondegenerate Gaussian determinant of the internal real Hessian and its constant metaplectic phase, times the product of limiting one-step amplitudes. Relative to the bare case, each Hessian eigenvalue changes by O(10⁸|t|), the bare gap is at least one, and each limiting B is within 10^-69 of one at the actual t by the exact_amplitude source. The ratio of determinant factors and of the products of m≤70 bounded amplitudes is therefore between 1/2 and 2. The bare product normalization equals (2πh b_m)^−1/2 by the exact composed metaplectic kernel (or the bare tridiagonal determinant recurrence). Smoothness of the leading factor follows from the uniform stationary Hessian inverse and analytic endpoint dependence. The contour proof's estimates are uniform on the finite real endpoints in question, so the error is uniform. This is a fixed finite collection of powers, not a long uncontrolled stationary-phase expansion.

We use the elementary discrete nonstationary lemma: if a real phase φ is analytic on a neighborhood of [0,1], with derivative not identically an integer, and A is continuously differentiable there, then

    (1/N) Σ_{x=0}^{N−1} A(x/N) exp(2πi N φ(x/N)) →0.

If φ′ is constant noninteger this is geometric summation by parts. Otherwise φ′ takes integer values only at finitely many points for the finitely many integers in its compact range; analyticity on a neighborhood rules out an accumulation even at endpoints. Delete arbitrarily short neighborhoods of those points. On each remaining interval the adjacent phase ratio is uniformly separated from one for large N, and its total variation is bounded (φ″ bounded times mesh step summed over N). The telescoping discrete geometric identity with varying ratios and summation by parts give bounded absolute partial sums there; dividing by N gives zero. The deleted fraction costs at most its length times ||A||∞. This proves the lemma and includes integer aliases handled by §1.

Set d_m=((U_N^m)_{xx})_x and d_m^c=(I−J)d_m. By (5), using h=(2πN)^−1, each branch contributes ζ_N^m N^−1/2 b_m^−1/2 A_m exp(2πiNφ_{m,ℓ}(x/N)). Squaring the norm and applying the lemma to each of the finitely many cross branches shows

    ||d_m||² → b_m^−1 Σ_{ℓ=0}^{b_m−1} ∫₀¹|A_m(x,x+ℓ)|²dx ≥1/4.

Every different-clock inner product d_m*d_n tends to zero by the cross-clock Hessian separation. Also each d_m has vanishing overlap with the unit constant vector: its diagonal phase has second derivative strictly bounded away from zero (bare Hessian plus (2)), and the same discrete lemma applies. Therefore the 70-column centered diagonal power matrix has smallest squared singular value at least 1/8 for all sufficiently large N. The asymptotic statement remains valid along the entire odd dimension sequence where these exact kernels apply, in particular along 41ⁿ, without any spectral ensemble average.

## 3. Transfer to stationary overlap eigenvalues

With the genuine eigenbasis intensity P, let V_K have columns (z_j^m)_j for m=1,…,70. The exact identity D_c=P_c V_K holds, P_c=P−J. Its column-input Gram matrix is V_K*V_K, with diagonal N and off-diagonal p_{n−m}=Tr U_N^{n−m}. The actual short-time bounds in TRACE434 imply each nonzero fixed difference normalized by N tends to zero. Thus ||V_K||²≤2N eventually and V_K is injective. For every y=V_K u in the K-dimensional column space,

    ||P_c y||² = ||D_c u||² ≥ (1/8)||u||² ≥ ||y||²/(16N).

By the min--max principle P_c*P_c has at least K eigenvalues ≥1/(16N), hence so does B_c=P_cP_cᵀ. The constant direction is killed by P_c; every counted eigenvalue is nonconstant. This is the claimed quantitative scale and mode count.

**Boundary.** The proof exploits the tiny fixed coupling for explicit branch-frequency separation only in a fixed clock block up to 70. It does not justify increasing that block with N, nor an extensive fraction of stationary modes, nor lower bounds on all eigenvalues of the full-rank intensity matrix. Thus it gives true quantitative physical overlap but does not establish the stronger matrix-log global erasure obstruction of a fraction δN overlaps at the 1/N scale, or the required same-clock signed canonical contact. The exact nonzero branch coefficient and cross-clock transversality are genuinely native; short normalized traces or purely algebraic nonvanishing alone would not give the positive lower overlap bound.
