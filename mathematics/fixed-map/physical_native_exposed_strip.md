# The exposed coupling-frequency strip has negligible total variation

Registered scope: **BGS-TRACE-913**.

In the exact physical four-fibre gauge of [TRACE-610](physical_native_four_fibre_cross_color.md), let \(N\) be odd, \(M_N\) the common bare cat and \(A_w\) the four half-shift symbols. For each participating canonical clock
\[
 P_{w,m}(t)=\left|\mathrm{Tr}(e^{iNtA_w}M_N)^m\right|^2
\]
is continued as its algebraic finite exponential polynomial in \(t\), and \(\Delta_w=\max\operatorname{spec}A_w-\min\operatorname{spec}A_w\). For any fixed \(B>0\), the total variation of the coefficients at frequencies \(|\nu|\ge Nm(\Delta_w-10^{-4})\) is \(O_B(\exp(-B N\log N))\) for \(m/N\in[5/4,7/4]\). For the weighted polynomial on the common canonical band the same bound holds in the common strip \(|\nu|\ge N m_*(\max_w\Delta_w-10^{-4})\), where \(m_*\) is the highest participating clock. It contains the maximum-clock exposed frequencies used in [TRACE-618](physical_native_four_fibre_all_odd_exposed_edge.md), but not necessarily the individual extreme frequencies of all earlier clocks. The strip stays negligible on each complex region \(|\Im t|\le C\log N/N\) for fixed \(C\). No estimate of the signed bulk at literal \(t=\tau\) is asserted.

## 1. High-symbol region and its one-step exclusion

For the unshifted ordinary semiclassical symbol write \(u=1+\cos(14\pi q)\), \(v=1-\cos(2\pi q)\), and \(e^{i\alpha}=(-3+4i)/5\), with \(0<\alpha<\pi\). Then
\[
 g=.9-(2-u)[1-(2-v)(.1+.01\sin(2\pi q))]
             +.01uv\cos(2\pi p-\alpha).
\]
The two-sided inequality \(g\le .94-.78(2-u)\) follows from \(0\le u,v\le2\). At \(g\ge .936\), the positive term forces \(uv\cos(2\pi p-\alpha)\ge3.6\), hence \(v\ge1.8\) and \(\cos(2\pi p-\alpha)\ge .9\). The prior upper bound gives \(2-u\le1/195\). The finite trigonometric margins in the replay give \(q\) within .0024 of a \(j/7\) and \(q\in(3/8,5/8)\), so only \(j=3,4\) occur, yielding \(q\in(.426,.574)\). The momentum bound gives \(p\in(.28,.425)\) using \(\alpha\in(2.214,2.215)\) and \(\arccos(.9)<.452\).

The physical linear cat \(L(q,p)=(3q-4p,-2q+3p)\) has \(q'\in(-.422,.602)\) on that rectangle. For \(q'\bmod1\) also to be high its lift must lie in \((.426,.574)\), since a putative negative lift is at most \(-.426\). Then \(p'=(q-3q')/4\in(-.324,-.176)\), which reduces into \((.676,.824)\), outside the high momentum interval. This proves strict disjointness of \(\{g\ge.936\}\) and its cat image. The same holds for all translated symbols because \(L\) commutes on the torus with the four half translations. At \(q=3/7,p=\alpha/(2\pi)\), \(g=.9+.02(1+\cos(\pi/7))>.938\), with the corresponding witnesses by translation. A compactly supported sampled bump on a position interval of radius \(N^{-1/2}\), multiplied by the momentum character, has expectation of each fixed Weyl symbol tending to its value at that point: a fixed lattice translation perturbs the normalized envelope by \(O(N^{-1/2})\), and position modulation varies by \(O(N^{-1/2})\) on the support. Thus \(a_{\max}(w)>.9375\) eventually on all four fibres.

## 2. Spectral cutoff and coefficient accounting

Take \(\chi\in C_c^\infty((.936,3))\) equal to one on \([.937,2]\), and let \(P\) be the exact spectral projection of \(A_w\) onto eigenvalues at least .937. Then \(P\chi(A_w)=P\) since the generator norm is less than two. Smooth Weyl functional calculus gives for any fixed \(K\)
\[
 \chi(A_w)=\sum_{j=0}^{K-1}N^{-j}\operatorname{Op}_N(a_{j,w})+O_K(N^{-K})
\]
in operator norm, with each \(a_{j,w}\) supported where \(g_w\) lies in \(\operatorname{supp}\chi\). In this torus setting the support assertion follows directly by applying the Fourier formula for \(\chi(A_w)\): solve the Weyl-product Duhamel expansion for \(e^{itA_w}\), with zeroth symbol \(e^{itg_w}\). Higher symbols are finite sums of \(e^{itg_w}\) times polynomial factors in \(t\) and derivatives of \(g_w\), so Fourier integration produces derivatives of \(\chi(g_w)\). The fixed-order remainder has polynomial growth in \(t\) from real unitary Duhamel and finite symbol seminorms, and integrates against the Schwartz Fourier transform of \(\chi\). The operator composition expansion follows by Taylor expanding the Weyl Fourier product with rapidly decreasing coefficient envelopes. No symbolic regularity of the sharp projection \(P\) is required.

Exact cat Egorov transports one cutoff, then strict disjointness kills every local bidifferential product; hence \(\|\chi(A_w)M_N\chi(A_w)\|=O_K(N^{-K})\). Consequently \(\|PM_NP\|=O_K(N^{-K})\). In an eigenbasis of \(A_w\), expand the two cyclic traces, keeping algebraic monomials before grouping frequencies. A positive atom satisfying \(\nu\ge Nm(\Delta_w-10^{-4})\) has sum of plus-side deficits from the maximum at most \(10^{-4}m\), since minus-side deficits from the minimum are nonnegative. Every label below .937 costs at least .0005, so at most \(m/5\) plus vertices are low. At least \(3m/5\) adjacent cyclic plus transitions are high-to-high. Their factors are \(O_K(N^{-K})\), and every other matrix element has modulus at most one. There are at most \(N^{2m}\) monomials, giving the stated arbitrary-\(B\) bound by taking fixed \(K\) large enough for \(B\). Real squared traces give the negative strip by conjugation. Grouping equal frequencies can only decrease total variation. The common strip is a subset of the individual strips since \(m\le m_*\) and \(\Delta_w\le \max\Delta_w\). The band has \(O(N)\) clocks and bounded weights. Because \(|\nu|=O(N^2)\), the bounded imaginary region costs at most an absorbable factor \(\exp(O(CN\log N))\).

## 3. Exact nonvanishing lies in the bulk as well

On \(N=41^n\) and for each fixed nonzero rational zero-sum contrast, the compact-window derivative proved in [TRACE-911](physical_native_compact_contrast.md) has, after a fixed denominator times \(N^3\), a nonzero algebraic-integer numerator in \(\mathbb Q(i,\zeta_N)\). Its conjugates are \(O_\gamma(N^4)\), and the degree is at most \(2\varphi(N)\). The integral norm therefore bounds its designated absolute value below by \(\exp(-(8+o(1))N\log N)\) after scaling back. The derivative of the removed strip, with a common global threshold, is bounded by the strip coefficient mass times \(O(N^2)\), negligible even on this scale. The bulk exponential polynomial thus has a nonzero derivative for large \(N\), independently of the older exact edge exposure. Lindemann–Weierstrass again makes the bulk value at the literal coupling transcendental. The derivative floor need not hold uniformly for \(N\)-dependent contrasts with unbounded rational heights, and exerts no useful lower bound on the real bulk value or its limiting sign.
