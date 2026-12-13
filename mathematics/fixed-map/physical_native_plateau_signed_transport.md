# Signed strict-plateau transport from ordered prefixes

**BGS-TRACE-712.** Full physical plateau comparison and its separate shrinking-coupling limit.

At the original zero phase, with the original fixed \(\tau=10^{-80}\),
\[
 V_N(U):=\sum_m w(m/N)|\operatorname{tr}_N U^m|^2<2,\qquad
 N=7^n,\quad 3\le n\le61,\quad
 w(t)=16(1-4|t-3/2|)_+^2 .                                      \tag{P1}
\]
Here and below the trace is normalized. These are **59 finite dimensions**;
there is no fixed nonzero coupling limit claim. In particular the bounded
local test against both Sine₂ and finite CUE in
[TRACE-672](physical_native_plateau_deficit_7power.md) applies with its
same \(1/845\) lower gap. Separately, if the coupling *changes* with N and
\(|\tau_N|N^{3/2}\sqrt{\log N}\to0\) on this tower, then
\(V_N(U)\to187432/114095\). This last statement concerns a full second
moment; weak convergence of point processes alone need not control it.

## 1. Coupled spectra without any disorder

Write \(T=3N/7\) and \(e(x)=\exp(2\pi ix)\). After a common scalar rotation
the eigenvalues of \(M\) are \(e(j/T)\) with multiplicities
\[
 m_j=2\sum_{d=0}^{n-1}{\bf1}_{7^d\mid j}+{\bf1}_{T\mid j}.
                                                                    \tag{P2}
\]
Indeed [the split cyclic dilation](odd_prime_tower_local_law_20261130.md)
has two cycles of length \(3\cdot7^{b-1}\) at additive order \(7^b\),
\(1\le b\le n\), and one fixed zero. In particular \(m_j\le 2n+1=:M_*\)
and the periodically continued counting mass in an interval of length \(l\)
is at most \(7l/3+M_*\), by summing the lattice counts. Over one period,
\[
 N^{-1}\sum_j m_j^3=26/3-(30n+23)/(3N)<9,\qquad
 N^{-1}\sum_j(m_j-12)_+\le 7^{-6}.                               \tag{P3}
\]
For the cube sum use \(18\cdot 7^{n-2-v}\) sites of weight \(2(v+1)\)
for \(0\le v\le n-2\), two of weight \(2n\), and one of weight \(2n+1\)
(or induct on n). Above 12 only the layers \(d\ge6\) and the extra
zero can remain when \(n\ge6\); for \(n<6\) there is no excess.

Let \(\mu\) couple the bare site \(j\) and the physical position \(x\)
on the circle of length T, with eigenvalue \(e(x/T)\), by squared
eigenbasis overlaps divided by N, summing over repeated levels. Both
marginals are the actual normalized counting measures. Write
\(\Delta=x-j\) in \([-T/2,T/2]\), and set
\[
 a=1.71\sqrt{3/7}\,|\tau|N^{3/2},\qquad
 z=51.893\sqrt{24(n+1)/49}\,\tau^2N^3,\qquad
 D^2=a^2+26az+(11/2)z^2.
\]
For \(1\le l\le T,\ u=l/T\),
\[
 \int4\sin^2(\pi l\Delta/T)\,d\mu
 =\|U^l-M^l\|_{2,\mathrm{tr}}^2
 \le a^2u+26az\,u^{3/2}+(11/2)z^2u^2.                            \tag{P4}
\]
The equality is spectral expansion. For the inequality use the
[ordered balanced-block trace proof](log_free_chronological_return_20261130.md)
on the length-l prefix, with its \(p=7\) quadratic coefficient, without
replacing the product by an averaged kick. The improved linear coefficient
follows as follows. In the [literal symbol](fixed_map_path_model.md) the two
labels \((0,\pm7)\) have coefficients \(9/20\) (the two adjacent Fourier
coefficients of r agree). They have disjoint orbits, each of period \(T/7\),
disjoint also from all other supported labels by content modulo 7. Their
respective sums on a length-b block, \(b\le T\), have normalized squared
Hilbert–Schmidt norms at most \(7b\) before the coefficients. All other
labels have period T and total absolute coefficient below \(1.151-.9=.251\)
by the same chronological source. Thus the squared linear coefficient
is at most \(14(9/20)^2+.251^2<1.71^2\).

