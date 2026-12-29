# Simultaneous optimal native adjoint dephasing across distinct tower levels and complete full-tensor clock uncertainty

Take a finite list of distinct native tower levels $N_d=41^{n_d}$, $1\le d\le s$, and their literal unchanged unitaries $U_d=\exp(i\tau N_dA_{N_d})M_{N_d}$ with $\tau=10^{-80}$. No genericity of levels, gaps or clocks is imposed; the finite list can be arbitrarily large before applying the fixed-dimensional theorem. We prove two complementary exact claims using the earlier TRACE1474 gap-conductor separation and joint projective phase independence, not priority over those antecedents.

1. For the entire joint *union* of distinct adjoint nodes
\[
 \mathcal X_{\mathrm{union}}=\{1\}\cup\bigcup_{d=1}^s\{\lambda_{d,i}/\lambda_{d,j}:i\ne j\},\qquad
 D_{\mathrm{union}}=1+\sum_{d=1}^s N_d(N_d-1),                       \tag{1}
\]
all nodes are distinct and every square generalized sampling minor at arbitrary distinct integer clocks is nonzero. For every integer $L$, there is a positive common-clock dictionary of **exactly** $D_{\mathrm{union}}$ distinct integers above $L$ whose one common normalized weight sequence makes every channel $\operatorname{Ad}(U_d)$ equal its own exact stationary dephasing projection simultaneously, in the sense of the weighted sum of powers. Fewer clocks are impossible even with complex signed weights.

2. For any prescribed nonzero integers $h_1,\ldots,h_s$, the spectrum of the actual unsymmetrized tensor operator
\[
                        V=\bigotimes_{d=1}^s U_d^{h_d}
\]
has all $\prod_d N_d$ nodes distinct. Its **entire** spectral sampling matrix at arbitrary integer clocks has all square minors nonzero. Therefore every nonzero linear combination of $q$ of its true spectral characters can have at most $q-1$ distinct integer zero clocks, with no bound on $q$ other than the full tensor dimension, and exact finite interpolation as in the one-level full-spark theorem. This is a tensor of the fundamental powers, *not* a tensor of adjoints; differences of two gap differences from the same level are not covered by the conductor argument below.

## Distinct imaginary-time slopes

Use one complex deformation parameter $z$ and the actual family $U_d(z)=\exp(iz\tau N_d A_{N_d})M_{N_d}$, which equals the physical matrix at $z=1$. At $z=-iR$ for $R\to+\infty$, the eigenvalues on each level have nonzero algebraic prefactors and slopes $\tau N_d a_{d,i}$ in their strict generator order by FM-008. As in the single-level theorem, the slopes of the off-diagonal ratios on each level are pairwise distinct by the B2 generator theorem TRACE1354 and none is zero.

The exact *scaled* gap valuations in TRACE1474, §1, are
\[
  v_{41}\big(\tau N_d(a_{d,i}-a_{d,j})\big)
     =n_d+\frac{u_{d,i,j}}{40\,41^{n_d-1}},\quad 0<u_{d,i,j}<40\,41^{n_d-1},\quad 41\nmid u_{d,i,j}
\quad (i\ne j).                                                   \tag{2}
\]
The reduced fractional denominator has exact 41-primary part $41^{n_d-1}$. Multiplication by any nonzero rational number adds an integer to the valuation and does not change this fractional part. Hence scaled nonzero gaps from distinct levels, even with arbitrary nonzero rational multipliers, have different valuations at a compatible 41-adic place. The slopes in (1) are therefore distinct across different levels too. This is a direct use of the exact old conductor separation, not a new local Jacobi valuation computation.

For the tensor the node labeled $\mathbf i=(i_1,\ldots,i_s)$ has imaginary slope $\sum_d h_d\tau N_d a_{d,i_d}$. Two different labels differ at a nonempty collection of levels; subtracting their slopes gives a sum of exactly one nonzero scaled gap times $h_d$ from each changed level. By (2) all its summands have distinct valuations, so the one of smallest valuation cannot cancel. Thus the slopes of all the fundamental tensor nodes are pairwise distinct, regardless of the signs or magnitudes of the $h_d$.

## Transfer and optimal positive common-clock dictionary

For either the union or the tensor node list, fix an arbitrary finite subset of nodes and arbitrary sorted distinct integer clocks. Distinct real imaginary-time slopes ensure a unique leading product in the generalized Vandermonde determinant by strict rearrangement, with nonzero prefactor. At imaginary time it is nonzero for every such subset once $R$ is large enough (fixed dimensions and clock set). Take the product of squared determinants over all node subsets of that size. The result is a Laurent polynomial invariant under independent permutations of the eigenvalue labels within each *original level*: either list is merely permuted by those permutations. Multiply by sufficient powers of the determinants of the original matrices at every level to remove all negative exponents. The resulting polynomial is separately symmetric in the eigenvalues of each level, so successive applications of the ordinary symmetric polynomial theorem write it in the elementary characteristic coefficients of all levels. As each of those is a finite exponential polynomial in the same variable $z$ with algebraic frequencies and coefficients, so is the resulting expression. Its imaginary-time value is nonzero, and Lindemann--Weierstrass at $z=1$ prevents a zero. The determinant factors never vanish. This proves both full-spark claims, including all positive/negative integer clocks and arbitrary proper sublists. The same proof at any fixed real nonzero algebraic $z$ works whenever the deformation scales are the original rational multiples $\tau N_d$; no claim here of conductor separation for completely arbitrary algebraic scale ratios.

For the union, the lower bound on the number of clock weights follows from invertibility on any $q<D_{\mathrm{union}}$ nonstationary nodes, exactly as for one level: a Laurent polynomial with $q$ terms cannot vanish on that chosen subset. For existence, take the common real vector of real and imaginary parts of the nonstationary ratios on all selected levels, with one orientation per unordered pair, ambient dimension $D_{\mathrm{union}}-1$. The preceding TRACE1474 joint projective phase theorem (also later TRACE2050) implies density of the common integer powers on the full product of projective phase tori. Every nonzero real linear functional on these vector coordinates has Haar integral zero and is not identically zero by orthogonality of the nonzero distinct torus characters, including between levels. Thus for every unit linear functional a tail clock exists at which it is strictly negative. Compactness of the unit sphere gives finitely many such tail clocks covering all directions, and their convex hull contains zero in its interior. The elementary support reduction by linear dependence of the augmented vectors $(v(m),1)$ gives a convex combination supported on at most $D_{\mathrm{union}}$ clocks. The lower bound forces exactly that many, with all weights strictly positive after removing zero coefficients. Simultaneously this barycenter kills all nonstationary adjoint modes at all levels, and the sum of weights is one on their stationary subspaces. This proves exact finite optimality for common late-clock positive dephasing.

The tensor interpolation and common finite positive dephasing are new exact consequences of the earlier gap-local and projective-independence results. They give no guarantee of accessible or Heisenberg-sized clocks, no metric separation between nodes, and no implication for the physical fixed-coupling common-origin Sine₂ law or signed $-4/3$ cancellation.
