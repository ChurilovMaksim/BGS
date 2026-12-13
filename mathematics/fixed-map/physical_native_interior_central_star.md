# An extensive negative signed family at a single scalar-return clock

**BGS-TRACE-705.**
Keep the unmodified map at the literal kick, \(N=7^n\), and the
R1/X3 actual sets and normalization of the [one-date geometry theorem](physical_native_interior_one_date_geometry.md).
For any permitted date set D write \(F_D^{\mathcal S}\) for its
unrestricted-in-D subtotal, with all other flight times zero and the
exterior traceless insertion fixed. Let
\(E_D^{\mathcal S}=\sum_{B\subset D}(-1)^{|D|-|B|}F_B^{\mathcal S}\).
Thus E requires positive **combined** degree at every date of D,
and zero degree elsewhere. Throughout this note set exactly
\[
 m=12N/7,\quad b=6N/7,\quad k=m+1=2b+1,\quad
 \mathcal D=\{0,\ldots,m\},\quad
 h=|\tau_N K|^2,\quad
 r_a=|\tau_N(M^{-a}K^{-1}M^a K)|^2 .
\]
Both \(M^m\) and \(M^b\) are scalar at zero character, not on all
compatible return fibres.

## S1. Statement

Uniformly at every date \(a\in\mathcal D\setminus\{b\}\),
\[
 \boxed{
 \begin{aligned}
 E_{\{a,b\}}^{\mathcal C}
                   &=-1-r_a+2h+O((1+\log N)^C/N),\\
 E_{\{a,b\}}^{\mathcal R}&=O((1+\log N)^C/N).
 \end{aligned}}                                                     \tag{S1}
\]
In particular each actual complementary term is at most \(-1+o(1)\).
Here and below the same estimates as for \(\mathcal C\) hold after
full folding. For some \(\epsilon>0\),
\[
 \sum_{0\le a<b} E_{\{a,b\}}^{\mathcal C}
         =-6N/7+O(N^{1-\epsilon}),\qquad
 \sum_{a\ne b} E_{\{a,b\}}^{\mathcal C}
         =-12N/7+O(N^{1-\epsilon}).                                 \tag{S2}
\]
With the actual canonical clock weight \(w_*(12/7)=16/49\)
the corresponding contributions are
\(-96N/343\) and \(-192N/343\) up to the stated errors.
The second sum is the full star of two-date supports at b; the pair
\(\{a,b\}\) is counted once, with no orientation doubling.

## S2. First compute the full folding

At this clock, for \(K_a=M^a K M^{-a}\), exact X3 cyclicity and
\(U^*=M^{-1}K^{-1}\) give, to \(O(1/N)\) in squared magnitudes,
\[
 F_\emptyset^{\rm all}=h+O(N^{-1}),\quad
 F_{\{a\}}^{\rm all}=r_a+O(N^{-1}),\quad
 F_{\{b\}}^{\rm all}=1+O(N^{-1}),\quad
 F_{\{a,b\}}^{\rm all}=h+O(N^{-1}).
\]
Indeed factoring the ordered flights gives \(K_a K_b M^k\) for
\(a<b\), with the first two factors reversed for \(a>b\).
After the insertion the leading trace is a scalar times
\(\tau_N(K_a K_b K^{-1})\) or
\(\tau_N(K_b K_a K^{-1})\), both equal to \(\tau_N K\) since
\(K_b=K\) and traces are cyclic. For a single date the same
calculation gives \(r_a\) by cyclicity. The dropped scalar centering
has modulus \(O(1/N)\) before squaring and the uncentered trace is
bounded by one. This proves the full-folded version of S1.
The actual single-kick trace gives \(h=O(N^{-\epsilon})\).
Also
\[
                    \sum_{a=0}^m r_a=O(N^{1-\epsilon}).             \tag{S3}
\]
For clarity, let Q be \(\operatorname{Ad}_M\) and take the spectral
measure of K on the common \(Q_N=O(N)\) clock of J2. The A4 coarse
clock estimate bounds every residue group, hence every individual
atom, by \(O(N^{-\epsilon})\). Equivalently use C4's proof for K,
without the scalar subtraction and with the conjugate orientation.
The total mass is one. Finite Parseval bounds the sum of squared
Fourier coefficients over one period by \(Q_N\) times the maximum
atom. Conjugation of the correlation does not affect its modulus,
so this proves S3. Note that S3 controls *squares*, not just the
signed sum of the correlations.

