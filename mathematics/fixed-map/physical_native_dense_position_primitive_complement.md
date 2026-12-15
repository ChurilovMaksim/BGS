# Spatial testing of the actual signed distinct-primitive complement

**BGS-TRACE-751.** Companion to the [full position frame](physical_native_full_position_frame.md).
Pinned physical U, all odd N, zero boundary; unnormalized matrix nuclear
norm denoted ||Γ||_*; operator traces are normalized tr=Tr/N.

**Dense positional mask theorem.** Let w(s)=16(1−4|s−3/2|)_+² be the canonical squared tent,
k=m+1, and H_k=floor(γk), where 0<γ≤1/2−10^-50 is fixed and is in
the [TRACE-696 (G1)](physical_native_adjacent_dirichlet_operator.md) cutoff range (at the endpoint one can take γ or any
fixed smaller positive γ). G1's geometric complement is kept unchanged.
For each physical position x let
`P_x=|x><x|, a_x=tr(P_x U*), A_x=P_xU*−a_x I,`
and use its genuine Weyl insertion α_{A_x} in G1. Set
`x_x(m)=tr(P_x U^m)−a_x tr U^{m+1}`.
For every outer-clock mask Γ_m, possibly complex and moving arbitrarily
with m, with ||Γ_m||_*≤C N, the contracted actual complement equals
```
 Σ_m w_m Σ_xy Γ_m(x,y) conjugate(x_x(m)) x_y(m)
 − Σ_m w_m (2H_k+1)/N² [N^-2 Σ_xy Γ_m(x,y)] + o(1),
```
uniformly in the matrices; the orientation of Γ or its transpose can be
chosen once consistently. Thus unrestricted moving position rectangles,
including sharply discontinuous or grid-alternating partitions, are
allowed with no smoothness hypothesis. The residual unknown is the
coherent rank-one physical term. Do not equate spatial-mean transport
with the scalar plateau value.

**Proof.** Write T_j=[|U^j_{xy}|²] and J_N=[1/N]. [TRACE-750](physical_native_full_position_frame.md) block frame
implies uniformly for every interval I of growing length L,
`|| L^-1 Σ_{j∈I} (T_j−J_N)||op=o(1)`.
Indeed T_j−J_N is the matrix of the P_N compression of V^j. For any
input unit vector in the diagonal algebra, the norm squared of the
average compressed output is at most the average squared norm, which
is o(1) uniformly by the arbitrary-output block frame (reverse j if
necessary). Use |I|=2H_k+1≍N. Thus
`(N L)^-1 Σ_{j∈I} Σ_xy Γ_m(x,y) (T_j)_{xy}
=N^-2 ΣΓ_m+o(1)`
uniformly, by nuclear/operator duality. As an additional transport
statement alone, the matrix can vary within j provided its total
nuclear variation (including endpoint norm) is O(N): partial sums
of T_j−J_N over lengths ≤ C N have norm o(N) uniformly by the same
bound plus the trivial short-length estimate, and summation by parts
gives o(N²) total contraction. This does not claim G1 inserts a
j-dependent mark; in G1 the same Γ_m applies to all inner dates.

Now apply TRACE-696 G1 exactly as in TRACE-748, but to A_x defined by
rank-one position projections. Cyclicity gives
`<A_x, Ad_U^j A_y>= N^-1 (T_j)_{xy} − conjugate(a_x)a_y`,
while <Y_k,A_x>=x_x(m). Contract the normalized G1 expansion
with Γ_m. Trace centering term is o(1) after clock weighting:
the fixed one-step matrix-entry bound of [TRACE-481](physical_native_forward_position_distortion_20261211.md) gives
`Σ|a_x|²=O(N^-2)`, Γ_m op norm O(N), and number of pairs of
(outer m, inner j) is O(N²) compensating the outside N^-2.
The exponential norm error summed against Γ_m costs O(N) in
the mark indices, by Frobenius duality and Σ||A_x||²≤1; any
polynomial factor is absorbed. The transport term gives exactly
the displayed spatial mean subtraction.

Also the native same-position subtotal
`η_pos=Σ_m w_m Σ_x |tr(P_x U^m)|²=o(1)`.
Its summand is N^-1 (||P_N U^m||² + |tr U^m|²).
The first is uniformly o(1) for every m since U^m commutes with U
and TRACE-750 controls the angle to position diagonals. The second
sums to o(N) by the existing short-trace Fejér upper, TRACE-113
and TRACE-689. Centering costs o(1) because Σ|a_x|²=O(N^-2).
However o(1) trace in ordinary ℓ² of the coherent G=Σ_m w_m
overline{x(m)}⊗x(m) does not bound its op norm in the N-scaled
test normalization. In that normalization it bounds the
operator by o(1) off a subspace of dimension o(N), by positivity
and Markov on eigenvalues. In particular with any cutoff δ_N→0
slowly enough, NG has at most o(N) eigenvalues exceeding δ_N.

