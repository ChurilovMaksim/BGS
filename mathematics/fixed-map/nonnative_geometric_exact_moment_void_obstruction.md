# The exact mean-one void moment obstruction is geometrically realizable

This is a nonnative companion to the square-root void/cardinality jet threshold. It turns the abstract information-theoretic obstruction into two **simple circular point spectra** at the same dimension, with exactly identical physical unit-window count moments and determinant. It does not assert equality with the literal native short traces or phase data.

**Theorem.** Fix integers \(M\ge2\) and \(d\ge1\) satisfying
\[
 d<\frac{\sqrt{M-1}}{4e\pi}.
\]
There exist two sequences of simple odd-dimensional spectra, on every sufficiently large \(N=41^n\), whose common-origin unit counts are bounded by \(M\), have exact intensity one, and have identical moments through order \(d\) at each such \(N\). They may be given any common specified determinant. Their unit void probabilities differ in liminf by more than \(3/32\). In fact with
\[
 M_N=\left\lfloor\frac{\log N}{\log\log N}\right\rfloor,\quad
 d_N=\left\lfloor\frac{\sqrt{M_N-1}}{8e\pi}\right\rfloor
\]
for large \(N\), the construction can preserve this nonvanishing void difference while matching all moments through \(d_N\to\infty\). The rank \(d_N\) here is only of logarithmic-square-root scale; no lower bound for simple circular spectra at the much larger native Fejér occupancy cap is asserted.

## 1. Rational dual mixing laws

Put \(f(q)=1-1/q\) on integers \(1\le q\le M\). By the self-contained polynomial lower bound of the square-root void theorem (apply the cosine-coordinate Cauchy argument to a degree \(d\) polynomial), the uniform distance from \(f\) to polynomial evaluations of degree at most \(d\) exceeds \(1/16\). The finite-dimensional dual supplies a real signed vector \(\nu\) with \(\|\nu\|_1=1\), vanishing moments of degrees \(0,\dots,d\), and \(\nu\cdot f>1/16\). It may be chosen rational. Indeed fix the orthant of a maximizing vector, write \(\nu_q=\sigma_q y_q\) with \(\sigma_q\in\{-1,1\}\), \(y_q\ge0\), and optimize the rational linear functional on the compact rational polytope
\[
 \sum y_q=1,\quad \sum \sigma_q q^j y_q=0\quad(0\le j\le d).
\]
Choose an optimal vertex. Its nonzero support has size at most \(d+2\): otherwise columns of this equality-constraint matrix over the support have a nontrivial null vector, contradicting extremality by a small two-sided move. An invertible square submatrix of equality rows over this support gives all its coefficients by Cramer's rule. The absolute determinant is bounded by
\[
 (d+2)!\,M^{d(d+1)/2}
\]
by Leibniz expansion since each degree-\(j\) row contributes at most \(M^j\) per term and the normalization row contributes one. Thus one may choose the rational vectors \(w^\pm=2\nu^\pm\) (probability vectors by the degree-zero condition) with common denominator at most this number. In particular
\[
 \sum_q w^+_q q^j=\sum_q w^-_q q^j\quad(0\le j\le d),
 \qquad
 \left|\sum_q(w^+_q-w^-_q)(1-1/q)\right|>1/8 .
\]
Choose a common integer \(D\) so \(n_q^\pm=D w_q^\pm/q\) are integers; one may multiply the common denominator by the product of the support points, giving
\[
 D\le(d+2)!\,M^{d(d+1)/2+d+2}.
\]
Then \(\sum_q q n_q^\pm=D\). Neither law is supported only at \(q=1\): otherwise equality of the first mixing moment would force the other to equal it, contradicting the void separation. Consequently \(K^\pm=\sum_q n_q^\pm<D\).

## 2. Exact spectral realization of each mixing law

Choose \(\delta=1/(4M)\). A cluster with \(q\) points consists of the \(q\) distinct consecutive points \(s,s+\delta,\dots,s+(q-1)\delta\) in unfolded units. Its support of unit-window count as a function of origin is the arc \([s-1,s+(q-1)\delta]\) of length \(1+(q-1)\delta\). Arrange all cluster supports disjoint with positive gaps. The count takes value \(q\) on the overlap length \(1-(q-1)\delta\), and takes each value \(j=1,\dots,q-1\) on two pieces of length \(\delta\). Endpoints of intervals do not affect the integral. The exact integral of its \(k\)-th count power, for integer \(k\ge1\), is
\[
 I_k(q)=q^k(1-(q-1)\delta)+2\delta\sum_{j=1}^{q-1} j^k.
\]
The ratio \(I_k(q)/q\) is a polynomial in \(q\) of degree at most \(k\). Indeed the sum of integer powers is a polynomial of degree \(k+1\) with zero constant term (construct its discrete antiderivative in the binomial polynomial basis). The other term has the same degree bound and zero constant term before division.

At dimension \(N=\ell D+R\), \(0\le R<D\), take \(\ell\) copies of the multiset of \(n_q^\pm\) clusters and \(R\) singleton fillers, identical in both counts of fillers. Use either sign independently. The total number of spectral points is exactly \(N\). The total support length is
\[
 \ell[K^\pm+\delta(D-K^\pm)]+R<N
\]
when \(\ell\ge1\), so disjoint supports with positive gaps can always be placed on the circle of unfolded length \(N\). All points are simple. A common-origin window never sees two clusters away from support endpoints. Its \(k\)-th count moment is
\[
 \frac{\ell D}{N}\sum_q w_q^\pm\frac{I_k(q)}{q}+\frac RN.
\]
This is identical for the two spectra for all \(1\le k\le d\), by the matching mixing moments. The normalized count first moment is exactly one, also clear directly from intensity.

The void difference is
\[
 \frac{\ell D}{N}(1-\delta)\left|\sum_q(w^+_q-w^-_q)(1-1/q)\right|.
\]
For fixed \(M,d\), \(\ell D/N\to1\), \(1-\delta>3/4\), giving the claimed liminf. The spectra can be translated separately to achieve any specified determinant, since an unfolded common translation \(s\) multiplies the product of their \(N\) eigenphases by \(e^{2\pi i s}\) while preserving every common-origin count moment and void probability. This applies in particular to the exact actual determinant, without matching other native information.

With \(M=M_N,d=d_N\) as in the theorem, \(\log D\le\log((d+2)!)+(d(d+1)/2+d+2)\log M=o(\log N)+O(\log N/(128e^2\pi^2))\); in particular \(D<N^{1/2}\) eventually. Hence \(\ell D/N\to1\) even along the moving sequence and the same void difference lower follows. No matrix distribution or random choice of a spectrum is used.

## Boundary

The square-root degree obstruction for *abstract* mean-one moment laws is sharp at the full occupancy bound \(M\); the geometric realization above additionally requires sufficient dimension for the rational integer replication. This produces exact moment agreement at a growing but smaller degree on arbitrary large odd dimensions. It does not prove that the correctly pinned physical count can have either void value, nor a failure of local universality. Since even the moments agree exactly, no nonlinear estimator based solely on those moments and the common determinant can distinguish the two comparison void probabilities.
