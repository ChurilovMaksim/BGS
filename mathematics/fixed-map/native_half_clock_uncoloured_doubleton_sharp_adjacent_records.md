# No spatial colouring even for doubletons: a dimension-free four-leg row/column bound and mass deletion in the actual half-clock proper-period seam

**Status.** This strengthens the sharp-adjacency temporal-anchor theorem `80917883a3e66cc04402db608e2d4527c7ba81c1dd3259aca09906bd64bd8267`; read its fixed physical setup and the elementary impulse-stack estimate in §2. Here the spatial broad projector is the full, entangled, sharp $P=1_{d_2-d_1\in G}$ at **every single date**, including every anchor and witness. No spatial colour or additional pair-wise cutout is needed to eliminate a positive density of even *doubleton* temporal records. A finite-area ordinary Weyl cell is not an exact modular scalar character. The signed result concerns refined paths of TRACE1972, not equality partitions of the original W6 displacements themselves.

Use the tower, true folded half-clock $h=m/2$, and the $b$ disjoint ordered blocks of length $r$, $br\asymp h$, in the companion theorem. In each block observe a chosen single tape (can differ between blocks, fixed within one block). Use its decoder with a common product alphabet and each nonempty coordinate cell contained in a physical torus sup-ball of radius $1/2000$. Decoders can vary arbitrarily with block and date; the cells and paired relabelings need not match geometrically between the different blocks. They must be chosen without looking at future symbols. We require here that the partition at a given block and date is deterministic, independent of **all** other symbols, so both forward and reverse word budgets are available. For each admitted microscopic history let $\pi$ be the exact equality partition of its complete $b$ recorded macrocell words, and write
\[
        J(\pi)=\sum_{B\in\pi, |B|\ge2}|B|.
\]
For every $\epsilon>0$, any bounded complex $|f|\le1$ supported on $J(\pi)\ge\epsilon b$, and every $r\ge C_\epsilon(\log(2N))^4$,
\[
 \boxed{\quad \text{true }k=2\text{ signed sharp-adjacency seam subtotal with }f
           = f(\pi(0))+O\big(e^{-c_\epsilon br/\log^3(2N)}\big).\quad}       \tag{1}
\]
If extra fixed Weyl-submasks remove the zero tuple, the scalar term is instead zero. For just two specified temporal windows and a common cell word constraint, with every other part of the half-clock free subject to the true $P$, the error is at most $D_*^2 C e^{-cr/\log^3(2N)}$ where $D_*=(N^2-1)^2$. In particular any one fixed long pair is already a signed deletion at all orders in the remaining spatial adjacency. A *single* equality partition can be completely interlaced doubletons. Equation (1) controls arbitrary bounded functions on **exact patterns**, not just prescribed disjoint equalities, and pays for all $N$-dependent centers at once. There is no claim about words that are generically all different.

## 1. Unrestricted-interval doubleton gap: project first, sum all centres, then compare the sharp loss

Consider two temporal blocks in which the recorded words must agree. On their four physical traceless tapes and one common date, reorder the factors so that tapes $1,2$ are the respective observed tapes and $3,4$ the respective spatial neighbours from the *same* original two-copy time blocks. At a date let $E_{1,i},E_{2,i}$ be the decoded code-$i$ cells on the two observations. Let $E_{3,i}^{+},E_{4,i}^{+}$ be sup-balls of radius at most $10^{-3}$ containing **all** genuine broad spatial neighbors of $E_{1,i},E_{2,i}$ respectively. These exist because an actual ring displacement in $G$ is at most $4096\sqrt2\tau$ in $Jd/N$ sup coordinates, with $τ=10^{-80}$, and the original radii are $1/2000$. If an observed cell is empty take the rectangle empty. Let $A_t$ be the sum over $i$ of the Cartesian products of the four corresponding Weyl coordinate projectors. This is an orthogonal projection because the observed cells are disjoint on each of tapes $1$ and $2$. The full physical two-block projection $F_t$ imposing only word-symbol equality and both genuine sharp spatial adjacencies is a **subprojection** of $A_t$: no hard-corner or Wiener approximation is implied. Other fixed Weyl refinements may be retained if desired.

