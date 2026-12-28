# Mixed encodings, excess prior mass, and one-leg discrimination at the physical dimension threshold

Use exactly the broad native box, physical tower and constants of
`native_postmeasurement_information_uncertainty.md` (SHA256
`deaa6b05a04f7e67aedb4c42426cc05e65a8b5c559d6f183f62a277619a1c1a5`).
Let $A_i$ be an arbitrary input POVM, now **not required to have rank one**.
Equivalently prepare state $A_i/\operatorname{Tr}A_i$ with prior
$r_i=\operatorname{tr}A_i$; the average state is $I/N$. Ignore zero priors.
For any finite fixed measurement on the transported states, with any
optimal classical decoder allowed full knowledge of the winding label
after detection, denote the mean input-identification error by $e$. Put
$$\eta=\sum_i(r_i-1/N)_+.$$
There is a dimension-independent constant $C$ such that
$$e+\eta\ge C^{-1}k_N,\qquad k_N=c(\log N)^{-P},\tag{1}$$
where $k_N$ is the native bidirectional coarse-probing floor at fixed
balance $1/2$. In particular *all* tracial mixed ensembles whose priors
are at most $1/N$ obey a genuine one-direction uncertainty bound for
**every number of output symbols**. No uniformity of the priors below
$1/N$ is required.

To prove this, choose $l_0$, the reference POVM $B_i=W_{l_0}A_iW_{l_0}^*$,
and the good reference decoder $h$ as in the pure source. Its coarsening
$G_i=\sum_{j:h(j)=i}F_j$ gives
$\sum_i\operatorname{tr}(B_iG_i)\ge1-e$ and
$$\kappa:=1-\sum_i\operatorname{tr}B_i^2\le2e.$$
Here and throughout $\operatorname{tr}=\operatorname{Tr}/N$. Select
a top eigenvalue $\lambda_i$ and unit eigenvector $v_i$ in each effect;
write $H_i=\lambda_i v_i v_i^*$, $D_i=B_i-H_i\ge0$.
With $t_i=Nr_i=\operatorname{Tr}B_i$,
$\operatorname{Tr}B_i^2\le\lambda_i t_i
\le\lambda_i+(t_i-1)_+$, using $\lambda_i\le1$. Therefore the total
rank-one truncation loss satisfies
$$\tau=\sum_i\operatorname{tr}D_i\le\kappa+\eta.\tag{2}$$
No lower spectral gap or purity of the top eigenvalue is assumed, and ties
are arbitrary.

For each j let $a_{ij}=\langle v_i,F_jv_i\rangle$; it is a stochastic
readout from i to j. Compare with the **actual complete POVM**
$\widehat F_j=\sum_i a_{ij} B_i$. Its positive submeasurement
$F_j^-=\sum_i a_{ij} H_i=\sum_i \sqrt H_i F_j\sqrt H_i$ has a stacked
amplitude over i. As in the pure source, $1_{i=h(j)}\sqrt F_j$ and
$\sqrt F_j\sqrt B_i$ differ in summed squared normalized HS norm by at
most $2e$. The latter and $\sqrt F_j\sqrt H_i$ differ by exactly $\tau$
in this squared norm since $H_i$ is a spectral top component and
$(\sqrt B_i-\sqrt H_i)^2=D_i$. Both comparisons hold after right
multiplication by $W_l\sqrt{A_k}$ and summation over k, by completeness.
Following the failure event of the original decoder and summing over labels,
the root of its averaged failure mass on the positive submeasurement is
therefore at most $(1+\sqrt2)\sqrt e+\sqrt\tau$. Passing from the
submeasurement to $\widehat F$ adds at most $\tau$ to the averaged failure
probability: total missing probability is exactly $\tau$ at *every* l,
because the full ensemble input sums to identity and $\sum_j a_{ij}=1$.
Since this detector is a postprocessing of B, its best input decoding cannot
beat direct B. Hence
$$e_B\le[(1+\sqrt2)\sqrt e+\sqrt\tau]^2+\tau
 \le 2(1+\sqrt2)^2 e+3\tau.\tag{3}$$

