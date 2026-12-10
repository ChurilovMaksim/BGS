# A Green–Kubo boundary logarithm and the spectrum of the phase compression

**BGS-TRACE-400 (scoped).**

Keep the original odd-dimensional kicked cat at \(\tau=10^{-80}\), the **literal centered Hermitian edge** \(H_N\), actual \(U_N\), normalized trace and conventions of [the phase-conditioned theorem](physical_edge_phase_localization.md). Write \(B=\sum_{j=0}^{T-1}U^{-j}H_NU^j\), \(v>0\) for the actual classical Green–Kubo variance, and \(P=P_A\) for the exact Floquet spectral projector on an arc of normalized length \(w\). This note concerns the **compression** \(C_A=(PBP)|_{\operatorname{ran}P}\), not just the conditional second measurement. Fix sufficiently small positive constants for the phase bandwidth \(L=\lfloor c_L\log N\rfloor\) and orbit horizon \(1\le T\le c_T\log N\), with enough room for both in the short-time estimate below. All estimates are uniform in the center. For limits with a Gaussian or crossover we require \(T\to\infty\).

**Boundary logarithm.** For *all* arcs (including either limiting endpoint), put \(r=\min(w,1-w)\). Then
\[
 \operatorname{tr}_N(PB^2)-\operatorname{tr}_N((PBP)^2)
 =\operatorname{tr}_N(PB(1-P)B)
 =\frac{v}{\pi^2}\log(1+Tr)+O_\tau(1).                                      \tag{1}
\]
Thus when \(Tr\to\infty\) the leading term is positive and its coefficient is the Green–Kubo variance divided by \(\pi^2\), for the original physical operator. Equivalently \(\|[P,B]\|_{\rm HS}^2\) is twice the unnormalized leakage. This is a logarithm in the **observation time**, not in the Hilbert-space dimension or an individual spectral gap. At fixed \(w\in(0,1)\) and \(T\asymp\log N\) it grows as \(\log\log N\).

**Compressed Gaussian regime.** If \(T w\to\infty\), the actual counting law of \(C_A/\sqrt{Tv}\), normalized by \(n_A=\operatorname{rank}P\), tends to a standard Gaussian with every fixed moment. This includes every wider phase arc \(wL\to\infty\) for \(T\asymp\log N\). Quantitatively its Kolmogorov distance is
\[
 O_\tau\left(T^{-1/2}+(wL)^{-1}
                  +[\log(2+Tr)/(Tw)]^{1/3}\right).                            \tag{2}
\]
The compressed spectrum also obeys the **upper** large and moderate deviation bounds on the critical phase windows of [the phase theorem](physical_edge_phase_localization.md). A lower exponential bound for this compression does not follow from the transport estimate.

**Variance crossover at resolved widths.** Suppose \(w\to0,\ wL\to\infty\), and \(T\to\infty,\ T\le c_T\log N\). Then
\[
 \frac{\operatorname{Tr}_{\operatorname{ran}P} C_A^2}{Tn_A}
      = v\,g(Tw)(1+o(1)),\quad
 g(y)=\int_{-y}^y(1-|t|/y)
       \left(\frac{\sin\pi t}{\pi t}\right)^2dt.                              \tag{3}
\]
This raw second moment formula has **relative** error even for \(Tw\to0\). One has \(g(y)\sim y\) at zero, \(0<g(y)<1\) for finite positive \(y\), and \(g(y)\to1\) at infinity. If \(T=o(\log N)\), regimes \(wT\to0\) and \(wT\to\xi\in(0,\infty)\) coexist with \(w\log N\to\infty\). At the former scale the compression divided by \(\sqrt T\) collapses to zero in mean square; at the latter its second moment tends to \(vg(\xi)\), strictly smaller than the conditional sequential Gaussian second moment \(v\). Equality with the Gaussian law there is precluded even weakly, since Jensen at bounded central Gaussian tilts supplies uniform integrability of squares. An entire finite-\(\xi\) law is not asserted.

### Proof: two-angle transition and a Dirichlet weight

