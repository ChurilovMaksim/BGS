# The fixed two-sided maximal-edit sector of native port returns

Registered scope: **BGS-TRACE-858**.

Use the original zero-character fixed-strength uncut return
and the physical-clock coefficients of the
[fixed asynchronous theorem](physical_native_fixed_asynchronous_surgery.md).
Fix nonnegative integers \(a,b\) with \(a+b>0\).
Let \(C,D\) have port lengths \(k+a,k+b\), and let \(L_{\rm cyc}\)
be the greatest cardinality of an indexed orientation-preserving
cyclic matching of those two words. Then
\[
 \frac1{N^2}\sum_m w(m/N)\sum_k\frac1{(k+a)(k+b)}
       \sum_{\substack{|C|=k+a,\ |D|=k+b\\L_{\rm cyc}(C,D)=k}}
          b_{C,m}(A)\overline{b_{D,m}(B')}
       =o(1).
\]
Here \(A,B'\) are the physical identity or fixed literal torsion
echoes; \(w\) is the canonical squared tent.
This is the actual Boolean class of maximum match size \(k\),
not a weighted count of all edit scripts. The statement includes
one-way deletion when one count is zero, but excludes \(a=b=0\),
where rotations need not cancel. There is no uniformity in
growing \(a+b\) and no assertion for unrestricted operator marks.

## Far pairs and greedy existence

Write \(D_0=a+b\). At every admissible size between \(k\) and
\(\min(k+a,k+b)\), two matchings with many different indexed
matches give many nontrivial equality edges as in the
[one-plus-two proof](physical_native_maximal_one_two_surgery.md).
In detail the two left domains omit at most \(2D_0\) positions
between them, so differing images on the common domain lose
only \(O(D_0)\) equations. The graph on right indices has
in- and out-degree at most one, no self-edge, and at least
half as much equality rank as nontrivial edges. Projecting
through the first matching loses at most \(D_0\) rank.
The stochastic forest estimate, applied after rotating a
marked edge to the closing edge, makes every configuration
with more than \(R\) differing pairs negligible for a fixed
sufficiently large \(R=R(a,b)\). There are only polynomially
many indexed cut choices, separately for both embeddings and
all allowed sizes, since the total edit count is fixed.
This absolute exceptional bound is applied before the
greedifications and before each bounded-weight correction.

Greedify a matching independently on both sides by moving a
violating matched slot forward within the following gap,
while preserving the common cyclic label list. If the
iteration does not stop, its nonnegative lift displacements
cannot remain bounded. Their spread on each side is at
most the number of skipped slots on that side. The first
displacement above that number would therefore move every
indexed match on that side by a positive bounded amount,
without wrapping, yielding a far configuration.
Thus all retained admissible pairs have a greedy matching
at each of their maximum sizes. Its own-side predecessor
rule is that no omitted label in a gap equals the preceding
matched label on that side. Additionally insist on
the opposite-skip veto (no omitted label in a gap occurs on
both sides of that gap). A maximum matching always obeys
that veto, because otherwise one can insert another matched
pair in its gap.

## Finite local Boolean corrections

Scan indexed greedy/vetoed references of size \(k\). Keep
all same-size greedy/vetoed alternatives \(\mathscr A\) and
all local gains \(\mathscr G\) described below. Write the
factor at this reference as
\[
 \left(\sum_{S\subseteq\mathscr A}\frac{(-1)^{|S|}}{|S|+1}\right)
 \left(\sum_{T\subseteq\mathscr G}(-1)^{|T|}\right).
 \tag{1}
\]
The first factor is \(1/(1+|\mathscr A|)\), and the second
is the indicator of no local gain. Both are finite local
tests of size bounded in terms of \(a,b,R\), as follows.

Compare two retained matchings between their consecutive
shared indexed anchors. A differing interval necessarily
has at least one **reference** omission on one side. If
not, the two full linear strings in this interval are
identical pointwise. Any fixed alternative common
subsequence, greedily matched backwards from the same
right anchor, then specifies the same relative chosen
indices in both strings. Any skipped pair would have
coincident labels in the same gap and violate the veto.
If there are no skipped pairs, both matchings coincide.
This argument applies even to nonmaximal references and
unequal local match counts. Thus all discrepancies are
bounded windows around the finitely many reference omissions.
On the rank-clean set the window lengths are \(O_{a,b}(R)\).
Enumerate each same-size alternative by its unique list
of such discrepancies, requiring total match-count change
zero and using the stated greed/veto conditions.

A local gain means a strictly richer matching between two
reference indexed anchors, greedy and vetoed within the
interval, with NO common indexed pair in its interior
relative to the reference. This minimality is essential:
it forbids adding a common suffix to a gain predicate.
There can be a global larger matching if and only if there
is a local gain. Indeed choose a largest greedy/vetoed
match in the larger case; it shares many indexed pairs
with the reference after the far exclusions.
At least one consecutive shared interval has positive
gain. A reference-saturated side could not gain matches,
so this interval contains omissions on both sides. The
converse is immediate by splicing a local gain at its
shared endpoints (a splice need only be an admissible
larger match). Enumerate these bounded minimal gain
predicates. Only the predicates for *selected* alternatives
and augmentors appear after expanding (1); no global
absence test is left in an analytic block.

Take the union of selected discrepancy/gain intervals in
reference coordinates. Each connected chain of overlapping
intervals has common outer anchors for the matched
subpaths it describes. At its right edge a rightmost
interval has no common interior pair with the reference.
The two actual predecessors of that right endpoint must
have different labels: if both were skipped this would
violate the opposite-skip veto; if just one were skipped
its label would equal the preceding matched label in the
same side, violating greediness; and if both were retained
their pair would be an earlier common indexed anchor.
The constraints in the connected block do not involve
the fixed right endpoint's label. Distinct connected
blocks can be composed along the common reference
matches in between. Any balanced nontrivial connected
block requires an off-diagonal cross equality.
Otherwise every matched pair in its participating
alignments has the same relative physical index on both
sides. An index present in one alignment and absent in
the other would then be skipped in both sides of the
other's same gap, contrary to its veto. Equal-index
identical matchings cannot give a nontrivial block.

Formula (1) now keeps only maximal pairs, and counts each
one once over all reference embeddings. Removing the
exceptional far set at intermediate stages affects the
weighted scan by only a fixed polynomial count times its
absolute bound. For rooting, distinguish one of the \(a\)
short-side omissions if \(a>0\) (otherwise a long-side
omission), averaging over that fixed number.
Use the preceding indexed match as cyclic reference;
if a decorated block contains it, rotate to the block's
known left-anchor offset. There are exactly
\((k+a)(k+b)\) original root lifts, regardless of periodic
labels, as their indices are included. This cancels the
displayed denominators without a further rotation factor.

## Analytic estimates for the finite blocks

Each correction component satisfies the local analytic
hypotheses proved in the one-plus-two theorem: two finite
paths, right endpoint not used in the constraints, opposite
predecessors there, and in the balanced nontrivial case
a required off-diagonal cross identification. All diagram
bounds there are for two fixed finite paths, not for edit
count one-plus-two specifically. In particular every
nontrivial equality surplus or non-peel cross pair gives the
left overlap and first clock derivative bounds, and the
first physical marked scalar is \(o(1)\). A same-side veto
always ties an omitted symbol to a cross-matched predecessor
or the left anchor, so it does not create an isolated
same-side doubleton when the finite constraints are expanded.

Undecorated gaps with unequal side lengths use the same
unbalanced path estimate. For a balanced elementary gap
with \(q_0\ge1\) omissions on each side, the two omitted
label lists are disjoint by the opposite-skip veto.
Without the preceding-\(x\) veto, both endpoint overlaps
vanish by contraction at the first and last differing
omitted labels. Restoring any preceding-\(x\) veto in the
finite expansion ties a class to the left anchor and gives
a surplus. The first marked scalar on a final physical
edge retains the opposite left null before this correction.
This covers balanced elementary gaps of any fixed size,
rather than only the one-plus-one kernel.

There are at most \(a+b\) nonempty gap groups before
merging neighbors within \(C\log N\). Decorated components
are already of bounded diameter; the placement estimates
for \(j\) separated clusters remain \(O(k^{j-1}L^C)\) after
distinguishing one omission, with no logarithmic placement
factor when all clusters are singletons. The previously
proved Gaussian paired-clock integral and its two marked
derivatives apply verbatim: the critical \(j=1,2\) terms
use small first marked scalars (a power saving if a
cluster is composite), the other terms have a power saving
from the physical Fourier kernel. Outer-circle Parseval
handles \(k\le cN\) against polynomial fixed-edit degree,
and there are no terms beyond \(\max(k+a,k+b)\le m\).
This gives the stated result, with no conclusion about
the macroscopically many-edit complement.
