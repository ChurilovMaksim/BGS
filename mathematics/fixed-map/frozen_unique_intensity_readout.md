# Unique exact readout of the certified spectrum from intensities alone

Claim: **BGS-TRACE-386**.

Let \(z=(z_1,\ldots,z_N)\in(\mathbb C^\times)^N\), \(N\ge2\), and write
\[
 Q_m(z)=\left(\sum_i z_i^m\right)\left(\sum_i z_i^{-m}\right),\qquad
 K=\tbinom N2 .
\]
On the unit circle \(Q_m=|\sum_i z_i^m|^2\). Say that \(z\) is
**multiplicatively \(B_3\)** if two products of exactly three entries,
with repetition allowed, agree only when their index multisets agree.
This imposes finitely many explicit monomial inequations. It does not
require the entries to be algebraically independent.

**Theorem.** From \(Q_1,\ldots,Q_K\) of a \(B_3\) configuration one can
reconstruct its unordered entries up to common scaling and simultaneous
inversion. The competitor can be *any* complex nonzero \(N\)-tuple,
not necessarily \(B_3\), distinct, or on the circle. For unitary
competitors the common scaling is a rotation. In particular this recovers
the literal Floquet eigenphases, up to rotation, reflection and
reordering, at every nonzero real algebraic kick time in the
[43 certified dimensions](frozen_projective_kronecker.md), including
\(t=10^{-80}N\). The physical input is that distinct equal-degree
Floquet monomials have different values; no numerical inversion is used.

**First recover all directed gaps.** For \(i<j\), set
\(r_{ij}=z_i/z_j\), \(s_{ij}=r_{ij}+r_{ij}^{-1}\), and take
\(C_0=2,C_1=X,C_m=XC_{m-1}-C_{m-2}\).
Then \(Q_m-N=\sum_{i<j}C_m(s_{ij})\). For \(m\ge1\), \(C_m\) is monic
of degree \(m\), so triangular subtraction recovers the first \(K\)
ordinary power sums of the \(K\) values \(s_{ij}\) (the zeroth sum is \(K\)).
Newton's identities reconstruct the monic polynomial with precisely
these roots, counting multiplicity. For each root \(s\), solve
\(u^2-su+1=0\): the resulting multiset is precisely
\(D=\{z_i/z_j:i\ne j\}\). This step works for arbitrary competitors.
For the target \(B_3\) implies \(B_2\) and distinct entries, by padding
products. Its directed ratios are all distinct, none is \(1\), and none
equals its inverse. A repeated node of any competitor would contribute
\(1\) to the same multiset, so competitors are automatically simple.

Already this first step, with **no** \(B_3\) condition, gives
\[
  Q_m\in\mathbb Q[Q_1,\ldots,Q_K]\qquad (m\in\mathbb Z)
\]
as an identity on the whole complex torus: \(Q_m=Q_{-m}\), and every
\(\sum C_m(s_{ij})\) is a symmetric polynomial in the recovered
\(s_{ij}\), hence polynomial in their elementary symmetric functions.
Thus these finitely many exact samples determine the *entire* unweighted
intensity sequence even on homometric fibres. This is not a stable
extrapolation theorem.

**Recover the stars without knowing the labels.** Make the elements of
\(D\) vertices. Distinct vertices \(r_{ij},r_{kl}\) are adjacent when
\(r_{ij}/r_{kl}\in D\). This holds exactly when \(i=k\) or \(j=l\).
Indeed an equality with \(r_{ab}\) gives a three-product equality and
hence the formal vector equation
\(e_i+e_l-e_j-e_k=e_a-e_b\). Without a matching head or tail the
positive and negative supports on the left are disjoint, and the total
positive mass is two rather than one. The converse follows by cancellation.

For \(N\ge3\) choose any adjacent pair. If it shares a head but has
different tails, a third vertex adjacent to both must share that head:
otherwise its tail would have to equal both different tails. The same
holds with heads and tails exchanged. Thus the chosen pair together
with all its common neighbours is precisely its complete star of
\(N-1\) ratios. Adjoin \(1\): this gives the scaled target or its inverse.
When \(N=3\) the pair itself is the entire two-element star. When
\(N=2\) either of the reciprocal ratios alone, together with \(1\),
gives the claimed configuration.

Conversely, anchor any competitor at one of its entries. Its other
\(N-1\) normalized entries are distinct vertices of \(D\) and pairwise
adjacent, since all their mutual ratios belong to \(D\). If \(N\ge3\),
its first two vertices locate a star; the other vertices belong to the
same star, and its size forces equality. The \(N=2\) case is immediate.
This also gives a finite exact algorithm, not just a finite-fibre claim.

