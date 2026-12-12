# A pointwise quantum-scale sector parametrix: the physical stable–unstable chirp

Registry: **BGS-TRACE-660**. Independently checked internally; no external refereeing.

12 December 2026. Scoped project proof. Use B = **bgs_20261212_raw_annular_bessel.md**, L = **bgs_20261212_raw_quantum_local_difference.md**, F = **bgs_20261212_raw_quantum_local_fields.md** and their inputs R, W and C. The physical map denoted F below is the original one; the note 'F' is used only for formula references. We use odd \(N\to\infty\), \(m\asymp N\), and the exact physical coefficients with their trace phase fixed as in B. No damping in time, twist average, changed coupling, or random evolution is assumed.

## T1. Pointwise statement

As in (F1) let K be Schwartz on \(\mathbb R^2\) with compactly supported Fourier transform, \(\widehat K(\xi)=\int K(v)e(-\xi\cdot v)\,dv\), \(e(u)=e^{2\pi i u}\); a check denotes inverse Fourier transform. Write
\[
 K_N(x)=\sum_{l\in\mathbb Z^2}K(\sqrt N(x+l)),\qquad
 B_{K,m}(z)=\sum_{x\in\operatorname{Fix}(F^m)}\beta_m(x)K_N(x-z),
 \qquad A_m(z)=\langle\varphi_z,U_N^m\varphi_z\rangle .
\]
The physical stable and unstable tangent slopes at z in the \((q,p)\) chart are \(r_s(z)\) and \(r_u(z)\), respectively: a spanning vector is \((1,r)\). They are uniformly close to \(+1/\sqrt2\) and \(-1/\sqrt2\) respectively, by the literal derivative bound in L §L5 and line-graph contraction. Put
\[
 \begin{split}
    D_z(\xi)&=\frac{(\xi_q+r_s(z)\xi_p)(\xi_q+r_u(z)\xi_p)}
                                {r_s(z)-r_u(z)},\\
    M_z(\xi)&=\widehat K(\xi)
                \exp\{\pi |\xi|^2/2-i\pi D_z(\xi)\}.
 \end{split}
\]
For some fixed \(\eta>0\), uniformly at **every** physical point \(z\in\mathbb T^2\) and every clock of the band,
\[
 \boxed{\displaystyle
 B_{K,m}(z)=\int_{\mathbb R^2}\check M_z(v)\,
                     A_m(z+v/\sqrt N)\,dv+O_K(N^{-\eta}).}                  \tag{T1}
\]
The compact Fourier support condition is important for inverting the coherent heat factor. All \(\check M_z\) satisfy uniform Schwartz bounds, since the slopes are bounded and separated. In particular the original **unnormalized** local sum satisfies \(\sup_{m,z}|B_{K,m}(z)|\le C_K\). Also, for every interval I of D consecutive clocks in the band,
\[
 \boxed{\displaystyle
   \sup_z\frac1D\sum_{m\in I}|B_{K,m}(z)|^2
                        \le C_K\left(\frac1{\log N}+\frac1D\right).}        \tag{T2}
\]
Here the supremum is outside the clock average. In particular no spatial averaging is needed at any one specified center. Neither (T1) nor (T2) asserts pointwise convergence at all times, or estimates the unobserved scalar trace at the CUE scale.

## T2. The Gaussian quadratic in the carrier inverse

