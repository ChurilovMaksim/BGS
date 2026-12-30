# A hard union of unknown energy covers escapes the true fixed-coupling clock

Let $U_N=e^{iN\tau A_N}M_N$, $\tau=10^{-80}$, on the native tower, $a_i$ the energy labels of any generator eigenbasis, and $m/N$ in a fixed compact subinterval of $(0,\infty)$. A shore word $X=(X_0,\dots,X_{m-1})$ is **$q$-coverable at width $s$** if all its visited energies $\{a_{X_j}\}$ fit in at most $q$ closed real intervals of length $s$. Centers are chosen *after* seeing that entire word. Let $\mathcal E$ be the exact Boolean event that at least one of the two shores is coverable (or both, or one specified shore). A word is counted once, with its original complex interference sign, regardless of the number of possible covers.

**Theorem.** For each fixed $q\ge1$ there are $s_q,c_q>0$ such that at width $s_q$ the complete true subtotal satisfies, at every indicated clock,
\[
 \left|\sum_{(X,Y)\in\mathcal E}\Psi_\tau(X,Y)\right|
                  \le O_q(N^{2q+2})\exp[-c_q m/(\log N)^2].             \tag{1}
\]
The same estimate holds for narrower common widths, including $s=0$ (at most $q$ distinct exact eigenenergies). In particular no restriction to a preselected finite list of resonant centers or to a sublinear-dimensional pair projector is necessary. For each fixed $\eta>0$, any $d_N$, $\delta_N\ge N^{-1+\eta}$ and fixed $\chi\in C_c^\infty(\mathbb R)$, also
\[
  \sup_m\left|\sum_{\mathcal E}\Psi_\tau(X,Y)
               \chi\!\left(\frac{m^{-1}\sum_j(a_{X_j}-a_{Y_j})-d_N}{\delta_N}\right)\right|
                         =O_{J,q,\eta,\chi}(N^{-J}) \quad\text{for every }J.         \tag{2}
\]
The spectral width may be made a smaller fixed number if necessary, without any change to the event's hard nature. Both (1) and (2) survive summing absolute values over the weighted canonical clocks. These are restrictions on **one shore's entire visited energy range up to $q$ intervals**; most trajectories, including many with small average difference, need not obey them. A smooth central gate is optional in (2), and not replaced by a sharp arbitrary interval or an exact $D=0$ projector.

**A compressed-unitary spectral gap valid for arbitrary subspaces in a few energy bands.** Write $U(h)=e^{ihA_N/N}U_N$ with real $h$. There exist $s_q,c_q,\gamma_q>0$ and $N_q$ such that for every $N\ge N_q$ on the tower, all real $|h|\le \gamma_q N/\log N$, all $q$ intervals of length at most $s_q$, and any orthogonal projection $P$ with range contained in their joint spectral subspace for $A_N$,
\[
         \rho(PU(h)P|_{\operatorname{ran}P})\le 1-\frac{c_q}{(\log N)^2}.           \tag{3}
\]
Rank zero is harmless. There is no operator-norm claim for a single step and no claim that the compression is normal.

For if these constants did not exist, take $s_q=c_q=\gamma_q=1/j$, $N_j\ge j$ along a contradiction sequence, and discard empty intervals or clip centers to the uniformly bounded energy range. For a normalized eigenvector $v\in\operatorname{ran}P$ of the compressed matrix with almost-unimodular eigenvalue $\lambda$, preserving the phase but normalizing its modulus gives exactly
\[
  \|U(h)v-e^{i\arg\lambda}v\|^2=2(1-|\lambda|).
\]
Since $\|U(h)-U_N\|\le |h|\|A_N\|/N$, also $\log N_j\|U_Nv-e^{i\arg\lambda}v\|\to0$. Its pure density has trace-norm invariance error at most twice that vector defect. The **actual** one-copy entropy–rank theorem TRACE2247 applies with $\Lambda=\log6$: any limiting Husimi measure $\nu$ is $F$-invariant and $I_1(\nu)\le(\log6)/2$. For the bounded generator functional calculus, convergence $\langle v,f(A_N)v\rangle\to\int f(g)\,d\nu$ holds for fixed continuous $f$ by polynomial approximation and the ordinary-symbol fixed-product calculus. Taking convergent subsubsequences of the $q$ interval centers shows $g_*\nu$ is supported on at most $q$ limiting points. By the one-copy argument in the geometric half/quarter occupation theorem, every positive-entropy ergodic component has atomless pushforward by $g$: its stable and unstable conditional measures are nonatomic, and each analytic level is a countable union of smooth curves or their subsets, transverse to one foliation locally. Thus every ergodic component of $\nu$, except a null family, has entropy zero. This contradicts $I_1(\nu)\ge h_0-10^{-6}>(\log6)/2$. The named step uses the physical quantization and is not an abstract property of unitaries. The proof gives existence of the width, gap, and onset, not numerical values for them.

