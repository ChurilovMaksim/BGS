# Complete signed deletion of actual connected components on bounded coarse Planck-cell support

**Native scope.** The original all-odd fixed physical map, actual unitary U_N, actual Gaussian tight frame and one scalar uniform origin. Unlike exact-label graph trimming, this groups all fine Gabor labels in genuine phase-space cells of Planck area O(1/N), so repeated exact labels are not the definition of a recurrence. For each fixed r, delete ANY entire connected component supported on ≤r coarse cells, with arbitrary edge multiplicities and all its fine fermionic reconnections, within arbitrary other complete graph components. The resulting bounded positive microscopic determinant ratio differs uniformly by o(1) from the literal physical ratio. One may choose r=r_N→∞ sufficiently slowly by diagonalization; no polynomial rate is claimed. This does not evaluate giant coarse components, identify all primitive W6 encounter classes, or prove native density/J₂.

## 1. Exact rank-N frame and a genuinely coarse grouping

Use TRACE556's normalized Gabor isometry J:C^N→C^{N²}, (Jv)_z=N^-1/2<g_z,v>, z∈Γ_N=(N^-1 Z/Z)^2. Write K=J U_N J*, with K^d=J U_N^d J* and ∥K∥≤1, rank N. For any b>a>0 let A=e^{-(b+a)/N}, C=e^{-(b-a)/N}. The ratio F_Q(z)=det(I−C zQ)/det(I−A zQ) on the unit disk satisfies F_K=F_{U_N}. Every principal compression Q of K is a contraction of rank≤N, hence its ratio satisfies |F_Q|≤e^a by the elementary scalar disk ratio inequality (only ≤N eigenvalues can be nonzero).

Partition Γ_N into rectangular coarse cells by grouping consecutive coordinate residues along each axis into runs of length ceil√N (last run may be shorter). Thus cells have diameter O(N^-1/2), contain at most C N labels, there are O(N) cells, and the number intersecting a ball of radius R/√N is O((1+R)^2) uniformly for R≥1. This follows by the grid spacing of all full runs; a possibly narrow last run adds a fixed factor and does not change the estimate, also across the circular seam. Denote by P_S the orthogonal projection on fine frame labels belonging to any subset S of coarse cells, and E_S=J*P_S J their actual positive coherent aperture (0≤E_S≤I, Tr E_S≤C|S|).

This coarse partition is physically distinct from counting coincidences of exact Gabor labels. Indeed duplicating every fine frame label R times with analysis weight divided by √R preserves the physical determinant and replaces each frame entry K_ij by K_ij/R; for any fixed path length, coincidences of exact duplicate labels can have probability O(length²/R) under uniform duplicate enumeration while physical interference is unchanged. The coarse cell grouping keeps repeated visits to a phase-space cell counted together regardless of such label redundancy.

## 2. Uniform operator gap of every fixed number of Planck cells

For each fixed r there is q_r<1 for all sufficiently large odd N such that

 sup_{|S|≤r} ||E_S|| ≤ q_r.                                    (1)

We give the compactness proof because a trace bound Tr E_S=O(r) alone would not ensure this gap.

The nonzero spectra of E_S and the Gram compression P_S JJ*P_S coincide. Its entries on the selected fine labels are N^-1<g_z,g_w>. Standard plane Gaussian overlaps and the exact odd-comb coherent-periodization formula of TRACE556 §2 show: for a common translated center and rescaled coordinates ζ=√N(z−center), η=√N(w−center) in any bounded box, these overlaps converge uniformly, up to simultaneous diagonal unitary gauges, to the plane Gaussian coherent overlap kernel K_∞(ζ,η). Here the plane frame measure in these rescaled variables is Lebesgue dζ (grid cell area is 1/N). More explicitly one may choose the translated ordinary Weyl gauges: the common grid-center Weyl translation is a unitary, so its label phases conjugate the Gram diagonally and do not alter norm. The plane Weyl overlap is the usual Gaussian exp(−π|ζ−η|²/2) times its symplectic unit phase (consistent choice of reflected convention gives the same projection). In the torus periodization, for ζ,η in a fixed bounded set, every noncentral integer image has physical separation ≥1/2 for large N and hence overlap ≤C e^-cN by Gaussian decay, with summable image tails. The common normalization is 1+O(e^-cN). Thus the local plane overlap convergence is uniform, with no long-time dynamics or approximation of U involved. For centers whose rescaled periodic distance tends to infinity, the torus Gaussian overlap bound tends uniformly to zero once each label remains in its bounded rescaled cell.

