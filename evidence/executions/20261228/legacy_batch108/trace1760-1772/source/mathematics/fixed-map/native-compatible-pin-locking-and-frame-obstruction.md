# Pin locking at a true compatible mesh, and a complete-channel non-identifiability obstruction

**Registry:** BGS-TRACE-1760. Scoped proof with independent mathematical review; finite controls and Lean kernels are separate; mandatory exact-head checks remain pending.

**Independent obstruction/bridge analysis.** The conditional Haar-2 results at weak dimensionless coupling are not pinned results. This note gives an exact deterministic outer-word reduction at the actual compatible grid, a nonrecurrence local complete-channel obstruction at **every clock**, and a finite-band analytic deck-covariant comparator showing why conditional channels alone cannot determine a given pin. The local estimates apply to the literal physical family at any real coupling in their stated quantitative form. The analytic surgery comparator is expressly nonnative. This is not a refutation of BGS.

## 1. Exact two-ended local pin locking, without a recurrence assumption

Use the full-cover physical returns
\[
 B_m(x)=B(x)B(Rx)\cdots B(R^{m-1}x),\quad B(x)=e^{i\beta A(x)}M_N,\quad
 x\in\mathcal F_h=\{x:(R^m-I)x=h/N\},
\]
and multiply by the same fixed closing \(W_{Jh}\) on this fibre. The score is the unchanged actual finite trigonometric Weyl table, so it has a uniform real-torus Lipschitz bound in operator norm:
\[
    \|A(x)-A(y)\|\le C_A\min(1,d_\infty(x,y))
\]
after increasing the constant (the torus distance is always bounded; periodicity gives the estimate even across a seam). The real kick exponents are Hermitian. Duhamel and unitarity at each time therefore give
\(\|B(x)-B(y)\|\le|\beta|\|A(x)-A(y)\|\), with the fixed bare metaplectic retained. The bound also holds when \(\beta\) is not small; it is useful when the stated accumulated error is small.

Pick any actual reference \(x_*\in\mathcal F_h\), including the exact pin \(h=0,x_*=0\). Compare \(x\in\mathcal F_h\) to \(x_*\) with
\[
             d_\infty(x,x_*)\le \kappa\lambda^{-m/2},\qquad \kappa\ge1 .
\]
The difference \(u=x-x_*\) is an actual point of \(\operatorname{Fix}R^m\) (even if neither individual x has period m, because they share h). Hyperbolic powers in the fixed real eigenframe satisfy \(\|R^{\pm j}\|\le C_R\lambda^{|j|}\). At every date \(0\le j<m\),
\[
 d_\infty(R^j x,R^j x_*)
       \le \min(1,C_R\kappa\lambda^{-m/2+\min(j,m-j)}) .
\]
The forward estimate uses the original difference; the backward estimate uses \(R^m u=u\) on the torus. This is exact even across wrap seams. Summing the geometrically decreasing tails on both sides of the midpoint gives
\[
 \sum_{j=0}^{m-1}d_\infty(R^j x,R^j x_*)
                   \le C(1+\log\kappa)
\]
uniformly in m (if \(\log\kappa\) exceeds a constant multiple of m the trivial sum suffices). Real-time product telescoping of genuine unitaries now yields
\[
 \boxed{
 \|B_m(x)W_{Jh}-B_m(x_*)W_{Jh}\|
             \le C|\beta|(1+\log\kappa).
 }\tag{1}
\]
No derivative growth through a long nonautonomous quantum product was estimated by its worst forward expansion; the closure of the **difference** is what makes the two-ended bound. No recurrences of the reference unitary or large eigenphase degeneracies are assumed.

There is also a genuine middle-word reduction, stronger than (1) at large \(\kappa\). Let \(u_0=\lfloor m/2\rfloor\) and select integer \(b\in[0,u_0]\). Keep exactly the ordinary factors at dates \(u_0-b,\ldots,u_0+b-1\) (one more site if necessary for odd m, which is immaterial here). Replace each earlier and later factor by the corresponding factor along the *reference* orbit. On the replaced parts, the sum of distances is at most \(C\kappa\lambda^{-b}\) by the same geometric series, including odd m. Thus if \(P_{\rm left},P_{\rm right}\) are the exact fixed outer reference words in physical order, and \(C_x\) is the true retained middle word (of length at most \(2b+1\)),
\[
 \boxed{
 B_m(x)W_{Jh}=P_{\rm left}\,C_x\,P_{\rm right}W_{Jh}
                         +E_x,\quad \|E_x\|\le C|\beta|\kappa\lambda^{-b}.
 }\tag{2}
\]
If the chosen b saturates the half-length, take the whole word and zero error. In particular at the exact pin these outer words are powers of the literal matrix \(U_N\). This is an exact deterministic reduction of the variation in mesh neighborhoods, **not** replacement of the middle product by independent kicks.

