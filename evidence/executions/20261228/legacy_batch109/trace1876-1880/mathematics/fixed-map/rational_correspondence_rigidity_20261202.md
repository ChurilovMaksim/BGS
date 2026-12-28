# Finite-cover rigidity removes every fixed rational normalizer correspondence

## Physical theorem

Use the stationary forward cat \(L=\left(\begin{smallmatrix}3&-4\\-2&3\end{smallmatrix}\right)\), the literal kick \(\tau=10^{-80}\), the periodic label group \(G_m=\operatorname{Fix}(L^m)\), and the original physical orbit amplitudes \(\beta_{N,m}(x)\). Fix \(T\in GL_2(\mathbb Q)\) such that \(TLT^{-1}=L^\sigma\) with \(\sigma\in\{1,-1\}\), and fix any positive integer \(d\) such that \(P=dT\) is integral. Unless \(T\in L^{\mathbb Z}\), there are \(c,C>0\) and \(N_0\) depending on the fixed data \(T,d,\tau\), but not on the displacement or period, such that for every positive \(m\) and odd \(N\ge N_0\),
\[
 \sup_{v\in\mathbb T^2}
 \sum_{\substack{x,y\in G_m\\dy=Px+v}}
      |\beta_{N,m}(x)\beta_{N,m}(y)|\le C e^{-cm}.
\]
The bound includes all nonintegral rational reversing correspondences, with **no exceptional norm-one class**. No positive-entropy action rigidity on solenoids is needed. Every rational commensurator of the cyclic cat group in \(GL_2(\mathbb Q)\) is a normalizer as used here: conjugacy of two nonzero powers forces equality of the absolute exponents by their spectral radii, and the two real simple eigenspaces then force conjugacy of \(L\) to \(L\) or \(L^{-1}\).

Fixing \(T,d\) is essential: \(T_m=2L^m-I\) is a nonunit integral centralizer for every \(m\ge1\), with determinant \(5-2\operatorname{tr}L^m\), but acts as the identity on \(G_m\). At \(d=1,v=0\) its graph contains the entire unsuppressed diagonal in the physical Heisenberg band. Individual period-uniformity cannot imply a uniform estimate for moving slopes. Nor can translations be summed wholesale; taking all of them gives all pairs. This is not an estimate of the full signed complement.

## 1. Physical Gibbs input and the translation stabilizer

Let \(\nu=(H^{-1})_*dX\) be the actual invariant physical area in the linear cat labels. It is the mixing Gibbs equilibrium probability of a Hölder potential \(\phi\) for \(L\): use the pulled-back negative unstable log Jacobian, modulo a Hölder coboundary. This input is the [physical weighted-periodic equidistribution theorem](weighted_periodic_equidistribution.md) and its time-reversed version. The first-variation calculations in the [physical integral normalizer proof](physical_affine_normalizer_partner_suppression_20261202.md) show that both Fourier coefficients \(z_{e_1},z_{e_2}\) of \(\nu\) at the literal pin are nonzero. These **two coordinate characters form an integral basis**: if a translation preserves \(\nu\), then its pairings with \(e_1,e_2\) lie in \(\mathbb Z\), so it is zero in \(\mathbb T^2\). Thus \(\nu\) has trivial translation stabilizer. Merely knowing that the stabilizer is finite would not be enough for the final conclusion below.

Any nonsingular integral toral push of \(\nu\) by an isogeny commuting with or reversing \(L\) is singular to Haar, ergodic and mixing under \(L\). Indeed \(\nu\) and Haar are distinct ergodic probabilities for \(L\), hence singular. Isogenies send Haar-null sets to Haar-null sets. Both time directions of a mixing automorphism are mixing. The translation stabilizer of each pushed measure is a closed, \(L\)-invariant subgroup of the torus. Its identity component, if positive-dimensional and proper, would give an invariant rational line for \(L\); the whole torus would force Haar. A closed subgroup of the torus is a compact Lie group, so this stabilizer is finite.

## 2. Equality of projected marginals forces a graph of an integral automorphism

