# The complete once-counted equal-occupation sector has the unitary ramp at polynomial clocks

**BGS-TRACE-447 (scoped).**

Fix the literal odd-dimensional kicked cat U_N=exp(iNτA_N)M_N, τ=10⁻⁸⁰. For a rooted m-cycle x=(x_0,…,x_(m−1)) in the **actual position grid** let A(x)=∏_{i mod m} U_(x_(i+1),x_i), n_z(x)=#{i:x_i=z}. Define the unnormalized, once-counted contribution
~~~
 L_(m,N)=Σ_{x,y : n(x)=n(y)} A(x) conjugate(A(y))
        =Σ_n |Σ_{x:n(x)=n} A(x)|² .                                  (1)
~~~
The sum includes every possible rearrangement, periodic and repeated label, not just a list of marked encounter diagrams. Let L_simple be the same sum over occupancies with all n_z≤1. Then
~~~
 m→∞,    m=o(N^(1/16))   ⇒    L_(m,N)/m → 1,    L_simple/m → 1,
                                 (L_(m,N)−L_simple)/m → 0.             (2)
~~~
For example this covers m=⌊N^γ⌋ for any fixed 0<γ<1/16, genuinely beyond the short logarithmic semiclassical window. The conclusion concerns **only** the complete equal-occupation summand of |Tr(U_N^m)|². The other summand is signed and may offset or exceed it; (2) is **not** a lower bound, upper bound or asymptotic for the original full form factor. Equivalently L equals E|Tr[(D_ξ U_N)^m]|² for iid uniform diagonal phases ξ, by Fourier orthogonality; no modification of the original path weights in (1) is required to define the sector. The polynomial exponent is sufficient, not optimal.

### Two positive envelopes, with exactly known representation multiplicities

Write T_n=Σ_{x:n(x)=n} A(x), w(n)=∏_z n_z!, and B(n)=Σ_z binom(n_z,2). Introduce the auxiliary algebraic sum G=Σ_n w(n)|T_n|² and the positive marked collision sum Rpt=Σ_n w(n)B(n)|T_n|². Then
~~~
 L_simple≤L≤G,                    0≤G−L_simple≤Rpt .                   (3)
~~~
For π a permutation of the m **time positions**, let S_π be the signed sum over all x, pairing the directed cycle on x_0,…,x_(m−1) with the cycle on x_π(0),…,x_π(m−1). There is no requirement that the x_i be distinct. Let S_(π;a=b) have additionally x_a=x_b, for distinct time slots a,b. Exactly,
~~~
 G=Σ_{π∈S_m}S_π,             Rpt=Σ_{π∈S_m} Σ_{0≤a<b<m} S_(π;a=b).   (4)
~~~
For a given ordered (x,y) with equal occupancy the number of matching time permutations is w(n). Its number of equal unordered position pairs in x is B(n), independently of the selected π. This proves (4), no random model needed. A complex Gaussian diagonal would give the same *auxiliary* weighting w(n); using G instead of L without (3) would double-count repeated labels.

### A genuine native two-variable cancellation on one unmatched edge

For m≥4 let C₁,C₂ be the two undirected simple cycles on the m **time labels** induced by the two orders. Each has d edges absent in the other, so there are 2d exclusive edges. The following uniform bound holds for every fixed permutation, even at Heisenberg or later m:
~~~
 d≥1:   |S_π|≤C^d N^(−ceil(d/16)),
          |S_(π;a=b)|≤C^d N^(−1) N^(−max(0,ceil((d−4)/16))).        (5)
~~~
Here the C may be increased by a universal factor, independent of m,N,a,b,π. The m≥4 condition is harmless for (2).

The union graph has degree≤4. Select an exclusive edge and remove all candidates meeting the closed neighborhoods of its two endpoints. These contain at most 8 vertices and each has at most 4 exclusive incident edges, so at most 32 of the original 2d candidates are removed at a time. This produces ν≥ceil(d/16) exclusive edges whose endpoint pairs form an induced matching in the **entire union**: no other graph edge joins two selected pairs. For the repeat-constrained sum first discard the at most 8 candidate edges incident to a,b and then use the identical construction; obtain ν'≥max(0,ceil((d−4)/16)), leaving both a,b as exterior labels throughout. Unselected shared neighbors are allowed.

