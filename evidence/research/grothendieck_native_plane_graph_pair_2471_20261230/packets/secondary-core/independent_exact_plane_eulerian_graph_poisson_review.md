# Independent working review: exact plane-kernel Poisson bound on Eulerian quotient graphs

**Reviewed working source:** `inverse-global/plane-graph/native_uniform_plane_graph_stationary_signed_sum_working.md`, SHA256 `a41bf70d7e2dbbd1deacdde901b2f25ee9334ccad98acde67b4f4e228f2e62ad` (old working version, not a binding for later revisions). **Conclusion:** the parent-proposed all-positive graph bound is valid with the hypotheses of `fixed_power_plane_comb_flatness.md` (exact one-step plane kernel and exact four-image comb). This working audit independently checks analyticity, aliases, loops, dependence on degrees, and the normalization. Not a signed full form-factor or J2 evaluation. A limited mixed-sign extension is given separately in §4. No registry edit.

## 1. Exact graph and Poisson summation

Let G be a directed multigraph with k incident vertices, M directed edges, indegree=outdegree n_i≥1. Loops and repeated edges are allowed, and Σ_i n_i=M. Consider the unrestricted physical graph sum

\[
 T_G=\sum_{x\in(\mathbb Z/N)^k}\prod_{e=(i,j)}(U_N)_{x_i,x_j}.
\]

By the exact comb formula of `fixed_power_plane_comb_flatness.md` §3 at r=1, use \(X_i=x_i/N\). Each edge is a sum of four terms with \(\ell_e\in\{0,1,2,3\}\), prefactor \(\zeta_N C_h/N\) of modulus O(N^-1/2), amplitude \(B_h(X_i,X_j+\ell_e)\) and phase \(e(N F_t(X_i,X_j+\ell_e))\), where e(z)=e^{2πiz}. Here from the cited exact amplitude source \(F_t=F_0+G_t\), \(F_0(Q,q)=-(3Q^2-2Qq+3q^2)/8\). The true G_t is analytic with tiny strip Hessian at literal τ, and B_h bounded by 2 on a fixed strip uniformly for small h. No WKB entry error is introduced.

Take the scalar analytic Gaussian partition

\[
 w(z)=\frac{e^{-z^2}}{\sum_{n\in\mathbb Z} e^{-(z+n)^2}}.
\]

The denominator is entire (locally uniform absolute series), periodic, and strictly positive on the real circle. Compactness supplies a fixed smaller strip with no zeros and bounded reciprocal. Thus Σ_n w(X+n)=1 for real X and \(|w(z)|\le C e^{-(\Re z)^2}\) on that strip. The **full exact** sampled graph product is periodic in every coordinate, so its original finite lattice sum equals the infinite N^{-1}-grid sum weighted by Π_i w(X_i). Only NOW expand the finite 4^M edge branches; individual branches are not asserted periodic. On the real grid each branch is absolutely summable because the amplitude is bounded, the phase real, and the partition Gaussian.

For one branch assignment let

\[
 S(X)=\sum_e F_t(X_i,X_j+\ell_e),\quad
 b(X)=\prod_e B_h(X_i,X_j+\ell_e)\prod_i w(X_i).
\]

For fixed N,M the function \(b(X)e(NS(X))\) is Schwartz: Cauchy bounds the fixed derivatives of the analytic bounded amplitudes and perturbation, and differentiating the quadratic phase costs only polynomials. Poisson summation at mesh 1/N therefore gives exactly

\[
 \sum_{X\in N^{-1}\mathbb Z^k} b(X)e(NS(X))
  =N^k\sum_{\xi\in\mathbb Z^k} I_\xi,\qquad
 I_\xi=\int_{\mathbb R^k}b(X)e(N(S(X)-\xi\cdot X))\,dX.
\]

This also verifies the correct alias scale: the gradient at each real stationary point equals an ordinary integer vector, not N times an integer vector.

## 2. Uniform contour/alias proof

The bare real Hessian quadratic form is

\[
 \sum_e[-\tfrac34(v_i^2+v_j^2)+\tfrac12 v_iv_j]\le-\sum_i n_i v_i^2.
\]

This includes loops (substitute i=j in the same expression). The tiny perturbation contributes at most C\|D²G_t\| Σ_i n_i v_i², by incidence count and Cauchy. The full phase minus ξ·X is therefore globally strictly concave, coercive and has a unique real maximum X*. Let ψ be a common odd monotone smooth saturation, equal to identity near zero, with |ψ'|≤1 and |ψ| within the common analytic strip. Center at X* and deform each variable to X_i*+u_i−iψ(u_i). Since for any u,v

\[
 u\psi(v)+v\psi(u)\le u\psi(u)+v\psi(v),
\]

its bare centered imaginary quadratic phase is at least Σ_i n_i u_iψ(u_i). The full linear jets cancel exactly after inclusion of the alias. For each nonlinear edge subtract its linear jet and integrate the small complex Hessian along the real-plus-vertical segment from the center. The resulting imaginary error is bounded by a fixed small multiple of
\((|u_i|+|u_j|)(|\psi(u_i)|+|\psi(u_j)|)\); using the same monotonicity on the absolute values and counting all incidences gives a total error ≤(1/2)Σ_i n_i u_iψ(u_i). The choice of strip and tiny Hessian bound is fixed, independent of graph or degree.