Suppose (1) fails. Along a subsequence take |S|≤r with Gram norm→1 and pass to fixed number s≤r of cells (empty case impossible). After further subsequences every pair of cell centers has rescaled torus distance either bounded or tending to infinity. Bounded-distance linkage is an equivalence relation by the triangle inequality. Each equivalence class is a cluster of uniformly bounded rescaled diameter, and distinct clusters diverge. Off-cluster Gram blocks have operator norm tending to zero: each has at most O_r(N) rows and columns, entries O(1/N) times overlaps uniformly→0, so its HS norm→0. Therefore at least one cluster Gram norm tends to one.

Translate this cluster by one of its grid centers and multiply by the corresponding diagonal phase gauge. Its rescaled labels all lie in a fixed bounded rectangle, enlarge the rectangle slightly for boundary grid cells. They have spacing N^-1/2 in rescaled coordinates. The cluster Gram norm is bounded by the norm of the Gram restricted to **all** grid labels in that rectangle, by positivity/principal compression. Embed their ℓ² into step functions on grid squares, with amplitude factor √N (square area 1/N). The resulting integral kernel is piecewise constant, precisely the coherent overlap on pairs of grid nodes, since the finite matrix entry is 1/N times that overlap. Extend by zero off the grid square union in the fixed enlarged rectangle. Uniform local convergence and continuity of the plane overlap, plus the vanishing area discrepancy of grid boundary squares, give Hilbert–Schmidt convergence to the plane kernel restricted to the rectangle. In particular operator norms converge.

The latter integral operator is compact positive and has norm strictly below 1. Indeed the full plane normalized Gaussian coherent-state analysis is an isometry (standard Fourier inversion/Moyal identity, as in TRACE556). Its range is the Bargmann coherent-transform subspace, and the full overlap kernel is its orthogonal projection. The restricted operator is the compression of this projection to functions supported on the bounded rectangle. If its norm were 1, compact positivity would give an eigenfunction of eigenvalue 1. Extended by zero, this nonzero function would lie in the range of the full coherent projection (equality in the projection contraction). But every such function is a fixed Gaussian/phase factor times an entire Bargmann transform (the elementary Gaussian coherent-transform formula; differentiation of its Gaussian integral against an L² vector proves entire analyticity on compact complex sets). Vanishing almost everywhere on the open complement of the rectangle implies vanishing there pointwise by continuity, then identically by analytic uniqueness. Contradiction. This proves (1) by subsequence compactness, with no uniform bound on q_r as r→∞ claimed. The plane Gaussian coherent frame and analyticity are classical; novelty is only their application to this actual coarse signed graph deletion.

For Q_S=P_S K P_S acting on frame labels of S, (1) implies ||Q_S||≤||P_S J||²=||E_S||≤q_r. Moreover ||Q_S||_1≤||P_S J||_HS²=Tr E_S≤Cr, by nuclear/HS factorization and ∥U_N∥=1.

## 3. Harmless exact graph locality truncation and bounded compression ratios

Let δ_N=log N/√N. Set K̃_ij=K_ij if dist(i,Fj)≤δ_N, zero otherwise. The actual one-step Gaussian bound of TRACE556 gives ∥K̃−K∥≤D sup_bad |K_ij|=O_B(N^-B) for every fixed B, because sup_bad≤C/N e^-c log²N. Denote this error ε_op. Every principal compression has the same op difference and nuclear difference ≤D ε_op. The trimmed matrix need NOT have rank≤N or exact unitary powers.

