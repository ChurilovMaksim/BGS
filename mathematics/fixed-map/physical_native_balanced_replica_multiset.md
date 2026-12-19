# Balanced replica multisets and the twisted static pairing limit

Registered scope: **BGS-TRACE-856**.

Fix \(q\ge2\), let \(k=qh\asymp N\), and subtract a
chosen alignment as baseline. Two rooted port words are
viewed at grouped dates \(i\bmod h\) as
\((x_{i+jh},y_{i+jh})_{j\bmod q}\).
At each grouped date require that the \(q\) labels on the
two shores have exactly the same multiset, allowing
collisions. Select at least two distinct lags from the
subgroup \(h\mathbf Z/k\mathbf Z\). For each tested lag
require the original Hamming distance to be at most
\(B=\lfloor\beta k\rfloor\), with any fixed \(0<\beta<1\).
The signed physical-clock subtotal on this tested
intersection, at fixed \(k\) before rooting, is \(o(1)\),
uniformly on a fixed macroscopic \(k\)-band. This holds
with arbitrary norm-bounded complex marks in the two
physical traces, using the exact physical normalization.
This is a restricted partition family, not the entire
multi-lag intersection.

## Strict charts, collisions, and exact invariant lines

Write \(\mathcal Y=A^{\otimes q}\otimes\bar B^{\otimes q}\)
for the grouped return transfer, where \(A,B\) are the
two uncut returns at independent physical angles.
Let \(P_{\rm occ}\) impose the grouped exact multiset
condition. Its strict charts \(\pi\in S_q\) have all
\(q\) upper labels distinct, and the lower labels
ordered according to \(\pi\). Every other balanced
exact partition chart has rank \(O_q(d^{q-1})\).
The grouped time trace contains one wrap permutation:
advance all replica labels by the full \(q\)-cycle
\(\varrho\), on both shores simultaneously.

