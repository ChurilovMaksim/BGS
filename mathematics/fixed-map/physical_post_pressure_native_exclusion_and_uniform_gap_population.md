# The full physical Fourier-decay edge: strict pin exclusion and uniform ground-state arc population

For the unheated, zero-characteristic unitary \(U_N=e^{iN10^{-80}A_N}M_N\) at all odd dimensions put \(p_m=\operatorname{Tr}U_N^m\) and \(\mu_N=N^{-1}\sum_j\delta_{\theta_j}\) on the angular circle of circumference \(2\pi\), counting all multiplicities. We use the actual Fourier-decay theorem of TRACE-651, not just its published headline: see §6, (L12) and the paragraph following it of the raw Leclerc pressure proof. With its half pressure \(P>0\), there are fixed \(\Lambda_-<1/P<\Lambda_+\), \(b_0>0\), such that
\[
 |p_m|\le Ce^{Pm}\quad(1\le m<\Lambda_-\log N),\qquad
 |p_m|\le Ce^{Pm}N^{-b_0}\quad(\Lambda_-\log N\le m\le\Lambda_+\log N).
 \tag{1}
\]
The project proof supplies this native input via Leclerc's *Fourier decay of equilibrium states and the Fibonacci Hamiltonian*, [arXiv:2507.23731v2](https://arxiv.org/abs/2507.23731v2); the external paper is not itself a theorem about these quantum traces. No new uniformity, numerical value for its non-effective constants, or extension of its time range is assumed. The headline cut \(1/P+a_0\) used \(Pa_0<b_0/2\) and \(1/P+a_0<\Lambda_+\). Write
\[
 c_*=\min\{\Lambda_+,(1+b_0)/P\}>1/P+a_0,\quad
 K=\lfloor c_*\log N\rfloor,\quad h=\pi/(K+1),\quad M=N/K .
 \tag{2}
\]
Here \(c_*\) is the edge for these particular admissible constants, not an optimal native exponent. TRACE-2568 already uses the headline cut and proves a strict leading-gap improvement, a higher-band sampling frame, and excludes saturation of the shorter pressure-scale cluster load on the tower. We do not claim those headlines as new. Here the full (L12) edge is strictly larger even than that cut; the endpoint Fourier-coefficient estimates, sharp positive-ratio bounds, explicit all-center arc load and finite gap remainder below remain distinct.

**Endpoint concentration, pin coefficient and exclusion.** Uniformly in phase, the normalized Fejér convolution of order \(K\) differs from its mean by \(O(1/K)\). At the literal interior radial parameters \(0<a<b\), with unfolded levels \(y_j=N\theta_j/(2\pi)\), single uniform common origin \(x\), and
\[
 Z_N(x)=\exp[-\textstyle\sum_j Q_N(x-y_j)],\quad
 Q_N(t)=\log\frac{\sinh^2((b+a)/(2N))+\sin^2(\pi t/N)}
                       {\sinh^2((b-a)/(2N))+\sin^2(\pi t/N)},
\]
one has for \(1/2<\gamma\le1\)
\[
 \liminf \sqrt{N/\log N}\,\mathbb E[(1-Z_N)^\gamma]
 \ \ge\ \sqrt{c_*}\,C_\gamma,\qquad
 C_\gamma=\int_{\mathbb R}(1-e^{-ab/(\pi^2t^2)})^\gamma\,dt .
 \tag{3}
\]
For \(\gamma=1/2\), the same inequality with an additional divisor \(\log(N/\log N)\) on the left has right side \(\sqrt{a b c_*}/\pi\). In particular the linear deficiency coefficient is at least \(2\sqrt{ab c_*/\pi}\), **strictly** exceeding \(2\sqrt{ab/(\pi P)}\); near-equality at the absolute-pressure scale is ruled out, not left as an alternative. This is not a size-independent pin separation.

