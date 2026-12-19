# A positive two-run half-turn overlap beyond the half-defect threshold

Registered scope: **BGS-TRACE-856**.

Use the literal uncut return \(\Phi\) of the original fixed-strength
\(N=41^n\) map and let \(d\) be the number of ports,
\(p_N=d/N\to p=4/7\). Fix \(1/2<\beta<1\), an even
port count \(k=2h\), and the half-turn pair of cyclic lags
\(\{0,h\}\). For two rooted port words \(x,y\), consider only
dates \(i\bmod h\) for which \(x_i\ne x_{i+h}\), and require
the pair \((y_i,y_{i+h})\) to be either the straight copy of
\((x_i,x_{i+h})\) (type S) or its swap (type C).
Take the exact component with one nonempty cyclic run of each
type. Both lag cuts must have Hamming distance at most
\(B=\lfloor\beta k\rfloor\). Thus the number of S dates
satisfies
\[
 h-\lfloor\beta h\rfloor\le n\le\lfloor\beta h\rfloor .
\]
There are \((2\beta-1)h+O(1)\) choices of \(n\), and exactly
\(h\) choices of the S run's start for each \(n\).
The inequalities \(x_i\ne x_{i+h}\) are part of the component,
not a convention about cyclic periods.

Write \(a(C,m)=[w^m]\prod \Phi_{C_i,C_{i+1}}(w)\), \(w_2(t)=t^2w(t)\)
for the canonical squared tent \(w\), and set
\[
 A_{N,k}=\sum_m w_2(m/N)
      \sum_{\text{strict two-run component}}
           a(x,m)\overline{a(y,m)}.
\]
Uniformly for \(k/N\) in a fixed compact subset of \((0,\infty)\),
\[
 A_{N,k}
   =(2\beta-1)(h/d)^2e^{-h/d} w_2(k/d)+o(1).
 \tag{1}
\]
For the physical normalization, sum this component over the
\(h=k/2\) unordered half-turn lag pairs at each even \(k\)
and use the \(k^{-2}\) rooting weight. On \(k/N\in[a,b]\)
the resulting limit is
\[
 \frac{2\beta-1}{16}
      \int_{a/p}^{b/p} t^3 w(t)e^{-t/2}\,dt .              \tag{2}
\]
It is positive if the macro window meets the interior of
the canonical support. This is a genuine component of the
**second** overlap sum, and enters Boolean inclusion--exclusion
with a minus sign. It is not the signed remainder of the
entire physical trace and does not determine the net effect
of the other overlap components.

## Strict pair stays

Set \(A=\Phi(e^{i(\theta+\sigma)})\), \(B_-=\Phi(e^{i\theta})\),
and \(M_\sigma=A\circ\overline{B_-}\).
Use two copies of each physical word in the grouped tensor
\(Y_{\rm rep}=A\otimes A\otimes\bar B_-\otimes\bar B_-\).
The S and C pairing spaces both have a chart indexed by
ordered distinct ports. A strict stay has identical operator
in the two charts,
\[
 D_\sigma=Q_{\ne}(M_\sigma\otimes M_\sigma)Q_{\ne},
\]
where \(Q_{\ne}\) projects away equal port labels in these
charts. Let \(e_S,e_C\) be the two full normalized equality
vectors in the fourfold space and let
\(e_* = d^{-1}\sum_a|a,a,a,a\rangle\) be their shared
all-equal part. Then \(q_S=e_S-e_*\), \(q_C=e_C-e_*\),
and \(\|q_S\|^2=\|q_C\|^2=1-1/d\).