Fix all position values away from the endpoints of the selected edges. For a chosen pair (u,v) of time labels the two corresponding position variables meet seven signed one-step factors in total: four per vertex (two plus, two conjugate), with precisely one exclusive edge counted at both. Distinct selected pairs have disjoint factors and can share only fixed exterior arguments. Uniformly in all these exterior values the signed two-variable sum of its seven factors is
~~~
 O(N^(−5/2)) instead of the absolute sum O(N^(−3/2)).                (6)
~~~
Here is the analytic reason in this specific physical quantization. Use the actual [finite-image plane-comb formula and exact lattice period lift](physical_native_identified_path_kernel.md). On a fixed strip each branch is c N^(−1/2) B_h exp(i(F₀+G)/h), F₀(x,y)=−(3x²−2xy+3y²)/8, h=1/(2πN), B_h uniformly bounded analytic, and G real with tiny strip Hessian at the literal kick. For conjugate factors use the holomorphic reflected amplitude conjugate(B_h(conjugate z)) and the negative phase. The entire seven-factor grid product is periodic in both variables, not necessarily each individual branch. Use the two Gaussian analytic windows χ(z)=exp(−πz²)/Σ_j exp(−π(z+j)²) before expanding the finitely many branches. Perform degree-two Poisson summation on the lifted full grid.

In each branch each selected variable occurs twice with each phase sign; therefore its *entire quadratic diagonal coefficient cancels*. The sole edge between the two selected variables has mixed quadratic coefficient c=±1/4. The restricted unperturbed Hessian is [[0,c],[c,0]], not positive and not zero. Its conditional linear terms include the exterior values and image shifts. The seven perturbing Hessians are jointly far smaller than |c| on the fixed strip. Subtract the real Poisson modulation ℓ·z. The stationary point is unique for all integer ℓ: writing the gradient as H₀z+v+∇G_tot with H₀ fixed invertible, solve by the global contraction z↦H₀^(-1)(ℓ−v−∇G_tot(z)). This uses no false negative-definiteness in the opposite-sign calculation.

After Poisson summation rotate the real coordinates by 45 degrees, diagonalizing H₀ to eigenvalues ±|c|. Center at the stationary point and deform each rotated variable t_j to t_j+i sign(λ_j)ψ(t_j), with ψ a fixed odd monotone saturation as in the one-path proof, allowing sufficiently small imaginary height after rotation back. The imaginary part of the quadratic phase is Σ |λ_j|t_jψ(t_j). The centered perturbation remainder has absolute imaginary part ≤C||D²G_tot||Σ |t_j| |ψ(t_j)| by vertical integration, bounding mixed absolute terms by monotonicity on magnitudes. Thus the decaying contour estimate holds in both signature directions. The original-coordinate Gaussian window remains bounded by C exp(−π||Re z||²) in the allowed strip; the real orthogonal rotation preserves this Euclidean norm. As in the original positive contour, the two real integrals together cost C/N times exp(−c₁||u_*(ℓ)||) and the number of ℓ with center per unit cube is O(1) from the bounded Hessian. Gaussian decay also justifies the initial contour change and Poisson summation. Hence the full grid sum gains a factor N for two sums (N² times the O(N⁻¹) integral), not N². Multiplying the seven branch prefactors N^(−7/2) proves (6). The constants involve only a bounded number of native steps, **not the lengths of any common-edge corridors or the total clock m**.

### Substochastic common edges eliminate the exponential-in-m loss

The native flatness bound |U_xy|≤C₀/√N holds. A remaining common undirected edge contributes in absolute value either P_xy=|U_xy|² (or its transpose) or H_xy=√(P_xy P_yx) for reversed orientations. P,Pᵀ are doubly stochastic and H is doubly substochastic by Cauchy–Schwarz on the corresponding row and column of P; all entries are ≤C₀²/N. This uses no independent phase approximation. Every product along a common path is also substochastic with maximal entry ≤C₀²/N when its length is positive.

