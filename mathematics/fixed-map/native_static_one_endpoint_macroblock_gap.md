# Actual signed one-endpoint static macroblock gap with same-orientation and varying microscopic relabeling

**Registry:** BGS-TRACE-1942. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Twelfth-wave actual native result.** The previous repeated static block theorems prescribed complete ordered-pair labels of each exterior replica. Here only one endpoint per block is recorded, with the other generator-coordinate endpoint wholly free at every step. The new contraction follows from the actual endpoint-local static Schur correction, the native same-sign pair gap and its uniform varying microscopic-energy permutation version. It allows arbitrary interlaced equality classes of these one-endpoint records, mixed fixed endpoint orientations across blocks, exact distinctness restrictions, and deterministic microscopic relabeling varying at every column. It does not evaluate arbitrary unmarked static histories or BGS.

## 1. One-endpoint instrument on the literal static exterior

Retain actual native \(U=U_N\) in the exact kick-generator eigenbasis, \(S=S_0\) of TRACE1450/1452 on \(\mathcal R=\{(i,j):i\ne j\}\), \(D_R=N(N-1)\). Let \(p_N=\max_{ij}|U_{ij}|^2=O(N^{-\alpha})\) by TRACE1366. In the exact static block splitting \(S=D+\Delta\), \(D_{(i,j),(k,l)}=U_{ik}\bar U_{jl}\), the independently reviewed endpoint-local correction theorem TRACE1925 proves
\[
        \|F_i^\epsilon\Delta\|,\ \|\Delta F_i^\epsilon\|
                      \le C\sqrt{p_N},\qquad \epsilon\in\{+,-\},    \tag{1}
\]
where \(F_i^+\) is the exterior coordinate projector of first label i and \(F_i^-\) of second label i. This controls the full operator norm of the endpoint slice, not just its individual rows. Each family \(\sum_iF_i^\epsilon=I\) is a complete orthogonal resolution. For the bare block, fixed input and output **of the same orientation** give
\[
 \|F_i^+ D F_j^+\|\le |U_{ij}|,\qquad
 \|F_i^- D F_j^-\|\le |U_{ij}|.                                 \tag{2}
\]
For example the plus compression is \(U_{ij}\) times \(\bar U\) with restrictions on its other input/output endpoint (these are coordinate subprojections); the minus case is conjugate and reversed roles. Combining (1),(2) gives uniformly
\[
              \|F_i^\epsilon S F_j^\epsilon\|
                            \le C_0\sqrt{p_N}=:\kappa_N=o(1).    \tag{3}
\]
We use only same-orientation consecutive endpoint slices; an arbitrary plus-to-minus transition does not satisfy (2).

Fix k≥2 disjoint chronological blocks of d consecutive static steps, separated by deterministic free seams, in an actual one-copy trace of \(S^m\). Choose a fixed orientation \(\epsilon_a\in\{+,-\}\) for each block a (they may differ across blocks but are constant inside each). Its one-endpoint history is a word \(w=(i_0,\ldots,i_{d-1})\in[N]^d\), with chronological instrument
\[
       A_{a,w}=F_{i_{d-1}}^{\epsilon_a}S\cdots
                          F_{i_0}^{\epsilon_a}S .
\]
Thus each block record sums **every** allowed value of the opposite exterior endpoint at each step. By unitarity, complete orthogonal partitions, and summing the projections in the two opposite time orders, exactly
\[
 \sum_w A_{a,w}^*A_{a,w}=I,\qquad \sum_w A_{a,w}A_{a,w}^*=I,
       \qquad \sum_w A_{a,w}=S^d .
\]
By inserting the intermediate idempotent projections, (3) gives \(\|A_{a,w}\|\le\kappa_N^{d-1}\). Fixed per-block relabeling bijections on the entire record alphabet preserve these three identities and the cap. This is the ordered Kraus-wire input TRACE1893, now on the much coarser one-endpoint records, which are not the complete static exterior words or the physical position differences.

## 2. Same-orientation pair-only gap, even with arbitrary microscopic permutation graphs at each column