At \(\sigma=0\) the doubled single-pair block \(M_0\)
is flat and bistochastic. The joint row losses of the stay
are \(r_{ab}=\sum_c (M_0)_{ac}(M_0)_{bc}=O(d^{-1})\);
the column statement is the same. Their mean over
\(a\ne b\) is
\[
 \frac{d-\|M_0\|_F^2}{d(d-1)}=\frac1d+O(d^{-2}).
\]
The strict constant embeds in the full product with only
its diagonal vector removed, so a strict mean-zero vector is
full mean-zero. The norm on that complementary compression
is bounded away from one by the one-pair bistochastic gap.
The left and right offblocks of the strict constant are
\(O(d^{-1})\). Schur elimination and the fixed gap give one
simple eigenvalue near one,
\[
 \lambda(0)=1-\frac1d+O(d^{-2}),
\]
and its left/right eigenvectors are within \(O(d^{-1})\) of
the normalized strict constant, with left-right pairing one.
All complementary powers decay geometrically. The same
Riesz decomposition is uniform in \(\theta\) and a fixed
small angular neighborhood of \(\sigma=0\).
Uncut fixed-end return flatness on a fixed collar provides
uniform derivatives of \(M_\sigma\) in operator norm.
For the clock derivative compare the strict left and right
vectors to the full pairing vector, at cost \(O(d^{-1/2})\):
\[
 \lambda'(0)=2i\mu+O(d^{-1/2}),\qquad
 \mu=N/d+O(d^{-1}),
\]
where the mean angular delay is the exact Schur clock
trace. Outside the small angular neighborhood,
\(\|D_\sigma\|\le\|M_\sigma\|^2<1\) uniformly by the
paired aperiodicity of the literal return.

## Two switches between strict pairings

In the two charts, one switching operator \(K\) has entries
\(A_{ac} A_{bd}\bar B_{-,ad}\bar B_{-,bc}\), restricted to
distinct pairs. Its operator norm is \(O(d^{-1/2})\):
fix \(a\); the output in \(b\) is the diagonal of
\[
  (\bar B_-\operatorname{diag}(A_{a\cdot}))\,
    f\,(A\operatorname{diag}(\bar B_{-,a\cdot}))^{\mathsf T}.
\]
The two factors have norms \(O(d^{-1/2})\) by flatness
and contraction, and summing the squared estimate over
\(a\) gives the claimed factor. The other switch has the
same bound.

At equal angles the unitary tensor fixes \(e_S,e_C\) on
both sides. Their mutual inner product is \(1/d\), and
\(\langle e_*,Y_{\rm rep}e_*\rangle=O(d^{-2})\).
Therefore
\[
 \langle q_C,Y_{\rm rep}q_S\rangle
           =-1/d+O(d^{-2}).
\]
Replacing by the actual normalized strict Riesz vectors
changes this by \(O(d^{-3/2})\) using the preceding switch
norm. For general angles every term in the expansion using
\(e_S,e_C,e_*\) remains \(O(d^{-1})\). For example the
full/full term is \(d^{-2}\operatorname{Tr}[(AB_-^\ast)^2]\),
and the full/all-equal and all-equal/full terms are
\(d^{-2}\) times sums of squared diagonal entries of the
relative unitary products. Their differences from
\(\sigma=0\) are \(O(|\sigma|/d)\) by the normalized
Hilbert--Schmidt angular bound on the return. Combined
with the \(O(|\sigma|)\) deformation of Riesz vectors,
the switching scalar is \(O(d^{-1}+|\sigma|/\sqrt d)\)
on a fixed small interval and is \(-1/d+o(d^{-1})\)
when \(N\sigma\) is bounded. The simultaneous wrap swap of
both replicas preserves the charts and fixes their simple
leading vectors (it commutes with the stay and fixes the
constant, and the eigenvectors are close to it).

For each run size the exact grouped trace has two switches
and stay powers \(n-1,h-n-1\), with the simultaneous
wrap swap. Both stay powers are macroscopic. Replace them
on \(|\sigma|\le\delta\) by their simple leading part,
with exponentially small error after all polynomial
placements. At \(\sigma=x/N\) with \(x\) bounded,
\[
 \lambda(\sigma)^{h-2}
       =e^{-h/d}e^{i\mu k\sigma}+o(1).
\]
The product of switch scalars is \(d^{-2}(1+o(1))\).
The sum over run sizes and starts yields the prefactor
in (1). On the small angular neighborhood the entire
integrand (including placements) is bounded by
\(C(1+d\sigma^2)\); apply the physical kernel
\(CN/(1+N^2|\sigma|_{\mathbb T}^2)\).
The \(\sigma\)-tail from \(R/N\) to \(\delta\) is bounded
by \(C/R+C\delta\). Away from \(\delta\) it is
exponentially small. Physical Fourier inversion on the
compact \(x\) range and then the two tail limits give
\(w_2(\mu k/N)=w_2(k/d)+o(1)\), uniformly in \(\theta,k\).
This proves (1).

