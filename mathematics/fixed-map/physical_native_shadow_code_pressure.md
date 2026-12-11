# Four-state winding register and absolute screening of position-shadow codes

**BGS-TRACE-497 (scoped).**

Fix the original odd-dimensional native map, $\tau=10^{-80}$, and $N<m<2N$.
Use the full true coordinate-shadow coefficients $Z(q)$ and the all-clean
coefficients $Z^0(q)$ with $\delta=10^{-75}$ from the
[coordinate-winding bridge](physical_native_coordinate_winding_shadow_bridge.md).
These are signed physical path sums, grouped by the canonical periodic
bare **position-difference** center $q\in F_m=\ker(6I-S-S^{-1}:\mathbb T^m\to\mathbb T^m)$.
A digit below describes the **center itself**, not the spatial path's local force.
Write $Q_j\in[-1/2,1/2)$ for its centered lift and
\[
        w_j=6Q_j-Q_{j-1}-Q_{j+1}\in\{-3,-2,-1,0,1,2,3\}.
\]
The weaker nine-letter bound $|w_j|\le4$ suffices throughout. Centered
representatives exclude equality at $\pm4$. Distinct centers give distinct
integer words since the real cyclic tridiagonal matrix is invertible.

**Results.** (a) For every $\alpha>0$ there is $\epsilon(\tau,\alpha)>0$
such that the *entire* Hamming ball of radius $\epsilon m$ around **any**
possibly $N$-dependent degree-$m$ reference word with $\ge\alpha m$ nonzero
digits has exponentially small absolute $Z$- and $Z^0$-mass. One such ball
contains $e^{c m}$ distinct liftable, physically realizable centers (§3).
More generally the support and a four-state score below give an explicit
entropy-versus-activity test for any family.

(b) Let $P=P_N\ge1$ be integral with $P=o(\sqrt{\log(2N)})$ and let
$K=10^4$. On the circle of $m$ clocks, restrict to words representable by
at most $m/(K\log(2N))$ contiguous pieces, each copied from **any**
periodic integer word of period at most $P$. Phases, lengths, periods,
and patterns may differ freely between pieces and no fixed dictionary
is required. Then
\[
  \sum_{\substack{q\ne0:\ w(q)\text{ has this description}}}
         (|Z(q)|+|Z^0(q)|) \le C_\tau e^{-c_\tau m/P}.           \tag{1}
\]
This includes all but a fixed factor of the same low-absolute-support
position regime even when different choices of local lifts are required:
$s$ isolated nonzero symbols give at most $2s+1$ constant pieces. It also
includes words with a nonzero digit at *every* clock. In particular the
zero-center contribution itself is the single unit up to the prior
bridge error; it is deliberately not included in (1). Neither assertion
bounds the full unsuppressed form factor.

## 1. Exact local register, including the half-open boundary

For a genuine winding lift $a\in\operatorname{Fix}(L^m)$,
$L=\left(\begin{smallmatrix}3&-4\\-2&3\end{smallmatrix}\right)$,
let $A_j$ be the centered representative of $L^ja$ and
$b_j=A_{j+1}-LA_j=(u_j,v_j)\in\mathbb Z^2$. If $\pi(a)=q$, then
$Q_j$ is its first coordinate. Since $L+L^{-1}=6I$,
\[
       w_{j+1}=3u_j+4v_j-u_{j+1},\qquad
       k_{j+1}=3k_j-w_{j+1}\pmod4,\quad k_j=u_j\bmod4.             \tag{2}
\]
In fact $|u_j|<4$: equality in $u_j=Q_{j+1}-3Q_j+4(A_j)_2$ would
require an excluded $+1/2$ coordinate. Thus $u_j=0$ iff $k_j=0$.
For **every** edge with $w_{j+1}=0$, the register is nonzero at both
ends or at neither end. In the first case $b_j\ne0$; in the second,
$u_j=u_{j+1}=0$ and $4v_j=0$, so $b_j=0$ **exactly**. This gives a
single zero/nonzero class on every uninterrupted interval of zero
position digits, with no endpoint loss at all. It is not valid simply
to identify all such intervals as zero-winding intervals: e.g. $q=0$
has a nonzero vertical deck lift.

