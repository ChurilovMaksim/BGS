# All actual complete-shift terms reduce to Markov word collisions

This result concerns plain equal-word inclusion–exclusion for [the exact physical word-disjoint scalar](physical_no_match_ramp_or_word_disjoint_2026-12-04.md). This treats every raw inclusion–exclusion subset with at least one **actual complete shift**, even when proper windows on the other shifts increase its final canonical rank. A complete shift here means that the windows selected for that shift cover its entire cyclic clock; it is not a shift that happens to be implied transitively by the complete equality graph. No conditioning on the marked number of proper strips is made. The result removes an entire unmarked positive-rank sector from the pair problem, not the complement with no selected complete shift.

The guarded predecessor-mismatch no-match scalar is connected to this unguarded word-disjoint expansion by the exact decomposition in §4. This theorem is not an assertion about simply deleting all complete-containing terms directly from the guarded expansion.

Use the physical unitary \(U_N\) at fixed coupling, write \(P_{ab}=|(U_N)_{ab}|^2\), and suppose the verified bistochastic entry cap \(\max P\le C/N\). Let \(L=\lceil(\log N)/8\rceil+1\). For a protected equality projection \(X\), write \(\langle X\rangle_m\) for its actual summed two-root trace amplitude at time \(m\). For fixed bounded weights supported on \(m\le2N\), the total normalized weighted contribution of the **positive canonical ranks** in the raw sector with at least one selected complete shift is \(O(N^{-2})\), including all short times; for \(m\ge L\) it is at most \(\exp[-(1/16-o(1))(\log N)^2]\) by absolute values after summing the signed sector at each time. On any fixed positive Heisenberg subband it is at most \(\exp[-(1/8-o(1))(\log N)^2]\). All dimensions are those covered by the physical uniform entry cap. The fixed-layout complete-shift rank-zero term is kept separate; this is not the entire rank-zero sector.

## 1. Exact marked-free telescoping of all complete-shift terms

Let \(e_{\delta,j}\) be the raw equality indicator for the length-\(L\) cross comparison starting at actual x clock \(j\) and y clock \(j+\delta\). Define
\[
 A_\delta=\prod_{j\in\mathbb Z_m}(1-e_{\delta,j}),\qquad
 E_\delta={\bf1}_{\{y_{i+\delta}=x_i\ {\rm for\ all}\ i\}},\qquad
 R_\delta=A_\delta-\gamma_m E_\delta,
\]
where \(\gamma_m=(L+1){\bf1}_{L+1\mid m}-1\) is the exact complete-cover coefficient of a single shift. For a nonempty set of \(q\) raw starts, full cover is equivalent to having all \(q\) positive circular gaps at most \(L\). There are \(m\) possible distinguished actual start clocks and \(q\) choices of which selected start to distinguish, even for a periodic start pattern. Hence the signed full cover gives
\(\sum_{q\ge1}(m/q)(-1)^q[z^m](z+\cdots+z^L)^q=-m[z^m]\log(1+z+\cdots+z^L)\). A proper used union in one shift cannot impose its missing pair incidences by transitivity within that shift alone, because all chosen pairs of a shift are disjoint. Thus \(R_\delta\) is precisely its proper-or-empty raw sum.

Fix any total order on the \(m\) shifts. The raw part with at least one selected full shift is
\[
 Q_m^{\rm with}
 =\prod_\delta A_\delta-\prod_\delta R_\delta
 =\sum_\delta\gamma_m E_\delta
         \prod_{\delta'<\delta}R_{\delta'}
         \prod_{\delta'>\delta}A_{\delta'}.
\tag{1}
\]
The summand distinguishes the first selected complete shift, so even a raw term with several complete shifts is counted only once. The identity holds in the equality join algebra and after physical evaluation. It performs no decomposition into \(\psi\) degrees.

