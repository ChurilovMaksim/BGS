# An order-preserving microscopic spectral transport that changes the Heisenberg test

**BGS-TRACE-1040.**

This is an endpoint discriminator, not a spectral counterexample for the literal fixed map. The input is the actual zero-boundary propagator \(U_N=K_NM_N\) (\(N=41^n\), \(\tau=10^{-80}\)). The output is a dimension-dependent comparator obtained by an increasing real analytic reparametrization of its eigenphases. It has exactly the same eigenspaces (for both \(U_N\) and its square), the same leading one-/two-kick norm-parametrix geometry, the same proved order of the paired cubic nuclear bound, and the same fixed short **unnormalized** complex traces up to \(o(1)\). Nevertheless it has a coherent macroscopic trace inside the Heisenberg band, forcing its complete canonical squared-tent statistic to have \(\liminf>3.0186>8/3\). No nearest-root rounding, creation of a degenerate cluster, or exact scalar recurrence is needed. The statements below identify what can be inferred from the new two-kick nonrail theorem even when combined with several stronger pieces of spectral information.

## 1. An actual literal clock with quiet harmonics, near any prescribed scaled time

Write spectral phases in radians; let \(q_k=\operatorname{tr}_N U_N^k\) and \(\mu_N=N^{-1}\sum_j\delta_{\theta_j}\). Put \(L=\log N\). The actual uniform short-time normalized trace bound (TRACE-113) gives \(\sup_{I:|I|\le c/L}\mu_N(I)\le C/L\), for some fixed \(c>0\). Indeed the degree-\(H-1\) nonnegative Fejer kernel, \(H\asymp L\) sufficiently small, is at least \(c_0H\) on such arcs, while its integral against any translate of \(\mu_N\) is at most \(1+2\sum_{1\le k<H}|q_k|=O(1)\). A bounded change in \(c\) only changes the implicit constant. Consequently \(\nu_N=\mu_N*\widetilde\mu_N\) has the same upper arc bound by convolution with a probability measure. For each integer \(K\ge L\), the kernel
\[
  F_{2K}(x)=(2K)^{-1}\left|\sum_{j=0}^{2K-1}e^{ijx}\right|^2
       \le \frac{C K}{1+K^2 d(x,2\pi\mathbb Z)^2}
\]
has Fourier coefficients at least \(1/2\) for \(|k|\le K\). Partition the circle into arcs of width \(1/K\), apply the arc bound to each bin, and sum \((1+j^2)^{-1}\); thus
\[
   \sum_{|k|\le K}|q_k|^2\le 2\int F_{2K}\,d\nu_N\le C K/L .
   \tag{1}
\]
The bound does not exclude order-one traces at sparse clocks.

Fix \(\alpha>0\), and set \(B=J=\lfloor L^{1/10}\rfloor\), \(\mathcal I_N=\{m\in2\mathbb Z:|m/N-\alpha|\le L^{-1/10}\}\). For each \(1\le|\ell|\le B,\ |j|\le J\), the map \(m\mapsto \ell m+j\) is injective and its values lie in \([-C_\alpha NB,C_\alpha NB]\), even with the parity restriction. Thus by (1)
\[
 \frac1{|\mathcal I_N|}\sum_{m\in\mathcal I_N}
          \sum_{\substack{1\le|\ell|\le B\\|j|\le J}}|q_{\ell m+j}|^2
   \le C_\alpha L^{-3/5}.
\]
Select a minimizing even \(m_N\) in this nonempty finite set. Every term in its sum is bounded by the same upper bound, so
\[
 m_N/N\longrightarrow\alpha,\qquad
 \max_{1\le|\ell|\le B,\ |j|\le J}|q_{\ell m_N+j}|
       \le C_\alpha L^{-3/10}.                               \tag{2}
\]
In particular the actual magnified phase measure of \(U_N^{m_N}\) tends to Haar. Also the empirical law of \((\theta_j,m_N\theta_j)\) tends to product Haar on the two-torus: its nonzero mixed Fourier modes vanish by (2), and its modes with second frequency zero vanish by the actual short-time estimate. This is a true native statement about selected time clocks, not a quantitative law at spacing \(1/N\).