## Fixed masks and spectral consequence in the position-test space
For rank-one Γ_xy=conjugate(f_x)g_y, unit normalized ℓ² test vectors
have ||Γ||_*≤N, so this is a genuine operator-norm approximation
on the entire N-dimensional space of positional functions.
For fixed Γ, the coefficient of its spatial mean tends to 8γ,
since ∫ w(s)s ds=4. The resulting operator is the positive
Gram of the physical coherent centered position tests minus the
explicit constant rank-one operator 8γ |1><1|, with o(1)
self-adjoint operator error (or use transpose orientation once).
Explicitly, in ordinary Euclidean matrix coordinates,
`N ℛ = N D − c_N J_N + o_op(1)`, where
`D=Σ_m w_m overline{x(m)} x(m)^T`, `J_N=11^T/N`,
and `c_N=N^-2 Σ_m w_m (2H_k+1)→8γ`.
Hence the quadratic form on the mean-zero subspace is bounded
below by −o(1) and there is at most one eigenvalue below a fixed
negative threshold. For any fixed δ>0 there are O_δ(N/log N)
eigenvalues above δ by `Tr D=O(1/log N)`. A Rayleigh quotient
≤−δ for a normalized vector forces squared overlap at least
(δ−o(1))/(8γ) with the uniform vector, not necessarily
alignment with it. The constant
direction is the target physical plateau minus 8γ (up to o(1),
using scalar centering). No assertion is made about that eigenvalue
or new microscopic spectral limits. This is stronger than the old
smooth fixed test sets only insofar as the proof permits arbitrary
moving Planck labels of the unchanged physical position basis.

## Audit refinements: quantitative diagonal and freely adaptive sparse dates

The centered algebraic sign uses Tr(Γ^T T_j), not Tr(Γ T_j), to implement
the entrywise contraction. The symmetric j interval makes T and T^T
averages equal, but a directed strip has only one orientation. All odd
dimensions are inherited from TRACE-695 and TRACE-696 G1; no new
geometrical conditions are changed.

The position-diagonal subtotal already has a stronger rate than the new
full-position eigenbasis theorem alone: [TRACE-433](physical_native_coordinate_single_state_bridge.md)
uses J_m=N^-1Σ_x|U^m_xx|² and proves its arbitrary-window mean
O(1/log N + 1/H). Thus η_pos=Σ_m w_m J_m/N=O(1/log N) on the
canonical band; the same rate applies after the scalar centering. Use
this as prior input, not a new unconditional rate from TRACE-750.

Let Q be the full position-diagonal orthogonal projector on the
normalized-HS space and V=Ad_U. Then
`f_j=N^-1 Σ_xy |U^j_xy|^4=N^-1 Tr_HS(Q V^j Q V^-j)`.
As an autocorrelation of the unit Hilbert--Schmidt superoperator
Q/sqrt(N) under conjugation by V, (f_j) has a positive spectral measure
of total mass 1. Its Fourier coefficients are nonnegative by the
projection formula. For 1≤|j|≤J=floor(.004 log N), the actual plane-comb
bound cited in [TRACE-481](physical_native_forward_position_distortion_20261211.md) gives
`f_j≤max_xy|U^j_xy|²≤200^(2|j|)/N≤N^-c`
for one fixed c>0. The short Fejér lower bound therefore gives
spectral concentration ≤C/min(H,J) on arcs of width 1/min(H,J).
A shifted long Fejér tent (using the nonnegative f_j) gives
`H^-1 Σ_{j∈I} f_j ≤ C/min(H,J)`
on arbitrary translated clock intervals, just as in the separate
late-clock Weyl-label appendix but now on position transition matrices.

In particular, for arbitrary masks Γ_j changing at INNER dates
in any way, assume only their mean squared Frobenius norm is ≤N D.
Since ||T_j−J_N||_F²=N f_j−1, exact Cauchy--Schwarz gives
```
 |(HN)^−1 Σ_j Tr(Γ_j^T (T_j−J_N))|
     ≤ C sqrt(D/min(H,log N)).
```
This includes even data-dependent masks keeping a total of O(ND)
entries per clock with unit magnitude; D=o(log N) for H~N works.
For a mask supported this sparsely the spatial mean is at most
O(D/N), so the entire absolute signed contraction tends to zero.
This cannot be put into the undated G1 complement without changing
the observable. It *can* be used for [TRACE-696 (G4)](physical_native_adjacent_dirichlet_operator.md)'s explicit dated,
disjoint directed bulk strips (e.g. k=4N with the canonical j band):
test each strip by its own A_x,A_y mask, obtain signed spatial
transfer for that date, and sum. Weyl approximation errors remain
exponentially small since the Frobenius costs are polynomial.