For the balanced degree-r representation \(\mathscr R_r(V)=\operatorname{Ad}(V^{\otimes r})\), the operator norm distance on normalized HS is at most \(2r\|V-W\|\) when V,W are unitary (two elementary tensor telescopes). Let \(\mathfrak M^{(r)}_{\rm loc}\) be any positive weighted average, weights adding to one, over this subset of the actual deck fibre. Let \(\Pi_r\) be the Haar projection onto place permutations. For N≥2 its complement is nonempty and \(\mathscr R_r(B_m(x_*)W_{Jh})\) is unitary there, so
\[
       \|\mathfrak M^{(r)}_{\rm loc}-\Pi_r\|_{2\to2}
                  \ge 1-Cr|\beta|(1+\log\kappa).
\tag{3}
\]
This holds at **every** clock m and reference x*, even when the pinned trace happens to be small or the pinned spectrum has perfect microscopic spacings. In particular at \(m\asymp N,\ \beta=N^{-a}\), \(a>0\), every polynomial-mesh window \(\kappa\le N^A\) in the actual closing deck (not merely a finite set of explicitly chosen orbit directions) remains op-distance at least \(1-o(1)\) from Haar. More generally \(|\beta|\log(2+\kappa)\to0\) is sufficient for pin locking. Taking a bounded number of twists is not essential; these windows may already contain polynomially many points.

The complete conditional operator in (2) also factors, up to \(Cr|\beta|\kappa\lambda^{-b}\) error in 2→2, as the positive average of actual middle-word representations multiplied on left and right by two fixed unitary representations. Haar projection is invariant on both sides under these fixed factors. Hence the Haar-distance of the local conditioned moment is, up to the stated error, exactly the Haar-distance of this central subword's averaged channel. **All long fixed outer pin factors disappear from this mixing distance.** This is a geometric explanation of why improving a conditional Haar-channel estimate does not by itself reveal the spectrum of the long fixed pin word. Any proof of Haar for these neighborhoods must control the genuinely changing middle excursion; the transfer estimates from F6–F10 and the stronger triangular weak corridor cannot be specialized by shrinking the neighborhoods into (3)'s range.

The deck-fibre coordinate in this proof is x on the N-cover with fixed h; a ball of radius \(\kappa\lambda^{-m/2}\) there maps to a ball of at most \(N\kappa\lambda^{-m/2}\) in the original compatible characteristic coordinate \(Nx\). No identification of all original twists in that ball with one h fibre is made. For the zero characteristic choose its actual zero-deck representative.

## 2. A sharp universal sample-count lower bound for complete balanced moments

Let \(V_i\) be any collection of actual returns in any chosen compatible set, including a deck-restricted local neighborhood; let \(p_i>0,\sum_i p_i=1\) be normalized weights. For \(r\le N\), define \(\Phi=\sum_i p_i\mathscr R_r(V_i)\) and let \(\Pi_r\) be the Haar moment projector, rank \(r!\) by Schur–Weyl duality. Every representation fixes the invariant subspace on both sides. Taking the unnormalized Hilbert–Schmidt norm of the **superoperator**, exact trace factorization gives
\[
 \|\Phi-\Pi_r\|_{\rm HS}^2
  =\sum_{i,j}p_i p_j |\operatorname{Tr}(V_i^*V_j)|^{2r}-r!
  \ \ge N^{2r}\sum_i p_i^2-r!.
\tag{4}
\]
The diagonal lower bound uses the **nonnegative** full sum, no recurrence, phase average, or independence. In particular if \(K_{\rm eff}=(\sum_i p_i^2)^{-1}\), complete trace-norm convergence \(\|\Phi-\Pi_r\|_1=o(1)\) requires
\[
                     K_{\rm eff}\ge\frac{N^{2r}}{r!+o(1)} .
\]
The necessity is exact for any family of matrices. In particular a degree-two trace-norm Haar comparison needs \(\gtrsim N^4\) sample twists of comparable weights; a single pin is always at superoperator HS distance \(\sqrt{N^4-2}\) from Haar. It is meaningless to demand a one-matrix conjugation channel itself converge to the Haar projection. The scalar contraction \(|\operatorname{Tr}U_N^m|^2\) is a different observable and may converge in suitable clock tests despite this operator obstruction.

