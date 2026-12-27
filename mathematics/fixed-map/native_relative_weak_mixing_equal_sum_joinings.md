# Relative weak mixing of native additive fibres and rigidity of every regular diffuse balanced joining

**Registry:** BGS-TRACE-1882. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Prospective TRACE1882, second-wave separate proof.** Let \(L\in SL_2(\mathbb Z)\) be a hyperbolic toral automorphism with irrational eigendirections, \(\lambda>1\) its spectral radius and \(H=\log\lambda\). Let \(\mu\) be a full-support Hölder Gibbs equilibrium of \(L\), with uniform sufficiently-small-radius, two-sided Gibbs Bowen-box bounds. In particular this is the literal native Gibbs probability \(\mu=h_*m\), \(hF=Lh\), at \(\tau=10^{-80}\), by the exact geometric input of TRACE1293, TRACE1307 and TRACE1819. Nothing here assumes the convolution of Gibbs measures is itself Gibbs, Haar, or absolutely continuous.

Fix \(k\ge2\), \(r\ge2\), with \(\beta=\mu^k\), additive factor \(s:(\mathbb T^2)^k\to\mathbb T^2\), \(s(y)=\sum_i y_i\), and \(\sigma=s_*\beta\). Let \(\kappa_t\) be its exact conditional laws, with \(\beta=\int\kappa_t\,d\sigma(t)\). On the equal-sum graph of \(r\) shores consider the canonical relatively independent joining
\[
  \Xi_{k,r}=\int \kappa_t^{\otimes r}\,d\sigma(t).
\]

**Theorem.** \(\Xi_{k,r}\) is ergodic for every nonzero power of the synchronous product of \(L\). Thus the additive extension \(((\mathbb T^2)^k,\beta,L^{\times k})\to(\mathbb T^2,\sigma,L)\) is relatively weakly mixing, in the precise usual sense that its two-fold relatively independent product is ergodic; all higher relatively independent powers are also ergodic. This result is valid for arbitrary fixed \(k,r\), not only the native small deficit. In particular the atomless diffuse joining of TRACE1293/1812 is an ergodic joining, not an unexplained mixture of invariant components.

**Regular joining consequence.** For any probability \(J\) on the same equal-sum graph invariant under a fixed nonzero common clock power, its Lebesgue decomposition relative to \(\Xi_{k,r}\) must be of the form
\[
 J=c\Xi_{k,r}+J_{\rm sing},\qquad 0\le c\le1,\quad J_{\rm sing}\perp\Xi_{k,r}.
\]
Indeed invariance of both measures makes the two decomposition terms invariant, by uniqueness; the density of the absolutely continuous term is an invariant \(L^1\) function and therefore constant. This holds irrespective of the one-shore marginals; if they equal the native products, the canonical term does too. Consequently any such joining absolutely continuous relative to the canonical conditional-independent reference is *exactly* that reference, even if its density is unbounded, or only measurable. If each conditional joining over \(t\) has any density with respect to \(\kappa_t^{\otimes r}\) for \(\sigma\)-almost every \(t\), and the factor law is \(\sigma\), this criterion applies by disintegration. It also follows that any invariant \(J\) with the right full shore marginals whose conditional mutual information relative to that reference is finite is precisely \(\Xi_{k,r}\). All noncanonical invariant ergodic joinings must be singular to the diffuse reference. No arbitrary joining classification or tensor-gap estimate is asserted.

## 1. Stable–unstable global product class of the periodic lift (direct Gibbs proof)

Write a real vector in fixed eigen-coordinates \((u,v)\in\mathbb R^2\), stable first, unstable second. Let \(\Gamma\subset\mathbb R^2\) be the image of the integer lattice in these coordinates and \(p:\mathbb R^2\to\mathbb R^2/\Gamma\) its quotient. Let \(\widetilde\mu\) denote the periodic locally finite lift of \(\mu\) (pull back in injective local charts, counting every translate once). Its restriction to every bounded rectangle of positive side lengths belongs to the measure class of the product of its two restricted coordinate marginals.

Here is a direct proof from the stated two-sided Gibbs input. For rectangular cells of comparable side lengths \(\lambda^{-n}\), the two-sided Gibbs boxes at the central point are comparable by fixed inner and outer radii. Thus the cell mass satisfies
\[
  \widetilde\mu(\text{cell})\asymp
    \exp\left[\sum_{j=-n}^n\psi(L^j p(u,v))-(2n+1)P(\psi)\right] .          \tag{1}
\]
Small Gibbs boxes in a linear cat are exact adapted squares of radius a fixed constant times \(\lambda^{-n}\): small lifts remain consistent by the lattice injectivity radius, and both endpoint constraints give the two widths. Different fixed small comparison radii change only the multiplicative constant. When a cell is larger by a fixed factor one can shift the common index \(n\) by a fixed integer; the extra terms are uniformly bounded. All constants in (1) can depend on the fixed rectangle, not on \(n\) or the particular cell.

