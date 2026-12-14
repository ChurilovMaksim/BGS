# One fixed pair of separated windows, at every clock-band dimension

**BGS-TRACE-715.** One pair of fixed separated windows with an all-dimension signed identity.

Keep the physical map F, the true complementary functional \(R_N\),
and \(G_N,V_N,\gamma\) of (F1)–(F3), with the original fixed kick
and zero character. For every fixed \(J\ge0\) there are two **fixed**
smooth nonnegative real functions \(a,b\), of area mean \(1/2\)
each, bounded by \(4J+3\), and \(\delta>0\), such that
\[
  \min_{\substack{x\in\operatorname{supp}a,\ y\in\operatorname{supp}b\\
                  |i|,|j|\le J}} d(F^i x,F^j y)>\delta
\]
and, along **all** odd dimensions,
\[
  4\operatorname{Re}R_N[a(x)b(y)]
       =V_N-8\gamma-G_N(a-b)+O_J(1/\log N)
       \le V_N-8\gamma+O_J(1/\log N).                              \tag{T1}
\]
Thus if \(V_N\to8/3\), one fixed pair has **limsup** of its
area-normalized signed contribution at most \(8/3-8\gamma<0\), not
only a subsequential assertion for one member of a finite list.
Dividing both functions by \(4J+3\) gives windows bounded by one
without changing that ratio. This does not evaluate \(V_N\).

## A tall tower without a recurrence assumption

Put \(r=2J+1,\ t=2r+1,\ K=10t\). The points of period below K form
a finite invariant set by conjugacy to the hyperbolic linear map.
Its complement has a countable open cover \(B_i\), each member
disjoint from its own translates by \(F^j,\ 0<|j|<K\): shrink about
each point by continuity and use a countable basis. Set
\[
 E_i=B_i\setminus\bigcup_{|j|<K} F^j\left(\bigcup_{l<i}E_l\right),
 \qquad E=\bigcup_i E_i.
\]
Then E has no return before K, and its translates by \(|j|<K\)
cover that complement. Every orbit there visits E in both directions
with successive gaps between K and \(2K-1\), by applying the cover
at the middle of any \(2K-1\) successive dates. Consequently the
measurable first-return columns with bases
\(E_d=\{x\in E:\text{next return time is }d\}\) and levels
\(F^i E_d,\ 0\le i<d\), partition the complement. Here the subscript
d denotes the return partition, not the cover construction.

Break each column into consecutive full blocks of t levels and
discard its last fewer than t levels. Since F preserves area, the
discarded area is at most \(t|E|\le t/K=1/10\). The union A of the
middle levels of the retained blocks satisfies \(t|A|\ge9/10\),
with \(F^i A,\ -r\le i\le r\), disjoint. Choose a compact subset of
A of area \(>3/(4t)\) by inner regularity. Enlarge slightly to an
open D whose closed translates at these finitely many dates are
still disjoint, by compactness.

## Transferring the unmarked clock to two windows

Choose \(0\le\phi,\chi\le1\) smooth and compactly supported in D,
with \(\int\phi=1/(2t)\) and \(\chi=1\) on a neighborhood of
\(\operatorname{supp}\phi\). A bump equal to one on the compact
subset, scaled down, gives the first function. Denote
\(u_i=u\circ F^{-i}\) and put
\[
    a=t\phi,\qquad
    b=1-\sum_{i=-r}^r\chi_i+t(\chi-\phi)_r .
\]
The two summands \(1-\sum\chi_i,\ t(\chi-\phi)_r\) are nonnegative
by disjointness and \(\phi\le\chi\); also
\(b\le1+(t-1)\chi_r\le t\). Both integrals are \(1/2\).
For \(|i|\le 2J\), the first summand vanishes in a neighborhood
of \(F^i\operatorname{supp}\phi\), while the last summand is
supported on \(F^r D\), a disjoint level. Thus \(F^i\operatorname{supp}a\)
misses \(\operatorname{supp}b\) for all these i. Applying \(F^{-j}\)
to a hypothetical coincidence and then using compactness proves
the asserted strict separation.

The sum \(a+b-1=t(\phi-\phi_r)+\sum_{i=-r}^r(\chi_r-\chi_i)\)
is a finite sum of differences of translates. By (F3) on each shore,
\(R_N[(a+b)\otimes(a+b)]=R_N[1]+O_J(1/\log N)\).
Use (K7) on 1 and on the mean-zero \(a-b\), subtract and use
transposition to obtain (T1). All masks are independent of N.
