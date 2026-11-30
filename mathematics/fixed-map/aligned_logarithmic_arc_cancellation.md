# Signed cancellation of logarithmic common arcs

**Status:** analytic proof with independent internal review, 30 November 2026. No external review or formal verification is claimed. The exact finite algebra is independently checked by [the replay](../../computations/verification/verify_aligned_logarithmic_arc.py). The connection to the original odd-dimensional fixed pin is [BGS-FM-021](position_chain_mixing.md).

Both results allow an arbitrarily edited complement of a single contiguous logarithmic matching arc. The first fixes one rooted alignment and gives an exact renewal determinant identity. The second bounds the once-counted union of two adjacent alignments, including exact corrections for their signed overlaps. Neither asserts a union over all alignments at logarithmic arc length or the full Heisenberg estimate.

## 1. One rooted alignment

Let U be unitary, W=U⊗overline(U), D the orthogonal projection onto the coordinate equality states |ii⟩, Q=I−D. The unit vector v=N^-1/2 Σ_i |ii⟩ is fixed by W, so reduces it. Restrict to v^⊥ and replace D by D′=D−vv*. On D′, A=D′ W D′ identifies with P−J, P_{ij}=|U_{ij}|², J=N^-1 11ᵀ. By FM-021, at the literal pin eventually ρ=||A||≤10^-63. Write B=D′WQ, C=QWD′ and D_b=QWQ. For each rooted aligned sequence σ∈{D,Q}^m, the signed mass of pairs with that exact equality pattern is trace of the corresponding product of projection and W factors. Any word containing Q kills the invariant v term, so its signed mass uses D′ instead of D. A mixed word with k matches and r matched runs has |sum|≤(N−1)ρ^{k−r}: cycle trace on D′, and its k−r adjacent equal steps yield copies of A. This already bounds every arbitrary collection of mixed binary patterns with ≥m/100 adjacent matches by (N−1)2^mρ^{m/100}=exp(−cm).

### Exact renewal gain: one logarithmic run suffices

For L≥2 define finite memory M_L tracking the trailing number of D symbols 0,…,L−1, with state 0 in Q and states j≥1 in D′. Its block update resets memory to 0 by QW from any state, or increments j to j+1 by D′W when j<L−1. Trace(M_L^m) equals the once-counted signed sum of aligned binary words with no cyclic run of L consecutive D and includes the all-Q case. A cyclic path containing Q uniquely fixes the memory trajectory; all-D has none. If using column-oriented updates the factors of a path are in reverse time order, which gives exactly the same summed binary set since the avoidance rule is reversal invariant.

For |z| small, write the Schur pencil on Q for W:

F₀(z)=I_Q−zD_b−z² C(I−zA)^−1B.

The corresponding pencil for M_L after eliminating positive memory states is

F₁(z)=I_Q−z D_b−Σ_{j=1}^{L−1}z^{j+1} C A^{j−1}B
     =F₀(z)+z^{L+1} C A^{L−1}(I−zA)^−1 B.

Consequently the ratio of its determinant to det(I−zW|v^⊥) is det(I−zA)^−1 det(I+E(z)), where E=F₀^-1(F₁−F₀). The exact signed mass S_L(m) of mixed aligned binary words with at least one run of length L is

S_L(m)=m [z^m] log det(I+E(z)).

Indeed the trace difference of all words on v^⊥ versus avoided words includes the all-D′ term trace(A^m), which cancels precisely with the det(I−zA)^−1 factor. This implements the alternating overlap corrections exactly; no absolute bound for once-counting overlaps is used.

For r=e^−1/m, F₀^−1 is the Q-compression of the unitary resolvent and has norm ≤(1−r)^−1. Thus ||E||≤C_ρ mρ^{L−1}; rank E≤N−1. If mρ^{L−1} is sufficiently small, the Taylor log bound gives |log det(I+E)|≤2N||E|| for the whole Cauchy disk. Therefore

|S_L(m)|≤C_ρ N m² ρ^{L−1}.

