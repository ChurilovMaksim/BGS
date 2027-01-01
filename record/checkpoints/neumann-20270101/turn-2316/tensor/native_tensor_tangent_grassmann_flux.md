# Native top-spectral-tail versus Grassmann distance: quantitative inverse for sums of physical tensor-factor Lie algebras

**Actual scope.** At every native base we prove a positive power improvement over the inverse-Heisenberg scale for the *fractional average linear-subspace displacement* of every polynomial-dimensional degree-one tensor Lie tangent of the form h=⊕_j su(d_j), in an arbitrary tensor chart on the full physical Hilbert space. Largest factors can be permuted. We do not assume the actual unitary is close to any normalizer: this note proves the needed direction from Grassmann motion to physical normalized HS distance. For a single matrix factor the stronger bound is c gcd(d,k)/N. Applied to the positive covariance completion the result is a quantitative **spectral tail or spectral shape** alternative. It does not show the top spectral space must be factor-shaped; nor does it round general near-Lie subspaces or prove the unrestricted native spectral rank cap. Multiple-factor tracial group escape does not on its own imply the new *Grassmann* escape.

Use the real traceless Hermitian matrix space E with tr_N metric, identifying compact algebras by multiplication by i; P_F denotes orthogonal projection. For rank-r projections put s(P,P')=||P−P'||_F/√(2r), so s²=Tr[(I−P')P]/r. Let u=Ad g. The following two input facts are native: (i) TRACE2129 `native_amplified_bott_flux_rank_escape_for_true_tensor_factors.md`, SHA256 `8b82c014d41a1404e0bdd76dd7737a8f37fe85281e5cefd5d699f2b9481bf112`, gives actual partial-swap defect squared ≥c gcd(d,k)/N on fixed positive mass of every translated true square of radius ≥10⌈√gcd(d,k)⌉+20 for arbitrary source/target charts of type d×k. (ii) Dirac's amplified semisimple normalizer theorem `1ba5e9b4839daf81fede69b73d8655ff3d50a6ea40ec26ed7f2a539ab09c2ede` (independent audit `fadec03c449e662b671ae9b7314d05a97fa65591523938ecb8c65cecfb050171`), at full original N with no discarded block here. The exact predecessor scope and actual anchor/clock law are set out in `native_all_lie_normalizer_escape.md` SHA256 `e70ce84cd030f7445dd36c3ac4bf6ce82d08e00c7800f77d8009c65139508f62`. Both inputs act at fixed actual winding base, not on independent opposite-side gates.

## 1. Single physical factor: exact tensor readout

If N=dk, r=d²−1, let F be the traceless first factor in an arbitrary d×k tensor chart. For an orthonormal Hermitian basis X_0=I,X_1,…,X_r of the full M_d⊗I factor, normalized by tr_N, its partial swap on two physical copies is S_F=d⁻¹ Σ_(j=0)^r X_j⊗X_j. Thus for arbitrary source/target charts F,F' of this type,

    tr_(N²)(S_F' (g⊗g) S_F (g*⊗g*)) =
       [1+Tr(P_F' uP_Fu*)]/d² = 1−(r/d²) s(P_F',uP_Fu*)².

In particular the overlap is real and nonnegative. Subtracting these norm-one selfadjoint unitaries shows the squared normalized HS defect is exactly 2(r/d²)s², with no phase loss. TRACE2129 gives for the prescribed broad actual square

    E_g s(P_F',uP_Fu*)² ≥ c gcd(d,k)/N.                               (1)

More generally let a trace-one Q on E dominate α E_g uQu* in Loewner order, α>0 fixed. This applies to every positive-mass normalized coordinate of the paired completion, for each fixed positive component of its labelled M-law: coordinate compression preserves the order, then divide by the physical trace. For its top rank-r projector P, tail t_r=Tr((I−P)Q), and λ_r(Q)>0, we have

    E_g s(P,uPu*)² ≤ t_r/[α r λ_r(Q)].

Indeed Q≥λ_rP, and test the dominated expectation against I−P. Apply the Grassmann triangle in L²(g) to (1), with the same arbitrary F at both ends, to get

    √[t_r/(α r λ_r)] + 2 inf_F s(P,P_F) ≥ √[c gcd(d,k)/N].           (2)

Every tie choice obeys the bound. Alternative for source floor Q≥a₀ P_F/r: outside **every** target factor F' of that type, Tr[(I−P_F')Q]≥c α a₀ gcd(d,k)/N without assuming that P_F is spectral. In balanced type d=k=√N the physical rate is N^−1/2, but no estimate here says r λ_r is uniformly positive or that the actual top is well approximated by a factor. A tangent cap N^(1+o(1)) alone does not give a tail estimate precisely at r=N−1.

## 2. A deterministic inverse: a large degree-one tensor algebra cannot drift little while its physical tensor splitting changes arbitrarily

Write H=⊗_(j=1)^L C^{d_j}, product N=41ⁿ, all d_j≥2 (in fact powers of 41). Let F_j be its traceless full one-site matrices, h=⊕F_j, R=Σ_j(d_j²−1), P_h=ΣP_j. Let d=max d_j, M the set of sites attaining d, D₀ the dimension of the combined residual tensor factor (including D₀=1). Let G_big be the physical group consisting of arbitrary permutations of the largest sites, individual unitaries there, and an arbitrary unitary on the combined residual, in this *fixed* chart.

For each physical unitary g and d sufficiently large set δ_h(g)=Tr[(I−P_h)uP_hu*]/R. Then

    dist²_(2,N)(g,G_big) ≤ C L³ δ_h(g) + C L exp(−c d²).             (3)

Here C,c are absolute; no physical prior or subgroup rounding is used in proving (3).

**One-site test.** On largest site i take a balanced Hermitian sign unitary S with tr_d S=t, |t|=1/d; conjugate it by an auxiliary Haar SU(d) on that site and subtract tI. The resulting traceless X on H has op norm ≤2, squared tr_N norm v=1−t², and X²+2tX−vI=0. Its exact covariance equals vP_i/(d²−1). These Haar probes choose a deterministic linear-algebra test; they are not substituted for the native physical g. For Y=gXg*, write B=P_hY=Σ B_j, B_j=P_jY. Because Y is traceless, B_j is its physical conditional expectation on site j, so ||B_j||op≤2. Write z=||Y−B||²₂,N, p_j=||B_j||²₂,N. Then Σp_j=v−z and

    ||B²+2tB−vI||₂,N ≤ C L √z,
    4 Σ_(j<k) p_j p_k ≤ C L² z.                                      (4)

For the first line subtract the exact same polynomial of Y, use the two product terms and the operator bounds on Y,B. For the second project onto all exactly two-site traceless components: the terms are 2B_j B_k; different pairs are orthogonal by tracelessness, and their product norms factor. This is the place where Hermitian sign probes matter: arbitrary complex one-site inputs could cancel across sites without (4).

If z≤c₀/L² for a fixed sufficiently small c₀, Σp_j≥v/2. Then max p_j≥Σp_j²/(Σp_j)≥v−C L² z. Consequently Y is within squared HS C L²z of **one** B_j. Fix a deterministic best site j(X) with arbitrary tie rule. The mean z is v η_i where η_i=Tr[(I−P_h)uP_i u*]/(d²−1); the bad probability is ≤C L²η_i.

**Why the site is common across a coherent source factor.** For independent probes X,X' on this same i, the probability of ||[X,X']||²₂,N≤1/2 is ≤exp(−c d²), uniformly. Indeed after fixing X by Haar invariance, the second is a Haar conjugate of S−tI on C^d. Isotropic traceless covariance gives

    E ||[X,X']||²₂,d = 2v²d²/(d²−1)>1

for d≥3; equivalently E X' T X' = v(d² tr_d(T)I−T)/(d²−1), by traceless completeness. As a function of U∈SU(d) this squared commutator is C/√d-Lipschitz in the ordinary unnormalized Frobenius metric (subtract the two products, op norms bounded). The Haar concentration inequality in Meckes–Meckes, *Concentration and convergence rates for spectral measures of random matrices*, Prop. 2.2, https://arxiv.org/abs/1109.5997, applied to the negative function at fixed deviation, gives the stated bound. This uses a genuine primary concentration theorem only for the auxiliary Haar choice in a finite-dimensional linear-algebra argument.

If X,X' are good and j(X)≠j(X'), their two localized B_j commute. Since every B_j and both exact Y's have op norm ≤2, subtraction of commutators bounds ||[Y,Y']||₂ by C times the two approximation errors in norm. Fix c₀ sufficiently small to make the squared result <1/2. But this squared commutator equals ||[X,X']||²₂,N exactly. Therefore the probability of different chosen sites is ≤C L²η_i+exp(−c d²). For independent site choices with probabilities π_j, 1−max π_j≤1−Σπ_j². Fix a maximizing site j_i. On the good correctly assigned set the projection error into F_{j_i} is ≤C L²z; elsewhere it is ≤v. Averaging proves

    s_i→j_i := Tr[(I−P_{j_i})uP_i u*]/(d²−1)
                ≤ C L² η_i + C exp(−c d²).                            (5)

This argument does not infer a site from a single sign probe or union-bound over the d² basis directions.

**Permutation and physical product rounding.** If L³ δ_h(g) is larger than a fixed sufficiently small constant, (3) follows from the trivial squared physical distance ≤4. Otherwise every largest source has η_i≤L δ_h(g), so (5) is <1/4 for sufficiently large d (adjust constants). A smaller target site has dimension d_j≤d/41, hence can collect at most (d_j²−1)/(d²−1)<1/4 of this source. Therefore every j_i is largest. Two largest sources cannot choose the same j_i: their transported full linear subspaces are orthogonal and each would claim more than 3/4 of the rank-(d²−1) target. Thus i↦j_i permutes the largest sites. Undo this physical permutation and call the remaining unitary w; each largest factor has self-leakage s_i→j_i.

View w as a unit vector in the Hilbert tensor of the normalized one-site matrix spaces. Across each largest site i versus the rest let s_a be its operator Schmidt singular values, Σs_a²=1. Expanding the normalized partial-swap trace of §1 in this Schmidt basis gives exactly Σs_a⁴: orthogonality leaves only the four equal indices. Thus 1−s_max²≤1−Σs_a⁴≤s_i→j_i. Project onto a top one-site Schmidt vector at each largest site. These projections on the representation of w as a *matrix-space vector* commute, so the loss is at most Σ_i s_i→j_i by the elementary union bound for projections. The resulting (not necessarily unitary) tensor product of physical matrices on the largest sites and one residual matrix approximates w in squared normalized Frobenius by this sum. Its individual polar decompositions (fill kernels by unitaries) give a physical product unitary which minimizes the distance to that tensor among unrestricted unitaries; since w was unitary, the squared distance to w is at most four times the original squared error. The zero tensor case is harmless by the same triangle or the trivial bound. Finally Σ_{i∈M}η_i≤L δ_h(g), so (5) yields (3). No gradual accumulation of physical operator-norm errors across sites occurs.

## 3. Native Grassmann expansion and spectral consequence

Fix 0<γ<1 and assume N^γ≤R≤N^(2−γ). Then L≤log₂N, d²≥N^γ/L and d²≤1+N^(2−γ). The connected compact semisimple image with algebra ⊕_{i∈M}su(d) plus su(D₀) on the combined residual (omit su(1)) acts irreducibly on the **full original N** and has dimension between N^(γ/3) and N^(2−γ/3) eventually: use D₀≤N/d and Σ_{i∈M}(d²−1)≤R. Every member of G_big normalizes this fixed enlarged algebra, even if it permutes largest sites. By the actual normalizer escape (1) of e70ce84c at dimension parameter γ/3, its actual test law gives E dist²(g,G_big)≥N^(−1+η₀) for some η₀(γ)>0, uniformly in the tensor chart and true base. Combining with (3), the d-exponential error is negligible and the negligible logarithmic losses absorb into η, e.g. η=η₀/2:

    E_g s(P_h,uP_hu*)² ≥ N^(−1+η),                                  (6)

uniformly over this entire degree-one Lie profile family at the specified native law. This truly lower-bounds the motion of the *linear tangent*, unlike a group normalizer exclusion alone. The conclusion uses no unknown conditioning of an inverse normalizer map. It also works when the physically legal test words on two fibres remain coupled: use the appropriate positive-weight true marginal only.

At rank R let P be any leading spectral subspace of a positive normalized Q with Q≥α E uQu*. Exactly as in §1, if λ_R>0,

    √[t_R/(α R λ_R)] + 2 inf_{dim h=R} s(P,P_h) ≥ N^((−1+η)/2).      (7)

The infimum is over the degree-one tensor Lie profiles just proved (if none, the comparison has no content). This rules out a uniformly populated, sharply truncated comparator shape when the spectral ratio beats the stated right side. No current estimate forces the true spectral shape to be in this family, or even forces a useful eigenvalue floor at the chosen rank. In particular (6) alone does not assert η>.0004 or bypass the actual curvature/Ward exponent margin. General irreducible Schur or arbitrary soft Lie tangents are not included. The proof of (3) is the added structural ingredient, while (1) properly credits the pre-existing amplified Bott estimate.
