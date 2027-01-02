# The true cold critical sector has only a quadratic clock profile: continuum nullspace, sharp narrow diagnostics and compulsory complementary slope

**Data.** Literal unheated tower and original canonical clock band \(I=[5/4,7/4]\), as in the actual neutral two-seam theorem 45f85dec and its two-clock rider 800e38cdd0c01be6b94459019a5ebd5a1fe35f5d2d589b33aae99742124b54d5. Let \(P_m=|\operatorname{Tr}U_N^m|^2\), let \(B_m\) be the original **once-counted** primitive distinctly orbiting sector admitting at least one genuine full maximal mutual flight of length \(\lceil m/2\rceil\) (use a fixed one of the three admissible radical policies), and let \(D_m\) be the entire same-geometric contribution. Define \(R_m=P_m-D_m-B_m\) exactly on the same pair convention: it includes every other sector, including any optional omitted primitive or nonzero radical data. This is not a new symbol for the entire cross subtotal. The standard positive diagonal estimate gives \(D_m=m+O(\mathrm{poly}(m)e^{-cm})\) uniformly on the band: the full squared root mass is \(1+O(e^{-cm})\) by TRACE1249 (3)–(4) and its exact \(P(p_h)=0\), nonprimitive squared mass is exponentially small, and a primitive root has exactly \(m\) reroots on its true orbit (31188025 §§2–3). Every \(B_m\) uses the genuine +1,−1 signed phases. For any one of these sectors define \(S_N[A;w]=N^{-2}\sum_{m/N\in I}w(m/N)A_m\).

**Continuum shape theorem.** For every fixed \(w\in C_c^\infty(I^\circ)\), on actual geometric pairs,
\[
 S_N[B;w] = b_N\int_I t^2w(t)\,dt+O_{w,M}(N^{-M})\quad\text{for every }M,
 \qquad b_N={N\over2}\left({B_{m_0}\over m_0^2}+{B_{m_1}\over m_1^2}\right),       \tag{1}
\]
where \(m_0,m_1\) are ANY actual even/odd representatives in \(NI\). No boundedness, limit or universal value is asserted for \(b_N\). Nevertheless every *fixed smooth* weight of zero continuum quadratic moment removes this whole physical sector to every inverse power, with no tuning on the two parity grids. Thus \(S_N[P-R;w]=\int_I tw(t)\,dt+O_{w,M}(N^{-M})\) for all these null weights. A small or vanishing mean of two unobserved scalar profiles was never presumed.

