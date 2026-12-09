# A fixed one-spacing factorial-pair witness for the finite ternary tower

For the unmodified \(U_N\) at \(\tau=10^{-80}\), and every \(N=3^j\) with \(34\le j\le110\), the same explicit even smooth nonnegative test \(0\le F\le1\), supported strictly inside \((-1,1)\) in unfolded units, has factorial-pair excess \(>0.053\) over both same-size Haar CUE and Sine₂. The statement concerns pair differences, not an empty-interval event. It is finite and makes no claim about the full fixed-kick asymptotic pair law.

The actual physical input is the full chronological trace argument in [the ternary comb estimate](physical_ternary_unmarked_comb_void_20261203.md), using \(R=4N/3\). Keep the original bounds \(a\le .010753\sqrt{27}\), \(z\le .004684\cdot27\sqrt{223/221}\), \(d=1/7+1/8192\) at depth 110, with all earlier depths smaller. The same seven-block bound in that proof gives
\[
 |\operatorname{tr}_N U^R|\ge 1-\tfrac12(a\sqrt7+z/\sqrt2)^2-10az\sqrt d-\tfrac{10}{7}z^2d>.94161
\]
using just the outward rational guards in the companion replay. This refines the rounding of the published trace argument; it does not change the propagator.

Let \(h_0\) be constant \(w_{|j|}\) on the cell of width \(1/64\) centered at \(j/64\), \(-31\le j\le31\), and zero elsewhere. The weights \(w_0,\dots,w_{31}\) are
\[
 (0,0,0,0,0,0,0,0,0,0,0,0,0,3,7,11,16,21,27,32,36,40,43,45,45,45,43,39,35,30,25,20).
\]
Choose a normalized even nonnegative smooth bump \(\eta\) supported in \((-1/8192,1/8192)\), and let \(h=h_0*\eta\), \(F=h*\check h/\|h_0\|_2^2\). Its support radius is at most \(63/64+2/8192<1\). Positivity of \(h\) and Cauchy–Schwarz plus Young's inequality show \(0\le F\le1\).

For a uniform origin on the unfolded circle, the variance of the count smeared by \(h\) equals
\[
 \sum_{m\ne0}|\operatorname{tr}_N U^m|^2|\widehat h(m/N)|^2
   = \|h_0\|_2^2\,\rho_N(F)+\|h\|_2^2-\left|\int h\right|^2 .
\]
Here \(\rho_N\) is the per-level ordered factorial displacement measure. The diagonal and mean terms are the same in both references. Normalize \(U^R\) by a phase so its normalized trace is positive. The angular triangle inequality on the real normalized Hilbert–Schmidt unit sphere, applied successively to its powers, bounds \(|\operatorname{tr}_N U^{kR}|\) below by \(T_k(.94161)>0\) for \(1\le k\le4\), where \(T_k\) is the Chebyshev polynomial. Indeed \(4\arccos(.94161)<\pi/2\). The eight harmonics \(\pm kR\) therefore give a lower bound for the actual variance using just these traces, the explicit cell Fourier coefficients, and \(\widehat\eta(\xi)\ge1-2\pi^2(\xi/8192)^2\).

For the two references the variance is at most
\[
  \|h_0\|_2^2-
  \iint h_0(x)h_0(y)\left(\frac{\sin\pi(x-y)}{\pi(x-y)}\right)^2\,dx\,dy .
\]
The finite Haar kernel squared dominates the sine kernel squared on the entire support; mollifying decreases each variance, by averaging translations and Jensen. For the double integral use the alternating expansion of \((\sin x/x)^2\) through degree 22 as a lower bound. On this support \((2\pi|x-y|)^2<7\cdot8\), which suffices for the alternating tail. The integral of each even power over a pair of cells is the exact triangular moment, computed directly by integrating twice. Outward rational \(\pi\) bounds, the even cosine Taylor enclosure for the eight physical harmonics, and exact integration give a positive variance difference exceeding \(.053\|h_0\|_2^2\). The [maintained rational replay](../../computations/verification/physical_one_spacing_positive_ternary_pair_replay.py) checks these inequalities, including the refined full trace rounding.
