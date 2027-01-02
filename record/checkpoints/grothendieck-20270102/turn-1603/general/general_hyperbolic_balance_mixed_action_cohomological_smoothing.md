# Hyperbolic balancing doubles cohomological regularity of a mixed action, with an explicit mixed Hölder transfer

**General theorem and actual BGS application.** Let S be a fixed integral hyperbolic unimodular two-dimensional toral automorphism with eigenvalues lambda,lambda^-1, lambda>1, irrational eigendirections e_u,e_s, and a quadratic integer-norm bound \(|k\cdot e_u|\,|k\cdot e_s|\ge c>0\) for every nonzero integer frequency k. (This holds for the actual S=((3,4),(2,3)) by its quadratic norm.) Suppose V is a continuous real torus potential which has ordinary directional alpha-Hölder differences and the mixed estimate
\[
 |\Delta_{u e_u}\Delta_{s e_s}V(z)|\le C |u s|^\alpha,quad 0<\alpha<1.
\]
Assume all tori arguments reduced modulo the lattice; bounds for large displacements follow from boundedness and small-displacement estimates. Then there is a real cohomologous representative V_bal of isotropic C^b regularity for **every noninteger b<2alpha** (b>0), and an explicit transfer U which is C^{alpha'} for every alpha'<alpha:
\[
 V_{bal}-V=U\circ S-U .
\]
In fact U preserves the mixed alpha' regularity. Their actual finite periodic actions and full homoclinic difference sums are exactly identical, not merely approximated. Applied to f0e39516's verified physical H1 stationary action V_tau on bare labels with alpha=.99, this gives a genuine bare C^{1,.97} potential (for example), despite the structural conjugacy not differentiable. Likewise to the mixed physical unstable log representative cohomologous to p0. This theorem concerns the regularity of a representative of the dynamical cohomology class: it does not assert better regularity of the unchanged homoclinic cocycle itself, the full Gibbs measure, or an alias cancellation estimate.

## 1. Exact anisotropic decomposition with uniform cancellation
Fix an even smooth compact annular cutoff psi on the punctured line, supported where c0<=|r|<=C0, with \(\sum_{j\in Z}\psi(\lambda^{-j}r)=1\) for r≠0. Such a cutoff is obtained by telescoping smooth nested even interval cutoffs. Let phi_j be its real inverse Fourier transform at scaling lambda^j; L1 norm is constant and integral zero. With dual coordinates k_u=k·e_u,k_s=k·e_s, define
\[
 V_{jk}(z)=\int_{R^2}\phi_j(u)\phi_k(s)\,V(z-u e_u-s e_s)\,du\,ds.
\]
This notation uses integer indices j,k (the physical Fourier label inside a Fourier expansion is independent). Each multiplier is the product of psi evaluated at the corresponding directional frequency scale. No rational eigendirection or coordinate grid is assumed: Fourier transformation follows by translation on the torus under absolutely integrable kernels. Every block is a finite trigonometric polynomial, since both directional frequency coordinates are bounded. The zero mode is omitted. By the integer norm, a nonempty block satisfies j+k>=−C1 for a fixed integer C1, regardless of j,k separately.

Both kernels have zero integral. For j,k>=0 subtract the two axis translates and add the origin using the mixed difference bound; integrate the Schwartz moments to get C lambda^{-alpha(j+k)}. For one index negative use cancellation only in the nonnegative direction and L1 bound in the other, giving C lambda^{-alpha max(j,k)}. For both negative use boundedness. Thus
\[
 \|V_{jk}\|_\infty\le C\lambda^{-\alpha(j_++k_+)},\qquad j+k\ge-C1 .
 	ag{1}
\]
The series is absolutely uniformly convergent: for level l=j+k>=0, the l+1 nonnegative pairs give (l+1)lambda^-alpha l, and each negative-index tail gives O(lambda^-alpha l) by summing a geometric progression. The finitely many negative l levels also have summable tails. Directional multiplier partition and Fourier uniqueness identify V=Vhat(0)+sum V_jk exactly. Fixed Hölder estimates for large displacements used in the kernel integrations follow from the hypotheses, with a larger constant.

## 2. Balance by a dynamical coboundary, no changes to any periodic orbit
For each nonempty block take an integer ell_jk nearest (k−j)/2. Composition with S^ell scales k_u by lambda^ell and k_s by lambda^-ell, so the two new frequency coordinates are comparable to lambda^{(j+k)/2}, uniformly in indices. Set
\[
 V_{bal}=\widehat V(0)+\sum_{j,k} V_{jk}\circ S^{\ell_{jk}} .
\]
Sup remains exactly unchanged from (1). For a real function with Fourier support in a ball of radius B>=1, the usual Bernstein estimate in any fixed noninteger C^b norm is ≤C_b B^b times its sup norm. For self-contained use, convolve with an isotropic smooth Fourier cutoff equal to one on the support, whose periodized kernel or its pth derivatives have L1 norm O(B^p), then interpolate a bounded derivative and its Lipschitz bound at scale B^-1. Balanced blocks have B<=C max(1,lambda^{(j+k)/2}); their C^b costs at level l therefore sum to O((l+1)lambda^{-(alpha-b/2)l}). Summation gives genuine C^b convergence for every b<2alpha.

Explicitly define the transfer block U_jk as sum_{h=0}^{ell−1}V_jk circ S^h if ell>=0, and -sum_{h=ell}^{-1}V_jk circ S^h if ell<0. Both satisfy U_jk circ S-U_jk=V_jk circ S^ell−V_jk exactly. Along the interpolating dates h, the maximum directional frequency does not exceed C lambda^{max(j,k,0)}; moreover the sum of the positive directional exponents never exceeds j_++k_++C. Hence C^{alpha'} norm of U_jk at most
\[
 C(1+|j-k|)\lambda^{\alpha'\max(j,k,0)-\alpha(j_++k_+)},
\]
absolutely summable for alpha'<alpha by the same level split including negative-index tails. For mixed norm, use the separate directional Bernstein estimates from a product cutoff and its mixed derivative kernel: directional differences bound by min(1,B_u|u|)min(1,B_s|s|) times uniform sup; interpolation gives factor lambda^{alpha'[(j+h)_++(k-h)_+]}. Along h towards balance this is at most C lambda^{alpha'(j_++k_+)}, hence still summable with the ell factor. Thus U mixed alpha'-Hölder, and its cohomology identity holds pointwise on the actual torus.

For periodic z, sum along any exact orbit telescopes U (including repetitions). For any homoclinic a, absolute sum of difference of the coboundary U circ S-U telescopes in the infinite chronology, both tails go to zero by positive Hölder and homoclinic contraction. Hence C_V(z,a)=C_Vbal(z,a) exactly. No invariant phase, Gaussian term or modulus may be rephased separately per orbit.

## 3. Arithmetic orbit aggregate interpretation and remaining barrier
At each balanced frequency k0, V_bal coherently adds exactly the V Fourier coefficients along its S^T orbit (cutoff distributes between finitely many neighboring balanced representatives). More directly the mixed half-phase translation identity gives
\[
 |\widehat V(k)|\le C(1+|k_u|)^{-\alpha}(1+|k_s|)^{-\alpha}.
\]
Putting D=|k_u k_s|>=c and summing along the dual orbit yields
\[
 \left|\sum_{j\in Z}\widehat V((S^T)^j k)\right|
    \le C(1+\log(2+D))(1+D)^{-\alpha}.
\]
Indeed both directional coords ≥1 on an interval of O(log(2+D)) dates, and the two outside tails decay geometrically in the large coordinate; for bounded D all costs are constant. The exact H9 formula of exact_homoclinic_potential.md then bounds the homoclinic Fourier coefficient by this times min(2,C|n|min(|k_u|,|k_s|)), since a(n) has both stable and alternative unstable representatives. This is a true linear improvement over the ordinary Hölder orbit sum, whose balanced decay is only D^-alpha/2.

But exponentiating iN C generates mixed high frequencies from products of low-product harmonics, so the Fourier bound is not an alias estimate for the actual nonlinear phase. Even the Gibbs measure cannot have generic high-D Fourier decay just from smoothness of its potential. In the native classical modulus equilibrium nu0=K^-1_*physical area, if nu0 were Haar then physical area would maximize entropy together with being inverse-unstable Gibbs; uniqueness and the Gibbs periodic cylinder bounds (apply to arbitrarily many repetitions of each fixed orbit) would force every fixed unstable multiplier to equal lambda. The actual four distinct multipliers rule this out. Choose v!=0 with nu0hat(v)!=0. Mixing (Gibbs equilibrium of the mixing Anosov map) gives nu0hat((S^T)^j v+v)->nu0hat(v)^2 !=0, yet the dual invariant product D for these frequencies grows like lambda^j. Thus separated-frequency composite modes are a genuine obstruction to deducing frequency decay from balanced smoothness alone.

This exact smoothing is an input for potential-based stationary-phase or digit decompositions; the actual signed finite periodic Gibbs alias aggregate at critical m≈2log_lambda N remains open. No direct J2/Sine2 consequence is claimed.

## 4. Sharp endpoint obstruction for the general class
The loss of an arbitrarily small exponent from 2alpha cannot in general be replaced by exact endpoint Besov/Zygmund C_*^{2alpha}. Use the same literal bare integer S, and choose l along a separated positive integer progression, e.g. multiples of 10. Let v_l=(floor(lambda^l),0), a balanced integer vector whose two directional frequency coordinates have magnitude comparable to lambda^l. Its dual orbit invariant product has magnitude comparable to lambda^{2l}; these orbits, and their negatives, are mutually disjoint (for this S the exact integer norm distinguishes the different floor(lambda^l) values, and S has positive eigenvalues, so cannot send v to −v). Define the real series
\[
 V_*(z)=\sum_l\lambda^{-2\alpha l}\sum_{|j|\le l-2}\cos(2\pi (S^T)^j v_l\cdot z).
\]
It converges uniformly absolutely. Every summand has directional frequency scales lambda^{l+j},lambda^{l-j}; both indices a=l+j,b=l-j are nonnegative and each pair of scales occurs at most once. A mixed directional increment is bounded by the product of min(2,C lambda^a |u|) and min(2,C lambda^b |s|) times lambda^{-alpha(a+b)}. Sum over the actually selected frequency pairs, majorizing by all nonnegative a,b. The geometric split at lambda^a |u|≈1 gives
\[
 \sum_{a\ge0}\lambda^{-\alpha a}\min(2,C\lambda^a|u|)\le C_\alpha |u|^\alpha
\]
for |u|≤1, and similarly for s. Thus V_* satisfies exactly the assumed mixed alpha estimate, as well as both pure directional estimates. It is an abstract potential on the same S, not claimed for the actual H1.

For every l the Fourier sum on the orbit of v_l is (2l−3)lambda^{-2alpha l}/2. If a cohomologous representative W were in the endpoint C_*^{2alpha}, then its Fourier coefficient at any nonzero k is bounded by C(1+|k|)^(-2alpha) by smooth-band projection (valid also when 2alpha=1). Since |(S^T)^j v_l|≳lambda^{l+|j|}, the entire absolute orbit sum would be at most C lambda^{-2alpha l}. But orbit sums are invariant under an L1 transfer coboundary: for U circ S-U, its Fourier sum over j from −J to J telescopes to two boundary Uhat coefficients that tend to zero by Riemann–Lebesgue. Both V_* and W orbit sums converge absolutely. Contradiction as l→infty. Hence the strict endpoint loss is genuine for the general mixed Hölder class. The logarithmic multiplicity in the balancing level count cannot universally be removed. This endpoint example does not limit better possible properties of the actual native potential with further special structure.

**Prior-art boundary.** Fourier orbit sums as cohomological invariants and solving Fourier orbit cohomological equations for algebraic actions are classical. See A. Katok and S. Katok, *Higher cohomology for Abelian groups of toral automorphisms*, Ergodic Theory Dynam. Systems 15 (1995), 569–592, DOI [10.1017/S0143385700008531](https://doi.org/10.1017/S0143385700008531), [publisher](https://www.cambridge.org/core/journals/ergodic-theory-and-dynamical-systems/article/abs/higher-cohomology-for-abelian-groups-of-toral-automorphisms/4B0255CFAF98CBB4599B10BDF74D7EDC). Its published abstract addresses smooth untwisted higher-rank cohomology and periodic-data characterization; we do not claim a new Fourier Livsic criterion. The separate assertion here is a mixed Hölder **gain of regularity of a representative** in a fixed rank-one hyperbolic cohomology class, explicit mixed Hölder transfer and sharp endpoint obstruction, not solving the cohomological equation for an already smooth right-hand side. Further priority claims would require a focused literature comparison.