Write \(H=H_N\) and form the positive transition measure
\[
 d\nu_N(\theta,\phi)=\operatorname{tr}_N(P_\theta H P_\phi H),
 \qquad c_j=\int h(x)h(F^j x)\,dx,\qquad
 S(u)=\sum_{j\in\mathbb Z}c_j e^{2\pi i j u}.
\]
The displayed measure means atomic masses; each is \(N^{-1}\|P_\phi H P_\theta\|_{\rm HS}^2\). The actual \(h\) is centered real Hölder, with exponentially decaying two-point correlations by the mixing Gibbs spectral gap in [the global thermal proof](physical_edge_operator_thermodynamics.md). Thus \(S\) is bounded, real, even and \(C^1\), and \(S(0)=v\). Also \(S\ge0\), for example because the correlations form a positive-definite sequence and the Fejér means are nonnegative.

For \(|m|,|n|\le L+T\) the coefficient of \(\nu_N\) with test \(e^{2\pi i(m\theta+n\phi)}\) equals
\[
 \operatorname{tr}_N(U^m H U^n H)
       ={\bf1}_{m+n=0}c_n+O_\tau(N^{-\epsilon}).                               \tag{4}
\]
Indeed replace both \(H\)'s by their smooth cutoff ordinary Weyl quantizations to depth \(R=c_R\log N\) in the global proof. Those operators are uniformly bounded in norm by the edge approximation, so both insertions cost only a norm tail. Cyclically collect the total power \(U^{m+n}\) on the left. Finite-step Egorov (both signs) for the displaced insertion and the ordinary product rule give a symbol with \(C^4\) norm \(\ll e^{C(R+|n|)}\) and norm error \(O(N^{-1}e^{C(R+|n|)})\), from finitely many fixed derivatives. At nonzero total power apply the inserted logarithmic estimate in [the phase proof, (6)](physical_edge_phase_localization.md); at zero use the trace-to-integral bound and then the uniform scalar cutoff error. The sign of \(n\) is irrelevant since \(c_n=c_{-n}\). Choose \(c_R,c_L,c_T\) small, in particular reserving space up to \(2(L+T)\) in the fixed-model insertion estimate. This reuses the established two-angle method for the [single-time native kick](mesoscopic_kick_toeplitz_hankel_20261208.md#4-window-projectors-and-a-positive-transition-estimate) but with the actual only-Hölder edge, controlled through its finite cutoffs.