## 2. A first-moment tail, rather than a uniform per-clock error

Call \(|\Delta|<1/2\) good, its complement bad. Then
\[
 \int_{\rm good}\Delta^2\,d\mu\le D^2/16,\quad
 \beta=\mu({\rm bad})\le
 \frac{.51a^2+.41(26az)+.35(11/2)z^2}{1.5},
\quad
 R=\int_{\rm bad}|\Delta|\,d\mu
 \le \beta+\tfrac12a^2\log T+\tfrac14a^2+52az+\tfrac{11}2z^2.       \tag{P5}
\]
For the first use \(l=T\). The mean of the left integrand of (P4)
over \(1\le l\le J\) is
\[
 2+1/J-\frac{\sin((2J+1)\pi|\Delta|/T)}
                 {J\sin(\pi|\Delta|/T)} .
\]
For \(J=T\) it is at least \(1.5\) on the bad set: the numerator is
nonpositive up to \(3/4\) there, and then the denominator is at least
\(T\sin(3\pi/(4T))>2\). The mean of \(u^s\) at \(J=T\) is at most
\(1/(s+1)+1/T\), with \(T\ge147\). For \(1\le r\le T/2\) choose
\(J=\lceil T/(2r)\rceil\le T/r\). The displayed mean is at least 1 on
\(|\Delta|\ge r\) since the denominator is at least \(2Jr/T\).
Consequently that tail probability is at most
\[
 (1/(2r)+1/(2T))a^2+26az\,r^{-3/2}+(11/2)z^2r^{-2}.
\]
Integrate from 1 to \(T/2\), bounding the initial clipped cost by \(\beta\).
For (P1) these give the simultaneous bounds
\[
 a<.002375,\quad z<.001287,\quad D^2<.000095,\quad D<.00975,\quad
 \beta<.000026,\quad R<.00054,                                   \tag{P6}
\]
using \(\log T\le 61\log 7<122\).

## 3. Exact signed kernel comparison

