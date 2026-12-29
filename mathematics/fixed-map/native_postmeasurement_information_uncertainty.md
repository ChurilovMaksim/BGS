# Postmeasurement-information uncertainty for all tight pure-state encodings

**Theorem.** On the actual $41^n$ physical tower, fixed literal coupling
$10^{-80}$, and the same all-base translated broad winding square as the
arbitrary-POVM bidirectional floor (SHA256 `e47738cce06ed4a22f2b3f0bf9cff95c5378261aecdb22f411ad2c13e7f166bb`),
take *any* finite pure-state ensemble $r_i,u_i$ with $r_i>0$,
$\|u_i\|=1$, and $\sum_i r_i u_i u_i^*=I/N$. These encodings may be
nonorthogonal, overcomplete, and of unbounded cardinality. The physical state
at label $l$ is $W_l u_i$. Perform *any* fixed finite POVM $F=(F_j)$, without
knowing $l$, then allow an arbitrary classical decoder of the input label i
using *both* the detector outcome j and $l$. The minimum mean probability of
incorrect identification is at least $c(\log N)^{-P}$, uniformly in both
ensembles, **with no cardinality cap on the detector, no uniform prior on
i, and no requirement to predict j from i**. Here P is the exponent of the
two-way theorem at fixed balance $1/2$. This includes every uniformly
chosen true orthonormal basis. The finite reduction below does not require
the decoder to be common across the windings. It is an uncertainty
statement with information revealed after the measurement, not a claim that
the states cannot be distinguished by a quantum measurement *chosen after*
the unitary label is known.

**Finite one-way to two-way conversion.** Write $A_i=Nr_i u_i u_i^*$,
a rank-one POVM; zero labels may be added/dropped freely. For $p_{ij}(l)=
\operatorname{tr}(F_j W_l A_i W_l^*)$ and decoder $d_l(j)$ take the optimal
input-recovery error $e_l=1-\sum_j p_{d_l(j),j}(l)$, $e=\mathbb E_l e_l$.
Choose one label $l_0$ with $e_{l_0}\le e$, and put
$B_i=W_{l_0}A_iW_{l_0}^*$ and $h(j)=d_{l_0}(j)$.
$B$ is a fixed, possibly overcomplete, rank-one measurement. The self-test
at this label is
$$\sum_j\operatorname{tr}(F_j B_{h(j)})\ge1-e.$$
The coarsening $G_i=\sum_{j:h(j)=i}F_j$ is a POVM. Positivity of
$\sum_i\|G_i-B_i\|_2^2$ and $\sum_i\operatorname{tr}(G_i^2)\le1$ imply
$$\kappa=1-\sum_i\operatorname{tr}(A_i^2)
       =\sum_i r_i(1-Nr_i)\le2e.\tag{1}$$
In particular near-perfect readout forces flat *size-biased* prior weights
even if given very many tiny weights.

For each j replace the unknown detector effect by the Lüders-compressed
effect
$$F'_j=\sum_i \sqrt{B_i}\, F_j\,\sqrt{B_i}
      =\sum_i \langle v_i,F_j v_i\rangle\, B_i,\qquad v_i=W_{l_0}u_i.$$
The equality is the rank-one condition. Thus $F'$ is an **actual stochastic
postprocessing of the same single fixed** POVM $B$, not a family of
measurements depending on the test label. The matrix of stochastic
coefficients has row sums one. We compare F and $F'$ at *every* label by
embedding each true measurement amplitude at slot $i=h(j)$:
$$\sum_{j,i}\|1_{i=h(j)}\sqrt F_j-\sqrt F_j\sqrt{B_i}\|_2^2
  =2-2\sum_j\operatorname{tr}(F_j\sqrt{B_{h(j)}})\le2e.\tag{2}$$
The norm here is normalized HS. The identity follows by summing $\sum_i B_i=I$;
the inequality uses $0\le B_i\le\sqrt{B_i}$. For any winding $W_l$, multiply
each amplitude difference on the right by $W_l\sqrt{A_k}$ and sum its squared
norm over all input labels k. Completeness $\sum_k A_k=I$ leaves the bound
unchanged. For each k,j the original coordinate vector over i has squared
norm $p_{kj}(l)$, and the Lüders vector has squared norm
$\operatorname{tr}(F'_jW_l A_kW_l^*)$. On the failure set of the original
decoder use the triangle inequality in the direct sum over k,j,i and l
(using the averaging law of l). The averaged failure probability for the
same decoder on $F'$ is at most $(1+\sqrt2)^2 e$. Data processing: conditional
on the result of B, draw j according to the given stochastic postprocessing,
then apply the old decoder. This simulates $F'$ exactly. Optimizing a
deterministic decoder for B can only improve this success. So the mean
input recovery error $e_B$ for B is at most $(1+\sqrt2)^2e$.

We must still compare the two directions of the *B* experiment: equal
marginals alone would not ensure equal Gini losses for unequal weights.
Both its marginal vectors are **exactly the same $(r_i)$**, all $r_i\le1/N$
since each $A_i\le I$ is rank one. For any table $q_{ki}$ with these marginals,
$$0\le\sum q_{ki}^2(1/r_k-N)\le \sum_k r_k(1-Nr_k)=\kappa,$$
since $\sum_i q_{ki}^2\le r_k^2$; the identical bound holds with
$1/r_i-N$. Thus each directional collision sum lies in
$[N\sum q_{ki}^2,N\sum q_{ki}^2+\kappa]$ and both differ by at most
$\kappa$. Since the conditional Gini for recovering k from i is at most
twice the optimal conditional error, the mean two-sided Gini for
the pair $(A,B)$ satisfies
$$\mathbb E_l g(A,B;W_l)\le2e_B+\kappa/2
       \le[2(1+\sqrt2)^2+1]\,e.\tag{3}$$
Apply the existing bidirectional native floor to these two common measurements;
both are balanced because $r_i\le1/N$. This gives the theorem with the same
logarithmic exponent, no adaptation of B once $l_0$ is fixed, and without
restricting the original detector F. With no native hypothesis the finite
conversion (3) holds on any finite unitary ensemble on $\mathbb C^N$.

**Scope and credit.** The operational task is classical state discrimination
with postmeasurement information; no priority is claimed for that concept
or for quantum measurement postprocessing. The result is a native winding
lower bound and a finite reduction using tight pure preparations. It does
not assert the same conclusion for arbitrary mixed high-rank sparse labels
or nontracial average states. A label-dependent *quantum* measurement before
detection can decode every transported orthobasis exactly by rotating its
basis back. If the tested ensemble is the identity with only one label, the
same orthobasis with its own measurement has zero error. No two-copy moment
or original BGS statistic is evaluated.
