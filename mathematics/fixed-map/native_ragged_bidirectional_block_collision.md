# A two-sided entropy-production floor for arbitrary ragged projective measurements of the native winding

**Statement.** Use the actual winding ensemble of TRACE1253 on the tower
$N=41^n$, at fixed physical coupling $10^{-80}$, with the exponent
$K=1+10^{-62}$ and all-base broad boxes of checkpoint
`14785b600c066890b0928b0b93b3b2e2f95fef57`, stage 25/coherent,
`native_inverse_polylogarithmic_escape_from_every_proper_closed_projective_subgroup.md`
(SHA256 `e579cbc09b7673b8fb7da47f94256e2f5019c47aea06177edaacd7b4935382fd`,
hereafter U). At every base choose two arbitrary fixed-for-the-box orthogonal
decompositions $I=\sum_i P_i=\sum_j Q_j$ into positive ranks $r_i,s_j$.
They need not have the same number of outcomes, ranks, or subspaces. Put
$b_{ij}(l)=\operatorname{Tr}(Q_j W_l P_i W_l^*)$ and let
$$
 g_l=1-\frac1{2N}\sum_{ij} b_{ij}(l)^2 (1/r_i+1/s_j).
$$
For each fixed $\epsilon>0$, if at least one of the two rank distributions
has largest atom at most $1-\epsilon$ (mass normalized by $N$), then there
are $c_\epsilon>0$, finite $B,P$, and $N_0(\epsilon)$ such that
$$\mathbb E_{l\in l_*+Q_{\lfloor BN^K\rfloor}}g_l
\ge c_\epsilon(\log N)^{-P}.$$
Constants do not depend on the numbers of blocks, rank lists, or charts.
The same holds for rectangles containing disjoint such squares covering
a fixed positive proportion. Equivalently a possibly varying unitary label
cannot transport both measurement outcomes with arbitrarily small
conditional uncertainty: with joint probability $b_{ij}/N$, the sum of
the two conditional Shannon entropies in nats is at least $2g_l$, by
$-\log x\ge1-x$ on each positive conditional atom. This last entropy
consequence is averaged over labels, **not** an entropy of their average.
The argument below goes beyond exact equal-rank wreath-normalizer
operator-distance escape: the data are arbitrary rectangular physical
transition tables, not prescribed permutations or predetermined pairings.

## Finite rectangular repair and common padding

Write $d_l=2Ng_l=\sum b[(1-b/r)+(1-b/s)]$; row and column sums are $r,s$.
Mark a cell when $b>r/2$ and $b>s/2$. Such cells form a partial matching.
All unmarked mass is at most $2d_l$, since it pays at least $b/2$.
The sum of $|r-s|$ over marked edges is at most $4d_l$: it is bounded
by the sum of the two marginal slacks there, each summing to at most the
entire unmatched mass (including off-matching cells in matched rows or
columns). At a marked pair $r/s\in(1/2,2)$ and
$b|\log r-\log s|\le |r-s|$ since $b\le\min(r,s)$.

Take a random offset uniform on an interval of length $t$, $0<t<1/2$,
and bin the **logarithms** of the ranks into intervals of width $t$.
A cell whose ranks have logarithms distance $h$ splits with probability
$\min(1,h/t)$. There exists one offset, common to every label and both
charts, for which the expected-over-label retained matched mass
$s(l)$ (now retaining only same-bin marked edges) satisfies
$\mathbb E_l(1-s(l)/N)\le C\mathbb E_l g_l/t=:u$.
In particular one label has missing fraction at most $u$.
For each nonempty bin let $R$ be the floor of its exponential upper endpoint;
every original rank $r$ in it satisfies $r\le R\le e^t r$.
Round each real block up to $R$ and complete each bin to the larger
of its two block counts on both sides by adjoining whole dummy blocks.
This constructs **one common dimension** $M$ and identical multisets of
rounded dimensions in the two charts. At the single good label the
unmatched original input and output ranks each sum to at most $Nu$
since $s(l)$ is no greater than the sum of ranks of the retained matched
blocks on either side. Each dummy block on the smaller side of a bin can
be charged to a different unmatched original block on its larger side.
Thus either chart needs at most $e^t Nu$ dummy dimension, in addition to
$\le(e^t-1)N$ rounding, and $a=(M-N)/N\le C(t+u)$.

