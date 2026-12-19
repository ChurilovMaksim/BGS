# Signed cancellation for fixed asynchronous return edits

Registered scope: **BGS-TRACE-854**.

Consider the literal zero-character \(U_N\) at fixed strength on
\(N=41^n\), its exact uncut return \(\Phi\), and the differentiated
coefficients \(b_{C,m}(A)\) of the marked rotation calibration.
Write \(d\) for the number of ports and \(L=\log(2N)\). The test functions
below have compact support in \((0,\infty)\) and sampled Fourier
kernels bounded by \(CN(1+N|\sigma|_{\mathbb T})^{-2}\), for example
the canonical squared tent. The same results allow a fixed congruence
in \(m\).

1. Fix any positive integer \(D\). Compare rooted \(C,D'\) of lengths
   \(k,k+D\) for which deleting \(D\) slots in \(D'\) makes it a
   cyclic shift of \(C\).
2. Compare equal-length rooted words for which deleting one slot in
   each makes the two remaining words cyclically equal. In this case
   exclude pairs that are exact cyclic shifts before deleting.

Each pair is counted once, not once per alignment. For either family,
the signed sum of \(w(m/N)b_{C,m}(A)\overline{b_{D',m}(B)}/
(N^2 |C||D'|)\) tends to zero when \(A,B\) are the physical identity
or fixed literal torsion echoes. This does not claim uniformity for
arbitrary operator marks, two-sided larger edit counts, or growing
\(D\). Nothing here evaluates the complementary signed remainder.

## A Gaussian angular gap without a finite-strength additive loss

Use \(B_\theta(e^{i\sigma})=\Phi(e^{i(\theta+\sigma)})\circ
\overline{\Phi(e^{i\theta})}\). On a fixed annulus in the ratio
variable it and its analytic derivatives are uniformly bounded by
the uncut return coefficient flatness
\(\|A_j\|_{\max}\le C N^{-1/2}\rho^j\).
There is one simple eigenvalue \(\lambda\) near 1, all other
eigenvalues uniformly inside the unit disk, and the eigenvector
can be written in normalized coordinates \(v=d^{-1/2}(1+\sigma f+
O(\sigma^2))\), with mean \(f=0\) and bounded normalized
\(\ell^2\) norm. Write \(\mu=N/d+O(d^{-1})\) for the scalar
clock derivative, so \(\lambda'(0)=i\mu\).

The exact unitary/compression loss
\((1-|\lambda|^2)\|v\|^2=\|Q_\Delta Y_\sigma v\|^2\)
can equally be computed as the Frobenius norm of
\(Y_\sigma v-\lambda v\). Under vectorization, multiply this
difference on the right by \(\Phi(e^{i\theta})\). Its first-order
coefficient is the normalized entrywise residual
\[
  \sum_{j\ge1}e^{ij\theta}A_j(x,y)
                \big[i(j-\mu)+f_y-f_x\big].
\]
The cross inner product between \(j=1\) and \(j\ge2\) is
\(o(1)\), uniformly in \(\theta\): the terms linear in \(f\) or
with a squared \(f\) at one endpoint use the complex row and column
sums in TRACE-849 (4); mixed \(f_x,\bar f_y\) terms use its
operator bound. The \(j\)-weighted tails are summable by its
uncut fixed-end estimate. Replacing \(|A_1|^2\) by the complete
bipartite \(pJ\) in the squared direct residual gives
\(p(|1-\mu|^2+2\|f\|_{2,d}^2)\). The error is a small fixed
fraction of this bound by the direct row and column comparison
and TRACE-849 (6). Since \(\mu\to7/4\), the direct residual alone
implies a fixed positive lower bound. For the Taylor remainder,
the full tensor angular derivative need not be uniformly bounded
in operator norm. After right multiplication the residual is a
return entry multiplied by row/column vector components. The
uniform row and column squared bounds for the first two angular
return derivatives from the collar, and the paired eigenvector's
uniform second derivative in normalized \(\ell^2\), give an
\(O(\sigma^2)\) residual remainder in normalized Frobenius norm.
The squared loss has a uniform cubic remainder. This proves \(|\lambda|\le e^{-c\sigma^2}\)
on a fixed neighborhood of zero. Away from this neighborhood
use the uniform full paired gap already proved for the rotation
calibration. The complementary powers near zero decay uniformly
by the same fixed-isolation contour.

## Local links and signed synthesis

Use \(\Phi_+,\Phi_-\) for the two returns at the angular shift and
with independent analytic marks. For a unilateral gap containing
\(q\ge1\) extra sites, forbid each extra from taking the preceding
matched label \(x\). The exact link on the other side is unaltered;
the long link under this rule is
\[
 L_q(V)_{xy}=\langle x|V(Q_xV)^q|y\rangle,
 \qquad Q_x=I-|x\rangle\langle x|.
\]
Thus the two possible unilateral block types are
\(\Phi_+\circ\overline{L_q(\Phi_-)}\) and
\(L_q(\Phi_+)\circ\overline{\Phi_-}\). At equal angles and zero
marks both kill the uniform vector on the right, by summing the
common endpoint and using unitarity, since the last extra differs
from \(x\). The left overlap has norm \(O(N^{-1/2})\).
Indeed the unrestricted long link is \(V^{q+1}\) and its left
overlap gives \(\operatorname{diag}(V^q)\); inclusion-exclusion
in \(Q_x\) adds terms each containing at least one fixed-power
diagonal at \(x\).

For every fixed \(r\), literal \(\Phi^r\) on a fixed collar has flat
entries \(O_r(N^{-1/2})\), also for angular derivatives. In the
uncut TRACE-849 contour, the coefficient of \(\Phi^r\) at
physical time \(j\) has \(r-1\) designated interior port times.
Declare their bounded halos dirty, pay a fixed factor at each,
and use the same three-strip transfer on all remaining hidden
runs. There are at most \(j^{r-1}\) ways to place the forced dates;
absorb this polynomial in a slightly larger exponential ratio.
Thus the same entry flatness on a fixed collar follows, and also
\(\operatorname{Tr}\Phi^r/d=O_r(N^{-1/2})\) with angular
derivatives. Use the inverse return identity to obtain the
unit-circle statements for negative powers.

Let \(\mathcal E_\lambda\) be the simple paired spectral projector
and \(c_q=\operatorname{Tr}(\mathcal E_\lambda C_q)\) for either
unilateral block. At zero marks and \(\sigma=0\) its value is
zero and its angular derivative is \(O_q(N^{-1/2})\).
For a derivative on the projector this follows from the one-side
null and the small opposite overlap. For a derivative on the
link, the unrestricted trace collapses by unitarity to the
derivative of a normalized fixed-power trace. In the expansion
of \(L_q\), a singleton return with time \(q\) can leave a
non-small coefficient of a trace derivative; it is again a
derivative of a normalized fixed-power trace. All other terms
retain a flat diagonal factor. The same calculation gives
\(c_{q,a}(0),c_{q,b}(0)=o(1)\) for the specified marks. For
\(I\), changing the mark equals an angular shift. For a fixed
literal torsion echo, differentiated forward or inverse
fixed-power return traces tend to zero in normalized trace:
truncate the flight length at a fixed cutoff, soften internal
projections, and apply the maintained fixed-graph trace cutoff.
Each resulting canonical graph has homology \(S^{\pm m}\ne I\);
the echo has identity homology. In a differentiated flight of
length \(j\) only one factor changes. At least one of the two
undisturbed hidden flanks has length at least \((j-3)/2\), so
the derivative of that coefficient in normalized Schatten two
is at most \(Cj\rho^{(j-3)/2}\). The other factors are contractions.
This summable bound gives uniform cutoff tails for each fixed
power. A general operator mark is not asserted to have the
normalized-trace cancellation.

Mark derivatives of the local blocks and projectors through
degree two have polylogarithmic bounds: the Schur inverse has
operator norm \(O(L)\) on the circle, and mark analyticity on
disks \(c/L^2\) gives the bounds. Unmarked clock derivatives
through degree two are bounded on the same real angular
neighborhood by collar flatness and Schur. For the leading
eigenvalue the first marked derivative at zero angles is
\(O(1)\), by the normalized Hilbert--Schmidt bound for the
return derivative and its unitarity. Uniformly for
\(|\sigma|\le N^{-1/4}\) it remains \(O(1)\), since the mixed
angular derivative is polylogarithmic.

Group fixed nonempty gaps into clusters separated by at least
\(R=C_D\log(2N)\) ordinary links. Split long \(B\) powers into
the leading eigenspace and its complementary powers. For
\(k\asymp N\) the discarded terms, after the fixed polynomial count
and up to two marked derivatives, are \(o(1)\); take \(C_D\)
large enough. Away from zero or in the region
\(|\sigma|>N^{-1/4}\), use at least one long run of length
\(\gg_D N\) and the uniform/Gaussian gap. For a cluster scalar
\(c=\operatorname{Tr}(\mathcal E_\lambda C_{\rm cluster})\)
at zero marks write \(P(\sigma)=N^{-1/2}|\sigma|+\sigma^2\).
Then \(c=O(L^{C_D}P(\sigma))\). In a composite cluster
the only derivative of the cluster matrix at zero contributing
to the scalar acts on the last async factor, whose effect
pairs with the small left overlap of the first async factor.
Projector differentiation has the same saving. Its first mark
derivatives are \(O(L^{C_D}N^{-1/2}+L^{C_D}|\sigma|)\).
For a singleton they are only \(o(1)+O(L^{C_D}|\sigma|)\).
The latter \(o(1)\) is never multiplied by a log count in a
critical term consisting solely of singleton clusters.
All second marked derivatives cost at most powers of \(L\).

For \(j\ge1\) clusters, the rooted placement count after sewing
and the normalization, including the sum over \(k\asymp N\),
is \(O(N^{j-2}L^{C_D})\); no logarithmic placement factor
is needed when all clusters are singletons. The leading trace
is \(\lambda^{k-O_D(L)}\prod_{i=1}^j c_i\).
The physical Fourier kernel gives, for fixed \(v\ge1\),
\[
 I_v=\int |W_N|e^{-ck\sigma^2}P(\sigma)^v\,d\sigma
       \le C_vN^{-v-1/2}L, \qquad I_0=O(1).
\]
An extra \(|\sigma|\) gains \(N^{-1/2}\) up to logarithms
(and at \(v=0\) costs \(O(L/N)\)).
Two marks on the long runs give \(O(k^2 I_j)\);
one on a cluster gives \(O(k I_{j-1})\);
two on distinct clusters give \(O(I_{j-2})\); and two on the
same cluster give \(O(L^{C_D}I_{j-1})\).
Only the singleton critical cases \(j=1\) in the one-cluster-
derivative term and \(j=2\) in the two-cluster-derivative term
lack a power of \(N\); precisely there the \(o(1)\) marked
scalar estimates apply without logarithmic loss. If a
critical differentiated cluster is composite it instead has
the \(N^{-1/2}\) power saving. Terms with a fixed congruence
mask split into finitely many aliases; the nonzero aliases
are exponentially negligible near their centers and have
only \(O(1/N)\) kernel on the zero-angle Gaussian window,
which is no worse than the bound above. This proves cancellation
for the exact sewn greedy counts.

## One-way Boolean sector

A periodic embedding is right greedy if each omitted site differs
from its preceding matched label. Starting with any embedding,
move a violating match forward to the last occurrence of its
own port label in the gap before the next match. This preserves
the embedding. If it does not stop, all its lift displacements
grow without bound. For two lifts the range of their displacements
is at most \(D\): along an arc their difference is the difference
of two sums of omitted gaps, each between 0 and \(D\).
Thus the first time that an advancing displacement exceeds
\(D\), all displacements are between 1 and \(2D\). When
\(k+D>2D\) there is a second embedding agreeing nowhere.
Two right-greedy embeddings sharing a matched vertex must
agree everywhere, by backward greedy induction. Thus
nonexistence or multiplicity of greedy embeddings yields two
with no common matches.

For such overlap, equality edges on the longer word form a
directed graph of in-/out-degree at most one with no loops;
the shorter colors are determined and at most
\((k+2D)/2\) longer color components remain.
Entrywise flatness and polynomially many placement choices give
a negligible total at \(k\asymp N\), including the two mark changes.
For small \(k\le cN\) use the marked outer-circle Parseval
bound and polynomial neighbor degree, as in the marked
near-match theorem. Root counts in the sewn sum can be obtained
by choosing a distinguished nonempty gap; for exactly \(r\)
nonempty gaps, divide \(k(k+D)\) rooted objects by \(r\).
There are \(O(k^{j-1}L^{C_D})\) relative placements of
the remaining clusters after anchoring. This is the placement
count in the signed synthesis and is valid even for periodic
rooted labels because embeddings remember their positions.
Thus the one-way Boolean union differs by a negligible
absolute overlap from the sewn greedy count.

## One deletion on each side

Choose greedy deletion separately in each word. If the skipped
symbol equals its predecessor, move the skip backward within
that equal run, replacing the lost match at the old predecessor
by the identical label. This terminates unless the word is
constant, an absolutely negligible exception. Place a seam
at the X-only gap if the deletions are on distinct gaps, or
at the unique joint gap if they coincide. Then rooted sewing
has precisely \((k+1)^2\) offsets for original length \(k+1\)
on each side and cancels the mark denominators. Distinct gaps
use the two unilateral kernels above.

For a joint gap, the two deleted labels must be different
(otherwise there is an exact rotation), and both must differ
from the preceding matched label. Before the predecessor
veto the local matrix is
\(P_\Delta Y Q_\Delta Y P_\Delta\); at the base it and its
first differentiated scalar vanish on account of the two null
boundaries. The removed terms where one skipped label equals
the predecessor contain a diagonal factor \(D(V)\), and a
term with both diagonal factors if the deleted labels coincide
before applying \(Q_\Delta\). Their operator norms and left
overlap are \(O(N^{-1/2})\), by flat fixed powers.
All row sums remain zero at equal angles, since summing the
common endpoint identifies the unequal deleted labels.
A derivative on a diagonal factor pairs with a row sum of
\(V\circ\bar V^2\) or its conjugate, equal to a flat diagonal;
a derivative elsewhere retains a small diagonal factor.
Thus this joint-gap kernel meets the same cluster scalar bounds.

Here one needs a stronger overlap estimate than the bare
flat-entry loss used for the one-way sector. If two embeddings
differ on \(s\) matched pairs, use the first to identify the two
words, leaving one free label on the second word. The other
embedding imposes equality constraints on the first word of
indegree and outdegree at most one, with no loops after removing
the common pairs and at most one edge lost to the unmatched
label. The equality rank is at least \((s-1)/2\).
Use \(2|b_Cb_{D'}|\le |b_C|^2+|b_{D'}|^2\), sum over at most
\(d\) free labels on the complementary word, and use unit-circle
Parseval. With \(M=|\Phi|^2\) stochastic and
\(\max M_{xy}\le C/N\), any equality rank \(R_0\) costs
\(d(C/N)^{R_0}\) on a cyclic word: drop its last edge, reveal
chronological labels, bound the incoming edge at every repeated
label by \(C/N\), and sum the remaining transition forest
from leaves to the root. For a mark, rotate the cyclic revelation
order to make the marked edge the closing edge; equality rank
is invariant under this rotation. Drop that edge and bound it by
a polylogarithm, summing over the \(k+1\) possible dates by Cauchy. The same argument applies
after exchanging the two words. Thus all pairs with any two
embeddings differing on more than a sufficiently large fixed
number \(R_1\) of matches have negligible absolute contribution,
against all the fixed polynomial choices of roots, deletions,
clock and marks. Fixed small \(k\) and the whole range
\(k\le cN\) instead use outer-circle Parseval and the polynomial
partner degree.

On the remaining pairs, two different greedy embeddings share
an aligned anchor. Cut there. In the resulting linearly indexed
words let \(a,b\) be the first and last mismatch. Any one+one
alignment slides its deleted endpoints across constant runs to
give one of two normalized orientations, deleting X at \(a\),
Y at \(b\), or the reverse. If both succeed for \(a<b\),
the two strings in this interval are opposite alternating words
with two distinct labels: the constraints are exactly
\(X_{i+1}=Y_i,\ Y_{i+1}=X_i\).
For \(a=b\) there is one substitution orientation.
Within an orientation the two deterministic greedy skips
are unique. An opposite pair of orientations differs on
\(b-a\) matches, hence its alternating bubble has bounded length.
There is a single dominant baseline lag for such a bounded
bubble: it accounts for at least \(k-R_1-O(1)\) matches of a
normalized embedding. Every alternative shares all but \(R_1\)
matches, so its nondominant lag occurs in one contiguous run
containing at most \(2R_1+O(1)\) positions, including the two
deleted positions. This arc contains the same nonempty baseline
mismatch set. All such arcs therefore lie within a fixed
distance of one of those mismatches, so all alternatives share
an aligned outer anchor. Within a normalized orientation the
deleted indices can slide only in the same constant runs, each
of which has a unique first cyclic site. This leaves at most
the two listed normalized orientations.
Conversely each bounded opposite alternating bubble gives the
two greedy choices; slides do not change their distinct matched
words at the common outside anchor. Thus subtract one copy of
this bounded local Boolean sector from the greedy count.
The finite cutoff for bubble length can be chosen larger than
\(4R_1+10\); spurious additional representations then belong
to the already negligible high-rank set.

Exact rotations cannot leak into this subtraction. If an
embedding shares an aligned vertex with an exact rotation,
linearize there so the full words coincide. Deleting sites
at different indices can work only within the same constant
run. The two greedy choices then skip the same first site of
that run; the unequal joint kernel excludes it. Without a
shared aligned vertex the equality rank against the true
rotation is already large, as in the preceding forest bound.

For completeness the bounded alternating correction itself
has signed subtotal \(o(1)\), not just small cardinality.
At its first/last mismatch insert \(Q_\Delta\), match throughout
the exterior, and on the interior require the simultaneous
swap of the two coordinates. The swap transfer is a contraction
with uniformly controlled differentiated entries (at each
input only the swapped output survives). Its bounded block
is of form \(P_\Delta Y Q_\Delta T_{\rm swap}^{\ell-1}
Q_\Delta Y P_\Delta\). The two boundary nulls give base scalar
and first scalar derivatives exactly zero. The same single-cluster
integral proves its contribution negligible. Anchor at the
unique first mismatch of the short arc and count the two
original root offsets as before. This completes the stated
two-sided Boolean sector.