**Exact disjoint labeling of the infinitely many possible intervals.** Arrange the distinct finite energies in increasing order. Starting at the smallest visited energy $u_1$, take $[u_1,u_1+s]$ and then start the next interval at the smallest as-yet uncovered visited energy. This greedy procedure uses the least number of closed intervals of length $s$: any first interval covering the least point can be shifted right to start there without losing a visited point, then recurse. Its sequence of left endpoints is unique. For a candidate greedy name $(u_1,\ldots,u_k)$, $1\le k\le q$, each $u_j$ is a distinct physical energy and $u_{j+1}>u_j+s$. Put $B=\bigcup_j [u_j,u_j+s]$. The name occurs **if and only if** all visited energies lie in $B$ and every $u_j$ is visited. Indeed the intervals are disjoint, and the prescribed left endpoints force them successively from the least remaining visited energy. Endpoints equal to the right boundary of a previous interval are already covered; degeneracy of an eigenenergy imposes a single visit to its *whole* eigenspace.

Consequently the single-shore amplitude of this exact name for $U(h)$ is
\[
 \sum_{L\subset\{1,\ldots,k\}}(-1)^{|L|}\,
    \operatorname{Tr}\!\left[(P_{B\setminus\{u_j:j\in L\}}U(h)
                            P_{B\setminus\{u_j:j\in L\}})^m\right].                 \tag{4}
\]
Here $P_E=\mathbf1_E(A_N)$. This is finite inclusion–exclusion over *missing left endpoints* only, not over all possible covers. There are at most $\sum_{k\le q}N^k2^k=O_q(N^q)$ compression terms across all disjoint names. Even after deleting some left endpoints the range remains inside the original $q$ intervals, as (3) requires. Trace of a power is the sum of powered eigenvalues with algebraic multiplicity, also for defective matrices. If $T_{\mathrm{cov}}(h)$ is the complete one-shore amplitude for coverable words, (3)–(4) give
\[
 |T_{\mathrm{cov}}(h)|\le C_q N^{q+1}\exp[-c_qm/(\log N)^2],
 \quad |h|\le\gamma_q N/\log N .
\]
For every unrestricted real $h$ the same finite sum of contractions gives the crude global bound $C_q N^{q+1}$, without asserting an analogous bound on the variation of individual paths.

For one coverable shore the twisted two-word subtotal is $T_{\mathrm{cov}}(h)\overline{\operatorname{Tr}U(h)^m}$ or its conjugate; for both it is $|T_{\mathrm{cov}}(h)|^2$. For the once-counted union it is exactly $2\Re[T_{\mathrm{cov}}(h)\overline{\operatorname{Tr}U(h)^m}]-|T_{\mathrm{cov}}(h)|^2$. This proves (1), uniformly throughout the indicated range of real $h$. To prove (2), Fourier-invert the fixed shape of $\chi$; apart from the center's unit phase each actual twisted sum has $h=(N/m)\xi/\delta_N$. For $|\xi|\le N^{\eta/3}$ this lies in (3) for all sufficiently large $N$ since $m/N$ stays between positive constants. For the remaining $\xi$, bound the exact disjoint decomposition and both shores globally by $O_q(N^{2q+2})$. The Schwartz tail beats every fixed power. This proves (2) without postulating nonnegative physical path weights or interchanging an uncontrolled infinite family of signed events.

The fixed-$q$ result also permits a non-effective diagonal choice $q_N\to\infty$ arbitrarily slowly as necessary, with shrinking widths $s_N$ and (for the unrestricted gate) a bound $O(e^{-\sqrt N})$ obtained by increasing the start of each $q$ stage. This is not a prescribed growth rate or an effective covering algorithm for the residual typical phase. Keeping unions over all quantum labels before summing is essential: a mere sum of independent per-center bounds, or a bound on a smooth majorant of an arbitrary signed Boolean event, would not prove (1).
