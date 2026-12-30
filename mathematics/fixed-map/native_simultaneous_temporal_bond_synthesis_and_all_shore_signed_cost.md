# Simultaneous temporal bond constraints: sharp unitary synthesis probability and all-shore signed coefficient cost for native histories

This result sharpens the per-bipartition Bell-cycle theorem to **all chronological cuts at once**. It uses only an isotropic operator frame and exact chronology. In particular it applies to the actual native square-partition physical instruments of TRACE-2333/2334, not merely to a random-unitary replacement. A single target may be any unitary including a genuinely entangling operation on many physical shores. The upper bound allows arbitrary structured and adaptive tensor coefficients with temporal bond restrictions, and has a matching explicit multi-block lower construction. It also provides a robust bound at nonzero conditional process fidelity. The theorem does not evaluate the original unmeasured scalar BGS form factor.

## 1. General finite operator-frame theorem

Let H=C^M, E=HS(H) with unnormalized Hilbert–Schmidt norm. For K≥1 let L_j be finite coefficient spaces with chosen orthonormal bases indexed by w_j, and V_j:L_j→E be linear synthesis maps (not necessarily originating from CP instruments) with full frame bounds
$$
         \frac{1-\eta_j}{M} I\le J_j=V_j V_j^*\le\frac{1+\eta_j}{M}I,
                      \qquad 0\le \eta_j<1.                   \tag{1}
$$
Let B_{j,w}=V_j e_w, viewed as an M×M operator. Define the actual chronological synthesis
$$
 \mathsf V(c)=\sum_{w_1,\ldots,w_K} c_{w_1,\ldots,w_K}
                         B_{K,w_K}\cdots B_{1,w_1}.            \tag{2}
$$
For each internal temporal cut 1,…,j | j+1,…,K put its Schmidt rank cap d_j∈[1,M²], integer; define d_K=1 and d_0=1. These caps are simultaneous, not restrictions on the ranks of separate bond marginals in different representations. Let W be an arbitrary unitary on H. Among normalized or subnormalized c∈⊗ L_j giving the exact target \(\mathsf V(c)=\sqrt p W\) up to an overall unit phase, with rank at most d_j across every such cut, the optimal p satisfies
$$
 \boxed{\quad
 \frac{\prod_{j=1}^K(1-\eta_j)}{M^{2K}}\prod_{j=1}^{K-1}d_j
    \ \le\ p^{\rm opt}_{\mathbf d}(W)\ \le\
 \frac{\prod_{j=1}^K(1+\eta_j)}{M^{2K}}\prod_{j=1}^{K-1}d_j .\quad}       \tag{3}
$$
These are exact finite inequalities. If (2) is physically a word instrument, c with ||c||≤1 is realized by a single environment effect |overline c><overline c| and p is its probability on every input, including arbitrary entangled references. In the abstract frame theorem p is simply the squared operator synthesis amplitude. No extra feedback correction is included in this single coefficient outcome. The case K=1 agrees with the inverse-frame theorem; arbitrary small caps are allowed. The caps M² are the unrestricted optimal chronological bond scale.

## 2. Upper bound via exact Schmidt gauges, rectangular time evolution and exterior-power norm