At equal physical angles and zero marks, put
\[
 e_\pi=d^{-q/2}\sum_{\mathbf x}
       |\mathbf x,\pi\mathbf x\rangle .
\]
These vectors belong to \(P_{\rm occ}\) and are exactly
fixed by \(\mathcal Y\) and its adjoint. Their Gram
entries are
\(d^{\#\mathrm{cycles}(\rho^{-1}\pi)-q}\).
Thus for fixed \(q\) they are independent for large \(N\),
and their span is \(O_q(d^{-1/2})\)-close to the span
of the strict-chart constant vectors. The wrap acts as
\(\pi\mapsto\varrho\pi\varrho^{-1}\) on this span.

The same-chart strict stay is the compression of
\(M_\sigma^{\otimes q}\), \(M_\sigma=A\circ\bar B\), to
distinct coordinate labels. Its leading eigenvalue is
\(\lambda_{M}^q+O_q(d^{-1})\) uniformly near zero
relative angle. Indeed the full product right and left
leading vectors have flat entries \(O_q(d^{-q/2})\)
by the flat one-pair block. Removing coincidences loses
norm \(O_q(d^{-1/2})\); the block from coincidences
to strict labels has HS norm \(O_q(d^{-1/2})\).
The resulting residual is \(O_q(d^{-1})\) and the
complementary spectral gap is fixed. The fast operator
norm is also separated after the bounded near-identity
Riesz alignment, as in the two-color proof.

Distinct strict charts have switching norm
\(O_q(d^{-1/2})\). Fix an output pair label whose two
input labels differ across the two permutations.
The two removed factors have product maximum \(C/d\);
the remaining input coordinates each occur at least once
and hence give an isometric source into the surviving
tensor coordinates. Apply the remaining contractions and
the strict output projection, then sum orthogonally
over the fixed output label. This gives the stated
norm. Strict-to-collision transitions have the same HS
bound by dimension count and flat \(O_q(d^{-q})\) entries,
whereas collision-to-collision transitions are
\(O_q(d^{-1})\).

In addition, a strict switch acting on a full constant
\(e_\pi\) in a different chart has norm at most
\(C_q|\sigma|/\sqrt d\). Its strict coordinates are
\(d^{-q/2}\) times a product of relative matrix entries
of \(R=AB^\ast\); at least one is off-diagonal with
independent arguments, so use normalized HS control
of \(R-I\). Removing its collision fragment changes
this by \(O_q(d^{-1})\), by the same dimension and
flat-entry sum. The Riesz vector changes by \(O(|\sigma|+1/d)\)
and the switch operator norm is \(O(d^{-1/2})\).
Thus all slow strict switches and strict slow--fast
switches have norm \(O_q(d^{-1}+|\sigma|/\sqrt d)\).
These estimates also hold on the interior marked
discs, with \(1/N\) added to \(|\sigma|\), as noted
below.

## A bounded signed occupation test

For each grouped equality pattern let \(f_\ell\) be
the integer number of its mismatched coordinates at
tested lag \(\ell\). Encode a characteristic test by
multiplying the pattern's step by
\(\exp(i\sum_\ell u_\ell f_\ell/h)\).
Every pattern projection commutes with the appropriate
diagonal test, and the wrap permutes within matching
count classes for the fixed tested translations.

An absolute matrix-of-block-norms majorant gives
uniform total variation of the signed coefficients.
Resolve each strict chart into its slow Riesz line
and its fast complement, and keep the finitely many
collision charts. Weight each collision coordinate
of this majorant by \(C_q/\sqrt d\) in a diagonal
similarity. Incoming slow-to-collision contributions
now cost \(O_q(d^{-1})\); outgoing collision rows can
be made strictly contracting by the fixed constant.
The fast-only majorant has row norm below one and
the slow rows are \(1+O_q(d^{-1})\), using the
one-pair Gaussian angular bound and completing the
square against \(|\sigma|/\sqrt d\). Trace paths
touching a slow rank-one line are bounded by the
product of block norms, with no extra multiplicity
for the cyclic rotation used to make that estimate.
All-fast paths are exponentially small even after
the polynomial ambient dimension. Away from the
small angular neighborhood the paired aperiodicity
gives a strict stay gap; the same block count gives
exponential loss. Thus the physical kernel tail
outside \(|N\sigma|\le R\) is \(O(1/R)\).

On bounded \(|N\sigma|\), paths with a strict-fast
excursion or consecutive collision visits have total
variation \(O(h/d^2)=o(1)\). A strict-fast passage
requires two \(O(d^{-1})\) effective entrances/exits,
and a repeated collision pays another \(O(d^{-1})\)
after the first weighted visit. The fast rows sum
geometrically. Each remaining direct permutation
switch or isolated collision excursion has scalar
weight at most \(C_q/d\). Consequently the total
variation of paths with more than \(J_0\) such rare
events is bounded by the tail of
\(C\sum_J(C_q h/d)^J/J!\).
This bound is used only to justify hard cutoffs;
the actual signed characteristic limit is simpler.

In the invariant span at the equal-angle base,
\[
 \langle e_\rho,\mathcal Y e_\pi\rangle
       = d^{-q}\prod_{\text{cycles of }\rho^{-1}\pi}
                                \operatorname{Tr}(R^{\ell}).
\]
For \(R=I+\Delta\) with \(\|\Delta\|_{2,d}=O(1/N)\),
the linear variation multiplies every Gram entry by
the same scalar \(q\,\operatorname{tr}_d\Delta\),
with error \(O(N^{-2})\) by trace Hölder. The
characteristic tilt acts diagonally on a strict
permutation chart, and differs from this action on
\(e_\pi\) only on its collision fraction
\(O(d^{-1/2})\), at amplitude \(O(1/h)\).
The offblocks from the invariant span to its fast
complement are \(O(L^C/N)\); their contributions
over \(h\) steps are \(O(hL^{2C}/N^2)=o(1)\).
Therefore the twisted characteristic is, up to \(o(1)\),
a bounded scalar (depending on the angles and marks)
times
\[
          \sum_{\pi:\,\pi\varrho=\varrho\pi}
                    \exp\!\left(i\sum_\ell u_\ell f_\ell(\pi)\right).
\]
This follows by powering the near-identity slow block
and then taking its trace with the wrap. The wrap has
a diagonal entry only on the permutations commuting
with the full cycle; these are precisely its cyclic
powers. A cyclic power matches all \(q\) labels for at most
one of the tested shifts and none for each other tested shift.
Because at least two distinct shifts are tested, none
of these static atoms passes the simultaneous hard
cutoff for \(\beta<1\).

For nonintegral \(q\beta\), to transfer from a continuous characteristic test to
the hard test, truncate the rare-event count first.
For a fixed finite event skeleton, excluding adjacent
event times costs \(O(1/h)\) of placements, and the
normalized ordered placements range over a time
simplex. The average of each \(f_\ell\) is a piecewise
affine function there; if it is constant, its value
is an integer (apart from \(O(J/h)\) collision dates)
and is separated from \(q\beta\).
Otherwise a thin tube about its boundary has small
volume. Hence the total **variation** at the narrow
hard boundary tends to zero as the tube width
decreases, uniformly in the angle and mark parameters.
This justifies the hard cutoff even for signed
coefficients. The angular Fourier kernel then gives
\(o(1)\) at each macroscopic \(k\).

## Physical normalization and bounded marks

At identity marks use \(w_2(t)=t^2w(t)\) with the
original \(k^{-2}\) rooted factor. A fixed subgroup
shape can be translated in \(O(k)\) ways, so summing a
uniform fixed-\(k\) \(o(1)\) over the macroscopic
\(k\)-band still gives \(o(1)\).
At arbitrary bounded marks use the interior physical
radius \(e^{-4/N}\) and complex discs \(1/N\); the
transfers remain contractions and their \(O(L^2/N)\)
operator perturbation preserves flatness. The normalized
HS change is \(O(1/N)\) by the Schur Schatten bound.
The first-order scalar calculation uses the relative
product \(R=A B^\ast\) with its analytic conjugate
argument, so it remains valid at complex marks.
For the angular majorant, the one-pair eigenvalue
changes by \(O(1/N)\) even though its whole matrix
perturbs by \(O(L^2/N)\): sandwich the perturbation
between the flat left and right vectors and use
normalized HS; the quadratic Riesz remainder is
\(o(1/N)\). This yields the same tail bound.
The mixed Cauchy cost \(N^2\) cancels the physical
\(N^{-2}\), and the compensated angular weight is
\(e^{8m/N}w(m/N)\) instead of \(w_2(m/N)\).
There is no assertion about arbitrary marked unbalanced
partition sectors.

Finally, any lag outside the tested subgroup that
matches a fixed positive fraction can be discarded
absolutely. Given the multiset match there is a
permutation \(\psi\) preserving the grouped index
modulo \(h\) that relates \(y\) to \(x\), with at most
\((q!)^h\) possibilities. An outside lag yields a
fixed-point-free one-word equality permutation as
in the two-copy argument; its rank loss beats this
exponential multiplicity and the flat two-copy bound.
Exact rotations inside the subgroup are negligible
when any other lag passes a positive cutoff, by
the same one-word rank count after substituting the
exact rotation. This is separate from the signed
balanced-sector estimate above. At no point do we
replace the physical trace by an independent port
phase model.

## Exact cancellation at integral grouped cutoff levels

The preceding characteristic argument deliberately avoided
threshold atoms. To handle \(q\beta\in\mathbf Z\) use the
first-order signed transitions explicitly, as in the direct
[S/C/Z argument](physical_native_half_turn_overlap_component.md).

Write \(e_\pi=s e_\pi^{\rm strict}+f_\pi\), with
\(s^2=(d)_q/d^q\) and \(f_\pi\) its collision fragment.
For distinct permutations, the full Gram overlap
\(G_{\rho\pi}=d^{\#\mathrm{cycles}(\rho^{-1}\pi)-q}\)
is supported on collisions in both pairing charts.
At equal angles the exact invariant vectors therefore
give the strict cross scalar
\[
 s^{-2}\big(-G_{\rho\pi}
          +\langle f_\rho,\mathcal Y f_\pi\rangle\big)
           =-G_{\rho\pi}+O(d^{-2}).
\]
Here each \(f\) has norm \(O(d^{-1/2})\) and the collision
block is \(O(d^{-1})\). At compact scaled angle, including
the arbitrary interior marks, the full Gram factor changes
by \(O(G_{\rho\pi}/N)\) and the collision/full mixed
terms by \(O(d^{-3/2})\) from normalized HS. Replacing
strict constants by the actual leading vectors changes
the cross scalar by \(O(d^{-1/2})O(L^C/N)=o(1/d)\).
Hence only transpositions have nonvanishing first-order
coupling, \(-1/d+o(1/d)\).

An isolated collision date with exactly \(q-1\) distinct
labels has one merged coordinate pair on each shore.
Its input and output slow vectors are the compatible
fragments \(P_\tau e_\pi\) and \(P_\tau e_\rho\), up to
\(o(d^{-1/2})\), since the extra collision-to-collision
term is \(O(d^{-3/2})\) and the same compact variations
are small. A transposition of two labels has exactly
one compatible such collision type, obtained by merging
those two labels. Its two-step bridge scalar is
\((d)_{q-1}/d^q+o(1/d)=1/d+o(1/d)\).
For a same-chart hold there are \(\binom q2\) possible
one-pair mergers; collisions of lower rank give only
\(O(d^{-2})\) bridges. The base strict stay is
\(1-\binom q2/d+O(d^{-2})\), with the bounded common
physical angular/mark scalar over the compact scaled
window. The same scalar can be factored out for the
different event durations.

Use the finite rare-event truncation from the absolute
block majorant above. Root in a strict chart; roots
at isolated collisions or fast excursions are negligible
by closure and the bounded rare count. For each fixed
ordered event list, pair the first true transposition
switch taken directly with the same switch taken by its
unique compatible isolated collision. They have opposite
first-order signs, and if a tested occupation varies
across the strict states, its threshold is a boundary
of zero volume in the ordered time simplex. The
duration change, one date versus two, displaces the
hard occupancy by only \(O(1)\) indices. If instead
that tested cost is constant \(r\) on the strict
states, the next stronger observation gives exact
preservation across the paired switch. A transposition
moves two distinct labels \(a,b\) at two lower
positions. If a target label for either of these
positions is in \(\{a,b\}\), the two orientations
have different match counts (one new match if
one target is in the pair, two if both are).
When the counts agree, neither target is in
\(\{a,b\}\); merging \(a,b\) adds no match, so the
compatible bridge cost is exactly \(r\).
Keep the same event start dates and replace a
direct flip followed by an ordinary strict stay
by a flip through one collision date. Adjacent
rare events or wrap conflicts have negligible
placement count at bounded rare order. This
width-two local replacement preserves every
constant tested cost exactly and changes a varying
cost by only a bounded number of defects, with
zero limiting boundary volume. In particular it
works at the stated floor-fixed integral cutoff.
A constant tested cost strictly above or below the
threshold has the same decision for both paths for
large \(h\) after truncating events. Finally without
a true switch the twisted trace requires its static
permutation to commute with the full replica cycle,
and at least one of the tested simultaneous cuts
then fails by a positive macroscopic margin. This
proves cancellation at every fixed \(\beta<1\),
not just the nonintegral values. It addresses only
the exact balanced replica multiset, and does not
remove the free spectator channels of the unbalanced
partitions.
