# The odd unweighted gap-peak inverse is exact but singular at the microscopic limit: two explicit isocaloric crystals

**Scope.** The finite inverse applies to every actual simple odd-dimensional Floquet spectrum, in particular the literal \(41^n\) tower. The sharp instability examples are *comparison spectra* on those same dimensions, not eigenvalues asserted for the fixed physical map. They share identical macroscopic and microscopic **unweighted gap-peak** limits and the target canonical scalar but have inequivalent root limits. We do not show nonuniqueness specifically at the Sine critical-point law. The complete **curvature-weighted** peak measure in intrinsic_sine_peak_curvature_involution_and_entropy.md is a different observable.

## 1. Exact unweighted inverse at odd dimensions, one additive ambiguity at even dimensions

Write \(P(z)=\prod_j(z-z_j)=\sum_{d=0}^N p_d z^d\), \(p_N=1\), for arbitrary distinct unit roots. The maxima of \(\log|P(e^{i\theta})|\) in its \(N\) gaps are exactly the roots of the monic polynomial
\[
             Q(z)=\frac{2}{N}zP'(z)-P(z),\qquad q_d=(2d/N-1)p_d.        \tag{1}
\]
Indeed \(F(\theta)=u e^{-iN\theta/2}P(e^{i\theta})\) is real for a constant unit \(u\). Its derivative is a nonzero constant times \(e^{-iN\theta/2}Q(e^{i\theta})\). The log curvature is strictly negative off the roots by the cosecant-square formula; the two gap endpoints have zero modulus, giving precisely one maximum per gap and hence all \(N\) distinct roots of \(Q\). At odd \(N\), finite unweighted peak positions determine \(Q\) and therefore \(p_d=Nq_d/(2d-N)\) for every \(d\), exactly, without curvatures, eigenvectors, marks or a choice of gap origin. The inverse fixes the common rotation equivariantly. Its linear coefficient \(\ell^2\)-operator norm is \(N\), attained on the central two coefficient slots; the example below with \(h(s)=a\cos\pi s\) attains this ratio for the difference between two admissible simple spectra.

For even \(N\), a necessary compatibility is \(q_{N/2}=0\). All other \(p_d\) are prescribed. The scalar \(p_{N/2}\) ranges on the self-inversive real line \(p_{N/2}=p_0\overline{p_{N/2}}\); after dephasing this is an additive real constant in \(F\). For any compatible unit-root \(Q\), choose the dephasing and a real primitive \(F_0\) using \(p_{N/2}=0\) (its derivative is the known dephased \(Q\)). Simple unit roots for \(F_0+c\) occur exactly when the local maxima are strictly positive and the local minima strictly negative. Indeed the derivative has exactly the given simple roots, and monotonicity on each intervening arc is strict. Thus the admissible constants form the open interval \((-\min_{\max}F_0,-\max_{\min}F_0)\), empty if its bounds are reversed or equal. Already at \(N=2\), roots with arguments \(\pm t\), \(0<t<\pi\), have the same peaks \(0,\pi\) for every \(t\), and different curvatures. Odd-dimensional injectivity sharply contrasts with this exact ambiguity; it is not stable as the dimension grows.

## 2. A general slow envelope that the unweighted peaks do not see

Let \(h(s)=\sum_{r} h_r e^{2\pi i r s}\) be any fixed real antiperiodic trigonometric polynomial, \(r\in\mathbb Z+1/2\), \(h_{-r}=\overline{h_r}\), \(|r|\le D\) with \(D\) a fixed positive half-integer, and \(\|h\|_\infty<1\). On every odd \(N>2D\) put
\[
 P_{N,h}(z)=z^N+1+2\sum_{|r|\le D}h_r z^{N/2+r}.
                                                                \tag{2}
\]
At \(z=e^{2\pi i x/N}\) it equals \(2e^{\pi i x}[\cos(\pi x)+h(x/N)]\). The bracket changes sign at every pair of consecutive integers because \(\|h\|_\infty<1\). Hence each open unit cell has one distinct root \(x_j\in(j,j+1)\), and these exhaust the degree; all are simple unit roots. The determinant \(\prod_jz_j=(-1)^N\) is independent of \(h\). Newton's identities in the zero top-coefficient region show that every raw trace \(\sum_j z_j^\ell=0\) for all integers \(1\le\ell<N/2-D\), much longer than a logarithmic prefix.

