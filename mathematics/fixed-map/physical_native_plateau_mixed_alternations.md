# BGS-TRACE-727: First returns force signed mixed-histogram alternation at physical trace peaks

Let \(U=U_N\) be the original
odd-dimensional zero-character matrix, \(\tau=10^{-80}\). Use
\(T_m=\operatorname{Tr}U^m\), \(z_m=T_m/N\).
In the notation of [TRACE-469](physical_native_charge_histogram_collapse.md)
and [TRACE-475](physical_native_nonlinear_histogram_joint_saddle.md), put
\[
  |\operatorname{Tr}(D_{\xi}U)^m|^2=\sum_e F_m(e)\xi^e,\qquad
  n_d(e)=\#\{j:e_j=d\}\quad(d\ne0),\qquad S_m(n)=\sum_{e:n(e)=n}F_m(e).
\]
Here the absolute square means the product of the trace of the m-th power
and its conjugate on the site torus. The Fourier notation only labels
the actual original path pairs: their unmodified sum is at \(\xi=1\).
Write
\[
 q=n_1+n_{-1},\quad L=\sum_{|d|\ge2}(|d|-1)n_d,\qquad
 D=\sum_{|d|\ge2}|d|n_d=\|e\|_1-q .
\]
Thus \(D\le2L\), \(D\le2m\). A histogram is mixed here if it has both
a unit discrepancy and a nonunit discrepancy, i.e. \(qL>0\).

## W1. Exact identity with a summable first-return exception

For each coordinate unit vector \(v_j\) let \(Q_j=I-v_jv_j^*\), and set
\[
 b_{j,m}=\langle v_j,U(Q_j U)^{m-1}v_j\rangle,\qquad
 \beta_m=N^{-1}\sum_j b_{j,m}.
\]
For every finite unitary and every positive m,
\[
 \boxed{\quad
 \left|\frac{\sum_n D(n)\Re S_m(n)}{2mN^2}
       -|z_m|^2+\Re(\overline{z_m}\beta_m)\right|\le 4m/N,\qquad
              \sum_{m\ge1}|\beta_m|^2\le1. \quad}                    \tag{W1}
\]
Indeed \( |b_{j,m}|^2=\|(Q_jU)^{m-1}v_j\|^2-\|(Q_jU)^m v_j\|^2\)
by unitarity and the orthogonal split at the final coordinate.
Sum the telescope and apply Cauchy in j. No completeness or simplicity
of any spectral resolution is needed.

Write \(P_j(s)=\operatorname{Tr}(((Q_j+s v_jv_j^*)U)^m)=
\sum_{a=0}^m t_{j,a}s^a\). On the closed disk, telescoping the m
factors gives
\[
          |P_j(s)-T_m|\le m|s-1|.
\]
Each difference has trace norm at most \(|s-1|\) because it contains
one rank-one difference with contractions on both sides. By cycling the
one marked factor, \(t_{j,1}=m b_{j,m}\); also
\(|t_{j,0}-T_m|\le m\) and \(\sum_{a\ge1}|t_{j,a}|^2\le2m^2\) by
Parseval on \(P_j-T_m\). Fourier extraction in this single variable yields
\[
  \sum_e q(e)F_m(e)=
     2\Re\sum_j\sum_{a=1}^m t_{j,a}\overline{t_{j,a-1}}
      =2m\Re\left(\overline{T_m}\sum_j b_{j,m}\right)+E_1,\qquad
                     |E_1|\le6Nm^2 .
\]
The term \(a=1\) costs \(m^2\) per site before the factor two; the rest
cost at most \(2m^2\) by Cauchy.

