# All cyclic words on the native pure inverse pair at exact depths 10–13

**Claim:** BGS-TRACE-1011.
This addendum completes the **same pure-pair mask** as
[the alternating-word annex](native_n34_sixth_parallel_alternating_equal7.md),
by retaining all the other cyclic words. It uses the original zero-character
map, physical Taylor scale and chronological window of
[BGS-TRACE-1008](native_n34_sixth_date_sectors.md), without a spectral
projection. The
[exact replay](../../computations/verification/replay_native_n34_sixth_parallel_pure7_all_words.cjs)
and [reference stdout](../../evidence/research/native_n34_taylor_sectors/parallel_pure7_all_words_expected.txt)
verify the finite residue guards and the directed arithmetic below. The
alternating calculation has its own replay and is an input to the final
signed comparison.

## 1. Statement

Let \(p=41,\ N=p^{34},\ \beta=N10^{-80}\),
\(k=\lfloor(42000\beta^2)^{-1}\rfloor\), and \(m=5k\). In the unweighted
homogeneous sixth coefficient of the original chronological-minus-unordered
Hilbert–Schmidt comparison, keep six distinct physical dates and at each
date a raw rail literally \((0,7)\) or \((0,-7)\). Require that the six
actual split slopes agree modulo \(p^d\), but not all agree modulo
\(p^{d+1}\), for \(d=10,11,12,13\). Set all retained formal times equal to
\(\beta\). Let \(S^{\rm all}_{10:13}\) be the resulting real signed subtotal,
including **all cyclic words** on those signed rails.

Then
\[
 -8.013\cdot10^{-11}<S^{\rm all}_{10:13}<-7.968\cdot10^{-11}.
\]
Specifically, if \(U_d\) is the same signed contribution restricted to
nonalternating cyclic words at exact depth \(d\), the absolute estimates
used here are
\[
 |U_{10}|<2.066\cdot10^{-13},\qquad
 |U_{11}|<5.246\cdot10^{-23},\qquad
 |U_{12}|+|U_{13}|<4.79\cdot10^{-28}.
\]
The word class is disjoint from the alternating one. Neither statement
estimates other raw rails, other depths, all six dates, any projected
statistic, or the full Taylor loss.

## 2. Completion on the true chronological simplex

Use the raw half-wedge convention of
[FM-001](fixed_model_symmetry_theorem.md), and the native scalar
\(g=49\epsilon/\sqrt2\) of the alternating annex
(\(\sqrt2\equiv17\bmod p,\ \lambda=3+2\sqrt2,\ \log(\lambda^5)=p\epsilon\)).
The ordinary zero-character Fourier coefficients of these two raw rails
are both \(9/20\)
([TRACE-939](physical_native_bare_canonical_curvature.md)).

Fix the first high clock \(A_0\) of the six dates. As in the
alternating annex, all physical date residues modulo 5 are equal,
there are three signs of each kind, and the five relative high
clocks are divided by \(p^{d-1}\). Write them, in physical chronological
order, as
\[
  0=x_0<x_1<\cdots<x_5\le K_A,\qquad
  K_A=\left\lfloor\frac{k-1-A_0}{p^{d-1}}\right\rfloor .
 \tag{1}
\]
There are five physical choices of the common residue and at most
\(k\) choices of \(A_0\) for each. Set
\[
 M=p^{34-d},\qquad n=34-2d,\qquad e=\max(34-3d,0).
\]
On (1), vector closure is the exact integer equation
\(\sum_i\sigma_i x_i=0\), the congruence
\(\sum_i\sigma_i x_i^2=0\bmod p^n\), and, if \(e>0\), the additional
cubic congruence \(\sum_i\sigma_i x_i^3=0\bmod p^e\). This is the same
even/odd Taylor reduction as in the alternating annex: the possible cubic
term in the odd equation first gives divisibility of the linear power
sum by \(p^{2d}\), and when \(e=0\) it gives divisibility by \(M\).
The range of the linear sum is strictly below either relevant divisor.
In particular \(K_A<M\), and the integer linear closure on the support of
(1) equals its congruence modulo \(M\). Depth exactly \(d\) is the
condition that the relative vector is primitive modulo \(p\).

