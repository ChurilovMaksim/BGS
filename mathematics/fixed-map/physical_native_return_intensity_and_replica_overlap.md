# Stronger paired gap and signed small-order overlaps

Registered scope: **BGS-TRACE-855**.

This note strengthens the independent overlap and compression steps in
the native Schur-logarithm proof. It does not evaluate the scalar
logarithm by itself. Retain the literal strength, uncut apertures,
flatness, and exact coefficient normalization of that proof.

## Third-return intensity and the common row budget

For each fixed length \(j\) in \(\{1,2,3\}\), let \(W_j\) be its
diagonal-image intensity. All cross terms between different
lengths, or different fixed images in \(A_2,A_3\), are
\(o_{\rm op}(1)\) after the smooth-mask limit. For distinct fixed
lengths their bare mixed derivatives are distinct; for two
images at the same length use the mixed-phase nondegeneracy
of TRACE-849 §4 (or its explicit low-length first variation).
The finite cutoffs and local, alias-safe TT* argument are those
of the native paired intensity proof. The angle pair appears
only as a scalar multiplier for each term. At the tiny fixed
strength the verified two-step diagonal lower bound is
\(W_2\ge(1/3-\delta_*)/N\). The direct law gives
\(W_1\ge(1-\delta_*)/N\) in the sense required for the
row budget (or subtract the corresponding rank-one direct
term, treating the tiny direct operator error separately).

