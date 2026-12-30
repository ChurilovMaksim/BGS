# Complete primitive radial β resummation after deleting actual dense bounded-slip near-bijection pairs

**Native scope.** Literal fixed map F=C_τ L, τ=10^-80, canonical N=41^n, actual corrected primitive prequantum orbit coefficients (TRACE765/1128/1132). Use the independently audited direct physical seam selected-pair result `coherent-global/direct-physical-seam/native_exact_direct_fractional_leaf_seam_telescope_and_alignment_boundary.md` SHA 502926ac… (bounded-total-slip dense near-bijections) and the separate direct primitive radial heated-pair transfer `native_primitive_subordination_multiplier_pair_transfer.md` SHA 317e484a…. We propagate that actual selected pair absolute deletion from a two-orbit trace subtotal to **all primitive multiplicity configurations in the complete radial β quadratic expression and heated canonical positive formula** containing at least one selected pair. No identification of individual corrected orbit terms with raw literal W6 terms is claimed. No full native unmatched cancellation, J₂ limit or Sine₂ is proved.

## 1. Selected actual pair graph has small degrees on both shores

Fix a proportional primitive period range [c_0 N,c_1 N], δ_N≤N^-α, constants α>0, 0<η≤1, C<∞. The reviewed coherent seam theorem selects an actual rooted pair x,y of the same period m if there exists a bijection π:Z/m→Z/m such that d(x_i,y_{π(i)})≤δ_N for every source date i, its centered temporal slips Δ_i=π(i+1)−π(i)−1 mod m satisfy Σ|Δ_i|≤C m, and at least η m are nonzero. We use its actual proved absolute weight deletion

 Σ_selected rooted (x,y) |P_{N,m}(x)P_{N,m}(y)|≤e^{-c m}                 (1)

uniformly on the proportional range, and its counting bound: for every fixed rooted y, the number of compatible rooted x is at most exp(o(m)), uniform in y,N,m. That proof samples x every L≈c'log N dates, uses bounded total block slips to encode the y targets, and expansivity to ensure count once.

For the hard-core resummation below we also need the reverse neighbor bound, which does not follow formally by inverting π (the inverse local slip variation need not equal the original). Here is a separate combinatorial proof. Put L=floor(α log N/(3 log max(2,L_F))) where L_F fixed Lipschitz constant of actual F; take sufficiently large N so L≥1. For a given admissible π its total shortest-arc variation on the target cyclic label circle obeys

 V(π)=Σ_i |π(i+1)−π(i)|_{circ}≤m+Σ_i|Δ_i|≤(C+1)m,

by triangle inequality on the cyclic label group. Choose K=ceil(m/L), and a partition of the target circle into K consecutive blocks with lengths floor(m/K) or ceil(m/K), hence ≤L and comparable to L for large m. Translate the partition by a uniform integer offset among m possibilities. For each consecutive π edge choose a shortest oriented unit-label arc (fix any deterministic tie orientation), with length d_i. Count block boundaries lying along this arc, using a fixed endpoint convention that counts precisely discrete unit steps crossing a block boundary. Each of the K boundary steps is uniformly shifted; the expected number along that fixed arc is K d_i/m. Summing all edges gives expected total crossings ≤K(C+1), so some offset has total crossings ≤K(C+1). The centered block-label distance between π(i),π(i+1) is at most the number of crossed block boundaries, because the chosen arc traverses neighboring cyclic blocks. In particular every change of block label contributes at least one crossing.

For this chosen offset, encode the sequence of block labels of π(i) along the x chronology i=0,...,m−1. It has at most q≤C'K changes (ignore final wrap transition, an overcount) and total centered label increment ≤C'K. The number of codes for every offset is bounded by the first label choices K, change positions binom(m,q), and signed integer increments with absolute sum ≤C'K: at most 2^q binom(floor(C'K)+q,q). Sum q≤C'K and multiply by m possible offsets. This total is exp(O(K log(m/K))+O(K)+O(log m))=exp(o(m)) because K≈m/L and L→∞. Constants uniform m/N in the fixed proportional band. Include q=0 trivially. For each target block choose its first target index s_b in cyclic order. Its preimage i_b=π^-1(s_b) must be one of the source dates whose encoded block label is that block. Because π is bijective, each block has exactly its length source labels, at most L. Thus these K preimages have at most L^K additional choices, still exp(o(m)).