All these results isolate sectors with actual coherent dynamics and
their signed primitive representation. They leave the dense, coherent
rank-one readout and especially its constant direction unevaluated.

## Deterministic disjoint dense color bins (optional, independently derived)

With fixed color masks, let ℛ be the ordinary N×N raw residual matrix
before multiplication by N; its total entry sum is the actual signed
constant residual V_N−8γ+o(1). Its Frobenius norm is O(1/logN).
Indeed the positive rank-one sum D has trace η_x=O(1/logN), so
||D||_F≤η_x. The uncentered transport term is the weighted sum of T_j
with scale N^-3; using ||T_j||_F≤√N and O(N²) clock pairs gives
O(N^-1/2) in Frobenius norm. The scalar correction and exponentially
small G1 operator errors cost less. The ordinary trace of ℛ is
O(1/logN): D gives η_x, and for transport the earlier TRACE-433
bound on the mean J_j (position return intensity) gives this
uniformly on the inner intervals.

For q=2^d=o(logN), label N positions injectively by elements of
GF(2^s), s≥max(d,ceil(log₂N)). A finite deterministic family of
colorings c is obtained by evaluating all cubic polynomials over
this field at the position labels, and applying a surjective
F₂-linear projection onto d bits. Uniform counting in this finite
family has four-wise independent uniform colors (Vandermonde for at
most four distinct positions). Define q disjoint symmetric masks
Γ_u(x,y)=1{c(x)+c(y)=u}, u∈F₂^d, partitioning all ordered site pairs.
Each of these is a disjoint sum of matched color-class rectangles;
if n_i are the class sizes its nuclear norm is Σ_i√(n_i n_(i+u))≤N.
Writing B_u=Σ Γ_u(x,y)ℛ_xy and T=Σℛ_xy, it follows exactly that
```
 E_c Σ_u |B_u−T/q|²
 = (1−1/q) [ Σ_{x<y}|ℛ_xy+ℛ_yx|² + |Tr ℛ|² ]
 ≤ O(1/log²N).
```
Distinct unordered edges have independent difference colors even
when they share one endpoint; reversed edges coincide; diagonal terms
always go to bin zero. This proves the identity by centering the
indicators and eliminating cross terms. Since q=o(log N), a density-one
subset of this explicit finite family has max_u q|B_u−T/q|→0
(by Markov with a vanishing threshold slower than q/logN).
The same argument on the all-ones matrix normalized by N² shows
simultaneously |Γ_u|=(1+o(1))N²/q. Thus one may choose a deterministic
arithmetic coloring for which ALL bins have almost equal density
and actual signed mass
`B_u=(V_N−8γ)/q+o(1/q)`, without assuming V_N bounded.
If the CUE comparison holds, each such bin then carries
(8/3−8γ)/q+o(1/q), with the literal endpoint convention for γ.
This neither proves CUE nor partitions pairs by geometric orbit
exclusions; it partitions site-amplitude marks of the exact G1
complement. The finite family is used only to choose a coloring,
not to average or randomize U or its boundary.

## Unconditional signed exclusion of local position marks

For every clock, partition the actual N physical positions into arbitrary
cells A_r, and keep only equal-cell mark pairs: Γ_m(x,y)=1 if x,y are in
the same A_r. This is a positive semidefinite matrix with nuclear norm N.
Its normalized all-entries sum is Σ_r (|A_r|/N)². Hence the exact true
signed primitive remainder of these site-amplitude marks is bounded
below by the negative spatial-mean term above, uniformly even for
different partitions at every outer clock. If the largest cell is
o(N) uniformly over the band (or in the corresponding weighted mean),
these marks contribute at least −o(1): no fixed negative amount can
be supported on equal-cell position marks.

The same applies to the soft cyclic near-position mask
`K_ℓ(x,y)=(1−d_cyc(x,y)/ℓ)_+`, 1≤ℓ≤N/2.
It is the Gram of cyclic translates of a length-ℓ interval indicator
normalized by ℓ, so K_ℓ≥0 as a matrix, Tr K_ℓ=N and its spatial
mean is ℓ/N. For ℓ=o(N) the soft local mask contributes at least −o(1)
even when ℓ≫log N. The claim is not made for a hard centered band
(which is not positive semidefinite) or for geometric root proximity
instead of position insertion marks. If the CUE plateau holds,
the remaining nonlocal marked portion 1−K_ℓ must supply at least
the full negative compensation in magnitude; its actual size and
even the CUE assumption remain unproved.