**Algebraic interpretation.** The \(B_3\) inequations define a nonempty
Zariski-open subset of the projective torus
\(T=(\mathbb C^\times)^N/\mathbb C^\times\) (e.g. use powers
\(2^{4^i}\)). For \(N\ge3\) the exact generic fibre on the labelled
torus has \(2N!\) points. Indeed a nonidentity projective rotation
preserving the nodes would repeat a nontrivial directed ratio.
An equality with a scaled inverse would pair the labels by a permutation
\(\pi\) with every \(z_i z_{\pi(i)}\) equal; \(B_2\) would force every
index into the same two-element multiset, impossible for \(N\ge3\).
Thus the permutation/inversion action is free here. For \(N=2\),
inversion already equals the transposition projectively and the generic
labelled fibre has two points. Equivalently, in characteristic zero the
first \(K\) measurements generate the rational function field of
\(T\) invariant under permutations and inversion: generic
separability identifies the extension degree with this generic fibre
size, which is exactly the order of the faithful action.

**The literal measurement-field Galois group.** Put \(k=\overline{\mathbb Q}\).
In the 43 certified dimensions the [complete Floquet relation
ideal](frozen_form_factor_algebraic_freedom.md) identifies
\(L=k(\lambda_i/\lambda_j:i,j)\) with the rational function field of
the labelled projective torus over \(k\). The generic argument above
also works over \(k\), so for \(E=k(Q_1,\ldots,Q_K)\)
\[
 \operatorname{Gal}(L/E)=S_N\times C_2 .
\]
Here the extra involution inverts all ratios while fixing \(k\); it is
not being identified with complex conjugation on the algebraic
coefficients. In particular the directed-gap polynomial has splitting
field \(L\) and is irreducible of degree \(N(N-1)\) over \(E\):
its roots generate \(L\), and the action on ordered pairs is transitive.
The pair-sum polynomial on the \(s_{ij}\) is irreducible of degree
\(K\), with splitting field \(L^{C_2}\) and group \(S_N\), since the
action of \(S_N\) on unordered pairs is faithful for \(N\ge3\).

At certified \(N\ge5\) the determinant \(\xi=\prod\lambda_i\) is
fixed and algebraic. Then even the **absolute** spectral field
\(k(\lambda_1,\ldots,\lambda_N)/E\) is finite Galois with group
\(S_N\times(\mu_N\rtimes C_2)\) of order \(2N\,N!\), where the
involution acts by inverse on \(\mu_N\). In fact adjoining \(\lambda_N\)
to \(L\) requires at most degree \(N\) by the determinant identity,
while multiplying every eigenvalue by each \(N\)-th root of unity supplies
\(N\) distinct automorphisms by the exact relation ideal. Each projective
symmetry lifts: permutations act as written and reflection is
\(\lambda_i\mapsto c/\lambda_i\) for any fixed \(c\in k\) with
\(c^N=\xi^2\). These generate the claimed group. At literal \(N=3\),
by contrast, the absolute field has transcendence degree three while
\(E\) has degree of transcendence two, so no finite absolute-field
extension is asserted. None of these measurement groups is the number-field
Galois group of the kick generator.

**Blocks not beginning at 1.** A separate, nonoptimal but uniform
readout works with *any* \(4K=2N(N-1)\) consecutive integer times:
subtract target and competitor moment sums after deleting the \(N\)
label-diagonals on both sides. The difference is an exponential sum
on at most \(4K\) distinct nonzero ratios. A shifted Vandermonde system
over that block forces every difference multiplicity to vanish. The
same star reconstruction now applies. No claim is made that \(K\)
arbitrarily shifted samples suffice.

**Boundaries and context.** The [sharp finite-fibre result](sharp_finite_form_factor_recovery.md)
needs only \(\lfloor N^2/4\rfloor\) consecutive samples but does not generally
give uniqueness. We do not prove \(K\) is optimal on the \(B_3\) locus,
any uniform numerical conditioning, or microscopic statistics.
Even a \(B_2\) target need not suffice: the exponents
\(\{0,1,4,10,12,17\}\) and \(\{0,1,8,11,13,17\}\) modulo \(71\)
give inequivalent configurations with the same 30 distinct directed
nonzero differences, hence identical intensities at every integer time.
These are the classical exponents of [G. S. Bloom, “A counterexample to
a theorem of S. Piccard”, *J. Combin. Theory Ser. A* 22 (1977), 378–379](https://doi.org/10.1016/0097-3165(77)90013-9);
only their circularization modulo 71 and exact check are used here.
Recovering an autocorrelation before reconstructing its support is
classical; compare [Ranieri–Chebira–Lu–Vetterli](https://arxiv.org/abs/1308.3058)
and [Beinert–Plonka](https://arxiv.org/abs/1701.08947). The point here
is the exact circular, equal-weight readout and its application to
the literal certified Floquet spectra.

**Reproducibility.** [The exact replay](../../computations/verification/replay_unique_intensity_readout.py) reconstructs
and factors the gap polynomial from intensities alone on ten exact
Gaussian-rational unit-circle examples, checks every adjacency choice
(150), and enumerates 26,527 anchored cyclic multisets (4,198 with
repeated labels). Its 22 solutions are exactly the predicted stars.
These are algorithm checks, not numerical certification of the physical
monomial inequations.
The Lean module `FormFactorReadoutStar.lean` verifies the abelian-group
three-product cancellation, the exact head/tail adjacency criterion, and
the single-star conclusion for every nonempty clique. It does not formalize
the Newton, Galois, or physical inputs.
