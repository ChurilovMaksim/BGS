# Maximal one-plus-two deletion sector of the native return sum

Registered scope: **BGS-TRACE-854**.

Use the original zero-character fixed-strength \(U_N\), its exact
uncut port return, and the weighted physical-clock notation of
[fixed asynchronous return edits](physical_native_fixed_asynchronous_surgery.md).
For rooted \(C,D\) of lengths \(k,k+1\), let \(L_{\rm cyc}\) be the
maximum size of an indexed orientation-preserving match considered
on the two cyclic words. For the canonical squared tent, the exact
signed subtotal
\[
 N^{-2}\sum_m w(m/N)\sum_k \frac1{k(k+1)}
   \sum_{\substack{|C|=k,\ |D|=k+1\\L_{\rm cyc}(C,D)=k-1}}
                 b_{C,m}(A)\overline{b_{D,m}(B')}
\]
is \(o(1)\). Here \(A,B'\) are the physical identity or fixed
literal torsion echoes, as in the one-way theorem. This is the
true Boolean sector, not a count of alignments. It does not assert
a general arbitrary-mark result or cancel the larger unmatched
sector. The reversed length order follows by conjugation.

## 1. Localization and exact multiplicity

Call an embedding of \(k-1\) port pairs a minor, and one of \(k\)
pairs full. Compare two near or full embeddings on their common
short-domain indices. Each different image relates two labels of
the longer word, giving an equality graph of in-/out-degree at
most one and no loops; an equality rank at least \((r-2)/2\)
survives if \(r\) images differ. Projecting through the first
embedding can lose at most two free longer-word labels. Exactly
as in the one-plus-one forest argument, discard all pairs
having any two admissible minors, a minor and a full embedding,
or two full embeddings differing in more than a sufficiently
large fixed \(R\) pairs. Cauchy, cyclic rotation of the marked
edge to the closing edge, stochastic forest summation and
polynomial degree for fixed edits make all such contributions
\(o(1)\) even after multiplying by any fixed polynomial count of
alternatives. This step precedes every greedification.

Make each deletion right greedy: no skipped site equals its
preceding matched label on its own side. Greedify either side
by forward moves with the common label sequence fixed. On lifts
all displacements are monotone and their oscillation is bounded
by the number of skipped sites on that side. The first
displacement above that bound would give a far competing
embedding, already discarded. Thus a right-greedy minor exists
on a retained pair. A right-greedy full embedding, when present,
is unique by backward induction from any shared matched pair.

In the minor scan require additionally that the skipped labels
on opposite sides of the same gap differ. A maximal minor
always satisfies this condition; otherwise augment it by one
pair. If two greedy maximal minors are compared between
consecutive common indexed anchors, their local matched counts
must agree, since one could splice the richer segment into the
other and increase the total cardinality otherwise. If one
interval had no reference omissions on one side, that side
would have a fixed full substring and the other side would be
fixed by backward greedy induction. Thus each genuine
difference interval contains the unique short-word omitted
site and at least one longer-word omission. There is only one
such interval, and its length is bounded in terms of \(R\).
For a reference with \(n\) valid minor embeddings use the
finite local identity
\[
  \frac1n=\sum_{S\subseteq\{\text{other local alternatives}\}}
                           \frac{(-1)^{|S|}}{|S|+1}.
\]
On a true maximal pair this weights the reference scan exactly
once. For a nonempty \(S\) all selected discrepancy intervals
contain the sole short omission; combine them into one bounded
decorated block with common outer anchors. At its right end
the immediate predecessors in the two physical strings have
different labels: equal predecessors would either be both
matched and give an earlier common indexed pair, both skipped
and violate the same-gap veto, or singly skipped and violate
predecessor greediness. The block predicates depend on
predecessors and internal labels, not the fixed right endpoint.

A scanned nonmaximal pair can be removed with one more bounded
type of subtraction, not a global label veto. Compare its
minor to its unique full greedy embedding from a shared
indexed match backward. They agree until the sole discarded
short site \(u\); let \(r\) be its short predecessor and \(y\)
its short successor. To differ on the previous match of \(r\),
the full extra longer label must lie after the full match of
\(u\) and before \(y\), and equal \(r\ne u\). Indeed the full
match of \(u\) has value \(u\ne r\), while a preexisting longer
extra before it could not change the last backward choice
without contradicting full greediness. If the previous
match does not change, the two copies omit \(u\) in the same
gap and fail the same-gap veto. Thus the index \(u\) is uniquely
determined for a scanned full pair. Two minor greedies with
the same omitted short site and a shared indexed pair have the
same remaining short string and coincide by backward
induction. There is at most one surviving minor, so no
nonempty multiplicity terms occur on a full pair.

The changed backwards matches need not consist of a constant
run. Instead choose the nearest common indexed anchor \(x\)
before the entire discrepancy, retaining \(y\) on the right.
This bounded interval contains the longer extra, as otherwise
the full embedding gives equal linear strings and the two
greedy deletions have to skip the same first site of a constant
run, violating the same-gap veto. Enumerate the finitely many
actual local patterns, with their full and minor constraints,
rather than only a simple alternating-run pattern. In the
coordinates of the full match the two local chains differ
by the one additional longer \(r\) between \(u,y\):
\[
 \sum \chi_{\rm pattern}\,
       \left|\prod_{\text{common links before }u}
                       \Phi(x_i,x_{i+1})\right|^2
       \Phi(u,y)\overline{\Phi(u,r)\Phi(r,y)}
\]
at the equal-angle base, with marks and two angles kept on the
appropriate sides before specialization. The predicate is
independent of \(y\), and the class \(r\) has at least three
occurrences or is anchored to \(x\) with surplus repeats.
This is the exact finite correction for falsely scanned full
pairs. It has no assumption on propagation inside the block.

For original references distinguish the matched pair just
preceding the sole short omission; for a decorated block one
can equivalently distinguish its unique chosen left anchor.
Choosing both original root indices gives exactly \(k(k+1)\)
offsets, even for periodic labels, as the embedding remembers
the indices. This cancels the denominators in the rooted
expansion. The bounded pattern code also records the offset
to the distinguished short omission. No cyclic overcount
remains.

## 2. Bounded decorations preserve the gap estimates

For completeness the following verifies the analytic input
needed for the weighted true-maximal correction. A decorated
block \(H\) consists of two fixed finite paths from \(x\) to \(y\)
with match and veto constraints independent of \(y\), and its
immediate predecessors at \(y\) differ. Exactly \(He=0\) at
equal angles and zero marks by summing \(y\) by unitarity.
Original unilateral and elementary joint one-plus-one gaps are
covered by the fixed-asynchronous proof. The elementary joint
one-plus-two gap fits the present endpoint-null and unequal-length
diagram argument, since all opposite omissions in it differ.

For each genuine decorated term expand the finite vetoes into
equality partitions and collapse each free singleton internal
site into a fixed return power, which has flat entries and
flat angular derivatives. If there are \(s\) free repeated
classes and surplus \(h\) (internal repeats of the left
anchored class, and multiplicities beyond two of free classes),
the collapsed paths have \(2+2s+h\) edges. With \(h\ge1\)
this gives \(\|H\|_{\max}=O(N^{-1-h/2})\) and hence
\(\|e^\ast H\|=O(N^{-1/2})\). If \(h=0\), each free pair
class is cross: required matches are cross, and a same-side
greedy veto only ties an omitted symbol to an already
cross-matched predecessor or the left anchor. Peel a common
paired class reached at equal depths in both paths via the
stochastic prefix \(|\Phi^a|^2\); it does not change the
left overlap. At the first non-peel step contract the common
left endpoint. Unequal depths produce an additional flat
\(\Phi^\Delta\), and equal depths with different classes
collapse or anchor a free class, giving at least the
\(N^{-1/2}\) gain. Unequal local path lengths prevent complete
equal-depth peeling. In a balanced genuine intersection
some required cross pair is off-diagonal in the local
physical order: if both alignments paired only identical
local indices, different simultaneous skips would match
a pair the other alignment forbids by its same-gap veto.
Thus it cannot peel completely. The falsely scanned full
correction already has strict surplus.

The first scalar derivative only needs terms differentiating
a final physical edge of either path. For earlier derivatives
the matching unitarity sum over \(y\) still gives zero.
After this rejection, expand the vetoes as above. A normalized
HS bound suffices at the differentiated edge, since its right
endpoint \(y\) is independent of every constraint. The
surplus and first non-peel estimates persist; if a delta
identification makes the marked factor diagonal, its extra
free-label saving is \(N^{-1}\), which pays the possible
\(N^{1/2}\) loss there. If both residual chains go straight to
\(y\), the left contraction yields the normalized fixed-power
trace \(\operatorname{tr}_d(\Phi^{\Delta-1}\dot\Phi)\),
\(\Delta\ne0\). Its angular derivative is small by fixed-power
flatness, and its identity/fixed-echo marked derivative is
\(o(1)\) by the fixed-graph proof. For negative \(\Delta=-q\)
use
\(\dot\Phi_{A^\ast}^{\,\ast}=-\Phi^\ast\dot\Phi_A\Phi^\ast\),
so this trace is the negative conjugate of the corresponding
positive-power derivative with the adjoint mark. This avoids
asserting unbalanced time in an unexpanded inverse chain.

For the bounded mixed derivatives, a marked loop consumes
one surplus unit, and two marked loops on the same class
consume two units (one mark in each copy). For any remaining
one or two differentiated edges use their operator/row/column
HS estimates in the Schur row/column sum; leaf summation
gains \(N^{-1/2}\) per edge relative to the trivial sum.
If both edges are parallel, Cauchy--Schwarz on the same
endpoint gains \(N^{-1}\) jointly. Thus the bounded block
norms and their mixed derivatives are at most polylogarithmic.
In particular \(e^\ast H\) and its first angular scalar have
the \(N^{-1/2}\) gain, and each first physical marked scalar
has \(o(1)\). There is no unrestricted operator-mark
trace-cancellation premise.

The fixed asynchronous cluster integral now applies:
each bounded decoration is one local kernel, with at most
one other remote lower gap; uncorrected references have at
most three gaps. Long paired intervals use the simple
Gaussian scalar and the strict complementary gap. The
polylogarithmic placement factors only occur in composite
clusters, which have a power saving on the first marked
derivative. The critical terms with only singleton clusters
have no such placement factor and use the exact \(o(1)\)
marked scalar. The outer-circle radial Parseval step
covers \(k\le cN\) against the polynomial fixed-edit degree,
including the bounded local comparisons. At a fixed outer radius
\(r_0>1\) take the hidden resolvent power-split exponent
\(\gamma=\log r_0/(2|\log\rho|)<1/4\); analytic marks of
radius \(1/N\) retain outer flatness, and Cauchy plus Parseval yields
\(\operatorname{poly}(N)C^k r_0^{-2m}\). There are no terms
with \(k+1>m\). This proves the claimed signed subtotal.
