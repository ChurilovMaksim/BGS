# BGS-TRACE-2013: fixed-phase doublet control and the cyclic-port obstruction

Fix \(0<s<1\) **in advance**, in turns. For a simple \(N\ge3\) dimensional
unitary \(U\), let
\[
 V_e=(I+(e^{2\pi i s}-1)ee^*)U,\qquad
 \kappa_N(s)=N^{-1}\max_{\|e\|=1}
  \#\{\text{distinct double eigenvalues of }V_e\}.
\]
Order the native angles in turns and put \(g_j=\theta_{j+1}-\theta_j\)
cyclically, so \(g_j>0,\sum_jg_j=1\). For a cycle matching \(M\), write
\[
 C_L(M)=\sum_{j\in M}g_j,\qquad C_R(M)=\sum_{j\in M}g_{j+1}.
\]
The angles, vector and matching are otherwise deterministic. All limiting
point-process laws below use just one common spatial origin at each pin.
The perturbing seed is **spectrally adaptive, not necessarily native**.

## 1. Exact two-budget law

One has
\[
 \kappa_N(s)=N^{-1}\max\{|M|: C_L(M)\le s,\ C_R(M)\le1-s\}.     \tag{1}
\]
Let \(D_N(b)=N^{-1}\max\{|M|:C_L(M)\le b\}\), the one-sided adjustable
phase budget of TRACE-2008. For \(b=\min(s,1-s)\) one has the uniform,
nonasymptotic comparison
\[
 0\le N\,[D_N(b)-\kappa_N(s)]\le2.                             \tag{2}
\]
The bound does not discard any spectral mass in the limit; the right side
is **two sites**, not two percent or an error proportional to \(N\).
No assertion of optimality is made for this additive constant.

**Why both budgets are necessary and sufficient.** The closed circular
interlacing lifts of TRACE-2008 §1 put the perturbed angles at
\(\eta_j\in[\theta_j,\theta_{j+1}]\) and satisfy
\(\sum(\eta_j-\theta_j)=s\). A double point at \(\theta_{j+1}\) forces
\(\eta_j-\theta_j=g_j\) and \(\eta_{j+1}-\theta_{j+1}=0\).
Thus the first set of gaps costs \(C_L\) and the second consumes \(C_R\)
of the total opportunity to move. The sets are disjoint, double sites
form a matching, and necessarily \(C_L\le s\le1-C_R\).

Conversely impose those full and zero displacements for a prescribed
feasible matching. Give each free gap displacement
\(g_j(s-C_L)/(1-C_L-C_R)\) if the denominator is positive; if zero,
feasibility forces \(s=C_L\) and no free positive gap remains. The
resulting lifts have total displacement exactly \(s\) and include all
prescribed double sites. To realize an arbitrary such closed interlacing
array, replace its displacements \(d_j\) by
\((1-\varepsilon)d_j+\varepsilon s g_j\). For \(0<\varepsilon<1\) these
are strict interior displacements of the **same total** \(s\). Apply the
positive residue inverse in TRACE-2008 §1 on all \(N\) native eigenvalues
to realize the strict array at phase exactly \(s\). Compactness of the
unit sphere at fixed \(N\) gives a limiting port; continuity of the
characteristic polynomial gives the closed target including all
multiplicities. There can be extra double sites at an equality endpoint,
which only helps the lower bound. This proves (1).

**One moving gap, and at most two erased sites.** First suppose \(s\le1/2\).
Every fixed-phase feasible matching is budget-feasible. Choose a matching
\(M\) optimal for \(D_N(s)\), with starts \(j_1<\cdots<j_k\) in cyclic
order. If \(C_R(M)\le1-s\), it already works. Otherwise
\(C_L(M)\le s\le1-s<C_R(M)\). Move the chosen starts one at a time
from \(j_i\) to \(j_i+1\), in the order \(i=1,\ldots,k\). This is initially
a path of **scalar costs**, not an assertion that all intermediate patterns
are matchings. On the segment for index \(p\) the cost is
\[
 S_{p,\lambda}=\sum_{i<p}g_{j_i+1}+\sum_{i>p}g_{j_i}
            +(1-\lambda)g_{j_p}+\lambda g_{j_p+1},\quad 0\le\lambda\le1.
\]
It runs continuously from \(C_L(M)\) to \(C_R(M)\), so some
\(S_{p,\lambda}=s\) (no monotonicity needed).

Think of the disjoint two-index blocks \(I_i=\{j_i,j_i+1\}\) on the
circle. The weighted intermediate cost occupies exactly one unit of
coefficient in each block: the second index in blocks \(i<p\), the first
in blocks \(i>p\), and a fractional split in the pivot block \(I_p\).
For \(k\le2\) the desired additive lower bound is automatic. Otherwise
erase the pivot and its cyclic predecessor as **candidate starts**.
For each remaining block take its occupied index as a start. Its successor
does not belong to the support of the intermediate cost:
* after a first-index start it is the unoccupied second index of the
  same block;
