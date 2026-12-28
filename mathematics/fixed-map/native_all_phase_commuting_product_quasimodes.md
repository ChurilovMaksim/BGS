# An exact commuting character basis of actual qualitative near-modes in every phase

**Registry:** BGS-TRACE-1852. Scoped proof with independent mathematical review; finite controls and Lean kernels are separate; mandatory exact-head checks remain pending.

**Native product quasimodes at all phases.** This is a separate structural consequence of the actual tracial moving-basis construction. In every fixed balanced degree \(k\), every unit temporal phase admits almost \(N^k/b(N)\) mutually orthogonal *products of one-body unitary operators* in the genuine Haar complement, with exact maximally mixed outgoing and incoming densities, uniformly small qualitative defects for the native temporal operator and all fixed collective winding tests, and limiting physical Husimi law the **ordinary direct pairing** of \(k\) independent area points. Here \(b(N)\to\infty\) can be arbitrarily slow; the residual is only \(o(1)\), with no asserted relative rate. In degree two this yields an actual, large broad-complementary subspace with uniformly small singular residual at the specified phase. The construction provides no algebraic eigenvalues for the hard compression and no quantitative counterexample to the fixed-rank inverse-logarithmic joint gap of TRACE-1813.

## 1. Divisible cycles and an exact abelian algebra on the physical Hilbert space

All data are native: \(N=41^n\), \(\tau=10^{-80}\), the one-body \(U_N\), actual fixed winding operators \(W_{v,N}\), and normalized Hilbert--Schmidt norm \(\|A\|_{2,N}=N^{-1/2}\|A\|_{\rm HS}\). Write \(e(t)=\exp(2\pi i t)\). In the preceding moving-monomial proof, choose successive finite tower heights \(h=41^j\), with \(j\to\infty\) so slowly that on the selected stage \(j\le n\), \(h\le\sqrt N\), and \(h\le b(N)\). These requirements can all be met by delaying the finite stage threshold. Thus \(h\mid N\). The good positions in the TRACE-1442 construction are a union of disjoint cycles of length \(h\), covering \(N-o(N)\) sites. The remaining number of positions is also a multiple of \(h\); group them arbitrarily into further length-\(h\) cycles. Switching the arbitrary permutation on only these \(o(N)\) exceptional inputs changes normalized Hilbert--Schmidt error by \(o(1)\). Hence, in the *same* basis realizing the tracial anti-Wick diagonal sampling,
\[
 {\cal B}_N=\{e_{r,i}:r\in\mathbb Z/J,\ i\in\mathbb Z/h\},\quad
 J=N/h,\quad M_N e_{r,i}=e_{r,i+1},
\]
\[
 \|U_N-M_N\|_{2,N}\to0,\qquad
 \|\operatorname{AW}_N(f)-D_N(f)\|_{2,N}\to0
                  \quad\text{for every fixed } f\in C(\mathbb T^2).
                                                                  \tag{1}
\]
Here \(D_N(f)e_{r,i}=f(x_{r,i})e_{r,i}\) in the previously constructed sampled labels, which remain equidistributed in physical area. For every fixed \(v\), the native \(W_{v,N}\) is \(o(1)\) in normalized Hilbert--Schmidt norm from the diagonal *unitary* \(D_N(e(v\cdot g))\). No uniformity in growing physical windings follows.

For \(u\in\mathbb Z/J,\ a\in\mathbb Z/h\), define actual one-body unitaries
\[
 A_{u,a}e_{r,i}=e(ur/J+ai/h)e_{r,i}.                              \tag{2}
\]
This is an exactly commuting family, closed under multiplication and adjoint, and an orthonormal basis of the diagonal algebra in the normalized Hilbert--Schmidt inner product. With \(C_N e_{r,i}=e_{r+1,i}\),
\[
 M_N A_{u,a}M_N^*=e(-a/h)A_{u,a},\qquad
 C_N A_{u,a}C_N^*=e(-u/J)A_{u,a}.
\]
The column relabeling \(C_N\) is merely a one-particle unitary testing Haar orthogonality; it need not approximate any native observable. For any one-body unitary \(A\), \(\|\operatorname{Ad}(U)A-\operatorname{Ad}(M)A\|_{2,N}\le2\|U-M\|_{2,N}\), by two-factor telescoping and unitary invariance. Applying this also with the diagonal winding proxy yields
\[
 \sup_{u,a}\|\operatorname{Ad}(U_N)A_{u,a}-e(-a/h)A_{u,a}\|_{2,N}=o(1),\qquad
 \sup_{u,a}\|\operatorname{Ad}(W_{v,N})A_{u,a}-A_{u,a}\|_{2,N}=o_v(1).
                                                                  \tag{3}
\]
This uniformity over the **entire moving character algebra basis** is a consequence of unitarity, not of Egorov at moving Fourier frequencies. The characters in (2) are abstract basis labels, not physical Fourier harmonics.

