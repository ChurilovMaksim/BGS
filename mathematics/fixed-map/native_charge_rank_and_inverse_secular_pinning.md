# The exact algebraic rank of arbitrary native spectral charge measurements, inverse-secular coordinates, and the canonical pin

This concerns the original zero-characteristic unitary, not a random matrix. Fix
\(N=41^n\), \(n\ge1\), and the literal \(U=e^{itA_N}M_N\),
\(t=N10^{-80}\). The single-level result also holds for any real nonzero
algebraic \(t\) on this tower. Let \(k=\overline{\mathbb Q}\subset\mathbb C\),
let \(z_1,\ldots,z_N\) be any labelling of the **actual** eigenvalues, and
\(P(X)=\prod_j(X-z_j)\). Put
\[
 d=d_N=\dim_{\mathbb Q}\operatorname{span}_{\mathbb Q}\{a_j-a_l:j,l\le N\},
 \qquad a_j=\hbox{the eigenvalues of the actual generator }A_N .
\]
This need not be assumed equal to \(N-1\). It tends to infinity:
\(d\ge\max(2,\log N/\log2529)\) by TRACE-382; the physical determinant
\(\xi=\prod z_j\) is algebraic. Below is a **relative** statement as well as a
numerical rank formula at the literal point. No measure of statistical
independence or approach to the Sine process is asserted.

## 1. Main assertions

An integer charge \(q=(q_j)\) has observable \(z^q=\prod_j z_j^{q_j}\).
For a finite family of charges let \(r\) be their rational linear rank
modulo the constant vector \(\mathbf1\). Then
\[
 \operatorname{trdeg}_{k} k(z^{q^{(h)}}:h)=\min(d,r).                 \tag{1}
\]
Thus any \(s\le d\) independent projective characters, even with extensive
support, arbitrarily high integer exponents and overlapping labels, are
jointly algebraically independent. No bounded-degree restriction. If
\(d<N-1\), the rank cutoff is exact even when the characters are
rationally independent to higher rank. Beyond the cutoff algebraic
dependence need not be a binomial or low-degree relation.

There is the **same rank law** for the true positive inverse-secular
probabilities
\[
 p_j=\frac{|P'(z_j)|^{-2}}{\sum_\ell |P'(z_\ell)|^{-2}} .
\]
Here charges are *balanced*, \(\sum_j q_j=0\), so use products of weight
ratios. Equivalently, for arbitrary integer charges use
\(\widehat p_j=p_j^N/\prod_i p_i\) and take rank modulo constants. More
generally take projective readings of
\[
 Y_j=z_j^a/P'(z_j)^b,\quad a,b\in\mathbb Z,\qquad
 a-b\ell\ne0\quad(0\le\ell\le N-2).                                  \tag{2}
\]
For all balanced charges the right side of (1) is unchanged. For example
with \(b=0,a=1\) these are the phase ratios. The statements for a given
list use **one** coordinate system \(Y\) on a level; they do not assert
that arbitrary mixtures of \(z\)- and \(p\)-measurements there are
algebraically independent. The usual probability normalization \(\sum p=1\)
is not a multiplicative gauge condition.

The actual canonical band energy \(V_N=N^{-2}\sum_{h\ge1}w(h/N)|\operatorname{Tr}U^h|^2\)
obeys, for any of the preceding coordinate systems and balanced readout
families \(\mathscr R\) of rank \(r\),
\[
 \operatorname{trdeg}_{k} k(V_N,\mathscr R)=1+\min(d-1,r).             \tag{3}
\]
In particular \(V_N\) is **transcendental over** \(k(\mathscr R)\) if
\(r<d\), and **algebraic over** \(k(\mathscr R)\) if \(r\ge d\).
The same holds for unrestricted spectral charges modulo constants. Thus
there is an exact threshold, in algebraic (not algorithmic or statistical)
information, at the distinguished physical pin itself. It is not a
claim that an arbitrary Borel readout needs \(d\) measurements or that a
relation is numerically stable or single-valued. In particular (3) does
**not** estimate \(V_N-8/3\).