For a fixed cyclic word, put
\[
 \ell_i=\sigma_i\Big(\sum_{j\ {\rm after}\ i}\sigma_j
                         -\sum_{j\ {\rm before}\ i}\sigma_j\Big)
\]
where the sums refer to a fixed representative of that word, while
the indices \(i\) still refer to the physical chronological labels.
Then \(\sum_i\ell_i=0\). Expanding the native wedge as in the
alternating annex gives the linear phase \(e_M(g\sum_i\ell_i x_i)\)
times the cubic phase of modulus \(p^e\) if \(e>0\). Here and below
\(e_q(s)=\exp(2\pi i s/q)\); \(e=0\) means there is no cubic phase or
cubic congruence. A choice of the opposite overall Fourier sign does
not affect any centered frequency bound.

Complete the true indicator of (1) on \((\mathbb Z/M)^5\). For the
completion use the linear congruence modulo \(M\), the quadratic cone
modulo \(p^n\) and its primitive condition, and include the cubic
congruence indicator and cubic phase. This completed expression is used
only because it agrees **exactly on the support of (1)** with the
original closure and phase. There is no claim of equivalence outside
that support. Eliminate one unanchored clock with sign \(\pm1\) modulo
\(M\). Its exact substitution is linear on the completed lattice.
The reduced form \(q_2\) in the four remaining coordinates is
nondegenerate modulo \(p\): the ambient diagonal in the five relative
clocks is nondegenerate, and the orthogonal complement of the linear
hyperplane is the all-ones vector of norm \(-\sigma_0\ne0\).
The cubic congruence and phase now form a single function \(\varphi\)
of the four coordinates modulo \(p^e\), with \(|\varphi|\le1\).
Thus the next estimates do not erase or approximate any phase.

## 3. Complete Fourier estimate with a bounded low cubic weight

For a dual vector \(\eta\bmod p^n\) write
\(s=\min(n,v_p(\eta))\), with vector valuation the minimum over its
components and \(s=n\) at zero. Let \(S_n(\eta)\) be the unweighted
quadratic-cone Fourier sum, first without the primitive condition.
Additive orthogonality represents it as
\[
 p^{-n}\sum_{\lambda\bmod p^n}
 \sum_{x\bmod p^n}e_{p^n}(\lambda q_2(x)+\eta\cdot x).
 \tag{2}
\]
If \(v_p\lambda=j<n\), the sum vanishes unless \(p^j\) divides
every component of \(\eta\). After nondegenerate integral
diagonalization, four one-dimensional completed Gaussians then have
total magnitude \(p^{2(n+j)}\). One may obtain the scalar Gaussian
magnitude by squaring and summing the difference variable: for a
unit coefficient at exponent \(r\), the inner linear sum vanishes
unless the difference is zero, giving squared magnitude \(p^r\);
the \(p^j\) lifts supply the omitted factors. Summing the \(j\) levels
in (2), and including the \(\lambda=0\) term only at \(\eta=0\),
gives
\[
 |S_n(\eta)|\le \frac{p}{p-1}\,p^{2n+s}.
\]
Remove the nonprimitive solutions \(x=p y\). They contribute zero
unless \(p\mid\eta\); if \(p\mid\eta\) their sum equals
\(p^4S_{n-2}(\eta/p)\), by summing the surplus digit in each of the
four coordinates. Its bound is at most \(\frac{p}{p-1}p^{2n+s-1}\).
Since \((p+1)/(p-1)<2\), the primitive Fourier sum
\(S_n^{\rm prim}\) satisfies \(|S_n^{\rm prim}(\eta)|\le2p^{2n+s}\).

