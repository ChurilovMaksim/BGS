# A certified deficit in the prescribed band-two test

For the original odd model \(U_N=e^{i\tau NA_N}M_N\) at the fixed
\(\tau=10^{-80}\), take the single dimension
\[
p=1999999999999999999999999999999999999999784341,\qquad r=p+1.
\]
The [prescribed test](../../record/remaining_breakthrough_task_20261021.md)
has \(w=|\widehat b_*|^2\), with
\(\phi(t)=\exp(-1/(1-t^2))\) for \(|t|<1\), zero otherwise,
\(I=\int\phi\), and \(b_*=|\check\phi|^2/(2I^2)\). In particular,
\(w=(\phi*\phi)^2/(4I^4)\) and its support is \([-2,2]\).
Writing
\[
 S_p=\frac1{p^2}\sum_{1\le m<2p}w(m/p)|\operatorname{Tr}U_p^m|^2,\qquad
 H_p=\frac1{p^2}\sum_{1\le m<2p}w(m/p)\min(m,p),
\]
one has \(S_p-H_p<-0.013\). A bounded local statistic at the same
dimension also separates: if \(X=\langle b_*,\Xi\rangle\) for the
uniform-origin unfolded point process, then
\[
 \mathbb E_{U_p}(1-X/5)_+^2-\mathbb E_{\mathrm{CUE}_p}(1-X/5)_+^2<-0.001039.
\]
These are finite estimates. The norm bound used to match the clock grows
at fixed coupling and does not prove an infinite-subsequence deficit.

## Inert clock and exact matrix bound

Set \(q=r/2\). The integer replay checks that \(q\) is prime by
Pocklington and trial division, and \((3+2z)^q=-1\) in
\((\mathbb Z/p)[z]/(z^2-2)\). For any prime \(\ell\mid p\), this implies
order \(2q\) for the reduced norm-one element: its only possible orders
with \(q\)-th power \(-1\) are 2 and \(2q\), and order 2 would make the
element \(-1\), impossible from the coefficient of \(z\).
The norm-one group has size \(\ell-1\) in the split case and
\(\ell+1\) in the inert case, so \(\ell\ge p\), proving primality.
Since \(p\equiv5\bmod 8\), the field is inert and \(S\) has order \(r\).
In the periodic Weyl basis \(T_N\), cat covariance is exactly a
permutation and \(|\operatorname{Tr}M^m|^2=1\) for \(0<m<r\):
only the zero label is fixed by a nonidentity norm-one element. The
\(r\)-th power is scalar. If \(d_j\) are the multiplicities on the
rotated \(r\)-grid, finite Parseval gives
\(r\sum d_j^2=p^2+r-1=rp\). Since \(\sum d_j=p\), there is exactly one
missing site and no multiplicities.

Use normalized Hilbert–Schmidt norm, \(t=p\tau\),
\(A_j=M^j A M^{-j}\), \(\bar A=r^{-1}\sum_{j<r} A_j\),
and \(G=\sum_{j<r}(r-1-2j)A_j/(2r)\).
The [canonical physical symbol](fixed_map_path_model.md) is used here:
the ordinary Weyl coefficient must additionally be multiplied by
\((-1)^{lk}\) when moving to the periodic odd basis. For the mixed
labels \(l=\pm1\), this cancels the \((-1)^k\) from \(r(q+1/2)\).
The arithmetic replay enumerates the actual periodic coefficients
with both signs accounted for.

Inertia and maximal order identify the nonzero orbits with norm conics
\(l^2-2k^2=\mathrm{constant}\). The literal generator occupies 12 such
conics and its absolute coefficient mass is at most \(C=6/5\).
Orthogonality and coefficient aggregation give
\[
 \|A\|_2<0.65,\qquad \|\bar A\|_2<0.909/\sqrt r,\qquad
 \|G\|_2<0.457\sqrt{r/12}.
\]
Indeed the squared scaled norm of \(A\) is \(6603300/4000^2\). For
\(\bar A\) sum the real part of the coefficients in each orbit
(the imaginary part cancels by conjugate pairs); the sum of squared
numerators is 13202016. For \(G\) a conjugate pair is offset by \(r/2\).
For \(b_j=(r-1-2j)/(2r)\), one has
\(\sum_j(b_j+b_{j+r/2})^2\le r/12\) and
\(\sum_j(b_j-b_{j+r/2})^2=r/4\le4r/12\), with cyclic indexing.
Bound each pair by \(\sqrt{r/12}(|\Re c|+2|\Im c|)\), take the triangle
inequality within each orbit, and then sum in squares across orbits.
The integer squared total is 3333776. Pointwise Weyl coefficients of
\(G\) and \(\bar A\) are bounded by \(C/2\) and \(C/r\).