Write $H_*=I^\perp$, drop the harmless unrestricted exterior unitary factors, and use $W_4=Q^{\otimes4}$ for four constant physical traceless factors. Over $L$ edges the product with the envelopes $A_t$ expands exactly as
\[
 \sum_u B_1(u)\otimes B_2(u)\otimes Z(u),\qquad
       Z(u)=B_3^+(u)\otimes B_4^+(u),
\]
where $u$ ranges over all $L+1$-symbol words and each one-tape product $B_a$ has the true $Q$ and its prescribed local cuts. Two **operator**, not Hilbert–Schmidt, budgets hold:
\[
       \sum_u B_1(u)^* B_1(u)\le I,\qquad
       \sum_u B_2(u) B_2(u)^*\le I.                                    \tag{2}
\]
The first follows iterating orthogonal one-date sums in forward time, the second by iterating the adjoint chronology in reverse, since all the second tape's code partitions are date-dependent but independent of any prefix or suffix. The following tensor row--column inequality has no dimensional prefactor:
\[
 \left\|\sum_u B_1(u)\otimes B_2(u)\otimes Z(u)\right\|
          \le \left\|\sum_u B_1(u)^* B_1(u)\right\|^{1/2}
              \left\|\sum_u B_2(u) B_2(u)^*\right\|^{1/2}
                      \sup_u\|Z(u)\|.                                  \tag{3}
\]
Indeed factor the sum as the column $x\mapsto ((B_1(u)\otimes I\otimes I)x)_u$, then block diagonal multiplication by $Z(u)$ on spectators, then the row $(x_u)\mapsto\sum_u(I\otimes B_2(u)\otimes I)x_u$. The tensor labels commute in exactly those separate positions. This is one coherent sum over the full code library: replacing it by a Hilbert–Schmidt sum prematurely would introduce $N^2-1$ and yield a weaker scale.

Take $L=3M$, $M=2\lceil A\log N\rceil$ from TRACE1703 §4. Every spectator product over $L$ edges on $H_*$ has squared norm $\le1-c/\log(2N)$, uniformly in its moving balls; this uses the actual native one-copy pinned gap. Therefore the four-copy *entire envelope product*, not just its trace or a selected one-word term, has squared norm $\le1-c/\log(2N)$ by (2)–(3). Apply the impulse-stack inequality of the companion §2 to $F_t\le A_t$ only **after** this all-centre operator estimate. The genuine sharp four-tape product loses squared norm at least $c/\log^2(2N)$ per $L$ edges, and hence at length $r$
\[
 \left\|\sum_u B_{j}(u)\otimes B_{j'}(u)\right\|
       \le C\exp[-c r/\log^3(2N)]                                      \tag{4}
\]
on the tensor product of its two original all-traceless pair spaces. Here $B_j(u)$ are the **uncoloured** sharp two-tape word products, so they generally do not factor over their physical spatial neighbours. Equation (4) includes full sharp masks even inside the long blocks. In particular no illegal monotonicity theorem for products of nested projections is being used.

## 2. Actual chronological seam and arbitrary exact patterns

First impose only the equalities of a partition, not inequalities between different classes. Fold the single $h$-step pair-space chronology into $b$ labelled pair-space block legs, retaining original free gap contractions and the terminal swap in its sole cyclic sewing operator. The finite identity $\mathrm{Tr}(B_b\cdots B_1)=\mathrm{Tr}(S_b^{-1}\bigotimes_j B_j)$ in the matching orientation (the gap contractions and original swap may be multiplied into the ends of blocks) shows the regrouped terminal sewing has operator norm at most one. This is an exact algebraic fold: it does not pretend the original time intervals are independent. First remove mixed flags using the **original** two-leg transitive swap, before auxiliary unfolding. The sector left after the scalar is the single pair space $H_*\otimes H_*$ of dimension $D_*$ and its $b$ block legs.

After regrouping, different equality classes operate on disjoint tensor factors. Singletons simply sum to the full sharp contraction. Doubleton classes have the operator bound (4). For $s=|B|\ge3$ use the elementary uncompared whole-word HS budgets and the true single-prescribed-word two-tape bound (2) of the companion:
\[
 \left\|\sum_u\bigotimes_{j\in B}B_j(u)\right\|
       \le D_* [C e^{-c r/\log^3(2N)}]^{s-2}.
\]
Indeed two factors pay the word entropy by squared HS/Cauchy, and every remaining uncoloured word product is a true sharp contraction for a prescribed observed cell. Since $s-2\ge s/3$ for $s\ge3$ and one doubleton gain accounts for two repeated blocks, the trace bound on the equality sum after scalar removal is at most $D_*^{2b} C^{b}\exp[-c r J(\pi)/(3\log^3(2N))]$. Merge monotonicity of $J$, exact pattern Möbius inversion (absolute coefficients at most $b!$), and summation over at most $b^b$ partitions now give (1). For the single pair there is one block operator (4) on dimension $D_*^2$ and no pattern inversion cost. True cut-to-exact error at the stated scales is exponentially small by the same telescoping contraction argument as in the companion (ignore the analytic suppression for the sole marked difference but retain both exact HS budgets to avoid the unrestricted word count; with just two windows the same two budgets cost at most $D_*$). Thus we really retained a once-counted subfamily of the native proper-period signed fold.

**Boundary.** Exact microscopic positions, arbitrary patterns of nonrepeating words, and the sum over non-proper-period W6 displacements remain uncontrolled. In particular this does not assert that a positive fraction of arbitrarily long imposed macrocell words repeat; there is no such pigeonhole principle at the stated scale. This is an actual signed removal of the repeated-record high-entropy assignment sector *inside the full spatial half-clock aperture*; not a new unconditional bound on the whole half-clock subgroup, $-4/3$, or $V_N$.
