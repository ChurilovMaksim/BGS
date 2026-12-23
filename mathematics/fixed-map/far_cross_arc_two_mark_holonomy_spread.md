# Arithmetic spread of the bare crossed two-mark term over physical holonomy

**BGS-TRACE-1069.**

Literal fixed U=KM at tau=10^-80, zero characteristic, N=41^n, b=40 and good clocks m=br asymptotically in the canonical band, 41∤m. Let L=ceil(.07r)+O(1), a=bL and M_*=m−2a. This proof concerns the two **bare uncharged** opposite-positive mark placements. On the upper timeline there are two paired length-a blocks with gaps (M_*,0); on the lower the gaps are (0,M_*). Sum the allowed b-grid absolute root placements independently on the two timelines. Any equal-predecessor charge in the expansion of a true mark guard and any overlap width are outside the assertion. This explicitly defined bare term is the uncharged two-cycle shell in the all-start signed sieve (one may attach the Boolean sign separately).

Write D=A(v)−A(u) by the original physical roots, A(u)=Σ S^j u_j, so D∈41G at good clocks. Let J_D(m) be the actual ordinary signed score of this bare term in a fixed chamber. Then uniformly for D∈41G,
   |J_D(m)| ≤ C_tau [1 + r |tr_N U^(M_*)|],
and hence its canonically weighted score in any fixed chamber is o(1) as N→∞, uniformly even in a chamber selected with m. This is a genuine cross-arc bound after holonomy projection. Summing the chambers restores the original two-mark shell proportional to r² |tr_N U^(M_*)|², which is not bounded by this argument.

## 1. Twist at arbitrary original trace roots

For e=(I−S^(−m))ξ, the holonomy Fourier twist has the exact identity
 χ_ξ(D) a_u conjugate(a_v)
 = Tr(D_{−e} W(u)) conjugate(Tr(D_{−e} W(v))).
Here W(u) is the physically rooted chronological word product. To verify it, conjugate the Weyl part by \(D_\xi W(u)D_{-S^{-m}\xi}\); this is χξ(A(u)) W(u). Move the two root Weyl factors together by cyclicity. Their scalar cancels between the shores at ξ and −ξ as required by the common sign −e on both traces. This does not rotate away the holonomy definition: it places one Weyl insertion at each original root, which can occur at arbitrary dates relative to the marked blocks. The e-values are exactly 41G, each represented R=41² times. In inverse Fourier bounds we may take the average over e∈41G of absolute twisted contributions.

With no insertion in a matched core, its K_0^a transfer is the identity-vector projection P plus an O(q_tau^a) error. Full projected sewing of these two equal blocks produces two independent singleton loops, one with the length-M_* upper propagation, the other with the length-M_* conjugate lower propagation. Boundary rank-one operators whose left/right legs are normalized Weyl matrices amount exactly to inserting those unitary Weyl matrices at the affected connector loops, one factor 1/N per sewn core. The two ordinary traces then become their normalized traces; no further power of N is paid. This follows by the same direct index contraction as sewing P=|I><I| in normalized Hilbert--Schmidt norm. In a singleton loop, free powers U commute with each other, so a single insertion anywhere in that loop gives tr_N(D_z U^(±M_*)) up to sign and conjugation in z. An untouched loop is q=tr_N U^(M_*) or its conjugate. On the two loops, arbitrary products of unitary insertions and U powers have normalized trace of modulus at most one.

A root at a boundary of a positive gap is assigned to that gap; a root at the touching gap is allowed as that gap's (single) seam insertion. Other roots inside paired cores are accounted for next. Roots on the b-grid are a subset of the fine dates counted below.

## 2. Interior insertions and arithmetic lock at two depths

Let E_j=K_0^j−P. Its norm is at most q_tau^j (also E_0=I−P). It maps a nonzero Weyl grade v to S^jv with exact scalar or to zero, never to the identity grade. Left/right Weyl multiplication shifts a Weyl grade unitarily up to a scalar. Exclude e=0 initially.

