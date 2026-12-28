# Entropy-free coherent union of actual static histories with many true relinks, allowing arbitrary singletons

**Registry:** BGS-TRACE-1926. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Companion to the reviewed static partial-partition transfer theorem** (`native_static_singleton_partition_transfer_and_soft_switch_obstruction.md`, exact initial SHA `e5c08c206eaf2e65a92e11de6cccff1b6cc656e3f0ce47ccf50f92b2f36e2378`). Its finite-coordinate slice transfer gives a small norm on every genuine relink block even if other classes are singleton. We use that already established one-transition bound to control a much larger **coherently summed union**: relinks may be arbitrarily located and all singleton births/deaths or other benign changes are hidden, with no exponential number-of-calendars multiplier. No arbitrary calendar-dependent weights on the hidden data and no unmarked static bound are implied. This proof depends on the full exact equality resolution; replacing the hidden complete sum by absolute path weights would invalidate it.

## 1. Complete exact equality resolution and relink-bit operators

Use the actual native static exterior \(S=S_0\) of TRACE1450/1452 on \(\mathcal R=\{(i,j):i\ne j\}\), dimension D_R=N(N−1), and \(V=S^{\otimes r}\) for fixed r≥2. Every coordinate tuple in this tensor product has a **unique** exact equality partition π of its 2r underlying generator-coordinate labels. Let \(E_\pi\) be the coordinate orthogonal projector onto all tuples with that exact equality partition (labels of different classes distinct). Empty patterns can have the zero projector. There are at most the fixed Bell number \(M_r\) of 2r possible partitions, and
\[
        E_\pi E_\sigma=0\quad(\pi\ne\sigma),\qquad
        \sum_\pi E_\pi=I_{\mathcal R^{\otimes r}} .             \tag{1}
\]
All singleton-containing patterns are included. Call an adjacent pair π,σ a **relink** if some non-singleton class of π and some non-singleton class of σ overlap but are not the same class. More generally the bit predicate may also count an unchanged common class of size ≥3 across the two dates (a persistent higher class). The companion transfer theorem proves, for each such lossy pair,
\[
             \|E_\sigma V E_\pi\|\le C_r\sqrt{p_N},             \tag{2}
\]
where \(p_N=\max|U_{ij}|^2\le C N^{-\alpha}\), fixed \(0<\alpha\le1\), actual TRACE1366. Its proof uses the precise static slice error and a genuine crossed shared label involving at least one size≥2 class (or the adjoint direction). A birth from free singleton legs and death into them without overlapping unequal non-singleton classes are deliberately not counted as relink; the companion soft switch theorem and our all-distinct rank obstruction show why such changes cannot be blindly assigned (2).

Define two **actual fixed matrices** on the full exterior tensor (use the relink predicate alone, or its union with the persistent higher-class predicate throughout; all estimates below hold for either fixed choice):
\[
 B_N=\sum_{\pi,\sigma:\operatorname{relink}(\sigma,\pi)}
                        E_\sigma V E_\pi,\qquad
 C_N=\sum_{\pi,\sigma:\neg\operatorname{relink}(\sigma,\pi)}
                        E_\sigma V E_\pi=V-B_N .               \tag{3}
\]
By (1) the last equality is exact. All coefficients are zero or one; these matrices partition the actual matrix entries according to a deterministic predicate on their input/output labels. Since r is fixed, triangle inequality in (2) gives
\[
             \|B_N\|\le\delta_N:=C_r M_r^2\sqrt{p_N}
                  =O_r(N^{-\alpha/2}),\qquad
             \|C_N\|\le1+\delta_N .                              \tag{4}
\]
We do **not** assume C_N is a contraction. This small per-edge norm excess is explicitly accounted for.

For any number l of successive edges and any prescribed binary word \(\beta\in\{0,1\}^l\), use \(X_1=B_N,X_0=C_N\). The exact product \(X_{\beta_l}\cdots X_{\beta_1}\) is the coherent signed sum over all actual l-edge label paths whose successive exact equality partitions have precisely those relink-status bits. This follows by expanding (3) and using (1) at consecutive shared dates: all products with inconsistent intermediate partitions vanish, and every actual label path satisfying the bit constraint appears exactly once. In particular every other equality-pattern choice, including all singleton appearances and disappearances not creating a relink, is left unrestricted **inside** this matrix product. These paths' scores are not summed in absolute value. If β has k ones, the product norm is bounded by
\[
                \delta_N^k(1+\delta_N)^{l-k}.                \tag{5}
\]
This is the key reduction: the number of hidden calendars does not multiply the bound. Deterministic coordinate projections at specified dates can also be inserted in the chronological product without changing the norm bound, since they commute with the partition projectors and have norm at most one. They may impose arbitrary datewise coordinate exclusions, but not a general path-dependent extra weight. In addition any uniformly bounded scalar coefficient depending **only on the bit word** is permissible when summing products over β.