## 2. Exact product cardinality, exact Haar orthogonality and paired Husimi laws

Fix \(k\ge1\). Given \(t\in\mathbb Z/h\), take
\[
 V_{\boldsymbol u,\boldsymbol a}=
     A_{u_1,a_1}\otimes\cdots\otimes A_{u_k,a_k},\qquad
      \sum a_j=t\pmod h,\qquad \sum u_j\ne0\pmod J .
\]
They are mutually orthogonal unitaries on \(H_N^{\otimes k}\) in its normalized Hilbert--Schmidt inner product. Under conjugation by \(C_N^{\otimes k}\) each has a phase unequal to one. The Haar-fixed subspace consists of universal collective invariant vectors, so every such \(V\) is **exactly Haar-orthogonal**, without assuming any spectral gap or counting independent permutation constraints. There are exactly
\[
          L_N=h^{k-1}(J^k-J^{k-1})=N^k/h-N^{k-1}                  \tag{4}
\]
choices: fixing all but the last date character determines its value, and for each choice of the first \(k-1\) column characters exactly one last column character is excluded. Thus \(L_N=(N^k/h)(1-h/N)\). These are the choices
in each phase slice. Their normalized vectorizations \(X_V=N^{-k/2}\operatorname{vec}(V)\) are orthonormal. Every such vector is a tensor product of \(k\) unit vectors in the paired one-body operator spaces; in degree two its operator-Schmidt rank across the **direct** pair grouping is exactly one. Its reduced outgoing \(k\)-leg density and incoming \(k\)-leg density are both exactly \(I/N^k\) because \(V\) is unitary; in particular each one-leg and each same-sign marginal is exactly flat. Opposite-sign pair marginals are not thereby maximally mixed; in fact direct pair factors are pure.

Equation (3), tensor telescoping at fixed \(k\), and multiplication of the temporal phases give uniform residual \(o(1)\) at \(e(-t/h)\) for \(Q_k=\operatorname{Ad}(U_N^{\otimes k})\), and \(o_v(1)\) at phase one for \(\mathscr R_k(W_{v,N})\), for each fixed winding. For any specified sequence of unit phases \(\zeta_N\) take the nearest \(h\)-th root \(e(-t/h)\), changing the residual by at most \(\pi/h=o(1)\). All dimensional and error bounds are uniform over that phase choice.

For each of these vectors the genuine physical Husimi measures converge, *uniformly in the selected characters*, to
\[
  (x_1,\ldots,x_k\longmapsto
     (x_1,x_1,\ldots,x_k,x_k))_*(m^{\otimes k})                      \tag{5}
\]
in the interleaved outgoing/incoming physical ordering, for every fixed continuous test. For a fixed product of one-leg symbols, replace the actual anti-Wick operator in each leg by its diagonal sampling proxy. Its norm error on \(X_V\) is bounded by the normalized Hilbert--Schmidt error in (1), times the product of the other sup norms, because the single reduced density is \(I/N\) and other-leg factors commute past the tested error. For a conjugate factor one conjugates the proxy of the conjugate physical test; its scalar equals the original test value. The resulting exact expectation is the uniform average over all \(k\)-tuples of basis positions of the product evaluated on their repeated pair labels. Indeed \(V\) is diagonal of *unit modulus* so its phases cancel in this expectation. This average factors into one-site empirical averages. By (1) the limit is (5); use norm-one positivity and uniform approximation by finite sums of products for a general fixed test. No assumptions on the individual labels' smoothness are made. This measure is supported on the direct pairing and gives independent area to its \(k\) distinct shores almost surely. It differs both from the all-legs coincident collision template in the preceding paper and from the four-distinct TRACE-1812 joining.

## 3. From individually controlled exact products to a large uniformly controlled true subspace

Let \(E_N\) project onto the span of the \(L_N\) character products in a chosen phase slice. The uniform estimates for the *members of its orthonormal basis* give normalized trace, not immediately operator norm, bounds on \(E_N\). Here is the missing step. Fix a finite family of physical windings (in particular the two primitive anchors). On that span consider the positive form
\[
 {\cal S}_N=E_N\left[(Q_k-\zeta_N)^*(Q_k-\zeta_N)+
      \sum_v(\mathscr R_k(W_{v,N})-I)^*(\mathscr R_k(W_{v,N})-I)
        +{\cal H}_N\right]E_N.
\]
At \(k=2\) take \({\cal H}_N=I-P\), for the literal fixed true broad physical total-label aperture of TRACE-1603; at other degrees set \({\cal H}_N=0\). By (5), the physical signed total is strictly inside a fixed inner aperture on the whole limiting pairing locus. The exact Weyl-label/Husimi ambiguity inequality of TRACE-1812 §7 implies
\(\sup_V\|(I-P)X_V\|\to0\): true outside labels are sampled inside the smaller aperture with probability \(O_\tau(N^{-1})\), while the Husimi probability outside that inner aperture vanishes uniformly by a fixed continuous majorant. In particular this implication is not an unsupported identification of sharp operators with their classical indicators.