Both marginals of the true $A\to B$ table $q_{ki}$ at each winding are
$r_i$ as lists. Throw away, only in the following comparison, cells whose
row or column prior exceeds $2/N$. Those marginal masses total at most
$2\eta$ per chart since $r_i\le2(r_i-1/N)$ there; discarded joint mass
is at most $4\eta$. On the retained cells subtract the *same*
$N\sum_{ret}q_{ki}^2$ from each directional collision sum. For the input
marginal the positive remainder, supported by $t_k<1$, is at most
$$\sum_{k:t_k<1}r_k(1-t_k)\le\kappa,$$
since $\operatorname{Tr}A_k^2\le t_k^2$ there. The absolute negative
remainder for $1<t_k\le2$ is at most $\sum r_k(t_k-1)\le2\eta$.
The same estimates hold on the opposite marginal. The discarded cells
contribute an amount between 0 and $4\eta$ in either direction, since
$q_{ki}^2/r_k,q_{ki}^2/r_i\le q_{ki}$. Thus the full two directional
collision sums differ by at most $\kappa+6\eta$. The directional Gini
for decoding the input is at most $2e_B$ in expectation, so
$$\mathbb E_l g(A,B;W_l)\le 2e_B+\kappa/2+3\eta
 \le [4(1+\sqrt2)^2+13]e+9\eta.\tag{4}$$
When $\eta\le1/4$ and $N\ge4$, $\max r_i\le1/N+\eta\le1/2$.
The bidirectional native floor now proves (1); larger $\eta$ already
suffices for large N. This is a linear tolerance on the *excess
over dimension capacity*, not a bound requiring small square-root TV
at each output of a cardinality-growing apparatus.

**Nontracial mixed and entangled sources.** Take arbitrary bipartite
preparations $S_i$ of total mass one, one-body marginal $R$,
$\delta=\|R-I/N\|_1$, actual priors $p_i=\operatorname{Tr}S_i$.
The support-whitening of `native_entangled_charge_local_readout.md`
(SHA256 `62a15125621bf740c6d21b4e4c674d952d0a1094e4d114dbffb6c16e0ce045ce`)
constructs $A_i$ with $\sum|r_i-p_i|\le\delta$, and joint Hellinger
distance at most $\sqrt\delta$ for every winding and detector. In particular
$\eta\le\eta_{act}+\delta$, $\eta_{act}=\sum_i(p_i-1/N)_+$.
The reference one-way error is at most
$(\sqrt{e_{act}}+\sqrt\delta)^2\le2e_{act}+2\delta$, by applying the
actual optimal decoder to the reference experiment and using the direct-sum
triangle. Thus (1) gives
$$2e_{act}+\eta_{act}+3\delta\ge C^{-1} k_N.$$ 
The second leg can evolve arbitrarily by trace-preserving channels.
For the predecessor's genuine rank-$d$ two-positive packet $E$ at its common
moving fibre (stage24 structural charge theorem, exact source
`2f8b93602452eb84065ced13d956cb6ed373bd9f41ba571912f519d4d58a8a24`),
$\delta\le C_1\sqrt\varepsilon$ on either leg. For any orthogonal
decomposition of E into $K$ equal-rank preparations ($K\mid d$), priors
are $1/K$ and $\eta_{act}=(1-K/N)_+$. In particular for $d\ge N$, *any*
orthobasis of E ($K=d$) has on either one leg, after the actual physical
$W_l(\theta)^{\otimes2}$, a mean input-identification error at least
$c'(\log N)^{-P}-C'\sqrt\varepsilon$, for **every** fixed one-leg measurement,
no matter how many output labels it has, and arbitrary classical postprocessing
after learning l. This includes the critical regime $d/N\to1$. If $d\gg N$,
the elementary dimension bound $e_{act}\ge1-N/d$ for d equiprobable states
in dimension N is stronger; the new bound is not offered in place of it.
The same formula applies to the actual ragged charge labels with their real
$\eta_{act}$; no small-excess assertion is made for them without an independent
bound on their ranks. Nothing here restricts joint two-leg readouts or quantum measurements chosen
after learning the winding; the full native BGS target is not settled.