For the total norm use \(|a-b|=a+b-2\min(a,b)\).
The two linear terms give \(2m|T_m|^2\) after summation over j because
\(\sum_j P_j'(1)=mT_m\) by homogeneity. The minimum gives a positive
sum of squares, hence the exact formula
\[
 \sum_e\|e\|_1 F_m(e)=2m|T_m|^2-
  2\sum_j\sum_{\ell=1}^m\left|\sum_{a\ge\ell}t_{j,a}\right|^2 .
\]
The inner sum over \(\ell\) equals the circle mean of
\(|(P_j(s)-T_m)/(s-1)|^2\) by geometric summation and Parseval,
at most \(m^2\). Subtract the q identity and divide by \(2mN^2\)
to get (W1). One can sharpen the constant from 4 to 3 in (W1). Put
\(Q(s)=(P_j(s)-T_m)/(s-1)\) in this paragraph only. The first
Fourier functional of \(|P_j|^2\) is
\(2\Re(\overline T_m t_{j,1})+2\int\cos\theta\,|s-1|^2|Q(s)|^2\,d\theta/(2\pi)\).
Combining it with the total norm formula gives remainder
\(-2\sum_j\int(1+2\cos\theta-2\cos^2\theta)|Q(s)|^2\,d\theta/(2\pi)\),
whose magnitude is at most \(6Nm^2\).
All weighted sums are real by sign exchange. Histogram
sign statements below concern the **real parts** of whole subtotals.

## W2. Consequences using only the two published histogram bounds

Fix \(0<\gamma<1/30\), \(m\to\infty\), \(m\le N^\gamma\).
By TRACE-469 (3a), with \(K=K_\gamma>0\),
\[
 \sum_{L\ge\max(1,\lceil Km/\log N\rceil)}|S_m(n)|
             \le C e^{-c_\gamma m}.
\]
By TRACE-475 (1), for \(m\ge2,\ (Cm)^{12}/N\le1/2\),
\(\sum_{L\ge2q/3+1}|S_m(n)|\le C m(Cm)^{9/2}/\sqrt N\).
Their sum of bounds, denoted \(\mathcal E_m\), is \(o(1)\) here and
bounds the absolute histogram mass removed by the union. Retain
\[
 \mathcal H_m=\{n:1\le L<Km/\log N,\quad L<2q/3+1\},\qquad
 P_m=\sum_{\mathcal H_m}(\Re S_m(n))_+ .
\]
Every retained histogram is mixed. The zero-L histograms have D=0,
so W1 and \(D\le2L\) give the one-sided estimate
\[
 |z_m|^2\le |z_m||\beta_m|+4m/N+
              \frac{K P_m}{N^2\log N}+\frac{\mathcal E_m}{N^2}.        \tag{W2}
\]
In particular for \(0<\delta\le1\), outside at most \(16/\delta^2\)
positive clocks per dimension, \(|\beta_m|\le\delta/4\). At every
remaining growing clock in range with \(|z_m|\ge\delta\), eventually
\[
 P_m\ge\frac{\delta^2}{2K}N^2\log N,\qquad
 \sum_{q>0}(-\Re S_m(n))_+\ge\frac{\delta^2}{4K}N^2\log N.             \tag{W3}
\]
The first bound uses \(|z_m||\beta_m|\le |z_m|^2/4\) and
\(4m/N+\mathcal E_m/N^2\le\delta^2/4\).
For the second, the full \(q>0\) signed sum is at most \(N^2+o(1)\):
the zero histogram is nonnegative, and \(q=0,L>0\) is in TRACE-475 (1).
The negative mass in (W3) may include pure-unit histograms. No claim
that individual terms have that sign is needed. The first bound also holds
for the positive mass of the real subtotals grouped by the single value
of D within \(\mathcal H_m\), since the D-weight is constant on each
such group. If this coarser choice is made, the second bound still holds
with the stated finer negative mass.

For example, choose \(0<\sigma,\eta\) with \(\sigma+\eta<\gamma\) and
\(B_N=\lfloor N^\sigma\rfloor\{0,\ldots,\lfloor N^\eta\rfloor\}\).
The inverse theorem [TRACE-725](physical_native_plateau_log_inverse.md)
forces polynomially many distinct positive differences with a fixed
height \(\delta>0\) if the canonical unmarked band is bounded below
by a positive multiple of \(N/\log N\) on a subsequence. All but
\(O_\delta(1)\) of them require both compensating masses in (W3).
Hence even the **one-sided** bound \(P_m=o(N^2\log N)\), uniformly
at those positive difference clocks, would exclude that subsequence.
The same is true of a subpolynomial number of exceptions there. A
bound at this scale is **not proved** here. These are constraints
on how a large unmarked return can arise, not on the sign of the whole
unit-component sum, and not an order-one plateau or Sine₂ result.

## Higher fixed moments and ordered alternation

This is an obstruction on the *actual* signed, unweighted charge
histograms of the original fixed-\(\tau\) map. The bounded auxiliary
probability laws below prove coefficient identities at the pin. The
conclusion does not change the map or average the measured quantity.

Retain \(T_m,z_m,F_m(e),q,L,D,S_m(n)\) and \(\mathcal H_m\) of W1–W3.
Use \(\ell=\log N\). Fix an integer \(r\ge2\) and
\[
  0<\sigma<\gamma<\min\{1/30,1/(r+2)\},\qquad 0<\delta\le1.
\]
Use any \(K=K_\gamma>0\) in [TRACE-469](physical_native_charge_histogram_collapse.md)
(3a). Thus
\[
 \mathcal H_m=\{n:1\le L<Km/\ell,\ L<2q/3+1\},\quad
 s_{m,d}=\sum_{\substack{n\in\mathcal H_m\\D(n)=d}}\Re S_m(n),\quad
 b=K/\ell .
\]
Every such histogram has **both** a unit and a nonunit discrepancy.
The index d here is total nonunit absolute mass, not a local signed gain.

For every sufficiently large odd N and all but \(O_{r,\delta}(\log N)\)
positive clocks \(N^\sigma\le m\le N^\gamma\), a peak
\(|z_m|\ge\delta\) implies
\[
  \sum_d(s_{m,d})_+,\quad \sum_d(-s_{m,d})_+
              \ \ge\ \frac{\delta^2}{2}\,N^2(\ell/K)^r .             \tag{W4}
\]
Moreover even after discarding **any** d-bins of combined absolute
mass at most \(\delta^2 N^2(\ell/K)^r/4\), the remaining sequence in
increasing d, with zeros ignored, has at least \(r-1\) sign changes.
There are only \(O_{r,\delta}(1)\) exceptional clocks per dyadic
block. The quantifiers fix r first; neither growing r nor one fixed
polynomial range valid for every r is asserted.

## W5. Positive real wedge for the two-shore error

For a path occupation vector \(n'\) of total mass m, let
\(a(n')=\#\{j:n'_j=1\}\), and write the holomorphic trace polynomial
as \(T_m(\xi)=\operatorname{Tr}((D_\xi U)^m)=\sum_{n'}T_{m,n'}\xi^{n'}\).
Define
\[
 Y_m(y)=N^{-1}\sum_{n'}y^{a(n')}T_{m,n'},\quad
 G_m(x,y)=N^{-2}\sum_e x^{\|e\|_1}y^{q(e)}F_m(e),\quad
 E_m=G_m-x^{2m}Y_m(y)Y_m^*(y),
\]
where the star conjugates coefficients only. All terms have total
degree at most \(4m\), and \(Y_m(1)=z_m\).

If \(1/2\le x<1\) and \(|y-1|\le(1-x)/8\), a single unit phase
\(\xi=e^{i\theta}\) has a probability density, relative to uniform angle,
\[
 \frac{1-x^2}{|1-xe^{i\theta}|^2}
       +2\Re(x(y-1)e^{-i\theta}).
\]
Its first term has minimum \((1-x)/(1+x)\), so the density is positive.
Geometric expansion gives \(\mathbb E \xi^k=x^k y^{\mathbf1_{k=1}}\)
for every \(k\ge1\). This is a real probability law **also for complex y**;
the negative moments are conjugates, not analytic powers of y.

Take independent site phases with this law. For real y,
\(E_m(x,y)\) is the variance of \(T_m(\xi)/N\). Indeed, each charge
records the difference of the two occupation numbers and the single
trace has the mean \(x^mY_m(y)\) after normalization. Changing one
site changes \(T_m/N\) by at most \(2m/N\), by the same rank-one
telescoping as W1. Reveal the independent phases in sequence. Each
conditional-mean increment has modulus at most \(2m/N\); the martingale
increments are pairwise orthogonal in complex \(L^2\). Hence
\[
                 0\le E_m(x,y)\le 4m^2/N                            \tag{W5}
\]
on the real wedge and at its tip by continuity.

For \(J=x\partial_x-y\partial_y\), and each fixed integer \(j\ge1\),
\[
             |(J^j E_m)(1,1)|\le C_j m^{2j+2}/N.                    \tag{W6}
\]
Indeed restrict to any \(j+1\) fixed distinct inward slopes
\((x,y)=(1-t,1+ut)\), \(|u|\le1/8,\ 0\le t\le1/2\).
A degree-n polynomial bounded by M there has its k-th derivative
at zero bounded by \(C_k n^{2k}M\).
Here is an elementary verification. Use interpolation at
\(t_i=\tfrac12\sin^2(\pi i/(2n))\), \(0\le i\le n\). The nodal
polynomial is proportional, in \(z=1-4t\), to
\((z^2-1)\sin(n\arccos z)/\sin(\arccos z)\), a polynomial by
the sine recurrence. Its z-derivative has modulus n at interior
nodes and \(2n\) at endpoints, by differentiation and limits.
Put \(S=\sum_{i>0}t_i^{-1}\le4n^2\), using
\(\sin(\pi i/(2n))\ge i/n\) and \(\sum i^{-2}\le2\).
The zero-node Lagrange basis has k-th coefficient at most \(S^k/k!\)
in modulus. For \(i>0\) the basis is a scalar times
\(t\prod_{l\ne0,i}(1-t/t_l)\); the scalar has modulus at most
\(2/t_i\) by the nodal derivative ratio, so its k-th coefficient is
at most \(2S^{k-1}/(t_i(k-1)!)\) for \(k\ge1\). Summing proves the
bound. Apply with \(n=4m\). Derivatives of order k along the rays
are polynomials of degree at most k in u with coefficients the
mixed partials times signed binomial factors. Fixed interpolation
for \(k\le j\) and the product rule prove (W6).

## W7. Uniform dyadic control of every fixed holomorphic derivative

Write \(A=y\partial_y\) and \(B_m(\xi)\) for the average \(\beta_m\)
from W1, evaluated on \(D_\xi U\). Directly selecting one site visited
once gives the polynomial identity
\[
        B_m(\xi)=(mN)^{-1}\sum_{n'}a(n')T_{m,n'}\xi^{n'} .
\]
Indeed for a fixed site, marking its unique visit in the trace and
cycling it first gives m times the return avoiding that site at all
intermediate dates. W1 gives \(\sum_m |B_m(\xi)|^2\le1\) on the
entire site torus. Thus, for the preceding independent site phases
and **complex** y, Jensen and the positive-frequency moments alone give
\[
      \sum_{m\le M}\left|x^m A Y_m(y)/m\right|^2
       =\sum_{m\le M}|\mathbb E B_m(\xi)|^2\le1.
\]
Choose integer \(M\ge2\), \(x=1-1/M\). On \(|y-1|\le1/(8M)\),
the vector \((A Y_m(y)/m)_{m\le M}\) has norm at most 4 since
\(x^M\ge1/4\). Apply the Cauchy formula componentwise and the
triangle inequality for the vector norm. Its k-th derivative at
1 has norm at most \(4k!(8M)^k\). Since \(A^{j-1}\) is a fixed
combination of such derivatives through order \(j-1\) at 1, for
each fixed \(j\ge1\)
\[
       \sum_{M/2<m\le M}\left|m^{-j} A^j Y_m(1)\right|^2\le C_j .      \tag{W7}
\]
The bound at M=2 is sufficient to start the dyadic cover here.
No variance bound at complex y has been used.

## W8. Moment separation and alternating signs

The multiplier of J on \(x^{\|e\|_1}y^{q(e)}\) is \(D(e)\).
By (W6),
\[
 \frac1{N^2}\sum_n \left(\frac{D(n)}{2m}\right)^j\Re S_m(n)
  =\left.\left(1-\frac{A}{2m}\right)^j(Y_mY_m^*)\right|_{y=1}
            +O_j(m^{j+2}/N).                                       \tag{W8}
\]
Take \(1\le j\le r\). Outside \(O_{r,\delta}(1)\) clocks per dyadic
block, all \(|m^{-j}A^jY_m(1)|\) are at most a fixed
\(\epsilon_{r,\delta}>0\) as small as desired, by (W7) and a union
bound. The right main term differs from \(|z_m|^2\) by at most
\((2^j-1)\epsilon_{r,\delta}\) by Leibniz, since \(|z_m|\le1\)
and we take \(\epsilon_{r,\delta}\le1\).
The error tends uniformly to zero by \(\gamma<1/(r+2)\).
As in W2, TRACE-469 (3a) removes \(L\ge\max(1,\lceil Km/\ell\rceil)\)
at cost \(Ce^{-cm}\), and TRACE-475 (1) removes \(L\ge 2q/3+1\)
at cost \(Cm(Cm)^{9/2}/\sqrt N\) in absolute unnormalized histogram
units. The hypotheses are \(\gamma<1/30\) and
\((Cm)^{12}/N\le1/2,\ m\ge2\), respectively. The weights in W8
are \(\le1\), and \(L=0\) has zero weight. Therefore taking
\(\epsilon_{r,\delta}\) sufficiently small yields simultaneously
\[
 \left|N^{-2}\sum_d x_d^j s_{m,d}-|z_m|^2\right|
       \le\delta^2/32,\qquad x_d=d/(2m),\qquad 1\le j\le r.           \tag{W9}
\]
All nonzero terms have \(0<x_d<b=K/\ell\).
At a \(\delta\)-peak, test with \(x^r\) and \(x^{r-1}(x-b)\).
Their absolute values on \([0,b]\) are at most \(b^r\); the first
is nonnegative and the second nonpositive there. At 1 their values
are 1 and \(1-b\), and their coefficient norms are at most \(1+b\).
By (W9) each sum is at least \(\delta^2N^2/2\) for large N, giving (W4).

For the robust sign claim suppose that, after the allowed deletion,
there are \(k_0\le r-2\) changes. At least one nonzero entry remains
by (W4). Place one root strictly between the neighboring x-values at
each change and, if the rightmost sign is positive, an additional
root at b. Denote the resulting \(k\le r-1\) roots by \(t_i\).
The monic polynomial \(P(x)=x^{r-k}\prod_i(x-t_i)\) has no constant
term, with \(P(x_d)s_{m,d}\le0\) on all retained entries.
It satisfies \(\max_{[0,b]}|P|\le b^r,\ P(1)\ge(1-b)^r\), and the
sum of absolute coefficients is at most \((1+b)^r\).
Since r is fixed, for large N the last two bounds are respectively
at least \(3/4\) and at most 2. Thus (W9) gives
\(\sum_d P(x_d)s_{m,d}>\delta^2 N^2/2\), while only the deleted
entries could contribute positively and they cost at most
\(\delta^2 N^2/4\). This contradiction proves the claim.

The inverse theorem [TRACE-725](physical_native_plateau_log_inverse.md)
supplies polynomially many peaks in these clocks if the canonical band is
of order \(N/\log N\) on a subsequence: take
\(B_N=\lceil N^\sigma\rceil\{0,\dots,\lfloor N^\eta\rfloor\}\)
with \(0<\eta<\gamma-\sigma\). Hence all but logarithmically many of those
peaks require W4 and the sign changes. No such peaks have been proved
to exist or to be absent on the literal map. Neither the order-one
plateau nor a signed upper bound for the unweighted total follows here.

## W10. Triangular cutoffs force an individually large discrepancy

For fixed r, \(\sigma,\gamma,\delta,K,b\) and \(\mathcal H_m\) as in
(W4), let h be any positive
integer, possibly depending on N. Define
\[
 q_h(k)=\max(0,\min(k,2h-k))\quad(k\ge0),\qquad
 D_h(n)=\sum_{d\ne0}(|d|-q_h(|d|))n_d .
\]
Thus \(q_1=\mathbf1_{k=1}\), \(0\le D_h\le D\le2L\) and
\(D_h>0\) iff **some single discrepancy exceeds h in absolute value**.
For \(d\ge1\) group \(s^{(h)}_{m,d}\) by \(D_h=d\) within
\(\mathcal H_m\), taking real parts as before. Discard \(D_h=0\) completely.

Then W4 and the robust \(r-1\) sign changes hold for these bins with
**unchanged constants and range**, except for \(O_{r,\delta}(h)\) clocks
per dyadic block, hence \(O_{r,\delta}(h\log N)\) clocks in total.
All witnesses remain mixed. The proof uses integer triangular weights
rather than the abrupt frequency cutoff to keep the positive-law wedge
independent of h.

### X1. Positive wedge uniform in h

Set \(x\in[1/2,1)\), \(s=1-x\), \(t=|y-1|\le s/256\), y complex.
The prescribed positive moments \(x^k y^{q_h(k)}\) are realized by a
real probability density relative to uniform angle,
\[
 \frac{1-x^2}{|1-xe^{i\theta}|^2}
       +2\Re\sum_{k\ge1}a_k e^{-ik\theta},\qquad
 a_k=x^k g_k,\quad g_k=y^{q_h(k)}-1.
\]
Extend a by zero at nonpositive indices. With forward differences,
for \(k\ge0\) we have
\[
 |g_k|\le kt e^{kt},\quad |\Delta g_k|\le t e^{(k+1)t},\quad
 |\Delta^2 g_k|\le e^{(k+2)t}
    \big(t^2+2t\mathbf1_{\{h-1,2h-1\}}(k)\big).
\]
Indeed away from either turn the three exponents are consecutive,
increasing or decreasing, or all zero; the two turns use the first
difference twice. For \(k\ge0\),
\[
 \Delta^2a_k=x^k\{s^2g_k-2xs\Delta g_k+x^2\Delta^2g_k\}.
\]
As \(x^ke^{kt}\le e^{-ks/2}\), the geometric sum and its first
index moment are bounded by \(4/s\) and \(16/s^2\). Since \(e^{2t}\le2\),
\[
 \|a\|_1\le16t/s^2,\qquad
 \|\Delta^2a\|_1\le t+16t+16t+8t^2/s+8t\le49t
\]
(the first t is for \(k=-1\)). Thus, writing \(u=|1-e^{i\theta}|\),
the perturbation has modulus at most
\(\min(32t/s^2,98t/u^2)\le130t/(s^2+u^2)\), omitting the second
bound at zero. The Poisson term is at least \(s/(s^2+u^2)\), proving
positivity. The perturbation has mean zero and the negative moments
are conjugates of the prescribed ones. For real y these are exactly
the moments required on both shores.

### X2. The only h-loss comes from the first-return energy

Replace the singleton count of \(n'\) in W5 by
\(\sum_j q_h(n'_j)\) and q by \(\sum_{d\ne0}q_h(|d|)n_d\).
Neither degree increases. W5–W6 go through with \(1/256\) instead
of \(1/8\) in the allowed slopes. The constants stay independent of h.

Fix any phase vector \(\xi\), put \(V=D_\xi U\), and use W1 for V.
Let \(R_j(z)=\sum_{m\ge1}b_{j,m}(V)z^m\) and
\(F_j(z)=\langle v_j,(I-zV)^{-1}v_j\rangle\).
First-return decomposition gives \(R_j=1-1/F_j\): peel the first
positive visit to j in a return, with the remaining return allowed
to have length zero. By finite unitary spectral expansion,
\(\Re F_j>1/2\) on the disk and \(\Re F_j=1/2\) on the circle away
from the finitely many spectral poles. Hence \(|R_j|<1\) inside,
\(|R_j|=1\) almost everywhere on the boundary and \(R_j(0)=0\).
Its positive powers are orthonormal in the coefficient \(\ell^2\)
norm: by Parseval and dominated radial limits the cross integral
reduces to the mean of a nonzero power of \(R_j\) or its conjugate,
which vanishes.

For \(a\ge1\),
\[
 a [u^a]\operatorname{Tr}(((Q_j+u v_jv_j^*)V)^m)
       =m[z^m]R_j(z)^a.
\]
Mark one of a visits and rotate it to the initial vertex. Each of the
m labelled marked times gives the same sum of a successive first
returns, without a division by orbit length, even for repetitions.
Thus the modified \(B_m(\xi)\) of W7 is
\[
 \frac1N\sum_j[z^m]\sum_{a=1}^{2h-1}\frac{q_h(a)}a R_j(z)^a .
\]
By orthonormality and Cauchy over sites,
\(\sum_m |B_m(\xi)|^2\le\sum_{a=1}^{2h-1}(q_h(a)/a)^2\le2h\).
The positive one-shore law from X1 is valid on
\(|y-1|\le1/(256M)\) at \(x=1-1/M\). Therefore the right side in
W7 becomes \(C_j h\), giving the stated exceptional count by the
same union bound. W8 now multiplies by \(D_h^j\), and W9 applies
unchanged since the zero bins make no contribution.

In particular, for any fixed \(0<\kappa<\eta<\gamma-\sigma\),
one may choose \(h=\lfloor N^\kappa\rfloor\) and
\(B_N=\lceil N^\sigma\rceil\{0,\ldots,\lfloor N^\eta\rfloor\}\).
In TRACE-725 choose the loss \(\epsilon>0\) smaller than both
\(\eta/2\) and \(\eta-\kappa\). Its polynomial number of distinct
positive peak differences, conditional on a large canonical band,
dominates \(h\log N\). Hence W4 and alternating signs would be forced
on polynomially many clocks even with a polynomial individual
gain threshold. No anti-coherence or order-one conclusion is assumed.