Fix rooted x. Two possible rooted y attaching the same offset/block sequence/preimage code both satisfy d(y_{s_b},x_{i_b})≤δ_N at all sampled target dates s_b. Their distance to each other is at most 2δ_N there. Consecutive samples span at most L actual y iterates including cyclic wrap, so at every y date their distance is at most 2L_F^L δ_N=o(1), hence below the actual expansivity threshold. Periodic extension includes all signed dates, so the two rooted y agree. Attach each actual rooted y any one admissible code (e.g. lexicographically least, finite possibilities), so this is a once-counted upper bound and does not multiply orbit weights by the number of matchings. Consequently the reverse number of possible rooted y per fixed x is also exp(o(m)), with no bound on inverse slip variation assumed.

For primitive geometric orbits of least period m, all rooted coefficients of a single orbit agree (actual cyclic lift phase/feedback, period multiplier). Write w_γ for its unnormalized least-period root coefficient including denominator 1−Λ^-1; corrected trace p_m^prim=m Σ_{γ:dγ=m}w_γ. It obeys |w_γ|≤C 5^-m/2, by the genuine multiplier and pure-imaginary correction. Define a finite bipartite graph at level N: vertices are plus and minus copies of every primitive geometric orbit with c_0N≤d≤c_1N; edges connect opposite copies of same period when their geometric pair admits the selected dense near-bijection property for some roots. The property is actually invariant under re-rooting and cyclic shifts of π (slip counts/variation unchanged); but even without using this invariance, each geometric pair is represented by at least one rooted pair and each reverse/forward geometric degree ≤the rooted degree times at most m root choices, still exp(o(m)). Thus (1) implies

 Σ_edges |w_γ w_η|≤e^{-c' N},       max_v Σ_{neighbors u}|w_u|≤e^{-c'' N},  max_v|w_v|≤e^{-c''N} .        (2)

We may take the union with its reversed-shore graph if a real conjugation-symmetric diagonal observable is desired. The absolute edge mass at most doubles and maximum degrees are still subexponential by the two-direction bound. No globally dense sector beyond the selected near-bijection class is included.

## 2. Elementary complex independent-set partition stability

For any finite undirected graph G with complex vertex activities z_v, suppose max_v|z_v|≤1/8 and δ_G=max_v Σ_{u∼v}|z_u|≤δ_0 for a sufficiently small fixed δ_0>0. Define the independence partition polynomial on induced subsets S,

 I(S)=Σ_{A⊂S independent} ∏_{v∈A} z_v,   I(∅)=1.

We prove I(S)≠0 and a factorization valid no matter how large Σ_v |z_v| itself may be:

 I(V)/∏_{v∈V}(1+z_v) = exp E_G,   |E_G|≤C Σ_{edges {u,v}} |z_u z_v|.         (3)

Proof by induction over subsets, using the exact independence recurrence. For v∈S write R(S,v)=I(S)/I(S\{v}). Assuming all proper subset denominators nonzero, the recurrence gives

 R(S,v)=1+z_v Q(S,v),
 Q(S,v)=I(S\({v}∪N(v)))/I(S\{v}).

Order the neighbors of v in S and remove them successively from S\{v}; Q telescopes as the product of inverses of R(T,u) on proper subsets. Inductively suppose |R(T,u)−1|≤2|z_u|≤1/4 there. Each principal near-one logarithm satisfies |log R(T,u)|≤4|z_u|. Thus Q=exp(−Σ log R), |Q|≤exp(4δ_G)≤2, and |Q−1|≤C Σ_{u∈S∩N(v)}|z_u|. This proves the claimed induction bound and nonvanishing for R(S,v), hence for I(S). The near-one branch difference log R(S,v)−log(1+z_v) is then bounded by C |z_v|·|Q−1| ≤C |z_v| Σ_{u∈S∩N(v)}|z_u|, by the Lipschitz log on the disk of radius 1/4 around one. Finally remove all vertices successively in any order. The ratios telescope I(V); summing these branch differences counts each original edge at most once (when its first endpoint is removed while the other remains). Their sum E_G gives exactly the exponential identity (3). No positivity, independence assumption, cluster convergence theorem or absolute bound on the full product is used. It is crucial that small edge mass alone is not the hypothesis: the small weighted local degree permits the induction for correlated edge overlaps.

## 3. Complete radial quadratic primitive product with formal hard-core deletion

Fix s∈[s0,s1] positive, active canonical frequency band p/N∈[u0,u1]⊂(0,∞) and corresponding real shape a=2π²s p/N in a fixed bounded positive interval. Choose A strictly larger than this entire shape range plus fixed margin, r=e^{-A/N}. Use the strictly primitive analytic proxy

 \tilde B_a(z)=overline a_N e^{-a} Z_prim(e^{a/N}z)/Z_prim(e^{-a/N}z),
 Z_prim(ζ)=exp[−Σ_{γ geometric primitive} w_γ ζ^{d_γ}]                  (4)

where the exponential identity is initially its grouped convergent germ (primitive trace divided by period); the genuine analytic continuation of Z_prim comes from TRACE1128/1132. No absolute per-orbit product at a near-unit radius is asserted. For each fixed finite degree the exponential identities below are finite in orbit labels. Write the two-shore radial product

 Q_a(z,z')=\tilde B_a(r z) · overline{\tilde B_a(r \overline{z'})} .       (5)