First consider two records of the same selected orientation \(\epsilon\), with comparison after undoing prescribed generator-label bijections at each column. Let \(\chi_h\) be the relative bijection from the first record's actual label to the second record's actual label at column h. On two exterior replicas define the coordinate graph projection
\[
             P_{\chi_h}^{\epsilon}
                 =\sum_i F_i^\epsilon\otimes F_{\chi_h(i)}^\epsilon .\tag{4}
\]
The opposite endpoints are free subject only to each replica's exterior i≠j. Assume that the family of all specified generator permutations (hence also relative permutations, after reparametrization) satisfies the **uniform microscopic-energy empirical tightness** of TRACE1924, namely for actual generator energies \(E_i\),
\[
 \lim_{R\to\infty}\limsup_{N\to\infty}\sup_{\chi}
                  N^{-1}\#\{i:N|E_{\chi(i)}-E_i|>R\}=0 .        \tag{5}
\]
The family may vary with N and with the chosen calendar; there is one uniform tightness profile. This condition includes identity and all uniformly bounded cyclic rank shifts in increasingly ordered generator eigenlabels. Trace reversal to conjugates is not part of this sign convention. TRACE1924 proves that a fixed finite product/inverse or relative family remains tight by triangle/reindexing; the relative permutation between two prescribed block relabelings uses only a product of length two, regardless of the total number of blocks or columns.

We show that the actual two-step static graph product for any three successive such permutations has a dimension-uniform gap even though two other generator legs are unmarked:
\[
        \boxed{\|P_{\chi_2}^\epsilon(S\otimes S)
                    P_{\chi_1}^\epsilon(S\otimes S)
                    P_{\chi_0}^\epsilon\|\le\rho_*<1.}        \tag{6}
\]
In fact the estimate is unchanged for arbitrary coordinate **subprojections** of the three named graph spaces. All constants uniform over the family (5) at all sufficiently large actual odd dimensions. With all relative permutations identity, only the previously proved same-sign static gap TRACE1918 and its partial-pair transfer TRACE1925 are needed.

