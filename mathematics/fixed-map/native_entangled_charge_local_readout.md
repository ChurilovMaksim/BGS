# A one-leg readout obstruction for actual transported entangled charge blocks

Use the all-base, fixed physical winding ensemble and the two-way POVM
measurement floor of `native_arbitrary_povm_bidirectional_entropy_floor.md`
(SHA256 `e47738cce06ed4a22f2b3f0bf9cff95c5378261aecdb22f411ad2c13e7f166bb`).
The following gives a direct application to the high-rank two-positive
charge blocks in the predecessor's checkpoint. It allows arbitrary entanglement
of the source, small but nonzero one-body marginal error, and any fixed
one-leg output apparatus. It is not a two-copy expansion theorem.

## Nontracial preparation and affine Hellinger transfer

Let $S_i\ge0$ be arbitrary subnormalized preparations on
$\mathcal H\otimes\mathcal K$, with $\dim\mathcal H=N$,
$\operatorname{Tr}\sum S_i=1$. Ancilla size, purity and correlations
are unconstrained. Write $\sigma_i=\operatorname{Tr}_{\mathcal K}S_i$,
$R=\sum\sigma_i$, $\delta=\|R-I/N\|_1$. For any fixed one-leg POVM $F_j$
and any family of physical propagations $W_l\otimes V_l$, where the $V_l$
are arbitrary unitaries (or trace-preserving channels on the discarded leg),
the observed joint law is exactly
$$p_{ij}(l)=\operatorname{Tr}(F_j W_l\sigma_i W_l^*).$$
On the support of $R$ set $A_i=R^{-1/2}\sigma_i R^{-1/2}$; they form a
POVM on that support, and $\sigma_i=\sqrt R A_i\sqrt R$. Add the kernel
projection of R to any single $A_i$, completing a POVM on the *same* space.
No inverse on the kernel is taken. In the tracial reference experiment
$q_{ij}(l)=N^{-1}\operatorname{Tr}(F_j W_l A_i W_l^*)$,
$$\sup_l\sum_{ij}\big(\sqrt{p_{ij}(l)}-\sqrt{q_{ij}(l)}\big)^2
 \le h^2:=\|\sqrt R-I/\sqrt N\|_{HS}^2\le\delta.\tag{1}$$
Indeed the two coordinate square-root probabilities are the ordinary HS norms
of $\sqrt F_j W_l\sqrt R\sqrt A_i$ and
$\sqrt F_j W_l\sqrt A_i/\sqrt N$. Sum their squared norm differences after
using the reverse triangle inequality. Completeness of $F$ performs the j
sum and completeness of $A$ the i sum, leaving exactly $h^2$. The scalar
bound $(\sqrt x-\sqrt y)^2\le|x-y|$ applies in the eigenbasis of R. The
source marginal of $q$ is within $\delta$ in $\ell^1$ of the source marginal
of $p$, since $p_i=\operatorname{Tr}(RA_i)$ and the POVM trace-dual bound
applies to $R-I/N$. No factor of the number of preparations or outcomes occurs.

Let $D(p)$ denote the **sum** of optimal two-way decoding error probabilities
for the table p. Pointwise the respective decoders may depend on the *known*
winding label $l$; the apparatus $F$ does not. By stacking the two actual
optimal failure events, using them as candidates on the reference table,
and then the same argument in reverse,
$$|\sqrt{\mathbb E_l D(p(l))}-\sqrt{\mathbb E_l D(q(l))}|
 \le\sqrt2\,h.\tag{2}$$
There is no uniform alphabet-independent Shannon continuity step here. The
MAP risk dominates g, and its upper bound is $2g$. If the actual source
marginal has largest atom at most $1-\eta$ and $\delta\le\eta/2$, the
tracial reference source is balanced at $\eta/2$. In the actual broad
native ensemble denote the reference lower bound by
$k_N=c_{\eta/2}(\log N)^{-P}$. Then
$$\mathbb E_l D(p(l))\ge (\sqrt{k_N}-\sqrt{2\delta})_+^2.\tag{3}$$
This has linear rather than quadratic tolerance in $k_N$ for trace error.
In particular the total error remains at least $k_N/4$ if
$\delta\le k_N/8$. The same conclusion holds when instead the *tracial*
output marginal $\operatorname{Tr}F_j/N$ is balanced. For labelwise best
partial one-to-one matching of actual source labels to output labels, the
excluded probability $m(l)$ satisfies $D(p(l))\le2m(l)$: extend the
matched edges to decoders arbitrarily on the unmatched labels. Thus (3)
also lower bounds twice the mean missed mass. The matching may vary with
the actual winding label; no single common decoding table was imposed.

