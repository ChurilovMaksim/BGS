# Anchored and angular gap variances control the whole canonical band

**BGS-TRACE-796.** Use the canonical squared tent \(w(t)=16(1-4|t-3/2|)_+^2\), and define \(V_N=\sum_{m>0}w(m/N)|\operatorname{Tr}U^m/N|^2\) for any \(N\ge2\) unitary spectrum. All comparisons below include repeated eigenvalues. In particular they apply without a mask, average over the coupling, or change of strength to the original pinned \(U_N\).

For ordered phases in turns, counted with multiplicity and extended periodically, put \(x_{j,l}=N(\theta_{j+l}-\theta_j)\in[0,N]\), and set
\[
 A_N=\sum_{1\le l\le\lfloor N/2\rfloor}\frac{\mathbb E_j(x_{j,l}-l)^2}{l^2},
 \qquad
 Q_N(s)=\operatorname{Var}_{\rm origin} C_N(s),\quad 0\le s\le N,
\]
where \(C_N(s)\) counts eigenpoints in an unfolded half-open window of length \(s\) with uniform origin. Let \(Q_0(s)=\{s\}(1-\{s\})\) be the clock variance, and let \(G_N(s)=\sum_{k\in\mathbb Z}\Re\widehat w(s+kN)\). Then
\[
 \begin{split}
 V_N&\le576\pi^2 A_N,\\
 V_N&=\int_0^{N/2}G_N''(s)[Q_N(s)-Q_0(s)]\,ds\\
    &\le576\pi^2\int_0^{N/2}\frac{Q_N(s)-Q_0(s)}{1+s^2}\,ds .
 \end{split}                                                           \tag{1}
\]
The two inputs are actual finite-spectral variances; neither requires a minimum positive spacing or logarithmic small-gap bound. A physical anchored estimate \(\mathbb E_j(x_{j,l}-l)^2\ll\log(2+l)\), or an order-one bound on the displayed weighted angular excess, would give \(V_N=O(1)\). Neither physical estimate is established here.

## Anchored gap bound

The complete clock subtraction of [TRACE-795](physical_native_discriminant_band_criterion.md) uses only smooth \(G_N\) for this step, and remains exact at \(x=0,N\):
\[
 V_N=N^{-1}\sum_{j=0}^{N-1}\sum_{l=1}^{N-1}
 B_{G_N}(x_{j,l}\mid l),\qquad B_H(x\mid l)=H(x)-H(l)-H'(l)(x-l).
\]
Since \(G_N(N-x)=G_N(x)\), reverse pairs give identical Bregman terms. Bounding the sum over \(l\le N/2\) and doubling only overcounts an even midpoint in the absolute sum. Nonnegative Fourier coefficients give \(|G_N|\le G_N(0)\le8\): the exact value is 8 at \(N=2\), and for \(N\ge3\) the unimodal superlevel intervals give \(G_N(0)\le\int w+\max w/N=8/3+16/N\).

