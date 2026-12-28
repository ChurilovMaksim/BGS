# Actual protected static transpose Wick sector: Poisson collision calendars at Heisenberg clocks

**Registry:** BGS-TRACE-1927. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Eleventh-wave complementary actual theorem.** The fully collided static partition theorem leaves constant balanced pairings and low-switch calendars alive. A large protected subfamily can now be evaluated exactly asymptotically: complete transposition pairings of an even number of static exterior replicas. Their true signed microscopic amplitudes are positive products, and the exact-distinct constant calendar has a nontrivial survival factor at Heisenberg length. Cross-pair generator-label collisions have an actual multitype Poisson law and are asymptotically isolated in time. This produces the full coefficient (2q−1)!! on the union of the weak complete-transpose pairings and a precise positive obstruction to deleting every bounded switch-count fully collided calendar. It does not evaluate arbitrary longer balanced permutation cycles, singleton-label sectors, or the full unmarked static trace.

## 1. Native setup and distinction between a weak and an exact calendar

Use the unchanged literal static exterior \(S=S_0\) of TRACE1450/1452 on \(\mathcal R_N=\{(i,j):1\le i,j\le N,\ i\ne j\}\), \(L_N=N(N-1)\), in an exact kick-generator eigenbasis. Keep odd N and the literal tau=10^-80. The actual static unitary is adjoint-symmetric in its exterior matrix-unit coordinates:
\[
        S_{(j,i),(l,k)}=\overline{S_{(i,j),(k,l)}}.              \tag{1}
\]
For clarity this adjoint symmetry is exact: the antilinear involution X↦X* commutes with Ad U, preserves the centered kick-diagonal and exterior spaces, hence intertwines every block of the static Schur formula D+C(I−A)^{-1}B and its real-coefficient inverse. On exterior matrix units it transposes (i,j), giving (1) in the indicated orientation. This is the maintained exact adjoint symmetry (TRACE1450/1452 and the fully collided companion). Write \(P=|S|^{\circ2}\) for its genuine doubly stochastic transition, with columns input and rows output. TRACE1452 gives a fixed \(\rho<1\) singular contraction on the uniform constant complement and, writing \(P_N=|U|^2\) in the actual one-body generator basis and \(p_N=\max(P_N)_{ij}\le C N^{-\alpha}\), fixed alpha>0,
\[
 \max_{p}\sum_q|P_{pq}-(P_N\otimes P_N)_{pq}|,
 \quad\max_q\sum_p|P_{pq}-(P_N\otimes P_N)_{pq}|
                  \le C\sqrt{p_N}.                             \tag{2}
\]
Here the tensor comparison is restricted to exterior row and column pairs. Equation (2) is the explicit row/column absolute sum estimate in the proof of TRACE1452, stronger than mere operator norm. These are maintained actual static inputs, not flatness or fictitious independence of Floquet phases.

Let r=2q be an even fixed number of simultaneous static replicas, q>=1 fixed. A **weak complete-transpose matching** \(\pi\) is a perfect matching of the r replica indices, requiring at every date the two exterior labels in each matched replica pair to be transposes of one another. Each matched pair is represented by the exterior label in its lower numbered replica; the other is its transpose. Thus using \(\Omega=\mathcal R_N^q\) and \(Q=P^{\otimes q}\), every microscopic product of static amplitudes obeying this matching, including any additional once-counted calendar restriction, is exactly
\[
     \prod_{t=0}^{m-1}Q_{x_{t+1},x_t}\quad (x_m=x_0),\qquad x_t\in\Omega, \tag{3}
\]
by (1). In particular all these microscopic products are nonnegative, and the sum over one weak matching is \(\operatorname{Tr}Q^m=(\operatorname{Tr}P^m)^q\). There is no new positivity assertion about paths outside these complete-transpose matchings. A general balanced pairing of the 2r positive/negative generator legs can have longer cycles and need not be a complete-transpose matching.