For compatible grids, the fixed cat's mesh separation \(\gtrsim\lambda^{-m/2}\) uniformly follows from the quadratic determinant argument of TRACE571 (or the explicit fixed-shape reciprocal lattice in the shadow-union theorem); each deck fibre is a translate of that grid. Thus an x-ball of radius \(\kappa\lambda^{-m/2}\) contains at most \(C(1+\kappa)^2\) points. Formula (4) shows that uniform **complete trace-norm** Haar-r in such a ball requires \(\kappa\gtrsim N^r\); at r=2 this is at least N² mesh factors. This is an all-clock rank/frame-potential obstruction, distinct from TRACE571's stronger necessary unbounded moment conditions along arbitrarily late **recurrence** clocks. Formula (3) gives an additional lower resolution constraint: in weak phase, to even approach Haar in op norm in these neighborhoods, one needs \(\log(2+\kappa)\gtrsim1/|\beta|\). Neither sample-size lower bound by itself is sufficient for Haar mixing.

These are standard finite frame-potential principles applied to the precise genuine compatible sample space. Credit [Gross, Audenaert and Eisert, Evenly distributed unitaries: on the structure of unitary designs](https://arxiv.org/abs/quant-ph/0611002) and [Roberts and Yoshida, Chaos and complexity by design](https://arxiv.org/abs/1610.04903); the latter explicitly develops the Hilbert–Schmidt comparison via frame potential. Do not claim new universal finite-dimensional design bounds. Their contribution here is the clock-uniform application and combination with (1)–(2).

## 3. Analytic deck-covariant finite-band comparator (not the literal symbol)

This section proves a stronger non-identifiability statement for any inference relying solely on conditional moment estimates, even exact cover covariance and analyticity at each finite N. It is **not** asserted to be in the fixed trigonometric native score class. Fix N, any finite nonempty positive clock set \(\mathcal I_N\) (e.g. the complete canonical Heisenberg band), one actual analytic unitary-valued cocycle \(B(x)\) with the native deck covariance, and an arbitrary unitary \(V_*\) to be its desired new pin. For every fixed r there exists another real-analytic unitary-valued cocycle \(B'(x)\), preserving the same deck covariance, for which \(B'(0)=V_*\) and
\[
 \sup_h
 \|\mathfrak M^{(r)}_{h,m}(B')-\mathfrak M^{(r)}_{h,m}(B)\|_{2\to2}
       \le\frac{2N^2}{\Delta_m},\qquad
 \sup_h
 \|\mathfrak M^{(r)}_{h,m}(B')-\mathfrak M^{(r)}_{h,m}(B)\|_1
       \le\frac{2N^{2r+2}}{\Delta_m},\qquad m\in\mathcal I_N .
\tag{5}
\]
The original and altered cocycles may have arbitrarily different pin spectra and all pinned trace statistics on this band. Yet all their conditional complete moments of every fixed degree differ exponentially little when m∼N, since \(\Delta_m=|\det(R^m-I)|\asymp\lambda^m\). The same one construction works simultaneously for every r.

*Proof.* Let \(G_N=N^{-1}\mathbb Z^2/\mathbb Z^2\) be the deck translation group inside the base torus. The native covariance says, up to fixed scalar conventions subsequently irrelevant to balanced representations,
\(B(x+a/N)=W_{Ja}B(x)W_{JRa}^*\). A multiplicative left perturbation \(C(x)\) satisfying \(C(x+a/N)=W_{Ja}C(x)W_{Ja}^*\) therefore preserves this covariance in exactly the same convention. Choose Hermitian \(H_0\) of norm at most \(\pi\) with \(e^{iH_0}=V_*B(0)^*\). Let
\(\mathcal S=\bigcup_{m\in\mathcal I_N}\bigcup_{h\bmod N}\{x:(R^m-I)x=h/N\}\).
It is a finite set, invariant under R and all deck translations, and contains \(G_N\). Prescribe \(H_{a/N}=W_{Ja}H_0W_{Ja}^*\) on \(G_N\) and \(H_y=0\) at all other y in \(\mathcal S\). These values are Hermitian, consistent modulo deck translations, and bounded by \(\pi\).

For each y in \(\mathcal S\) put \(g_y(x)=\sum_{\ell=1}^2(1-\cos(2\pi(x_\ell-y_\ell)))\), vanishing only at y on the real torus. Define nonnegative real analytic functions
\[
   \phi_y(x)=\prod_{z\in\mathcal S\setminus\{y\}}
                         g_z(x)/g_z(y),\qquad
   \psi_y(x)=\phi_y(x)/\sum_{z\in\mathcal S}\phi_z(x).
\]
The denominator is positive everywhere on the real torus (off \(\mathcal S\) all terms are positive; on \(\mathcal S\) exactly one equals one). Thus \(\psi_y\) is real analytic with \(\psi_y(z)=\delta_{yz}\), nonnegative summing to one. The Hermitian matrix \(H_{\rm raw}(x)=\sum_y\psi_y(x)H_y\) is real analytic and \(\|H_{\rm raw}(x)\|\le\pi\) uniformly on the real torus. Enforce deck covariance exactly by averaging
\[
 H(x)=N^{-2}\sum_{a\bmod N}W_{Ja}^*H_{\rm raw}(x+a/N)W_{Ja}.
\]
Projective scalar phases cancel in conjugation, so \(H(x+b/N)=W_{Jb}H(x)W_{Jb}^*\). On \(\mathcal S\), the originally assigned values are covariant, hence unchanged by this average. Define \(B'(x)=e^{iH(x)}B(x)\); it is real analytic/unitary, obeys the required covariance and has pin \(V_*\).

For x in a fibre of a tested clock, its entire R-orbit stays in \(\mathcal S\); if x is outside \(G_N\), every iterate is outside \(G_N\) because R is an invertible integer automorphism preserving \(G_N\). Along this whole orbit H vanishes, hence true compatible returns \(B'_m(x)W_{Jh}=B_m(x)W_{Jh}\) exactly. Only the at most \(N^2\) points \(x\in G_N\) in any fibre can differ. The exact conditional uniform average has denominator \(\Delta_m\); each balanced superoperator has norm one and rank dimension \(N^{2r}\). Triangle inequality yields (5). ∎

The comparator has bounded real-torus perturbation and exact algebraic deck covariance, unlike a discontinuous replacement of one selected sample point. It may have tremendous Fourier complexity and derivatives, and no common analytic-strip estimate is proved; indeed its interpolation depends on N and all tested clocks. It is not the literal τ Hamiltonian kick or any N-independent fixed score. Choosing \(V_*=I\) or an exact clock creates very different fixed-pin trace/spectral statistics but leaves all tested conditional channels unchanged up to the exponentially small errors. Thus conditional Haar laws, even simultaneous complete chartwise moments for every compatible deck and time in a whole finite Heisenberg band, cannot universally bridge to a fixed pin without **physical structure beyond covariance and analyticity at each N**. Any actual-native bridge must use its fixed finite score, strong uniform complex/derivative control or another genuinely pointwise invariant.

## 4. Prior context and implications

Main TRACE1310 already proves a universal *linear-marker* obstruction for recovering every actual marked fixed-twist Weyl alias from full twist averages. TRACE568 is a strong mean trace-norm sandwich for near-mesh conditional laws at restricted inverse-dimension coupling, not a pin identity. TRACE571 uses arbitrarily late simultaneous pin recurrence to give necessary mesh conditions for scalar/factorial moment convergence. This note should credit those antecedents; its clock-independent (1)–(4) are about *complete conditional channels* and exact two-ended locking, and (5) is a nonlinear multiplicative analytic-cocycle comparator. No claim is made that the generic frame-potential lower bound or trigonometric interpolation is newly invented.

The new positive reduction (2) precisely identifies what a genuine native pointwise theorem would have to bypass: the long fixed outer word is hidden by the left/right Haar invariance of any fully mixed central excursion, whereas narrowing to the actual mesh on a weak-scale corridor keeps the complete channel close to a unitary rather than Haar. This obstruction does not rule out a specialized signed scalar trace evaluation, a different nonlinear pin readout, or a full fixed-coupling universality proof. It prevents inferring them from the newly established conditional complete Haar laws alone.