This also describes the combinatorial unresolved cases. A transition without relink has the property that any overlapping non-singleton classes of adjacent partitions are exactly identical. Thus a non-singleton class either persists unchanged into the next date or disappears with all its members becoming singletons; any newly born non-singleton class uses singleton legs only at the previous date. There may be simultaneous births and deaths on disjoint leg sets, and a class may reappear later with changed membership after intervening singleton dates. A calendar with few relinks therefore can still have arbitrarily many such free births/deaths; no inference is made that it is almost constant or almost balanced in every date. Formula (3) includes the complete hidden sum of these benign transitions.

## 2. Macro-time relink-rich union, without an entropy multiplier from hidden calendars

Fix \(a,b>0\) and \(aN\le l\le bN\), and set \(K=\lceil lN^{-\alpha/4}\rceil\). Use (5) and sum over binary words with k≥K. The operator norm of the **union sum** is at most
\[
 \begin{split}
 \sum_{\beta:\,\#1\ge K}
       \|X_{\beta_l}\cdots X_{\beta_1}\|
 &\le (1+\delta_N)^l\sum_{k\ge K}\binom lk\delta_N^k\\
 &\le \exp(l\delta_N)\sum_{k\ge K}
                 \left(\frac{e l\delta_N}{k}\right)^k\\
 &\le \exp(l\delta_N)\sum_{k\ge K} N^{-\alpha k/8}
   \le \exp[-c K\log N] .                                  \tag{6}
 \end{split}
\]
Indeed for k≥K the base e l δ_N/k is O_r(N^-α/4)≤N^-α/8 for large N. Moreover lδ_N=O(l N^-α/2)=o(K log N); absorb the geometric-series factor into a smaller c>0. This is uniform in the indicated actual clocks. The same estimate applies if any prescribed subset of the bit words is retained, or fixed bounded coefficients multiply the bit products. The polynomial factor from a trace of a bounded terminal gate is harmless since K grows as a positive power of N. In particular this estimate is not limited to a list of exponentially few **full** partition calendars, because every retained bit word sums exponentially many hidden patterns and path labels coherently.

For simultaneous r closed static words take the trace of the product with l=m. Its exact chronological expansion requires cyclic consistency of the starting and ending partitions; that consistency is automatic in the trace by (1). Thus (6) bounds the genuine signed sum in \(\operatorname{Tr}(V^m)=(\operatorname{Tr}S^m)^r\) over all paths with at least K cyclic genuine relinks, irrespective of how many other singleton or soft transitions occur. The dimension factor is at most \(D_R^r\le N^{2r}\), still absorbable in (6). Again these are selected sums of actual complex products, not a probability transition statistic or an estimate on the unmarked moment.

## 3. Direct one-copy static trace with chronological folding and free seams

For actual one-copy \(\operatorname{Tr}S^m\), fix r disjoint chronological blocks of d consecutive static steps, separated by deterministic free seams of lengths b_j≥0, with \(m=rd+\sum b_j\), \(d\asymp N\) for fixed r. As in the reviewed static full-partition calendar theorem, fold the r block records by their common column date h=0,...,d−1. At each column the tensor's exact equality partition is the one of its 2r actual generator-leg labels. Count relinks only between **consecutive internal columns**, not between last and first through the folded cyclic closure. With l=d−1, the selected one-copy signed subtotal for a bit word β is exactly
\[
 \operatorname{Tr}_{\mathcal R^{\otimes r}}
       \left[R_r F\,X_{\beta_l}\cdots X_{\beta_1}V\right].    \tag{7}
\]
Here R_r is the fixed cyclic permutation of the r tensor factors in the orientation satisfying \(\operatorname{Tr}[R_r(A_r\otimes\cdots\otimes A_1)]=\operatorname{Tr}(A_r\cdots A_1)\), F the tensor product of norm-one free seam powers of S in their chronological positions, and the initial V is the first step into the first column with its partition unspecified. Expanding (3) inserts that first column's relevant projectors automatically; later shared partition projectors enforce the correct calendar without imposing any relation through the terminal seam/cyclic tensor swap. Formula (7) also follows directly by expanding the rank-one coordinate records before folding. All r block label histories and seams in this formula are those of the original static word. R_r,F,V are norm one, and their presence does not alter (5) or (6).

Consequently for any fixed macroscopic block placement and free seams as above, choosing \(K_N=\lceil(d-1)N^{-\alpha/4}\rceil\), the exact signed subtotal over the union of **all** one-copy static histories whose folded column list has at least K_N true relinks is bounded in absolute value by \(\exp[-c K_N\log N]\), after absorbing \(N^{2r}\) into the exponent. The same holds for any selected subset of bit words, fixed bounded bit-dependent coefficients, or predetermined coordinate date cuts. This can be summed in a polynomially weighted Heisenberg band or over polynomially many prescribed layouts as signed sums with bounded multiplicity; unidentified overlapping unions of different layouts require their own accounting. Every hidden equality pattern with singleton classes and arbitrary birth/death counts is permitted inside the included bit words. **This is not** a bound for arbitrary subsets of microscopic paths or arbitrary selected subsets of the hidden equality calendars sharing one bit word, because cancellations within the aggregated matrices B_N,C_N are used. Nor does it bound the surviving few-relink sector, where extensive soft changes or fully distinct runs may occur.

## 4. Logarithmic persistent same-sign block union with arbitrary hidden other classes

A separate block aggregation deletes long persistent same-sign equalities even if the remaining legs undergo arbitrarily many benign changes. On r fixed replicas there are only \(J_r=2\binom r2\) possible same-sign pairs of legs from different exterior replicas. For each such chosen pair a let \(Q_a\) be the coordinate projection requiring its two generator labels equal, with all other endpoints left free (outside own exterior restrictions). The companion singleton theorem gives a uniform two-step gap \(\rho_*<1\) for this same-sign pair persistent through three consecutive columns, even with other fixed coordinate subprojections. This applies to the partial equality partition with exactly that pair and all other legs singleton, not just to an exact full equality pattern. Equality of a persistent class of size≥3 implies at least one of these same-sign equalities persists, by the pigeonhole principle on the two signs.

Split the d chronological columns in the folded tensor into disjoint deterministic windows of length \(L=\lceil C\log N\rceil\), leaving a final shorter window unmarked. In one full window define the **bad event** to be the existence of some same-sign pair a whose equality holds in every one of its L columns. For each individual a the signed window operator is \((Q_a V)^L\); the first step lands in Q_a, with L−1 internal transitions. Its norm is at most \(\rho_*^{\lfloor(L-1)/2\rfloor}\). Any nonempty intersection of a's events over the window has the same bound, because its window projector at every date is the product of those commuting coordinate projections and hence a subprojection of one specified persistent pair. Inclusion-exclusion over this **fixed finite** list of J_r events therefore gives the signed union window operator \(Y\) with bound
\[
        \|Y\|\le (2^{J_r}-1)\rho_*^{\lfloor(L-1)/2\rfloor}
                      =:\eta_N .                            \tag{8}
\]
This is the actual sum over the hidden coordinate histories in that window where at least one pair persists; every such path is counted once by the Boolean inclusion-exclusion identity. The complementary window operator is exactly \(V^L-Y\), with norm ≤1+η_N, not presumed a contraction. The same definitions can include other deterministic coordinate subprojections in the window if the corresponding unrestricted/complement norm bound is adjusted using their norm-one product.

Choose C sufficiently large, depending on any requested fixed A>0 and fixed r/map, so \(\eta_N\le N^{-A-2r-3}\) for all large N. Across n=\(\lfloor d/L\rfloor=O(N)\) consecutive disjoint full windows, the binary product decomposition (bad Y or complement) exactly partitions all paths by their window-status bits, regardless of which pair witnesses a window or what happens at other dates. The sum of norms of the signed products with at least one bad window is bounded by
\[
          (1+2\eta_N)^n-(1+\eta_N)^n
                   \le n\eta_N (1+2\eta_N)^{n-1}
                   =O(N^{-A-2r-2}).                          \tag{9}
\]
The final short free window, folded cyclic closure and seams have norm one as in (7). Multiplying by the trace dimension ≤N^{2r} gives O(N^{-A}) for the entire actual signed union of these grid-bad windows. Unlike summing over arbitrarily overlapping run intervals, here the **windows are disjoint** and existence over the finite possible pairs inside each window is treated by exact inclusion-exclusion. No uncontrolled overlap multiplicity occurs.

Deleting this rigorously small signed union leaves a selected sector in which no same-sign equality run of length ≥2L consecutive columns can be present: any such run contains an entire full grid window. This statement concerns the complement of the deleted grid-bad union; it does not assert that every arbitrary subset of that union (including the exact event of a ≥2L run) has small signed score by itself. The same applies to persistent higher classes. This separate deletion leaves short repeated birth/death pulses and the surviving mostly balanced/all-distinct static paths entirely unresolved. Equations (6) and (9) address different types of strong observations and may be applied to prescribed scores; an arbitrary intersection or union of their nonlocal masks is not asserted small without accounting for that overlap.

**Dependencies/novelty.** Actual static unitarity and exact folded trace TRACE1450/1452 and TRACE1911, actual pmax TRACE1366, companion singleton relink matrix estimate. The additional mechanism is the complete orthogonal exact partition resolution and binary coarse transfer decomposition; hidden benign switches enter C_N exactly once with norm ≤1+o(1), so no exponential full-calendar entropy cost. No new external theorem or probability model. The actual unmarked static canonical limit and pair tightness are still open.