Indeed, write \(\delta_-=1-P\Lambda_->0\). For all lower clocks in (1), \(|p_m|/N\le C N^{-\delta_-}\). At a later clock \(m=K-j\) in (1),
\[
 |p_{K-j}|/N\le Ce^{-Pj}N^{P c_*-1-b_0}\le Ce^{-Pj}.
 \tag{4}
\]
Thus \(\sum_{1\le m<K}(1-m/K)|p_m|/N=O(KN^{-\delta_-}+K^{-1}\sum_{j\ge1}j e^{-Pj})=O(1/K)\), including the **full edge** (no log-log retreat). The Fourier expansion of the nonnegative Fejér kernel proves the first assertion. Apply the Fejér capacity and rigidity theorem of the companion, under its precise weighted criterion, with this \(K,M\): equivalently, the Fejér bound caps the mass in every unfolded radius \(2M/\log M\) by \((1+o(1))M\); padded concavity then bounds \(\mathbb E[(1-Z_N)^\gamma]\) below by \(B^{-1}\int_{-M/\log M}^{M/\log M}(1-e^{-B Q_N(t)})^\gamma dt\), \(B\sim M\). Rescale \(t=\sqrt B\,u\) or integrate the \(1/|u|\) shell at the endpoint. This gives (3) and its half-order version.

For every \(H\sim c\log N\), \(0<c<c_*\), the actual diffraction \(\nu_H=N^{-2}\sum_{m\in\mathbb Z}|p_m|^2\delta_{m/H}\), restricted in the sense of compactly supported tests to \((-c_*/c,c_*/c)\), converges vaguely to \(\delta_0\). Indeed, on \(0<|m|\le tH\) for any \(0<t<c_*/c\), (1) gives a uniform negative power of \(N\) after normalization by \(N\); there are only \(O(\log N)\) terms. In particular open neighborhoods of a first Bragg peak at \(+1\) or \(-1\) strictly inside that hole carry asymptotically zero, rather than one, total mass as long as they exclude zero. Thus both the original pressure-scale near-extremal pin and its first diffraction peak are excluded on the actual map without any subsequence exception. There is also uniform translated packing: any integer block of width at most \(tH\) yields \(\sum_j|\langle X,U_N^j\rangle_{\rm HS,n}|^2\le(1+o(1))\|X\|_{\rm HS,n}^2\) for every \(X\) (normalized Hilbert--Schmidt norm/inner product). The diagonal Gram entries are one; every off-diagonal entry is \(p_{j-k}/N\), so its absolute error row sum is \(o(1)\). This latter statement in isolation is the argument of TRACE-1558; it is not the Bragg exclusion beyond the pressure edge.

**Uniform individual gap and population at the endpoint.** Every actual unheated circular gap, including an isolated exceptional one, has length at most
\[
        \frac{2\pi}{K+1}+O(K^{-2}).                         \tag{5}
\]
More strongly, uniformly in the center and at any fixed width ratio \(v>1\), every open angular arc \(I_{v h}\) of halfwidth \(v h\) contains
\[
 \# I_{v h}\ \ge\
 \left(\frac{\pi^2}{8}(1-v^{-2})+o(1)\right)\frac{N}{K}.
 \tag{6}
\]
The estimate is uniform also for \(v\) in compact subsets of \((1,\infty)\). In particular every arc of the **old** pressure-cell width \(2\pi P/\log N\) holds a positive constant times \(N/\log N\) actual levels uniformly, not just a single level. This addresses all arc centers at a time, without an origin average; it is a mesoscopic conclusion, not microscopic number variance.

