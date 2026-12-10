# A fixed-width moving window recovers the local spectral radius and the adelic height

Claim: **BGS-TRACE-385**.

Let \(N\ge2\) be fixed, \(G=\lfloor N^2/4\rfloor\), and \(z_1,\ldots,z_N\)
nonzero elements of a field with an absolute value. Repetitions are allowed.
For integers \(M\ge1\) put
\[
 F_m=\left(\sum_i z_i^m\right)\left(\sum_i z_i^{-m}\right),
 \quad D_v=\max_{i,j}|z_i/z_j|_v,\qquad
 H_{v,M}=\max\{1,\max_{M\le m<M+G}|F_m|_v^{1/m}\}.
\]
The root is a nonnegative real root *after* taking the absolute value; in
particular zero measurements cause no difficulty. All quantities are
unchanged by scaling all nodes by the same nonzero number.

**Local theorem.** For the usual complex modulus define
\[
 c=c_{G,M}=\left[2^{G+1}GM{\,2GM+G\choose G-1}\right]^{-1}.
\]
Then
\[
 (2N^2/c)^{-(N-1)/M}D_v\ \le H_{v,M}\le N^{2/M}D_v.                 \tag{1}
\]
For a characteristic-zero nonarchimedean absolute value put
\(c_v=\min_{1\le j\le G}|j|_v>0\). Then
\[
 c_v^{(N-1)/M}D_v\le H_{v,M}\le D_v.                               \tag{2}
\]
In fact \(H_{v,M}=D_v\) whenever the residue characteristic is zero
or at least \(N\); this last equality also holds for valued fields of
such positive characteristic. With the usual number-field normalization
\(|p|_v=p^{-1}\) at \(v\mid p\), one has
\(c_v=p^{-\lfloor\log_pG\rfloor}\).
In particular \(\log H_{v,M}\to\log D_v\) with an error bound independent
of the nodes. The uniform complex error is \(O_N(\log(2M)/M)\), and its
order cannot be improved for any fixed \(N\ge3\). All statements are
for individual windows, not a Cesàro average.

## A split by moduli and the normalized sum

Order the moduli decreasingly, and suppose first \(D_v>1\).
Some adjacent ratio between ordered moduli is at least
\(D_v^{1/(N-1)}\); split the nodes at such a gap into a top and a
bottom group. Let \(z_{\max},z_{\min}\) be nodes of largest and smallest
modulus. In \((z_{\min}/z_{\max})^mF_m\) keep only terms indexed by
(top, bottom). Their \(r=|\mathrm{top}||\mathrm{bottom}|\le G\) bases are
\[
 w=(z_i/z_{\max})(z_{\min}/z_j).
\]
All have modulus at most one; the pair \((\max,\min)\) supplies \(w=1\).
Write \(s_m=\sum_{l=1}^r w_l^m\), with multiplicity. For all omitted
pairs, either the first index lies in the bottom group or the second
in the top group. Each omitted base has modulus at most
\(D_v^{-1/(N-1)}\). Thus the error in replacing the normalized
measurement by \(s_m\) is at most \(N^2D_v^{-m/(N-1)}\) at a complex
place, and at most \(D_v^{-m/(N-1)}\) at a nonarchimedean place.

## Complex lower bound, including the initial Fejér estimate

Fix any \(1\le r\le G\) closed-disk bases including 1. Put \(K=2GM\).
The harmonic polynomial
\[
 {\cal K}_K(w)=1+2\sum_{m=1}^K (1-m/(K+1))\operatorname{Re}(w^m)
\]
is nonnegative on the closed unit disk: on the unit circle it equals
\((K+1)^{-1}|1+w+\cdots+w^K|^2\), and the minimum principle handles
the interior. Moreover \({\cal K}_K(1)=K+1\). Summing over the \(r\)
bases, then removing the \(M-1\) initial terms using \(|s_m|\le r\),
gives
\[
 \sum_{m=M}^K(1-m/(K+1))\operatorname{Re}s_m
 \ \ge (K+1-r)/2-r(M-1)\ \ge (G+1)/2.
\]
The total mass of the positive coefficients for \(1\le m\le K\) is
\(K/2\). Some \(m\in[M,K]\) therefore has \(|s_m|\ge 1/(2M)\).
This step alone does not put \(m\) in the desired short window.

