# Mixed-charge rank over the physical tower, including eight fresh independent readings per exponent digit

Companion to the single-level charge-rank proof (SHA256
178a8df0da32440adf78cb057b6769f3324124ccd242b157683f58d05b9def42).
Use its \(k,F,K,L,H_i,C_i,T_i\), now on a finite set \(S\) of distinct
tower levels \(N_i=41^{n_i}\) at their actual common physical coupling.
In particular \(K\) uses the single joint denominator-cleared basis of
the **scaled** frequencies \(N_i10^{-80}a_{ij}\), and \(L/K\) is the
product \(G=\prod_{i\in S}S_{N_i}\) in its independent block action,
by the evaluated splitting-field theorem TRACE-2050. The classes in
different blocks are not postulated to have independent exponent
fields. One nonresonant coordinate system from (2) of the companion
is used in each block, chosen separately (including either actual
phases or positive inverse-secular weights). Below all charges are
balanced in each block. Unbalanced **phase** charges can be made so
by integer scaling and the native algebraic determinants.

For a subset of levels \(A\subseteq S\), write
\[
 D_F(A)=\operatorname{trdeg}_{F}F(z_{ij}/z_{ij'}:i\in A,\ j,j').
\]
Here \(k\subseteq F\subseteq K\). For \(F=k\),
\[
 D_k(A)=\dim_{\mathbb Q}\operatorname{span}_{\mathbb Q}
       \{N_i10^{-80}(a_{ij}-a_{ij'}):i\in A,\ j,j'\}.                  \tag{1}
\]
Indeed the one-level scaled kick exponential field \(K_i\) has
transcendence degree \(d_i\) by Lindemann--Weierstrass. Its compositum
with the root field is finite over \(K_i\), since the secular coefficients
belong to \(K_i\). It is also algebraic (indeed finite) over the
projective root field, since that field already has degree of
transcendence \(d_i\) by TRACE-382, and the extension is finitely
generated. The common rotation causes no additional dimension, by
the algebraic determinant. These field-algebraicity relations survive
finite composita. The compositum of \(K_i\), \(i\in A\), has the
dimension on the right, by Lindemann--Weierstrass on a joint exponent
basis (different denominator clearings give the same algebraic closure).
Taking differences instead of the frequencies makes no difference
since each level is centered.

**Mixed rank test.** Take any finite family of readings
\(s_h=\prod_iY_i^{q_{hi}}\), so the rows \(q_h=(q_{hi})_{i\in S}\)
belong to the direct sum \(H=\bigoplus H_i\) of the rational centered
charge spaces after scalar extension. For any chosen \(m\) rows form
\(w=q_1\wedge\cdots\wedge q_m\). Decompose \(w\) by multidegree as
\(w=\sum_{\sum_i \kappa_i=m} w_\kappa\), with
\(w_\kappa\in\bigotimes_i\bigwedge^{\kappa_i}H_i\). Then these
\(m\) actual readings are algebraically independent over \(F\) iff
at least one such component obeys
\[
 w_\kappa\ne0,\qquad
 \sum_{i\in A}\kappa_i\le D_F(A)\quad\text{for every }A\subseteq S.       \tag{2}
\]
Their joint rank for any number of rows is determined by the largest
independent subfamily under (2). The projection test is rational:
in difference bases of the blocks it asks whether some \(m\)-by-\(m\)
charge minor using \(\kappa_i\) columns from each block is nonzero.
For non-mixed families having \(r_i\) linearly independent readings
in each block, all readings are algebraically independent iff
\(\sum_{i\in A}r_i\le D_F(A)\) for every \(A\). No independence of
different blocks' fields is assumed or inferred unless the rank tests
give it.

**Proof.** Let \(W_i\) be the \(L\)-span of the single-level logarithmic
differential images in \(\Omega_{L/F}^1\). Their sum over \(A\) has
dimension \(D_F(A)\), by the rational residue identity (4) of the
companion and separability. On the multidegree component the exterior
map is nonzero iff there exists a jointly independent selection of
\(\kappa_i\) vectors in each \(W_i\): the images from the \(F\)-spaces
\(H_i\) generate \(W_i\) over \(L\), so existence of arbitrary such
vectors gives a nonzero wedge term already on generators by expansion.
The selection condition is exactly the second part of (2). Here is an
elementary linear proof. Create \(\kappa_i\) slots with subspace \(W_i\).
The inequalities in (2) are equivalent to saying every set of slots has
a sum of subspaces of dimension at least its cardinality. Sufficiency is
by induction on the number of slots. If a nonempty proper subset is tight,
fill it recursively, quotient by its entire span, and apply the same
inequalities to the rest using unions with the tight subset. Otherwise
choose any nonzero vector in one slot; quotient by that vector and
delete that slot. Every nonempty set of remaining slots was a proper
set with at least one unit of slack, so its quotient satisfies the
required inequality. The one-slot case is immediate. Necessity follows
by dimension.

Every multidegree summand is irreducible over \(F\) under \(G\):
the tensor products of the antisymmetrizers in the companion (identity
on scalars for a degree-zero factor) have rank-one images, whose
representatives span the tensor product and form, up to orientation,
a single orbit. The same nondegenerate exterior bilinear-form argument
works on the tensor product. Distinct multidegrees can be separated
even inside the \(F\)-kernel of the whole exterior map. Indeed the
central sum of all transpositions in factor \(i\) acts on its
\(\kappa_i\)-th hook by the rational scalar
\(\frac{N_i(N_i-1)}2(1-2\kappa_i/(N_i-1))\).
The scalar assertion follows from absolute irreducibility (the same
antisymmetrizer proof over an algebraic closure) and the trace: one
transposition has one eigenvalue \(-1\) and \(N_i-2\) eigenvalues
\(+1\) on \(H_i\), so the normalized trace on its exterior power is
\(1-2\kappa_i/(N_i-1)\), including the exterior degree zero. These
scalars distinguish the degrees \(0,\ldots,N_i-1\). Products of
ordinary interpolation polynomials in the block central sums project
onto each multidegree, preserving the invariant \(F\)-kernel.
Consequently this kernel is the sum of precisely the components whose
selection inequalities fail, by nonvanishing/irreducibility on the
other components. The image of \(w\) is the wedge of the actual
\(d\log s_h\), proving (2).

**Explicit unconditional growing budgets at every literal level.**
There are \(8n\) *distinct fractional valuations* of selected genuine
scaled **generator gaps** at level \(n\), and the chosen sets are
disjoint over all \(n\). Consequently
\[
            D_k(A)\ \ge\ \sum_{i\in A} 8n_i .                          \tag{3}
\]
In particular, at every finite collection of levels, **any** \(8n_i\)
or fewer rationally independent balanced charge readings at each
level, of its chosen type, are jointly algebraically independent.
Within a single level this gives an explicit \(d_N\ge8n\). The
budgets are guaranteed floors, not asserted optimal. One can use
more whenever the actual inequalities (2) allow. More generally
for any fixed finite setup one can condition on \(h\) algebraically
independent symmetric measurements from its root fields; this can
reduce each \(D_F(A)\) by at most \(h\). Only the proven inequalities,
not statistically independent samples, are asserted.

For (3) use the actual joined gap valuations in TRACE-826 §§3.1–3.2 and
the normalization for true generator gaps in TRACE-1474, equation
(all-level-gap-1). With integers in the valuation disregarded and
\(e_n=40\cdot41^{n-1}\), the following numerators are realized:
\[
 \{2,3,\ldots,9\}\ \cup\
 \{41^j+m+1:1\le j\le n-1,\;m=8,9,\ldots,15\}.                       \tag{4}
\]
Each gives the fractional valuation numerator divided by \(e_n\).
In the first set, use two different residue classes for numerator 2,
and the two siblings at a base class of split order \(s=1,\ldots,7\)
for \(2+s\). The table of TRACE-826 lists all these orders. For the
second set choose a base branch of first derivative valuation \(m\)
(all eight occur in the same table), and two of its tile labels with
\(v_{41}(b-c)=j-1\), e.g. \(b=0,c=41^{j-1}\) in
\(\{0,\ldots,41^{n-1}-1\}\). The actual normalized gap then has
valuation \(41^j+m-1\); the conversion to a generator gap adds two.
This uses genuine joined roots, not the disconnected auxiliary tiles.
The factors \(N10^{-80}\) change the 41-adic valuations by integers.
There are \(8+8(n-1)\) distinct numerators, strictly between zero and
\(e_n\), none divisible by 41. The reduced denominator has 41-part
exactly \(41^{n-1}\), distinguishing every different level. After
multiplying by rational coefficients, valuations of the selected
nonzero terms still differ modulo integers. In any nonzero rational
linear combination a uniquely least valuation cannot cancel. This
gives the joint independent generator gaps and (3), which is converted
to arbitrary physical charge readouts by (2), **not** by identifying
the 41-adic sizes with a physical spacing.

Boundary: (1)–(4) are true finite-dimensional algebraic statements at the
literal deterministic spectra, with growing guaranteed ranks. They yield
neither microscopic separation in the physical complex embedding, nor
a uniform lower bound for a nonzero Laurent value, nor a positive/signed
trace asymptotic. The direct-product Galois theorem and the table of true
generator gap valuations are inherited inputs, not new results of this
companion.