Uniformly on fixed positive Heisenberg bands, L≥(3+ε) log(N)/|log ρ| gives a power of N decay (can choose L larger for superpolynomial decay). There is no condition on the # or placement of unmatched letters or on how many other common blocks there are. A pair rotating the other *at a different alignment* is not excluded by the word 'mixed'; this result does not separately remove that intersection or take a union over alignments.

### Spectral approach cannot create a uniform cutoff gap

The ζ-pencil at |ζ|>ρ is F₀(ζ)=ζ−D_b−C(ζ−A)^−1B on Q; the memory pencil removes the tail whose norm is ≤ρ^{L−1}|ζ|^{−(L−1)}/(|ζ|−ρ). On |ζ|=1±ε, ε=Cρ^{L−1}, its product with F₀^-1 has norm <1 for a suitable fixed C and ρ small. Matrix determinant homotopy then yields exactly dim(v^⊥)=N²−1 spectral roots of the memory matrix in that annulus, counting multiplicity. Equivalently, the |ζ|>ρ Schur resolvent only puts the large memory eigenvalues power-close to the unitary circle, not inside a large damping disk. One can use the more precise norm 1/dist(ζ,σ(W|v^⊥)) to count roots in connected components of small disks around unitary eigenvalues. In particular the component containing 1 retains at least N−1 roots (traceless commutant), all within O(N²ρ^{L−1}) of 1. For log-growing L this destroys any strategy requiring an N-independent spectral gap. At ρ=0 and L≥2, already D′WD′=0 and the forbidden mixed runs have exactly zero signed mass, so memory trace equals the original trace on v^⊥ at every time. Any exact traceless commuting eigenoperator of U with zero coordinate diagonal lies in Q and remains a memory eigenvector with eigenvalue 1. No such exact symmetry is claimed for the physical map.

## 2. Once-counted union of two adjacent alignments

Let W=U⊗bar U acting on the two coordinate copies, P_{ab}=|U_{ab}|², q=max P_{ab}≤C/N, ||P−J||≤ρ<1. FM-021 provides the literal input with ρ≤10^-63 eventually. Time i matrix rows carry (a,b)=(x_i,y_i), columns (c,d)=(x_{i+1},y_{i+1}). Color 0 equality is c=d; color 1 equality is a=d. Let D be the usual diagonal equality projector. For color 1 define V₂ e_a=U^*e_a⊗e_a, an isometry, and D̃=V₂ V₂*. The restricted time kernel for a=d is exactly W D̃: its matrix is U_ac conjugate(U_bd) 1_{a=d}. Directly, W V₂ e_a=e_a⊗bar U e_a and V₂* W V₂=P. Hence each color plus/minus test (equality/mismatch) is applied by a projection on the right of W; if both tests occur at the same time, the combined factor is exactly W P̃ P₀, with P̃=D̃ or I−D̃ and P₀=D or I−D depending on signs. Indeed direct entrywise restrictions for color 1 are W D̃, color 0 simply keeps or drops columns where c=d. All such factors are contractions. Simultaneous equalities have norm ≤√q because V₂* restricted to the range of D is diagonal with entries U_aa (up to immaterial conjugation), so ||D̃ D||≤√q.

Write D₀=D, D₁=D̃, Q_c=I−D_c. The normalized constant vector in either rank-N color range is v_c=V_c 1/√N, with V₀ e_a=e_a⊗e_a, and W v_c=v_c. Since V_c* W V_c=P, for every k≥1,
||(W D_c)^k−v_c v_c*||≤ρ^{k−1}.
In particular Q_c (W D_c)^k has norm ≤ρ^{k−1}. We do not assert that the two v_c agree, nor replace one with the other.

Consider the set of rooted word pairs with at least one of the two specified colors having mixed equality/mismatch and a cyclic run of at least L equalities. For each color and each time index i define an anchor event: color mismatch at i−1 and color matches at i,…,i+L−1. The desired set is exactly the union of 2m anchor events, counted once by ordinary alternating inclusion–exclusion. An all-equality pattern for one color has no anchor in that color; the other color may still anchor. For a fixed selection of anchor events, put their constraints into the matrix trace, imposing no restrictions from unselected events. The signed trace is exactly its pair weight. Our estimates concern this *entire* unweighted selection, not pointwise absolute path terms.

