# A single active interior date: geometric suppression and resonant mass

The coupling is fixed at the actual \(\tau=10^{-80}\), the matrix and
symbol are the literal ones, and the band is \(5N/4\le m\le7N/4\),
\(k=m+1\), with N supported on a fixed finite set of odd primes.
All traces at zero character are normalized by N. Use X1–X8's
definitions via real independent times in the flights, with the
same lifted physical insertion
\(A^\#=\sum_{n\in\mathcal D_N}a_n E_n\),
\(\pi_0 A^\#=U^*-\overline{z_1}I\), \(z_j=\tau_N(U^j)\).
The geometric sets \(\mathcal R,\mathcal C\) of R1 are unchanged,
with \(H_k=\lfloor\gamma k\rfloor,\ 0<\gamma\le 1/2-10^{-50}\)
fixed. In particular these are restrictions on the common **bare**
pair labels, not on a newly chosen set of displaced critical points.
No coupling crossover is taken.

## I1. Two statements

Let \(F_t^{\mathcal S}(m)\) denote X3's unrestricted-in-that-date
subtotal with \(B=\{t\}\), where now \(1\le t\le m-1\) may vary
arbitrarily with m and N. The corresponding exact positive-order
subtotal is \(E_t^{\mathcal S}=F_t^{\mathcal S}-F_\emptyset^{\mathcal S}\).
The normalizing factor on ordered pairs is \(N^{-2}\).
There exist \(C,\epsilon>0\) such that, if
\(l=\min(t,k-t)\ge C\log N\), then
\[
  |F_t^{\mathcal R}(m)|
    +|F_t^{\mathcal C}(m)-F_t^{\rm all}(m)|
                 \ll N^{-1-\epsilon}.                              \tag{I1}
\]
For the other t the right side may be replaced by
\(C'(1+\log N)^{C'}/N\). Both are uniform in the indicated ranges.

Set \(h_b=|\tau_N(M^b)|^2\). For a sufficiently small fixed
\(\alpha>0\), put
\[
 q=\prod_{p\in\mathcal P}p^{\min(v_p(N),\lfloor\alpha\log_p N\rfloor)},
 \qquad L_N=\operatorname{ord}(T\bmod N/q),\qquad
 \mathcal I_m=\{1\le t\le m-1:L_N\mid t,\ L_N\mid(m-t)\}.
\]
Thus \(q\gtrsim N^\alpha\) if \(\alpha<1/|\mathcal P|\), and
\(q\le N^{\alpha|\mathcal P|}\).
On this growing *resonant* family, with some \(\epsilon'>0\),
\[
 \boxed{
 \sum_m \left(
   \sum_{t\in\mathcal I_m}
       \big(|E_t^{\mathcal C}(m)-h_t h_{m-t}|
                   +|E_t^{\mathcal R}(m)|\big)
        +\sum_{\substack{1\le t\le m-1\\t\notin\mathcal I_m}}
                                  h_t h_{m-t}\right)
                 \ll N^{-\epsilon'}.}                               \tag{I2}
\]
The second inner sum bounds only a **bare comparison**, not the
actual contribution of the other dates. There are \(\asymp q^2\)
selected (m,t) pairs, since \(L_N\asymp N/q\). For \(N=7^n\),
the canonically weighted sum of the actual selected
\(E_t^{\mathcal C}\) has strictly positive limit
\[
 \left(\frac{48}{49}\right)^2
 \left\{\frac{343}{48}B(1/49)-\frac{14}{3}B(1/343)\right\},
 \qquad
 B(z)=\frac{56/9}{1-7z}-\frac{32/7}{1-z/7}
       +\frac{-440+280z/49}{441(1-(z/49)^2)} .                      \tag{I3}
\]
The selected translated sum tends to zero. This does **not**
compute the full one-active-date total, let alone all active dates.

There is also a distinct simple effect at modular scalar returns.
Along \(7^n\), any one of the four rules
\(t=3N/7,\ 6N/7,\ m-3N/7,\ m-6N/7\) selects an interior date
over the whole band. For each such rule,
\[
 \sum_m (|E_t^{\mathcal C}(m)-h_m|+|E_t^{\mathcal R}(m)|)
        \ll N^{-\epsilon'} .                                        \tag{I4}
\]
Hence the complementary limit with the canonical weight is
\(+187432/114095\), **not** the endpoint limit
\(187432/114095-8\gamma\). Identical leading profiles after full
folding need not have identical complementary profiles.

## I2. The integer label remains long at a scalar return

Write \(K_b=M^b K M^{-b}\) on the plane and
\(K=\sum_v\kappa_v E_v\) there. For \(t\le k/2\) take \(b=t\)
and \(C_t=A^\# K_b\); otherwise take \(b=t-k\) and
\(C_t=K_b A^\#\). Then \(l=|b|\le k/2\) and at every compatible
return fibre
\[
 \operatorname{Tr}_\theta(M^t K M^{k-t} A^\#)
                  =\operatorname{Tr}_\theta(M^k C_t).
\]
In the first case move the fibre-preserving \(K_b\) cyclically;
the second case is exact without that move. This is the same B4/X4
plane convention at all characters. In particular the sector array is
\(\sum_Z c_Z\beta_{k,X}^{Z,0}\) with
\[
 C_t=\sum_Z c_Z E_Z,\quad Z=n+T^b v,\quad
 c_Z=\sum_{n+T^b v=Z} a_n\kappa_v\,\xi(n,v),\qquad |\xi(n,v)|=1,   \tag{I5}
\]
where \(\xi\) is the corresponding ordinary Weyl product phase.
At zero character \(K_b\) can be K at an interior scalar return,
but the integer labels \(T^b v\) do **not** collapse there.

The kick coefficients have \(\ell^2\) norm one by integer unitarity,
\(\ell^1\) norm \(O(N)\), and a tail \(O(e^{-cN})\) in \(\ell^1\)
outside \(\|v\|_\infty\le .03N\): truncate at degree
\(\lfloor .03N/9\rfloor\) by the literal X3 estimate.
Also \(|\kappa_0|\ll N^{-\epsilon_0}\) for some \(\epsilon_0>0\)
by the full-folded single kick bound (or TRACE-106 and the same
tail, since the retained array contains no other multiple of N).
Thus \(\|c\|_2\le1,\ \|c\|_1\lesssim N^2\) and
\(|\alpha_X|\lesssim N^2 |G_k|^{-1/2}\).
Use X6 on arbitrary integer Z,Z' to discard the kick tails in each
signed strip or zero-offset row at exponential cost: for each
Z,Z' at most \(N^2\) different deck classes contribute before
individual pair deletions, independent of \(T^b\). R5 collision and
bad-pair counts apply later to the **full** array by its pointwise
bound, and unrestricted imprimitive shores cost exponentially little
by X4's signed bare repetition estimate with the polynomial
\(\ell^1\) norm. These arguments are uniform in t.

## I3. Exact reduction of one strip

Allow all roots and include zero offset at first. At lag j the bare
condition (X6) reads
\((T^k-I)v_0=Nw+Z'-T^{k-j}Z\).
Immediately after the insertion at date j the label is
\[
 X=T^j v_0+Z=(T^k-I)^{-1}(T^jNw+T^j Z'-Z).
\]
For \(b\ge0\), the retained labels satisfy
\(|u(Z)|\le C N\lambda^l,\ |s(Z)|\le C N\); for \(b<0\)
interchange those bounds. The stable-long strip has
\(|u(w)|\le4,\ |s(w)|\le4\lambda^j\).
Consequently
\[
   |u(X)s(X)|\lesssim N^2\lambda^{j+l-k}.
\]
For \(1\le j\le H_k\) this is \(o(1)\). The integer quadratic norm
forces \(X=0\). As in R5 the exact unnormalized answer per pair of
labels is therefore
\[
 \epsilon(Z',w)\,{\bf1}_{\,T^{-j}Z=Z'+Nw},\qquad
        \epsilon(Z',w)=(-1)^{Z'_1 w_2+Z'_2 w_1+N w_1 w_2}.         \tag{I6}
\]
This sign is the exact finite folding sign:
summing (I6) without the strip restriction gives
\(\langle W_{Z'},\operatorname{Ad}_M^{-j} W_Z\rangle_{\tau_N}\)
for each pair of labels. We will apply that folding **after**
a separated expansion of the strip predicate, not by treating
the large integer shifts as centered.

For \(b<0\), interchange the two sides of the matching equation
and use \(T^{-1}\) as expanding map: \(Z=T^j Z'+N(-T^j w)\).
The new strip is stable-long for \(T^{-1}\), with expanding
coordinate s and contracting coordinate u. The alias phase is
the conjugate finite overlap, so all bounds below are unchanged.
In this orientation the packet sits on the other side of \(A^\#\),
which is harmless for the norm estimates. We may thus give the details
for \(b=l\ge0\).

Fix a sufficiently large absolute constant C and write \(J=C\log N\).
Use \(r(n)<.86N,\ r(v)<.06N\) on the retained arrays. The following
bounds hold before dividing by \(N^2\).

* If \(l-j>J\), the unstable strip condition gives
  \(|u(T^{-j}v-v')|\lesssim N\lambda^{-l}\), while
  \(|s(T^{-j}v-v')|\lesssim N\lambda^j\). Thus
  \(v'=T^{-j}v\). The match now requires
  \(T^{-j}n\equiv n'\bmod N\), determining the centered partner
  uniquely in either direction. Cauchy on the partial permutation
  of pairs \((n,v)\) gives a bound one in modulus. If \(j>J\)
  then the two retained radii also force \(v=v'=0\) by the
  integer quadratic norm. In this case the bound is \(|\kappa_0|^2\).

* If \(l,j>J\), the same unstable strip condition gives
  \(|u(v')|\lesssim N(\lambda^{-l}+\lambda^{-j})\). Therefore
  \(v'=0\) by the norm and \(|s(v')|\le .06N\).
  When \(j-l>J\), every matching pair with \(v'=0\) fits the
  strip. Indeed
  \[
    \begin{split}
    |Nu(w)|&\le\lambda^{-j}|u(n)|+
                     \lambda^{l-j}|u(v)|+|u(n')|,\\
    |N\lambda^{-j}s(w)|&\le |s(n)|+\lambda^{-l}|s(v)|
                                  +\lambda^{-j}|s(n')|,
    \end{split}
  \]
  both below \(4N\). Hence the sum folds exactly to a finite
  overlap between a packet \(A K_l\) and \(\kappa_0 A\), up to
  the exponentially small truncation; its modulus is
  \(\le|\kappa_0|+O(e^{-cN})\) by normalized Hilbert--Schmidt
  Cauchy and unitarity.

* When \(l>2J\) and \(|j-l|\le J\), again \(v'=0\).
  The stable condition holds automatically as above. The unstable
  condition is exactly
  \[
        |u(T^{l-j}v-n')+\lambda^{-j}u(n)|\le4N .
  \]
  This has a separated expansion of coefficient absolute sum
  \(O((1+\log N)^C)\) by the elementary step argument below.
  Each separated term costs at most a constant by finite folding,
  so this logarithmic bound suffices at the \(O(J)\) such dates.

* If \(l\le2J\), the two predicates are
  \[
         |\lambda^{-j}u(Z)-u(Z')|\le4N,\qquad
         |s(Z)-\lambda^{-j}s(Z')|\le4N .
  \]
  Here Z,Z' have polynomial size. The same separated expansion and
  folding give the polylogarithmic bound for **all** j.

For the step argument, it suffices to treat a predicate of the form
\(x+\lambda^{-j}y\le0\), where x and y are sums of real linear
functions of the individual labels \(n,v,n',v'\), plus constants.
In the applications their values are in
\(\mathbb Z+\mathbb Z/\sqrt2\) of height at most \(N^{C_1}\);
this includes the constant \(\pm4N\) and the near-diagonal
\(T^{l-j}v\). If \(j\le C_2\log N\) the combined expression also
has polynomial height, since \(\lambda^{-j}\) is an algebraic
unit of this order. Any nonzero value is separated from zero by
\(N^{-C_3}\) by the quadratic norm. If \(j>C_2\log N\), for large
enough \(C_2\) depending on \(C_1\), the predicate is equivalent
to \(x<0\) or \((x=0,\ y\le0)\) by the same norm applied to x.
Thus only finitely many bounded Boolean operations on scalar
linear tests of polynomial height are required. On an interval
of polynomial length containing all values with room to spare,
move the threshold into the adjacent polynomial gap, smooth there
and at a distant periodic reset at inverse-polynomial scale, and
expand on the resulting period. Total variation and two integrations
by parts give coefficient bounds \(O((1+|a|)^{-1})\) and
\(O(N^{C_4}(1+|a|)^{-2})\) at index a. Their minimum has logarithmic
sum. A bounded number of Boolean products costs a fixed power of
the logarithm. This expansion agrees **exactly** at the sampled
values, including equality, and each summand is a product of
independent real linear phases on the four labels.

In such a summand, modulating \(a_n\) preserves the normalized
Hilbert--Schmidt norm after folding since the n are centered.
Modulating \(\kappa_v\) by any \(e(\zeta\cdot v)\) gives the unitary
of the real translated kick before conjugation by \(M^l\), up to
its uniform exponentially small tail: the modulation is a star
automorphism on integer twisted coefficients. A restriction \(v'=0\)
just gives \(\kappa_0 I\) in place of that packet. The phases
\(\xi(n,v)\) in I5 are the exact product phases throughout.
Thus the finite overlap with the alias sign in I6 is bounded by
Cauchy, with no price for the possibly exponential sizes of \(T^l\).

## I4. Rotations and the resulting geometric cost

At \(j=0,w=0\), the relation
\((T^k-I)(v_0+Z)=Z'-Z\) forces \(v_0+Z=0\) and \(Z'=Z\):
the right side has coordinate product \(O(N^2\lambda^l)=o(\lambda^k)\).
Thus the zero-lag subtotal is \(\le1+O(e^{-cN})\) by integer
coefficient isometry and the tail bound. Each zero-offset lag
has this bound by Cauchy over bare roots.

If \(l>2J\), reflect rotation dates longer than k/2 by conjugation.
Apart from \(O(J)\) dates near 0 or k/2 or within J of l,
we can use I6 with \(w=0\): the product test is still valid when
\(j\le k/2-J\). For \(l-j>J\) the equality requires
\(T^{-j}n=n'\), impossible at \(j>J\) since the centered coefficients
exclude zero. For \(j-l>J\) we have \(v'=0\) and
\(|u(n')|\lesssim N\lambda^{l-j}\), again impossible.
The reflected-coordinate proof applies as above when \(b<0\).
Consequently all rotations together, or any interval of their
lags, cost \(O(\log N)\) before normalization. If \(l\le2J\)
the simple \(O(k)\) total suffices.

Combining the strip bounds, their transposes and this rotation
estimate gives unnormalized cost
\(O(N|\kappa_0|+(1+\log N)^C)\) if \(l>2J\), and
\(O(N(1+\log N)^C)\) otherwise. X3's exclusion estimates from I2
give only exponentially small additional errors passing to
once-counted primitive distinct orbits. This proves (I1), after
increasing its threshold C and decreasing its exponent.

## I5. A positive family in the true signed complement

By cyclicity at zero character,
\[
 F_t^{\rm all}(m)=
  |\tau_N(M^{m-t}K^{-1}M^t K)
       -\overline{z_1}\tau_N(M^t K M^{k-t})|^2 .                    \tag{I7}
\]
Here \(|z_1|=O(1/N)\). If either bare power in the first trace
is scalar, the first trace is exactly \(\tau_N(M^m)\).
On the whole band the centered-square correction in this case
has \(\ell^1\) cost \(O(N^{-1/2})\) by the bounded bare energy.
Applying I1 and the degree-zero power bound to
\(E_t^{\mathcal S}=F_t^{\mathcal S}-F_\emptyset^{\mathcal S}\)
proves I4, since both gaps in the four rules are comparable to N.

For the growing family, \(T^t=I\bmod N/q\) and
\(T^{m-t}=I\bmod N/q\). Thus both bare powers commute with every
raw \(D_{qv}\) and have Weyl coefficients supported on
\((N/q)(\mathbb Z/q)^2\), with \(\ell^1\) norm at most q by unitarity.
No condition \(q^2\mid N\) is needed here. Apply the literal
two-sided coarse probe bound (midpoint P3) to their expansions:
when the first probe is nonzero it costs \(O((N/q)^{-c})\);
when only the second is nonzero it vanishes by cyclicity.
The scalar pair gives the product of bare traces. Hence
\[
 |\tau_N(M^{m-t}K^{-1}M^t K)-\tau_N(M^{m-t})\tau_N(M^t)|
                  \lesssim q^2(N/q)^{-c}.
\]
The total cost over the \(\asymp q^2\) pairs is bounded by
\(O(q^4(N/q)^{-c}+q^2/N)\) including centering, since the factors
are bounded by one. The total I1 cost is \(O(q^2 N^{-1-\epsilon})\),
as \(L_N\asymp N/q\) by J2. The repeated degree-zero baseline
costs \(O(q N^{-\epsilon_1})\) by the true-complement power estimate,
since at any clock there are \(O(q)\) choices of t.
All these errors are power-small for sufficiently small \(\alpha>0\).

For every positive \(b\le2N\) let \(d_b\) be the largest divisor d
of N such that \(T^b=I\bmod d\). Then
\(h_b\lesssim (d_b/N)^2\) and \(d_b\le C\gcd(b,N)\).
For the first bound, if \(p^e\Vert N\) and
\(l_p=\operatorname{ord}(T\bmod p)\mid b\), binomial lifting gives
\(v_p(d_b)\ge\min(e,1+v_p(b/l_p))\) and J2 gives the local kernel
size \(\le p^{2\min(e,c_p+v_p(b))}\). Otherwise if
\(T^b-I\) is singular mod p, \(T^b\) is unipotent there and
\(l_p\mid pb\). Thus \(p\nmid b\) since
\(p^2\nmid |{\rm SL}_2(\mathbb F_p)|\), and J2 bounds the kernel
by a constant. These estimates and the bare fixed-label count
prove the first bound. The second follows from J2 directly.
If \(L_N\nmid b\), then \(N/q\nmid d_b\), so \(N/d_b>N^\alpha\).
Since \(d_b\mid Cb\) for a fixed integer C, there are \(O(N/d)\)
possible b with \(d_b=d\). Hence
\[
 \sum_{\substack{1\le b\le2N\\L_N\nmid b}}h_b
        \lesssim\sum_{\substack{d\mid N\\d<N^{1-\alpha}}}d/N
        \le\mathrm d(N)N^{-\alpha}.
\]
Multiply by the bounded unrestricted bare energy of the other gap
and use both orientations. This proves I2.

## I6. Exact seven-power limit

Write \(a=1/49\). The positive bare clock measure on \(b/N>0\)
with weights \(h_b\) converges locally, including near zero, to
\[
  \mu=(1-a)\sum_{r\ge0}a^r\sum_{s\ge1}\delta_{3s/7^{r+1}}.
\]
Indeed, up to \(r=n-1\), the weighted lattice indicators telescope
at a clock divisible by three, giving exactly the bare fixed-label
weight minus \(7^{-2n}\); add \(7^{-2n}\) at every positive integer
clock in units of \(1/N\), which also gives the correct weight when
three does not divide the clock. The omitted infinite tail has
mass \(O(1/N)\) on bounded intervals by the spacing bound. Thus
the positive-gap convolution in I2 tends under \(w_*\) to the
integral of that weight against \(\mu*\mu\).

Put \(S_r=\sum_{v\ge1}w_*(3v/7^{r+1})\). At two lattice levels
\(r\ge s\), set \(d=7^{r-s}\). The inner convolution sum equals
\[
  \sum_{v\ge1}\left\lfloor (v-1)/d\right\rfloor w_*(3v/7^{r+1})
       =\tfrac12\big((7^{s+1}-1)S_r-S_s\big).
\]
Indeed reflect v to \(7^{r+1}-v\); the two floors sum to
\(7^{s+1}-1-\mathbf1_{d\mid v}\), and the two weights agree.
The bare seven-power formula for S gives
\(\sum_{r\ge0}S_r z^r=B(z)\) as displayed in I3. Summing the
preceding identity with coefficients
\((1-a)^2(2-\mathbf1_{r=s})a^{r+s}\), the terms in \(B(a^2)\)
cancel and the result is
\[
 (1-a)^2\left[
  \left(\frac7{1-7a}-\frac1{1-a}\right) B(a)
       -\left(\frac{49a}{1-7a}+\frac72\right)B(7a^2)\right].
\]
This is I3. Positivity is also immediate: even the actual saturated
lattice points with positive gaps summing to \(9/7\) or \(12/7\)
contribute \(5\cdot16/49\). The large positive selected value is not
a bound for a signed total over all dates.