It suffices to take ||c||=1 unless c=0. For every j define S_j to be the prefix support subspace of c in L_1⊗…⊗L_j, i.e. span of all partial contractions with suffix vectors. Its dimension r_j is precisely the Schmidt rank at that temporal cut. Define S_0=C, S_K=span{c}, and choose orthonormal bases ψ^{(j)}_β of each S_j, with ψ^{(K)}_1=c and ψ^{(0)}_1=1. The support spaces satisfy S_j⊂S_{j−1}⊗L_j: contract a suffix vector and then any test vector in L_j; the resulting j−1-prefix vector lies by definition in S_{j−1}. Thus for each j we have exact coefficients a_j(β,α,w) such that
$$
  \psi^{(j)}_\beta=\sum_{\alpha,w} a_j(\beta,\alpha,w)\psi^{(j-1)}_\alpha\otimes e_w,
  \qquad \sum_{\alpha,w} \overline{a_j(\beta,\alpha,w)}a_j(\beta',\alpha,w)
                     =\delta_{\beta\beta'} .                   \tag{4}
$$
In particular Σ_{β,α,w}|a_j|²=r_j. Expanding (4) successively gives the exact chronological matrix-product representation of c with internal dimensions r_j≤d_j. This is the elementary orthonormal prefix construction of a canonical matrix-product vector; no unproved assertion about optimizing over arbitrary tensor-network representations is used.

Define a rectangular physical operator G_j:H⊗C^{r_{j−1}}→H⊗C^{r_j} whose (β,α) block is Σ_w a_j(β,α,w) B_{j,w}. From (1) and (4),
$$
             \|G_j\|_{\rm HS}^2\le (1+\eta_j)r_j/M.             \tag{5}
$$
The multiplication of these actual rectangular operators in their physical time order, with trivial 1-dimensional endpoint bond spaces, is exactly \(G_K\cdots G_1=\mathsf V(c)\), by (2),(4). This crucial identity still holds when every internal bond depends on all earlier or later labels.

For any rectangular operator G whose two spaces have dimension at least M, its induced Mth exterior power has operator norm the product of its M largest singular values (write the usual singular value decomposition and its wedge). If fewer than M singular values are nonzero this norm is zero. By arithmetic-geometric mean applied to their squares,
$$
        \|\bigwedge^M G\|_{\rm op}
                  \le (\|G\|_{\rm HS}^2/M)^{M/2}.               \tag{6}
$$
Exterior power respects rectangular composition. Since \(\mathsf V(c)=\sqrt p W\), its Mth exterior norm is p^{M/2} (the determinant of W has modulus one). Submultiplicativity of the exterior powers and (5),(6) therefore give
$$
 p^{M/2}\le\prod_{j=1}^K\left(\frac{(1+\eta_j)r_j}{M^2}\right)^{M/2} .       \tag{7}
$$
Take the 2/Mth power, use r_j≤d_j and r_K=1, obtaining the upper bound in (3). Neither an operator-norm multiplication estimate on individual history words nor independence of their coefficients would give this determinant constraint. In particular it handles arbitrary complex temporal bonds jointly, not just separable histories or one chosen cut.

## 3. Matching lower construction: telescoping virtual unitary labels

For each j=1,…,K−1 choose d_j members W_{j,α} of one Hilbert–Schmidt orthogonal unitary error basis on H, so Tr(W_{j,α}* W_{j,β})=Mδ_{αβ} (the basis can be chosen independently at each j, e.g. ordinary Weyl shifts/phases; no relation to the physical native kick is necessary). At j=0 set W_{0,1}=I, and at j=K set W_{K,1}=W. Define an operator tensor x on E^⊗K by summing the following tensors over every virtual label sequence α=(α_1,…,α_{K−1}):
$$
   x=\sum_{\alpha} \bigotimes_{j=1}^K
         M^{-1/2}W_{j,\alpha_j} W_{j-1,\alpha_{j-1}}^* .        \tag{8}
$$
The endpoint labels α_0=α_K=1 are fixed. Every constituent product in operator chronology is exactly M^{-K/2}W, by telescoping the adjacent unitaries. Each tensor has norm one. Two different virtual paths are orthogonal: at the first differing label α_j, their immediately preceding α_{j−1} agrees, and the jth local inner product is zero by unitary invariance and orthogonality of the W_{j,α}. Consequently
$$
   \|x\|^2=D:=\prod_{j=1}^{K-1}d_j,\qquad
   \mathsf M_K x=D M^{-K/2}W.                                \tag{9}
$$
The rank of x at every chronology cut is at most d_j: fix its crossing virtual label and sum the two disjoint prefix/suffix virtual sets separately; (8) is the resulting sum of at most d_j tensor products across that cut. The actual coefficient-space inverse-frame maps T_j=V_j*J_j^{-1} satisfy V_j T_j=I and \(\|T_j\|\le\sqrt{M/(1-\eta_j)}\). Apply them on the local factors of (8) to obtain c_0=(⊗ T_j)x. It preserves those simultaneous rank caps, realizes the right-hand target of (9) exactly in the actual chronology, and has
$$
                       \|c_0\|^2\le D M^K\prod_{j=1}^K (1-\eta_j)^{-1}.    \tag{10}
$$
Normalize c_0. Its squared output amplitude is at least D M^{-2K} ∏ (1−η_j), exactly the lower bound in (3). This construction works for every nonconstant list of integer caps up to M² and every arbitrary target unitary, not only a selected Haar-typical one. It also proves that the upper bound's product over the temporal bonds, rather than a maximum or a single-cut bound, is optimal.

## 4. Robust necessary bound for approximate targets

The determinant condition is sharp for an exact unitary but singular outputs may still have nonzero conditional fidelity. Let B=\(\mathsf V(c)\) and p=||B||_HS²/M. If f∈(0,1] and the normalized output Choi-state fidelity with W is at least f, then |Tr(W*B)|≥sqrt(f) M sqrt(p), implying Σ_i s_i(B)≥sqrt(f) M sqrt(p). For any integer 1≤m≤ fM/4, the sum of its first m−1 singular values is at most sqrt(m M p)≤(sqrt(f)/2) M sqrt(p). The remaining M−m+1 values are at most s_m, so
$$
              s_m(B)\ge \tfrac12\sqrt{f p}.                     \tag{11}
$$
Hence the mth exterior power of B has operator norm at least (sqrt(f p)/2)^m. Apply the mth exterior version of (6), and use (5) for every rectangular G_j with the same m. This gives the robust probability bound
$$
                 p\le\frac4f\prod_{j=1}^K\frac{(1+\eta_j)d_j}{M m}.          \tag{12}
$$
For fixed f and sufficiently large M choose m=floor(f M/4) so m≥f M/8. The bound is then at most (4/f)(8/f)^K M^{-2K} ∏(1+η_j)d_j. In particular the exact strong-converse exponent of the bond product survives any fixed nonzero conditional Choi fidelity; only a fixed factor per block is lost. For coefficient norms below one use the same normalized bound times their squared norm; zero outcomes are vacuous. The inequality makes no assumption that the acceptance probability is input-independent for approximate B (p is its actual probability on maximally mixed input).

## 5. Native many-shore measured history frames: simultaneous sharp signed reconstruction law

For the actual finite native unitary U_N and fixed square-normalized small Gevrey apertures with positive completion, the physical word frame V_{r_j} from TRACE-2333/2334 at every r_j≥C_A log N has \((1-\epsilon_N)I/N\le V_{r_j}V_{r_j}^*\le(1+\epsilon_N)I/N\) with ε_N=O(N^{-A}) by the logarithmic depolarization and four-index HS reshuffling. See the preceding Bell-cycle theorem for the dimension cost; independent repeated blocks give arbitrary inverse polynomial error. The clocks and number K of blocks can grow. Tensor q actual forward and/or conjugate copies (q≥1); their complete per-block operator synthesis is the tensor product of physical V_{r_j} or their conjugates, followed by the natural fixed index identification with HS(H^{⊗q}). It has the same frame bounds with M=N^q and factors (1±ε_N)^q instead of 1±η_j. These two factors need not be symmetric: the proof (5)–(10) uses only their respective upper and lower bounds, or one may insert them directly in (3). Thus for any q-copy unitary target, even an entangling target, and any temporal bond caps d_j≤N^{2q}, the following exact two-sided coefficient-amplitude law holds:
$$
 (1-\epsilon_N)^{qK}N^{-2qK}\prod_{j<K}d_j
   \ \le\ p_{\mathbf d}^{\rm opt}\ \le\
 (1+\epsilon_N)^{qK}N^{-2qK}\prod_{j<K}d_j.                    \tag{13}
$$
For polynomially growing q,K choose A so qK ε_N=o(1), uniformly over all clocks and caps; then the two sides have ratio 1+o(1). This theorem assumes no q-fold dynamical decorrelation and introduces no averaging; the tensor frames are independent label slots of the same actual physical measured instrument.

In particular q=2 with one forward and one conjugated copy is the **signed pair coefficient matrix** C between their full histories (vectorized locally by pairing both labels at each chronology block). Its HS norm is precisely the Euclidean coefficient norm. After the ordinary reshuffle, imposing \(V_r C V_r^*=|\mathrm{vec}W\rangle\langle\mathrm{vec}W|\) is the chronological synthesis condition that the doubled output operator equals W⊗overline W, an N²-dimensional unitary. Let d_j now denote caps on the **operator Schmidt ranks of C** across every contiguous chronology cut, grouping row/conjugate-column labels belonging to the same block. Such caps are just the tensor Schmidt ranks of the vectorized coefficients used in (13). Normalizing C converts its exact output to squared amplitude p=||C||_HS^{-2}. Hence
$$
 \boxed{\quad \inf_{C:VCV^*=|\mathrm{vec}W\rangle\langle\mathrm{vec}W|,
                   \operatorname{rank}^{\rm op}_j(C)\le d_j\ \forall j}
 \|C\|_{\rm HS}=(1+o(1))\frac{N^{2K}}{\sqrt{\prod_{j<K} d_j}}\quad}          \tag{14}
$$
uniformly for arbitrary integer d_j≤N⁴ with polynomial K, all target W, and the actual native complete histories. For unsymmetrized finite errors the lower and upper factors are (1+ε_N)^{-K} and (1−ε_N)^{-K}, respectively. The upper construction permits complex signed coefficients, consistent with the physical paired expansion; it does not prescribe a positive or classical calendar language.

Consequently all chronological operator Schmidt bonds must be of the N⁴ scale for unrestricted O(N²)-cost reconstruction, in the sharp product sense of (14). At fixed state-dimension S, a cyclic finite-state automaton coefficient of the form tr(A_K(w_K,w'_K)…A_1(w_1,w'_1)) has every such rank ≤S²: after cutting, fix the two interface state indices; the remaining two state paths sum as a product of functions, over at most S² choices. An open-state automaton with specified boundary vectors uses only one crossing state, hence every rank ≤S. This applies to arbitrary label-specific complex matrix entries with no positivity assumption. For S≤N² the cyclic reconstruction cost is at least (1-o(1))N²(N²/S)^{K-1} from (14), a strictly stronger simultaneous bound than the earlier most-alternating-cut estimate. For S≤N⁴ the open-boundary cost is ≥(1-o(1))N²(N²/sqrt S)^{K-1}. At proportional Heisenberg duration with K comparable to r/log N, any S≤N^{2−δ} in the cyclic class (or S≤N^{4−δ} open-state) forces exponentially worse HS coefficient cost than the unrestricted N², with fixed δ>0. More generally the robust lower bound from (12) persists with only a constant factor per block if the reshuffled doubled synthesis is measured by fixed normalized Choi-state fidelity with the doubled target. This statement concerns operator reconstruction, not just one scalar contraction with special long unmarked returns.

For arbitrary q copies the same formula gives the all-shore norm cost N^{qK}/sqrt(∏ d_j), unrestricted temporal rank threshold N^{2q}, and the corresponding encoded-operator complexity. None of these costs follow from the independent-shore contraction estimate alone: the exact operator multiplication order and its exterior powers account for every simultaneous crossing constraint and the unitary lower construction saturates all of them. The generic MPS, exterior-power and unitary-basis facts used here are standard finite linear algebra, each derived explicitly as needed; the new content is the sharp simultaneous synthesis law and native quantitative realization in (13)–(14).

**Scope.** The proof is conditional only on the already audited actual physical logarithmic measured-frame theorem, not on random-matrix or classical independence of unmarked traces. It gives a quantitative obstruction to operator-level approximations of the unmarked coherent bulk by small-memory calendar selectors, even approximate fixed-fidelity ones. A scalar-specific signed method may evade operator reconstruction; nothing here computes J₂→−4/3, the canonical 8/3, or BGS-TRACE-005/BGS-BGS-001. No altered physical kick, extra ensemble, or new random origin has been used.