Realize each enlarged chart on the same $\mathbb C^N\oplus\mathbb C^{M-N}$,
adjoining only padding vectors to its real blocks. Extend the physical
unitaries by the identity. For every label the retained matching extends
to a full bijection in each bin. Let $A_i$ be the compression of the
enlarged unitary from its ith input block to the matched target. Independent
unitary polar completions of the square contractions $A_i$ define an exact
block router $T_l$. The squared HS error is $2M-2\sum_i\|A_i\|_1$.
Contraction singular values give $\|A_i\|_1\ge\|A_i\|_{HS}^2$; the latter
includes the original physical overlap $b_{ij}$ at every retained pair,
as is clear in bases extended by padding. Hence
$$\mathbb E_l\|W_l\oplus I-T_l\|_{2,M}^2\le2(a+u).\tag{1}$$
There is no demand that the original rank-mismatched cells be approximately
equal as integer ranks. For example $m$ and $m+1$ can exchange almost all
their dimensions. Nor were any two input cells matched to the same output.

## Small normalized-HS errors force the two-anchor permutation to fix almost all weighted blocks

Use the simultaneous positive torsion discriminator $f_N$ constructed in U
§2 with accuracy $(\log N)^{-5}$. Its integral under the true common
physical charge law is $1-O((\log N)^{-5})$; it takes values in $[0,1]$
and has integral at most $1/2$ for *any* probability invariant under a
nontrivial finite torus translation subgroup. Its Lipschitz constant is
polylogarithmic. Fix a positive product Fejér approximation of degree
$D\le(\log N)^E$ to uniform accuracy $O((\log N)^{-5})$ as in U §3.
Its coefficients have absolute values at most one.

Both ordered short anchor words $Z_1 Z_2,Z_2 Z_1$ approximate
the **same** anti-Wick symbol operator $\mathcal A(f_1 f_2)$ in normalized
HS norm $O(N^{-\gamma})$, with some $\gamma>0$: use the actual individual
HS comparison TRACE1308 and U §3's isometry-dilation product estimate
in the two orders. Thus their commutator is $O(N^{-\gamma})$ in this norm.
We use this smallness, not a small operator bound on a block permutation.
Let $U,V$ now be exact block routers on one common rounded decomposition
within normalized HS error $\eta$ of the two actual anchors up to common
conjugation, individually calibrated scalar phases, and our identity
extensions. On the padding the two anchors here are scalars; rephasing
preserves the commutator. Then
$\|UV-VU\|_{2,M}\le4\eta+C N^{-\gamma}$.
The permutations $\sigma,\pi$ preserve rank (indeed preserve bins);
in the rank-weighted Hamming metric their commutation error
$h=d_{w}(\sigma\pi,\pi\sigma)$ satisfies
$2h\le\|UV-VU\|_{2,M}^2$, by orthogonality of discordant destinations.