For any principal compression Q of K and corresponding Q̃, |z|≤1 and radius R=A or C, ∥(I−R z Q)^-1∥≤(1−R)^-1=O_{a,b}(N). Consequently their determinant ratio relative to the untrimmed denominator or numerator is det(I+E) with ∥E∥≤C N ε_op. For N large ∥E∥<1/2 and the convergent logarithm series bounds |log det(I+E)|≤2D∥E∥=O(N³ε_op). This proves, uniformly for **all** principal compressions and |z|≤1,

 F_{Q̃}(z)=F_Q(z) exp[O(N³ ε_op)],    |F_{Q̃}(z)|≤e^{a+o(1)}.  (2)

In particular the full trimmed graph ratio differs uniformly from the physical ratio by a superpolynomially small error, while having only geometrically good edges. The complex O term here controls modulus and branch of the log series of the ratio factor; both determinants are nonzero there by the same norm bound.

If S contains at most r coarse cells, choose fixed q'_r∈(q_r,1) and R_r>1 with R_r q'_r<1. Then Q̃_S has norm≤q'_r and nuclear norm≤Cr+o(1). On |z|≤R_r, expand both determinant logs absolutely and use |A^d−C^d|/d≤C−A≤2a/N and |Tr Q̃_S^d|≤||Q̃_S||_1 (q'_r)^{d−1}. Thus

 sup_{|z|≤R_r}|log F_{Q̃_S}(z)|≤(2a/N)(Cr+o(1)) R_r/(1−R_r q'_r)=O_r(1/N),
 F_{Q̃_S}(z)=1+O_r(1/N).                                    (3)

This small-compression estimate is a signed analytic bound, not an absolute sum over all fine paths within the cell.

## 4. Exact coarse support activities without scalar block substitution

Use the existing complete fine Eulerian graph coefficient identity c(M)det(I−T P_M) times the actual edge product, with T=C/A, now on K̃. For each fine graph, project its occupied fine labels and edges onto the coarse cells, retaining multiplicities. Call its coarse connected components the components of the underlying undirected graph on these cells. A coarse component can contain several connected fine components sharing or overlapping coarse labels; they are grouped together. The coarse projected graph is balanced (summing fine incoming/outgoing counts), and each of its connected components is strongly connected. This last assertion follows by taking the DAG of strongly connected components: balance of total flux out minus in forbids a nontrivial source with outgoing edge, so a connected balanced directed graph has one strongly connected component.

For any nonempty coarse support S define exact occupation activity formally by

 G_S(z)=Σ_{T⊂S}(−1)^{|S|−|T|} F_{Q̃_T}(z),

with empty compression ratio 1. This sums precisely complete fine Eulerian graphs whose occupied **cell set** equals S, by inclusion-exclusion. Define B_S as sum of those whose coarse graph is connected, including all fine reconnection weights. Because distinct coarse components have disjoint fine label supports, complete graph weights multiply over them. Thus exact partition recursion is

 G_S=Σ_{π partition of S} ∏_{T∈π} B_T.                       (4)

These are identities of formal coefficient series. Equation (4) defines each B_S recursively as analytic function by subtracting partitions with ≥2 blocks from G_S. No scalar MacMahon formula on matrix-valued coarse edges is assumed or needed. For |S|≤r, (3) and cancellation of constant term in G_S give G_S=O_r(1/N) uniformly |z|≤R_r (take common R_r). Induction in |S| in (4), with at most the fixed Bell number of partitions, gives

 ||B_S||_{∞,|z|≤R_r} ≤ C_r/N,   1≤|S|≤r.                    (5)

All cycles/fine components sharing these cells, arbitrary length, are covered by this analytic bound, not by an absolute microscopic-history count.

## 5. Only polylogarithmically many bounded coarse supports can carry any connected graph

For each fixed r, use the actual classical hyperbolic shadow property used in TRACE556: every cyclic δ-pseudo-orbit (with small δ independent of length) has a true periodic shadow of the same closing duration with sup error O(δ). This elementary periodic version follows from the uniform periodic Green inverse of u_{j+1}−Lu_j and the tiny global Lipschitz correction of literal F, as in that source and its positive Gabor variation companion. It is valid also at the finitely many short periods here, with unique shadow inside the expansivity radius. The period is not asserted minimal.

If a coarse support S with |S|≤r can carry a nonzero connected coarse coefficient, then some balanced connected fine graph on it uses only nonzero trimmed entries. Orient coarse edges in the physical direction from matrix column to row (reversal of the algebraic graph convention, preserving balance/connectivity). A coarse edge from cell c to d implies some actual fine label in d lies within δ_N of F applied to a label in c. Thus the chosen cell centers follow F along this edge with error O(δ_N), by the O(N^-1/2) cell diameter and fixed Lipschitz bound of F. Every directed edge of a strongly connected coarse graph belongs to a simple directed cycle of length d≤r: follow a shortest simple directed path back from its target to its source. Its cell-center sequence is a genuine cyclic O(δ_N) pseudo-orbit, hence shadows a true fixed point of F^d. This holds for loops of length1 too.

If two such cycles share a cell, root them at that common cell; their true periodic roots lie within O(δ_N) of its center. The finite set ∪_{d≤r} Fix(F^d) of actual short-period points has strictly positive minimum separation between distinct points (for fixed r), since the map is hyperbolic; all these sets are finite. For large N the two shadow roots must be the same physical point, hence their geometric orbit is the same. The graph's simple cycles are connected via shared vertices, because they cover every directed edge and the underlying graph is connected. Therefore ALL of its cells are within O_r(δ_N) of the points of ONE actual periodic orbit of least period ≤r. No assumption of exact shared-center equality of the original periodic orbits was made; this conclusion uses only the bounded number of coarse cells, a true cyclic good-link condition and finite short-period separation.

There are a fixed number of these actual short periodic orbits depending on r. Each has ≤r points, each δ_N ball intersects O_r((log N)²) coarse cells. Hence number of possible nonzero connected supports S with 1≤|S|≤r is at most

 C_r (1+log N)^{2r}.                                         (6)

It is an upper bound on all possible supports, not a phase cancellation assumption. If no such graph exists, B_S is identically zero by its formal expansion and analyticity. Combining (5),(6),

 ε_N:=Σ_{1≤|S|≤r} ||B_S||_{∞,|z|≤1} ≤ C_r (1+log N)^{2r}/N →0.  (7)

## 6. Complete coarse connected-component removal and physical conclusion

Declare bad every coarse connected component on at most r coarse cells (including arbitrary fine labels in those cells, repeated visits, fine graph multiplicities, single and multiple cycle covers). Formula (4) preserves exact factorization over disjoint coarse supports, so the usual completing-compression inclusion-exclusion identity applies verbatim with these B_S, completing by principal compression to the union of ALL other cells. For each graph with j such bad coarse components the sum over its nonempty selections contributes exactly Σ_{l=1}^j(−1)^{l+1}binom(j,l)=1. Thus the trimmed ratio deleting this entire class is analytic, and (2),(7) bound its uniform difference from the full good-edge ratio by e^{a+o(1)}(e^{ε_N}−1)=o(1). Finally the good-edge ratio differs from literal F_{U_N} by the superpolynomial error of §3. Hence the same o(1) holds for the actual positive scalar ratio e^-2a|F_{U_N}|² and any fixed finite translated products by uniform boundedness; no auxiliary origin or phase averages enter.

For each fixed r the error estimate holds uniformly for all sufficiently large odd N at the fixed pair a,b. By increasing r along sufficiently late thresholds one may choose an integer r_N→∞ as slowly as necessary, so the union of all coarse connected supports up to r_N remains deletable with o(1) error. This diagonal consequence has no effective growth rate and is not uniform in arbitrary r_N (the aperture gap and short-period separation constants depend on r). If desired finitely many fixed a,b can be handled by the same diagonal sequence.

This coherent geometric deletion complements the weighted-tree giant spread EXACT-label component theorem: here the counted support is the coarse phase-space cell set and cannot be defeated by duplicate-label oversampling. Both retain every reconnection sign within declared graph components and allow arbitrary other dense components. Neither establishes that the complement of the actual primitive W6 matching is exhausted by these graph components, nor bounds global cross-phase interference of surviving giant coarse supports. In particular the unweighted density lower ramp at u=1, fixed microscopic-time Sine₂ and original J₂ are not established.
