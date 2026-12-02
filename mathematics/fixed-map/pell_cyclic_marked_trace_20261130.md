# Smooth insertions in the physical second Pell return

**Status:** analytic project proof (30 November 2026); no external referee or Lean formalization. The conclusion is a marked trace identity and a restriction on its weak spatial limits. Neither the normalized unmarked second return nor the fixed-coupling local Sine₂ law is evaluated.

**Inputs.** Use the [literal model](fixed_map_path_model.md), the [exact plane amplitude](../spectral_research/proofs/research_continuation_2026_10_20/exact_amplitude.md), the [odd comb and sector identity](../spectral_research/proofs/research_continuation_2026_10_20/odd_trace_and_algebraic_rigidity.md), the [Gaussian contour and rank-one cocycle](../spectral_research/proofs/research_continuation_2026_10_20/gaussian_cocycle_and_modulus.md), and the strict geometric pressure gap as checked in [BGS-TRACE-113](fixed_kick_uniform_trace_bound.md). The exact multiplication by one Weyl mark is inherited from [BGS-TRACE-109 and its source](inserted_trace_coboundary.md); that claim's asymptotic is for one step. The extension to a growing second Pell return, arbitrary fixed smooth marks and any fixed number of placements is the conclusion proved here.

Let \(h=(2\pi N)^{-1}\), let \(\Psi\) be the physical canonical map of \(U_N\) in the phase convention \(p=-F_q,\ P=F_Q\), and let \(\Psi H=HL\), \(L=S^{-1}\). Set \(m=2s,\ N=u_s\) with \(s\to\infty\) odd. Write \(w_m(x)=\Lambda_m(Hx)^{-1/2}\), where \(\Lambda_m\) is the unstable multiplier. Let \(\zeta_m(x)\) denote the unmarked exact stationary action factor of modulus one on \(x\in G_m=\operatorname{Fix}L^m\), with one common scalar \(\omega_{N,m}\) separated as in the original exact trace formula. The notation is chosen so that the unmarked leading trace is \(\omega_{N,m}\sum w_m\zeta_m\). For fixed smooth \(a\),
\[
 \operatorname{tr}_N({\rm Op}_N(a)U_N^m)
 =\frac{\omega_{N,m}}N\sum_{x\in G_m}w_m(x)\zeta_m(x)a(Hx)+o(1). \tag{1}
\]
More generally, fix \(r\ge1\) and fixed smooth \(a_1,\ldots,a_r\). For \(0\le j_1\le\cdots\le j_r<m\), insert them in chronological order, with marked operator
\[
 U_N^{m-j_r}{\rm Op}_N(a_r)U_N^{j_r-j_{r-1}}\cdots{\rm Op}_N(a_1)U_N^{j_1}.
\]
Its normalized trace has the same formula with \(\prod_i a_i(\Psi^{j_i}Hx)\), uniformly over the placement times. The coincident-state case follows by the fixed symbol product formula. An error bounded by \(C_r N^{-\delta_r}\prod_i\|a_i\|_{C^{D_r}}\) is available for some \(\delta_r>0,D_r<\infty\).

## 1. Exact marked edge

The unmarked plane kernel is \(C_h e^{iF(Q,q)/h}B_h(Q,q)\). For a Fourier polynomial \(a=\sum a_{kl}e^{2\pi i(kq+lp)}\), ordinary Weyl left insertion changes only its amplitude, exactly, to
\[
 B_h^a(Q,q)=\sum a_{kl}\exp\Big(2\pi i k(Q+\pi hl)
       +i[F(Q+2\pi hl,q)-F(Q,q)]/h\Big) B_h(Q+2\pi hl,q).
\]
This is the calculation in the [Round 14 inserted trace source, §§1–2](../spectral_research/proofs/research_round14_2026_10_21/signed_sum/r14_inserted_trace_and_two_copy_coboundary.md), but no use is made of a one-step stationary asymptotic. The leading amplitude is \(B_0^a(Q,q)=a(Q,F_Q(Q,q))B_0(Q,q)\). Integer deck gluing adds to the exponent only \(2\pi i(ka+lc)\) for integral coordinate/momentum shifts \(a,c\); thus the marked amplitude has the same exact deck law. The exact finite comb identity and absolutely convergent Weyl-word/Abel argument of the odd-sector trace source §§3,6–9 hold with a fixed finite number of extra finite Weyl sums; each changes the absolute coefficient mass by a finite factor only. The same bounded contour applies to this amplitude, because the phase is unchanged and the added amplitude is holomorphic on the required spatial strip. These observations justify the exact mark in each sector before taking limits.