## S3. The lifted geometric correction for every second date

The empty and singleton unrestricted F terms differ from their true
complementary values by \(O((1+\log N)^C/N)\), with the same bound
on their translated values. For the empty set this is immediate
from C2 (one per lag suffices) and C3. For singletons use I1,
including its weaker short-end bound. The two endpoint dates
themselves are also covered by the same geometric proof or by
X7, which is \(O(1)\) per unrestricted strip, and the zero-lag
Cauchy bound for rotations. Only the two-date word remains.

For \(a<b\) take the lifted adjacent insertion
\(A^\# K_a K_b\) by X4's fibrewise cyclicity. For \(a>b\)
the insertion is \(K_{b-k}K_{a-k}A^\#\), directly by moving the
two kicks through \(M^k\). Here and below a lifted kick denotes
the genuine integer-cover exponential. In the first case set
\(p=a,\ B=b\); in the second set \(p=k-a,\ B=k-b=b+1\)
and use the reflected coordinate convention of I3.
In either case \(0\le p<B,\ B=k/2+O(1)\). The integer labels
can thus be written
\[
                     Z=n+T^p v+T^B w ,                              \tag{S4}
\]
where in the second case T in this formula and the following
strip calculation means the inverse of the original T, with
u,s interchanged. Indeed at positive lag j the matching equation
on the unreflected labels is \(T^{-j} Z=Z'+N d\).
Interchange the two sides, use the inverse matrix and the offset
\(-T^j d\) to obtain the stable-long strip in reflected coordinates,
as in I6. This change conjugates the finite overlap and preserves all
bounds. The order of the three integer factors in the second case
is reversed; all matrix-norm estimates below allow this order.

Truncate both v,w at sup radius \(.03N\) as in I2. The retained
amplitudes have absolute coefficients
\(|a_n\kappa_v\kappa_w|\) before combining labels, with the exact
phases of the ordered Weyl product. Thus \(\ell^1\) norm is
\(O(N^3)\); the tails on signed strips are exponentially small
by the \(N^2\) support bound of X6, applied separately to each
pair of unrestricted integer labels. The unrestricted imprimitive
shores and collision errors are still exponentially small by
I2, since only polynomial factors have changed.
The stable components of Z are \(O(N)\) and the unstable ones
\(O(N\lambda^B)\) in the stated orientation. Before reflection
the corresponding two bounds are simply interchanged when needed.
The I3 integer product test is
\(O(N^2\lambda^{j+B-k})=o(1)\) at all \(j\le H_k\).
Thus the long segment is integer zero and the exact signed match
is (I6). Its zero-lag counterpart has Gram norm at most
\(1+O(e^{-cN})\) on this field by the same product test, since
\(|u(Z-Z')s(Z-Z')|\lesssim N^2\lambda^B=o(\lambda^k)\).
Multiplication by the two integer unitary exponentials preserves
the coefficient \(\ell^2\) norm. Hence *all* rotations cost
\(O(k)\) before normalization by Cauchy. No stronger rotation
estimate is needed here.

We give the strip bounds before normalization, allowing zero offset
and all roots. Use \(J=C_0\log N\), with \(C_0\) sufficiently large,
and \(d=B-p\). Then \(B-j\gg J\) at every selected lag. A match
must satisfy
\[
  |\lambda^B u(T^{-j}w-w')+
    \lambda^p u(T^{-j}v-v')+
    u(T^{-j}n-n')|\le 4N .                                          \tag{S5}
\]
The stable restriction holds automatically since
\(r(n)<.86N,\ r(v),r(w)<.06N\) and \(p,B\ge0\), on both shores.
The match also requires the modular equality \(T^{-j}Z=Z'\bmod N\).
We use the integer quadratic norm to enforce the following cases.

1. If \(d\le3J\), combine the two kicks into coefficients at
   \(z=v+T^d w\), in the corresponding multiplication order.
   Their \(\ell^2\) norm is at most \(1+O(e^{-cN})\), since the
   full factors are unitary and the truncated tails are small
   in \(\ell^1\). Their stable coordinate is \(O(N)\).
   Now \(|u(T^{-j}z-z')|\lesssim N\lambda^{-p}\) and
   \(|s(T^{-j}z-z')|\lesssim N\lambda^j\).
   As \(p-j\gg J\) this forces \(z'=T^{-j}z\).
   The remaining n,n' are paired by a modular permutation.
   Cauchy on the partial permutation gives a bounded subtotal.

2. Suppose \(d>3J,\ p\le3J\). Here \(d-j\gg J\), so S5 and
   the stable bound \(O(N\lambda^j)\) force \(w'=T^{-j}w\).
   Sum the two w coefficients by Cauchy, at cost at most one.
   For each fixed linked pair, the remaining strip predicate is
   that in the last case of I3 with \(Z_0=n+T^p v\) and
   \(Z'_0=n'+T^p v'\). These labels have polynomial height.
   The I3 separated real-phase expansion costs
   \(O((1+\log N)^C)\); its exact finite folding estimate applies
   also with the two fixed unitary Weyls from w,w' left in their
   prescribed positions. Thus this bounds every such lag.

3. Suppose \(d,p>3J\). If \(j<d-J\), then as in case 2
   \(w'=T^{-j}w\) by the product bound \(O(N^2\lambda^{j-d})\).
   What remains in S5 is the single-packet predicate on v,v'
   with exponent p. By the first three cases in I3 this gives
   a bounded or polylogarithmic cost at every such j. In detail,
   for \(p-j>J\) we have \(v'=T^{-j}v\) and Cauchy; for
   \(j-p>J\) we have \(v'=0\) with all matches in the strip;
   within J of p one uses the polynomial-height threshold of I3
   or simply costs \(O(N)\) at these \(O(J)\) dates by
   \(v'=0,\ \|\kappa\|_1\lesssim N\) and Cauchy on the modular
   n permutation. The fixed linked w Weyls do not change these
   bounds.

   If \(j\ge d-J\), then \(j>2J\); isolate \(w'\) in S5 to
   get \(|u(w')|\lesssim N(\lambda^{-j}+\lambda^{-d})\), so
   \(w'=0\). For \(|j-d|\le J\), isolate
   \(v'-T^{d-j}w\): its unstable magnitude is
   \(O(N(\lambda^{-j}+\lambda^{-p}))\) and its stable magnitude
   is \(O(N\lambda^J)\). Thus \(v'=T^{d-j}w\).
   The linked w,v' pair costs at most one by Cauchy. Allow the
   remaining free v to cost \(O(N)\) in \(\ell^1\); n and n'
   for each such choice obey a translated modular permutation
   so cost at most one. These \(O(J)\) lags cost \(O(NJ)\)
   in total.

   Finally if \(j>d+J\), S5 with \(w'=0\) implies
   \(|u(v')|\lesssim N(\lambda^{d-j}+\lambda^{-j}+\lambda^{-p})\);
   hence \(v'=0\). Now
   \(|u(w)|\lesssim N(\lambda^{-d}+\lambda^{j-B})\), forcing
   \(w=0\). The single remaining v is handled as above:
   \(v=0\) when \(p-j>J\), the whole finite overlap when
   \(j-p>J\), and at most \(O(N)\) on the \(O(J)\) remaining lags.

In all cases the sum of strip costs and transposes is
\(O(N(1+\log N)^C)\). Removing the zero offsets and all rotations,
then using the exponentially small errors already proved, gives
the required \(O((1+\log N)^C/N)\) geometric bound after normalization.
This proves S1; summation using S3 proves S2.

## S4. What must compensate

The sum over all supports is the original physically kicked value,
by exact inclusion-exclusion. At this one clock that value is
bounded after full folding by unitarity, and on the true complement
by R1, the rotation bound and imprimitive removal. The empty and
all singleton supports together cost \(O(N^{1-\epsilon})\) even
after summing their moduli, by S2's full-folded calculation,
the singleton geometric bounds, S3 and the smallness of h.
Consequently the remaining two-date supports outside this star
together with all supports of size at least three must contribute
\(+12N/7+O(N^{1-\epsilon})\) on the true complement. This does
not separate those two unknown parts.

After **full folding only**, one may localize compensation further:
\(\sum_{D\ni b}E_D^{\rm all}=
  F_{\mathcal D}^{\rm all}-F_{\mathcal D\setminus\{b\}}^{\rm all}\)
is bounded, since both traces are of finite unitary words against
the same insertion. Thus
\(\sum_{D\ni b,\ |D|\ge3} E_D^{\rm all}
  =12N/7+O(N^{1-\epsilon})\).
That particular refinement on the true complement would need
control of the leave-one-kick-out geometric restriction, not just
its full trace. No conclusion here computes the unmasked physical
plateau.
