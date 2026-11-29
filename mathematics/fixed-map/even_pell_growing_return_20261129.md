# Growing dyadic Pell towers: a nonlinear signed return bound

The coupling in this theorem is allowed to shrink with dimension. This is not
an asymptotic spectral result at the fixed literal coupling.

Use the canonical literal Weyl kick and both-parity quantization. Set
$D=2^s$, $N=Du_r$, $T=Dr$, $r\ge41$ odd and $s\ge3$. Put
$t=N\tau$, $A_j=M^j A M^{-j}$, $B=\sum_{j<T}A_j$.
The scalar bare return is $M^T=\rho I$ and
$V=\rho^{-1} U^T=\prod_{j=0}^{T-1}\exp(itA_j)$, in increasing order.
Write $\|\cdot\|_p$ for normalized Schatten norms.

**Theorem.** An absolute constant for the literal kick satisfies
\[
 \|V-I-itB\|_2\le C t^2 rD(1+s+\sqrt{D/r}).
\]
Also for $q=T/4$, the sum $\sum_{a=0}^3 A_{j+aq}$ is
$4M^j E M^{-j}$, where $E$ contains only the position modes
$k=\pm2,\pm6,\pm8$. On any consecutive $m\le r$ times in the first
quarter, the product of the four aligned slices differs from
$\exp(4it\sum_{j\ \mathrm{in\ slice}}M^j E M^{-j})$ by $O(t^2 m)$.

## 1. Uniform fourth-moment bound

Identify the label $(\ell,k)$ with $\ell+k\sqrt2$ in
$ℤ[\sqrt2]$; $S$ acts by $\lambda=3+2\sqrt2$. Both absolute
embeddings of each supported label are less than 14, and no label is zero.
For a consecutive interval of length $m$, write $J=\lceil m/r\rceil$.
Then
\[
 \left\|\sum_{j\in I} A_j\right\|_4^4
 \ll r^2J^2\{1+(J/D)(s+1)\}+rJ^3.
\]
Expand the fourth power of the self-adjoint sum. Only ordered tuples
of labels with zero sum modulo $N$ have nonzero trace; all phases have
modulus one. The following count therefore applies without assuming
uncorrelated signs.

First reduce modulo $u_r$. Cut the cyclic set of base times modulo $r$
at a largest gap, and shift by the nearest integer to the midpoint of the
remaining arc. All exponents lie within $3r/8+1/2$ of zero; this shift and
any wrapping are legitimate because $S^r=I\bmod u_r$. Both embeddings of
the sum have magnitude below $56\lambda^{3r/8+1/2}<u_r$ for odd $r\ge41$,
using $u_r=(\lambda^{r/2}-\lambda^{-r/2})/2$. Thus both integer
coordinates, also of magnitude below $u_r$, vanish. In this exact relation,
every internal gap of length at least five separates zero subsums:
translate the first exponent on the right to zero. In its contracting
embedding the right sum is bounded by 56; if nonzero, its integral norm
forces expanding magnitude at least $1/56$. The left expanding magnitude
is at most $56\lambda^{-5}<1/56$. This contradicts exact cancellation
unless both sums vanish. No singleton can vanish. The possible base
patterns are therefore either a cluster with all consecutive gaps at most
four (at most $O(r)$ choices), or two exact balanced pairs (at most
$O(r^2)$ choices). Ordering and label choices are absolute constant
factors.

For the lifts, use $L=\lambda^r$ and let $v(x)=\nu_2(\operatorname{Norm} x)$
for nonzero $x$, $v(0)=+\infty$. Then
$v(a+b\sqrt2)=\min(2\nu_2(a),1+2\nu_2(b))$ since the two valuations
have different parities. In particular, congruence modulo $D$ means
the difference has $v\ge2s$. Multiplication adds valuations.
For $h\ne0$, $H(h)=v(1-L^h)$ is 2 for odd $h$ and
$3+2\nu_2(h)$ for even $h$, by the odd/even Pell factorizations
and because $r$ is odd. Supported norms have valuation at most 7.