The Fourier derivative estimates are \(|G_N''|\le1152 f_N''\) from TRACE-795 and \(|G_N'|\le (384/\pi) f_N''\), where \(f_N''(x)=(\pi/N)^2\csc^2(\pi x/N)\). The latter follows since \(D^2(tw)\) has positive regular densities \(1536t-1280\) and \(1536t-1792\) on the two halves, a jump atom \(-384\) at \(3/2\), and zero endpoint jumps. Its total variation is 768. Summing the resulting \(u^{-2}\) Fourier decay over lifts gives the stated derivative bound.

For \(l\le N/2\) and \(|x-l|\le l/2\), the interval between \(l,x\) lies in \([l/2,3l/2]\), which gives \(\sin(\pi t/N)\ge\sin(\pi l/(2N))\ge\sqrt2\,l/N\) throughout it. Taylor's inequality then bounds the absolute Bregman remainder by \(288\pi^2(x-l)^2/l^2\). For \(|x-l|>l/2\), the difference of the two values is at most 16 and the tangent term is at most \(96\pi|x-l|/l^2\), since \(\sin(\pi l/N)\ge2l/N\). These give at most \((64+192\pi)(x-l)^2/l^2<288\pi^2(x-l)^2/l^2\). This proves the first inequality of (1). For example \(\limsup A_N<1/(216\pi^2)\) along an infinite physical subsequence would force a strict gap from \(8/3\), but this condition is not asserted.

If \(a_j=N\theta_j-j\) is taken modulo the periodic indexing and centered by its mean, then \(x_{j,l}-l=a_{j+l}-a_j\). With the \(1/N\)-normalized index Fourier transform, exact index Parseval gives
\[
 A_N=\sum_{r\ne0}|\widehat a(r)|^2 K_N(t_r),\qquad
 K_N(t)=\sum_{l\le N/2}\frac{4\sin^2(\pi tl)}{l^2},\qquad t_r=\min(r,N-r)/N .
\]
For \(1/N\le t\le1/2\), \(4t\le K_N(t)\le(4\pi^2+8)t\). For the lower bound keep \(l\le\lfloor(2t)^{-1}\rfloor\) and use the sine chord; for the upper bound split at \(\lfloor t^{-1}\rfloor\). Thus the controlling quantity is a fractional seminorm in **index-quantile coordinates**, not macroscopic angular equidistribution.

## Exact signed angular variance

For an ordered distinct-index pair of forward gap \(x\), the fraction of origins whose window of length \(s\) contains both is \(P_s(x)/N\), with \(P_s(x)=(s-x)_++(s-(N-x))_+\). This formula also holds at collisions (endpoints of windows are a null set). The diagonal terms contribute mean \(s\) to the second moment. Subtract the clock with the same mean; then
\[
 Q_N(s)-Q_0(s)=N^{-1}\sum_{j,l\ge1}\big(P_s(x_{j,l})-P_s(l)\big)\ge0,
\]
where the nonnegativity follows because the integer-valued count of mean \(s\) has minimum variance when supported on \(\lfloor s\rfloor,\lceil s\rceil\). The function \(\tfrac12\int_0^N G_N''(s)P_s(x)\,ds\) has second derivative \(G_N''(x)\) on the interior and is symmetric about \(N/2\); it therefore differs from \(G_N\) by a constant, including at the endpoints by continuity. The constant drops from the clock subtraction. Complementation gives \(Q_N(s)=Q_N(N-s)\), yielding the equality in (1).

The global Fourier bound is \(|G_N''|\le98\pi^2<1152\) for \(N\ge3\), by \(m/N\le7/4\) and the mass bound, and \(72\pi^2\) at \(N=2\) by its single clock. Writing \(d=\min(x,N-x)\), combine this with the earlier curvature estimate \(f_N''(x)\le \pi^2/(4d^2)\). The elementary inequality \(\min(1,a/d^2)\le(1+a)/(1+d^2)\) for \(a=\pi^2/4\) gives \(|G_N''(x)|\le576\pi^2/(1+d^2)\), completing (1).

In particular for the finite CUE angular variance \(Q_{\rm CUE,N}\) one has the exact **signed** target
\[
 V_N-\mathbb E_{\rm CUE}V_N
    =\int_0^{N/2}G_N''(s)\,[Q_N(s)-Q_{\rm CUE,N}(s)]\,ds .              \tag{2}
\]
There is no sign conclusion from the nonnegative excess over the clock because the curvature changes sign. A pointwise physical sine-kernel variance limit plus a uniformly vanishing tail against \(ds/(1+s^2)\) would evaluate (2). The prior [single-unit-window cap, TRACE-723](physical_native_plateau_shallow_critical.md) is another sufficient \(O(1)\) test, not a new identity here.

[Calibration and finite controls](../../evidence/research/20261216_native_variance_band/README.md).