Conversely a cyclic solution of (2) determines a phase-space lift by
$(A_j)_2=(3Q_j-Q_{j+1}+k_j)/4\bmod1$; the two components propagate by
$L$ precisely by (2). The number of cyclic registers, when nonzero, is
$h=\gcd(4,3^m-1)\le4$. Set $s(w)=\#\{j:w_j\ne0\}$ and let $d(w)$ be the
least number of nonzero states among these cyclic registers. The centered
planar wrap count $\sigma(a)=\#\{j:b_j\ne0\}$ satisfies on every lift
\[
          \sigma(a)\ge\max\{s(w)/2,\ d(w)\}.                       \tag{3}
\]
Indeed every nonzero $w_{j+1}$ touches at least one of $b_j,b_{j+1}$,
and each $k_j\ne0$ forces $b_j\ne0$. At an even clock, for a liftable
word, $d(w)=m-\max_t\#\{j:S_j=t\}$ where $S_j=\sum_{i=1}^j(-1)^iw_i$
is taken mod $4$, $S_0=0$ and $j=0,\ldots,m-1$. At an odd clock only
the two initial states satisfying cyclic closure may be used. Nonliftable
words contribute zero to the winding pushforward (not identically zero
in the true quantum coordinate partition).

## 2. Transfer to actual amplitudes and positive-entropy balls

Write $C_m(a)$ for the true full rooted winding autocorrelation and
$W(q)=\sum_{\pi(a)=q}C_m(a)$. The [fixed-map affinity, §1 (2)](physical_arithmetic_radical_suppression_20261204.md)
gives $|C_m(a)|\le C\exp(Cm/N^2-c_\tau\sigma(a))$ with $c_\tau>0$.
Consequently every liftable position word satisfies
\[
 |W(q)|\le4C\exp(Cm/N^2-c_\tau\max\{s(w)/2,d(w)\}).             \tag{4}
\]
For **any** chosen family $\mathcal Q$ of cardinality $D$, the [bridge, (1)](physical_native_coordinate_winding_shadow_bridge.md)
gives, for $Z^\star=Z$ or $Z^0$,
\[
 \sum_{q\in\mathcal Q}|Z^\star(q)|
 \le\sum_{q\in\mathcal Q}|W(q)|+O(\sqrt D\,N^2m e^{-c_\star N}),
 \quad c_Z=2.39,\quad c_{Z^0}=\delta/50.                         \tag{5}
\]
For $Z$ alone its uniform whole-group $\ell^1$ error is also
$O(e^{-cN})$ here. These are exponentially decaying large-$N$ bounds
at the literal fixed pin, not practically large rates. If the score in
(4) is at least $\eta m$ on every liftable member, any upper entropy
$\limsup m^{-1}\log D<\min(c_\tau\eta,c_{Z^0})$ makes the whole
absolute sum exponentially small for both observables. The second
entropy restriction suffices since $N>m/2$. For the Hamming ball in
(a), $s(w)\ge(\alpha-\epsilon)m$ and $D\le\sum_{j\le\epsilon m}\binom mj8^j$;
its upper entropy tends to zero with $\epsilon$. No independence,
external phase mask, or cancellations *between* centers are invoked.

## 3. Exponentially many actual geometrically available centers