Fix a bounded rectangle \(I\times J\), with fixed internal basepoint \((u_0,v_0)\). For \(j\ge0\), replacing \(u\) by \(u_0\) changes the toral distance at time \(j\) by \(O_I(\lambda^{-j})\). For \(j<0\), replacing \(v\) by \(v_0\) changes it by \(O_J(\lambda^{-|j|})\). Hölder continuity of \(\psi\) gives a uniformly summable error independent of \(n\). Hence the exponential on the right of (1) is comparable to the separated product
\[
  a_n(u)b_n(v),\quad
  a_n(u)=\exp\!\sum_{j=-n}^{-1}[\psi(L^j p(u,v_0))-P(\psi)],\quad
  b_n(v)=\exp\!\sum_{j=0}^{n}[\psi(L^j p(u_0,v))-P(\psi)] .
\]
This only bounds a measure class, not an exact product formula or an equality of densities.

Partition \(I,J\) into interval cells with lengths comparable to \(\lambda^{-n}\), e.g. equal lengths and the nearest integer count. A stable or unstable finite line segment has \(\widetilde\mu\)-mass zero: a positive mass segment would contract under one direction of the clock to sets of diameters tending to zero and the same positive mass in \(\mu\), giving a point atom by compactness, whereas the mixing full-support Gibbs probability is non-atomic. Thus cell boundaries are harmless. For the normalized rectangle restriction \(\omega\), its cell weights \(w_{ij}\) obey \(C^{-1}a_i b_j\le w_{ij}\le C a_i b_j\), after a common normalization adjustment. Summation over rows, columns and all cells gives, with a possibly larger constant independent of \(n\),
\[
 C'^{-1}w_{i*}w_{*j}\le w_{ij}\le C'w_{i*}w_{*j}.
\]
For unions of cells the corresponding comparison with the product of the fixed marginals follows by summing. The mesh tends to zero; apply the inequalities to continuous nonnegative test functions by uniform approximation with cell-constant functions. Regularity of finite Borel measures then gives comparison on all Borel sets. This proves the claimed rectangle product class with no invocation of a Gibbs product theorem for the additive factor.

Choose a finite probability \(\bar\mu\) on \(\mathbb R^2\) equivalent to \(\widetilde\mu\), for example after multiplying by a strictly positive fast-decaying weight and normalizing. Its coordinate marginals \(\rho_s,\rho_u\) are probabilities. On each centered finite rectangle \(I_m\times J_m=[-m,m]^2\), a zero set of the restricted stable marginal remains zero after expanding \(J_m\) to \(J_M\), \(M\ge m\): apply the larger rectangle product class, since its \(J_m\) marginal has positive mass by full support. Then let \(M\to\infty\). The converse is immediate, and similarly for the unstable marginal. It follows that \(\bar\mu\), \(\widetilde\mu\) and
\[
   \rho:=\rho_s\otimes \rho_u
\]
all have the same global measure class on \(\mathbb R^2\). Both \(\rho_s,\rho_u\) have full support. In particular \(\rho\) is quasi-invariant under each translation by a lattice vector, with no bound on its derivative needed: \(\widetilde\mu\) is periodic, and \(\rho\) equivalent to it. Its pushforward \(p_*\rho\) is equivalent to \(\mu\), although it need not equal it. This change serves only to prove a measure-class property.

## 2. Passing exact relative products from real sums to the torus

Let \(\widetilde\beta=\rho^{\otimes k}\) on \(E=(\mathbb R^2)^k\), an actual probability product. Use the real sum \(S:E\to\mathbb R^2\), \(\widetilde\sigma=S_*\widetilde\beta\), with conditional laws \(\widetilde\kappa_x\). Since the stable and unstable coordinates of \(\rho\) are independent, their product disintegration is a version of the exact real-sum disintegration: for \(x=(x_s,x_u)\),
\[
   \widetilde\kappa_{(x_s,x_u)}
      = \widetilde\kappa^s_{x_s}\otimes\widetilde\kappa^u_{x_u}
\]
after grouping coordinate axes; test on measurable product sets and factor sets and use uniqueness. Also \(\widetilde\sigma=\widetilde\sigma_s\otimes\widetilde\sigma_u\). Thus the real relatively independent probability
\[
  \widetilde\Xi=\int\widetilde\kappa_x^{\otimes r}\,d\widetilde\sigma(x)
\]
has exactly independent stable and unstable groups, with some probabilities on the separate real equal-sum spaces, by Fubini.