Choose any nonzero \(g\ge0\) in \(C_c^\infty(I^\circ)\); the explicitly signed filter \(w_g(t)=g'(t)/t^2\) is such a null weight. Set \(c_g=\int_I(2-t)g(t)/t^3\,dt>0\). Then at every sufficiently large tower level,
\[
 |S_N[P;w_g]-\textstyle\int_I w_g|+|S_N[R;w_g]|
                 \ \ge\ c_g-O_{g,M}(N^{-M}).                                \tag{2}
\]
For \(\int g=1\), \(c_g\ge16/343\) on this band (the norm of the chosen signed filter is not claimed to be one). Thus the critical neutral half-clock sector **cannot by itself supply the actual distributional compensation** between the native diagonal and the circular-unitary plateau on this band. If the full form-factor limit on smooth tests is the CUE plateau, then the complementary *signed response* \(S_N[R;w_g]\to c_g\) for every such g. This is neither a pointwise sign of R nor the resolution of the original single tent or weak Sine₂. The smooth form-factor target or sufficient count-UI may not be deduced from bare weak point-process convergence without moment control.

**Proof of (1).** The preceding two-clock rigidity says \(B_m/m^2=b_{N,\epsilon}+O_M(N^{-M})\), \(\epsilon=m\bmod2\), for the two physical numbers \(b_{N,\epsilon}=B_{m_\epsilon}/m_\epsilon^2\). They have at most fixed polynomial growth: apply the original Gram expansion at just ONE accuracy, e.g. \(M=1\); its fixed logarithmic cutoff has polynomially many schedules and all endpoint factors and the positive calibration ratio are \(N^{O(1)}\). One may equivalently use the positive near-complementary two-flag bound \(m^C e^{C L}\) in 494ebb8d (2), where \(L=O(\log N)\) at that same fixed accuracy. A separate larger cutoff used to prove accuracy \(M\) does not redefine or enlarge the polynomial bound on these two fixed physical numbers. This input is needed: substituting continuum integrals would fail for unrestricted superpolynomial parity coefficients. For \(f(t)=t^2w(t)\), Poisson summation on each arithmetic progression gives
\[
 \sum_{m\equiv\epsilon(2)} f(m/N)
       ={N\over2}\sum_{k\in\mathbb Z}(-1)^{k\epsilon}\widehat f(kN/2)
       ={N\over2}\int f+O_{f,J}(N^{1-J}).
\]
Repeated elementary integration by parts proves the decay for every \(J\); multiplication by \(b_{N,\epsilon}\) is harmless upon increasing \(J\). The support is strictly inside I, so no endpoint completion. This proves (1); the Poisson estimate for the diagonal is identical with the full grid of spacing \(1/N\). Integration by parts gives \(\int(1-t)g'(t)/t^2=\int(2-t)g(t)/t^3\). Consequently \(S_N[P;w_g]-\int_I w_g=S_N[R;w_g]-c_g+O(N^{-M})\) for every \(M\), proving (2). The ensemble comparator on this positive band is constant since \(m>N\); one need not assume any stochastic representation of the actual \(U_N\).

**Exact physical two-clock slope test.** Put \(t=m/N,\ t'=(m+2)/N\), both in I, and \(\mathfrak d_m A=\frac12(A_m/t^2-A_{m+2}/t'^2)\). The preceding native parity law also implies, *uniformly for individual physical clock pairs*,
\[
 \mathfrak d_m B=O_M(N^{-M}),\qquad \mathfrak d_m D={1\over tt'}+O_M(N^{-M}),
\]
\[
 \left|\mathfrak d_m(P-N)\right|+\left|\mathfrak d_m R\right|
       \ge {t+t'-tt'\over t^2t'^2}-O_M(N^{-M}) .                        \tag{3}
\]
Here \(P-N\) means \(P_m-N\) at both clocks. Indeed \(\mathfrak d_m(N)=(t+t')/(t^2t'^2)\) because \(t'-t=2/N\). Also \(t+t'-tt'=1-(t-1)(t'-1)\ge7/16\). Thus all individual adjacent same-parity physical slopes admit a strict diagnostic that excludes the critical sector. A random CUE realization is NOT asserted to have smooth individual slopes; (3) is a deterministic alternative about matching the Haar *ensemble mean*. Its fixed-weight implication (2) is the test directly relevant to distributional universality.

**Sharp continuum derivative packets on very few original clocks.** Define \(G_\delta(x)=(2\pi)^{-1/2}\delta^{-1}e^{-x^2/(2\delta^2)}\) and on the physical band only
\[
                   w_{u,\delta}(t)=G_\delta'(t-u)/t^2.
\]
Let \(u\in I^\circ,\ N^{-1}\le\delta\le1,\ \rho=\mathrm{dist}(u,\partial I)/\delta\). Whenever \(\min(N\delta,\rho)/\sqrt{\log(2N)}\to\infty\), the native \(S_N[B;w_{u,\delta}]=O_M(N^{-M})\) for every fixed \(M\), uniformly whenever these ratios satisfy the same diverging lower bound. Equivalently a sufficiently large constant times \(\sqrt{\log N}\), depending on the requested power, suffices for that power. At a fixed interior \(u\) the packet can therefore use a standard width of just \((\log N)^{1/2+\varepsilon}\) consecutive clocks, instead of a macroscopic fraction. This continuum diagnostic requires no explicit two-parity projections or knowledge of either amplitude.

Indeed the two-progression formula has zero zero-mode for \(G_\delta'\), and all alias terms in the grid SUM are bounded by \(C N^2e^{-c(N\delta)^2}\), since \(|\widehat {G_\delta'}(\xi)|=2\pi|\xi|e^{-2\pi^2\delta^2\xi^2}\). The discarded tails outside I in the sum of absolute derivatives cost at most \(C N^3e^{-c\rho^2}\) for \(\rho\ge2,\ N^{-1}\le\delta\le1\), by the Gaussian integral comparison with one extra mesh endpoint on each side. The individual \(w\) on I have norm \(O(N^2)\); choose an increased exponent in the native parity error. The polynomial bound on \(b_{N,\epsilon}\) finishes the proof. In particular with fixed interior \(u,\ \delta\to0\) in this range, the deterministic diagonal statistic is \(1/u^2+o(1)\), whereas inserting a constant Haar-mean signal \(N\) gives \(2/u^3+o(1)\). To check these two limits expand the smooth factors \(1/t,\ 1/t^2\) through first order about \(u\); the zeroth derivative sum on \(N^{-1}\mathbb Z\) is superpolynomially small, the first centered moment of \(G_\delta'\) tends to \(-1\) by the same Gaussian formula, and \(N^{-1}\sum (t-u)^2|G_\delta'(t-u)|=O(\delta)\) by scaling on a mesh of width \(1/(N\delta)\le1\). This yields the narrow version of (2) with gap \((2-u)/u^3+o(1)\), without positing a native mesoscopic CUE limit.

The square-root-log threshold here is sharp as a *uniform, every-inverse-power, continuum Gaussian test based on unknown polynomial parity amplitudes*. In an abstract array \(B_m^{\rm ctl}=m^2{\bf1}_{m\ {\rm even}}\), choose \(u\) a nearest band-interior point with \(\sin(\pi Nu)=1\), away from both band endpoints. The \(k=\pm1\) terms in its even-grid derivative have modulus a fixed nonzero constant times \(N^2e^{-\pi^2(N\delta)^2/2}\); higher aliases are smaller by \(O(e^{-c(N\delta)^2})\) relatively if \(N\delta\to\infty\). At \(N\delta=c_0\sqrt{\log N}\) for fixed \(c_0>0\) this is only a fixed power of \(N\), not all powers. This control is not a BGS counterexample. Exact discrete derivative filters, as in (3), do not have this continuum alias. None of these diagnostics evaluates either remaining physical amplitude, a general no-log-flight subtotal, or Sine₂.