The [finite replay](../../computations/verification/replay_native_dense_position_masks.py)
checks algebraic centering including wrong-transpose controls, cyclic Gram
masks, and exact finite coloring covariance. Finite tests do not certify
spectral asymptotics. This position-slot result is distinct from
[TRACE-711's smooth geometric tests](physical_native_midpoint_physical_tests.md);
no equivalence of those masks is assumed.

More quantitatively, if ℓ/N→α≤1/2, the unconditional lower bound on
the soft local marked part is −8γα+o(1). Since the total marked
remainder is V_N−8γ+o(1), the complementary marked portion obeys
`ℛ[1−K_ℓ] ≤ V_N−8γ(1−α)+o(1)`.
Thus even a fixed macroscopic separation has to carry a persistent
negative contribution if the CUE comparison holds and
α<1−(8/3)/(8γ) (near one third at the canonical cutoff). This last
claim is conditional and is not a sign assertion about any individual
unmarked geometric pair.

## Quantitative trace-class suppression for bounded-norm masks

There is a stronger estimate for the actual unscaled positional
complement matrices \(\mathcal R_m\) at each outside clock:
\[
   \sum_m w_m\|\mathcal R_m\|_{S_1}=O_\tau(1/\log N).
\]
In particular arbitrary m-dependent complex masks of operator norm
at most \(D_N\) contribute \(O_\tau(D_N/\log N)\). This includes
signed position graphs of degree \(D_N=o(\log N)\), or hard bands
of that many cyclic offsets, without any phase restriction. It
does not bound the all-ones test, whose operator norm is N.

For the proof use the isometry \(B e_x=\sqrt N P_x\) from ordinary
Euclidean coordinate space to normalized HS space. With
\(V=\operatorname{Ad}_U\), set
\(F_H=B^* (\sum_{|j|\le H} V^j)B/(2H+1)\).
The scalar probability
\(\mu=N^{-1}\sum_x\langle Be_x,E_V(\cdot)Be_x\rangle\)
has Fourier coefficients \(J_j=N^{-1}\sum_x|(U^j)_{xx}|^2\).
By the plane-comb bound of TRACE-481 the coefficients at all
\(1\le |j|<J=\lfloor .004\log N\rfloor\) are at most
\(200^{2|j|}/N\). Short Fejér positivity therefore bounds
its mass on any arc of length \(1/J\) by \(C/J\).
The real Dirichlet multiplier \(D_H(\theta)=\sum_{|j|\le H}e(j\theta)\)
and the compression inequality for a self-adjoint operator give
\[
  N^{-1}\|F_H\|_{S_1}\le
  \int |D_H(\theta)|/(2H+1)\,d\mu(\theta).
\]
Here the inequalities \(-B^*|D_H(V)|B\le B^*D_H(V)B
\le B^*|D_H(V)|B\) give the asserted trace inequality
by testing the positive and negative spectral subspaces of the compression.
The central arc costs \(O(1/J)\); in each annulus of width \(1/J\)
at distance \(r/J\), the multiplier is \(O(J/(H r))\).
The remaining sum costs \(O(\log J/H)\), hence
\(\|F_H\|_{S_1}=O(N/\log N)\) when \(H\asymp N\).
The original transport is \((2H+1)F_H/N^3\) at that outside
clock. Sum it with the coherent rank-one trace norm
\(\sum_m w_m\|x(m)\|^2=O(1/\log N)\),
and the smaller scalar and geometric errors from G1. The
result remains an estimate for positional marks, independent
of a dense signed scalar evaluation.

## Quantitative local exclusion at every spatial scale

A sharper compression is available on an explicit polynomial range of
both Weyl coordinate axes. Set \(R=\lfloor N^{3/5}\rfloor\) and let
\(P_R\) be the normalized-HS orthogonal projection onto the Weyl
axis modes \((a,0),(0,b)\) with \(0<|a|,|b|\le R\) (the two
coordinate and momentum Fourier families, scalar omitted).
For sufficiently small fixed \(c_\tau>0\), the frame of the
\(J=\lfloor c_\tau\log N\rfloor\) consecutive translates of this
entire subspace under \(V=\operatorname{Ad}_U\) has squared
operator norm at most \(1+1.28\cdot10^{-48}+o(1)\), uniformly
in its starting clock. The proof does not multiply the error
by the number of axis modes.

The general-symbol Fourier estimates of
[TRACE-728 (Q2), (Q3)](physical_native_weyl_column_morse.md) bound
normalized-HS quantization by
\(C(\|f\|_{L^2}+N^{-2}\|f\|_{H^2})\). The cubic sine defect in
one-step Egorov then costs
\(C_\tau(N^{-2}\|f\|_{H^3}+N^{-4}\|f\|_{H^5})\)
by Duhamel and the exact cat covariance. In each of the two fixed
Sobolev norms, classical pullback over an iterate or one kick
has finite norm. Telescoping therefore gives an error
\(C_\tau B^k(N^{-2}R^3+N^{-4}R^5)\)
on any L²-unit axis polynomial over \(k\) steps. To pair the transported
symbol against another unit axis polynomial, the noncentral folded
aliases add at most \(C_\tau B^k N^{-5}R^5\): take
Cauchy--Schwarz inside each alias fiber, then use that the centered
fibers of different target modes are disjoint. The compressed
classical axis block is exactly a compression of TRACE-112's
weighted operator, with both axes having weight one. Its
bare counterpart has zero entries between nonzero axis modes
because both components of every bare image of a nonzero axis
mode are nonzero. Its \(k\)-step norm is thus at most
\(\epsilon_{\rm tr} k\vartheta^{k-1}\), using TRACE-112's
small weighted transfer defect, now written \(\epsilon_{\rm tr}\)
to distinguish it from the Fourier cutoff. Schur over the time
blocks gives the frame bound, since after inserting \(R=N^{3/5}\)
the three quantum errors before \(B^k\) decay at powers \(1/5,1,2\),
respectively. A modulated frame bounds every \(1/J\)-arc
spectral mass by \(O_\tau(1/J)\) for any axis-subspace unit
vector, not just for a single Weyl.

The normalized hard Dirichlet multiplier for any physical interval
of length \(H\asymp N\) has integral in absolute value against
each such spectral measure at most
\(C_\tau(1/J+\log J/H)=O_\tau(1/\log N)\), by the same annular
argument as for the full-diagonal trace measure.
Polarization gives this bound in compressed operator norm.
For the cyclic triangular mask \(K_\ell\), its position Fourier
eigenvalues are
\(\ell^{-1}|\sum_{x<\ell}e_N(px)|^2\).
They have total mass \(N\) and, using
\(|\sin(\pi p/N)|\ge 2|p|/N\) for centered \(p\),
the total mass above \(R\), divided by \(N\), is
\(O(N/(\ell R))\). Split the mask into a low-frequency part,
where the quantitative frame applies, and the remaining Fourier
part, whose contribution is bounded by that tail times the
unrestricted operator bound for the average of \(T_j\).
This gives, for fixed \(\ell\) at each dimension and \(1\le\ell\le N/2\),
\[
 \mathcal R[K_\ell]\ge
  -c_N\ell/N-O_\tau\big((\log N)^{-1}+N/(\ell R)\big).
\]
In particular the error is logarithmic when
\(\ell\ge N^{2/5+\delta}\) for any fixed \(\delta>0\).
The trace-class bound and the qualitative full-position
argument remain useful at smaller scales.

The logarithmic error in fact holds uniformly at **all** soft
widths \(1\le\ell\le N/2\), including widths changing with the
outside clock. Choose
\(\ell_0=\lceil (N/R)\log N\rceil=o(N)\).
For \(\ell\ge\ell_0\), the Fourier tail above is \(O(1/\log N)\).
For \(\ell<\ell_0\), \(K_\ell\le K_{\ell_0}\) pointwise in the
physical positions. The inner transport matrices and the outer
weights are nonnegative, so the positive transport cost of
\(K_\ell\) is at most that of \(K_{\ell_0}\), whose spatial mean
\(\ell_0/N\) is smaller than \(1/\log N\). Meanwhile the actual
coherent rank term for every \(K_\ell\) is nonnegative because it
is positive semidefinite. Thus the signed lower bound is
\[
  \sum_m w_m\,\mathcal R_m[K_{\ell_m}]
  \ \ge\
 -\sum_m \frac{w_m(2H_k+1)}{N^2}\frac{\ell_m}{N}
 -O_\tau(1/\log N)
\]
uniformly over all such choices of \(\ell_m\). The same domination
by \(2K_{2\ell}\) gives a bound of order
\(-O_\tau(\ell/N+1/\log N)\) for entrywise nonnegative
positive-semidefinite masks bounded by one and supported within
cyclic distance \(\ell\le N/4\). Positivity is crucial for the
coherent rank term; this argument still does not give that bound
for an indefinite hard-band test.
