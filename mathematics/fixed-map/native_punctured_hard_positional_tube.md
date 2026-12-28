# Punctured positional hard tubes at three original fixed-map levels

**Claim ID (candidate):** BGS-TRACE-998. This result is finite and
unsigned. It does not evaluate the mixed terminal or the complete
Heisenberg-scale statistic.

## Exact comparison at the same dimension

Use the original \(U=e^{iN\tau A}M\), \(\tau=10^{-80}\),
\(N=41^n\), \(T=5N/41\), and \(W=\operatorname{Ad}_{U\otimes U}\).
In the Hilbert--Schmidt space of two-factor matrices, \(D_1\) projects
onto the matrix units \(|xy\rangle\langle xy|\), and \(D_2\) onto the
units \(|xy\rangle\langle yx|\). Their intersection \(D_{12}\) has
rank \(N\); set \(D=D_1+D_2-D_{12}\), of rank \(2N^2-N\).
Take the arc \(I=[-\alpha,\alpha]\) in turns with
\(\alpha=\pi^{-1}\arcsin(1/(4T))\), exactly the chord cutoff
\(|\lambda-1|\leq1/(2T)\). Let \(I^\circleddash=I\setminus\{0\}\).
Here a spectral projection uses the argument in turns, and
\(\operatorname{Tr}\) on the four-replica space is not normalized.

At \(n=30,31,32\), respectively, the normalized mass
\(N^{-1}\operatorname{Tr}(D1_{I^\circleddash}(W)D)\) is above
\(15.977,15.976,15.7825\). At each of those same finite dimensions,
the Cesaro mean in \(m\geq0\) of
\(N^{-1}\operatorname{Tr}(D1_{I^\circleddash}(W^m)D)\) is below
\(2.612\). The comparison is unchanged on replacing \(D\) by
the complement of the identity and swap within \(D\), because
these two vectors lie at phase zero for every \(W^m\).
No assertion is made for the additional primitive endpoint.

## A positive hard-arc minorant

Put \(z_r=\operatorname{Tr}(U^r)/N\) and
\(S_r=\sum_x|(U^r)_{xx}|^2\).
For each \(r\), the two matching traces separately equal \(S_r^2\),
and the intersection trace equals \(\sum_x|(U^r)_{xx}|^4\). Thus
\[
 \operatorname{Tr}(D W^r D)
 =2S_r^2-\sum_x|(U^r)_{xx}|^4
 \geq 2N^2|z_r|^4-N.
\]
The left side is nonnegative, since the sum of squares in the subtracted
term is at most \(S_r^2\). The periodic triangle
\(g(x)=(1-\|x\|_{\mathbb R/\mathbb Z}/\alpha)_+\) lies below \(1_I\).
Its Fourier coefficients
\(\alpha\{\sin(\pi r\alpha)/(\pi r\alpha)\}^2\) are nonnegative and
absolutely summable. Keep \(r=0\) and just the clocks \(r=\pm kT\),
\(1\leq k\leq48\). This proves a strict lower certificate via
\[
 \frac{\operatorname{Tr}(D1_I(W)D)}N\ \geq\
 \alpha N\left\{2-\frac1N+
 2\sum_{k=1}^{48}\operatorname{sinc}^2(\pi kT\alpha)
  \left(2|z_{kT}|^4-\frac1N\right)\right\}.
\]
Here \(\operatorname{sinc}(y)=\sin(y)/y\). The clocks are not chosen
as an ensemble or as an alternative pin. The exact original angular
transport of [TRACE-997](native_multicut_fixed_angular_transport_through32.md)
gives \(|z_{kT}|>1-(44/7)k\delta_n\) with the stated \(\delta_n\).
Also \(\alpha N>287/440\) and
\(\pi kT\alpha\in[k/4,k/4+k/10^6]\).
Use degree-63 Taylor of sine at \(k/4\), remainder bounded by
\((k/4)^{64}/64!\), and the unit Lipschitz constant to correct the
argument displacement. Directed rational arithmetic gives the respective
full centered bounds \(15.97733,15.97663,15.78777\).

## Paired eigenvectors by a squared Poisson comparison

For any orthonormal eigenbasis \(\psi_a\) of \(U\), let
\(p_{xa}=|\psi_a(x)|^2\) and let
\(\mathcal I=\sum_{x,a}p_{xa}^2\).
Let \(0<r<1\), \(d=1-r\), and \(\epsilon=\|U-M\|\).
For a circle point \(|\lambda|=1\), write \(G_U=1-r\bar\lambda U\)
and \(G_M=1-r\bar\lambda M\). If \(r\epsilon/d<1\), Neumann
inversion of
\(G_U=G_M(1-G_M^{-1}r\bar\lambda(U-M))\) gives
\[
 \|G_U^{-1}\delta_x\|
 \leq(1-r\epsilon/d)^{-1}\|G_M^{-1}\delta_x\|.
\]
Multiplying the squares by \(1-r^2\) compares the Poisson-smoothed
local spectral measures for every \(\lambda\). Square again and
integrate. The \(L^2\) inner product of two translates of the Poisson
kernel is the positive Poisson kernel of parameter \(r^2\).
Keeping its same-label terms on the \(U\) side, and using Parseval
on the \(M\) side, gives
\[
 \mathcal I \leq
 \frac{1-r^2}{1+r^2}\,(1-r\epsilon/d)^{-4}
 \sum_{k\in\mathbb Z}r^{2|k|}\sum_x|(M^k)_{xx}|^2 .
\]
Eigenvalue degeneracy does not invalidate this inequality: additional
coincident-angle pairs have nonnegative weights.

