# All-copy uncertainty for arbitrary soft local encodings with correlated native windings

Retain the joint-instrument protocol, arbitrary degree t, and arbitrary
coordinatewise-winding correlations (including one identical winding on all
copies) of `native_correlated_windings_extensive_measurement_entropy.md`
(SHA256 `af11d81f1f7676bb7408c4fc98db9c47c2cc9955477b1a38ccdad39f9f7fa9f4`).
Now on each site a choose **any** finite tracial-average ensemble $A_{a,i}$:
these are arbitrary, not necessarily rank-one or orthogonal, POVM effects.
The independent input prior is $r_{a,i}=\operatorname{Tr}A_{a,i}/N>0$
and conditional density $A_{a,i}/(Nr_{a,i})$. Define
$\eta_a=\sum_i(r_{a,i}-1/N)_+$. For every collective POVM with classical
outcome J and afterwards the full native winding-vector information L,
$$H(I^t\mid J,L)\ge c t(\log N)^{-P}-C\sum_a\eta_a.\tag{1}$$
In particular this holds without additive losses for all tight pure-state
ensembles and indeed for all mixed ensembles with $\max_i r_{a,i}\le1/N$
at each site. A residual memory of dimension $d_M$ and subsequent general
label-adaptive quantum decoding subtracts at most $\log d_M$ from (1).
The error term is not needed to interpret the stronger finite geometric
formula below, which holds for any priors. If the right side is negative
only its nonnegative part is informative.

Fix two proof draws L and $L'$ of the whole correlated vector as in the
basis theorem, and write $X_{a,i},Z_{a,k}$ for the corresponding actual
conjugates of $A_{a,i},A_{a,k}$. Define their genuine local
nonnegative overlaps
$$c_{a,ik}=\|\sqrt{X_{a,i}}\sqrt{Z_{a,k}}\|_{op}^2.$$
One has the finite information-exclusion inequality
$$
2H(I^t\mid J,L)\ge
 \sum_a \mathbb E_{l_a,l_a'}\sum_k r_{a,k}
             [-\log\max_i c_{a,ik}].\tag{2}
$$
This invokes **Coles--Piani, PRA 89 (2014), 022112,
arXiv:1307.4265, Theorem 5 equations (23)--(25), Lemma 6 (27) and
(28)--(29)**, now the finite arbitrary-POVM result, not just Theorem 2
for orthonormal bases. With trivial side systems it bounds the sum of
measurement entropies in two POVMs X and Z from below by the state-weighted
sum of $-\log h_k(Z,X)$, where $h_k=\|\sum_i X_i Z_k X_i\|_{op}$.
Lemma 6 gives $h_k\le\max_i\|\sqrt{X_i}\sqrt{Z_k}\|_{op}^2$.
There are no infinite log singularities on positive-trace outcomes
(all X effects summing to I cannot all be orthogonal to a nonzero Z).
Changing their logarithm base rescales nats only.

On the joint $N^t$ fibre the two tested POVMs are the actual tensor products
of these local effects. Multiplicativity of the operator norm on finite
Hilbert tensor products and independent maximization over the complete
product outcome indices give exact factorization of the maximum at
each k-string. The same tracial posterior identity as in the basis source
holds also for soft effects: the conditional law of the input given $(j,L)$
is the outcome law of the tensor POVM $\otimes X_{a,i_a}$ on the single
possibly entangled normalized detector effect $F_j/\operatorname{Tr}F_j$.
Averaging these states with their actual outcome probabilities returns
$I/N^t$. Each reference k-string now has its proper *product prior*
$\prod_a r_{a,k_a}$, not a uniform probability. Average the global
Coles--Piani inequality to obtain (2). There is no separate independence
of the physical windings in this calculation.

For a fixed reference local draw $l'_a$, its proper POVM $Z_{a,k}$ is one
admissible fixed pre-revelation detector. The joint probability at local
label l is $p_{ik}=\operatorname{tr}(Z_k X_i)$. Put
$m_k=\max_i p_{ik}/r_k$ (site indices suppressed) and
$v_k=\max_i c_{ik}$. Positivity and the unnormalized HS bound give
$$v_k\le\min\{1,\max_i\operatorname{Tr}(Z_k X_i)\}
     =\min\{1,Nr_k m_k\}.$$
When $Nr_k\le1$, $1-v_k\ge1-m_k$; otherwise at most
$\min\{1,Nr_k-1\}$ can be lost. Summed against $r_k$ this loss is at
most $2\eta_a$: for $1<Nr_k\le2$, $r_k(Nr_k-1)\le2(r_k-1/N)$;
if $Nr_k>2$, $r_k\le2(r_k-1/N)$. Hence
$$\sum_k r_k(-\log v_k)\ge
\sum_k r_k(1-v_k)\ge e_{I|J}(l)-2\eta_a.$$
An alternate exact bound, useful when many outcomes have very small prior,
is
$$\sum_k r_k(-\log v_k)\ge
 H(r_a)-\log N +\sum_k r_k(-\log m_k)
 \ge H(r_a)-\log N+e_{I|J}(l).\tag{3}$$
Apply the true arbitrary mixed-ensemble one-way theorem (exact source
`24fe0fb1ad1442984febd3c279631a103ef109a4db5ac6b86f53e7ac5f38747d`)
 to the mean over l at every fixed reference $l'_a$:
$\mathbb E_l e_{I|J}(l)+\eta_a\ge c_0(\log N)^{-P}$. Insert into (2)
to obtain (1) with e.g. $c=c_0/2$, $C=3/2$. The full finite formula and
(3) additionally retain the local prior-entropy contribution whenever it
improves (1). For pure tracial ensembles the rank-one condition enforces
$Nr_{a,i}\le1$ for every i; no uniformity of those weights is required.

The residual-memory deduction is the elementary conditional KL dimension
bound in the basis source, which applies unchanged to mixed inputs
and arbitrary prior. This is independence of the *preparation symbols*,
not of the geometry or times. The independent proof pair of joint winding
draws has only been used to compare reference measurements. No exponential
guessing-probability, all-order physical spectral gap, or evaluation of
the original fixed-map trace is asserted.