We evaluate \(P_2\) of (B10) exactly at each real base \(z=HX\):
\[
                       P_2(\nu,X)=2\pi^2 i\,D_z(\nu).                     \tag{T3}
\]
Let \({\cal S}\) be the edge generating function with \(p=-{\cal S}_q,\ P={\cal S}_Q\). At zero parameter the normalized straight-contour kernel, up to nonzero amplitude independent of the transverse variables, is
\[
             \exp(a y'^2+2 b y' y+c y^2),\qquad
   (a,b,c)=({\cal S}_{QQ},{\cal S}_{Qq},{\cal S}_{qq})
                    \text{ at }(Q,q),\quad Fz=(Q,P).
\]
Indeed the physical straight displacement in (B7) is \((1-i)s(y',y)\) with \(s=\sqrt h\), so \(i(1-i)^2/2=1\). The Hessian is uniformly close to the bare Hessian with \((a,b,c)=(-3/4,1/4,-3/4)\). Transporting a line of slope r gives outgoing slope \(a-b^2/(c+r)\) by implicit differentiation. Thus the right section of the zero-parameter graph has Gaussian shape \(\exp(r_u(z)y^2)\), and the left section integrates against a constant times \(\exp(-r_s(z)y^2)\). For the first identity apply the kernel to that Gaussian and take the Schur complement \(a-b^2/(c+r_u(z))=r_u(Fz)\). For the second integrate against the outgoing left Gaussian and use \(c-b^2/(a-r_s(Fz))=-r_s(z)\).

For details on the selection of these lines, the two scalar recurrences for the unstable forward and stable backward slope are contractions on radius .01 intervals about their bare values. The denominators have modulus \(>1.4\) there and the derivative magnitude is \(<.04\), by the fixed Hessian bounds of W §2. Their fixed line fields are invariant and uniformly expanding in the prescribed directions, as is seen from \(dQ/dq=-(c+r)/b\) for the unstable field and the analogous inverse coefficient for the stable field. Their sup deviations from the bare slopes are \(<10^{-60}\) by the Hessian perturbation and these contractions. Normalized by the reference Gaussian component, the resulting sections belong to the sup-norm contraction ball of W §3: the derivative of \(e^{r y^2}\) is bounded in \(L^2\) uniformly for \(|r+1/\sqrt2|\le.01\), with norm \(<10\), and likewise for the left shape. Thus uniqueness in sup norm identifies the sections with W's. Their normalizing scalars cancel from the ratio.

To calculate that ratio put \(t=(1-i)y,\ t'=(1-i)y'\). In the numerator of \(C_*\) in (B9), relative to the same expression at \(\nu=0\), (B8) replaces y's edge variable t by \(t-2\pi\nu_p\) **only in the edge quadratic**, and adds \(2\pi\nu_q(t-\pi\nu_p)\) to the phase. The entering right Gaussian still uses t, not its translate. Integrate first in \(t'\) along the straight line, taking the outgoing left Gaussian into account. The Schur complement above gives \(-r_s(z)(t-2\pi\nu_p)^2/2\) in the resulting phase. Adding the entering right Gaussian and multiplier, one obtains
\[
    \tfrac12 r_u t^2-\tfrac12 r_s(t-2\pi\nu_p)^2
                                 +2\pi\nu_q(t-\pi\nu_p).
\]
Its quadratic coefficient in t is independent of \(\nu\). Gaussian completion therefore gives the ratio
\[
    \exp\left(2\pi^2 i\left[-r_s\nu_p^2-\nu_q\nu_p
                          +\frac{(\nu_q+r_s\nu_p)^2}{r_s-r_u}\right]\right)
                   =\exp(2\pi^2 i D_z(\nu)).
\]
All completions are identities of absolutely convergent Gaussian integrals on the stated straight lines; negative real quadratic coefficients in the y variables justify complex linear terms by the ordinary exponential generating formula. Since \(C_*(0,X)=1\), its homogeneous quadratic term is exactly (T3).

## T3. Trace norm at Fourier scale \(\sqrt N\)

The following replacement of Bessel by trace norm is what permits evaluation at **one point z**. For any return character \(\theta\), use R's Weyl operators on that fibre. For a smooth multiplier f supported in a fixed ball of \(\mathbb R^2\) define
\[
     T_{\theta,z}(f)=N^{-1}\sum_{n\in\mathbb Z^2}
                         f(n/\sqrt N)e(-n\cdot z)W_n .
\]
Then, uniformly in \(\theta,z,N\),
\[
 \|T_{\theta,z}(f)\|_1\le C\|f\|_{C^4},\qquad
 T_{\theta,z}(f)=\int_{\mathbb R^2}
       [f(\xi)e^{\pi|\xi|^2/2}]^\vee(v)\,
       |\varphi^{\theta}_{z+v/\sqrt N}\rangle
                  \langle\varphi^{\theta}_{z+v/\sqrt N}|\,dv .               \tag{T4}
\]
Here \(\|\cdot\|_1\) is the unnormalized trace norm; the constant may depend on the fixed support. Indeed R5 gives \(N\int e(n\cdot y)|\varphi_y^\theta\rangle\langle\varphi_y^\theta|dy=e^{-\pi^2 h|n|^2}W_n\), with \(h=(2\pi N)^{-1}\). Substitute this in the sum, and use the Fourier series of the periodization of the indicated inverse transform at \(y-z\); its prefactor is N, exactly canceled by the Jacobian under dilation. The projector is periodic since the translated comb changes only by a scalar of unit modulus. The coherent norms are bounded uniformly by R2. Four integrations by parts, or two applications of \(1-\Delta_\xi\), give an integrable bound \(C\|f\|_{C^4}(1+|v|)^{-4}\). This proves both assertions with all aliases included.

In particular if \(D(\nu,\cdot)\) is analytic with values in the finite label Wiener algebra, bounded in norm by a constant E on a fixed polydisc strictly larger than the scaled support \(\nu=\xi/\sqrt{2\pi}\), then
\[
 \left|N^{-1}\sum_n e(-n\cdot z)\widehat K(n/\sqrt N)
                   \sum_X \beta^n(X)D(\sqrt h\,n,X)\right|\le C_K E .        \tag{T5}
\]
Use R6 on each Fourier character \(\chi\) of \(Z_m\), with the single unitary return on its comb fibre. The common scalar of R6 is independent of the inserted mode n: the same plane step convention, doubling-free phase and winding character are used for every inserted kernel. Expand D into its characters, and use (T4) with \(f(\xi)=\widehat K(\xi)\widehat D_\chi(\xi/\sqrt{2\pi})\). The sum over \(\chi\) of these \(C^4\) norms is \(O_K(E)\): apply the two-variable Cauchy bound in Wiener norm, differentiate the Taylor series through order four and sum the geometric tails on the smaller polydisc. This is (B6)'s order of summation with finitely many derivatives. The same estimate holds for a varying family of windows with a common Fourier support and bounded \(C^4\) norm, multiplying the right side by the corresponding such norm.

## T4. Collapse of the short probe words at the observation point

Apply (T5) to the exact expansion
\[
 B_{K,m}(z)=N^{-1}\sum_n e(-n\cdot z)\widehat K(n/\sqrt N)
              \sum_X\beta^n(X) C_{s,m}^{-1}(s n,X)
\]
from B4. By (B10) and (T5), replace the inverse by \(\exp(-P_2)\) at cost \(O_K(s)\). Truncate its independent-date expansion (B11) to \(d(\ell)+r(\ell)\le J=\lfloor\gamma\log N\rfloor\) with \(\gamma>0\) fixed sufficiently small. This costs \(O_K(e^{-cJ})\) by its weighted bound including evaluation into the Wiener algebra and (T5). We take the fixed polydiscs large enough that (B11) and all subsequent Cauchy arguments apply on successively smaller discs still containing the scaled support with a fixed margin.

For each retained monomial \(g_\ell(X)=\prod_i e(\ell_i\cdot HL^iX)\) replace \(\beta^n(X) g_\ell(X)\) under the sum by the exact coefficients with Weyl insertions at its dates and combined frequency \(n+\ell_0\) at zero. By B5's telescoping proof preceding (B13) the difference is \(\beta^n(X)\) times an analytic weight of Wiener norm \(O_K(s e^{C_K J})\). That proof still applies here: there are at most \(2J+1\) sites and total extra frequency \(\le J\), each parameter displacement is \(s|\ell_i|\) on a fixed polydisc, and the single complementary arc is bounded by W4. Multiply by the scalar coefficient \(c_\ell(\nu)\) of (B11), sum by its absolute norm there and use (T5). The total error is \(O_K(s e^{C_K J})\), without a factor for the number of n or of retained monomials.

By (B13) the resulting summand for one \(\ell\) uses
\[
        N^{-1}\operatorname{Tr}
                   (P U^m P' W_{n+\ell_0}) .
\]
The products P and \(P'\) contain the unitaries \(U^{-i}W_{\ell_i}U^i\) for negative and positive dates i respectively, in the chronological product order; moving a negative date from the end of the period to the other side of \(U^m\) produces this same formula with its negative i. Replace \(W_{n+\ell_0}\) by \(W_{\ell_0}W_n\). Their scalar ratio is \(e(-[\ell_0,n]/(2N))\) by R4. As a function of \(\xi=n/\sqrt N\), its difference from one on the fixed support has \(C^4\) norm \(O_K(J/\sqrt N)\), so the replacement summed against \(f_\ell(\xi)=\widehat K(\xi)c_\ell(\xi/\sqrt{2\pi})\) costs only \(O_K(J/\sqrt N)\) in total by (T4) and Cauchy on (B11). Apply (T4) at zero character to what remains. The result for this monomial is
\[
   \int [f_\ell(\xi)e^{\pi|\xi|^2/2}]^\vee(v)\,
       \langle\varphi_y,P U^m P' W_{\ell_0}\varphi_y\rangle\,dv,
                          \qquad y=z+v/\sqrt N .                           \tag{T6}
\]
By (L7) and the short Weyl comparison as in B6, for \(|i|,|l|\le J\)
\[
 \|(U^{-i}W_l U^i-e(l\cdot F^i y))\varphi_y\|
                \le C N^{-1/2}e^{C J},
\]
also for the adjoint with conjugate scalar. Indeed the \(C^8\) norm of the transported symbol is at most \(C^{J+1}(1+J)^8\), enough both for the one-step Weyl error sum and for the first absolute Fourier moment in (L7). Thus by unitary telescoping on the two sides of the central \(U^m\) the integrand's matrix element may be replaced by
\(A_m(y)\prod_i e(\ell_i\cdot F^i z)\)
at pointwise cost \(O(N^{-1/2}e^{CJ}(1+|v|))\), using also the Lipschitz norm of the short classical iterates. In particular the phase of the negative dates has the same sign as the other dates: \(P^*\) acts on the first entry of an inner product conjugate-linear in that entry. The displayed bound is integrable against the absolute kernels in (T6), with bounded total cost factor after summing \(\ell\), by (B11) and the \(C^4\) estimate following (T4).

Restore all the omitted monomials in the resulting integral with error \(O_K(e^{-cJ})\) by the same estimates. Their sum gives \(\exp(-P_2(\xi/\sqrt{2\pi},H^{-1}z))\) inside the inverse transform. By (T3) this is the stated phase \(\exp(-i\pi D_z(\xi))\). Taking \(\gamma>0\) small enough to make \(s e^{C_K J}\le N^{-1/4}\) proves (T1) for some \(\eta>0\).

## T5. A uniform short coherent overlap bound from the low-band operator comparison

In contrast to (L3), no neighborhood of a short periodic point has to be discarded. For all \(z,z'\) and \(1\le j\le c_0\log N\) with \(c_0>0\) sufficiently small we claim
\[
                |\langle\varphi_{z'},U^j\varphi_z\rangle|^2
                                \le C(5^{-j}+N^{-1/5}).                    \tag{T7}
\]
Use the normalized matrix embedding of B and put \(Y_z=\sqrt N|\varphi_z\rangle\langle\varphi_z|\). Its normalized Hilbert–Schmidt norm is \(\|\varphi_z\|^2=1+O(e^{-cN})\). In the embedding its image is, up to \(O(e^{-cN})\) in \(L^2\), the real periodized Gaussian
\[
           f_z(w)=2\sqrt N\sum_{l\in\mathbb Z^2}
                            \exp(-2\pi N|w-z+l|^2).
\]
Indeed (L7)'s coefficient computation gives the coefficient of \(W_n\) in \(Y_z\) as \(N^{-1/2}e(-n\cdot z)e^{-\pi|n|^2/(2N)}\) plus exponentially small aliases throughout the square of representatives: nonprincipal frequencies have length at least \(N/2\). The Fourier transform of the displayed Gaussian has precisely these principal coefficients. Its omitted Fourier tail is exponentially small and its \(H^a\)-norm is \(\le C_a N^{a/2}\).

The same all-output one-step forcing estimate used in (F2) applies to this classical input. Specifically its \(H^a\) norms for all intermediate states are \(\le C_a^{j+1}N^{a/2}\); the starting square truncation has exponentially small error, and summing R5's forcing as in (F2) gives \(\|\iota(Q^jY_z)-f_z\circ F^{-j}\|_2\le C N^{-1/5}\). Taking the normalized Hilbert–Schmidt product with \(Y_{z'}\), which gives the exact left side of (T7), reduces the bound to
\[
                       \int f_z(w)f_{z'}(F^j w)\,dw\le C5^{-j}+O(e^{-cN^{1/5}}).
\]
Outside the ball of radius \(N^{-2/5}\) about z the first packet has an exponentially small tail. On that ball take its principal lift. By choosing \(c_0\) small, the image of the ball under the lifted \(F^j\) has diameter \(<1/10\), since the Lipschitz constant grows at most exponentially. At most a fixed number of lattice translates of the second Gaussian can be close there; the others have a uniform exponentially summable tail. In the fixed expanding-first eigenbasis of L, bound the first exponential by \(e^{-cN v^2}\) in the second coordinate v. For fixed v the first coordinate of \(F^j(u,v)\) has derivative with respect to u at least \(5^j\) by the cone calculation of (L9). Dropping the other coordinate of the second Gaussian, its u integral on this interval is \(\le C5^{-j}/\sqrt N\) by monotone change of variable. The v integral costs \(C/\sqrt N\). The two Gaussian prefactors cost \(4N\); equivalence of norms and the fixed basis Jacobian cost only fixed constants. This proves (T7).

For each fixed z the Gram norm of any \(q=\lfloor c_0\log N\rfloor\) consecutive powers \(U^{M+j}\varphi_z\) is now \(O(1)\) **pointwise** by the absolute row sums, since \(5^{-j/2}\) is summable and \(qN^{-1/10}=o(1)\). Thus for every normalized target vector w,
\[
  \sup_{z,\ \|w\|=1}
        \frac1D\sum_{m\in I}|\langle w,U^m\varphi_z\rangle|^2
                      \le C\left(\frac1{\log N}+\frac1D\right)              \tag{T8}
\]
by Bessel and subdivision, with I now any interval of D integer clocks. The vector w is fixed over that interval. Taking the normalized coherent target at the same z proves the corresponding bound for \(A_m(z)\). In (T1) apply Cauchy–Schwarz with weight \(|\check M_z|\), average over I and use this pointwise bound at every \(z+v/\sqrt N\). The uniformly integrable kernels and the \(O_K(N^{-\eta})\) remainder give (T2).

The short propagation assertion (T7) is a quantitative extension at logarithmic lengths of the familiar fixed-time Gaussian packet estimates; compare **fixed_time_wavepacket_trace_bound.md** §§2–5 in the repository. Here the proof uses only finite Weyl identities, low-band transport, and a one-coordinate classical Gaussian integral. It is not a long-time coherent-state propagation claim.