## One-way bound when the readout has no excess labels

Suppose further that the initial preparation labels have $K$ positive
probabilities within a common ratio $C\ge1$ of each other and the number
of output labels is at most K. Let $e(l)$ be the optimal error in recovering
the **input label from the output** after seeing the winding. At that label,
fix one minimizing decoder from output symbols to input symbols. If its image
omits $m$ input labels then $m\min_i p_i\le e(l)$. Choose one correctly
mapped output representative for each nonempty inverse image (it may carry
zero mass); these chosen pairs form a partial matching. At most $m$ inverse
images can have size greater than one: the total number of surplus outputs
beyond the image size is at most $m$. The discarded *correctly decoded*
mass in those groups is at most $m\max_i p_i\le C e(l)$. Thus some matching
misses at most $(1+C)e(l)$ and the reverse decoding error is at most this
quantity. Hence $D(p(l))\le(2+C)e(l)$: (3), divided by $2+C$, is a
genuinely **one-directional** lower bound, even though the unrestricted
POVM theorem bounds a sum. For uniform priors the constant is 3. Arbitrary
redundant measurement outcomes cannot be included in this cardinality
argument. For an explicit classical counterexample to removing the
prior-ratio restriction in that argument, let input masses be
$(1/2,1/2-\xi,\xi)$, $0<\xi<1/4$. The first input splits equally
between two dedicated outputs; both other inputs use the third output.
Input recovery error equals $\xi$ while reverse prediction error is $1/4$.
This counterexample is not a physical winding law.

## Actual predecessor charge packets and uniform microstate partitions

Use the structural-block theorem in the predecessor checkpoint
`14785b600c`, stage24/primitive/
`native_high_rank_structural_charge_blocks_and_true_log_clock_transport_v2.md`
(SHA256 `2f8b93602452eb84065ced13d956cb6ed373bd9f41ba571912f519d4d58a8a24`).
At its common moving physical fibre $\theta$, the rank-$d$ two-positive
projector $E$ has both one-body marginals of $E/d$ within $C\sqrt\varepsilon$
of $I/N$ in trace norm, where $\varepsilon$ is the actual full-square
balanced leakage of the source-equal-rank pair in that theorem. Its disjoint
true charge blocks $E_i$ have aggregate missing rank at most $d e_N$,
$e_N=C(\varepsilon^{1/4}+N^{-\gamma})$, and individual rank at most
$Cd\ell^\sigma$, $\ell=1/\lfloor N^{1/12}\rfloor$.
Choose preparations $S_i=E_i/d$ and append $(E-\sum E_i)/d$ as one
remainder label (omit zeros). Their combined state is exactly $E/d$,
and for small enough $\varepsilon$ and large $N$ their largest probability
is at most $1/2$. Apply (3) at **this same** moving fibre, on the all-base
winding square required by the POVM theorem. After the genuine action
$W_l(\theta)^{\otimes2}$, no fixed single-leg apparatus can transport these
charge labels through a nearly bijective output reading with total
mean missed mass smaller than
$$\tfrac12\big(\sqrt{k_N}-C'\varepsilon^{1/4}\big)_+^2.$$
Either leg can be observed independently, with the same bound. In particular
if $\varepsilon=o(k_N^2)$ this cost is of inverse-polylogarithmic order.
No assertion is made if the displayed positive part vanishes. We do not
infer a deterministic transition of the true charge blocks under the
whole loop; we exclude accurate **one-leg readout as a classical routing**
on the propagated preparations, without presupposing such a transition.

For the same $E/d$ (or any tracially flat bipartite preparation), one can
instead label any decomposition of E into $K\ge2$ nonzero equal-rank blocks,
for example its arbitrary orthonormal rank-one basis ($K=d$ when $d\ge2$).
A fixed measurement of at most $K$ outcomes on either single leg, even with
an optimal decoder chosen after learning $l$, then has average input
misidentification probability at least the right side of (3) divided by 3.
This last assertion concerns microstate/subcode labels, not the possibly
ragged original charge labels. Neither the genuine two-leg joint readout
nor collective phases of the original fixed physical trace are controlled.