For \(e>0\), expand \(\varphi\) in normalized Fourier series on
\((\mathbb Z/p^e)^4\). Its coefficient \(\ell^2\) norm is at most 1,
and its coefficient \(\ell^1\) norm is at most \(p^{2e}\) by
Cauchy–Schwarz. The completed weighted sum is a combination of
\(S_n^{\rm prim}(\eta+p^{n-e}u)\) with these coefficients. If
\(s<n-e\) all these shifts keep valuation \(s\), giving the bound
\(2p^{2n+s+2e}\). If \(s\ge n-e\), these shifts instead exhaust the
whole subgroup of duals supported on \(\mathbb Z/p^e\).
Exact Parseval on that subgroup gives
\[
 \sum_{u\bmod p^e}
   |S_n^{\rm prim}(\eta+p^{n-e}u)|^2
   =p^{4e}\sum_{a\bmod p^e} C(a)^2 ,
\]
where \(C(a)\) counts the primitive cone lifts of \(a\).
At a primitive cone point the gradient is nonzero modulo \(p\),
so \(C(a)=p^{3(n-e)}\) or zero. At most \(2p^{3e}\) residues \(a\)
are possible: the nonzero quadratic has at most \(2p^3\)
zeros modulo \(p\), and primitive points have \(p^3\) lifts per
digit. The square root above is thus at most
\(\sqrt2\,p^{3n+e/2}\le 2p^{2n+s+2e}\).
The same claimed weighted bound for \(e=0\) is just the unweighted
bound. This \(p^{2e}\) loss, rather than a bound on the number of phase
values, is essential at depth 10.

Let \(h=(h_1,\ldots,h_5)\bmod M\) be an original Fourier variable in
the true relative-clock coordinates and extend it by \(h_0=-\sum h_i\).
The completed sum vanishes unless \(h+g\ell\), restricted to the linear
hyperplane, is divisible by \(p^d=M/p^n\): sum the \(d\) surplus
digits in each free clock. At level \(s\) this condition strengthens
to the exact congruence
\[
 h_i+g\ell_i\equiv\Lambda\sigma_i
       \pmod{p^{d+s}}\quad(0\le i\le5)
 \tag{3}
\]
for a scalar \(\Lambda\); the anchor follows by the zero sums on
both sides. After the \(p^{4d}\) lifts, the whole completed weighted
amplitude at this level is bounded by
\[
 2p^{68+s+2e}.
 \tag{4}
\]

## 4. A required off-center frequency in each nonalternating word

Let \(\ell_i/\sigma_i\) be called the word ratio. The difference
between consecutive word ratios is the signed sum of the two consecutive
raw signs, up to reversing the direction of subtraction, including
the cyclic seam since the total of the signs is zero. Thus all ratios
are equal if and only if the word alternates. If all five unanchored
ratios were equal, the anchor would have that ratio too by
\(\sum\ell_i=\sum\sigma_i=0\). A nonalternating word therefore
has two unanchored indices \(i,j\) whose ratio difference \(D\)
is nonzero, even, and of magnitude at most ten (the individual
ratios are odd and have magnitude at most five).

Put \(q=p^{d+s}\). Multiply (3) at \(i,j\) by their respective signs
and subtract:
\[
 \sigma_i h_i-\sigma_j h_j\equiv -gD\pmod q.
 \tag{5}
\]
There is a literal arithmetic guard, common to all these depths:
\[
  |gD|_q>q/80
   \quad \text{for } 10\le\log_p q\le24,\
                  |D|\in\{2,4,6,8,10\}.
 \tag{6}
\]
Here \(|x|_q\) is the centered residue distance. Obtain \(g\)
modulo \(p^{33}\) by the unit Hensel lift of \(\sqrt2\) and the
principal logarithm of \(\lambda^5\), with terms through degree 33;
the remaining terms vanish since \(j-v_p(j)\ge34\) for \(j\ge34\). The replay verifies all 75 inequalities by
integer comparison. No unrestricted lower bound on \(|gD|_q\)
is asserted.