The second factor is coefficientwise conjugation as an analytic function of z' (a is real here). Its formal primitive multiplicity expansion is the product of per-orbit exponentials on the plus and minus shores times the common scalar e^{-2a}; plus exponent for γ and minus exponent for η are

 x_γ(z)=−2 sinh(a d_γ/N) e^{-A d_γ/N} w_γ z^{d_γ},
 y_η(z')=−2 sinh(a d_η/N) e^{-A d_η/N} overline{w_η} (z')^{d_η} .       (6)

At degrees (p,q) the product coefficient is e^{-A(p+q)/N} \tildeβ_p(a) overline{\tildeβ_q(a)}. At graph vertices use activities z_v=e^{x_γ}−1 or e^{y_η}−1. For these macroscopic periods and |z|,|z'|≤1, the prefactors in (6) are bounded uniformly in real a in the stated compact interval. Thus |z_v|≤C|w_v| and all conditions of (3) follow from (2) for large N, including Σ_edges|z_u z_v|≤e^{-c_*N}. Define analytic hard-core restricted radial product

 Q_a^del(z,z')=Q_a(z,z') · I_G(z_v)/∏_{v∈G} e^{x_v},                 (7)

where x_v denotes the corresponding exponent (6), and I_G is the finite graph polynomial. All operations after Q_a are finite, analytic on the bidisk, no division by a possible zero since exponentials never vanish. Direct expansion proves coefficientwise this is exactly the original full primitive multiplicity expansion with all configurations containing at least one selected opposite-shore primitive pair deleted: inactive vertex contributes one (zero multiplicity), active contributes e^{x_v}−1 (sum over all positive multiplicities); the independence condition forbids simultaneous activity of a selected edge's two endpoints. Every other primitive orbit and every multiplicity outside the graph remain unchanged. The entire identity is first formal degree by degree near zero, then (7) defines its analytic continuation through the bidisk using the actual original Q_a; no uncontrolled absolute singleton sum is used to continue. This removes union of selected edges without overcounting a configuration containing multiple such pairs.

