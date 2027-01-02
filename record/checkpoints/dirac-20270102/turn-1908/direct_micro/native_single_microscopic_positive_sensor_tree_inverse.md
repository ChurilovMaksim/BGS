# A single actual positive microscopic crowd detector separates every Floquet eigenspace and has exact intrinsic information rank

**Finite, at the literal point.** Fix any level \(N=41^n\), \(n\ge1\), the actual
zero-character \(U=e^{itA}M\), \(t=N10^{-80}\), and eigenvalues \(z_1,\ldots,z_N\).
Write \(k=\overline{\mathbb Q}\), \(d=\dim_{\mathbb Q}\operatorname{span}\{a_i-a_j\}\),
where \(a_i\) are the true kick-generator eigenvalues. Choose any real algebraic \(a>0\);
it is not necessary to tune the height or vary it after making the observation. On the full
physical pair space put
\[
 S=I-\Re(U\otimes\bar U),\quad
 R=\left[I+a\operatorname{Tr}_2(I+\tfrac12 a^2N^2 S)^{-1}\right]^{-1}.
\]
The partial trace is unnormalized. All the assertions below also hold with an algebraic phase
\(|\eta|=1\) multiplying the pair unitary inside Re (e.g. any rational offset in unfolded units),
except that the centered contrast assertion in §3 has the stated resonance exclusion.

1. **Every positive label response is simple.** \(R\) has exactly the same individual
spectral projectors as \(U\); its full physical commutant equals that of \(U\). Write \(r_i\)
for its true eigenvalue at label \(i\). For any \(s\) distinct labels,
\[
  \operatorname{trdeg}_k k(r_{i_1},\ldots,r_{i_s})=\min(s,d).
\]
Any \(d\) such real readings consequently determine the full actual projective spectral
field and kick-phase field up to finite algebraic ambiguity. No other shift, delay,
independent mark, determinant measurement or noise is used. Even the *unordered* complete
spectrum of \(R\), i.e. its single finite characteristic polynomial, generates a field of
trdeg \(d\). Over the known kick exponential field \(K\), each individual \(r_i\) generates
**exactly** \(K(z_i)\); the corresponding compositum for a subset of size \(s\) has degree
\(N!/(N-s)!\) over \(K\).

2. **All erased charts.** At the literal eigenangles, treating the angles locally as
independent up to rotation, *every* \((N-1)\times(N-1)\) minor of the log-node-to-response
Jacobian is nonzero: one may omit any readout and independently fix any one input angle.
This statement concerns the differential of the analytic map on the full phase torus
*at the actual member*, not just its dimension-\(d\) kick locus. There is a local real
analytic inverse in each such chart. The global algebraic ambiguity is finite at the
field level above; global real-sheet uniqueness is not asserted.

3. **Without absolute calibration, at zero offset** (more generally
\(\sum_{h=0}^{N-1}(-\eta^{-2})^h\ne0\)). For any rank-\(s\) balanced rational contrast
rows \(q\cdot\mathbf1=0\), the readings \(q\cdot r\) have joint trdeg exactly
\(\min(s,d)\). The same holds for multiplicative integer contrasts \(r^q\), as a
separate readout. Both the uncalibrated contrast and the uncentered subset theorem
hold relative to **any** \(k\subset F\subset K\), replacing \(d\) by
\(d_F=\operatorname{trdeg}_F F(z_i/z_j:i,j)\). In particular conditioning on the
canonical \(V_N\) lowers the intrinsic dimension by exactly one, by TRACE1474.
These are native microscopic responses of one and the same original map, not the
values of a characteristic polynomial under an ensemble.

## 1. Factor the exact angle differential on an undirected graph