Suppose, to obtain an obstruction, that for some \(v\in\mathbb T^2\),
\[
 (dI)_*\nu=(\mathrm{trans}_v)_*P_*\nu.
\]
Applying \(L\) and using invariance (also in the reversing case) gives \(Lv-v\) in the finite translation stabilizer of \(P_*\nu\). Hence \(v\) is rational because \(L-I\) is a nonsingular integer matrix. Define
\[
  D_v=\{(x,y)\in\mathbb T^2\times\mathbb T^2:dy=Px+v\},\qquad
  F(x,y)=(Lx,L^\sigma y).
\]
The compact set \(D_v\) is a translate of a closed subgroup with finitely many components. Its identity-direction component \(D^0\) is a two-dimensional torus with tangent space \(\{(x,Tx):x\in\mathbb R^2\}\). Both coordinate projections \(\pi_x,\pi_y\) restrict on each component to surjective finite toral covers (affine maps of tori with bijective differentials).

There is an initial probability on \(D_v\) whose two marginals are \(\nu\): disintegrate over the common image and use the relative product of the two conditional distributions. Choose \(n>0\) so \(L^{\sigma n}v=v\); \(F^n\) permutes the finitely many components. Increase \(n\) to fix each of them. The Cesàro averages of the initial probability under \(F^n\) stay on \(D_v\), keep both marginals, and have an invariant cluster point. At least one component has positive mass. Normalize the restriction there and denote it by \(\rho\). Its two projections are \(\nu\): they are invariant under \(L^n,L^{\sigma n}\) respectively, their convex averages are \(\nu\), and \(\nu\) is ergodic under each of these powers. This gives a **single connected component** with the correct marginals without assuming a covering is globally one-to-one.