For a proof let \(z=e^{it}\), measuring the angle from any center, and use the normalized path ground state
\[
 d_\ell=\sqrt{2/(K+1)}\,\sin((\ell+1)h),\quad
 S(z)=\sum_{\ell=0}^{K-1}d_\ell z^\ell,\quad
 B_K=\|S\|_\infty^2=\frac{2}{K+1}\cot^2(h/2).
\]
Here \(\sum d_\ell^2=1\), \(d_\ell=d_{K-1-\ell}\le(\ell+1)d_0\), \(d_0^2=O(K^{-3})\). The path eigenvector recurrence gives the exact Laurent identity
\[
 (\cos t-\cos h)S(z)=\tfrac12 d_0(z^{-1}+z^K).
 \tag{7}
\]
Hence \((\cos t-\cos h)|S|^2\) has zero constant and its positive coefficient at \(m=K-j,\ 0\le j<K\), is \(d_0d_j/2=O((j+1)K^{-3})\). The positive coefficient of \(|S|^2\) at \(m=K-j,\ 1\le j<K\), is bounded by
\[
 \sum_{\ell=0}^{j-1}d_\ell d_{\ell+K-j}
 \le d_0^2\sum_{\ell=0}^{j-1}(\ell+1)(j-\ell)=O(j^3 K^{-3}).
 \tag{8}
\]
Each of these two trigonometric polynomials has every coefficient bounded by an absolute constant (for the first also by (7)). Against the rotated measure \(\mu_N\), the contribution of the early positive and negative frequencies in (1) is \(O(KN^{-\delta_-})\); using (4) and (7)--(8) for the later frequencies yields bounds **uniform in the center**
\[
 \int(\cos t-\cos h)|S|^2d\mu_N=O(K^{-3}),\qquad
 \int |S|^2d\mu_N=1+O(K^{-3}).                             \tag{9}
\]
If an open centered arc of halfwidth \(\alpha\) is empty, the support has \(\cos t\le\cos\alpha\), including boundary labels. Therefore \(\cos\alpha\ge\cos h-O(K^{-3})\); since \(1-\cos t\asymp t^2\) for \(0\le t\le\pi\), this first forces \(\alpha=O(K^{-1})\) and then \((\alpha-h)_+=O(K^{-2})\) by integrating \(\sin t\gtrsim h\) when \(\alpha>h\). This proves (5). For any centered arc \(I_\alpha\), the same test \((\cos t-\cos\alpha)|S|^2\) is nonpositive on its complement, zero at its ends, and at most \(B_K(1-\cos\alpha)\) inside. For \(h\le\alpha\le\pi\), (9) gives
\[
 \mu_N(I_\alpha)\ge
 \frac{[(\cos h-\cos\alpha)(1-O(K^{-3}))-O(K^{-3})]_+}
 {B_K(1-\cos\alpha)}.
 \tag{10}
\]
At \(\alpha=vh\) use \(B_K/K\to8/\pi^2\) and \((1-\cos h)/(1-\cos(vh))\to v^{-2}\). Equations (5)--(6) follow. Neither exact trigonometric-design moments nor a gap-free quantization is assumed.

**Sharp envelope obstruction on every odd dimension.** The edge in (5), the constants in (3) including the half moment, and the inability to push the diffraction hole past \(c_*/c\) cannot be improved from the two inequalities (1) alone. For any large odd \(N\), let \(G=K+1\), \(t=N\bmod G<G\), \(s=\lfloor N/G\rfloor-t\ge0\), so \(N=sG+t(G+1)\). Take \(s\) complete \(G\)-clocks and \(t\) complete \((G+1)\)-clocks; rotate each grid by a different generic turn of absolute value \(<e^{-N}\). These configurations are simple, with a possible common rotation to prescribe the determinant. Exactly \(p_m=0\) for \(1\le m<G\). For \(m\ge G\) in the upper range of (1), either there are no such \(m\) because \(c_*=\Lambda_+\), or \(e^{Pm}N^{-b_0}\ge N\). All lower-clock absolute bounds hold. The gap immediately after the near-zero cluster is at least \(2\pi/(G+1)-O(e^{-N})\); \(p_G/N\to1\) in modulus since \(sG=N-O(G^2)\). The repeated dominant grid alone folds the pin to \(e^{-sQ_{N/G}((N/G)u)}\) under a uniform turn \(u\), by factorizing the \(G\)th roots; tiny rotations are negligible by the finite profile derivative bound (or direct differentiation). With \(s/(N/G)\to1\), rescaling and the logarithmic endpoint integration in the companion attain precisely (3). The \(O(G^2)\) remaining levels change the mean deficiency by \(O(G^2/N)\) at first order by the integrable estimate \(1-e^{-Q_N}\le C/(1+d_N^2)\), and by \(O((G^2/N)^\gamma)\) at \(0<\gamma\le1\) by concavity and Hölder continuity. This error is negligible after the displayed normalizations, also at \(\gamma=1/2\) since \(G\asymp\log N\). If a nonzero trace at every positive integer is desired, a further generic individual splitting of size \(<e^{-2N}\) opens every exact zero and preserves (1) with a fixed constant: for \(m\le\Lambda_+\log N\) the trace perturbation is \(O(N m e^{-2N})\); the gap/pin/diffraction bounds are unchanged. These are comparison arrays, not the native map. The construction does not exclude using *additional* dynamical information to go further, and no claim of optimality is made for the coefficient in (6). The original signed Heisenberg limit and weak Sine law are not decided by these mesoscopic exclusions.