On \(E_\delta\) the \(y\) path is exactly a rotation of the \(x\) path, so the product of physical amplitudes is the positive cyclic Markov weight
\[
 {\cal P}(x)=\prod_{i\in\mathbb Z_m}P_{x_{i+1},x_i}.
\]
For \(\delta'=\delta+h\), the evaluated \(A_{\delta'}\) is zero exactly when at least one pair of length-\(L\) words in \(x\) at lag \(h\) are equal. The evaluated \(E_{\delta'}\) is one exactly when \(h\) is a global period of \(x\). Consequently a repeated length-\(L\) word at a **nonperiodic** lag annihilates (1): the corresponding \(A_{\delta+h}\) and \(R_{\delta+h}\) both vanish, whether its shift occurs before or after the distinguished complete shift.

If every repeated length-\(L\) word instead comes from an actual period \(h\), let \(p\mid m\) be the minimal period of \(x\) and \(r=m/p\). Its period subgroup has size \(r\). For each coset of this subgroup, the only distinguished \(\delta\) with a nonzero term in (1) is its last element in the fixed shift order: any later period-related shift would give \(A_{\delta'}=0\). Each of the \(r-1\) earlier period-related shifts has \(R_{\delta'}=-\gamma_m\), and all nonperiodic shifts have factor 1. There are exactly \(p\) cosets, as the clock labels are already actual rooted positions. Writing \(Z_{m,p}^{\mathrm{min,sep}}\) for the sum of \({\cal P}(x)\) over words of minimal period \(p\) with all length-\(L\) windows distinct modulo \(p\), this gives the exact physical expression
\[
 \langle Q_m^{\rm with}\rangle_m
 =\sum_{p\mid m}p\,\gamma_m(-\gamma_m)^{m/p-1} Z_{m,p}^{\mathrm{min,sep}} .
\tag{2}
\]
The selection does not require the full shifts alone to generate the final graph. All proper windows are still in \(R_\delta\) or \(A_\delta\) where appropriate; the cutoff in (2) is on actual evaluated word collisions, not on graph types.

## 2. Subtract only the complete-shift rank-zero part

If a raw term has a selected complete shift and another distinct shift is nonempty, that other shift contains an actual pair which joins two different complete-shift components. Hence **in this sector** the sole rank-zero terms are the individual complete shifts alone. Their exact total is \(m\gamma_m\operatorname{tr}P^m\).

For \(p=m\) the constraints in \(Z_{m,m}^{\mathrm{min,sep}}\) just say that all \(m\) length-\(L\) words are distinct; distinctness automatically removes nontrivial periods. Let \(Z_m^{\rm coll}\) denote the nonnegative Markov mass of its complement. The actual positive-rank subtotal with at least one complete shift is therefore
\[
 \Delta_m^{\rm full,+}
 =-m\gamma_m Z_m^{\rm coll}
   +\sum_{\substack{p\mid m\\p<m}}
     p\,\gamma_m(-\gamma_m)^{m/p-1}Z_{m,p}^{\mathrm{min,sep}}.
\tag{3}
\]
This formula identifies the signed effect of **all** those higher-rank phase terms with two nonnegative Markov counts and signed scalar factors. It neither assigns a positivity sign to the higher-rank graph coefficients individually nor subtracts other rank-zero terms.

## 3. Exact collision rank and physical bounds

Suppose \(m\ge L\). Fix distinct starts \(i\) and \(i+h\) modulo \(m\). The equality comparison \(x_{i+j}=x_{i+h+j}\), \(0\le j<L\), selects \(L\) distinct directed source positions of the translation by \(h\). The full translation graph has \(d_h=\gcd(m,h)\) disjoint oriented cycles, made of the residue classes modulo \(d_h\). The complementary interval of \(m-L\) unselected source clocks meets exactly \(\min(d_h,m-L)\) of these cycles. Each complete selected cycle loses one rank from its number of selected edges, whereas a broken cycle decomposes into paths and loses none. This includes order two, where the two opposite directed edges of a complete cycle encode the same undirected equality. The exact equality rank on the clock sites is therefore
\[
 R(h)=L-\bigl(d_h-(m-L)\bigr)_+=\min(L,m-d_h).
\tag{4}
\]
It is at least \(\lceil m/2\rceil\wedge L\), so at least \(L/2\) when \(m\ge L\), and exactly \(L\) whenever \(m\ge2L\).

Pin all \(V\le2L\) affected clock positions, respecting these \(R(h)\) equality relations. There are \(N^{V-R(h)}\) pinned label assignments. Each of the \(V\) successive nonempty arcs between pinned positions sums exactly to its corresponding \(P^g\), \(g\ge1\), whose entries are at most \(C/N\) by stochasticity. Therefore the actual Markov mass of this event is at most \(C^{2L}N^{-R(h)}\) (increase \(C\) to at least one). A union bound over the actual start pairs yields
\[
 Z_m^{\rm coll}\le m^2 C^{2L}N^{-L/2}\quad(m\ge L),\qquad
 Z_m^{\rm coll}\le m^2 C^{2L}N^{-L}\quad(m\ge2L).
\tag{5}
\]
There is no assertion of generic independence of overlapping length-\(L\) words; (4) is the exact periodic-overlap penalty.

For a proper \(p\mid m\), \(Z_{m,p}^{\mathrm{min,sep}}\) is bounded by the mass of all words of period dividing \(p\), namely
\[
 \operatorname{tr}[(P^{\circ (m/p)})^p]\le N(C/N)^{m-p}.
\tag{6}
\]
Here \(P^{\circ r}\) is the entrywise \(r\)-th power, with row sum at most \((C/N)^{r-1}\). Since \(m-p\ge\lceil m/2\rceil\) and \(|\gamma_m|\le L\), the periodic term in (3) is at most
\[
 \sum_{p\mid m,p<m}p\,L^{m/p}\,N(C/N)^{m-p}
 \le {\rm poly}(N)\exp[-(1/2-o(1))m\log N].
\]
This includes \(m\) just above \(L\); the cost \(m\log L\) is \(o(m\log N)\). Equations (3)–(6), bounded weights, and the factor \(N^{-2}\) give the stated rates since \(L=(1/8+o(1))\log N\) and all root/time factors are polynomial. The Heisenberg periodic term is \(O(e^{-cN\log N})\); there the collision estimate controls the stated weaker bound.

When \(m<L\), every actual raw window covers its shift's whole cyclic clock, even with multiple repeated traversals. Thus there are no nonempty proper raw subsets and all complete-containing terms are saturated. \(\gamma_m=-1\) exactly; the proper-period contribution (or the equivalent collision correction in (3)) is at most \(O(1)\) in aggregate **before** the \(N^{-2}\) normalization: the exponent \(m-p\ge\lceil m/2\rceil\) is one only for \(m=2,p=1\), and the geometric higher powers dominate all polynomial \(m\) factors. This gives \(O(N^{-2})\) from the short times. All marked \(\psi\)-degree coefficients need not be small separately, and the no-selected-complete-shift raw complement remains to be controlled.

## 4. Exact interface with the guarded physical no-match scalar

The physical forbidden mark at a cross window is \(e_{\delta,j}\) together with predecessor mismatch:
\[
 e_{\delta,j}(1-e_{\delta,j-1}) .
\]
Indeed on \(e_{\delta,j}=1\) the two overlapping length-\(L\) windows agree at all shared sites, and the single extra site in \(e_{\delta,j-1}\) is precisely the predecessor. In the cyclic idempotent algebra,
\[
 \prod_j(1-e_{\delta,j}+e_{\delta,j}e_{\delta,j-1})
   =\prod_j(1-e_{\delta,j})+\prod_j e_{\delta,j}
   =A_\delta+E_\delta.
\tag{7}
\]
It can be checked on independent binary values of the generators (equivalently in their universal Boolean algebra): a binary cycle with no rise from zero to one is all zero or all one. Thus the formula also holds when the generators are evaluated equality indicators.

The guarded no-match scalar is \(\langle\prod_\delta(A_\delta+E_\delta)\rangle_m\), not \(\langle\prod A_\delta\rangle_m\). The latter is the exact **word-disjoint** scalar \(Q_m^{\rm disj}\). Its algebraic complement within (7) is the actual shared-simple-word-cycle event: on any pair with a full shift, all rotations from that word's actual period coset have their \(E_\delta\) factors, and every other shift must have \(A_\delta=1\). This contributes
\[
 D_m=\sum_{p\mid m} p\, Z_{m,p}^{\mathrm{min,sep}},
\]
agreeing with the usual shared-support ramp. In particular \(D_m\) has no \(\gamma_m\) sign or cover factor. The formal complete-shift subterm of the **word-disjoint raw expansion** was instead
\[
 Q_m^{\rm disj}=\left\langle\prod_\delta R_\delta\right\rangle_m
                 +C_m^0+\Delta_m^{\rm full,+},\qquad
 C_m^0=m\gamma_m\operatorname{tr}P^m .
\tag{8}
\]
Do not identify \(C_m^0\) or \(\Delta_m^{\rm full,+}\) with the physical ramp \(D_m\). In particular, if \(B_m^{\rm conflict}\) denotes the actual conflicting-predecessor complement, the raw second trace is the exact disjoint bookkeeping
\[
 |\operatorname{tr}U^m|^2
 = B_m^{\rm conflict}+D_m+\left\langle\prod_\delta R_\delta\right\rangle_m
        +C_m^0+\Delta_m^{\rm full,+}.
\tag{9}
\]
The product of the \(R_\delta\) includes the empty raw selection, whose evaluation is the very unfiltered second trace \(|\operatorname{tr}U^m|^2\). The remaining proper nonempty signed subtotal is \(\langle\prod_\delta R_\delta-1\rangle_m\), not \(\langle\prod_\delta R_\delta\rangle_m\). Thus (9) is a bookkeeping identity, not a closure or upper bound on the trace itself. Here the first splitting into guarded/forbidden and word-disjoint/shared-support is of actual configurations. The splitting (8) is a further *signed algebraic expansion* of the word-disjoint scalar, not a partition of physically disjoint histories into those that actually contain a shared word.

For the original smooth compactly supported weight \(w\), the normalized weighted rank-zero term \(C_m^0\) is also \(O(L/N)\). At \(m<L\) use \(\operatorname{tr}P^m=O(1)\) and \(\gamma_m=-1\); at \(m\ge L\) [the verified intensity gap](position_chain_mixing.md) gives \(\operatorname{tr}P^m=1+O(N\rho^m)\) with literal \(\rho<10^{-63}\). Replacing the trace by one leaves the difference of the two meshes
\[
 \frac{L+1}{N}\sum_{a\ge1}f((L+1)a/N)
       -\frac1N\sum_{m\ge1} f(m/N),\qquad f(t)=t w(t),
\]
which is \(O(L/N)\) by bounded variation of \(f\). Thus after the original time weighting, the only remaining **nonempty raw correction** to the word-disjoint scalar comes from the proper-or-empty shift product with its empty term removed. This does not control \(B_m^{\rm conflict}\) or evaluate the remaining word-disjoint product.

## Exact finite verification

The [standalone exact replay](../../computations/verification/actual_complete_shift_markov_collision_replay.js) checks \(256{,}997\) raw complete-containing subsets, of which \(39{,}668\) are nonsaturated; it compares the raw signed amplitude to the conditional Markov value on \(72\) graphs and runs \(35\) independent rational weighted word cells. The latter also check the literal predecessor-mismatch and shared-support split. Separately it verifies the universal cyclic no-rise identity on \(32{,}766\) binary cycles, and the collision rank on \(26{,}488\) clocks. The nonsaturated projection is not vacuous: at \(m=4,L=3\) the signed rational fixture contributes \(-8810880/390625\) before it is combined with the other exact terms. These are finite identity checks, not tests of the physical large-\(N\) limit.
