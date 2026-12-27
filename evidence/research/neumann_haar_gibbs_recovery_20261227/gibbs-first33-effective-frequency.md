# Explicit frequency and uniform Gibbs estimate for the 33-level test

This replaces the non-effective cutoff in §1 of gibbs-first33-single-laplace.md. Let \(N_*=41^{33}\), \(L=10^4 N_*^{\,4N_*+1}\) and \(M=\sum_{j=1}^{33}41^j\). Choose \(k\) to be the least integer in \([1,2001^M]\) satisfying \(\max_{N,i}\|k Lx_{N,i}\|<1/2000\) for the actual native unfolded labels. Pigeonhole on \(2001^M\) boxes gives a difference of two of \(2001^M+1\) successive multiples satisfying that inequality. Define \(K=kL\), and use precisely the \(\phi_K\) in the main note. All ingredients and a finite search bound are now specified. The sizes are intentionally impractical; this is not a low-frequency diagnostic.

Given the exact true exterior, inside count \(n>0\), and all other resampled coordinates, the single-coordinate density on \(I\) is \(h(y)/Z\), where \(h(y)=\prod_{\ell=1}^{N-1}|e^{2\pi i y/N}-e^{2\pi i z_\ell/N}|^2\); the \(z_\ell\) are the other trial labels and the original exterior, with no omission. Uniformly, \(\|h\|_\infty\le4^{N-1}\), \(\|h'\|_\infty\le\pi4^{N-1}\) by the product rule and \(|(2-2\cos(2\pi(y-z)/N))'|\le4\pi/N\). Delete the circle arcs of radius \(10/N\) around each \(z_\ell\) from \(I\), of length \(40\). The remainder has length at least \(20\); there every chord is at least \(4(10/N)/N\) by \(\sin(\pi u)\ge2u\), \(0\le u\le1/2\). Thus \(Z\ge20(40/N^2)^{2(N-1)}\), without spacing or conditional lower-density assumptions.

The periodic mean-zero function \(f-q\) has a periodic antiderivative of supremum norm at most one by integrating on \([0,1]\). Integration by parts gives
\[
 \left|\int_I (f(Ky)-q)\,\frac{h(y)}Z\,dy\right|
 \le\frac{2\|h\|_\infty+40\|h'\|_\infty}{K Z}
 \le\frac{7N^{4N}}K .
\]
This bound holds when all other coordinates are given, hence also when just the preceding coordinates are given by iterated conditional expectation. For every count \(n\), recursively taking off one last factor gives an error at most \(7nN^{4N}/K\) in the product compared to \(q^n\), since \(0\le f,q\le1\). The untouched exterior factor is at most 1; therefore the desired upper bound on the full Gibbs expectation holds with error at most \(7N^{4N+1}/K\le7/10^4<1/1000\) at all panel levels. The original common-phase probability in (2) follows as previously. This does not condition away the interactions or use a product Gibbs law.