In the original physical identity-mark convention
\(b(C,m;I)=im\,a(C,m)\), so the canonical normalization
is \(w_2(m/N)/k^2\) here. Rotating the second word sends
any of the \(h\) unordered half-turn lag pairs to
\(\{0,h\}\), with all rooted words still counted in the
trace. Hence the final root-weighted quantity is
\(\sum_{k\ {\rm even}} A_{N,k}/(2k)\). In its Riemann sum,
the even density contributes \(1/2\); substituting \(t=k/d\)
gives (2).

## Higher occurrences of these particular strict pairs

A third positive admissible lag for a strict two-run pair
is absolutely negligible, though this need not be so for
arbitrary other pairs. Indeed the word \(y\) is obtained
from \(x\) by a permutation \(f\) preserving the grouped
index modulo \(h\); at a third lag \(\ell\not\equiv0,h\)
a match imposes \(x_i=x_{f(i+\ell)}\). The permutation
\(i\mapsto f(i+\ell)\) has no fixed points. Selecting
at least \((1-\beta)k\) such edges has equality rank at
least \((1-\beta)k/2\) in its cycles and paths.
There are at most \(2^k\) selected sets, and
\(d^{k-(1-\beta)k/2}\) assignments, against the
flat two-copy factor \(C^{2k}N^{-k}\).
Polynomial rooting and placement factors and the physical
coefficient integration do not affect this absolute loss.
This also excludes exact rotations through a third lag.
Thus the displayed component really does occur in the
second overlap term and has no competing higher occurrence
of the **same pairs** at this scale. It can still be
compensated by signed contributions of different pairs.

## All numbers of strict S/C runs

The same strict sectors may switch any even number of times.
The exact limit is a two-state loop-occupation law. With
\(a=h/d\), put
\[
 P_\beta(a)=e^{-a}\sum_{r\ge1}
       \frac{a^{2r}}{r!(r-1)!}
       \int_{1-\beta}^{\beta} [v(1-v)]^{r-1}\,dv,
       \qquad 1/2<\beta<1 .
\]
Then the fixed-\(k\) strict subtotal allowing all S/C
patterns is \(w_2(k/d)P_\beta(k/(2d))+o(1)\), and its
physical unordered-lag limit is
\(\frac14\int_{a_0/p}^{b_0/p}t\,w(t)P_\beta(t/2)\,dt\)
for a macro band \(k/N\in[a_0,b_0]\).
In particular its \(r=1\) term is (2).
For \(\beta=1/2\) the strict subtotal tends to zero
because its interval has no limiting occupation atom;
no full Boolean claim at that ratio follows from this
strict component alone.

Here are the trace and coefficient bounds needed to allow
arbitrary numbers of switches, rather than interchange
the fixed-run limit with an unbounded combinatorial count.
The strict transfer is a two-color block operator
\[
 \mathcal T=\begin{pmatrix}D&K_{SC}\\K_{CS}&D\end{pmatrix}.
\]
Within each block align the simple Riesz projection
with the fixed strict constant projection using the bounded
near-identity map \(P_\lambda P_0+(I-P_\lambda)(I-P_0)\).
This respects the two color selectors and the simultaneous
wrap permutation. By the stable compression gap the
conjugated fast stay norm is a fixed \(q_*<1\).
The slow stay satisfies
\(|\lambda|\le|\lambda_{\rm one\,pair}|^2+C/d\):
the full tensor product of the one-pair eigenvectors
loses only its all-equal diagonal. Both one-pair
eigenvectors have entries \(O(d^{-1/2})\) by flatness
and the isolated eigenvalue; the restriction of the
two-pair tensor taking diagonal vectors to the strict
space has Hilbert--Schmidt norm \(O(d^{-1/2})\), since
its \(O(d^3)\) entries have size \(O(d^{-2})\).
The removed vector is \(O(d^{-1/2})\), so the strict
eigen-residual and eigenvalue difference are \(O(d^{-1})\).

Uniformly on a small angular neighborhood, any switch
starting or ending on a slow line has norm
\(O(d^{-1}+|\sigma|/\sqrt d)\).
For example the full leading vector sent through a switch
has strict coordinates
\(d^{-1}(AB_-^\ast)_{ab}(AB_-^\ast)_{ba}\) with \(a\ne b\).
The normalized HS angular regularity of \(AB_-^\ast-I\)
bounds its norm by \(C|\sigma|/\sqrt d\). The removed
diagonal has switched image of norm \(O(d^{-1})\)
by flatness, and the Riesz adjustment costs
\(O((|\sigma|+d^{-1})/\sqrt d)\).
The fast-to-fast switch is \(O(d^{-1/2})\), as before.