First prove an endpoint-local **one-step comparison** for any generator permutations χ,χ′, not needing energy tightness. For a vector in ran \(P_\chi^\epsilon\), decompose by the first replica's selected label i, equivalently by the other replica's selected label χ(i). These pieces are orthogonal on either replica. To apply \(\Delta\otimes S\), apply Δ on the first replica **before** S on the second, commuting since separate factors. The unaffected second-replica slices are still orthogonal, so by (1), \(\| (\Delta\otimes I)v\|^2\le C^2p_N\|v\|^2\). The same holds for \(D\otimes\Delta\) using the first replica as the still-orthogonal recorder. The remaining factors contract. Thus
\[
 \|P_{\chi'}^\epsilon(S\otimes S-D\otimes D)P_\chi^\epsilon\|
                         \le 2C\sqrt{p_N}.                    \tag{7}
\]
The proof equally applies if the input/output graph projections are narrowed by any coordinate subprojections. No coherent free-endpoint summation cost is paid: the still-orthogonal other replica is precisely why (1) is stronger than an absolute row-sum bound.

For plus orientation, before exterior validity restrictions, reorder the two positive legs together and the two free negative legs together. The isometric assignment embedding at graph χ maps label i to \(e_i\otimes e_{\chi(i)}\) on the marked positive legs, while keeping both free negative factors untouched. Between graphs χ,χ′ the bare full transfer is exactly
\[
          G_{\chi',\chi}=T_{\chi',\chi}\otimes(\bar U\otimes\bar U),
          \qquad (T_{\chi',\chi})_{ij}=U_{ij}U_{\chi'(i),\chi(j)} . \tag{8}
\]
The free assignment space is full \(\mathbb C^N\otimes\mathbb C^N\); actual exterior validity requires its first variable differ from i, second from χ(i), an outer coordinate projection E_χ. Any further coordinate restrictions can also be represented there. For minus orientation (8) uses the conjugate of T on the marked legs and U⊗U on the free legs. These formulas are exact, with no truncation of the free leg evolutions.

The independently reviewed varying microscopic energy graph theorem TRACE1924 yields \(\|T_{\chi_2,\chi_1}T_{\chi_1,\chi_0}\|\le\rho_0<1\) uniformly under (5); it uses the actual generator stochastic singular gap, semiclassical area marginals and opposite Hamiltonian flow, not independent entry phases. Its conjugate has the same gap. The other factor in (8) is unitary, hence the full assignment product of the two G matrices has norm ≤ρ_0. Compression to arbitrary diagonal coordinate restrictions at three dates preserves a strict two-step gap: if \(\|E_2 G_{21}E_1G_{10}x\|\ge1-\eta\) for a unit vector in ran E0, then contractivity gives \(\|(I-E_1)G_{10}x\|\le\sqrt{2\eta}\), by orthogonal Pythagoras, and \(\|G_{21}G_{10}x\|\ge1-\eta-\sqrt{2\eta}\). Choose a fixed η>0 with that quantity >ρ_0 to contradict the full gap. This does not assume the false inequality that projections cannot increase a norm of a two-factor product. Finally (7), applied to the two consecutive factors, transfers the uniform strict bound to the exact S transfers for all large N. This proves (6).

For the exact tensor group sum of two equal comparison records, reparameterize by the first block's actual labels, including arbitrary per-column bijections. Expanding one coordinate projection on each chronological column gives exactly
\[
 \sum_{w\in[N]^d} A_{a,g_a(w)}\otimes A_{b,g_b(w)}
   =P_{\chi_{d-1}}^\epsilon(S\otimes S)\cdots
        P_{\chi_0}^\epsilon(S\otimes S),                       \tag{9}
\]
where each g_a acts independently on each column and χ_h=g_{b,h}g_{a,h}^{−1}. The first transition lands in the first graph, and there are d−1 internal transitions with (6) on each disjoint pair, so the exact group sum norm is at most \(\rho_*^{\lfloor(d-1)/2\rfloor}\). No matching of first and last column graph is needed. This is a **signed** group sum, with both unrecorded generator endpoints allowed all their original values. It includes a time-varying same-orientation relation of just one selected endpoint, not a simultaneous permutation of the whole exterior label.

In contrast if the selected endpoints have opposite orientations, a same-label pair on the recorded legs has bare matrix P instead of the complex square T, and with both other legs singleton the actual constant balanced-partial graph need not have a strict gap (TRACE1925's native near-unit constant two-step obstruction). We make no unconditional pair-only deletion of opposite-orientation pairs. Similarly arbitrary non-microscopically tight graphs are outside (6); a class requiring the two recorded orientations to switch in time is not covered by (3) either.

## 3. Exact equality-pattern deletion, including mixed orientations and arbitrary free seams

Partition the k compared one-endpoint record slots into equality classes π, with equalities after undoing their respective per-column bijections g_a whose family satisfies (5). For this ordered equality diagram define
\[
 E(\pi)=\sum_{B\in\pi}(|B|-2)_+,\qquad
 b(\pi)=\#\{B:\ |B|=2,\ \text{both orientations in }B\text{ equal}\},
\]
\[
             R_{\rm same}(\pi)=\sum_{B\in\pi}
                \big[(n_+(B)-1)_++(n_-(B)-1)_+\big].           \tag{10}
\]
Here n_±(B) count block slots of that orientation in the class. R_same counts repeats within an orientation, not mixed singletons. It is zero exactly when every class is either singleton or a two-slot opposite-orientation pair. It is nondecreasing under coarsening, since joining classes cannot reduce the total within-sign repeat count (equivalently class size minus number of represented signs). Also \(R_{\rm same}\le b+2E\) by direct inspection: a class of size 2 contributes one iff same sign, and for size s≥3 its contribution at most s−1≤2(s−2).

For an imposed equality partition (no inequalities between classes yet), sum independently over one comparison record per class. The exact ordered wire bound TRACE1893 with the one-endpoint instrument from §1, arbitrary interlacing and free seam powers of S, gives its signed chronological trace modulus ≤\(D_R\kappa_N^{(d-1)E}\). In this argument every nontrivial class's first/last record maps have norm one by the two completeness identities, and each strict middle occurrence costs its one-endpoint block norm bound. Singletons sum to the literal S^d.

Independently apply the exact cyclic tensor trace identity, grouping the k copies by equality classes without changing chronological order in the terminal cyclic permutation. For a class of size two same orientation use (9). For any other class of size s (including mixed orientations), the class tensor expansion is the chronological product with per-column projection \(\sum_i\bigotimes_{a\in B}F_{g_{a,h}(i)}^{\epsilon_a}\), an orthogonal projector by bijectivity and orthogonal coordinate alternatives, between actual S tensor powers. Its norm is at most one regardless of whether it is protected. Free seam powers of S act as unitary tensor gates in the terminal cyclic trace. The resulting signed modulus bound is at most \(D_R^{2k}\rho_*^{b\lfloor(d-1)/2\rfloor}\) (a conservative dimension bound, including free seams). The two estimates can be used separately; no unjustified multiplication of independent signed cancellations is required.

For exact equality masks, expand by finite partition-lattice Möbius inversion as in TRACE1893/1911. Every coarsening of π with \(R_{\rm same}(\pi)\ge R_0\ge1\) still has at least that many within-orientation repeats. Since \(R_{\rm same}\le b+2E\), either E≥R0/4 or b≥R0/2, in every such term. With d≥4 and eventual \(\kappa_N\le\kappa<1\), apply the corresponding wire or pair estimate. The sum of absolute Möbius coefficients for a fixed partition is at most k!, and there are at most k^k partitions. Thus for any bounded function f of the exact equality partition supported on \(R_{\rm same}\ge R_0\), the actual signed chronological one-copy trace subtotal satisfies
\[
 \boxed{\quad |Z_{m,N}(f)|\le
       \|f\|_\infty\,k^{2k}D_R^{2k}\exp(-c R_0 d),\qquad d\ge4. \quad}   \tag{11}
\]
Here c>0 fixed depends only on the literal map and uniform microscopic tightness profile. No scalar restoration is made: this is a marked path restriction on the actual unitary S0, with its stationary vectors otherwise retained. In particular with kd∼N, fixed k, every nontrivial repeated **one-endpoint** equality pattern containing a same-orientation repeat or a class of size≥3 is exponentially small, though the other endpoint of every block has never been recorded. For all blocks with the same orientation, R_same is simply the usual repeat count and every non-all-distinct equality pattern is suppressed. Formula (11) also gives the growing-k regimes with d∼N/k: when R0≥εk, any k=o(N/logN), and when R0=1, any k=o(√(N/logN)), because the logarithmic prefactor is O(k logN+k logk). These bounds are for a deterministic block layout, same fixed orientation per block, uniformly tight relabeling family and exact equality mask; a polynomial sum across deterministic clocks/layouts with bounded multiplicity is harmless at fixed k, but arbitrary adaptive root-dependent masks are not allowed.

## 4. Selected all-distinct actual endpoint records with a prescribed nonidentity microscopic relation

There is also a genuine all-distinct sector (not just repetitions after relabeling). Fix two block positions u,v of the same orientation whose **raw** endpoint records satisfy the specified columnwise microscopic relation \(w_v=\chi(w_u)\), with the family of χ_h satisfying (5), and require all k raw endpoint records pairwise distinct. For instance a nonzero bounded cyclic rank shift at one column is fixed-point-free there and guarantees the two compared raw records differ. In general some allowed labels may be fixed, but exact raw distinctness excludes identical raw records by definition.

Expand the all-distinct indicator by Möbius of the ordinary raw equality partitions. In each imposed term keep also the specified relation between u,v. If they lie in different equality classes, merge those two classes with the fixed bijection χ applied to every slot of the second, retaining arbitrary independent assignments on the other classes. All instruments remain genuine bijective relabelings. If the merged class has size≥3, its strict middle wire pays \(\kappa_N^{d-1}\). If it has size two, both orientations agree and its pair group has (9). If u,v initially lie in the same class, the constraint reduces to requiring the one common raw record be fixed by χ at every column. If χ has no fixed points at some column this term is empty. Otherwise restrict that class's record alphabet to this fixed subset: creation and coherent-erasure norms at most one by the positive completeness budget, strict middle still pays the same cap if size≥3, and for size2 the pair equality graphs are further coordinate subprojections of the identity-permutation graphs so (6) still applies. Such a restriction does not require estimating singleton class sums because this class contains u and v. Thus each imposed term is exponentially small by wire or pair tensor argument (seams free, other classes constrained only as in the original relaxed term). Summing the finitely many Möbius terms proves that for fixed k and d∼N the raw all-distinct selected sector has signed score at most \(C_kD_R^{2k}e^{-c_k d}\), uniformly in the chosen same-orientation relative relation. It admits a sum over polynomially many or at most \(e^{c_kd/2}\) disjoint prescribed alternatives, or an absolutely coefficient-bounded list at the corresponding cost. It is not a bound for unrestricted all-distinct histories, arbitrary permutations or an uncontrolled overlapping union.

**Connections and limits.** The new ingredients are the same-endpoint single-step cap (3), the exact static graph comparison (7) for **one** marked endpoint only, and the factorization (8) into the reviewed one-body varying microscopic graph gap with fully free other legs. They turn the existing ordered-wire machinery into a substantially broader static signed history deletion than whole ordered-pair-record repetitions; opposite-sign pair-only equality and mostly independent singleton patterns remain genuinely protected/uncontrolled. The actual static S0 equivalence to the full pinned canonical problem concerns the unmarked weighted trace, not individual marked history terms. Equations (11) and the raw all-distinct selected result do not evaluate that full trace or its unweighted spectral mean. Dependencies: TRACE1450/1452 actual static unitary, TRACE1366 pmax, TRACE1925 endpoint-local correction, TRACE1918/1924 actual same-sign and varying microscopic permutation pair gaps, TRACE1893/1911 ordered wire and exact cyclic/Möbius identities. No new external theorem or altered dynamics.