Two distinct translates of norm conics intersect in at most two points,
provided the translation difference is nonzero. Subtracting the
equations gives a nontrivial line; restriction to that direction is
quadratic with nonzero leading coefficient by anisotropy. In
\([A,G]\) split first by an individual \(A\) label \(u\), then by a
\(G\) orbit. Diagonal squared norms sum to at most
\(4\|A\|_2^2\|G\|_2^2\); distinct orbits at a fixed \(u\) are disjoint.
For distinct \(u\), the pointwise cross product is at most
\(C^2|A_u||A_{u'}|\) on at most two points. Summing over the
12-by-12 orbit pairs bounds total cross terms by \(2\cdot12^2 C^4<625\).
Thus \(\|[A,G]\|_2\le2\|A\|_2\|G\|_2+25\).
For \([G,\bar A]\) each nonzero output has at most two contributing
pairs per ordered norm pair, each of magnitude at most \(C^2/r\).
The zero coefficient vanishes because opposite labels commute.
Orthonormality gives \(\|[G,\bar A]\|_2\le2\cdot12^2C^2p/r<415\).
Finally \(\|[A,\bar A]\|_2\le2C\|\bar A\|_2<3\).

Use \(G-MGM^{-1}=A-\bar A\). The three-factor product for
\(e^{-itG}Ue^{itG}\) is
\(e^{-itG}e^{itA}e^{itMGM^{-1}}M\).
Merging self-adjoint factors costs half the squared \(t\) times
their normalized Hilbert–Schmidt commutator norm by twice-integrated
Duhamel. The two commutators are \([-G,A]\) and \([A-G,\bar A]\).
Comparing the remaining exponential \(e^{it\bar A}\) to identity gives
\[
 \|e^{-itG} Ue^{itG}-M\|_2
 \le |t|\,0.909/\sqrt r+
 t^2[0.65\cdot0.457\sqrt{r/12}+443/2]<0.00308/r.
\]
The doubly stochastic squared overlaps between eigenbases show the
existence of a permutation with mean squared chord distance no
larger than the squared matrix bound. Each circular turn difference
has absolute value below \(10^{-4}\) by the maximum chord bound and
\(\lvert e^{2\pi i x}-1\rvert\ge4|x|\) for \(|x|\le1/2\).
Sine Taylor improves 4 to 6.283 on that short range. Thus the circular
RMS displacement in \(r\)-grid units is less than 0.000491
(denominator \(r\)). A cyclic ordered matching with no greater squared
cost exists: minimize circular squared displacement, extend matched
nearest lifts periodically, and uncross any inversion by swapping the
two target lifts. The strict ordered inversion reduces the sum of
squared costs of those two lifts, while circular costs do not exceed
lift costs. Matching ties of equal spectral positions can be sorted.

## Transport through the prescribed smooth weight

Interpolate between reference sites and their matched phases in the
consistent lifts. At interpolation parameter \(s<1\), the gaps are at
least \(\ell=1-s\). For the dual trigonometric polynomial
\(F(x)=\sum_{m=1}^{2p-1} a_m \sqrt{w(m/p)}e^{2\pi i m x/r}\),
use disjoint centered arcs of length \(\ell\).
The value of \(|F'|^2\) at an arc center is bounded by its average
plus half its total variation on that arc, by integrating the
fundamental theorem on each half. Demodulating \(F'\) at its band
midpoint and applying Parseval and Cauchy–Schwarz bounds its squared
modulus variation by \(2\pi D\int|F'|^2\), where \(D=(2p-2)/r\le2\).
Consequently
\[
 \sum_j |F'(z_j(s))|^2\le[(1-s)^{-1}+2\pi]\int_0^r |F'|^2.
\]
Differentiate the weighted trace vector along the interpolant. Apply
Cauchy–Schwarz with the displacement vector, followed by Parseval,
and then integrate. This changes the square root of \(S_p\) by at most
\[
 \delta\,2\pi\sup_{[0,2]} t\sqrt{w(t)}
       \int_0^1 \sqrt{(1-s)^{-1}+2\pi}\,ds < 2.67\,\delta .
\]
For the integral, substitute \(u=\sqrt{1-s}\), then use Jensen on
eight equal subintervals for \(2\int_0^1\sqrt{1+2\pi u^2}\,du<3.36\).
The exact quadrature bounds the supremum by 0.12647.

The bare clock has \(S_p(M)\le w(1)+5/p\): the only multiple of \(r\)
in the band is \(r\), and every other bare squared trace equals one.
The finite Haar benchmark differs from
\(\int_0^2\min(t,1)w(t)\,dt\) by less than \(5/p\).
These errors follow from the Lipschitz bounds \(<4\) for \(w\) and for
\(\min(t,1)w(t)\); use \(\|\phi*\phi\|_\infty\le0.28125\),
\(\|(\phi*\phi)'\|_\infty\le0.825\), \(I>0.443\) and
\(w\le(\int b_*)^2<0.34^2\).
The certified scalar bounds \(w(1)<0.00738002\),
\(\int_0^2\min(t,1)w(t)\,dt>0.0206229\), and
\(\delta<0.000491\) now prove the stated signed deficit.

## Bounded test and exact arithmetic

Poisson summation on the unfolded circle makes \(X\) have the same
mean in both spectra, and \(\operatorname{Var}X=2S_p\) with the
appropriate spectral average. The pointwise identity
\(X^2=10X-25+(5-X)_+^2+(X-5)_+^2\)
therefore gives \(2(S_p-H_p)=25B+R_U-R_H\), with \(B\) the stated
bounded discrepancy and \(R=\mathbb E(X-5)_+^2\).
In finite Haar, periodized \(b_*\) is at most \(0.51\) for \(p\ge35\):
\(b_*\le1/2\) and integration by parts gives \(b_*(x)\le x^{-2}\);
using the nearest period, the other tails sum to at most \(12/p^2\).
Its integral is less than 0.34. The unfolded factorial densities are
bounded by one by Gram–Hadamard. Expanding the positive multiplicative
moment and using the chord bound for the convex exponential gives
\[
 \mathbb E_{\rm Haar} e^{5X}
 \le\exp\!\int(e^{5b_{\rm per}}-1)
 \le\exp((0.34/0.51)(e^{2.55}-1))<e^8.
\]
Hence \(R_H\le (2/25)e^{-17}<4\cdot10^{-9}\). Drop the nonnegative
physical tail in the signed budget to obtain the bounded estimate.

For the bump integrals the replay uses a \(1/2048\) grid, outward
fixed-point exponentials and exact integer convolution. The global
derivative bounds \(\|\phi\|_\infty<3/8,\|\phi'\|_\infty<1.1,
\|\phi''\|_\infty<32\) give the midpoint error for \(I\) and for the
convolution. On each side of \(t=1\) the second derivative of
\((\phi*\phi)^2\min(t,1)\) is bounded by 16, giving the outer trapezoid
error. The square-root and terminal inequalities are rational
arithmetic. The finite verification does not certify analytic
transport, determinant inequalities or any limiting spectral law.

Reproduce the prime and the normalized Hilbert–Schmidt input with
[`inert_clock_rms_replay.py`](../../computations/verification/inert_clock_rms_replay.py),
and the exact smoother integrals with
[`inert_band_two_replay.py`](../../computations/verification/inert_band_two_replay.py).
The compiled [Lean kernel](../../formalization/Bgs/InertBandTwoRounding.lean)
checks the rational terminal comparisons from the stated enclosures.

## Uniformity in the dimension and shrinking coupling

The same designated signed and bounded tests separate for every prime
\(p\ge10^{16}\) for which \(2\) is a quadratic nonresidue and
\(3+2\sqrt2\) has order \(p+1\) in the norm-one group, and every real
\(|\tau|\le p^{-7/4}\). More precisely,
\(S_p-H_p<-10^{-4}\) and the clipped-square discrepancy is below
\(-7.99\cdot 10^{-6}\).
The auxiliary primality of \((p+1)/2\) is not required here;
it was a way to certify the order at the displayed finite point.

In the periodic convention the 32 labels have \(|l|\le1,|k|\le9\),
and their twelve distinct nonzero integer norms lie between \(-162\)
and \(1\). No label or conic collision is introduced by reduction
at these primes. Maximal order supplies the cyclic norm fibers and
the same half-period map \(u\mapsto-u\); inertia supplies anisotropy.
Thus the bare clock and the three commutator bounds above are valid
with the same constants, and the analytic matrix estimate before its
last numerical inequality applies for all real \(t=p\tau\).
Use the global chord bound of \(4\) in the spectral comparison,
without any short-angle hypothesis. The grid RMS is at most
\[
 \tfrac14 \big[
 0.909\sqrt{1+1/p}\,p^{-1/4}
 + \tfrac{0.65\cdot0.457}{\sqrt{12}}(1+1/p)^{3/2}
 + \tfrac{443}{2}(1+1/p)p^{-1/2}
 \big]<0.02147 .
\]
For the bracket use \(|t|\le p^{-3/4}\), \(1+1/p\le1.000001\),
and \(\sqrt{12}>3.464\). Sorting the cyclic match incurs no larger
cost. The transport factor \(2.67\) and both Riemann errors of
\(5/p\) do not depend on the chosen prime. The replay checks
\(\sqrt{0.00738002+5/10^{16}}<0.085908\) and
\((0.085908+2.67\cdot0.02147)^2-(0.0206229-5/10^{16})<-10^{-4}\).
The clipped bound follows by the same signed tail comparison.

The theorem is conditional on the order at each considered prime,
not on an assertion of infinitude of such primes. At the literal
coupling \(10^{-80}\) it applies only up to \(p\le10^{320/7}\).
The fixed-coupling limit is not inferred. The same arithmetic replay
checks the uniform enclosure. The Lean module cited above checks
the terminal rational inequalities for both results, not the
analytic comparison or the order hypothesis.

### Nonmaximal inert order gives the opposite sign

At every other inert prime \(p\ge10^{16}\) in the same coupling
window the result is instead \(S_p-H_p>0.0356\). Moreover the
uniform-origin probability of an empty unit window exceeds
\(0.4067\), versus at most \(e^{-1}\) for finite Haar CUE and
Sine₂. Thus every inert prime in this range has a bounded local
discrepancy, with no assumption on the Pell order.

Write \(E=1+\sqrt2\) and \(r=\operatorname{ord}(E^2)\).
The norm identity \(E^{p+1}=-1\) makes \((p+1)/r\) odd, so
\(r\le(p+1)/3\) when the order is not maximal. The bare \(M^r\)
is scalar, say \(\rho I\). Each literal label is nonzero and its
orbit has length \(r\) because the quadratic ring is a field.
Orthogonality on each single label orbit and the triangle
inequality over inputs yield
\(\|\bar A\|_2\le C/\sqrt r\) and \(\|G\|_2\le C\sqrt{r/12}\),
using the same ramp with period \(r\). Also
\(\|A\|_{\rm op},\|\bar A\|_{\rm op}\le C=6/5\).
In the three-factor Duhamel comparison the two commutator norms
sum to at most \(4C\|G\|_2+2C^2\). Then telescope the \(r\)-th
powers of the compared unitaries:
\[
 \|\rho^{-1}U_p^r-I\|_2
 \le C|t|\sqrt r+C^2t^2(2r^{3/2}/\sqrt{12}+r)<0.161 .
\]
Indeed for \(|t|\le p^{-3/4}\) the three terms are bounded above
by \(0.00012\), \(0.16(1+1/p)^{3/2}\), and \(10^{-8}\),
respectively, using \(r\le(p+1)/3\). The real part of the scalar
adjusted normalized trace exceeds \(1-0.161^2/2\), by expanding
the squared normalized Hilbert–Schmidt distance.

The weight is nonincreasing on its positive half-axis: the
convolution of the symmetric decreasing bump with itself is
a positive mixture of lengths of intersections of two intervals,
each decreasing with center separation. Since \(r/p<0.334\),
the return's contribution to \(S_p\) is at least
\(w(1/2)(1-0.161^2/2)^2\).
The same quadrature with outward upper rows gives
\(w(1/2)>0.05773838\) and
\(H_p<0.0206353+5/p\). Subtraction proves the signed excess.

For the bounded witness let \(C_1(x)\) be the count in the unfolded
forward unit window. At frequency \(r\) its centered Fourier
coefficient has modulus
\(|\operatorname{tr}_p U_p^r|\sin(\pi r/p)/(\pi r/p)\), by
integrating the unit indicator around each point. Because the
count is a nonnegative integer with mean one,
\(2\Pr(C_1=0)=\mathbb E|C_1-1|\), at least the coefficient
modulus. The alternating sine series gives
\(\sin x/x\ge1-x^2/6+x^4/120-x^6/5040\) in this range; the
right side decreases for \(x^2\in[0,10(0.334)^2]\).
Using \(\pi^2<10\) and the trace lower bound gives the stated
void probability. For either determinantal reference, the void
probability is the product of \(1-\lambda_j\) over the interval
kernel eigenvalues. This is at most
\(\exp(-\sum_j\lambda_j)=e^{-1}\).

The two branches disprove weak Sine₂ along any infinite sequence
of inert primes in the indicated **varying-coupling** window.
For the maximal branch the bounded clipped-square statistic
converges under weak local convergence by cutting off the
Schwartz tails, using exact first intensity one; the Haar
benchmark converges to the same statistic under the sine limit
of its unfolded determinantal kernel. For the nonmaximal branch
the void is a bounded local probability and the reference
endpoints have zero mass. Either branch, if infinite, contradicts
the proposed limit. At literal \(\tau=10^{-80}\) the range of this
conclusion is still a finite interval of dimensions.