Take $g=\lfloor m/2\rfloor$ neighboring pairs; fill every pair with
$(1,1)$, and set the unused last digit to zero when $m$ is odd. Replace
any $\lfloor\epsilon g/2\rfloor$ pairs by $(0,0)$. These words all belong
to the same radius-$\epsilon m$ ball, and their number
$\binom{g}{\lfloor\epsilon g/2\rfloor}=e^{c_\epsilon m+o(m)}$ for
$0<\epsilon<1$. They give **distinct admissible** centers: the real inverse
$(6I-S-S^{-1})^{-1}$ is entrywise positive by its Neumann series and
sends $\mathbf1$ to $\mathbf1/4$. Thus every recovered $Q$ is centered,
$0\le Q_j\le1/4$, returning the prescribed digits. Read the register
in the order of the pairs (start immediately before the first digit).
A pair $(v,v)$ acts as $k\mapsto9k-4v\equiv k$; a possible final zero
maps $0$ to $0$. Hence all these words have actual periodic planar lifts.
Finally round $NQ_j$ to the nearest grid value $D_j$. Its centered raw
force $r_j=(6D_j-D_{j-1}-D_{j+1})-Nw_j$ has $|r_j|\le4$. For $N>8$
this is the true unique centered residue and the canonical center of $D$
is exactly $q$. It is clean as soon as $\delta N>4$. For example take
$y_j=0$, $x_j=D_j\bmod N$ to realize these spatial words. This is a
geometric availability statement, not an assertion that the coherent
subtotal in each individual bin is nonzero.

## 4. Arbitrary periodic pieces, without ever identifying the wrong deck

Write $r\le m/(K\log(2N))$ for the number of pieces of one description.
If the pieces using a nonzero periodic template cover at least $m/4$
slots, then $s(w)\ge m/(4P)-r\ge m/(5P)$ for sufficiently large $N$:
a length-$\ell$ copy from any nonzero period-$p$ template contains at
least $\lfloor\ell/p\rfloor$ nonzero symbols. Equations (3)-(4) give
$|C_m(a)|\le C e^{-c'_\tau m/P}$ on every lift.

Otherwise at least $3m/4$ slots are genuinely zero-template pieces.
On each the exact register dichotomy in §1 applies to the correspondingly
indexed edges (digits $w_{j+1}$). If the nonzero-register pieces account
for at least $m/4$ clocks, use $\sigma(a)\ge m/4$ and the same affinity.
In the remaining case at least $m/2$ physical winding digits are exactly
zero on the union of at most $r$ disjoint genuine blank intervals. The
following is the multi-interval estimate actually established in [the
physical winding proof, §§4–5 and §7](physical_logarithmic_blank_winding_suppression_2026-12-04.md):
for a **nonzero** individual $a$, trim $4\log(2N)+O(1)$ clocks from each
end of disjoint winding-zero intervals, discarding short intervals. If
$q_*$ trimmed intervals with total length $B$ remain, the absolute
coefficient is at most
\[
 C N^2(8R)^{8q_*}8^{-B}(1+e_N)^m+C N^2m e_N(1+e_N)^m,
\quad R=2(\lceil240|\tau|N+1000\log(2N)\rceil+4),\quad
 e_N\le e^{-12|\tau|N}(2N)^{-100}.                                \tag{6}
\]
This is the fixed-aperture, nonscalar projected trace estimate, not the
unsigned affinity; it applies to any disjoint selected blanks, which need
not be the full list of all blanks. If adjoining zero pieces touch, merge
their intervals. To bound all shortening, discard intervals shorter than
$100\log(2N)$ and trim the rest; this costs at most $110 r\log(2N)$
eventually. Thus $B\ge (.5-.011)m$ and $q_*\le r$. Since $R\le N$
eventually, $8q_*\log(8R)\le16m/K$, safely absorbed by $B\log 8$.
Both terms in (6) are $O_\tau(e^{-c_\tau m})$. A nonzero $q$ has only
nonzero lifts, so that the scalar subtraction is legitimate throughout.

The number of possible rooted words is bounded, up to a polynomial in
$m$, by $\sum_{b\le r}\binom mb(\sum_{p=1}^P9^p)^b$: choose breakpoints
on the circle and a rooted template per piece. Its logarithm is at most
$O(\log m+m(P+\log\log(2N))/\log(2N))=o(m/P)$. (In particular,
$P\log\log N/\log N\to0$.) The four possible lifts cost at most a
constant. Sum the preceding per-lift bounds, then use (5); its extra
$\sqrt D$ is harmless for either fixed positive alias rate. This proves
(1). The argument is for these exact centered-coordinate codes, not
for arbitrary restrictions on individual summands within a shadow.