We must show that its projection to the torus has the same measure class as \(\Xi_{k,r}\), even though conditioning on real sum is finer than conditioning on torus sum. For each \(\gamma\in\Gamma\), the map \(R_\gamma:E\to E\) adds \(\gamma\) to the first coordinate alone. It is quasi-invariant for \(\widetilde\beta\) and satisfies \(S R_\gamma=S+\gamma,\ p^{\times k} R_\gamma=p^{\times k}\). Thus \(\widetilde\sigma\) is quasi-invariant under \(\Gamma\). Uniqueness of disintegration, applied to mutually absolutely continuous probabilities, implies that for \(\widetilde\sigma\)-a.e. \(x\), the translated conditional \((R_\gamma)_*\widetilde\kappa_x\) is equivalent to \(\widetilde\kappa_{x+\gamma}\). To justify that measure-class version, the conditional Radon–Nikodym derivative under the same factor is the full positive Radon–Nikodym derivative normalized by its positive conditional mean; translating the factor similarly just changes the base conditional labels. Intersect the exceptional sets over this countable lattice, using base quasi-invariance.

Choose a half-open Borel fundamental parallelogram \(D\) for \(\Gamma\), identifying every sum on the torus with its unique representative \(x(t)\in D\). Let \(\sigma'= (pS)_*\widetilde\beta\). Each branch \(x(t)+\gamma\) in the real-sum law, restricted to \(D+\gamma\) and then projected to the torus, gives a finite measure \(\sigma'_\gamma\) equivalent to every other branch by quasi-invariance; their sum is \(\sigma'\). Hence each branch weight \(w_\gamma=d\sigma'_\gamma/d\sigma'\) is strictly positive a.e. and \(\sum_\gamma w_\gamma=1\). Given torus sum \(t\), the conditional law of the projected shore is the countable mixture
\[
 K_t=\sum_\gamma w_\gamma(t)\, (p^{\times k})_*\widetilde\kappa_{x(t)+\gamma}.
\]
The pushforward measures in this mixture are all equivalent for almost every \(t\), by the translated-conditional equivalence and \(p^{\times k}R_\gamma=p^{\times k}\). Each consequently has the same class as \(K_t\). The measure \((p^{\times k})_*\widetilde\beta\) is equivalent to \(\beta=\mu^k\), so its factor \(\sigma'\) equivalent to \(\sigma\), and \(K_t\) equivalent to \(\kappa_t\) a.e. by the same conditional Radon–Nikodym argument. Finite products preserve equivalence.

The projection of \(\widetilde\Xi\) has conditional law over \(t\) given by mixing the products of the projected real-sum branches, with the *same* branch weight in all shores, \(\sum_\gamma w_\gamma(t)[(p^{\times k})_*\widetilde\kappa_{x(t)+\gamma}]^{\otimes r}\). Every product in this mixture is equivalent to \(\kappa_t^{\otimes r}\), so its mixture is equivalent too. Its base law is \(\sigma'\sim\sigma\). This proves global projection equivalence with \(\Xi_{k,r}\). No assertion that the two measures are equal is needed; in fact ignoring this distinction or ignoring distinct winding branches would invalidate a proof based solely on real-sum conditioning.

## 3. Global Hopf–Fubini for every clock power

The canonical \(\Xi_{k,r}\) is invariant under the synchronous \(L\) by conditional equivariance of the disintegration (the sum map intertwines the clock). Fix any nonzero clock power \(A=L^{\times kr\,q}\), \(q\in\mathbb Z\setminus\{0\}\); reverse the names of the stable and unstable real coordinates if \(q<0\). For a real continuous test \(f\) on the compact torus graph, Birkhoff forward and backward averages along \(A\) exist and agree \(\Xi_{k,r}\)-a.e. (they are the conditional expectation on the invariant sigma algebra). Pull this full-measure set back to the real equal-sum graph; it has full \(\widetilde\Xi\)-measure by §2. By the exact stable/unstable product structure of \(\widetilde\Xi\), Fubini now applies.

For any two points in this pulled-back full-measure set with identical unstable coordinate array, all forward distances between their projections tend to zero: their real difference lies in the contracting product stable space. Uniform continuity of \(f\) makes their forward Birkhoff limits equal. Thus the pulled-back limit is a function only of the unstable coordinate array almost everywhere. Backward comparison analogously makes it a function only of the stable coordinate array. Since these two real groups have product law \(\widetilde\Xi\), the common function is constant almost everywhere. This means the Birkhoff limit of every continuous \(f\) is constant \(\Xi_{k,r}\)-a.e.; density in \(L^1\), or integration against an invariant indicator, proves ergodicity. The argument works independently for all nonzero powers and fixed finite numbers of shores.

**Scientific boundary.** This does not claim that \(\kappa_t\), the singular convolution, or the joining has a Hölder density relative to Haar, nor does it invoke a general rigidity theorem for arbitrary invariant measures of a rank-one Cartan action. It identifies exactly the invariant class that is absolutely continuous relative to the actual equal-sum Gibbs disintegration, while previous TRACE1812 realizes its diffuse measure by genuine almost-common-clock and fixed-holonomy Choi states. A different diffuse joining with singular conditional coupling can still be invariant; the theorem does not force any quantum near-mode into the absolutely continuous class. No conclusion concerning the full tensor gap, the pinned scalar variance, or Sine\(_2\).