For that compression set
\(\epsilon=\max_{M\le m<M+r}|s_m|\) and
\(B(X)=\prod_l(1-w_lX)\). The series
\(\sum_{j\ge0}s_{M+j}X^j=A(X)/B(X)\) has \(\deg A<r\), even with
repeated bases. Each coefficient of \(A\) is bounded by
\(2^r\epsilon\) using only the initial \(r\) values and the binomial
bounds for \(B\). The coefficient of \(X^k\) in \(1/B\) has modulus
at most \({k+r-1\choose r-1}\) by multiplication of geometric series.
Consequently, for \(M\le M+k\le K\),
\[
 |s_{M+k}|\le 2^r r\epsilon {k+r-1\choose r-1}
 \le 2^G G\epsilon {2GM+G\choose G-1}.
\]
Together these estimates give \(\epsilon\ge c_{G,M}\).

If \(D_v>(2N^2/c)^{(N-1)/M}\), the omitted error is less than
\(c/2\) at every tested time; hence at some \(m\) the normalized
measurement has modulus at least \(c/2\). Taking its \(m\)th root gives
\(H_{v,M}\ge D_v(c/2)^{1/M}\), which implies (1). For smaller \(D_v\)
(including \(D_v=1\)) its lower bound follows from \(H_{v,M}\ge1\).
The upper bound follows directly from \(|F_m|\le N^2D_v^m\).

## Finite places, good and bad

For \(r\le G\) normalized bases with \(|w_l|_v\le1\) and some \(w_l=1\),
the elementary symmetric coefficients have norm at most one. The order-\(r\)
recurrence with monic characteristic polynomial \(\prod(X-w_l)\)
shows that if the first \(r\) sums starting at \(M\) have norms at
most \(\epsilon\), then **all** \(s_m\), \(m\ge M\), do.
Apply Newton's identities to \(w_1^M,\ldots,w_r^M\); their first
\(r\) power sums are \(s_M,s_{2M},\ldots,s_{rM}\). If \(e_k\) is the
\(k\)th elementary symmetric function of these powered bases, then
\(|k|_v|e_k|_v\le\epsilon\). Were \(\epsilon<c_v\), every
\(|e_k|_v<1\) for \(1\le k\le r\). This contradicts
\(\prod_l(1-w_l^M)=\sum_{k=0}^r(-1)^k e_k=0\), with \(e_0=1\).
Hence \(\epsilon\ge c_v\). If \(D_v>c_v^{-(N-1)/M}\) the omitted
error is strictly smaller than \(c_v\): the ultrametric inequality
retains a normalized measurement of norm at least \(c_v\). Otherwise
use \(H_{v,M}\ge1\). This proves (2); its upper bound is immediate.

For the exact good-place result assume \(D_v>1\) and reduce
\(a_i=z_i/z_{\max}\), \(b_j=z_{\min}/z_j\) in the residue field.
Their nonzero supports \(I,J\) are disjoint since \(|a_i b_i|_v<1\).
The surviving normalized sum is a power sum of at most
\(|I||J|\le G\) nonzero bases. If it vanished throughout the block,
grouping equal bases and inverting the consecutive-power Vandermonde
matrix would force every grouped multiplicity to vanish in the residue
field. Their sum \(|I||J|\) is nonzero there: both factors are
between 1 and \(N-1\). Thus some normalized sum is a unit. For \(D_v=1\)
the exact result already follows from the upper bound. In small residue
characteristic this equality need not hold; for example on \(\mathbb Q_2\)
the three nodes \(1/2,1/2,1\) give \(D_2=2\) but \(H_{2,1}=\sqrt2\).
Positive characteristic \(p<N\) is **not** covered by (2): a \(p\)-fold
copy of an indeterminate \(T\) plus \(N-p\) copies of 1 can have constant
\(F_m=(N-p)^2\) for all \(m\).

## Number fields and an absolute height limit

