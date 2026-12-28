# Two-way decoding obstruction for arbitrary noisy measurements, not merely projectors

Use the native physical tower, coupling, broad squares, and constants convention of
`native_ragged_bidirectional_block_collision.md` (SHA256
`be02e65ee9952ae0f8c3d3fc01c7461e7d0fef53c70b708e4466bb8878ce841d`).
Let $\{A_i\},\{B_j\}$ be any two finite POVMs on the physical fibre:
positive semidefinite effects summing to the identity, with *no* conditions on
rank, commutation, number of outcomes, or smallest nonzero trace. Both are fixed
on the tested box but may vary with all other parameters, including the base
and $N$. Zero effects may be deleted. At each label define an actual classical
joint experiment
$$p_{ij}(l)=N^{-1}\operatorname{Tr}(B_j W_l A_i W_l^*).$$
For example this is the distribution of two successive measurements of the
maximally mixed state, with Lüders first instrument and intervening actual
winding. The marginals are $r_i=\operatorname{Tr}(A_i)/N$ and
$s_j=\operatorname{Tr}(B_j)/N$, fixed on the box. No independence of the
outcomes or randomness of the physical map is assumed.

**Theorem.** For any fixed $\epsilon>0$, whenever at least one of the marginals
has largest atom $\le1-\epsilon$, there are $c_\epsilon>0$, finite $P,B$ and
$N_0(\epsilon)$ such that uniformly over the stated choices and all translated
squares of radius $\lfloor BN^{1+10^{-62}}\rfloor$ at levels $N\ge N_0$,
$$\mathbb E_l [e_{J|I}(l)+e_{I|J}(l)]\ge c_\epsilon(\log N)^{-P}.$$
Here $e_{J|I}=1-\sum_i\max_j p_{ij}$ and $e_{I|J}=1-\sum_j\max_i p_{ij}$
are the exact minimum error probabilities of arbitrary classical decoders
allowed to depend on the *individual* label. Stochastic decision rules do
not improve the success probability of row- or column-wise maximization.
The same lower bound holds for the sum of conditional Shannon entropies
(in nats) and the two conditional Gini impurities. Thus even a balanced
noisy measurement with arbitrarily many weak effects, viewed in unrelated
input and output charts, cannot approximate a two-way deterministic
classical channel through all the true windings with super-polylogarithmic
accuracy. The averaged claim does not exclude individual perfectly readable
labels.

## Almost-perfect decoding self-tests projectivity

Write $d_l=e_{J|I}+e_{I|J}$. At any fixed label select one row-optimizing
and one column-optimizing decoder, resolving ties deterministically. With
joint probability at least $1-d_l$ both guesses succeed (union bound). Such
pairs form a partial *matching*, since each row and each column has at most
one successful joint guess. Their total trace overlap is at least $N(1-d_l)$.
If $\bar d=\mathbb E_l d_l$, choose a single label with $d_l\le\bar d$.
On each of its matched edges, for $C_i=W_l A_i W_l^*$,
$$2\operatorname{Tr}(B_j C_i)\le
\operatorname{Tr}(B_j^2)+\operatorname{Tr}(C_i^2)$$
by $\|B_j-C_i\|_{HS}^2\ge0$. Since neither row nor column repeats,
the two fixed POVM unsharpnesses
$$\kappa_A=1-N^{-1}\sum_i\operatorname{Tr} A_i^2,\qquad
\kappa_B=1-N^{-1}\sum_j\operatorname{Tr} B_j^2$$
satisfy $0\le\kappa_A+\kappa_B\le2\bar d$.
This conclusion is independent of every later label and involves no
number-of-outcomes factor.