For fixed q, the dimension \(D=|\Omega|=L_N^q\) is polynomial in N. Let e=D^-1/2 times the all-ones vector and J=ee^*. Since P is doubly stochastic and contracts its centered space by rho, its tensor Q is also doubly stochastic and
\[
          \|Q-J\|\le\rho,\qquad \|Q^m-J\|\le\rho^m.           \tag{4}
\]
This follows by the invariant constant/centered tensor decomposition, no diagonalizability. Consequently the positive total mass in (3) is \(Z_m=\operatorname{Tr}Q^m=1+O(D\rho^m)\), uniformly for m in any fixed positive Heisenberg band \(aN\le m\le bN\). Normalize (3) by Z_m to define the actual positive law of closed words for this one weak matching. This is a genuine amplitude identity inside that selected sector, not a Markov model for the other signed words or a trace of |S^m|².

A state in Omega has 2q generator labels, two distinct endpoints per pair. For every unordered pair of different copies u<v and for each choice of their two endpoint coordinates, let E_e be the equality event of those two endpoints. There are \(J_q=4\binom q2=2q(q-1)\) such types. Let C=union_e E_e be the union event of at least one cross-pair collision. The **constant exact equality calendar** of the selected transpose pairing has all its 2q different balanced class labels distinct at every date; equivalently the weak matching plus no C at every date. It is an exact partition subprojection (not just within-class equality). If q=1 no cross collision is possible, J_q=0, and all statements below reduce to the exact positive trace tending to one.

## 2. Rare collision budget in the actual stochastic exterior

For the uniform stationary law on Omega, each different complete pair is independent uniform on ordered distinct two-label choices. Every endpoint has uniform marginal. Hence \(\pi(E_e)=1/N\) for each cross-pair type. Any two distinct such types have joint probability \(O_q(N^{-2})\): among the 2q indexed coordinate variables, two different equality edges make a forest with two edges and reduce the independent count by two. Thus the number of assignments satisfying both equalities and internal distinctness is at most \(N^{2q-2}\), while the stationary denominator is \([N(N-1)]^q\ge c_q N^{2q}\). Contradictory within-pair constraints merely give zero. In particular
\[
 \pi(C)=1-\frac{(N)_{2q}}{[N(N-1)]^q}
             =\frac{J_q}{N}+O_q(N^{-2}),\qquad
 \pi(C_{\ge2})=O_q(N^{-2}),                                    \tag{5}
\]
where C_{>=2} means at least two distinct equality types occur at the same date, and \((N)_{2q}=N(N-1)\cdots(N-2q+1)\) for sufficiently large N. The expansion follows either by the intersection bound and finite inclusion-exclusion or the product logarithm. All probabilities in (5) are for the uniform stationary *state* law, not yet for the closed-word law.