* after a second-index start it either falls in unused space, or is the
  first index of the next native matching block. A second-index start
  comes from \(i<p\); its next block is also of second-index type unless
  that next block is the pivot. The latter case was erased with the
  pivot's cyclic predecessor. A wrap cannot turn the prefix into a
  first-index block at this step, since \(i<p\le k\).

All remaining starts are distinct, and the successor map is injective.
As the starts belong to the support and their successors do not, the new
set is a cycle matching. Its left cost is at most \(s\); its right cost
is at most \(1-s\), because the intermediate cost has coefficients in
\([0,1]\), has mass exactly \(s\), and completely avoids these successors.
Erasing a candidate did not change the intermediate cost against which
this disjointness was checked. The matching loses at most two starts.

For \(s>1/2\) reverse the cyclic gap vector: write indices modulo \(N\)
with \(g'_i=g_{-i}\). The matching with starts \(-j-1\) has in the
reversed array the original right and left costs, in that order. The
one-budget optimum is unchanged under a reversal (map \(j\) to \(-j\)).
Thus (1) at \(s\) is the same maximum as (1) for the reversed array at
\(1-s\), and the previous proof gives (2) including its upper bound.

For a finite control, take six normalized gap weights
\((1,9,1,9,1,9)\) divided by 30. At \(s=1/2\) the adjustable-budget
maximum is three double sites, but the fixed phase permits only two:
its only three-edge matchings have left/right costs \(3/30,27/30\) or
the reverse. Selecting starts on the first and fourth gaps gives
\(C_L=C_R=10/30\). Thus the finite equality cannot be claimed without
an integrality loss. The same array has three double sites at \(s=3/30\) but only two at \(s=7/30\) (choose the first and third gaps, giving left/right costs \(2/30,18/30\)); thus even on the first half-turn the exact fixed-phase curve need not be monotone.

## 2. Sharp minimax and full limiting fixed-phase law

By TRACE-2008 (2) and the equispaced example,
\[
 \frac{\max(0,\lfloor Nb\rfloor-2)}{N}
 \le \inf_{\mathrm{simple}\ U}\kappa_N(s)
 \le\frac{\lfloor Nb\rfloor}{N},\qquad b=\min(s,1-s).
 \tag{3}
\]
At the equispaced spectrum each matching of size \(k\) has both costs
\(k/N\); any admissible \(k\le\lfloor N/2\rfloor\) occurs. Hence the
worst-case limiting fixed-phase susceptibility is precisely \(b\),
uniformly in \(s\), with at most two sites of finite slack. At the fixed
half-turn this pairs all but at most five labels even on odd towers; a
bounded number of exceptional labels disappears in a bounded window with
probability \(O(L/N)\) under the common origin.

If the simple native input arrays have a weak common-origin local limit
\(\nu\) which is simple, stationary, and of intensity one, (2) transfers
the entire pressure law of TRACE-2008:
\[
 \lim_{N\to\infty}\kappa_N(s)=D_\nu(\min(s,1-s))
 =\inf_{t\ge0}\{t\min(s,1-s)+P_\nu(t)\}.                       \tag{4}
\]
In particular for Sine₂, with
\(a=\pi^2/9,\ y=(4\min(s,1-s)/(3a))^{1/4}\),
\[
 \lim_{N\to\infty}\kappa_N(s)
 =a y^3-\frac{\pi^4}{675}y^5+O(y^6)
 \quad\text{as }\min(s,1-s)\downarrow0.                       \tag{5}
\]
The \(N\)-limit is first. No uncontrolled two-budget ensemble equivalence,
new sine-gap theorem, or independent endpoint shift has been assumed.
Equation (2) is deterministic and also compares capacities at moving
\(s_N\); (4)–(5) are not an asymptotic relative-error result on arbitrary
diagonals \(s_N\to0\).

## 3. Nonnative cyclic ports: a genuinely bad fixed pin and bad phase average

For any simple input array and any **prescribed** \(s_*\in(0,1)\), choose
maximizing ports \(e_N\) in (1). At phase \(s_*\) there is a positive
limiting lower density of exact double sites by (3). These perturbed laws
cannot have a subsequence converging to a simple point process of
intensity one: if they did, counts in a unit window would converge in
law with unchanged first moment, and hence be uniformly integrable.
At a simple limiting counting measure with atom-free window boundary,
a convergent sequence is eventually free of double sites there, by
isolating its finitely many atoms in disjoint neighborhoods. Thus the
expected number of double sites would tend to zero. Under the uniform
origin this expectation equals their density, a contradiction.

Choose vectors \(e'_N\) cyclic for the given simple input unitary \(U_N\) with
\(\|e'_N-e_N\|\to0\); every full-support eigenbasis vector is cyclic for
a simple unitary, and such vectors are dense in the unit sphere.
Uniformly in all pins \(t\), with \(V_{e,t}=(I+(e^{2\pi it}-1)P_e)U_N\),
\[
 \|V_{e'_N,t}-V_{e_N,t}\|_1
 \le 4\|e'_N-e_N\|=o(1).
\]
Here \(\|P_{e'}-P_e\|_1\le 2\|e'-e\|\), by expanding the difference as
two rank-one outer products. The **prior** BGS-TRACE-364 §1 transport
bound applies: for a common uniform origin, the expected change of a
linear statistic tested by \(f\in C_c^1\) is at most
\(\|f'\|_1\|V-W\|_1/4\). It also controls Laplace differences for \(f\ge0\).
Thus the cyclic perturbed laws at \(s_*\) cannot converge subsequentially
to a simple intensity-one limit either, despite **every finite spectrum
being simple** by strict interlacing. This statement concerns weak limits,
not finite exact doublets of the cyclic port.

The additional uniform phase mixture of these cyclic-port laws cannot
converge to Sine₂, **not merely because a single phase is bad**. Here are
the precise steps, which are the de-averaging principle BGS-TRACE-1877 §1.
Let \(\mu_{N,t}\) be the shifted fixed-phase law, \(\bar\mu_N=\int_0^1\mu_{N,t}\,dt\),
\(G(\xi)=e^{-\langle\xi,f\rangle}\) for \(0\le f\in C_c^1\), and put
\(c=\mathbb E_\nu G\) for the ergodic target \(\nu=\mathrm{Sine}_2\).
Uniform rank-one motion gives \(t\mapsto\mu_{N,t}(G)\) Lipschitz with
constant \(\|f'\|_1\), for the circular phase distance. For a nonconvergent
fixed pin, tightness and convergence-determining Laplace tests give one
\(f\), one \(\delta>0\), and a subsequence with deviation at \(s_*\) at
least \(\delta\). It is at least \(\delta/2\) on a phase arc of length
at least \(\min(1,\delta/\|f'\|_1)\), uniformly there; a nontrivial
test has \(\|f'\|_1>0\). To rule out cancellation of opposite deviations
in the phase average, spatial stationarity and Jensen give, for every
\(L>0\),
\[
 \int_0^1 |\mu_{N,t}(G)-c|^2\,dt
 \le \mathbb E_{\bar\mu_N}\big[(A_L G-c)^2\big],\qquad
 A_L G(\xi)=L^{-1}\int_0^L G(\theta_u\xi)\,du.
\]
If \(\bar\mu_N\Rightarrow\nu\), the right side for fixed \(L\) tends to
\(\mathbb E_\nu[(A_LG-c)^2]\), since \(A_LG\) is bounded continuous.
This tends to zero as \(L\to\infty\) by translation ergodicity of \(\nu\).
The positive arc forces the left side to stay bounded away from zero,
a contradiction. The same argument applies to any converging subsequence
of the annealed laws and to any ergodic simple target of intensity one.

In particular, **if** the original simple array has a Sine₂ limit, this
is a counterexample to the reverse inference “one pinned Sine₂ limit
implies a Sine₂ uniform-phase mixture for every cyclic port.” It does not
contradict the forward implication of TRACE-1877. Neither the constructed
ports nor their phase-twisted unitaries are the prescribed physical port
and prescribed literal map at the target. No nonuniversality of that
literal map, no Heisenberg-time cancellation, and no value of its canonical
scalar statistic is proved.

## Prior mechanisms and verification boundary

BGS-TRACE-2008 supplies the adjustable-budget pressure and sine-gap
asymptotics. The determinant/strict inverse are classical, e.g.
Forrester–Rains, *Jacobians and rank 1 perturbations relating to unitary
Hessenberg matrices*, IMRN 2006, article 48306,
[§4.1, Proposition 6 and Lemma 1](https://arxiv.org/pdf/math/0505552).
The trace-norm stability inequality and its constant above are explicitly
prior BGS-TRACE-364 §1, *Microscopic precision and exact pair-test
stability*; the uniform Lipschitz and ergodic pin-from-mixture argument
are prior BGS-TRACE-1877 §1, *Rank-one de-averaging for the full microscopic
law*. The contribution here is the fixed-phase two-budget characterization,
the uniform two-site conversion, and the resulting adaptive cyclic
counterexample to the converse. Historical high-rank spectral rounding
is not claimed anew. The executable controls cover finite budget arithmetic,
matching/reversal, and the two-site construction, not analytic limits or
the Sine hypothesis for any native array.