A fixed base time has at most $J$ lifts, lying in an interval of $J$
consecutive integers. Changing a chosen cyclic representative translates
its lift interval by an integer; all lag ranges lie in $[-J-2,J+2]$
after taking simultaneous representatives near the original interval.
For four clustered labels, three lifts determine the fourth modulo the
period of its supported label under $L$ modulo $D$. Indeed the equality
between two choices at lift difference $h$ is $v(w)+H(h)\ge2s$.
This forces $h\equiv0\bmod 2^{\max(0,s-5)}$.
Since $J\le D$ over the return, there are $O(1)$ fourth choices,
hence $O(J^3)$ lifts per four-cluster base.

For two exact balanced pairs, use terms $L^i w'(1-L^a)$ and
$L^j z'(1-L^b)$, where the primes indicate base-time unit translates,
with the same norm as their respective labels. The simultaneous wrap of
base representatives need not preserve the lift intervals, but moves
each by at most one relative to an unwrapped interval; this yields the
lag range just described. If one pair term is zero modulo $D$, both
are, and the two lags have $O(1)$ choices by the period bound; only
$O(J^2)$ anchors remain.

Otherwise the two terms must have the same valuation $v_0<2s$: unequal
valuations cannot cancel to valuation $2s$ by coordinatewise parity.
Both terms are divisible by $2^{\lfloor v_0/2\rfloor}$ in each
coordinate. Taking norms of two opposite vectors modulo $D$ improves
the congruence modulus to $2^{s+\lfloor v_0/2\rfloor}$: the difference
of their quadratic norms is a sum of a multiple of $D\cdot 2^{\lfloor v_0/2\rfloor}$ and a multiple of $D^2$.
Fix $a$. All candidate $b$'s have the same $k_0=\nu_2(b)$, since
$v(z')+H(b)=v_0$ and $H$ separates odd from even valuations.
If $b,c$ are two candidates with $b\ne\pm c$, write
$f(b)=2-L^b-L^{-b}$, and factor
\[
 f(b)-f(c)=-(L^b-L^c)(1-L^{-(b+c)}).
\]
Both $b-c,b+c$ are even and the smaller of their valuations is
$k_0+1$. The left side is rational integral, so its ordinary
2-adic valuation is half its norm valuation and equals
$4+k_0+\max(\nu_2(b-c),\nu_2(b+c))$.
The norm comparison gives divisibility of
$\operatorname{Norm}(z')(f(b)-f(c))$ by
$2^{s+\lfloor v_0/2\rfloor}$. Here
$\lfloor v_0/2\rfloor-v(z')\ge k_0-3$ by $v(z')\le7$.
Consequently all candidates are in the two classes $b\equiv\pm c$
modulo $2^{\max(0,s-7)}$, and at most $O(1)$ candidates occur in
the lag interval. This deliberately loose modulus works uniformly for
every supported norm.

For fixed lags and first anchor, two second anchors at difference $h$
satisfy $v_0+H(h)\ge2s$. This gives at most
$O(1+J\,2^{\nu_2(a)}/D)$ second anchors, as
$v_0=v(w')+H(a)\le10+2\nu_2(a)$.
Finally $\sum_{1\le |a|\le J+2}2^{\nu_2(a)}\ll J(1+\log(2J))$
by counting each valuation class, and $log_2 J\le s$. Including
the $J$ first anchors gives $O(J^2[1+(J/D)(s+1)])$. Combining the
two base-pattern counts proves the fourth-moment bound. If $m\le r$
there is at most one lift per base time before any wrap, with at most
$m$ choices of the anchor of each base cluster: this gives $O(m^2)$
directly, including intervals crossing a cyclic boundary.

## 2. Time ordering and weak limits

For self-adjoint $X,Y$, the two-block Duhamel error is at most
$|t|^2\|[X,Y]\|_2/2\le |t|^2\|X\|_4\|Y\|_4$.
In an $r$-block split into three consecutive parts of length at most
$\lceil r/3\rceil$, the Weyl commutators inside each part have norm
$O(\lambda^{r/3}/N)$: conjugate the earlier time to zero, use the
symplectic pairing of its supported label with the later label, and
bound the sine by its unreduced argument. Replacing each part by its
single exponential then costs $O(t^2r^2\lambda^{r/3}/N)$; merging
the three parts costs $O(t^2r)$ via the fourth moment. The short
bound is uniformly $O(t^2r)$ in $s,r$, since $N\gg D\lambda^{r/2}$.
For a shorter initial interval $m\le r$ the same argument gives
$O(t^2 m)$ using $m^2\lambda^{m/3}/N\ll m$.

On the binary tree of the $D$ length-$r$ blocks the price at block
length $Jr$ is
$O(t^2[rD\sqrt{1+(J/D)(s+1)}+\sqrt r D\sqrt J])$, using the number
$O(D/J)$ of merges and the square root of the fourth moment for the
product of the two Schatten-4 norms. Summing over powers of two and
using $\sqrt{1+x}\le1+\sqrt{x}$ gives
$O(t^2[rD(s+1)+\sqrt r D^{3/2}])$.
Finally the Taylor error of \(\exp(itB)\) in Schatten-2 is at most
\(t^2\|B\|_4^2/2\), within this budget at $J=D$.

For the signed quarters, $S^q=I\bmod N$ on position labels, with
signed displacement $(k,0)\bmod2$ after dividing by $N$; thus the
ratio is ($-1$^k). At $2q$ on mixed labels the signed displacement
is $(0,\ell)\bmod2$, ratio $-1$. These identities use $u_r$ odd,
the exact even Pell factorization $S^m-I=2v_mP^m K$, and
$\nu_2(v_m)=\nu_2(m)$. They give the quarter sum stated above.
The short $O(t^2 m)$ merge applied to each slice, followed by three
merges using their $O(m^2)$ fourth moments (and the Schatten triangle
inequality for partial sums), proves the aligned-slice bound.

The exact published signed projection has \(\|B\|_2^2=O(rD)\), with
\(\|B\|_2^2=0.0506rD\) for $s\ge6$.
If \(t^2rD(1+s+\sqrt{D/r})\to0\), then $\delta=\|V-I\|_2\to0$.
Folding eigenangles by $T$, the fraction outside $a$ turns of the
return center is at most $\delta^2/[2(1-\cos(2\pi a))]$.
A uniform-origin unfolded window of length $H$ hits any remaining
regular arc with probability at most $2a+HT/N$, and the bad
eigenangles with probability at most $H$ times their fraction.
First take $r\to\infty$ using $T/N=r/u_r\to0$, then $a\to0$.
This proves local weak convergence to the empty process. For $s\ge6$,
$t\ne0$, and $|t|\sqrt{rD}(1+s+\sqrt{D/r})\to0$, squaring the
return estimate gives
\[
 \frac{1-\Re\operatorname{tr}_N V}{t^2rD}\longrightarrow0.0253
\]
since the left numerator is $\|V-I\|_2^2/2$.
For example $D=2^{\lfloor\log_2r\rfloor}$ and
$t=1/[r(\log r)^\gamma]$ give the empty limit for \(\gamma>1/2\)
and the coefficient limit for \(\gamma>1\). Both take \(\tau=t/N\)
to zero.


## Reproduction and scope

The [bare signed period](even_pell_return_void_certificate_20261129.md),
[literal symbol](fixed_map_path_model.md), and
[first-order projection](even_pell_signed_first_order_projection_20261129.md)
fix all conventions and provide the norm used in §2.
The [integer replay](../../computations/verification/even_pell_growing_return_replay.py)
checks selected gap splits, the explicit lag modulus and the quarter signs.
The [Lean module](../../formalization/Bgs/EvenPellNormCongruence.lean)
proves the strengthened norm congruence over the integers, not the lift
count, operator estimate or limiting probability. Both BGS-BGS-001 and
BGS-TRACE-005 retain their open status.