In any nonempty consistent selection, same-color anchors are separated cyclically by at least L+1. Order all selected anchors around the circle (break ties by color); gaps d may be zero only for an opposite-color tie. For d≤L the two colors are opposite, and for d<L the matching intervals overlap on L−d time positions. Every simultaneous-match site lies in exactly one such neighbor overlap: three active matching intervals are impossible, and intervals all have the same length. At these overlap sites the transfer costs √q each.

Call an anchor good if its incoming gap is at least L+1, or if its color is 0 and its incoming gap is exactly L. In the first case its preceding mismatch site has no other tested projection. In the color-0 touching case that factor is W D̃ Q₀, so it still kills v₀ when immediately followed by the clean color-0 run. In both cases no previous matching interval interferes inside the new matching run. If its next gap d≥L/2, then the first floor(L/2)−1 factors in that run are uncontaminated (the next mismatch is at start+d−1), so the preceding mismatch together with the clean prefix contracts by ρ^{floor(L/2)−2}. If instead d<L/2, then its outgoing overlap is ≥L/2 positions, providing q^{L/8} after reserving half of the overlap exponent for a separate count. Each chosen good-prefix block is disjoint from all other chosen prefixes or overlap factors; it ends before the next anchor's mismatch or overlap. Different overlap charges refer to disjoint sites. Therefore the modulus of this signed intersection is at most

N² ε^{#good} ∏_{gaps d<L} q^{(L−d)/4},
ε=max(ρ^{floor(L/2)−2},q^{L/8}).

Here trace costs only the ambient dimension N², and every uncharged constrained factor still has norm ≤1. Pure ‘touch’ d=L is not assumed to give a norm loss for color 1; that asymmetry is crucial.

To sum absolute values of the signed intersections, set u=Σ_{j=1}^L q^{j/4}=O(q^{1/4}). Between consecutive anchors in a cluster (all gaps ≤L), next colors alternate. Summing weights for an internal next gap costs at most u+ε when entering color 0 (d=L gives a good anchor), and at most u+1 when entering color 1. Thus any pair of consecutive steps costs at most p=(u+ε)(u+1)<1/2 for large N. The sum over all internal cluster paths of all lengths is O(1), uniformly in N; choose root color and position independently, ignoring consistency to upper bound. If a configuration has r≥1 roots (incoming gaps ≥L+1), its total summed contribution is bounded by N²(2Cm ε)^r. Summing r is O(N²m ε) if mε≪1. If there are no roots, choose a starting time/color (2m choices) and at least ceil(m/L) anchors. Dropping the closing gap weight only increases the bound. The same alternating internal step estimate bounds all such configurations by O(N²m p^{(ceil(m/L)−2)/2}). This includes wrapping clusters and simultaneous-start ties. The alternating signs of exact inclusion–exclusion now imply

|signed union| ≤ C N² m [ε+p^{(ceil(m/L)−2)/2}].

Take L=ceil(A log N) sufficiently large fixed A, and m in any fixed positive Heisenberg band. This gives a negative power of N; larger L=o(m) can give superpolynomial rates subject to the displayed bound. The number and length of all other matching or nonmatching runs are unrestricted.

If the set is intended to exclude every forward rotation rather than just the all-equality color at its own alignment, remove their overlap separately. For y a rotation of x, a mixed chosen alignment with L matches supplies a repeated length-L substring at nonzero offset in x; the L constraints have rank L if L≤m/4 (the partial translation graph has no full cycle). Its absolute amplitude is |a(x)|², and the usual closed positive P-chain rank estimate costs C q^L, times a polynomial number of starts/rotation choices. Reverse rotations similarly impose reflection equalities of rank ≥(L−2)/2 at a given matching interval (at most two fixed sites and at most two occurrences per unoriented pair). Use |a(x)a(Rx)|≤(|a(x)|²+|a(Rx)|²)/2 and change variable in the second term. These absolute costs are superpolynomial at logarithmic L. Optional exclusions thus do not require any signed subset bound. No result for the union over all O(N) alignments, or for the full Heisenberg spectral defect, is asserted.