In the Gaussian source notation, put \(u=\sqrt h\) (different from Pell \(s\)). The marked kernel \(K_u^a\) is obtained using \(B_{u^2}^a\) in (4.1). It is \(C^2\) in \(u\) through zero in trace norm, \(K_0^a=a(x_{\rm out})K_0\), and \(K_{-u}^a=R K_u^a R\) using the same reflection \(R\) as in §8. For a single mode \(v=(k,l)\), these \(C^2\) norms are bounded by \(C(1+|v|)^D\) whenever \(|u|(1+|v|)\le c\). Indeed equation (2.6) in the Round 14 source splits out the fixed real linear phase at the base point. Its contour-dependent factor grows at most as \(\exp(C|v|(|\psi(uy)|+|\psi(uy')|))\). On the straight portion this is bounded by \(\exp(C'(|y|+|y'|))\), still dominated by the Gaussian; the \(h|v|^2\) term is bounded and finitely many spatial and \(u\)-derivatives cost only polynomial factors. Saturated tails allow \(\exp(C|v|)\le\exp(C'/|u|)\), dominated by their \(\exp(-c'/u^2)\) coercivity. Apply the trace-class criterion (4.2) of the Gaussian source, including the indicated derivatives.

## 2. Rank calculation, including closely spaced marks

Set \(D_u^a(x)=K_u^a(x)-a(x_{\rm out})K_u(x)\); then \(\|D_u^a\|_1\le C_a|u|\) and \(D_{-u}^a=R D_u^aR\). Use the unmarked exact decomposition
\[
 K_u(x)=\gamma_u(x)v_u(\Psi x)\ell_u(x)+\mathcal B_u(x),\qquad
 \|\mathcal B_u\|<q=.174,\quad \inf|\gamma_u|>.999,
\]
with all mixed words zero and uniformly bounded graph vectors/functionals. A consecutive unmarked run of any positive length has operator norm at most a fixed constant times the product of the magnitudes of its \(\gamma_u\)'s, since the residual norm is \(q\) to the length and \(\inf|\gamma_u|>q\). The empty run is the identity.

Expand a fixed \(r\)-marked cyclic product using \(K^a=a(x_{\rm out})K+D^a\). Its term with no \(D\)'s gives the expected product of marks times the unmarked cyclic trace. If there is exactly one \(D\), the long unmarked run splits into rank plus residual. The rank term is the unmarked \(\Gamma_h\) times
\[
 \frac{\ell_u(x_{\rm out})D^a_u(x)v_u(x)}{\gamma_u(x)}.
\]
This scalar is even in \(u\), by reflection of all three factors and uniqueness of the normalized graph section, \(C^2\) in \(u\), and zero at 0. Hence it is \(O_a(h)\), not merely \(O_a(\sqrt h)\). The residual is \(O_a(\sqrt h\,q^{m-1})\). For two or more \(D\)'s, the product already has \(O(h)\) from two marks. Use one trace-class \(D\) to close the cycle and the above norm bound on every remaining unmarked run. Their product is \(O_r(|\Gamma_h|)\) after removing finitely many \(\gamma\)'s bounded away from zero. This argument needs no minimum time separation. The resulting orbitwise marked error is
\[
 O_{a_i,r}\!\big(h|\Gamma_h|+q^{m-1}\big).
\]
Gaussian §§8.6 and 9.5 give \(\lambda^{-m/2}\Gamma_h=w_m(1+O(mh))\) uniformly for \(mh\to0\); this is a complex relative error, not just the modulus statement. The number of sectors is \(<\lambda^m\) and \(q\sqrt\lambda<1\). The strict actual pressure gap \(P_\Psi(-\log J^u/2)<(\log\lambda)/2\) gives \(\sum w_m=O(N^{2-\delta})\) for some \(\delta>0\) in this Pell band. Divide the marked errors by \(N\), obtaining \(O_{a_i,r}(mN^{-\delta})+O_{a_i,r}((q\sqrt\lambda)^m/N)=o(1)\).

For completeness, for general smooth marks truncate Fourier at \(N^\varepsilon\), \(0<\varepsilon<1/2\). Polynomial per-mode bounds above sum against finitely weighted absolutely summable Fourier coefficients. On the true finite matrix side the tail is bounded by its absolutely summed Fourier mass using unitary products and normalized trace; on the leading orbit side multiply that tail by \(\sum w_m/N=O(N^{1-\delta})\). Any required tail power is available from fixed sufficiently high \(C^D\) norms. For a single arbitrary smooth joint observable on finitely many marked phase spaces, use the same weighted multiple Fourier truncation.

## 3. Constraints on weak signed limits, with no raw total variation assumption

For a single fixed smooth mark, \(|\operatorname{tr}_N({\rm Op}_N(a)U_N^m)|\le\|{\rm Op}_N(a)\|_{2,N}\to\|a\|_2\). Every weakly convergent subsequence therefore has an \(L^2\) density of norm at most one. Cyclicity and one-step fixed-symbol Egorov make the density invariant under the physical area-ergodic \(\Psi\), hence constant. Equivalently, uniformly over all integer \(m\), centered fixed marks have trace tending to zero by finite-time averaging, normalized HS Cauchy–Schwarz, and then the classical mean ergodic theorem. With exponentially mixing smooth observables and a sufficiently short logarithmic Egorov window, the same argument gives \(O((\log N)^{-1/2})\). Nothing here forces the constant to be zero.

For two marks at \(0,s\), there is a genuine bounded quantum proxy for the weak signed joint distribution. Let \(\Pi_N\) be the positive discrete torus coherent POVM: take the normalized periodized Gaussian of position width \(\sqrt N\) and its \(N^2\) Weyl translates with the rank-one positive projectors weighted by \(1/N\). Their sum is \(I\) by Weyl twirling. The conjugation sign gives phase-space centers \((-a/N,b/N)\) for \(T(a,b)\). Anti-Wick marks converge in operator norm to ordinary Weyl for fixed smooth symbols. For clarity, pair the finite sum assigning a mark to each coherent projector against any adjoint ordinary Weyl mode in the normalized Hilbert–Schmidt inner product. Exact Weyl conjugation turns the sum over the \(N^2\) centers into a discrete character orthogonality relation, so a fixed mark \(e^{2\pi i(kq+lp)}\) contributes just its Weyl basis vector, times the Gaussian's matrix element of the adjoint Weyl mode. That matrix element tends to one because the shift is fixed relative to position width \(\sqrt N\), and the modulation changes its phase by \(o(1)\) on that width. Fixed smooth Fourier tails are absolutely summable; the anti-Wick bound \(\|\sum a(X)\Pi_N(X)\|\le\|a\|_\infty\) follows by Cauchy–Schwarz from the positive resolution of \(I\). With \(V=U_N^s\) put
\[
 \nu_N(X,Y)=\operatorname{tr}_N(\Pi_N(X)V\Pi_N(Y)V),\quad
 \lambda_N(X,Y)=\operatorname{tr}_N(\Pi_N(X)V\Pi_N(Y)V^*).
\]
Both marginals of the positive coupling \(\lambda_N\) are the uniform phase-space grid. HS Cauchy–Schwarz gives \(|\nu_N(X,Y)|\le[\lambda_N(X,Y)\lambda_N(Y,X)]^{1/2}\). Thus \(\nu_N\) has TV at most one and both TV marginals dominated by that grid. Every limit is a finite complex symmetric joining, \(\Psi\times\Psi\)-invariant by one-step Egorov, with signed marginals \(c\,dX\). By (1) and its multi-mark version this is also the limit of the periodic signed formula on fixed smooth joint observables; there is no claimed TV bound on the raw periodic signed sum itself.

At \(\tau=0\), \(M_N^s\) is scalar and the proxy reduces asymptotically to the diagonal joining, although the graph of \((x,L^sx)\) on \(G_m\) is macroscopically dense in the product. At the physical nonzero coupling, the arithmetic identities \(x+L^sx\in\ker(L^s-I)\) and \(x-L^sx\in\ker(L^s+I)\) constrain only \(1/N\) mesh scales, not fixed smooth marks. Both \(c\,dX\,dY\) and diagonal-type invariant joinings are compatible with these abstract marked constraints. No exclusion of nonzero \(c\) follows.

## 4. The affine mark and the macroscopic-frequency boundary

For the unperturbed quadratic phase \(F_0(Q,q)=-(3Q^2-2Qq+3q^2)/8\), the multiplier for one mode \((k,l)\) above is **exactly** \(e^{2\pi i u}\), where
\[
 u=(k-3l/4)Q+(l/4)q+(kl/2-3l^2/8)/N.
\]
This is the affine part of the exact multiplier, not an additional approximation. For the literal kick add the exact residual \(N[G(Q+l/N,q)-G(Q,q)]\), where \(G=F-F_0\). The branch shift of the multiplier under an integer deck vector \((b,d)\) with \(L(b,d)=(a,c)\) is \(ka+lc\in\mathbb Z\). The [finite rational replay](../../computations/verification/pell_affine_mark_replay.py) verifies the affine identity and signs; it does not test the Gaussian trace estimate.

### Why the high homoclinic phase is not an ordinary mark

Reindexing a periodic orbit by a fixed homoclinic finite approximant introduces a high oscillatory factor \(e(NA_b)\), where the integer degree term can be aliased away but the fixed nonlinear physical phase has macroscopic semiclassical gradient. On the natural scale \(R\) of order \(N|\tau|\) for a fixed nonconstant small nonlinear phase, the exact Weyl-shift expansion only controls its Taylor correction by \(O(R^2/N)\), which need not tend to zero at fixed coupling. A scalar quadratic correction in the bare linear model is not such a control for the nonlinear phase. Bounded normalized-HS quantization of a lowpass approximation to such a symbol alone would not control its marked stationary values; at this scale the graph of the edge is altered. Exact integer Weyl deck surgery implements the reindexing but descends to a scalar on the comb, so it produces no new independent operator Gram vectors. A nontrivial high-marker dictionary would require an exact compensated canonical transform or a substantially stronger microlocal inversion. These statements are not a proof of the full second return. In particular [BGS-BGS-001](fixed_map_resolvent_frontier.md) and [BGS-TRACE-005](../open_questions.md) remain open.