Form the four-class positive majorant for the norms between
the slow and fast lines of S,C; slow class has rank one.
Its row sums are \(1+C/d\) by
\(|\lambda_{\rm one\,pair}|\le e^{-c\sigma^2}\)
and completing the square against \(C|\sigma|/\sqrt d\);
pure fast rows are fixed below one. The total variation
of the signed occupation coefficients is uniformly bounded:
each trace path touching a slow line is bounded by the
product of block norms (cyclically put a rank-one factor
first just for this inequality), and their sum is bounded
by the trace of the powered four-class majorant. No
extra factor of \(h\) occurs for doing so.
Pure fast paths cost at most \(Cd^2q_*^h\).
Away from this angular neighborhood, paired aperiodicity
gives a strict stay gap and the \(O(d^{-1/2})\) switch
bound, so the two-color norm majorant gives exponential
total variation loss.

On \(|N\sigma|\le R\) each slow-fast coupling is \(O(d^{-1})\).
Mark an excursion away from a slow line and sum its
geometric fast length; the total weight of paths making
such an excursion is \(O(h/d^2)=o(1)\). Only slow-to-slow
products remain. The two-dimensional slow transition is
\[
  e^{2i\mu\sigma}
  \begin{pmatrix}1-1/d&-1/d\\-1/d&1-1/d\end{pmatrix}
  +o(1/d)
\]
entrywise, uniformly in the compact scaled angle.
Conjugate by \(\operatorname{diag}(1,-1)\) to obtain the
symmetric Markov transition with flip probability \(1/d\).
The occupation fugacity selectors commute with these
changes of basis and with the wrap swap, which is \(+1\)
on the simple leading lines. Telescoping in the norm
given by absolute polynomial coefficient row sums gives
\(O(h)o(1/d)=o(1)\) total variation error, so the
hard occupation cutoff is allowed.

The Markov loop returns to its starting color only for an
even number \(2r\) of flips. The number of flips tends to
Poisson\((a)\) and, conditional on \(2r\), their ordered
times are uniform order statistics on \([0,1]\).
Starting in S or C gives, respectively, occupation
\(\operatorname{Beta}(r+1,r)\) or
\(\operatorname{Beta}(r,r+1)\). Summing those two densities
and multiplying by \(e^{-a}a^{2r}/(2r)!\) gives the displayed
\(P_\beta\). The zero-flip atoms lie at 0 and 1 and are
excluded. There are no atoms of the remaining occupations
at either hard boundary for \(1/2<\beta<1\).
Poisson tails give uniform convergence for \(a\) in
compact positive intervals. The uniform coefficient total
variation controls the \(|N\sigma|>R\) Fourier tail by
\(C/R\); physical Fourier inversion and the same rooted
lag count prove the formula. Finally the third-lag rank
estimate above is unchanged by the at most \(2^h\)
different patterns.

## Dressing the strict switches by a single common-label visit

The preceding positive subtotal is **not** by itself an
obstruction to cancellation of all nearby equality types.
Allow a third type Z at each grouped date: all four
labels are equal. Keep strict S or C at every other date,
and allow arbitrary numbers of dates of these three types.
Still exclude other exact equality patterns (in particular
triples, a single cross pair with two singles, and dates
with no cross match). For any fixed \(0<\beta<1\), the
entire signed subtotal of these S/C/Z patterns satisfying
both half-turn lag cuts is \(o(1)\), even at a fixed
macroscopic \(k\) before the \(h/k^2\) factor.
This supplies an actual compensation of the nonzero
strict S/C contribution, not a change of sign convention.

The cuts are \(2n_C,2n_S\le\lfloor\beta k\rfloor\);
Z dates contribute nothing to either defect.
The matrix block from a strict pairing to Z has entries
\(M_{ac}M_{ad}\) or the corresponding row form.
Its norm is \(O(d^{-1/2})\): without the distinct-input
restriction the row Gram is
\((MM^\ast)\circ(MM^\ast)\preceq\operatorname{diag}(MM^\ast)\),
since \(M\) is a contraction, and flatness makes the
diagonal \(O(d^{-1})\). The transpose direction has the
same estimate; the Z-to-Z block is \(M^{\circ2}\) with
norm \(O(d^{-1})\).

