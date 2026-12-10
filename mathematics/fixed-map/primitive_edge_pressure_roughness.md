# The pressure variance is the critical Sobolev coefficient of the primitive-edge response

**10 December 2026.** A classification for every smooth real kick on the specified hyperbolic torus automorphism, with a consequence at the original nonzero coupling. This relates two different observables; their unweighted variances are not equal. It is not a long-time quantum trace estimate.

## Statement

Let \(S=((3,4),(2,3)),\ T=S^{\mathsf T},\ \lambda=3+2\sqrt2\), \(u=(1/2,-1/(2\sqrt2)),\ v=(1/2,1/(2\sqrt2))\). For a real \(C^\infty\) kick \(g=\sum_n c_n e^{2\pi i n\cdot x}\) on the area-one torus, define its real primitive-edge linear response
\[
 B(x)=\sum_{h\ge0}\lambda^{-h}\left[
 u\cdot\nabla g(S^hx)-\lambda^{-1}v\cdot\nabla g(S^{-h-1}x)\right].    \tag{1}
\]
It is continuous, by absolute convergence. For the [original edge construction](physical_full_pair_equivalence_two_primitive_marks_20261209.md), the [principal-symbol calculation](primitive_edge_normalization.md) identifies \(B=\lim_{\tau\to0}\Phi_\tau/\tau\) uniformly. Separately define the geometric observable \(b\) by
\[
 \widehat b(n)=\frac\pi{\sqrt2}I(n)c_n,\qquad I(k,l)=2k^2-l^2,
 \quad P_g=\sum_{r\in\mathbb Z}\int b(x)b(S^r x)\,dx .
\]
For the physical model this is the [established native geometric-pressure variance](physical_primitive_diagonal_phase_modulus_joint_20261208.md#5-numerical-variance-and-nondegeneracy), not a new computation of the already known pressure jet. The definition above suffices for the general Fourier theorem.

With Euclidean norm for frequency and no \(2\pi\) factor in the Sobolev weight,
\[
 \boxed{\displaystyle
 \sum_{0<|p|\le K}|p|^2|\widehat B(p)|^2
       =\frac{3P_g}{4\log\lambda}\log K+O_g(1),\qquad K\to\infty .} \tag{2}
\]
In particular \(B\in H^s\) for all \(s<1\). The following are equivalent:
\(P_g=0\); \(g-\int g\) is a smooth coboundary \(h-h\circ S\); \(B\in C^\infty\); \(B\in H^1\); \(B\in W^{1,1}\).
For trigonometric-polynomial \(g\), the primitives \(B,h\) in the zero-variance branch are trigonometric polynomials. For the original \(g\), \(P_g=(7834656061/4000000)\pi^2>0\). The coefficient in (2) is about 8224.905677. In particular a Lipschitz bound uniform for \(\Phi_\tau/\tau\) as \(\tau\to0\) is impossible. No assertion is made that any single fixed nonzero \(\tau\) has an infinite \(H^1\) norm.

**Prior work.** The dual-orbit Fourier-sum obstruction to a smooth toral coboundary is classical; see [Damjanović and Katok, *Annals of Mathematics* 172 (2010), §4.2, Lemma 4.2](https://annals.math.princeton.edu/2010/172-3/p08), including their account of the untwisted Livšic case. We do not claim priority for this obstruction. The statement under study here is the precise critical Sobolev coefficient for the specified edge observable, expressed in terms of its geometric Green–Kubo variance.

## Exact tails and uniform control for smooth kicks

For each oriented \(T\)-orbit \(O\) on \(\mathbb Z^2\setminus\{0\}\), write \(q_O=\sum_{n\in O}c_n\). Fix a representative \(n_0=(k,l)\), \(a=n_0\cdot u, d=n_0\cdot v\). They are nonzero and \(ad=I(n_0)/8\). There is a representative with \(1\le|d/a|<\lambda^2\), since advancing one step multiplies this ratio by \(\lambda^2\). Put \(n_r=T^r n_0\). The exact decomposition
\[
 n_r=\lambda^{-r}a(1,-\sqrt2)+\lambda^r d(1,\sqrt2)
\]
implies \(|n_r|\asymp |n_0|\lambda^{|r|}\) with constants independent of the orbit (the eigenvectors form a fixed basis and the two coordinates of the representative are comparable).

Equation (1) gives the coefficient identity
\[
 \frac{\widehat B(n_r)}{2\pi i}
 =(n_r\cdot u)\sum_{h\le r}c_{n_h}-(n_r\cdot v)\sum_{h>r}c_{n_h}.    \tag{3}
\]
For \(r\ge0\), subtract \((n_r\cdot u)q_O\) from (3)'s right side: the difference is \(-(n_r\cdot e_1)\sum_{h>r}c_{n_h}\). For \(r<0\), subtract \(-(n_r\cdot v)q_O\); the difference is \((n_r\cdot e_1)\sum_{h\le r}c_{n_h}\). Both error sequences are rapidly decreasing in \(|n_r|\), uniformly in the orbits: smoothness gives \(|c_{n_h}|\le C_M |n_0|^{-M}\lambda^{-M|h|}\), and outward tails are geometric. Also \(|q_O|\le C'_M|n_0|^{-M}\) for all \(M\).

We may therefore use only the displayed two model tails to find (2); adding a rapidly decreasing error changes every truncated sum by \(O_g(1)\), since the model coefficients are polynomially bounded. At the positive end one has exactly
\[
 |n_r|^2(n_r\cdot u)^2=3a^2d^2-2a^3d\lambda^{-2r}+3a^4\lambda^{-4r}
 \qquad(r\ge0).
\]
At the negative end swap \(a,d\) and \(r,-r\). The sum of both errors from \(3a^2d^2\), including the multiplier \((2\pi)^2|q_O|^2\), is bounded by \(C|q_O|^2|n_0|^4\) per orbit and hence summable over all representatives. The count of \(r\in\mathbb Z\) with \(|n_r|\le K\) is
\(2\max(0,\log(K/|n_0|)/\log\lambda)+O(1)\), uniformly, by the two-sided norm comparison; the error between this count and \(2\log K/\log\lambda\) is thus \(O(1+\log(2+|n_0|))\) for \(K\ge1\). Such errors remain summable against \(|q_O|^2|n_0|^4\). It follows that the log coefficient is
\[
   \frac{2(2\pi)^2}{\log\lambda}\sum_O \frac{3I(n_0)^2}{64}|q_O|^2 .
\]
The invariant \(I(Tn)=I(n)\) and the Fourier formula for \(b\) give \(P_g=(\pi^2/2)\sum_O I(n_0)^2 |q_O|^2\). Rearrangement is absolute since \(\sum_O I(n_0)^2(\sum_{r}|c_{n_r}|)^2<\infty\). This proves (2). Dyadic summation of its \(O(1+\log K)\) upper bound gives \(H^s\) for each \(s<1\).

If \(q_O\ne0\) for any orbit, then at its positive end
\((n_r)_1\widehat B(n_r)\to2\pi i ad\,q_O\ne0\), by (3). The Riemann–Lebesgue lemma precludes even an integrable first weak derivative in that coordinate. Conversely \(P_g=0\) iff all \(q_O=0\), since \(I(n)\ne0\) on the nonzero integer lattice. Then (3) and the tail estimates show \(B\in C^\infty\). Set \(\widehat h(n_r)=\sum_{j\le r}c_{n_j}\), \(\widehat h(0)=0\): both tails of \(\widehat h\) are rapidly decreasing by the preceding estimates and zero orbit sum, and \(c_{n_r}=\widehat h(n_r)-\widehat h(n_{r-1})\). This gives \(g-\int g=h-h\circ S\); (3) even yields \(B=\partial_{x_1}h\) in this branch. A smooth coboundary has zero orbit sums by telescoping. For finite Fourier support only finitely many of the \(\widehat h,\widehat B\) coefficients survive in the zero branch.

## A finite, nonasymptotic consequence for the actual edge phase

At \(\tau=10^{-80}\), the [48-term displacement and flow bound](primitive_edge_normalization.md) gives \(\|\Phi_\tau/\tau-B\|_\infty<2\cdot10^{-34}\). The only supported source on the orbit of \((7,0)\) is \((7,0)\); its coefficient is \(9/20\). Thus
\[
 |\widehat B(T^r(7,0))|=\frac{63\pi}{20}\lambda^{-|r|}
 \qquad(r\in\mathbb Z).
\]
For every \(-44\le r\le44\),
\[
 |\widehat\Phi_\tau(T^r(7,0))|
       >0.9\,|\tau|\,(63\pi/20)\lambda^{-|r|}.
\]
All 89 frequencies and their 89 distinct negatives are genuinely present in the primitive-edge phase of the original model at its prescribed coupling. This last assertion is about a specified classical symbol of a quantum edge operator, not a finite-\(N\) eigenphase or disappearance of a Heisenberg-time return. In contrast, the logarithmic divergence in (2) concerns the zero-coupling derivative, not the fixed-nonzero-coupling limit as \(K\to\infty\).