For clarity we give the full rounding argument, an application of the
finite POVM rounding step in the predecessor checkpoint
`14785b600c`, stage24/primitive,
`native_high_rank_structural_charge_blocks_and_true_log_clock_transport_v2.md`
§2 (SHA256 `2f8b93602452eb84065ced13d956cb6ed373bd9f41ba571912f519d4d58a8a24`).
Threshold $A_i$ at $1/2$ to get $Q_i$. The scalar inequality
$|1_{x\ge1/2}-x|\le2x(1-x)$ on $[0,1]$ implies
$\sum_i\|Q_i-A_i\|_1\le2N\kappa_A$. Also $Q_i\le2A_i$, so by two positive
trace comparisons $\operatorname{Tr}(Q_iQ_j)\le4\operatorname{Tr}(A_i A_j)$.
The sum of these quantities for $i\ne j$ is at most $4N\kappa_A$ by the POVM
identity. Choose orthonormal columns per $Q_i$ and put them side by side.
Their number differs from $N$ by at most $2N\kappa_A$. If there are too
many delete exactly the excess. For the shortened synthesis matrix $T$,
the Gram difference satisfies $\|T^*T-I\|_{HS}^2\le4N\kappa_A$:
orthogonality holds within each group, and deleting columns only removes
squared inner products. Since the domain has dimension at most $N$, extend
its polar isometry across its kernel to an isometry $Z$. Squared singular
value comparison gives $\|Z-T\|_{HS}^2\le\|T^*T-I\|_{HS}^2$. The group
projections $P_i=Z_i Z_i^*$ are orthogonal; subtracting the shortened
original column projections costs in total trace norm at most
$\sqrt{2N}\,(\sum_i4\|Z_i-T_i\|_{HS}^2)^{1/2}$ by the rank bound and
Cauchy–Schwarz. Add the complementary projection as one extra outcome (with
zero corresponding original effect), of rank at most $2N\kappa_A$.
The resulting **complete** projective measurement with possibly zero
individual outcomes satisfies
$$N^{-1}\sum_i\|P_i-A_i\|_1\le C\sqrt{\kappa_A}.$$
The same construction applies once to $B$ and yields $Q'_j$. A balanced
marginal remains balanced with margin at least $\epsilon/2$ for all large
$N$ whenever $\bar d$ is sufficiently small depending only on $\epsilon$.
Indeed each rank mass changes by no more than the total normalized trace
error, including any new outcome.

## Uniform transfer and consequences

Changing to the two rounded measurements perturbs each entire joint law in
$\ell^1$ distance by at most $C\sqrt{\bar d}$, uniformly in $l$. To see this,
for a Hermitian difference $D$ and any POVM $H_j$ use
$\sum_j |\operatorname{Tr}(H_j D)|\le\sum_j\operatorname{Tr}(H_j |D|)
=\|D\|_1$. Telescope the change of source and target; both other measurements
in these two terms are complete. Appending zero outcomes causes no problem.
The optimal success $\sum_i\max_j p_{ij}$ is 1-Lipschitz in joint $\ell^1$,
as is its reverse. For each conditional probability vector $u$,
$$1-\max u\le1-\sum u^2\le1-(\max u)^2\le2(1-\max u).$$
Thus the averaged two-sided Gini $g_l$ of the rounded experiment in the
ragged theorem is at most $\bar d+C\sqrt{\bar d}$. Its established lower bound
$c(\log N)^{-P_0}$ forces $\bar d\ge c'(\log N)^{-2P_0}$. The case of
$\bar d$ bounded below by a fixed small constant already suffices. For the
unrounded experiment the same scalar inequalities and $-\log u\ge1-u$
show that the entropy and Gini conclusions follow directly from the
decoding bound, without any continuity claim for Shannon entropy in an
unbounded alphabet.

**Boundaries.** No restriction on high-rank instruments follows for an
arbitrary displaced input state: the joint law used here is that of the
maximally mixed state with the stated positive effects. A singleton output
can always be predicted in one direction; the large-atom $(N-1,1)$
example in the projective special case shows why balance matters.
This is a native lower bound for outcome uncertainty, not the fixed-pin
spectral pair statistic, a convergence theorem, or a full tensor gap.