At the unshifted angular base directly compute
\[
 P_Z Y_{\rm rep} q_S
     =e_*-P_ZY_{\rm rep}e_*
     =e_*+O(d^{-3/2}),
\]
and the same for C and adjoint overlaps.
The strict slow Riesz adjustments are \(O(d^{-1})\)
and the transition norm just proved is \(O(d^{-1/2})\).
Uniformly on bounded \(|N\sigma|\), angular derivatives
and these adjustments preserve the leading factors.
Thus an **isolated** Z date between any two slow
orientations supplies
\(+e^{4i\mu\sigma}/d+o(d^{-1})\), regardless of whether
the orientations agree. Compare the direct strict swap
\(-e^{2i\mu\sigma}/d+o(d^{-1})\) and the strict stay
\(e^{2i\mu\sigma}(1-1/d)+o(d^{-1})\).

To control the sum over patterns, use the absolute block
norm majorant with five classes: the S,C slow lines,
the two strict fast spaces, and Z.
Rescale the Z coordinate by \(C_0/\sqrt d\) in this
scalar majorant (a diagonal similarity leaves cyclic
products unchanged). Then transitions into Z cost
\(O(d^{-1})\) while the Z row out of itself can be
made less than \(1/2\) by choosing \(C_0\) large.
Z stays cost \(O(d^{-1})\). The fast-only rows are
strictly contracting uniformly, and the slow rows are
\(1+C/d\) by the same Gaussian and Young estimate
as in the strict case. Away from the small angular
window use the uncompressed three-block majorant with
strict stay gap. Thus the coefficient total variation
is uniformly bounded and the Fourier tails are
estimated exactly as before.

On the compact scaled angle any slow-to-slow excursion
other than a single Z date costs \(O(d^{-2})\)
in total geometric weight. If it visits a strict fast
space, each passage from slow to that fast space and
back supplies a \(d^{-1}\) factor, even if it uses Z
to enter or leave. If it uses two consecutive Z dates,
the extra Z stay supplies the second \(d^{-1}\).
Over \(h\) possible excursion locations these discarded
paths cost \(o(1)\); paths wholly fast are exponentially
small. When a cycle is rooted at a Z date, rotate the
marked path for its norm bound, or count at most the
rare-event number of such roots among all possible
trace origins. These roots contribute \(o(1)\) after
the bounded-event truncation below.

The remaining cyclic paths, with the common phase
\(e^{i\mu k\sigma}\) removed, consist of:
ordinary stays of duration one with weight \(1-1/d\);
direct swaps of duration one with signed weight \(-1/d\);
and single-Z bridges of duration two with signed
weight \(+1/d\), with or without a swap.
All entry approximations are uniform, and each
coefficient total variation error from replacement
is \(h\,o(1/d)=o(1)\) after the same weighted
geometric bounds. If \(J\) denotes the number of rare
events (direct swap or Z bridge), their total variation
is at most \(C(C h/d)^J/J!\) by choosing starts.
Truncate \(J\) first. For each fixed ordered list of
event types, starting orientation and ending closure,
the allowed rescaled placements approach the ordered
time simplex uniformly; durations one or two affect
only \(O(J^2/h)\) of placements away from the hard
cut. Since \(n_Z\le J\), the hard cut becomes an interval
condition on the limiting S occupation fraction,
\(T_S\in[1-\beta,\beta]\).
With at least one swap this is a nonconstant affine
function of ordered switch times; its boundary has
zero simplex measure. With no swaps the path occupies
one color for all but \(O(J)\) dates and fails the cut
for fixed \(\beta<1\).

For every retained ordered state path with a swap,
pair its first swap performed directly with the
same swap performed via a single Z bridge. They have
opposite first-order weight, the same limiting time
simplex, and the same hard occupation condition.
The extra one time unit changes neither their
limiting common clock phase nor the ordinary-stay
factor. Thus contributions cancel for every fixed
number of rare events, and the factorial tail and
physical angular kernel complete the \(o(1)\) estimate.
Higher positive lags of these same three-type pairs
are still negligible by the preceding permutation
rank argument, since Z does not change the fact
that the pieces of \(y\) are a permutation of the
two copies of \(x\) at each grouped date. Exact
rotation at one chosen lag requires at least
\((1-\beta)h\) Z dates to satisfy the other cut,
and their independent colliding coordinate equalities
already give an absolute loss.

Thus the strict S/C positive loop law and its
all-equal dressing cancel on this larger genuine
half-turn subspace. This does not control partitions
with a triple, a lone cross pair, or no matches.