We also need a uniform, much smaller than one, bound on conditional collisions **from every state and in reverse time**. For one copy of the static exterior and any input (i,j), its next first endpoint marginal at k is
\[
 \sum_{l:l\ne k}P_{(k,l),(i,j)}
 \le (P_N)_{ki}\sum_{l}(P_N)_{lj}+C\sqrt{p_N}
 \le p_N+C\sqrt{p_N}.
\]
The second endpoint marginal is analogous. For reverse transitions (P^T) use the row error in (2) and the unit row sums of P_N. Thus in either orientation the maximum possible atom of either endpoint at the next time, even from a fixed current exterior state, is at most \(C'\sqrt{p_N}\). For the tensor Q, conditioned on its entire current state, different copies evolve independently (the exact tensor of the transition, not an independence assertion on signed paths). The conditional chance of equality between one endpoint from different copies is at most this maximum atom, by summing the other endpoint's probability. Finite union over types shows, with \(\delta_N=C_q\sqrt{p_N}=O_q(N^{-\alpha/2})\),
\[
 \max_x\Pr_Q(x_{next}\in C\mid x)\le\delta_N,
 \quad \max_x\Pr_{Q^{\mathsf T}}(x_{next}\in C\mid x)\le\delta_N.  \tag{6}
\]
This is the needed no-cluster bound. A stochastic singular gap by itself would not imply it for the particular rare set C. No lower bound on transition probabilities is used.

For e_C=1_C e, (6) and double stochasticity imply
\[
  \|Q e_C\|_2^2,\ \|Q^*e_C\|_2^2\le\delta_N\pi(C).            \tag{7}
\]
Indeed each coordinate of either nonnegative vector is at most delta_N / sqrt D, and the sum of its coordinates is |C|/sqrt D. Multiplying max by sum yields (7). The adjoint of the real stochastic matrix is its transpose. Both orientations matter for the spectral perturbation below.

## 3. Uniform generating-function eigenvalue by a two-block argument

For complex marks \(z_e\) with |z_e|<=1, one per J_q type, define
\[
 f_{\mathbf z}(x)=\prod_e z_e^{1_{E_e}(x)},\qquad F_{\mathbf z}=\operatorname{diag}f_{\mathbf z},\qquad T_{\mathbf z}=F_{\mathbf z}Q .
\]
At z_e=0 adopt z^0=1. The multiplier equals one outside C, has modulus at most one everywhere, and |f−1|<=2. It follows directly by finite expansion of the product that
\[
  a_{\mathbf z}:=\langle e,T_{\mathbf z}e\rangle
      =\mathbb E_\pi f_{\mathbf z}
      =1+\frac{\sum_e(z_e-1)}N+O_q(N^{-2}),                    \tag{8}
\]
uniformly on the closed polydisc. All higher terms in the expansion have at least two distinct type indicators and hence total expectation O_q(N^-2) by (5); the number and magnitudes of coefficients are bounded at fixed q. For q=1 simply T=Q and all formulae exact with empty sums.

Write the exact complex block matrix on \(\mathbb Ce\oplus e^\perp\) as \(T_{\mathbf z}=\left(\begin{smallmatrix}a&c^*\\ b&D_c\end{smallmatrix}\right)\), where the off-diagonal row functional c^* is not required to be the adjoint of b. Since F is a contraction and Q contracts centered input, \(\|D_c\|\le\rho\). Also
\[
  \|b\|\le\|(F-I)e\|\le 2\sqrt{\pi(C)},\qquad
  \|c\|\le\|Q^*(F^*-I)e\|\le 2\sqrt{\delta_N\pi(C)}.        \tag{9}
\]
For the second inequality use coordinatewise positivity of Q^*, domination by 2Q^*e_C, and (7); terms from replacing F by I vanish in the off-diagonal constant-to-centered pair since Q,Q^* fix e. The nonnormal centered block need not have an orthonormal eigenbasis; its operator norm alone controls the resolvent.

Fix \(\rho'=(1+\rho)/2<1\). Any eigenvalue with |lambda|>=rho' satisfies the exact Schur complement equation
\[
       \lambda=a+c^*(\lambda I-D_c)^{-1}b.                    \tag{10}
\]
Indeed lambda I−D_c invertible by Neumann series, and block determinant or direct elimination gives the equation with algebraic multiplicity. On this outer annulus the correction is bounded by \(\eta_N=C\pi(C)\sqrt{\delta_N}\) with fixed C, from (9) and the resolvent norm <=1/(rho'−rho). Since a tends to 1 uniformly, for sufficiently large N the closed disk |lambda−a|<=2 eta_N lies in |lambda|>=rho'. Equation (10)'s right hand side maps that disk into itself. The resolvent identity bounds its Lipschitz constant there by \(C'(\pi(C)\sqrt{\delta_N})<1\): two resolvents have norms at most 1/(rho'−rho), so their difference norm <=|lambda−lambda'|/(rho'−rho)^2. The elementary contraction fixed-point principle therefore gives a unique solution in the disk (if eta_N=0 the right side is constant a and the result immediate). Its algebraic multiplicity is one: derivative of the analytic correction has absolute value <1 in the disk and the determinant factor det(lambda I−D_c) is nonzero. Any eigenvalue with modulus >=rho' necessarily lies in the same disk by the bound on (10), so all remaining eigenvalues have modulus <rho'. This proves, uniformly for the full marked polydisc,
\[
 \lambda_{\mathbf z}=1+\frac{\sum_e(z_e-1)}N
                   +O_q(N^{-2}+N^{-1}\sqrt{\delta_N}),        \tag{11}
\]
with precisely one exterior eigenvalue and no conditioning of eigenvectors required. For nonnegative real marks the distinguished eigenvalue is real by conjugation and near 1; we do not need a separate Perron theorem. This is a second-order-small coupling estimate even though the operator norm of F−I can equal one or two.

At m∈[aN,bN], the near-1 complex logarithm gives, uniformly |z_e|<=1,
\[
 \lambda_{\mathbf z}^m
   =\exp\left(\frac mN\sum_e(z_e-1)
                  +O_q(N^{-1}+\sqrt{\delta_N})\right).
\]
The far algebraic trace has modulus <=D (rho')^m by Schur eigenvalue trace identity, regardless of nonnormality. It follows that
\[
 \boxed{\quad \operatorname{Tr} T_{\mathbf z}^m
       =\exp\left(\frac mN\sum_e(z_e-1)\right)+o(1)\quad}       \tag{12}
\]
uniformly on the entire marked closed polydisc and the positive macroscopic clock band. The o(1) can be bounded by C_q(N^-1+sqrt(delta_N))+D(rho')^m. This is a genuinely complex generating-function estimate for the actual selected positive signed path weights, not a probabilistic independence ansatz.

## 4. Poisson counts, exact-distinct survival, and isolated partition switches

For a closed word in the chosen weak matching let K_e count the dates t (cyclic t mod m) where E_e occurs. The exact expansion of the chronological trace \(\operatorname{Tr}(F_{\mathbf z}Q)^m\) multiplies the actual weight (3) by \(\prod_e z_e^{K_e}\) (a destination mark occurs once per date around a closed path). Divide by Z_m=1+o(1) to obtain the probability generating function of (K_e) under the actual weak matched closed-word probability. Thus (12) proves uniform joint convergence in total variation of these integer counts to **independent Poisson variables of means m/N**, one for each of the J_q types:
\[
 \left\|\mathrm{Law}_{m,N}((K_e)_e)-\bigotimes_{e=1}^{J_q}\mathrm{Pois}(m/N)\right\|_{\rm TV}\longrightarrow0
                   \quad(aN\le m\le bN).                     \tag{13}
\]
To justify TV rather than merely pointwise generating functions, use Fourier coefficient extraction on the unit polytorus: uniform (12) gives uniform convergence for each fixed count vector. A fixed finite box captures all but arbitrarily small target Poisson mass uniformly mean<=b and fixed J_q; summing the finitely many convergence bounds gives the same for the actual tail by normalization. Let the box grow after N. This proves (13), including at zero coordinate counts; no statement about a growing q is made.

Setting all z_e=0 in (12), the signed score of a **constant exact complete-transpose equality calendar** is
\[
     \boxed{\quad Z^{\mathrm{exact}}_{\pi}(m)
          =e^{-J_q m/N}+o(1),\qquad J_q=2q(q-1).\quad}         \tag{14}
\]
This is precisely the trace of the killed transfer on the assignments with all 2q generator class labels distinct: F_0 is E=1_{C^c}, and trace (E Q)^m equals trace (E Q E restricted to ran E)^m by cyclic expansion. It computes a protected constant balanced sector, with a nontrivial survival factor for q>=2. For q=1 the exact matching score is Tr P^m→1.

The collision dates are typically isolated and of a single type, even in the cyclic closed-word law. By (4) the distribution of any one state at a prescribed date is \((Q^m)_{xx}/Z_m\). Its total probability of C_{>=2} differs from stationary pi(C_{>=2}) by O(D rho^m)/Z_m, so a union over all m dates gives O(m/N²)+o(1)=o(1). For adjacent collision dates including the cyclic last-to-first adjacency, the probability for a given pair of neighboring times is exactly
\[
 Z_m^{-1}\operatorname{Tr}(1_C Q 1_C Q^{m-1})
  = Z_m^{-1}\bigl[\langle e,1_C Q 1_C e\rangle+O(D\rho^{m-1})\bigr]
  \le Z_m^{-1}\bigl[\pi(C)\delta_N+O(D\rho^{m-1})\bigr].     \tag{15}
\]
The trace error uses operator norm contraction and trace bounded by dimension times norm. Sum over m adjacent pairs and use (5),(6): O(delta_N)+o(1). Therefore with probability 1−o(1), no date has multiple simultaneous cross-collision types and no two collision dates are adjacent cyclically. The number J of dates with at least one cross collision then equals sum_e K_e, hence has law tending in TV to Poisson(J_q m/N) by (13) (or directly mark C). These conclusions are uniform on the band.

The original exact generator equality partition calendar for this weak matching is balanced on every date outside C. At an isolated date with one collision type, exactly two of the originally distinct balanced pair classes merge (one class of multiplicity 4, still all other pair classes); thus that date is nonbalanced. Since each such date has two neighboring balanced dates and no two such dates are adjacent, its exact cyclic calendar has **exactly two switches** incident to that date. On the high-probability event just proved, number of nonbalanced dates is J, number of cyclic switches is 2J. Hence for each fixed j>=0, the union of exact equality calendars *inside this one weak complete-transpose matching* with j nonbalanced dates and 2j switches has signed score
\[
            e^{-J_q m/N}\frac{(J_q m/N)^j}{j!}+o(1).           \tag{16}
\]
The contribution of exceptional multi/adjacent configurations is o(1) by positivity of all weak-matching products. This gives a true non-negligible family of every fixed switch count 2j for q>=2 and any fixed positive band (the mean bounded away from zero). It is consistent with the earlier deletion of high-switch counts and a positive fraction of nonbalanced dates. It rules out a blanket assertion that every nonzero switch count among fully collided calendars has negligible signed total. The statement concerns the once-counted subfamily within a chosen weak matching and the exact equality calendar only; it is not an absolute weight inequality for arbitrary signed paths outside that sector. No claim for odd switch counts of general fully collided sectors follows.

## 5. All complete-transpose matchings, their overlap, and residual barriers

There are \(M_q=(2q-1)!!=(2q)!/(2^q q!)\) perfect matchings of the original r=2q replica indices. Their weak matched signed sums each equal Z_m→1 by exact adjoint symmetry. They are not disjoint as microscopic path sets, so simply adding them would require a correction. For any two different matchings choose one replica whose matched partners differ. A path satisfying both weak matchings at a given date then has the same exterior label on those two partners (because both are transposes of the chosen replica's label). Under the first matching those partners belong to two different complete pairs. Thus its representative tuple has a cross-pair endpoint collision on that date (possibly after reversing the representative orientation). If both weak matching constraints hold throughout, C occurs at every date of the first matching's representative closed word. The total positive weight of this latter event is \(\operatorname{Tr}[(1_C Q 1_C)|_C]^m\le D\delta_N^m\): its maximum row and column sums are bounded by delta_N in (6), so Schur gives operator norm at most delta_N. This is uniformly negligible, in fact exponential on m log N scale. The positive microscopic weights under each matching are exactly the same original signed product on their intersection. Since M_q fixed, the union can be counted once with pairwise overlap subtraction (pointwise, total multiplicity minus one is bounded by the number of intersecting pairs). We obtain the genuine signed sum over the union of all weak complete-transpose matchings:
\[
                    \boxed{\quad M_q+o(1).\quad}             \tag{17}
\]
The constant exact complete-transpose calendars of different matchings are disjoint (there are no incidental endpoint equalities to enable a second partner); thus their union signed score is \(M_q e^{-J_q m/N}+o(1)\). More generally apply the same tiny-overlap error to the subfamilies with j nonbalanced dates and 2j switches of (16), yielding \(M_q e^{-J_q m/N}(J_q m/N)^j/j!+o(1)\) for their once-counted union, each fixed j. These are actual positive contributions in the specified subset of the full signed r-replica static word expansion. They display the Wick matching coefficient with a resolved rare-collision partition refinement, rather than a heuristic count of protected constant states.

No sum over all balanced leg permutations, none of the other possibly surviving low-switch fully collided calendars, and no singleton-rich histories has been evaluated here. The full signed unmarked static trace or its nonstationary complement is not an incoherent positive Markov quantity. Even if arbitrary weak complete-transpose matchings are evaluated to (17), other calendar scores can have either sign and may overwhelm or cancel this contribution. Furthermore subtracting the stationary eigenspace from the full unmarked trace does not canonically subtract a chosen microscopic path family. The actual pin equivalence of TRACE1450/1451 is for the full weighted trace, not for individual static equality masks. The result therefore does not prove a Gaussian trace limit or the pinned canonical pair scalar. It computes a protected Wick sector and a native finite-switch barrier, isolating more precisely what must still be controlled among nontranspose and singleton-rich sectors.

**Dependencies and proof boundary.** Maintained native TRACE1452 (exact row/column absolute transition comparison, pmax, doubly stochastic singular gap), exact static adjoint symmetry TRACE1450/1452, and elementary tensor/stochastic/Schur algebra. No new external mathematical theorem, changed coupling, phase model, or fictitious measurement law for the signed complement. The finite controls and Lean kernels accompanying this result are constituent checks only, not a formalization of the full operator theorem.