The exact Weyl covariance of \(M\) uses the bare matrix
\(\begin{psmallmatrix}3&4\\2&3\end{psmallmatrix}\). If \(b_k\)
is its upper-right entry at time \(k\), a column of \(M^k\) has
constant modulus along orbits of the position translation by \(b_k\),
so \(|(M^k)_{xx}|\leq\sqrt{\gcd(b_k,N)/N}\).
Here \(b_k=2v_k\) for \(u_k+v_k\sqrt2=(3+2\sqrt2)^k\).
At the 41-adic split root \(\sqrt2\equiv17\), the unit \(3+2\sqrt2\)
has order 5 modulo 41. Its fifth power is \(3363+2378\sqrt2\)
and \(2378=41\cdot58\). The difference of its fifth power and inverse
has valuation one; the sum is a unit. Odd-prime valuation lifting
therefore gives, for every \(a\geq1\),
\[
 41^a\mid b_k\quad\Longleftrightarrow\quad
 5\cdot41^{a-1}\mid k .
\]
Expanding \(\gcd(b_k,N)\) into divisibility layers and using
\((1-r^2)\sum_{j\geq1} r^{2jL}\leq1/L\) gives
\[
 \mathcal I\leq (1-r\epsilon/d)^{-4}
 \frac{(1-r^2)N+2(1+8n)}{1+r^2}.
\]
The bound \(\epsilon\leq1.58N\tau\) follows from the Wiener norm of
the fixed kick. With \(d=(c\sqrt N)^{-1}\) and \(c=3000000,12000,48\)
respectively, one has \(r\epsilon/d<1/5\), and the three bounds on
\(\mathcal I/\sqrt N\) are \(8.2\cdot10^{-7},0.000204,0.051\).
In particular this is a finite eigenvector estimate, not an asserted
asymptotic law at the pinned coupling.

## Removing all exact zero phases and computing the late bound

For a product eigenoperator \(|\psi_a\psi_b\rangle
\langle\psi_c\psi_d|\) its signed phase vector is
\(v=e_a+e_b-e_c-e_d\); the \(D\)-weight is at most
\(I_{ac}I_{bd}+I_{ad}I_{bc}\), where
\(I_{ab}=\sum_xp_{xa}p_{xb}\). The matrix \(I\) is nonnegative,
positive semidefinite and bistochastic; \(\operatorname{Tr}I=\mathcal I\)
and \(\operatorname{Tr} I^2\leq\mathcal I\).
The entire sector \(v=0\) has mass at most
\(2\mathcal I^2+2\mathcal I\) by the two label matchings.

The explicit \(r=4\) theorem of [TRACE-826](physical_native_41_late_clock_gaussian_plateau.md)
applies: \(41^9>16\cdot1024^4\) and \(41^{n-9}-2>4\).
It gives a common exceptional eigenlabel set of size at most
\(K=2(41^9-1)\). Every nonzero phase vector with a nonzero outside
charge yields a non-root-of-unity multiplier. The remaining
\(v\ne0\) vectors have no outside labels, or at most one identical
neutral outside label on each shore. The first group weighs at most
\(2K^2\) by bistochasticity. The second has four placements and
weighs at most \(4K(\mathcal I+1)\): the direct product is bounded by
summing \(I_{cc}I_{ab}\) and the crossed product is bounded with
\((I^2)_{ab}=\sum_c I_{ac}I_{cb}\), for exceptional \(a,b\).
Thus the remaining exact stationary mass is at most that exceptional
sum. Subtract both bounds from the retained positive lower
certificate. The directed rational replay gives the stated punctured
bounds.

For the own-level Cesaro average, a non-root-of-unity multiplier
is equidistributed in the circle under integer powers, so the
punctured arc has average occupation \(2\alpha\).
This applies to every label with outside charge. For the
exceptional-only \(v\ne0\) sector use the full mass bound without
assigning any distribution; \(v=0\) is identically removed. It follows
that the normalized Cesaro value is at most
\[
 2\alpha(2N-1)+[2K^2+4K(\mathcal I+1)]/N <2.612
\]
at all three levels. The exact phase-one atoms are removed in both
measurements. This comparison requires no change of coupling or
quantization, but it supplies no result for an infinite subsequence,
the mixed signed terminal, or the canonical \(V_N\).


## Sharpened finite estimates

At the same three literal levels, the punctured unsigned positional mass divided by $N$ exceeds $16.3987,16.3987,16.3552$ respectively. The fixed-dimension integer Cesaro mass lies strictly between $2.610141066707$ and $2.610141066708$. The exact phase-one atoms are exhausted by balanced pairings using TRACE1005, not a conjectured absence of arithmetic relations. See the [complete refinement and its reproducible directed arithmetic](native_finite_transport_refinement_through32.md).