More generally, let \(F\) be a subfield of the native exponential base field
\(K\) of TRACE-2050 containing \(k\); e.g. adjoin to \(k\) any chosen
symmetric rational measurements of the eigenvalues with nonzero
denominators. Set \(d_F=\operatorname{trdeg}_F F(z_i/z_j:i,j)\).
Then the right side in (1), with base changed to \(F\), is
\(\min(d_F,r)\) for every coordinate system above. For
\(F\subseteq k(z_1,\dots,z_N)\) the degree \(d_F\) is
\(d-\operatorname{trdeg}_k F\). This allows conditioning on a whole set of
symmetric scalar observations, not just one canonical energy.

## 2. A projective residue differential with explicitly fixed spectrum

The following finite identity is independent of the model and of the real
circle. For any distinct nonzero nodes \(z_i\) over characteristic zero,
put \(C_{\ell j}=z_j^\ell/P'(z_j)\) for \(0\le\ell\le N-2\). The
coefficient of \(X^{N-1}\) in Lagrange interpolation of \(X^\ell\) gives
\(C\mathbf1=0\). Its row rank is \(N-1\) by Vandermonde and its nonzero
column factors. Differentiating those identities with any derivation gives
\[
 C\, d\log Y=\operatorname{diag}(a-b\ell)_{\ell=0}^{N-2}\,
                    C\,d\log z.                                        \tag{4}
\]
Indeed \(\sum_j C_{\ell j}d\log P'(z_j)=
\ell\sum_j C_{\ell j}d\log z_j\). Here \(d\log u=du/u\);
no branch of a complex logarithm is involved.
The matrix \(C\) is an isomorphism from coordinate vectors modulo the
constant vector onto a space of dimension \(N-1\). On the ambient
configuration space the right logarithmic Jacobian on that quotient is
therefore conjugate to \(\operatorname{diag}(a-b\ell)\). Its determinant
is the signed product of those entries everywhere, and its corank is
exactly their number of zeros. The coordinate spaces on domain and image
use the same label and the same log-ratio chart, e.g. subtract row \(N\).
This also gives the **full eigenvalue list**, not only the absolute
Jacobian determinant at the clock or on the ordered positive chamber.
Equivalently (4) holds in Kähler differentials of any actual point over
any subfield of constants. In the nonresonant case,
\[
 \operatorname{span}_{L}\{d\log(Y_i/Y_j)\}_{ij}
 =\operatorname{span}_{L}\{d\log(z_i/z_j)\}_{ij}.                       \tag{5}
\]
Indeed the rows of \(C\) are a basis of the hyperplane of zero-sum rows,
and the diagonal in (4) is invertible. This proof survives arbitrarily
many algebraic dependencies of the actual nodes; it is not a passage
from a generic ambient Jacobian to an unverified special fiber.

For unit-circle nodes,
\[
 \overline{P'(z_j)}
  =(-1)^{N-1} P'(z_j)/\bigl(\xi z_j^{N-2}\bigr),\qquad
 |P'(z_j)|^{-2}=(-1)^{N-1}\xi\,z_j^{N-2}/P'(z_j)^2.                   \tag{6}
\]
Thus projective positive weights are precisely (2) for
\((a,b)=(N-2,2)\). The multipliers \(N-2-2\ell\) never vanish for odd
\(N\). For even \(N\) one vanishes; no even-dimensional nondegeneracy is
claimed. At resonance (4) describes the ambient differential exactly,
not the rank on every exceptional algebraic specialization. The boundary
between (2) and the resonant cases is sharp even on general simple
configurations. For example at \(a=0,b=1\), translating all nodes by the
same small additive constant leaves all residues fixed, a genuine
additional kernel modulo multiplicative scaling.

## 3. From permutation symmetry to ALL integer charge directions

Use TRACE-2050 on a single level (equivalently the full single-level
secular monodromy in TRACE-1743). Over
\(K=k(e^{it b_1},\dots,e^{it b_s})\) for a rationally independent
denominator-cleared basis of the true generator frequencies, the splitting
field \(L=K(z_1,\dots,z_N)\) has automorphism group \(S_N\) realizing
**every** permutation of the physical roots. The transfer to the evaluated
field, not just the symbolic family, is included in that input via
Lindemann--Weierstrass. For \(F=k\), TRACE-382 identifies \(d_F=d\)
without requiring a full-rank conjecture for the generator. Note the
distinct roles of \(F\) and \(K\): the automorphisms fix \(K\), but
differentiation is **over \(F\)**, not necessarily over \(K\). Indeed
all the physical coordinates are algebraic over \(K\).

Define \(H=\{q\in F^N:\sum q_j=0\}\) and
\[
 T:H\longrightarrow\Omega^1_{L/F},\qquad
 T(q)=\sum_j q_j d\log Y_j .
\]
Every permutation in \(S_N\) is \(F\)-linear on domain and codomain and
\(L\)-semilinear on the codomain. It commutes with \(T\): \(P\) is
symmetric and \(Y_j\) is equivariant. For \(m\ge1\), the induced map
\[
 T_m:\bigwedge\nolimits^m_F H\longrightarrow
             \bigwedge\nolimits^m_L\Omega^1_{L/F}                       \tag{7}
\]
is likewise \(F\)-linear and equivariant. The \(L\)-linear span of
\(T(H)\) has dimension \(d_F\) by (5) and the characteristic-zero
differential criterion: for a finite set of nonzero elements of a field
extension, the dimension over its ambient field of their logarithmic
differentials equals the transcendence degree they generate. To see the
criterion, select a transcendence basis from those elements and extend
it to one for the ambient field; its differentials remain free in the
separable algebraic extension. The other elements are separably algebraic
over the selected ones, so differentiating their minimal polynomials
gives the reverse inclusion. Thus \(T_m\ne0\) for every \(m\le d_F\):
some \(m\) of the standard difference vectors have independent images
over \(L\).

For completeness here is an elementary proof that \(\bigwedge^m H\)
is irreducible over \(F\) for \(1\le m\le N-1\) (the familiar hook
representation). For \(|I|=m+1\), \(i_0\in I\), set
\(v_I=\bigwedge_{i\in I\setminus i_0}(e_i-e_{i_0})\) in any orientation.
Antisymmetrization over permutations of \(I\) has image the line \(Fv_I\).
Indeed \(H\) is the sum of its standard difference space on \(I\), of
dimension \(m\), and a subspace fixed by those permutations. In a wedge
term involving \(j<m\) vectors from the former, embed that factor in
\(\bigwedge^j F^I\): a transposition of two coordinates neither of which
appears in any chosen coordinate wedge fixes that wedge. Its
antisymmetrization vanishes. The top exterior power of the difference
space is the sign line as asserted. This antisymmetrizer is self-adjoint
for the standard nondegenerate exterior bilinear form over \(F\)
(the form on \(H\) is nondegenerate in characteristic zero).
The vectors \(v_I\) with \(i_0=N\) already span all wedges. Hence some
antisymmetrizer acts nontrivially on every nonzero vector, and the orbit
of its image line spans the full space. This proves irreducibility.
It follows that the **\(F\)-kernel** of (7) is zero for every \(m\le d_F\).
This is not injectivity after scalar extension to \(L\); the latter is
usually false and is not needed.

For \(m\le d_F\) rationally independent balanced charges give a nonzero
exterior vector over \(F\) (integer rank is unchanged on extension
from \(\mathbb Q\)). Its image in (7) is exactly the wedge of
\(d\log(Y^{q^{(h)}})\). They are therefore algebraically independent
over \(F\). Taking a maximal independent charge subsystem gives the
lower bound \(\min(d_F,r)\); the upper bounds follow from the full
span (5) and from clearing denominators in rational charge dependences.
An arbitrary spectral charge \(q\) can be replaced by the balanced
\(Nq-(\sum_j q_j)\mathbf1\) without changing transcendence degree:
its observable is \((z^q)^N/\xi^{\sum q_j}\). This proves (1) and the
relative theorem. The same replacement is built into \(\widehat p\).

For the canonical \(V_N\), TRACE-1474, “All-level algebraic independence
of the complete canonical energies” (also the one-level case of
TRACE-1295), proves transcendence over \(k\) of the actual finite
nonzero positive-clock aggregate: here every weight and normalization
is rational and the largest positively weighted clock has nonzero
coefficient. On the unit circle \(|\operatorname{Tr}U^h|^2
=(\sum z_j^h)(\sum z_j^{-h})\), so \(V_N\in k(z_j)\cap K\);
it is not independent of the *entire* algebraic spectral field.
Now use \(F=k(V_N)\) and the tower rule to get (3). There is no
limiting-value inference from transcendence at every \(N\).

## 4. Further fixed-point consequences

* **Sparse polynomial uncertainty.** A nonzero algebraic Laurent
  superposition of phase characters whose exponent support has
  *affine* rank at most \(d\) modulo constants cannot vanish at the
  actual pin after collecting all identical characters using
  \(\prod z_i=\xi\). This includes any at most \(d+1\) surviving
  monomials, and arbitrarily many supported on any such rank plane.
  Factor one monomial, choose an integer basis of the difference
  lattice modulo the determinant character, and (1) gives independent
  torus coordinates; finite-index lattice refinements do not affect
  independence. The identical statement applies to balanced positive
  weight-ratio characters with its ordinary zero-sum lattice.
* **Any labelled weights.** The actual \(p_i\) permute under the
  full Galois group by (6), without assuming arbitrary automorphisms
  commute with complex conjugation. All are distinct, since \(p_i/p_j\)
  is transcendental over \(k\) for \(i\ne j\). Hence for every subset
  \(J\), \(K(p_j:j\in J)=K(z_j:j\in J)\) inside \(L\):
  both stabilizers are exactly the pointwise stabilizer of \(J\).
  The degree is \(N!/(N-|J|)!\). Over \(k\) the rank of the
  *ordinary subset of probabilities* is precisely
  \(\min(d,|J|)\): all \(p\) together have rank \(d\) by (5);
  some \(d\)-subset is independent, and permutation transitivity
  takes any of its subfamilies to any other subset of that size.
  This last conclusion also holds over the symmetric conditioning
  field \(F\), with \(d_F\), because the normalized \(p\) and all their
  ratios generate the same field over \(F\).
* **All relative charge-field degrees over \(K\).** For a balanced
  charge array of a single type \(Y\) in (2), its values under two
  vertex permutations coincide iff the two permutations give
  exactly the same exponent array. Indeed their difference is a
  nonzero balanced charge if they differ; (1) gives transcendence,
  in particular it cannot evaluate to one. Thus over \(K\) the field
  from any finite tuple of such readouts has degree
  \(N!/\prod_c m_c!\), where \(m_c\) are multiplicities of identical
  columns (joint charge signatures of the labelled sites). Degree
  over \(K\) and transcendence over \(k\) are different conclusions;
  neither supplies a uniform lower bound on near-equality.

## 5. Boundaries, provenance and relation to prior research

TRACE-382 already proves the **total** arithmetic rank of all phase ratios
at general odd native dimensions, and full algebraic freedom at certified
small dimensions. TRACE-1005/2217 give all-charge *multiplicative*
nonresonance; TRACE-1743/2050 give the actual full symmetric Galois
action and charge orbit sizes. TRACE-2071/2072 give the odd positive
inverse-secular diffeomorphism and a constant real log-Jacobian
determinant. TRACE-2236/2238 prove different arbitrary-date full-spark
and confluent interpolation statements on the literal roots; those can
handle special structured expressions beyond the affine-rank cutoff
here and are not superseded. The new conclusions here use the
full **constant-field exterior-power** symmetry to pass to arbitrary
charge matrices, to the actual positive weights and more general
meromorphic residue powers, with the exact relative algebraic readout
threshold for the canonical physical energy. Complex rational-form
residues and exterior powers of the standard symmetric-group module
are classical; no priority is claimed for these isolated ingredients.
Equation (4) concerns the multiplicative projective configuration, not
a global covering-count assertion for the classical isoresidual map.

The algebraic pin readout result does not give any upper or lower numerical
size for the missing signed primitive complement, fixed-\(N\) condition
numbers, a projective equidistribution rate, or \(V_N\to8/3\). A
nonnative family of almost-clock configurations with generic determinant-one
labels can satisfy even the maximal-rank version of (1) at every dimension
while being arbitrarily close to the clock in microscopic scale; this is a
boundary illustration, not a physical counterexample. Rigorously, outside
countably many nonzero Laurent-polynomial zero sets, generic
determinant-fixed coordinates in any open real torus neighborhood are
algebraically independent up to the determinant relation. Arbitrarily
shrinking such neighborhoods suffices.