The contour shift can be justified successively in the k coordinate integrals for each fixed N,M,ξ. On all intermediate contours, imaginary parts are bounded by the fixed strip. The imaginary part of the quadratic phase is at most linear in the real variables, up to a constant depending on the fixed graph/center; G_t bounded. Thus Π w has Gaussian decay dominating these linear exponential factors, uniformly in the partial shifts. Cauchy, Fubini, and passage along the vertical sides at infinity are valid; no unbounded regulator/branch argument is needed.

Using the triangle inequality \(|X_i^*|\le |X_i^*+u_i|+|u_i|\), the deformed Gaussian partition obeys

\[
 |w(X_i^*+u_i-i\psi(u_i))|\le C e^{-c|X_i^*|}e^{c|u_i|}.
\]

The Jacobian is bounded by (√2)^k. A fixed positive saturation gives uψ(u)≥c min(u²,|u|), so for N≥N0 and every n_i≥1 the factor integral is at most C(N n_i)^-1/2 after including e^{c|u_i|}. Hence

\[
 |I_\xi|\le C^{M+k}e^{-c\sum_i|X_i^*|}N^{-k/2}\prod_i n_i^{-1/2}.
\]

For any unit cube of centers, the i-th component of ∇S changes by at most C n_i: its real Hessian row ℓ1 norm is bounded by C n_i since each incident edge contributes only to its endpoints (loops counted with multiplicity). Therefore at most Π_i C n_i integer gradient aliases have their unique center in that cube. Summing cubes with the coordinate-product exponential decay costs at most C^k. This yields

\[
 \sum_{\xi}|I_\xi|\le C^{M+k}N^{-k/2}\prod_i\sqrt{n_i}\le C'^{M}N^{-k/2}.
\]

Use k≤M and log n_i≤n_i−1 in the last step. Including all 4^M branch assignments and the exact comb prefactor, Poisson N^k gives

\[
 |T_G|\le D^M N^{-(M-k)/2}.
\]

Constants and N0 are uniform in M,k and every Eulerian multigraph with incident vertices. The same proof would use total incident degrees if the graph were not Eulerian; no statement on isolated free vertices without their extra factor N is intended.

## 3. Exact equality patterns

For a fixed partition π of an M-clock positive cyclic word into k nonempty equivalence blocks, let S_exact(π) be its exact pattern (all block labels distinct). Möbius partition inversion over coarsenings σ gives S_exact(π)=Σ_{σ≥π} μ(π,σ) S_unrestricted(σ). The preceding bound and the standard unsigned Stirling-permutation identity yield

\[
 |S_{\rm exact}(\pi)|\le D^M N^{-(M-k)/2}\prod_{j=0}^{k-1}(1+j/\sqrt N).
\]

Indeed the absolute partition Möbius weights for a coarsening of the k blocks equal the number of permutations with those cycle blocks, and the total by k−|σ| is generated by the displayed product. This is a fixed-pattern bound. Union estimates must pay the actual number or cancellation of patterns, and the estimate is not a two-shore shared-label factorization.

## 4. Separate limited mixed-sign extension

Let M be total positive+negative edge count; assume each shore is Eulerian on their union of incident vertices. At vertex i put n_i^+,n_i^- equal to the outgoing (also incoming) multiplicities of each shore, t_i=n_i^++n_i^-, d_i=n_i^+−n_i^-. Choose an active vertex set J satisfying

\[
 |d_i|\ge(1/3+\delta)t_i\quad(i\in J),
\]

where δ>0 is fixed and dominates C times the tiny strip-Hessian bound of G_t (e.g. choose the stronger threshold .4). Freeze the other k−|J| real label variables. Conjugate edges admit the analytic continuation \(\overline{B_h(\bar z,\bar z')}e(-NF_t(z,z'))\) with the same strip bounds, since F_t is real on the real locus. Their quadratic phase has its sign reversed. Let η_i=sgn d_i on J and zero variation at other vertices. In the bare phase corresponding to the deformation u_i−iη_iψ(u_i), the accumulated diagonal imaginary terms are (3/2)Σ_{i∈J}|d_i|u_iψ(u_i). The absolute cross-edge penalty is at most (1/2)Σ_{i∈J}t_i u_iψ(u_i) by the absolute monotone inequality used above. Including the same bounded perturbation leaves ≥cδ Σ active t_i u_iψ(u_i). The alias center exists even though the signed phase is indefinite: the map −diag(η)∇_J S is strongly monotone globally by that same quadratic-form estimate with ψ(u)=u, is injective and proper, and has derivative everywhere invertible by strong monotonicity. Its image is therefore nonempty, open and closed in R^|J|, hence all of it. Add −ξ·X_J for the chosen alias and use its unique real critical point. The Gaussian partition, contour and alias counting on active variables carry through uniformly in frozen real labels. Summing the inactive labels absolutely then yields

\[
 |T_G^{\pm}|\le D_\delta^M N^{-M/2+|J|/2+(k-|J|)}.
\]

This is strictly a dominant-imbalance estimate and cannot be applied automatically after coarsening: merging opposite-d_i vertices can destroy the hypothesis on J. Balanced histograms d_i=0 all fall outside this gain. Even on selected dominant-imbalance graph families the pattern entropy must still be paid. No unmarked signed full estimate or BGS result is inferred.
