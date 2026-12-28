# The same native power for arbitrary measurement devices: linear decoding-risk transfer

In the two-POVM notation of `native_arbitrary_povm_bidirectional_entropy_floor.md`,
let $d=\mathbb E_l g(E,F;W_l)$. The labels may have any finite probability law.
Use the top-$N$ eigenvalue selection followed by square polar completion in §2
of that proof. The resulting PVMs $P,Q$ are **fixed**, have exactly the original
labels (some with zero projections), and are in the same Hilbert space. On the
original and rounded probability simplices, put
$$H_l^2=\sum_{ij}\big(\sqrt{p_{ij}(l)}-\sqrt{p'_{ij}(l)}\big)^2,$$
with no factor $1/2$. Then, with the original impurity notation,
$$\sup_{W\in U(N)} H_W^2\le8(\alpha_E+\alpha_F)\le16d.\tag{1}$$
In particular for **any** two events $S_1(l),S_2(l)$, chosen separately for
each label and not required disjoint, writing $x$ and $y$ for their
total probabilities averaged over the *same* label law before and after rounding,
$$\sqrt y\le \sqrt x+\sqrt{32d}.$$ 
The reverse inequality with $x,y$ interchanged also holds. This is a rare-event
comparison, unlike continuity in total variation; a rare event of mean $O(d)$
remains rare at the same order. For an individual event one omits $\sqrt2$.

**Proof.** Write $N\alpha_E=N-\sum_i\operatorname{Tr}E_i^2$.
The selected weighted eigenvector columns $T$, their polar unitary completion
$V$, their summed selected mass $S=\operatorname{Tr}TT^*$, and $L=N-S$
satisfy $L\le N\alpha_E$ and $\|T-V\|_{HS}^2\le L$. Recall why:
the uniform fractional selector $(\lambda_a)$ for the effect eigenvalues
has total weight $N$ and score $\sum_a\lambda_a^2$, bounded by the score $S$
of the largest $N$ entries; furthermore $TT^*\le I$ by positivity, so
$(1-\sigma)^2\le1-\sigma^2$ for every singular value.
Set $P_i=V_i V_i^*$. Every selected column in group i of V lies in $P_i$,
therefore
$$\sum_i\|(I-P_i)T_i\|_{HS}^2
   \le\sum_i\|T_i-V_i\|_{HS}^2\le L.$$
Since $E_i\ge T_iT_i^*$,
$\sum_i\operatorname{Tr}(P_i E_i)\ge S-L=N-2L$. Now
$E_i^{1/2}\ge E_i$ yields
$$\sum_i\|E_i^{1/2}-P_i\|_{HS}^2
    =2N-2\sum_i\operatorname{Tr}(P_i E_i^{1/2})\le4N\alpha_E.\tag{2}$$
The corresponding output bound uses $F,Q$. For any unitary W the absolute
Hilbert--Schmidt norms of $A_{ij}=F_j^{1/2} W E_i^{1/2}/\sqrt N$ and
$C_{ij}=Q_j W P_i/\sqrt N$ are exactly $\sqrt{p_{ij}}$ and $\sqrt{p'_{ij}}$.
Differences of these norms are bounded by the norm of the difference. Split
the latter through $F_j^{1/2} W P_i$. In the sum of squared differences,
completeness $\sum F_j=I$ performs the sum over j in the first term;
$\sum P_i=I$ performs the sum over i in the second. The two-term
squared triangle and (2) give $H_W^2\le8(\alpha_E+\alpha_F)$. The
original §1 Hilbert--Schmidt Cauchy--Schwarz bound
$\sum p_{ij}^2/s_j\le N^{-1}\sum\operatorname{Tr}E_i^2$ and its swapped
version give $\alpha_E+\alpha_F\le2d$. This proves (1).
Restrict the arrays of square-root probabilities to the chosen events,
stack the two (even if overlapping), and take the norm in the joint
direct sum over event, outcome and label weighted by the given label law.
The triangle inequality now proves the event estimates.

Apply this to the two failure sets of MAP decoders (one in each direction)
for the *original* measurement pair at each label. Their total averaged
failure $x$ is at most $2d$ since $1-\max v\le1-\sum v^2$ for every
conditional distribution. Thus $y\le(\sqrt2+\sqrt{32})^2d=50d$. In the
rounded system the optimized total error is no greater than $y$, and
$\mathbb E g(P,Q;W_l)$ is at most that optimized total error since
$1-\sum v^2\le2(1-\max v)$. We proved the general same-ensemble bound
$$\mathbb E g(P,Q;W_l)\le50\,\mathbb E g(E,F;W_l).\tag{3}$$
This compares possibly rare optimal decoding errors, not all nonlinear
functionals of the distribution.

For the literal native winding $N=41^n$, physical $\tau=10^{-80}$, and
all broad squares of the source ragged projective theorem (SHA256
`be02e65ee9952ae0f8c3d3fc01c7461e7d0fef53c70b708e4466bb8878ce841d`),
either balanced POVM marginal stays balanced at margin $\epsilon/2$ for
the rounded PVM when $d$ is sufficiently small depending only on
$\epsilon$. For example, by (1) the two laws have $\ell^1$ distance at most
$2H_W\le8\sqrt d$ (factor difference of squares and Cauchy--Schwarz).
Every single marginal mass changes by at most this much. Apply the
ragged theorem to $P,Q$ and (3): the arbitrary-POVM floor is at least
$c_{\epsilon/2}(\log N)^{-P}/50$ for the **same exponent P**
as at balance $\epsilon/2$ in the projective theorem. The case $d$ bounded
below by a fixed small constant is automatic for large N. The original
optimal sum of the two error probabilities is at least $d$ and the
conditional Shannon entropy sum is at least $2d$. This linear transfer
is stronger than the squared-power result obtained solely from TV continuity.

**Scope and credit.** The top-rank selection and tracial POVM repair are
the preceding measurement argument's inputs, not a new claim of priority
for POVM orthogonalization; see its credit to de la Salle (2022). The
linear-risk consequence additionally uses (2) and the uniform direct
sum of square-root measurement probabilities. The native conclusion is
conditional only on the stated inputs of the separately reviewed ragged
theorem; no claim of an arbitrary moment gap, BGS, unbalanced rank uniformity,
or a measurement on arbitrary non-tracial states is made.