From (3) we have exactly Q_a^del=Q_a exp(E_G), |E_G|≤C e^{-c_*N}, uniformly on |z|,|z'|≤1. The actual primitive analytic multiplier comparison `native_primitive_subordination_multiplier_pair_transfer.md` §2 bounds \tilde B_a(r z) uniformly there for real a (true B_a is inner and primitive ratio is a near-one relative multiplier on the shifted disk). Thus

 sup_{|z|,|z'|≤1}|Q_a^del−Q_a|≤C e^{-c_*N}.                          (8)

This controls the full coherently resummed entire source, not merely a low-order pair product and not a statement that all other orbit factors have bounded absolute mass. Uniformity in a real compact holds automatically; no complex a-shape Cauchy estimate is needed for this exponentially small diagonal error. Let

     M_{N,p}^{del}(a)=e^{2A p/N} [z^p (z')^p]Q_a^del(z,z').

If the graph was symmetrized this diagonal is real, but it need not be nonnegative and is not an asserted probability. By bidisk Cauchy and (8), for every fixed B<∞,

 sup_{0≤p≤BN, a in compact}|M_{N,p}^{del}(a)−|\tildeβ_p(a)|²|≤C_B e^{-c_*N}.  (9)

The degree p=0 is unchanged. The exponentially small uniform coefficient bound applies also when a=a_p=k p/N moves with p and in the full finite triangular lower sum below. Thus all primitive configurations with at least one selected dense near-bijection pair are simultaneously removed at the complete radial coefficient level, with exponentially small error. This achieves an actual selected family resummation beyond the original two-trace subtotal. It does not remove any other kind of distinct-orbit interference.

## 4. Transfer to actual heated compact-band canonical pair formula

The exact finite heat identity for actual Blaschke β yields

 V_{N,w}^{heat}(s)=Σ_{p} w(u_p) |β_p(a_p)|²/[4N² sinh²(a_p/N)]
      +N^-1 Σ_p w(u_p) [ u_p−Σ_{j<u_p N} (u_p−j/N)|β_j(a_p)|² ],
 u_p=p/N, a_p=2π²s u_p.                                                (10)

Here the second bracket is the legitimate finite lower-stop-loss expression for the true probability μ_a, because total mass is exactly one and ∫min(u,v)=u−∫_{v<u}(u−v). This is an important finite expression: the hard-core-modified coefficient sequence need not retain mass one, so one must not simply treat it as a new inner function or replace its infinite survival measure without control. Instead use (10) as the exact reference with constant u_p retained. The primitive multiplier transfer proved earlier that replacing actual |β|² by strictly primitive |\tildeβ|² in the first term costs O(ε_N) on the moving diagonal via its bounded ℓ² difference, with ε_N=O(1/log N+N^-κ). In the second term cost is O(ε_N) by its real full-coefficient TV bound at every a_p. Now replace the primitive squared coefficients in both terms by M^{del} of (9). All their indices satisfy j≤p≤u1 N, so the replacement costs O(N exp(−cN)) in the first term (denominators bounded away from zero) and O(N exp(−cN)) in the second (N possible j each, N possible p and external N^-1). Hence

 V_{N,w}^{heat}(s)=Σ_p w(u_p) M_{N,p}^{del}(a_p)/[4N² sinh²(a_p/N)]
       +N^-1 Σ_p w(u_p) [u_p−Σ_{j<p}(u_p−j/N) M_{N,j}^{del}(a_p)]
       +O_{w,s0,s1}(1/log N+N^-κ+e^{-c' N}).                         (11)

All constants uniform on compact positive s interval and compact positive band; arbitrary mixtures supported there follow by integration. This is a genuine complete primitive **radial β hard-core exclusion of the selected actual near-bijection pair sectors**, with all other orbit multiplicities retained and no use of phase-marker independence. It propagates the geometric selected pair deletion into the specific full heated canonical observable, including its finite survival feedback. It does not establish that the remaining hard-core sums have CUE values or that selected graph edges encompass all unmatched pairs (indeed many configurations have no such dense alignment). The graph uses the actual corrected primitive orbit list and exact calibrated weights; it must not be identified with the individual raw W6 marker sectors or with the all-p Schur length projection. No native J₂ limit or weak Sine₂ asserted.

**Prior art/scope.** Independence partition recursion and elementary complex ratio induction are standard finite graph ideas; the novelty here is their small weighted-degree application using the reverse actual near-bijection count, coherent absolute selected pair bound, and exact primitive radial source plus positive-time heat energy formula. The selected family and its pressure deletion are inherited from the independently audited coherent source; the reverse encoding proof is given here and does not assume an inverse-slip bound. No blanket hard-core removal of the full primitive graph is valid from this theorem alone.

## 5. Stronger logarithmically sublinear slip threshold

The independently audited companion `coherent-global/direct-physical-seam/native_sublinear_dense_slip_deletion_bowen_extension.md` SHA8b3181fa… (root audit SHA df3e8156ac8b34215e1778691d2b14dacb5ae765b2ce64220d6d8bdc19492fbf) gives actual corrected rooted pair absolute loss exp[−c m loglog N/log N] on the same proportional band, with the same δ_N≤N^-α, total centered-slip variation ≤Cm, and only H_N=ceil(K m loglog N/log N) nonzero slips for sufficiently large fixed K. Its per-fixed-y sampled code count remains subexp, based only on the total variation bound. Our reverse block-boundary encoding in §1 likewise uses only this total variation plus bijection, not the minimum number of nonzero slips. Thus both weighted maximum neighbor sums and maximum individual primitive activities remain exp(−cN), as before; only the total selected edge weight in (2) weakens to exp[−c' N loglog N/log N] (the polynomial number of active m absorbed). This suffices in exactly the same hard-core log recursion (3), which is linear in total edge weight once local degrees are small. Equations (8),(9) now have error exp[−c'' N loglog N/log N] uniformly real shapes on fixed positive radial bands, and (11) has the same weaker superpolynomial error in place of its exponential term, besides the unchanged primitive-source comparison O(1/log N+N^-κ). All selected multiplicity configurations containing any of this wider actual near-bijection pair family are deleted simultaneously. The graph remains finite and once-counted. This does not cover sparse slips below the displayed threshold, superlinear total variation, or pairs with no near bijection. The separate physical fixed-macrostride Gabor variant has extra e^{εd} envelope loss and does not inherit this weakening without a stronger stride estimate; the strictly primitive corrected determinant used here has no such loss.