The relation must control **true contour coordinates**, not a
gauge-dependent \(h_i\) chosen from an independent box. Put
\(t_i=\sum_{j=i}^5 h_j\) for \(i=1,\ldots,5\), and \(t_6=0\).
At any choice of simplex pole \(i_*\), the five actual frequencies
are the differences \(t_i-t_{i_*}\), \(i\ne i_*\); this is a
unimodular change. Each \(h_i\) is a difference of two of those
nodes. Thus the left side of (5) has coefficient \(\ell^1\)
norm at most four and uses at most four of the true differences.
By (6) at least one of them has centered residue distance
\(>q/320\). The choice of such a coordinate is overcounted by at
most four.

There remains a **different** true coordinate to sum freely. Indeed,
the coefficient of \(\Lambda\) in the node \(t_i\) is
\(b_i=\sum_{j=i}^5\sigma_j\), with \(b_6=0\).
Adjacent nodes in the six-cycle have distinct values, including the
seam since \(\sigma_0\ne0\). At most three nodes can share the pole
value \(b_{i_*}\). At least three actual differences
\(b_i-b_{i_*}\) are nonzero and of magnitude at most three,
therefore units. Choose one of them distinct from the large
coordinate. Fixing its full true frequency fixes \(\Lambda\bmod q\),
so all four other frequencies lie on prescribed progressions
modulo \(q\). In particular the large coordinate occupies a genuinely
off-center progression. No independence of residue constraints has
been used.

## 5. Exact simplex contour and harmonic estimates

In (1) subtract one from each strict gap, and add a single slack
coordinate for the cutoff. The normalized modulus of its Fourier
transform is bounded by
\[
 M^{-5}|\widehat f(h)|
 \le e_{\rm nat}\sum_{i_*=1}^6
          \prod_{i\ne i_*} w(t_i-t_{i_*}),\qquad
 w(z)=\left[M\max\left(\frac1{K+5},
              |1-e_M(z)|-\frac1{K+5}\right)\right]^{-1},
 \tag{7}
\]
where \(K=\lfloor k/p^{d-1}\rfloor\) and \(e_{\rm nat}=\exp(1)\).
Here the shifted support is either empty or a single integer simplex;
there is no box or enlarged time range substitution in the Fourier
identity. A direct derivation of the bound is as follows. Its
unnormalized Fourier sum, up to a unit phase from the strict gap
shifts, is the complete homogeneous polynomial of degree \(K_A-5\)
in the six nodes \(z_i=e_M(-t_i)\). For degree \(b\ge0\), the polynomial
is the contour integral of
\(\zeta^{b+5}/\prod_i(\zeta-z_i)\) divided by \(2\pi i\);
this follows by expanding at infinity. Integrate along the outer
boundaries of the union of disks of radius \(1/(K+5)\) centered at
the six nodes. On an arc incident to \(i_*\), its pole factor cancels
the arc-length radius; each other distance is at least the radius
and at least \(|z_i-z_{i_*}|\) minus that radius. The numerator is
at most \(e_{\rm nat}\), since \(b+5=K_A\le K\). The arcs of each
center have total length no more than one circumference, also if
centers coincide. Taking absolute values proves (7).