* One insertion T_e inside a core at depth d gives \(K_0^d T_e K_0^{a-d}\). Expanding the end powers as P+E, the P–P term is zero. The two one-P terms give a normalized rank-one leg with one Weyl insertion at one of the two ends: its label is ±S^j e for the appropriate j, and its coefficient is at most q_tau to the distance from that end. The both-E term has norm O(q_tau^a).
* Two insertions in different cores are two independent such moves. The sum over both depths of the endpoint distance weights is O_tau(1). Bounding the two resulting normalized connector loops by one suffices, even if they land in the same loop.
* Two insertions in one core at ordered depths d_1≤d_2 give three intervening K powers, lengths p=d_1, d=d_2−d_1, z=a−d_2. Expand the two outer K powers and, when needed, the middle power. With both outer P the scalar expectation equals ⟨D_{±e},K_0^d D_{±e}⟩ up to a phase. For d=0 it has modulus one. For d>0 it is zero unless (S^d−I)e=0 and otherwise at most q_tau^d. This uses the exact weighted permutation of K_0, not an operator mixing approximation or a uniform random phase.
* With exactly one outer E and the other P, the inner core product contributes at most q_tau^(outer distance) and a single normalized Weyl boundary insertion (possibly label zero) in one loop. The other loop remains untouched and gives |q|. Sum the outer distance geometrically and allow O(r) choices for the other depth. With both outer E and middle P, the coefficient is at most q_tau^(p+z), summable for both roots. With all three E the norm is O(q_tau^a). The norms of error blocks without rank-one representation can be multiplied by at most a fixed power of N under the bounded-size trace network contraction; their exp-smallness survives all O(r²) root placements.

For the d>0 scalar case, the two split cat eigenvalues have order 5 mod41 and \(v_{41}(\lambda^d−1)=1+v_{41}(d)\) when 5|d, and zero otherwise. The same valuation holds for the inverse eigenvalue. Thus
   #{e∈41G:(S^d−I)e=0} ≤ 41²(1+d)².
Indeed on 41G≅(Z/41^{n−1})² the kernel size is 41^{2min(n−1,v)}, and 41^{v}≤41d at nonzero d (including large valuations). Averaging the d>0 scalar term over e therefore gains \(O(q_\tau^d(1+d)^2/N²)\). Summing depths costs only O_tau(r/N²) times |q|². The same-depth contribution d=0 has only O(r) placements and carries |q|²; it is bounded by O(r)|q|. This is the arithmetic cancellation across generic temporal separation. The rare high-valuation gaps cannot spoil it because q_tau^d is summable against d².

## 3. Free roots and exact Parseval in the crossed loops

For e=0, every insertion is identity. The total bare score is O(r²)|q|² and appears in the Fourier average with fraction R/N², hence O(1). For e≠0 and both roots on free connector arcs, if they land in different singleton loops, the twisted normalized product comprises two coefficients at labels ±S^j e (j=0 for untransported root insertions). These label maps are injective on 41G. Since coefficients of U powers have ℓ² norm one in the original normalized Weyl basis, Cauchy–Schwarz gives
   |41G|^-1 Σ_{e∈41G} |tr_N(D_{A e}U^M) tr_N(D_{B e}U^{M'})| ≤ R/N²
whenever A,B are the prescribed invertible signed cat shifts. This controls O(r²) free placements by O(1). In this opposite-positive geometry, roots in the two nonempty free arcs necessarily land in distinct loops. The only free/free situation with both in the same loop uses a touching seam on one shore: it has O(r) placements and an untouched q trace. Root choices both at seams have O(1) placements.

For one root in a core and the other free, move the former to either boundary as in §2. Sum its boundary-distance weights at cost O_tau(1). If the two tags enter different loops, the same Parseval bound applies because the boundary tag label is ±S^j e, independent of the actual grade history. If they enter the same loop, the other trace is untouched and pays |q|. There are only O(r) choices for the free root. The trace factor and errors in all previous classes combine to the displayed \(O_\tau(1+r|q|)\) per chamber.

Finally \(M_*=b(.86r+O(1))\) has bounded multiplicity on the good clocks. The audited native bound \(\sum_{|j|≤2N}|tr_N U^j|\ll_\tau N/\sqrt{\log N}\) thus gives \(N^{-2}\sum_m w(m/N)|J_D(m)|=O_\tau((\log N)^{-1/2})\). Taking the absolute inverse-Fourier average was only within a prescribed chamber, not across all D. In fact the raw ξ=0 shell is precisely the uncharged two-mark trace energy. Hence the arithmetic distinguishes genuine cross-arc local holonomy spreading (especially the depth-lock predicate) from control over coherent addition across all possible holonomies. No bound on the full rare-charge sectors, all-cycle interaction, or \(V_N\) follows.