Apply Becker–Mosheiff, *Abelian groups are polynomially stable*,
[arXiv:1811.00578v1](https://arxiv.org/abs/1811.00578), §1 Theorem 1.16
and its explicitly stated two-permutation specialization, pp. 1–2
(published IMRN 2021, 15574–15632, DOI 10.1093/imrn/rnaa017).
This is an external theorem, not proved by the finite checks. It corrects
a pair of permutations on each bin **on the same finite set**, to commuting
permutations at total normalized Hamming cost at most $C h_{bin}^q$, for
some fixed $0<q\le1$. Multiply by bin mass and use Jensen for $x^q$;
the global rank-weighted cost is at most $C h^q$. Lift the corrected
permutations by retaining each unchanged block isometry and choosing
arbitrary unitary block maps at the changed positions. Per moved column
space the old and new maps have orthogonal ranges, and the total squared
normalized HS cost for both routers is exactly twice the weighted Hamming
cost. Corrected routers $U',V'$ are therefore within
$C(\eta+N^{-\gamma})^q$ of the physical padded pair (for small $\eta$).

By U §3 the ordered spectral probability
$M^{-1}\operatorname{Tr}(P_z(U')P_w(V'))$ has Fourier moments
$\operatorname{tr}_M(U'^p V'^q)$ (the integer exponent denoted here by $q$
is unrelated to the stability exponent). On each orbit of the commuting
permutations it is invariant under the orbit annihilator translation
subgroup of order the orbit size: a non-stabilizing word has zero diagonal
blocks, without any internal commutation hypothesis. The orbit weights
are their **total rank divided by $M$**. Also telescoping words, using
$|\operatorname{tr}_M(A)|\le\|A\|_{2,M}$, bounds the degree-$D$ moment
perturbation from the padded actual anchors by
$C D(\eta+N^{-\gamma})^q$. Compare to charge law on the physical part by
U (3); padding can be treated as its own probability of mass $a/(1+a)$,
costing $O(a)$ in the integral of a $[0,1]$ test, *not* an uncontrolled
test per orbit. Thus the original routers' permutations satisfy
$$ d_w(\sigma,I)+d_w(\pi,I)
 \le C[(\log N)^{-5}+a+D^3(\eta+N^{-\gamma})^q].\tag{2}$$
Indeed, the deficit in discriminator integral bounds half the total
non-singleton orbit mass from below; then undo the Hamming corrections.
Here and below rank-weighted Hamming is bi-invariant within bin-preserving
routers.

## True boosts, one-copy gap, and scope

Take $a$ and the mean in (1) at most $(\log N)^{-L}$, with $L$ a fixed
sufficiently large power to be chosen. For the actual triples
$c,c+B^j e_1,c+B^j e_2$ in U §4 the exact difference and signed covariance
identities of TRACE1253 hold on the physical summand, and remain exact on
padding by extending *all* conjugations/transports by identity. Good triples
with all three errors $\le(\log N)^{-H}$ thus give the two short routers of
(2) at $\eta=2(\log N)^{-H}$. Choose $Hq>3E+7$, $L>2H+8$.
Markov and (2) give $O((\log N)^{-4})$ mean weighted Hamming distance
on each elementary boosted edge in any fixed-proportion inner translated
box, including negative edges. The (O(\log N))-edge bounded-digit paths,
linear-in-radius excursion control, translated-prefix triple counting and
companion margins of U §4 apply without change to this bi-invariant
metric. Consequently for radius $R_0=\lfloor b_*N^K\rfloor$ of the
all-base one-copy gap there is a center $c$ with mean over $h\in Q_{R_0}$
of $d_w(\rho_{c+h},\rho_c)+\|\widetilde W_{c+h}-T_{c+h}\|_{2,M}^2=o(1)$.
Here $\rho_l$ is the router's permutation in the chosen orders;
$B$ in the theorem is the sufficiently large inflation of U §4.

In the balanced chart choose a union of rounded blocks with total mass
bounded away from zero and one in terms of $\epsilon$: every real rounded
block there has mass at most $e^t(1-\epsilon)$, and each dummy block has
mass at most $e^t u$. For large $N$ greedily accumulate to $\epsilon/4$,
ending at most $1-\epsilon/4$. The corresponding $\rho_c$-matched union
in the other chart has exactly the same rank fraction. Define centered
indicator matrices $X,Y$ of these unions in input/output order, with
normalized HS norm one and operator bounds $C_\epsilon$. For every label
the error in $T_l X T_l^*-Y$ squared in this norm is at most
$C_\epsilon d_w(\rho_l,\rho_c)$; this also works when first choosing the
target union by bi-invariance. Passing to $\widetilde W_l$ costs at most
$2\|X\|_{op}\|\widetilde W_l-T_l\|_{2,M}$ in normalized HS norm.

But if $a=o(1)$ the centered physical compressions $X_0,Y_0$ have normalized
HS norms $1-O_\epsilon(a)$ and traces zero. Indeed blocks touching the
padding in either row or column have total squared HS energy at most
$2(M-N)\|X\|_{op}^2$; the uncentered physical trace divided by $N$ is at
most $a\|X\|_{op}$ by full tracelessness. The physical block of the
conjugated difference includes the corresponding two compressed matrices;
after centering, the squared physical norm is no larger than before
centering. The all-base one-copy gap at most $1/2$ (TRACE2122 and the
all-base proof U §4 cites; checkpoint stage24/coherent,
`native_connected_group_and_full_irreducible_normalizer_escape.md` §4,
exact checkpoint SHA256 `12cfb51da1a34c1438bbe4af04f13c06b12dc183e523595adfb8d4c48e7df16d`)
gives $\mathbb E_h\|W_{c+h}X_0W_{c+h}^*-Y_0\|_{2,N}^2\ge1-o(1)$,
contradicting the preceding $o(1)$ bound. Finally take
$t=(\log N)^{-(L+2)}$ and suppose
$\mathbb E_l g_l\le(\log N)^{-(2L+6)}$. This implies both required bounds
for (1) and $a$, proving the assertion. No assumption on individual one-body
marginals inside blocks or on collinearity of their rank lists was made.

**Sharp limits on inference.** If the target partition is the single block,
forward conditional entropy and forward Gini deficit are exactly zero for
every source and every winding, so the two-sided condition matters. For
both charts split into ranks $(N-1,1)$, every unitary has total off-dominant
overlap at most two and $g_l=O(1/N)$: the largest entry is at least $N-2$
in the large-large position, so its contribution alone bounds each directional
deficit by $1-(N-2)^2/[N(N-1)]$. Thus the balance proviso cannot simply
be erased. No high-rank two-copy gap, signed local Palm law, or fixed-pin
spectral universality is deduced. This excludes a concrete class of
low-entropy routing mechanisms, not all coherent phase cancellations.