On this component \(F^n\) is an affine toral automorphism with hyperbolic linear part conjugate over \(\mathbb R\) to \(L^n\) by the first projection. Since its linear part has no eigenvalue 1, any affine offset is removed by a toral translation (the difference from the identity is a surjective toral endomorphism). Thus this restriction is a mixing Anosov toral automorphism in translated coordinates. The usual unique-equilibrium theorem for a Hölder potential on a transitive Anosov automorphism applies. See R. Bowen, *Equilibrium States and the Ergodic Theory of Anosov Diffeomorphisms*, Lecture Notes in Mathematics 470 (1975), [Theorem 4.1](https://doi.org/10.1007/BFb0081279) (equilibrium on a basic set), and the project's weighted periodic equidistribution source verification. No uniqueness theorem for a nontransitive finite extension is being used.

For clarity, \(\nu\) maximizes the Hölder potential \(\phi_n=\sum_{j=0}^{n-1}\phi\circ L^j\) for \(L^n\): for any \(L^n\)-invariant probability, averaging its first \(n\) iterates gives an \(L\)-invariant probability, and divides its \(L^n\)-entropy and its \(\phi_n\)-integral by \(n\). This entropy calculation uses affinity on the invariant probability simplex, invariance under conjugation by \(L\), and the formula for entropy of powers. The same potential \(\phi_n\) works for \(L^{-n}\), since invariant probabilities and their entropies agree for an invertible map and its inverse. Uniqueness upstairs, rather than a separate claim about uniqueness on the base, is the key.

Pull \(\phi_n\) back on the connected component through \(\pi_x\). A finite-to-one factor of invertible measure-preserving systems does not change metric entropy: conditioned on the full base orbit one chooses at most the fixed number of initial lifts, so the relative information of a time block is bounded independent of its length. Every invariant lift of \(\nu\) through \(\pi_x\) therefore attains the base equilibrium value, and no invariant measure upstairs can exceed it. There are two such lifts: \(\rho\), and the lift with the uniform probability on every finite fiber, invariant since the dynamics maps each fiber bijectively to the next. Upstairs uniqueness makes these equal. Hence \(\rho\) is invariant under translation by every element of
\[
  K_x=D^0\cap(\{0\}\times\mathbb T^2).
\]
Projecting via \(\pi_y\) shows that \(\nu\) is invariant under \(\pi_y(K_x)\). This projection is injective on \(K_x\), hence \(K_x=0\) by the *trivial* physical stabilizer. Repeat via \(\pi_y\), using \(\phi_n\) and \(L^{\sigma n}\), to obtain \(K_y=D^0\cap(\mathbb T^2\times\{0\})=0\). Both projections from \(D^0\) are now isomorphisms of compact tori. It is the graph of some \(U\in GL_2(\mathbb Z)\), whose tangent map equals \(T\), hence \(U=T\).

The chosen component of \(D_v\) is therefore the graph \(y=Tx+s\). Its two \(\nu\)-marginals force \(\nu=(\mathrm{trans}_s)_*T_*\nu\). The published finite-Fourier integral normalizer proof excludes each nonidentity class modulo \(L^\mathbb Z\) at the literal pin; the two-time test for \(R\) is applicable because equality at \(s\) implies equality at \(Ls\) as well. This proves that equality of the two projected marginals up to any offset is impossible whenever \(T\notin L^\mathbb Z\). The argument is equally valid when the chosen denominator is nonprimitive.

The same proof gives the exact equality classification, including the
exceptional integral powers: if \(T=L^j\), then the two marginals of the
component graph make \(\nu\) invariant under translation by \(s\), hence
\(s=0\) and necessarily \(v=0\). Conversely \(T=L^j,v=0\) gives equality.
In particular, every scalar push \((dI)_*\nu\) still has trivial
translation stabilizer, although this need not follow from the
nonvanishing of just the first coordinate characters after pushing.

## 3. Mismatch implies exponential suppression of the physical sector

By compactness of the offset torus and uniqueness of Fourier coefficients, there are a finite set of \(k\) and \(\delta>0\) such that at every center \(s\) some mode satisfies \(|z_{dk}-e(-k\cdot s)z_{P^Tk}|\ge\delta\). For any \(v\) and \(0\le j<m\), use \(s=L^jv\), and use pigeonhole to select one \(k\) good at a positive proportion of times. Thin to a fixed widely spaced cyclic subset. Compare the statistic \(\operatorname{Re}\sum_j\overline{D_j}e(-k\cdot L^j z)\) for image distributions \(z=dy\) and \(z=Px+v\), where \(D_j=z_{dk}-e(-k\cdot L^jv)z_{P^Tk}\). Its two predicted centers differ by at least \(\sum_j |D_j|^2\gg m\). Frequencies \(dk,P^Tk\) are fixed; the second time list is \(\sigma j\) because \(L^jP=PL^{\sigma j}\). This uses no pair independence.

The established spaced Gibbs concentration for the physical periodic weights \(\pi_m(x)=\Lambda_m(Hx)^{-1}/Z_m\) gives opposite wrong tails \(O(e^{-cm})\). Splitting at the halfway event and using Cauchy–Schwarz bounds the Hellinger affinity between the two image distributions by \(O(e^{-cm})\). In each common fiber the numbers of \(x,y\) are bounded by \(|\det P|,d^2\), respectively. Applying Cauchy–Schwarz inside both fibers bounds the original double sum of square roots of \(\pi_m(x)\pi_m(y)\) by \(d\sqrt{|\det P|}\) times that affinity. At the literal pin the exact sector modulus bound is \(|\beta|\le C\exp(Cm/N^2)\Lambda_m^{-1/2}\), and \(Z_m=O(1)\). For sufficiently large odd \(N\) the exponent absorbs \(2Cm/N^2\), uniformly for all positive \(m\). The compactness constants need not be effective.

## 4. A fixed nonzero offset in the remaining slope class

If \(T=L^j\) and \(v\ne0\) is fixed, the exact relation is empty unless
\(L^m v=v\). In the nonempty cases \(v\) therefore ranges under \(L\)
over one fixed finite orbit avoiding zero. By the equality
classification, a finite family of Fourier modes separates the two
image centers uniformly on that finite orbit. Apply Section 3 with
that orbit in place of the whole translation torus to obtain
\(Ce^{-cm}\), now with constants allowed to depend on \(v\).
There is no uniform extension to offsets approaching zero through
long homoclinic runs.

## Scope of verification

This is an analytic project proof, not a new Lean formalization or an external referee report. Bowen's equilibrium uniqueness and the finite-fiber entropy identity are standard; the new physical conclusion uses precisely the trivial translation stabilizer, not just non-Haar or positive entropy. Without that ingredient a cover of degree greater than one can hide a finite translation stabilizer. This argument replaces a longer adelic route and completely removes that route's possible exceptional reversing coset. Ensure the cited physical spaced concentration and exact all-period modulus dependencies are accessible at the public revision before publication.