For any number field containing the nodes use weights
\(n_v=[K_v:\mathbb Q_v]/[K:\mathbb Q]\), standard \(p\)-adic absolute
values and the ordinary modulus at complex places (their weight includes
the factor 2). Define
\[
 h_{\rm ratio}=\sum_v n_v\log D_v,\qquad H_M^{\rm log}=\sum_v n_v\log H_{v,M}.
\]
The first is the absolute projective height of the homogeneous array
\([z_i/z_j]_{i,j}\), which contains 1. Both sums are finite and
independent of the choice of number field. Summing (1), (2), and
the exact good-place statements gives
\[
 -\frac{N-1}{M}\!\left(\log(2N^2/c)
       +\sum_{p<N}\lfloor\log_p G\rfloor\log p\right)
 \le H_M^{\rm log}-h_{\rm ratio}
 \le \frac{2\log N}{M}.                                               \tag{3}
\]
In particular a fixed-width window of the algebraic form factors gives
the height with absolute error \(O_N(\log(2M)/M)\), uniform in the
degree, heights, collisions, and the particular algebraic configuration.
The [fixed-field sharpness](adelic_sharpness_addendum.md) proves the logarithmic factor is necessary even over a fixed imaginary quadratic field. The [signature refinement](signature_refinement.md) distinguishes totally real fields and fields with complex places.

## Sharp uniform complex error and the \(N=2\) endpoint

For fixed \(N\ge3\), write \(b=N-1\). At block start \(M\), choose the
simple algebraic configuration consisting of \(2\) and
\(e^{2\pi i j/(bM)}\) for \(0\le j<b\); thus \(D_\infty=2\).
Let \(S_m\) be the sum of the \(m\)th powers of the unit nodes.
Then \(S_M=0\), \(F_M=1\), and for \(1\le k<G\),
\[
 |S_{M+k}|=
 \frac{|\sin(\pi k/M)|}{|\sin(\pi(1+k/M)/b)|}
 \asymp_N M^{-1} \qquad(M\to\infty).
\]
Indeed there are only finitely many fixed \(k\)'s; the denominator tends
to \(\sin(\pi/b)>0\). Since
\(2^{-m}F_m=(1+2^{-m}S_m)(2^{-m}+\overline{S_m})\),
the same comparison holds for \(2^{-m}|F_m|\) at all these \(k\).
After taking roots and the maximum,
\[
 \log 2-\log H_{\infty,M}=(\log M+O_N(1))/M .
\]
This is a sequence of configurations varying with \(M\), not a claim
about a fixed spectrum or a number-field average.

For \(N=2\), \(G=1\) and a better uniform \(O(1/M)\) bound holds.
Choose the ratio \(r=z_i/z_j\) with \(|r|=D\). Put \(x=D^M\ge1\).
Then \(F_M=r^{-M}(1+r^M)^2\), so
\((x-1)^2/x\le |F_M|\le4x\). The function
\(x/\max(1,(x-1)^2/x)\) reaches its maximum at
\(x=(3+\sqrt5)/2\): it increases up to the crossing with 1 and
decreases thereafter. Therefore
\[
 4^{-1/M}H_{\infty,M}\le D
 \le ((3+\sqrt5)/2)^{1/M}H_{\infty,M}.
\]
The lower-side loss is attained by \(r^M=1\), the upper-side loss by
\(r^M=-(3+\sqrt5)/2\). This endpoint does not have the \(N\ge3\)
worst-case logarithmic loss.

**Precedent and scientific boundary.** Consecutive-window bounds for
power sums are classical; see [Turán, *On a new method in the analysis
with applications* (1949)](https://doi.org/10.21136/CPMF.1949.133455).
The elementary Fejér/recurrence estimate above is supplied in full, not
advertised as a new general power-sum principle. This result measures
spread in homogeneous spectral moduli. At the physical complex embedding
of a **unitary** kicked cat all nodes already have modulus one, so
\(D_\infty=1\). In fact \(1\le H_{\infty,M}\le N^{2/M}\) there without
the lower-bound argument. No eigenangle spacing, Heisenberg-time trace
cancellation, fixed-\(N\) phase uniqueness, or fixed-coupling BGS limit
follows. Equation (3) presupposes algebraic nodes and cannot silently be
applied to a physical spectrum not known to be algebraic. None of the
fixed-\(N\) error constants is a uniform large-\(N\) bound.