The third-return bare two-interior saddle satisfies
\[
 6q_1=x+q_2,\qquad 6q_2=q_1+y+\ell,\qquad
 q_1=(6x+y+\ell)/35,\quad q_2=6q_1-x .
\]
There are 140 images; the 35 samples for \(q_1\) each occur
four times, and the two sampled grid origins can be treated
independently. A strip centered at \((j-3)/7\) has width
\(5/35\). Shrinking the strip by a margin small compared to
\(1/35\) leaves at least four consecutive residues from the
\(q_1\) grid in that strip, and the choice of four consecutive
residual positions relative to the center can be made the same
for the whole aperture. Likewise for the \(q_2\) grid. This
margin absorbs rounding, smoothing, and the fixed tiny
saddle displacement. For either hidden triple set
\[
 S_4=\{5(j-3)+i-2\bmod35:j\text{ is hidden},\ 0\le i<4\}.
\]
Thus it suffices to intersect \(S_4+s\) and
\(\{r:6r+a\in S_4+s'\}\).
After translating, the only dependence is on
\(a+6s-s'\bmod35\). In the (0,3,5) triple the 35 exact counts are
\[
4,3,4,3,4,6,4,3,4,3,4,4,5,4,5,6,3,3,4,3,5,5,4,4,
5,5,3,4,3,3,6,5,4,5,4 .
\]
Reflection gives the same extrema for (1,3,6).
At least twelve images survive both masks. The two-interior
bare Hessian determinant is \(35/16\); the comb plus Gaussian
prefactor has squared amplitude \(1/(140N)\). At fixed strength
the maintained exact amplitude and Hessian bounds change it
by only a tiny fixed relative error. Consequently the third-
return diagonal intensity satisfies \(W_3\ge(3/35-\delta_*)/N\)
entrywise, with a tiny fixed \(\delta_*\).

For each first diagonal branch intensity, subtract its entrywise
lower constant, in place of independently centering it at the
midpoint of its range. This preserves a nonnegative remainder.
For the direct intensity one may use the established pointwise
near-unit branch law; only its arbitrarily small error and
row/column bounds matter. These rank-one lower constants vanish
on the traceless compression \(P'\).
The remaining *joint* budget for the intensities of the two
nonnegative branch remainders plus the long-return Hadamard
term is at most \(1-p_N(1+1/3+3/35)+O(\delta_*)\) on every
good row and column. To see the bound at two angles, apply
Cauchy--Schwarz to the total row (or column) of the long-return
term, and keep the two positive branch remainders in the same
budget; they are independent of the angles. The \(o_{\rm op}(1)\)
cross error produces only \(o(d)\) exceptional rows/columns by
applying it to the constant vector. Since entries are \(O(1/N)\),
discarding exceptional coordinates costs \(o(1)\) in HS.
Schur's test now gives
\[
 \|P' YP'\|\le 1-p_N(1+1/3+3/35)+O(\delta_*)+o(1)
       =139/735+O(\delta_*)+o(1)<1/5 .
\]
Using only the first two diagonal intensities gives
\(1-p_N(1+1/3)+O(\delta_*)+o(1)=5/21+O(\delta_*)+o(1)\).
Both bounds are uniform at arbitrary paired angles. Inside the
marked core the \(O(L^2/N)\) perturbation leaves the strict bound.

## Signed intersections of bounded-order lag differences

We prove negligible signed overlap for every fixed
\(B/k\le\beta<1/2\) on \(k\asymp N\).
Fix a large integer \(Q_0\) with
\(2\beta+(1-\beta)/Q_0<1\). If two lags differ by a shift
of order \(q>Q_0\) in \(\mathbb Z/k\), their full equality graph
has bipartite cycles of length \(2q\). After at most \(2B\)
deletions the number of components is at most
\[
  k/q+2B(1-1/(2q))=2B+(k-B)/q.
\]
Use \(E=2k-c\) and cycle length at least \(2q\), or the
explicit cycle count before deletions. The component count
is bounded away from \(k\) by a positive fraction. Therefore
flatness times \(4^k\) choices gives an absolute negligible
error. If one lag has no mismatch at all use at most \(B\)
deletions instead of \(2B\); this controls the exclusion
of exact rotations for any fixed \(\beta<1/2\).

Discard these exceptional high-order pairs in absolutely
bounded sums. Let \(L_0=\operatorname{lcm}(2,\ldots,Q_0)\).
The differences of all admissible lags are now in the subgroup
annihilated by \(L_0\), so there are at most \(L_0\) such lags.
Use inclusion-exclusion over subsets of at most \(L_0\) of
the original lags with all pair differences of order at most
\(Q_0\). On the good set this is exactly the Boolean union.
On the discarded set it is bounded by a fixed polynomial in
\(k\), harmless against the preceding absolute loss.
It remains to show signed smallness of each nontrivial subset
intersection.

Fix such a subset and use one selected lag as the alignment
baseline. Let \(q'\) be the order of the difference of two
selected lags and let \(q\mid L_0\) be the subgroup order
generated by all the differences. With \(h=k/q\), group at
date \(i\bmod h\) the \(q\) replicas from each word at
\(i,i+h,\dots,i+(q-1)h\). Then all prescribed lag criteria
depend on the local equality partition of these \(2q\)
labels at the grouped dates. The transfer is the tensor
product of \(q\) copies of each of the two return matrices,
with the boundary permutation advancing the replica labels
simultaneously on both shores. There are at most
\(\operatorname{Bell}(2q)^h\) partition patterns, and the
total two-selected-lag defect over all dates is at most \(2B\).

At each grouped date consider the cycles of length \(2q'\)
generated by the two selected matchings. The partition
projector is dominated by the tensor product of its restricted
cycle partitions; the full matrix between two such pattern
projectors has norm at most the product of those cycle-local
norms. At the boundary the simultaneous shift simply permutes
these cycles and preserves the summed defects. For one cycle,
if \(t\) edges fail equality, the number of free blocks is
at most \(t\) when \(t>0\), and is one when \(t=0\).
For a time edge with \(t_i+t_{i+1}<2q'\), the restricted
norm is \(O_q(N^{-1/2})\). Usually this is the HS bound from
entries \(O_q(N^{-q'})\) and the two endpoint ranks. The
only exception to its rank count is one completely equal side
facing \(2q'-1\) blocks (one doubleton and the rest single).
Before exact inequality restrictions, rows indexed by the
common label have products of two factors sharing a column
and all other factors with independent columns. If \(R\)
is the entrywise product of the two factors in that doubleton,
the row Gram is
\((RR^\ast)\circ\prod_i (X_iX_i^\ast)\), with the product
entrywise. Positive Schur order and contraction give upper
bound \(\operatorname{diag}(RR^\ast)\le C_q/N\).
Additional inequalities only compress columns. Reverse the
transition by adjoint for the other orientation. Nondecaying
cycle transitions are still contractions.

Across all cycles and grouped edges, the sum of deficiencies
\(2q'-t_i-t_{i+1}\) is at least \(2k-4B\). Each positive
deficiency contributes at most \(2q'\), so at least
\((k-2B)/q'\) cycle transitions have the \(N^{-1/2}\)
saving. Trace dimension is at most \(d^{2q}\), and the
partition count is \(e^{O_\beta(k)}\). Thus every nontrivial
intersection is superexponentially small in the signed sum,
uniformly on the angular circles. There are only polynomially
many subsets for fixed \(Q_0\). For general marks, work on
the interior physical-clock radius and small complex discs
of the Schur-log proof: the transfers remain contractions
and flat entries persist, then mixed Cauchy costs at most
\(N^2\). The same estimate holds with a common port character.
Coefficient extraction and the physical time polynomial do
not undo the saving.

Combining this signed union with a paired compression bound
\(\kappa<1/5\) and the Schur-logarithm analysis permits every
fixed \(B/k<2/5\) on macroscopic port bands, in its established
unmarked and equal-occupation marked scopes. This is a true
union over cyclic lags, not an estimate of absolute overlaps
for bounded-order differences. Nothing here removes its
small-\(k\) partial-Hamming transition at a fixed absolute
linear cutoff, or determines the full signed trace.

## Two Schur parameters and the \(3/7\) macroscopic cutoff

A second direct bound is available for the doubled transfer
squared, since \(Y^2\) uses \(\Phi(e^{i(\theta+\sigma)})^2\)
and \(\overline{\Phi(e^{i\theta})^2}\). For fixed total physical
length, group the two flights by the unique interior port
time. On hard apertures the amplitude condition is exactly
one intermediate \(P_{\rm port}\) visit with \(Q_{\rm hidden}\)
at the other intervening times. On smoothing, use the sum
of the positive Bernoulli products for exactly one port visit;
it is at most one, and the same stationary phase belongs to
each contributing split at a given total length and image.
For distinct total lengths or distinct images the same
nondegenerate mixed-phase \(TT^\ast\) estimates apply; the
uncut summed entry tail is \(O(j\rho^j/\sqrt N)\), because
each split has both open endpoints. Equivalently, enforce
one designated internal port halo in each cyclic open path
and sum over its time. Soft-mask replacement at fixed
length is justified by the same prefix row/column telescope.

The earliest total length two has the same 24 images but
the intermediate mask is now the four port strips. At the
bare trajectory at least three of the six samples hit the
port strips, since each of the three complementary hidden
strips can contain at most one sample. The corresponding
bare diagonal \(W\) has entry at least \(1/(2N)\).
For rounding, perturbation and softening compare to this
BARE \(W\) in row/column Schur norm, rather than claiming
the lower bound pointwise at seams: each endpoint row or
column has only \(O((\varepsilon+\delta_*)N+1)\) affected
sites and entries \(O(N^{-1})\). Use the same joint
nonnegative row budget as above, this time subtracting
\(1/(2N)\) and bounding the remainder by paired Cauchy
from unitarity of \(\Phi^2\). This gives
\[
  \|P'Y^2P'\|\le 1-p_N/2+O(\delta_*)+o(1)=5/7+O(\delta_*)+o(1).
\]
The three-return budget also gives a rank-one approximation
\(\|PYP-a_0 ee^\ast\|\le\kappa\) for a scalar \(a_0\)
(the sum of the subtracted intensity constants).
Consequently both side blocks across the constant within
\(P\) have norms at most \(\kappa\). For \(Z=EYE\), the
compression \(P'Z^2P'\) differs from \(P'Y^2P'\) by at
most \(\kappa^2\).

Use independent fugacities \(v=z,\ w=zu\) in the complement
determinant. Eliminating \(Q\) gives the analytic contraction
\[
 {\cal B}(w)=P'ZP'+wP'ZQ(I-wQZQ)^{-1}QZP'.
\]
For \(j<k\), its exact coefficient is
\[
 [z^k u^j]\big[-\log\det(I-(vP'+wQ)Z)\big]
       =[w^j]\frac{\operatorname{Tr}{\cal B}(w)^{k-j}}{k-j}.
\]
The \(Q\) determinant only has coefficients with \(j=k\).
Thus the two base Schur bounds are
\[
 \|{\cal B}(0)\|\le\kappa,\qquad
 \|{\cal B}'(0)\|\le\kappa_2+2\kappa^2,\quad
 \kappa_2=5/7+O(\delta_*)+o(1).
\]
For any unit vectors \(x,y\), apply two scalar Schur steps to
\(f(w)=\langle x,{\cal B}(w)y\rangle\):
\(|f(0)|\le\kappa\) and its first Schur residual at zero has
modulus at most \(\eta=(\kappa_2+2\kappa^2)/(1-\kappa^2)<1\).
The disk Schwarz bounds yield the uniform envelope on \(|w|=r\),
\[
 \Lambda(r)=\frac{\kappa+r(\eta+r)/(1+\eta r)}
                   {1+\kappa r(\eta+r)/(1+\eta r)},\qquad
 \Lambda'(1)=\frac{2(1-\kappa)}{(1+\kappa)(1+\eta)}.
\]
Use Cauchy \(r^{-j}\Lambda(r)^{k-j}\) at fixed \(r<1\)
close enough to one. It is exponentially small for
\(j/k<\Lambda'(1)/(1+\Lambda'(1))\).
For instance rational slack \(\kappa=473/2500\) and
\(\kappa_2=893/1250\) gives \(\Lambda'(1)>3/4\),
so \(j/k\le3/7\) is strictly inside the range.
Neither normality nor a dimension-dependent eigenvalue
condition enters. Interior-clock marks and common port
characters retain the contraction and perturb the constants
by \(o(1)\). With the signed Boolean overlap theorem this
proves the macroscopic \(3/7\) ratio for the unfiltered unmarked
scalar Schur-log argument. It does not directly transfer to
arbitrary common port phases, since \((D_\xi\Phi)^2\) inserts an
extra interior phase; the next argument treats that scope.

## Phase-averaged second Schur parameter for equal occupations

The unfiltered estimate for \(\Phi^2\) must not be used after
adding common independent port phases. Instead let
\(\Phi_{\pm,\xi}=D_\xi\Phi_\pm\) with the same phases on
the two shores, and let \(Y_\xi\), \(Z_\xi=EY_\xi E\),
\({\cal B}_\xi\) be the preceding doubled operators.
All statements in this section are made before taking any
coefficient or mark derivative, on the bounded interior
physical-clock circles if marks are present.
The coincident block \(B_0=PY_\xi P=PY P\), and its
two off-diagonal blocks across \(e\) within \(P\), are
independent of \(\xi\).
The diagonal-to-diagonal block \(PY_\xi^2P\) has entry
\[
  \sum_{a,b}\xi_a\bar\xi_b\,
       \Phi_+(x,a)\Phi_+(a,y)
              \overline{\Phi_-(x,b)\Phi_-(b,y)} .
\]
Its mean is \(B_0^2\), from \(a=b\).
Consequently
\({\mathbb E}_\xi P'Z_\xi^2P'=(P'B_0P')^2\), and the
second analogue of the Schur parameter
\({\cal B}'_\xi(0)\) is precisely the centered chaos
\(P'[\sum_{a\ne b}\xi_a\bar\xi_b R_{ab}]P'\)
with \(R_{ab}\) as in the displayed expression.

Independently split the indices into two fair subsets
\(S,S^c\). Each \(a\ne b\) contributes to the split with
\(a\in S,b\in S^c\) with probability \(1/4\). Jensen for
the Schatten \(2p\)-norm to power \(2p\) thus reduces its
moment to the split sum times a constant depending on \(p\).
Condition on the phases in \(S^c\); the split is
\(\sum_{a\in S}\xi_a C_a\), where \(C_a\) is the
contraction \(\overline{\Phi_- D_{S^c}\Phi_-}\) multiplied
on the two sides by the diagonal column and row of
\(\Phi_+\) at \(a\).
Flatness gives \(\|C_a\|\le C/N\). In the trace of the
\(p\)-th power of the split Gram, only pairs of equal phase
multisets survive, at most \(d^p p!\) terms. The absolute
trace per term is at most \(d(C/N)^{2p}\). Therefore
\[
 {\mathbb E}_\xi\|{\cal B}'_\xi(0)\|^{2p}
       \le C_p d^{1-p}.
\]
Thus for each fixed point of the clock and mark integrations
the probability of exceeding a fixed small threshold is
smaller than any prescribed polynomial. No assertion
uniform over the phases or over a clock-angle net is needed.
Integrate in \(\xi\) first. On the rare bad phases the
complement log determinant has a crude bound polynomial
in \(d,N\): use the contraction and \(z,u\) circles
\(1-O(1/N)\) in its defining series and in the coefficient
tests. The probability bound with fixed sufficiently large
\(p\) absorbs all these weights. On the good phases use two
Schur steps, now with the second parameter as small as
desired and the first \(\kappa<1/3\).
Its radial derivative can be made strictly greater than
one, since \(2(1-\kappa)/(1+\kappa)>1\).
Hence all fixed \(B/k<1/2\) have exponential complementary
decay on the good phases. The scalar term is still controlled
in phase mean as before, and the signed replica overlaps
cover the same full range.

The conclusion is a true-union near-match estimate for the
exact equal-occupation sector for every fixed \(B/k<1/2\)
on macroscopic bands, with arbitrary bounded complex
operator marks. Without marks it holds there as well.
Subtraction only extends to unequal occupations where a
separate physical **unfiltered** bound is available;
the phase moment is not an unfiltered estimate.


## A larger unfiltered cutoff from the mixed third physical step

The third physical step in \(\Phi^2\) has exactly one port and
one hidden intermediate visit. Reuse the 35-residue
description of the three-step saddle. A translated \(S_4\)
lies inside the robust hidden residues; an independent
translate of
\[
  S_6=\{5(j-3)+i-3\bmod35:j\text{ is hidden},\ 0\le i<6\}
\]
contains all possible hidden residues, absorbing the tiny
fixed saddle displacement, soft width, and rounding. The
strip widths after these margins are strictly between four
and six grid spacings. In either hidden triple,
\[
 \max_a |\{r\in S_4:6r+a\in S_6\}|
 =\max_a |\{r\in S_6:6r+a\in S_4\}|=7 .
\]
This is a finite integer comparison over the 35 shifts.
Hence at least five residues are robust hidden on the first
intermediate visit and robust port on the second, and at
least five vice versa. The sets are disjoint. With four
images per residue and the established \(1/(140N)\) squared
amplitude, this gives a second low-flight diagonal intensity
\(W_{3,2}\ge(2/7-\delta_*)/N\). The two possible locations of
the intermediate port are one grouped amplitude with
positive masks and the same stationary phase; they do not
interfere negatively. The same row budget for \(\Phi^2\) now
subtracts both \(1/(2N)\) and \(2/(7N)\) and gives
\[
  \kappa_2\le 1-p_N(1/2+2/7)+O(\delta_*)+o(1)
      =27/49+O(\delta_*)+o(1).
\]
Using \(\kappa=19/100\), \(\kappa_2=69/125\) in the two scalar
Schur steps gives \(\eta=6242/9639\) and
\(\Lambda'(1)=1561518/1889839>9/11\). Thus the ratio
\(9/20\) is strictly inside the range. This bound is for the
original unfiltered sum with the physical identity marks;
the separate phase-averaged equal-occupation result above
continues to have its own range and its own mark scope.

## Sharpened native budgets at four and five physical steps

One can reach the same strict half-fraction limit for the
unfiltered physical sum without inserting port phases.
Use the bare interior recurrence \(q_{i+1}=6q_i-q_{i-1}\),
\(q_0=x\). For lengths four and five,
\[
 q_2=6q_1-x,\qquad q_3=35q_1-6x,\qquad q_4=204q_1-35x.
\]
At physical length \(j=4,5\), the \(q_1\) lattice has
\(M_j=b_j/4=204,1189\) samples repeated four times
in the exact \(b_j\)-image comb. (Here \(b_j\) is the
positive off-diagonal magnitude of \(L^j\), not a
marked trace.) The bare squared stationary amplitude per
image is \(1/(b_jN)\): the tridiagonal Hessian has
diagonal \(3/2\), off-diagonal \(-1/4\), and determinant
\(b_j/4^j\); combine this with the bare comb factor
\(|C_\hbar|^j/N\) and its Gaussian factor.
The maintained exact amplitude and Hessian estimates
perturb it by a tiny fixed relative error.

For a residue \(r\bmod M\) let
\(d_Q(r)=\min_{a\in Q}\operatorname{dist}_{14M}
                (14r-2(a-3)M,0)\), distance to the nearest
hidden strip center in units of \(1/(14M)\).
Use robust intervals inside or outside the rounded aperture,
discarding the \(\pm14\) band about \(d_Q=M\) at \(M=204\)
and the \(\pm8\) band at \(M=1189\).
After rounding each affine shift to the nearest residue,
the maximum residual displacement is \(1/(2M)\).
These margins absorb that displacement and all much smaller
kick, smoothing and lattice-edge effects. At length four
allow the two resulting shifts of \(6r,35r\) to range
independently over all residues mod \(M\).
At length five retain the exact affine relation: write the
residual of the \(q_1\)-grid origin as \(V/M\) and of the
\(q_2\)-grid origin as \(R/M\), \(|V|,|R|\le1/2\).
The \(q_2\) shift is \(a\); those of \(q_3,q_4\) are
\(6a+B,\ 35a+C\), respectively, with
\(B\) the nearest integer to \(6R-V\), and \(C\) the
nearest integer to \(35R-6V\). Thus
\(|B|\le4,\ |C|\le21,\ |C-6B|\le4\).
The finite scan over this explicit superset suffices.
Reflection gives the same minima for the other aperture.

The minimum robust sample counts for zero and exactly one
intermediate port visit are respectively \(6,37\) for
\(M=204\), and \(22,187\) for \(M=1189\). The replay
compares integer residue masks under each of the shifts
above; no dynamical or spectral floating-point computation
is involved. Fourfold image multiplicity converts these
counts to diagonal lower intensities
\[
  W_{4,1}\ge (6/204-\delta_*)/N,\quad
  W_{4,2}\ge (37/204-\delta_*)/N,\quad
  W_{5,1}\ge (22/1189-\delta_*)/N,\quad
  W_{5,2}\ge (187/1189-\delta_*)/N .
\]
The subscripts \(1,2\) denote the one-return transfer
\(\Phi\) or the two-return transfer \(\Phi^2\); the latter
has exactly one intermediate port. The other fixed
images and lengths separate in paired mixed phase as
before, and the soft-mask weights for schedules of a
fixed physical length are nonnegative contributions to
one grouped amplitude. The same row/column budget therefore
gives, with rational slack,
\(\kappa<81/500\) and \(\kappa_2<179/500\).
The two scalar Schur steps then have
\(\Lambda'(1)>1\), so the unfiltered physical subtotal
is \(o(1)\) for any fixed \(B/k<1/2\) in the
macroscopic band, the common cutoff being constant across
the tested interval. The equal-occupation extension with
arbitrary marks still uses the separate phase moment.
The all-port-count estimate remains of order \(N/\log N\)
as proved above; this sharpening alone does not close
the partial-Hamming short-port transition at a fixed
absolute linear cutoff.