The trace of \({\cal S}_N\) on the displayed orthonormal basis is at most \(e_N L_N\) with \(e_N=o(1)\), uniformly in \(t\) and \(\zeta_N\). Choose any \(u_N\to0\) with \(e_N/u_N\to0\), for example \(u_N=\sqrt{e_N}+1/\log(2N)\). At most \(L_N e_N/u_N=o(L_N)\) eigenvalues of this **positive form** exceed \(u_N\). Take the low spectral subspace \(F_N\subset\operatorname{ran}E_N\) on the restricted space, not the ambient zero extension of \({\cal S}_N\). It therefore has dimension at least \((1-o(1))L_N\), lies in the exact Haar complement, and has, *uniformly on all unit vectors*, each displayed residual at most \(\sqrt{u_N}=o(1)\). When \(k=2\), the same is true of \(\|(I-P)w\|\) because \(I-P\) is an orthogonal projector. If desired the subspace's estimates may hold simultaneously along a slowly increasing exhaustion of all fixed windings by further diagonal choice: at every finite stage use only a fixed finite sum and a sufficiently late threshold. No assertion about a prescribed growing-winding range is needed here.

In degree two \(P\) fixes both Haar permutation lines, so its image of \(F_N\) is still Haar-orthogonal. The restriction of \(P\) to \(F_N\) is an injective \(o(1)\) perturbation of inclusion; its polar isometry differs from inclusion by \(o(1)\) in operator norm. For a unit vector \(w\in F_N\), \(\|(D-\zeta_N)Pw\|\le\|(Q_2-\zeta_N)w\|+\|(I-P)w\|\), and \(\|Pw\|^2=1-\|(I-P)w\|^2\). Therefore on \(P F_N\) the genuine compressed operator \(D=P Q_2 P\) satisfies
\[
     \|(D-\zeta_N)|_{P F_N}\|=o(1),\qquad
     \dim(P F_N)\ge(1-o(1))(N^2/h-N).                              \tag{6}
\]
Consequently one has a true pseudospectral subspace at **every** prescribed phase of size at least \((1-o(1))N^2/b(N)\) when \(b(N)\to\infty,\ b(N)\le\sqrt N\); for arbitrary larger prescribed costs one can use \(\min(b(N),\sqrt N)\), which gives the same or a stronger lower bound. Its special feature is the origin from exact product, fully marginal-flat, direct-paired unitaries. The original \(X_V\) enjoy the exact finite rank-one and flatness assertions; projecting a vector to \(F_N\) or the hard range need not preserve exact product form, mutual orthogonality of individually projected \(X_V\), or flatness of arbitrary superpositions. Conversely the norm control for *all* vectors is asserted on \(F_N\) and \(P F_N\), not on the entire original span by incorrectly summing basis errors.

One can retain both approximate features for a large basis subset if needed: the mean squared distance of the original orthonormal \(X_V\) to \(F_N\) is \((L_N-\dim F_N)/L_N=o(1)\). Markov's inequality gives a fraction \(1-o(1)\) of the original exact products at \(o(1)\) distance from the *same* uniformly controlled subspace. This does not claim that their individual orthogonal projections form an orthonormal basis of that subspace.

**Interpretation and provenance.** This rules out deducing Haar norm closeness from qualitative temporal and fixed-anchor residuals, support on a macroscopic true pairing, even exact flat complete same-sign marginals and a *product* operator ansatz. It rules this out simultaneously in all phases and at the indicated multiplicity for the native system. The time exponent in existing fixed-Schmidt coercivity theorems (TRACE-1813 and companions) is not contradicted: our \(o(1)\) can be arbitrarily slow, and (6) concerns singular residuals and not eigenvalues. The actual inputs are TRACE-1442's pre-routing one-particle levels; the fixed one-body winding character in TRACE-1293/1812; the true degree-two broad aperture and its ambiguity bridge in TRACE-1603/1812. The discrete commuting character group, exact product count, uniform Husimi law, and positive-form trace truncation are the added steps. No Sine law or unmonitored form factor follows.