Every unweighted peak is within \(O_h(N^{-1})\) **in unfolded units** of an integer, uniformly in its label. Differentiating the bracket gives at each peak \(\sin(\pi y)=h'(y/N)/(\pi N)\). Conversely the derivative changes sign across a fixed \(C_h/N\) neighborhood of each integer (choose \(C_h\) larger than twice the uniform derivative bound divided by \(\pi^2\)); degree \(N\) and (1) then give one peak in each such neighborhood. All of these spectra thus have the same locally uniform unweighted peak clock, after one uniform spatial origin. Denote the peak by \(y_j=j+O_h(1/N)\). The actual normalized flat curvature mark \(W=-N^2 F/(4F''_{\theta\theta})\) at that peak equals
\[
 W(y_j)=\frac{\cos(\pi y_j)+h(y_j/N)}
                {\cos(\pi y_j)-h''(y_j/N)/(\pi^2N^2)}
       =1+(-1)^j h(j/N)+O_h(N^{-2}).                              \tag{3}
\]
This follows using \(x=N\theta/(2\pi)\); the denominator stays away from zero. The curvatures retain the information erased by the unweighted locations.

The roots themselves satisfy, with \(d(s)=\arcsin(h(s))/\pi\),
\[
             x_j=j+\tfrac12+(-1)^j d(j/N)+O_h(N^{-1})              \tag{4}
\]
uniformly. The exact cosine equation on \((j,j+1)\) gives the formula with \(h(x_j/N)\); change to \(h(j/N)\) at cost \(O_h(N^{-1})\) since the arcsine derivative is bounded on the range. Successive gaps are uniformly bounded below for all large \(N\) because \(2\|d\|_\infty<1\). For a uniform spatial origin on the circle, its integer part divided by \(N\), the parity of that integer, and the fractional offset converge jointly to independent uniform \(s\in[0,1]\), uniform parity, and a uniform offset in \([0,1]\), by ordinary even/odd Riemann sums. In every fixed local window (4) consequently gives the following stationary mixture: conditional on \(s\), use the two-point crystal
\[
 \{\,2j+\tfrac12+d(s),\ 2j+\tfrac32-d(s): j\in\mathbb Z\,\}
\]
with a uniform shift over a period two. This includes the clock at \(h=0\). When \(h\) is nonzero and nonconstant, the limiting neighboring gaps are \(1\pm2d(s)\), which differ from those of a rigid clock and from Sine\(_2\). For the latter distinction one may use the uniformly positive minimum gap, impossible for the sine process by its positive two-point density away from collisions.

## 3. Exact limiting physical canonical-band energy and a matched pair at \(8/3\)

For the project's actual high-band weight \(w(t)=16(1-4|t-3/2|)_+^2\) take \(V_N=N^{-2}\sum_{\ell}w(\ell/N)|\sum_j z_j^\ell|^2\) with the unmodified arithmetic sampling of the clocks. Then
\[
       \lim_{N\to\infty\ {\rm odd}} V_N(P_{N,h})
        =16\int_0^1\sin^2(3\pi d(s))\,ds
        =16\int_0^1(3h(s)-4h(s)^3)^2\,ds .                         \tag{5}
\]
Here is a direct tail justification: \(g(t)=\int w(u)e^{2\pi iut}du\) decays as \(O((1+t^2)^{-1})\) since the distributional second derivative of \(w\) is a finite measure. Poisson periodization gives \(V_N=N^{-1}\sum_j\sum_{q\in\mathbb Z}g(x_{j+q}-x_j)\), with \(x_{j+N}=N+x_j\) (the sign convention is immaterial in the symmetric pair sum). The uniform positive gap lower bound from (4) makes the \(|q|>R\) tail \(O_h(1/R)\) per root. Each finite remainder passes by (4) and even/odd Riemann sums to the equally weighted average over the two crystal root sites. For sites \(a_1=1/2+d,\ a_2=3/2-d\), that sum is
\[
 \tfrac12\sum_{i,j=1}^2\sum_{q\in\mathbb Z}g(2q+a_j-a_i)
 =\tfrac14\sum_{\ell\in\mathbb Z} w(\ell/2)
     \left|e^{\pi i\ell a_1}+e^{\pi i\ell a_2}\right|^2 .
\]
Only \(\ell=3\) lies in the support, with \(w(3/2)=16\). The two terms have squared normalized sum \(\sin^2(3\pi d)\), which proves (5). This passage needs the kernel tail; weak local peak convergence alone would not justify (5).

For \(h(s)=a\cos(\pi s)\) formula (5) equals
\[
               72a^2-144a^4+80a^6,                                \tag{6}
\]
using the even cosine moments \(1/2,3/8,5/16\). At \(a=1/2\) it gives \(41/4\). By continuity pick \(0<a<1/2\) where (6) is exactly \(8/3\). Independently for \(h(s)=b\cos^3(\pi s)\) the energy is zero at \(b=0\) and at \(b=1/2\) is at least \(16\cdot4\int_0^1 h^2=5>8/3\), since \(3-4h^2\ge2\) there. Pick \(0<b<1/2\) with the same target value. These two explicit one-parameter prescriptions therefore give arrays with:
* the same finite determinant and identical zero raw traces through all \(\ell<(N-3)/2\);
* unweighted peak sets both \(O(1/N)\) in unfolded sup distance from the very same regular clock;
* the same actual canonical limit \(8/3\); yet
* different unmarked microscopic root laws. In fact the frequency of \(|\mathrm{gap}-1|<r\) is of order \(r\) in the first case and \(r^{1/3}\) in the second as \(r\downarrow0\), by the first- versus third-order vanishing of the envelope at \(s=1/2\).

All assertions hold in particular along \(N=41^n\), and the root arrays have uniformly bounded local occupation counts. Neither example requires rare collapsing clusters or phase noise. The canonical scalar, the almost half-clock exact trace prefix and the uniform unweighted peak comparison together still do not identify their underlying weak microscopic law, despite a perfectly injective odd-dimensional finite inverse. Weighted curvatures (3) distinguish them. This is a sharp separation of observables, not evidence that the actual physical map has either crystal law or any specified fixed-\(\tau\) limit.