The reference in (4) is exactly \(S(\theta-\phi)\,d\theta\,d\phi\). Matrix elements of \(B\) between two Floquet levels are those of \(H\) times \(D_T(\phi-\theta)=\sum_{j<T} e^{2\pi i j(\phi-\theta)}\). Hence for **any** two arcs \(A,J\)
\[
 \operatorname{tr}_N(P_A B P_J B)
 = \int_{A\times J} K_T(\theta-\phi)\,d\nu_N,\qquad
 K_T(u)=|D_T(u)|^2=(\sin\pi Tu/\sin\pi u)^2 .                                \tag{5}
\]
The trigonometric polynomial \(K_T\) has Fourier coefficients \((T-|k|)_+\), sum \(T^2\), Haar integral \(T\), supremum \(T^2\). Replace each sharp window in (5) by a positive Selberg majorant of degree \(L\). The majorants are bounded by an absolute constant: the gap \(E_A\ge0\) is a sum of two Fejér kernels divided by \(L+1\), hence at most 2, and \(S^+_A\le1+E_A\). The product excess is nonnegative, bounded by \(E_A S^+_J+ S^+_A E_J\). The Fourier coefficient \(\ell^1\) norms of these finite polynomial tests including \(K_T\) are \(O((1+L)^2T^2)\); (4) thus transfers the majorants and the two error terms to the reference measure with a power error. Summing the Fejér weight in the unrestricted coordinate gives each classical endpoint error at most \(C\|S\|_\infty T/(L+1)\); alternatively bounding \(K_T\) by \(T^2\) and factorizing the endpoint and majorant integrals gives at most \(C\|S\|_\infty T^2(w_A+w_J+1/L)/L\). Both the true and classical sharp-window errors are trapped by these bounds. Consequently
\[
 \operatorname{tr}_N(P_A B P_J B)=
 \int_{A\times J}K_T(\theta-\phi) S(\theta-\phi)\,d\theta\,d\phi+
 O_\tau\!\left(\min\{T/L,\ T^2(w_A+w_J+L^{-1})/L\}+N^{-\epsilon'}\right).
                                                                                 \tag{6}
\]
Taking \(J=A^c\) is legitimate with disjoint endpoint conventions.

Here the Haar overlap at fixed phase difference \(u\) is \(\min(\|u\|,r)\), where \(\|\cdot\|\) is distance in turns to the nearest integer. In the integral (6) use evenness; on \(0<u\le1/2\) replace \(S(u)/\sin^2\pi u\) by \(v/(\pi^2 u^2)\), with error \(O_\tau(1/u)\). The resulting integrated error is bounded uniformly because \(\min(u,r)\le u\). On \(0<u<r\),
\(\int_0^r \sin^2(\pi Tu)\,du/u=\tfrac12\log(1+Tr)+O(1)\), by splitting at \(Tu=1\) and integrating the cosine term by parts. On \(r<u<1/2\) the majorant \(r/u^2\) is integrable with mass at most one. Since \(T/L=O(1)\), this proves (1).

For \(J=A,\ w\le1/2\), the overlap is \((w-\|u\|)_+\). Uniformly on its support, \(S(u)=v[1+O_\tau(w)]\) since \(v>0\), and \((\pi u/\sin\pi u)^2=1+O(w^2)\). Substituting \(t=Tu\) in the reference integral gives \(vTw g(Tw)[1+O_\tau(w)]\). If \(Tw\le1\), the reference size is \(\asymp_\tau (Tw)^2\); use the second bound of (6), and its relative error is \(O((wL)^{-1})\) when \(wL\to\infty\). Also the polynomial remainder divided by \((Tw)^2\) tends to zero as \(w\gg1/L\) and \(T\ge1\). If \(Tw\ge1\), the reference is \(\asymp_\tau Tw\); the first bound of (6) suffices. Sharp counts give \(n_A/(Nw)\to1\), proving (3). The properties of \(g\) follow by rescaling at zero and monotone convergence using \(\int_\mathbb R(\sin\pi t/(\pi t))^2dt=1\).

For (2), take an eigenbasis \(u_i\) of the actual compression on \(\operatorname{ran}P\), its eigenvalues \(a_i\), and an eigenbasis \(v_j\) of \(B\) with eigenvalues \(b_j\). Coupling with masses \(n_A^{-1}|\langle v_j,u_i\rangle|^2\) gives the empirical compressed spectrum as first marginal and the full *phase-conditional second measurement* as second. The exact mean-square cost, at the central scale, is
\[
 \frac1{Tn_A}\sum_i\|(B-a_i)u_i\|^2
       =\frac{\|(1-P)BP\|_{\rm HS}^2}{Tn_A}
       \ll_\tau \frac{\log(2+Tr)}{Tw}.                                         \tag{7}
\]
For \(Tw\to\infty\) one has \(wL\to\infty\). The phase theorem and its proof work without change for any \(T\to\infty,\ T\le c_T\log N\): all symbolic and tilt constants were upper bounds in \(T\), and the classical Gaussian/pressure estimates need only \(T\to\infty\). Markov's inequality at displacement \([\log(2+Tr)/(Tw)]^{1/3}\), plus bounded Gaussian density, proves (2). Scalar Jensen in the compression eigenvectors gives \(\operatorname{Tr}_{\operatorname{ran}P} e^{s C_A}\le\operatorname{Tr}(P e^{s B})\), for positive or negative real \(s\). This gives uniform exponential integrability at central scale and the upper large/moderate-deviation results, just as for Floquet diagonals in the phase theorem. It does not identify a lower large-deviation rate for the compression.

**Scope.** The Dirichlet-kernel boundary logarithm is the standard Fourier-projection mechanism (the universal sine-kernel integral occurs here as elementary Fourier analysis); it is not evidence that the actual Floquet eigenphases form a sine process. The model-specific content is its physical coefficient for the literal quantum Birkhoff edge and the resulting phase compression law/crossover, with no spectral-gap or nondegeneracy assumption. No individual choice of Floquet eigenstate need have a Gaussian diagonal.