Put \(\mu=(K+5)/M\). For the literal parameters
\(\mu<1/32{,}000{,}000\), \(\log(K+5)<74\) and
\(\log(2M)<97\). The first two comparisons are checked by integer
arithmetic and a finite lower series for the exponential; the
last follows from \(M\le41^{24}\) and \(41<\exp(4)\).
For centered \(|z|\ge1/\mu\) the elementary sine chord estimate
\(|1-e_M(z)|\ge4|z|/M\) gives \(w(z)\le1/(3|z|)\).
For the same range with \(|z|\le M/4\) use the chord from \(0\)
to \(\pi/4\) instead: \(M|1-e_M(z)|\ge4\sqrt2 |z|\), giving
\(w(z)<5/(23|z|)\). Always \(w(z)\le\mu\).
It follows by elementary reciprocal summation that
\[
 \sum_{z\bmod M} w(z)
 \le 2+3\mu+\frac{10}{23}(1+\log(K+5))+\frac43<36 .
 \tag{8}
\]
For the last range \(|z|>M/4\), the sum of reciprocals on either
side is at most 2, which suffices for the displayed \(4/3\).
For a progression of spacing \(q\), discard a closest value to
zero. Remaining distances on each side are bounded below by
\(q(j-\tfrac12)\), \(j\ge1\). Since \(q/2>1/\mu\), both reciprocal
tails cost less than \(84/q\):
one can use \(\tfrac{2}{3q}(2+\log(2M))\).
The original closest value contributes at most \(\mu\), so any
ordinary progression has weight below \(1/31{,}000{,}000\).
For the large coordinate its closest distance is \(>q/320>1/\mu\),
so its full weight is at most
\[
   \frac{320}{3q}+\frac{84}{q}<\frac{191}{q}.
 \tag{9}
\]
The inequalities on \(q\) and \(\mu\) and the ordinary weight
comparison are checked at the smallest \(q=p^d\) at each depth;
they then hold for all its shells.

## 6. Directed caps and combination

Combine each pole in (7) with the four large-coordinate alternatives,
the genuine free factor in (8), and (9) with three ordinary
progressions. The primitive factor 2 in (4) and the four alternatives
give the product factor 8. The six-pole factor satisfies
\(6e_{\rm nat}<408/25\). At a given exact valuation shell the
\(q^{-1}=p^{-d-s}\) in (9) cancels \(p^s\) in (4), leaving
\(p^{68-d+2e}\). There are at most \(n+1\) shells, including
\(s=n\).

For each fixed chronology the sum of absolute cyclic word
coefficients including the outer trace factor 2 is
\(21720/720=181/6\): scan all \(5!\) representatives by the
prefix/increasing-suffix rule in the alternating annex. Using
that full mass is safe even though only nonalternating words are
retained here. The five common date residues and the twenty sign
strings have total raw weight \(100(9/20)^6<1.05\), and the first
high clock has at most \(k\) choices. With \(\beta^6=N^6/10^{480}\),
put
\[
 {\cal C}
 =\frac{k N^6}{10^{480}}\,
    \frac{408}{25}\frac{181}{6}\frac{105}{100}\,
    \frac{8\cdot36}{(31{,}000{,}000)^3}.
\]
The four-depth bounds can therefore be taken as
\[
 \begin{split}
 |U_{10}|&\le {\cal C}\,191\cdot15\,p^{66},\\
 |U_{11}|&\le {\cal C}\,10900\cdot13\,p^{59},\\
 |U_{12}|+|U_{13}|&\le {\cal C}\,191(11p^{56}+9p^{55}).
 \end{split}
\]
The second line deliberately weakens \(191\) to \(10900\) for a
common conservative reported cap. The exact integer replay compares
these three rational bounds to \(2.066\cdot10^{-13}\),
\(5.246\cdot10^{-23}\), and \(4.79\cdot10^{-28}\), respectively.
The beta factor occurs only once; no asymptotic or effective horizon
replaces this normalization.

Finally add the exact signed alternating interval from the companion
\((-7.99144203\cdot10^{-11},-7.989222\cdot10^{-11})\).
In units of \(10^{-30}\) the sum of the three upper absolute caps
is \(206600000052460479\). Subtracting and adding this integer
respectively to the outward endpoints of the alternating interval
gives an interval strictly inside
\((-8.013\cdot10^{-11},-7.968\cdot10^{-11})\).
The result therefore covers every cyclic word **for this pure pair and these
four exact depths**, but cannot be transferred to different raw rails
or a complete sixth coefficient.