The same selection can keep quantitatively silent any family of at most \(\lfloor L^{1/10}\rfloor\) prescribed marks \(A\) with \(\|A\|\le1\), if useful. For \(q_{A,k}=\operatorname{tr}_N(AU^k)\), in an eigenbasis put \(a_j=\langle j|A|j\rangle\); then \(N^{-1}\sum_j|a_j|\delta_{\theta_j}\le\mu_N\). Fejer positivity and the absolute-value bound on the pair marks imply the same \(\sum_{|k|\le K}|q_{A,k}|^2\le CK/L\), independent of \(A\). Include each such array and the identity in the minimizing sum and get \(\max|q_{A,\ell m_N+j}|\ll L^{-1/4}\) for all of them. All statements below use the no-mark bound (2) unless this optional strengthening is invoked.

## 2. Analytic transport and its coherent macrotrace

Choose \(\alpha=3/2\), the preceding even \(m=m_N\), \(\rho=99/100\), and any fixed phase \(\phi\). Put
\[
 f_N(\theta)=\theta+\frac{\rho}{m}\sin(m\theta+\phi)-b_N,\qquad
 b_N=N^{-1}\sum_j\frac{\rho}{m}\sin(m\theta_j+\phi).
\]
Its lift derivative belongs to \([1-\rho,1+\rho]\); it is an increasing real analytic circle diffeomorphism. The constant \(b_N=O(N^{-1}L^{-3/10})\) follows from (2) and exactly preserves the determinant. Since \(m\) is even, \(f_N(\theta+\pi)=f_N(\theta)+\pi\). Functional calculus in the actual eigenbasis defines \(U'_N\) with phases \(f_N(\theta_j)\), and \(V'_N=(U'_N)^2\) is itself an increasing spectral reparametrization of \(V_N^{\rm pair}=U_N^2\), using the same formula on doubled phases with clock \(m/2\) and constant \(2b_N\). Thus eigenprojections, eigenvector properties, all multiplicities, and antipodal equivalence are unchanged, for each operator separately. Also \(\|U'_N-U_N\|=O(N^{-1})\) and \(\|V'_N-V_N^{\rm pair}\|=O(N^{-1})\). Every local spectral interval count at width \(s\) is sandwiched between the corresponding preimage lengths \(s/(1+\rho)\) and \(s/(1-\rho)\) up to choosing the center; in particular this warp does not create arbitrarily increased microscopic crowding.

In more detail the \(N\) half-open equal bins before and after the warp have a bounded-degree incidence graph: inverse images of bins and images of bins both have length at most a fixed multiple of \(2\pi/N\). If the two lists of counts are \(a_i,b_i\), then each \(b_i\) is at most the sum of neighboring \(a\)'s and conversely. For each fixed \(r\ge1\) this gives two-sided comparability of \(N^{-1}\sum a_i^r\) and \(N^{-1}\sum b_i^r\), and equivalence of uniform integrability of these \(r\)-th powers. For the latter, if \(b_i>D\), choose its largest neighboring \(a>D/C\) and charge \(b_i^r\le C^r a^r\) to it, at most \(C\) times per \(a\); then reverse the argument. The same applies to the doubled circle map. None of these moment bounds for the original spectrum is assumed or asserted unconditionally.

On the spectral clock \(m\), (2) and product Haar give the full phase law of \((U'_N)^m\): in the limit it is the image of a Haar angle \(x\) under \(x\mapsto x+\rho\sin(x+\phi)\). Indeed the \(m\)-multiplied centering is \(o(1)\) and the function of \(m\theta\) is continuous and fixed. In particular
\[
 q'_m=\operatorname{tr}_N(U'_N)^m
       =-e^{-i\phi}J_1(\rho)+o(1).
\]
To see the normalization directly, expand \(\exp[(\rho/2)(z-z^{-1})]\) into its two absolutely convergent exponential series on \(|z|=1\). Its coefficient at \(z^{-1}\) is \(-J_1(\rho)=-\sum_{h\ge0}(-1)^h(\rho/2)^{2h+1}/(h!(h+1)!)\). Integrate \(e^{ix}\exp(i\rho\sin(x+\phi))\); only that term survives. The alternating estimate \(J_1(\rho)\ge\rho/2-\rho^3/16\) is positive. Since \(w(t)=16(1-4|t-3/2|)_+^2\) is nonnegative, the single selected even clock yields
\[
 \liminf \sum_{j>0}w(j/N)|q'_j|^2
 \ \ge\ 16 J_1(99/100)^2
 \ \ge\ 16(99/200-99^3/(16\cdot10^6))^2
 \ >\ 3.0186\ >\ 8/3 .                                      \tag{3}
\]
The same lower bound holds for the even-clock part alone, which is exactly the paired statistic \(\sum_{j>0}w(2j/N)|\operatorname{tr}_N(V'_N)^j|^2\). Its Haar-*power* reference is the even-clock portion of the original CUE statistic, tending to \(4/3\); it is not the reference for an independent Haar unitary plugged in for \(V_N^{\rm pair}\). If instead one wants a spike at \(j/N\to3/2\) for \(V'_N\)'s own convention, choose \(\alpha=3\) in §1 (a separate comparator).

No common scalar power is necessary. To exclude it while retaining the other assertions, add \(N^{-3}\sin(2\theta+\psi_N)\) to the lift and subtract its exact spectral mean too. Choose \(\psi_N\) outside the countable set for which any nonantipodal distinct pair acquires a root-of-unity ratio after transport: for a pair not equal modulo \(\pi\), the added difference is a nonconstant sinusoid of \(\psi_N\), so any given rational relation excludes finitely many values. Such a pair exists for large \(N\) by the actual shrinking arc bound. The addition is antipodally compatible and keeps the derivative between two fixed positive constants, preserves the existing multiplicities, and changes \(q'_m\) by \(O(mN^{-3})=o(1)\). This argument does not assert simplicity for an originally degenerate spectrum; it preserves it if present.

## 3. Native short traces and two-kick geometry are retained

For the unnormalized short trace of the comparator, expand \(e^{ij[f_N(\theta)-\theta]}=1+ij[f_N(\theta)-\theta]+O(j^2/N^2)\), uniformly \(|j|\le J\). After multiplying by N in the trace, the sine linear term is bounded by \(C|j|(|q_{j+m}|+|q_{j-m}|)\), and the centering term by \(C|j| L^{-3/10}\). Hence
\[
 \max_{|j|\le J}
       |\operatorname{Tr}(U'_N)^j-\operatorname{Tr}U_N^j|
    \ll L^{-1/5}+L^{1/5}/N=o(1).                            \tag{4}
\]
For \(V'_N\) this holds on \(2|j|\le J\), and likewise for any mark included in the strengthened selection of §1, with exponent \(1/4\) instead of \(3/10\). All fixed short normalized position-entry estimates used to prove an \(O(C_0^{|j|}/\sqrt N)\) envelope also persist, by \(\|(U'_N)^j-U_N^j\|\le |j|\|U'_N-U_N\|\) for integer \(j\), including negatives. All eigenvectors are exactly the actual ones. In particular the perturbation does not have to change semiclassical measures, eigenspace dimensions, localization, or quantum ergodicity of the eigenvectors to give (3).

For the two-kick claim use \(E_{2,N}=U_N^2M_N^{-2}=K_N(M_NK_NM_N^*)\) and \(E'_{2,N}=(U'_N)^2M_N^{-2}\); define the one-kick versions analogously. The proven \(O(N^{-1})\) normalized HS approximations by sampled mixed WKB phases and the leading amplitude are unchanged in their exact scope, since \(\|E'_{s,N}-E_{s,N}\|_{2,N}=O(N^{-1})\) for \(s=1,2\). In particular all nonrail/cusp conclusions about the actual **leading two-kick mixed phase** can be used as exactly the same approximating model for \(E'_{2,N}\) at that remainder scale. This is no claim that the comparator is an FIO to all orders or obeys the literal kick equation, or that its error admits the same higher derivative bounds. The distinctions matter because the bounded-size clock m is at the reciprocal of the WKB remainder scale.

The paired dynamical cubic bound itself is stable, no interpretation of the comparator's remainder is needed. Write \(\kappa_v,\kappa'_v\) for the normalized orthonormal ordinary Weyl coefficients of \(E_{2,N},E'_{2,N}\); their difference is \(O(N^{-1})\) in \(\ell^2\) by Parseval. The actual two-kick theorem gives \(\max|\kappa_v|=O(N^{-1/2})\), hence so does the comparator. For \(P(\kappa)_v=|\kappa_v|^2\kappa_v\), the scalar identity
\[
 |P(a)-P(b)|\le 3\max(|a|,|b|)^2|a-b|
\]
gives \(\|P(\kappa')-P(\kappa)\|_{\ell^2}=O(N^{-2})\), and therefore an \(O(N^{-2})\) normalized nuclear error on the actual paired cubic insertion \(B=\sum_v P(\kappa)_v W_v M_N^2\). Thus \(\|B'\|_{1,N}=O(N^{-2}\log^2 N)\) follows from the actual paired bound. Attaching the adjoint return changes the same estimate by \(O(N^{-1})\|B\|_{1,N}\). The one-kick cubic similarly differs by \(O(N^{-2})\) in normalized nuclear norm, preserving the established leading \(N^{-3/2}\) absolute / skew profiles if those are added to the list of inputs. At any fixed moment \(r\ge2\), the difference in the \(\ell^{2r}\) norm of the coefficients is at most \(O(N^{-1})\), so this likewise does not change the leading one-kick sharp Weyl-moment orders. Only the two families of *single* propagator coefficients just defined are discussed; no all-time or all-word transport theorem follows from this stability.

Finally this comparator is rigorously excluded by a fixed smooth-symbol subprincipal hypothesis. Define its centered exact phase generator \(G_N=N(f_N-\mathrm{id})(\arg U_N)\), so \(U'_N=e^{iG_N/N}U_N\), \([G_N,U_N]=0\), \(\operatorname{tr}_N G_N=0\). From \(q_{2m}=o(1)\) and \(m/N\to3/2\),
\[
 \|G_N\|_{2,N}^2\longrightarrow 2\rho^2/9>0 .
\]
If \(\|G_N-\operatorname{Op}_N(g)\|_{2,N}\to0\) for a fixed smooth torus symbol \(g\), single-step actual Egorov and exact commutation would give \(\|\operatorname{Op}_N(g\circ F-g)\|_{2,N}\to0\). Fixed-symbol normalized Parseval then implies \(g\circ F=g\) in \(L^2\). The actual mixing classical map \(F\) forces \(g\) constant, and trace centering forces \(g=0\), contradicting the nonzero limit above. Even more, \(G_N\) is normalized-HS asymptotically orthogonal to each fixed smooth symbol: replace its symbol operator by any fixed \(J\)-step conjugation average (exact pairing equality), pass \(N\to\infty\) using fixed-time Egorov/Parseval, then \(J\to\infty\) by classical ergodicity. The same reasoning gives joint Haar for the native magnified pair in §1 with one fixed smooth symbol insertion, scaled by the mean of that symbol, including observables with nonzero mean, since the accompanying Fourier test is a bounded function of \(U_N\).

## Interpretation

This isolates a genuine Heisenberg sensitivity at the scale of a norm-only leading WKB remainder, even for an orientation-preserving transport with controlled microscopic bin moments, the unchanged eigenbasis, the paired cubic nuclear estimate, and fixed short unnormalized trace asymptotics. Unlike exact root-grid rounding, it produces a smooth nonuniform density for the magnified phases, not an atomic revival. The natural distinguishing information is exact quantum transport or controlled subprincipal information at a stronger scale. No claim is made that any one such extra hypothesis is sufficient, that (3) contradicts the actual-map limit, or that it controls the signed charged-sewing remainder. Prior related but distinct barriers: TRACE-025 (round/split) and TRACE-114 (balanced rounding). Actual inputs: TRACE-113 (short trace), the checked two-kick mixed chart / paired nuclear certificate, fixed-symbol Egorov and ergodicity, and optionally the checked one-kick full vertical mark profile.