For \(c=7\pi/6\) put \(h(y)=16(1-\sin(cy)/(cy))/(cy)^2,\ h(0)=8/3\)
and \(K(y)=h(y)\cos(7\pi y)\). By Fourier periodization as in
[(S3)](physical_native_plateau_unsigned_barrier.md), then taking real parts,
\[
 V_N(U)-V_N(M)
 =N\iint\sum_{q\in\mathbb Z}
 [K(d+\Delta-\Delta')-K(d)]\,d\mu\,d\mu',
 \qquad d=j-j'+qT.                                                \tag{P7}
\]
Indeed \(h(y)=\int w(3/2+s)e(7ys/3)\,ds\);
the absolutely convergent periodization of \(h(y)e(7y/2)\) has
Fourier coefficients \(w(m/N)/N\). All images are retained. The prefactor
N and the use of independent copies of the *same* coupling are essential.

**Pairs with at least one bad endpoint.** Use
\(|K(y)|\le H(y)=\min(8/3,2.4/y^2)\); its integral is below \(72/7\).
For any center, the periodically continued physical counting mass (N
times the marginal) restricted to \(|\Delta|\le r\) in an interval of
length l is at most \((7/3)(l+2r)+M_*\) by (P2). Integrating superlevel
intervals of H gives a row bound
\(C_*+(112/9)r\), where \(C_*=24+(8/3)M_*\); for the bare row take
\(r=0\). Assign each pair to an endpoint of larger absolute displacement.
This endpoint is bad; bounding both choices and integrating gives total
absolute cost at most
\[
 4C_*\beta+(224/9)R<.051                                         \tag{P8}
\]
in the finite range, using \(C_*\le354\). In particular the far shifts
are not paid for at every octave with the full maximum multiplicity.

**Good pairs.** At \(d=0\) no increase is possible. At \(d\ne0\),
writing \(v=\Delta-\Delta'\), the gain is at most
\[
 L_d |v|+{\bf1}_{d\ {\rm odd}} h(d)(1-\cos(7\pi v)),\qquad
 L_d=\sup_{|s-d|\le1}|h'(s)|.                                    \tag{P9}
\]
This follows by first replacing the envelope and then using
\(\cos(7\pi d)=(-1)^d\). Differentiating the Fourier integral gives
\(\sup|h'|\le 7\pi/9<2.45\); for \(|s|\ge1\) direct differentiation
gives \( |h'(s)|\le16(3+3/c)/(c^2 |s|^3)<4.6/|s|^3\).
Thus \(\sum_{d\ne0} L_d<11.8\) by using 2.45 at distances 1,2
and \(\sum_{j\ge2}j^{-3}\le1/8+\int_{5/2}^{\infty}s^{-3}ds\)
by convexity. For each d the column weight at fixed j is at most
\(m_{j-d}\); by Hölder \(\sum_j m_j m_{j-d}^2\le\sum_jm_j^3\).
Hence Cauchy and (P5) bound the integrated linear cost in (P7) by
\[
 2(11.8)\cdot3D/4<.173.                                         \tag{P10}
\]

For the angular cost set \(S(x)=4\sin^2(\pi x)\).
On \(|x|\le1/2\), \(|\sin(7\pi x/2)|\le(7/2)|\sin(\pi x)|\):
use decreasing sinc up to \(|x|=1/6\), then the right side exceeds 1.
The addition formula and Cauchy give
\(1-\cos(7\pi v)\le(49/4)(S(\Delta)+S(\Delta'))\),
also bounded by 2. Clip the good mass in every bare cell to at most
\(12/N\), thinning proportionally if needed. For pairs of retained
endpoints apply the sine inequality and (P4) with \(l=T\). For pairs
touching discarded mass use 2, both orientations, (P3), and \(m_j\le M_*\)
on the other side. Since \(h(d)\le1.52/d^2\) at nonzero integers,
\(\sum_{d\ {\rm odd}}h(d)\le1.52\pi^2/4<3.76\).
Thus the angular increase is at most
\[
 3.76\big((49/2)\cdot12D^2+4 M_* 7^{-6}\big)<.121.                \tag{P11}
\]

## 4. Bare arithmetic and scope

With \(B(u)=\sum_{s\in\mathbb Z} w(3s/u)\), summing odd
\(d=|2s-u|\le u/6\) gives
\[
 B(u)=32[L-12L^2/u+12L(4L^2-1)/u^2],\qquad L=\lfloor(u+6)/12\rfloor
\]
for odd u. For \(u\equiv1,7\bmod12\), respectively, this equals
\(8u/9-32/u+b/(9u^2)\), with \(b=280,-440\).
Using the [exact bare clock count](physical_native_plateau_deficit_7power.md),
the clocks divisible by 3 contribute
\(B(7)+\sum_{r=1}^{n-1}7^{-2r}[B(7^{r+1})-B(7^r)]\).
Every summand is nonnegative, by nesting of the grids. The infinite sum is
\[
 (1-1/49)\left[
 \frac{56/9}{1-1/7}-\frac{32/7}{1-1/343}
 +\frac{-440+280/7^4}{441(1-1/7^8)}\right]=\frac{187432}{114095}.
\]
Clocks not divisible by 3 contribute at most \(8/(3N)\) by the odd
sampled weight sum. Thus \(V_N(M)<1.651\) for \(n\ge3\), and it tends
to this rational limit. Adding (P8), (P10), (P11) gives (P1).

For the separate changing-coupling statement, write \(a=o(n^{-1/2})\)
so \(z=O(a^2\sqrt n)=o(n^{-1/2})\). Then \(n D^2,n\beta,R\to0\).
Use the absolute version of (P9) at **every** d including zero:
no odd restriction, and add \(L_0\) to the fixed derivative sum.
The angular cost with no clipping is bounded by
\((49/2)M_*D^2\sum_d h(d)=o(1)\). Equations (P8) and (P10)
give \(o(1)\) for the other errors. This proves two-sided second-moment
transfer only under the stated shrinking hypothesis. None of these
estimates extends the finite deficit to an infinite fixed-strength subsequence.