Integrate each selected pair by (6) **before** majorizing any unrelated common corridors; integrating a rough long propagator as if it were the smooth one-step saddle would be invalid. Let k=m−2ν exterior time vertices remain. The remaining common graph is a forest of paths (also allowing isolated vertices): it is a subgraph of a time cycle with at least one edge missing when d>0. If it has c' edges, it has k−c' components. Bound every remaining exclusive edge by C₀/√N. Their number is s'=2m−7ν−2c'. Each path component of common factors sums in absolute value to at most N by summing out from its ends with the substochastic kernels. Unconditioned the total power of N is therefore
~~~
 −5ν/2 − s'/2 + k−c' = −ν.
~~~
All constants occur only for selected or exclusive factors (s'≤2d, ν≤2d), not once for every common edge. This proves the first bound of (5). For the second use the smaller induced matching leaving a,b exterior. If a,b belong to distinct common components, their specified equality forces a shared root with N, not N², options; both components summed conditional on this root are ≤1, even if the root is internal. If in the same component, its unique segment joining a,b has positive length, and its substochastic bridge has diagonal entries ≤C₀²/N. The two exterior tails have conditional sums ≤1, so that component sums to O(1) instead of N. Thus one gains a genuine factor N⁻¹, proving (5). This applies whether or not a,b are ends of an exclusive edge.

### Sums over all arrangements and the diagonal and reverse copies

Modulo the two orientations and the m possible starts, to specify the second time cycle with d>0 one can choose its d missing edges of C₁, order the resulting d oriented path fragments, allowing isolated fragments, and choose a direction for each. The number of rooted permutations is at most 2m binom(m,d)d!2^d≤2m(2m)^d, also when all fragments are isolated. Overcounting this way only enlarges the absolute estimate. Put u=C₁m/N^(1/16), increasing the constant from (5). Whenever u≤1/2,
~~~
 m^(-1) Σ_{π:d>0}|S_π| ≤ C Σ_{d≥1}u^d ,
 m^(-1) Σ_{π:d>0} Σ_{a<b}|S_(π;a=b)|
              ≤ C (m²/N) N^(1/4) Σ_{d≥1}u^d .                      (7)
~~~
For the second bound use N^(−max(0,ceil((d−4)/16)))≤N^(1/4)N^(−d/16). Thus the first sum is o(1), the second o(1), whenever m=o(N^(1/16)). This is an absolute sum over marked witnesses for a positive majorant, not an assumption that they count the original pairs once.

For d=0 the two simple time cycles coincide undirected. Exactly m rooted permutations are forward rotations and m are reverse rotations, giving Tr(P^m) and Tr(B^m), respectively, with B_xy=U_xy conjugate(U_yx). The [fixed-map position-chain gap](position_chain_mixing.md) gives ||P−J||≤ρ<1 with J the uniform projection, and the [actual reversal gap](physical_reverse_coordinate_copy_gap.md) gives ||B||≤1−c_τ<1 eventually. Flatness implies ||P||_F²,||B||_F²≤C, so |Tr P^m−1|+|Tr B^m|≤C[ρ^(m−2)+(1−c_τ)^(m−2)] for m≥2. Indeed |Tr A^m|≤||A||_F²||A||^(m−2); P J=J P=J. Thus no extra m≫log N condition is needed for these diagonal errors. With the additional repeat at lag ℓ, 1≤ℓ<m, the absolute value of either common-cycle sum is bounded by Σ_z (K^ℓ)_zz(K^(m−ℓ))_zz≤C/N for K=P or |B|=H. This contributes O(m²/N) to Rpt/m. Now (3),(4),(7) give (2).

Physical precedents for the orbit-pair treatment of ensemble-averaged unitary/graph form factors include [Tanner, unitary stochastic matrix ensembles](https://arxiv.org/abs/nlin/0104014) and [Berkolaiko–Schanz–Whitney, expansion for a family of quantum graphs](https://arxiv.org/abs/nlin/0205014). They are not invoked as a proof of (2) for this fixed kick. Its inequalities use the native two-variable opposite-sign saddle, true coordinate mixing and broken-reversal bounds. No claim of global priority or control of the unequal-occupation remainder is made.