With \(s_0=\sqrt{1+a^2N^2},\ \gamma=(s_0-1)/(s_0+1)\in(0,1)\) and
\[
 f(x)={1-\gamma^2\over(1-\gamma x)(1-\gamma/x)},\qquad
 t_i=\sum_j f(\eta z_i/z_j),\qquad
 r_i=[1+(a/s_0)t_i]^{-1},
\]
these formulas follow by diagonalizing the exact partial trace in the physical
eigenbasis. They hold with positive finite denominators on the entire phase torus.
In the complexification use the rational expression, not antiholomorphic conjugation.
Its scalar row gain \(g_i=-(a/s_0)r_i^2\ne0\) gives \(dr_i=g_i\,dt_i\).
Put \(Df=x f'(x)\). Orient edges \(e=(i,j)\) of the complete graph arbitrarily.
The ambient Jacobian of \(t\) with respect to the variables \(\log z_l\) is
\[
 J_t=\sum_{e=(i,j)} u_e (e_i-e_j)^t,\quad
 u_e=Df(\eta z_i/z_j)e_i-Df(\eta z_j/z_i)e_j.             \tag{1}
\]
Self edges are constant. The left factors have two, not one, endpoints; replacing (1)
by the usual *symmetric* graph Laplacian loses the native rank computation.
Cauchy–Binet on a deleted row \(v\) and column \(l\) gives a sum over all spanning trees:
the signed incidence minor in the right factors is zero if there is a cycle or the graph
is disconnected, and is \(\pm1\) on a tree by successive leaf removals. On such a tree
the endpoint minor on the left has up to sign the product of the endpoint coefficients
at the child on each edge when rooted at \(v\): successively expand in nonroot leaf rows.
This identity is over any characteristic-zero field.

## 2. Why no cancellation occurs at the actual physical point

Use FM008/TRACE382's nonzero principal minors of \(M\) in the kick eigenbasis, and
the true kick torus and root valuation construction of the registered
`physical_kick_torus_unseparated_intensity_tomography.md`, §“Full finite filtered
Jacobian”. In detail, write \(t a_j=v_j\cdot b\) in an integral lattice basis of the
actual scaled generator eigenvalues; those \(b_h\) are rationally independent algebraic.
The determinant is constant and the \(v_j\) are distinct. At \(X^*=(e^{ib_h})\)
the functions in \(k(X)\) are faithfully evaluated by Lindemann–Weierstrass. At
\(X=T^w\) for integral \(w\) strictly ordering \(h_i=w\cdot v_i\), the roots of
\(\operatorname{diag}(X^{v_i})\tilde M\) can be labelled
\(z_i\sim c_iT^{h_i}\), all \(c_i\ne0\). Indeed the order-\(m\) elementary coefficient
has unique leading principal minor from the top \(m\) rows; after the rescaling by
\(T^{h_i}\), two adjacent coefficient terms have a nonzero simple limiting root,
their coefficient ratio. This substitution is a witness on the algebraic family,
not a replacement of the physical matrix by its imaginary-time evolution.

Order the \(h_i\) increasingly and orient each edge from the higher vertex to the lower.
Write \(L_e=h_i-h_j>0\). Since \(f(x)\sim C/x\) at infinity and \(f(x)\sim Cx\)
at zero, \(C=-(1-\gamma^2)/\gamma\ne0\), the two endpoint coefficients of \(u_e\) have
nonzero leading terms of order \(T^{-L_e}\). More precisely their ratio (high to low)
tends to \(\eta^{-2}\) (the two signs agree). Furthermore \(t_i\to f(\eta)\) and
all \(g_i\to -(a/s_0)[1+(a/s_0)f(\eta)]^{-2}\ne0\).
The unique minimum-length spanning tree is the adjacent sorted path: every spanning
tree crosses each consecutive cut at least once; the length sum is the sum of the
*strictly positive* consecutive gaps multiplied by those crossing counts. Equality
with the span forces every edge adjacent (there are \(N-1\) edges and each crosses
at least one cut), hence the path is unique. This works even if many pair gaps are equal.
The leading term of *each* deleted minor is therefore just its path contribution,
which is nonzero, at order \(T^{-(h_N-h_1)}\); all other tree terms have strictly lower order.
Row gains or the factor \(i\) converting log to angle derivatives do not affect nonvanishing.

For transfer, take the product of the finitely many deleted minors over row/column
indices and all label permutations if needed. This is a symmetric rational function
of the roots, up to harmless signs removed by squaring; it is nonzero on the witness
and lies in \(k(X)\). No denominator in the original formulas vanishes on the physical
circle. Faithful evaluation at \(X^*\) gives nonzero product there, establishing the
claim *at the literal point*. In particular this is not an inference that all Zariski
open properties of completely independent free eigenangles hold on the kick torus.

For centered observations use, on the full Jacobian \(J=\operatorname{diag}(g_i)J_t\),
the sum of signed row-deletion cofactors with a fixed input column deleted. Its value
is, up to sign, the determinant of the quotient map into output vectors modulo
\(\mathbf1\): append a column of ones and expand. The leading left-nullvector of the
path endpoint factors has, up to a common scalar, entries alternating geometrically,
since at consecutive sites with higher index \(i\) and lower \(i-1\) the two
coefficients have ratio \(\eta^{-2}\). Thus the sum of these cofactors is nonzero
whenever the geometric sum in §3 of the statement is nonzero (using its inverse gives
the equivalent condition). At zero offset it equals, up to scale, the nonzero
alternating sum for odd \(N\). To see this cofactor argument without any perturbation
of nullvectors, take only the leading terms in the **separate** tree expansions of
all row-deletion cofactors: these are precisely the signed row minors of the
leading \(N\times(N-1)\) path endpoint matrix times the *same* signed-incidence
minor. They span its one-dimensional left nullspace by the cofactor identity. All
other trees are lower order. For \(d\log r\), use \(g_i/r_i\) as row multipliers,
again with a common nonzero limit. Faithful specialization as above proves both
quotient invertibilities at \(X^*\). At resonance this proof says nothing about
the centered constant; it never affects the uncentered deleted charts.

## 3. Pullback to the true kick field; what the readings determine

For the common splitting field \(L=K(z_1,\ldots,z_N)\), where \(K=k(X^*)\), use
Kähler differentials over \(F\subset K\), NOT differentials over \(K\). The rank
of \({d\log(z_i/z_N)}\) over \(L\) is \(d_F\) by characteristic zero. Because
every deleted input/output chart in (1) is invertible, these differentials span
the same space as the \(dr_i\) \(in fact after omitting any one (dr_i)\).
At a nonresonant offset the balanced differences \(dr_i-dr_j\), and separately
\(d\log r_i-d\log r_j\), have this same span. For \(F=k\), \(d_F=d\)
by TRACE382. Each \(r_i\) is rational in the projective roots, so the two fields
have equal trdeg and finite algebraic relative extension. Indeed the full
kick exponential field also lies in a finite extension of either field since
\(L/k\) is finitely generated of trdeg \(d\). The elementary symmetric
functions of all \(r_i\) generate a field over which each \(r_i\) is algebraic,
so discarding the labels of the *complete* histogram leaves this rank unchanged.

TRACE1743/2050 realizes every permutation of the literal roots by \(K\)-automorphisms
of \(L\); the rational \(r_i\) permute in exactly the same way, without commuting
any abstract automorphism with complex conjugation. A \(d_F\)-subset is independent
over \(F\) since all readings have differential rank \(d_F\); symmetry is transitive
on subsets of each size, which proves the first formula. Since \(d\ge2\) by
TRACE382, the actual \(r_i\) are distinct. Hence a permutation fixes the readings
on a chosen subset exactly when it fixes those labels. Finite Galois correspondence
gives the claimed equality and degree over \(K\). In the physical eigenbasis \(R\)
is thus diagonal with a simple positive spectrum, proving the commutant claim.
In particular no further eigenvectors are lost even at the literal algebraic height
as close to or far from the unit circle as desired at finite \(N\).

For completeness, the balanced-filter conclusion uses the established abstract
hook argument from `native_charge_rank_and_inverse_secular_pinning.md`, §3.
For \(H=\{q\in F^N:q\cdot\mathbf1=0\}\) map \(H\to \Omega_{L/F}\) by
\(q\mapsto\sum q_i\,dr_i\), or by \(sum q_i\,d\log r_i\). These maps are
\(F\)-linear and \(S_N\)-equivariant with semilinear action on the codomain.
The induced map from the irreducible \(\bigwedge^m_F H\) to \(\bigwedge^m_L\Omega_{L/F}\)
is nonzero for \(1\le m\le d_F\) by the full-span statement, so its \(F\)-kernel
is zero. Thus every rationally rank-\(m\) balanced row set gives \(m\) independent
differentials; the coordinate-count bound and algebraic/rational dependencies
give equality beyond the cutoff. This does not claim \(L\)-linear injectivity.
The additive and logarithmic versions are not combined into one mixed row family.

## 4. Controls, provenance and boundaries

TRACE382, FM008, TRACE1743/2050, and the published-in-repo inverse-secular and kick-torus
arguments are required native antecedents, not new results here. The exact reciprocal
partial-trace sensor itself and its *all-shift* infinite weak-law equivalence are the
Jan 1 checkpoint `5ef9a208`; its broad-density criterion is `f7312def6`. The new
ingredient is the two-endpoint tree differential and unique path, evaluated on the
physical kick torus for a single microscopic readout. No tree with \(N\) vertices is
being numerically enumerated on \(N=41^n\) to infer the theorem. A regular clock has
equal diagonal Poisson values at every label and hence \(R\) scalar: finite simplicity
of the original spectrum alone would not prove the result. Uncalibrated path leading
terms can cancel in even dimension; no general even-dimensional contrast assertion.
Nonnative generic tiny perturbations of arbitrarily tight clusters or of a clock
can satisfy chart nondegeneracy with arbitrarily poor conditioning. Nothing here gives
a dimension-uniform inverse, a single-scalar weak Sine criterion, absence of microscopic
crowding, the (-4/3) signed deficit, or the actual weak Sine limit.
