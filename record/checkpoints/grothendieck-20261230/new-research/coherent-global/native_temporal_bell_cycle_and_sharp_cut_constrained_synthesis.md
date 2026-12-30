# Actual native coherent histories form a temporal Bell cycle: uniform all-cut Schmidt law and optimal cut-constrained synthesis

Consider the literal fixed native U_N, its actual lossless normalized square-partition instrument from TRACE-2333/2334 (with the genuine positive completion), and the fixed word-basis environment. All results below concern the physical finite channel; no extra map, independent twist, or randomness of U_N is introduced. Use unnormalized Hilbert–Schmidt vectorization. Let V_r map the complete chronological history coefficient vector to vec of its coherent operator sum, so its columns are vec B_w with B_w the actual r-step Kraus words. Set J_r=V_r V_r*. The full physical induced HS gap in TRACE-2334 and four-index HS reshuffling give, for every fixed A>0 after increasing a fixed logarithmic clock constant once,
$$
  (1-\eta_N)I/N\le J_r\le(1+\eta_N)I/N,\qquad
       \eta_N=O(N^{-A}),\qquad r\ge C_A\log N.                 \tag{1}
$$
For example apply the established traceless bound O(log N/sqrt N) repeatedly, since exact bistochasticity finds the scalar projector invariant. Reshuffling costs at most N in HS norm on the dimension-N² superoperator, hence at most N² in the relative Choi estimate; a sufficiently large fixed number of logarithmic blocks absorbs these factors. This elementary implication is also in the preceding coherent-history frame theorem. In particular J_r is positive definite. The exact minimal-norm coefficient realizing a prescribed physical operator Z is V_r* J_r^{-1} vec Z, by orthogonality to ker V_r. These preliminaries use the physical channel and not the original infinite-dimensional graded transfer.

## 1. The native chronological synthesis and the Bell-cycle tensor

Fix any number K≥1 of consecutive blocks of lengths r_j≥C_A log N, total length r. The lengths and the number of blocks may depend on N. Denote the actual local synthesis V_j=V_{r_j} and J_j=J_{r_j}, where the same fixed instrument is applied chronologically. Let H be the physical N-dimensional Hilbert space and E=HS(H). Each block's word Hilbert space is denoted L_j. Grouping the actual full r-word labels into the K block labels identifies the complete coefficient space with ⊗_j L_j by a fixed chronology permutation. Define the linear multiplication map
$$
   \mathsf M_K:E^{\otimes K}\to E,\qquad
   \mathsf M_K(A_1\otimes\cdots\otimes A_K)= A_K\cdots A_1.
$$
It is linear on the tensor product. Exact chronological composition gives
$$
                 V_r=\mathsf M_K (V_1\otimes\cdots\otimes V_K).           \tag{2}
$$
For the ordinary orthonormal matrix units E_{ab}=|a><b| of E, direct multiplication shows, for every Z∈E,
$$
 \mathsf M_K^*Z=\sum_{i_0,\ldots,i_K} Z_{i_K i_0}
      E_{i_1 i_0}\otimes E_{i_2 i_1}\otimes\cdots\otimes E_{i_K i_{K-1}}.   \tag{3}
$$
In particular ||M_K* Z||²=N^{K-1}||Z||²_HS. Identify each E as a tensor of an output coordinate and a dual input coordinate in the fixed matrix basis. Formula (3), when normalized, is literally the product of K−1 normalized maximally entangled links from each block output to the next block input, and one normalized boundary link with coefficients Z_{i_K i_0} between the final output and the initial input. For unitary W its boundary link has Schmidt coefficients all N^{-1/2}; thus
$$
                  \Xi_W=N^{-K/2}\mathsf M_K^*W                         \tag{4}
$$
is a normalized cycle of K Bell links on the K vertex blocks, with W on the final-to-initial link. An ordinary (not oriented) cycle with K=2 has its two separate links between the two vertices. K=1 has only the within-vertex boundary link. This is an exact tensor identity, not a random tensor-network model.

For any bipartition P of the K block vertices into two shores, let e=e(P) be the number of links whose two vertices lie on opposite sides, counting the boundary link (and both separate links at K=2). Then e is even, and (4) has exactly N^e nonzero Schmidt coefficients, all N^{-e/2}, across this partition. This follows by regrouping tensor coordinates on the two shores: within-shore links are normalized pure vectors on that shore, and each crossing link has N equal Schmidt coefficients; tensor the decompositions. Equivalently M_K*W has all N^e nonzero coefficients equal to N^{(K-e)/2}. These conventions include an empty shore, with e=0.

## 2. Every native minimal coefficient has an asymptotically exactly flat temporal Schmidt law

For arbitrary unitary W on the physical Hilbert space, define its canonical minimum-norm native coefficient vector f_W=V_r* J_r^{-1} vec W. It is not a hypothetical label choice; it is the explicit orthogonal minimum solution of V_r f_W=vec W in the complete physical history register. By (1), ||f_W||²=N²(1+O(η_N)), uniformly in W. For each block write V_j*=Q_j J_j^{1/2}, where Q_j=V_j*J_j^{-1/2} is an isometry of E into the word space. Let Z be the actual N×N matrix with vec Z=J_r^{-1}vec W. Then from (2) exactly
$$
             f_W=(\bigotimes_{j=1}^K Q_j J_j^{1/2})\mathsf M_K^* Z.       \tag{5}
$$
Because (1) holds at total r as well,
$$
 \|Z-NW\|_{\rm HS}\le\frac{\eta_N}{1-\eta_N}N\sqrt N,
 \qquad \frac{N\sqrt N}{1+\eta_N}\le\|Z\|_{\rm HS}\le\frac{N\sqrt N}{1-\eta_N} .          \tag{6}
$$
In particular, if sqrt(N)η_N=o(1), then Z is invertible and every singular value of Z lies in N[1−c sqrt(N)η_N,1+c sqrt(N)η_N]. The latter follows from the HS-to-operator bound and the min-max singular-value perturbation inequality. All these estimates are uniform for every unitary W, not just for typical targets.

For arbitrary bipartition P, the normalized product (3) with Z has exactly N^e Schmidt values. If the boundary crosses, its normalized Schmidt values are the singular values of Z divided by ||Z||_HS, tensored with the e−1 other equal Bell spectra. If it does not cross, its normalized state is entirely on one shore and has no effect on crossing Schmidt values. Thus all the nonzero Schmidt values are within relative O(sqrt(N)η_N) of N^{-e/2} by (6). In (5) the isometries Q_j preserve the Schmidt values, while each positive factor J_j^{1/2} is local to one shore and has singular values in [sqrt((1−η_N)/N),sqrt((1+η_N)/N)]. For a coefficient matrix C of a pure bipartite vector, invertible left and transposed right filters change each singular value by multiplicative bounds given by the products of their extreme singular values; this follows from the usual min-max characterization (or its inverse for the lower bound). Applying this to the two shore tensor products and then normalizing divides the common scale N^{-K/2} out, with relative factors bounded by [(1−η_N)/(1+η_N)]^{K/2} and its inverse. Therefore
$$
 \boxed{\quad\operatorname{rank}_{P}(f_W)=N^{e(P)},\qquad
  s_j(f_W/\|f_W\|)^2=N^{-e(P)}[1+O((K+\sqrt N)\eta_N)]\quad}       \tag{7}
$$
for every nonzero Schmidt value s_j, provided (K+sqrt N)η_N=o(1). The bound is uniform simultaneously over **every** bipartition, including highly alternating partitions, and all W. For any prescribed polynomial upper growth of K, the fixed A in (1) can be chosen in advance to ensure arbitrary inverse-power relative errors. Isometries into the enormous label spaces introduce no extra dimension factor. Formula (5) also gives the stronger elementary norm approximation f_W/||f_W||−(⊗Q_j)Ξ_W=O(Kη_N+η_N) by (6) and product telescoping after factoring each N^{-1/2}; (7) is a relative estimate for each Schmidt value and does not rely on the norm approximation alone when e grows.

It follows that the temporal entanglement Rényi entropies (all orders α∈[0,∞], with rank entropy at 0 and min-entropy at infinity) are e(P)log N+O((K+sqrt N)η_N). Indeed all lie between the min-entropy from the maximum stated Schmidt probability and the log of the exact rank. In particular every internal contiguous cut between sufficiently long blocks has exactly N² Schmidt values, so the minimum exact matrix-product-vector bond dimension across that temporal cut is N². Across alternating cuts with even K the entropy is K log N, not a bound merely growing with the number of coherent coordinates retained. For any normalized coefficient vector of Schmidt rank at most D across P, its overlap with f_W/||f_W|| is at most [D/N^e]^{1/2}[1+O((K+sqrt N)η_N)] (Cauchy–Schwarz on the D largest Schmidt values). All statements hold for the actual unmarked target W=U_N^r.

## 3. Sharp success law with a rank-constrained coherent readout: upper bound and robustness

Suppose a single collective environment outcome is represented by one coefficient vector c∈⊗ L_j, ||c||≤1, of Schmidt rank at most D across a chosen P; the actual POVM effect in the fixed word basis is |overline c><overline c|. Its selective Kraus operator is vec^{-1}(V_r c). No subsequent system feedback is included in this single-outcome synthesis question. Fix any target unitary W, and ask for V_r c=sqrt(p)vec W up to a unit scalar phase; p is its probability on every input, including entangled ones. Put d=D and restrict 1≤d≤N^e, as useful ranks beyond N^e cannot improve the unrestricted optimum. Applying the product block maps to c yields x=(⊗V_j)c∈E^⊗K, whose P-Schmidt rank is still at most d and whose norm is at most ((1+η_N)/N)^{K/2}. Pair its multiplication output with W and use (3)–(4):
$$
 N\sqrt p=|\langle \mathsf M_K^* W,x\rangle|
              \le\sqrt d\,N^{(K-e)/2}\|x\|
              \le\sqrt d\,(1+\eta_N)^{K/2}N^{-e/2} .             \tag{8}
$$
The first inequality is the trace dual pairing bound for a rank-d bipartite coefficient matrix against a matrix with all nonzero singular values equal to N^{(K-e)/2}: its nuclear norm is at most sqrt(d) times its HS norm. This proof includes nonproduct c with arbitrary coherent relations inside each shore. Therefore p≤(1+η_N)^K d/N^{e+2}.

More generally for arbitrary output operator B=vec^{-1}(V_rc), let p=||B||_HS²/N be outcome probability on maximally mixed input, and suppose its normalized Choi-state fidelity with W is at least f>0, i.e. |Tr(W*B)|²≥f N ||B||_HS². The same pairing gives the necessary bound
$$
                    p\le (1+\eta_N)^K d/(f N^{e+2}) .             \tag{9}
$$
Thus the constraint cannot be avoided by a fixed nonzero tolerated conditional fidelity. These are one coherent measurement-vector bounds; they do not claim that a general high-rank POVM effect is itself a vector of low Schmidt rank. A finite collection of separate admissible vectors targeting the same W gives the corresponding sum probability bound. Unrestricted coherent feedback after changing the record basis is the complementary operational theorem, not constrained by (8).

## 4. Matching lower construction for every rank and every bipartition

We construct d orthogonal pairs of normalized shore tensors in E^⊗K, whose pair products each have the same multiplication output N^{(K-e-2)/2}W. Every construction uses the exact matrix-unit basis and the same multiplication map. It is useful to denote the separate output and input coordinate at each link's endpoint (before multiplication); multiplication identifies the two ends of each interior link and sums the resulting label, leaving indices i_K,i_0 as external output/input. Within any chosen group of coordinates these manipulations are just index contractions, as in (3).

**Boundary link does not cross.** Choose the computational basis index at every crossing link, fixing its same index at its two ends. All within-shore links keep their normalized original Bell vectors, including the boundary coefficient W/√N. For each of the N^e crossing assignments the two resulting shore vectors are unit and form orthonormal families on both shores (differing assignments differ in at least one local endpoint on each). Multiplication contracts every interior within-shore link, producing √N per such link, and every fixed interior crossing label produces 1. There are K−1−e within-shore interior links. The boundary contributes W/√N without summation. Thus each product of the two shore vectors has the asserted output N^{(K-e-2)/2}W. This includes e=0 with unique pair and one shore possibly empty.

**Boundary link crosses.** Label shores so the first input lies on L and the last output on R. There is an interior crossing link with earlier block on L and later block on R, since the finite sequence starts on L and ends on R. Pair this one link with the boundary. Choose an orthogonal unitary error basis W_t, t=1,…,N², satisfying Tr(W_t*W_s)=N δ_{ts}. On the L endpoints (the first input and the selected interior output) place the unit vector with coefficients (W_t)_{u i_0}/√N. On the R endpoints (the selected interior input and the last output) place the unit vector with coefficients (W W_t*)_{i_K v}/√N. These are orthonormal families on the respective shore endpoint pairs; for the right family this follows by unitary invariance and conjugation of the trace inner product. On every other crossing link choose a shared computational index as above, and retain every within-shore link as its normalized Bell vector. This gives N²·N^{e−2}=N^e orthogonal pairs of shore vectors. In multiplication the selected interior link is contracted, giving exactly
$$
       N^{-1}\sum_u (W W_t^*)_{i_K u}(W_t)_{u i_0}=W_{i_K i_0}/N .
$$
Other fixed crossing labels contribute 1 and there are K−e remaining within-shore interior links, each contributing √N. Hence the same asserted output N^{(K-e-2)/2}W for every pair. No choice or averaging of the physical W occurred. This case is the elementary reason two-crossing-link rank cannot be tested by independent computational labels alone: one boundary pair must be combined coherently to leave a full unitary rather than a rank-one externally fixed entry.

Select any d of the N^e pairs above and let x_d be their sum (regrouped into true chronology). It has Schmidt rank d across P, norm²=d by orthogonality, and M_K x_d=d N^{(K-e-2)/2} W. Return from the operator space to the *actual* word space using the exact minimum-preimage maps F_j=V_j*J_j^{-1}; they obey V_j F_j=I and have singular values between sqrt(N/(1+η_N)) and sqrt(N/(1−η_N)). Then
$$
  c_d=(\bigotimes_j F_j)x_d,
  \quad V_r c_d=d N^{(K-e-2)/2}\mathrm{vec}W,
  \quad dN^K/(1+\eta_N)^K\le \|c_d\|^2\le dN^K/(1-\eta_N)^K .  \tag{10}
$$
Its Schmidt rank stays d because all F_j are injective local maps on the corresponding shore. Normalizing c_d yields a permissible rank-one measurement effect of Schmidt rank d with success at least (1−η_N)^K d/N^{e+2}. Combining with (8) proves the exact two-sided native law
$$
 \boxed{\quad (1-\eta_N)^K\frac{d}{N^{e+2}}
   \le p_d^{\rm opt}(W,P)\le(1+\eta_N)^K\frac{d}{N^{e+2}},
 \quad 1\le d\le N^{e}.\quad}                                  \tag{11}
$$
Uniformly over all such cuts and targets with Kη_N=o(1), this is p_d^{opt}=(1+o(1))d/N^{e+2}. The exact min-norm unrestricted single-outcome success is N^{-2}(1+O(η_N)), independently of K, by the total inverse frame. Formula (11) identifies the price of restricting its temporal Schmidt rank, not an arbitrary operationally unrelated projector. In particular one contiguous cut has e=2 and p_d^{opt}∼d/N⁴, and tensor-product coefficients across that cut achieve only N^{-4}, while full Schmidt rank N² is required at near-optimal single-outcome success. For even K and an alternating cut, e=K. At proportional Heisenberg durations, using K comparable to r/(C_A log N) long blocks and choosing K even, any admissible coefficient whose Schmidt rank is ≤N^{(1−δ)K} for a fixed 0<δ≤1 pays success at most N^{-2}exp(−cδ r) relative to fixed constants, by (11). The same statement with a factor f^{-1} holds for any constant conditional process fidelity f by (9). Thus even retaining arbitrary coherence inside each alternating shore cannot replace genuinely extensive cross-shore coherence. This is compatible with the near-deterministic collective coherent feedback result using an unrestricted record measurement, and stronger than an abstract measured-gap obstruction.

## 5. Direct coherent pair-selector consequence: optimal signed coefficient cost and a finite-automaton obstruction

The same cut law gives a sharp result directly for the doubled history coefficient matrix, not only for a postselected single operator. Put J=J_r, V=V_r. For any prescribed unitary W, the **full unmarked doubled physical block** W⊗overline W reshuffles to the rank-one operator K_W=|vec W><vec W| on E. A coherent pair selector C on the complete record spaces realizes this block exactly when V C V*=K_W (ordinary Choi reshuffling of its paired word sum). This is an equality of operators, not a restriction to nonnegative or diagonal word relations. Let D≥1 be a bound on the operator Schmidt rank of C across the same chosen bipartition P of chronological block vertices, grouping the row and conjugate-column word indices belonging to each vertex, as appropriate for pair-record tensors. Assume D≤N^{2e}, with e=e(P). The exact two-sided optimal **HS** coefficient cost is, uniformly with (K+sqrt N)η_N=o(1),
$$
 \boxed{\quad \inf_{C:VCV^*=K_W,\; \operatorname{rank}_{P}^{\rm op}C\le D}\|C\|_{\rm HS}
             =(1+O((K+\sqrt N)\eta_N))\frac{N^{e+2}}{\sqrt D}.\quad}       \tag{12}
$$
The operator Schmidt rank here is the ordinary Schmidt rank after regarding matrices as Hilbert–Schmidt vectors, not their ordinary matrix rank. A selector can contain arbitrary signed or complex values and arbitrary nonlocal correlations within each shore.

For the lower bound recall the exact minimal preimage f_W and put H_W=f_W f_W*. The pure normalized dyad H_W/||H_W||_HS has operator Schmidt coefficients equal to all pairwise products of the normalized ordinary Schmidt coefficients of f_W; this follows by tensoring its Schmidt decomposition with its conjugate and regrouping row/column coordinates at the same vertices. Thus it has exactly N^{2e} such coefficients, each N^{-e}[1+O((K+sqrt N)η_N)] by (7). Moreover every realizing C satisfies the exact identity
$$
 \langle H_W,C\rangle_{\rm HS}=f_W^* C f_W
    =\langle \mathrm{vec}W,J^{-1}K_WJ^{-1}\mathrm{vec}W\rangle
    =\|f_W\|^4 .                                                \tag{13}
$$
In particular one cannot evade the rank obstruction by adding an arbitrarily entangled kernel component to the minimum-norm preimage: even a nonminimal realization has the fixed overlap (13). A rank-D coefficient matrix has overlap with normalized H_W at most its HS norm times sqrt(D) N^{-e}[1+O((K+sqrt N)η_N)], by the singular-value pairing inequality. Since ||H_W||_HS=||f_W||²=N²(1+O(η_N)), this proves the lower side of (12). The argument persists for approximation with ||VCV*−K_W||op≤εN, i.e. relative ε in the reshuffled operator norm: the right side of (13) changes in absolute value by at most εN||J^{-1}vec W||²≤εN⁴/(1−η_N)². Thus the same lower cost holds up to the factor 1−ε[(1+η_N)/(1−η_N)]², positive for example at fixed ε<1/2 and large N.

For the upper side take the orthonormal family of N^e product shore vectors x_a of Section 4, as vectors in E^⊗K, each having multiplication output tW where t=N^{(K-e-2)/2}. Apply the exact local inverse maps F=⊗ F_j to them, so V F x_a=t vec W. Every |x_a><x_b| is a tensor product across the operator cut P, and all N^{2e} such pairs are HS orthonormal. Choose any D different pairs and form their sum T_D; it has operator Schmidt rank at most D and HS norm sqrt(D). Define C=(D t²)^{-1} F T_D F*. Then VCV*=K_W exactly, its operator Schmidt rank is still at most D (F acts locally across P), and ||C||_HS≤N^K(1−η_N)^{-K} sqrt(D)/(D t²)=(1−η_N)^{-K}N^{e+2}/sqrt(D). This proves the matching upper side for every integer D, not just squares. The upper construction permits complex signed selectors; no claim that an interpolating optimal selector is positive or has a specified classical language is needed.

A precise consequence concerns finite-state closed-calendar selectors. Suppose in the original history labels of each block a complex selector is represented by a cyclic trace of S×S state matrices A_j(w_j,w'_j), i.e. its entry is tr(A_K…A_1). The A_j may be arbitrary functions of all forward/conjugated history labels within their own block, without positivity or bounded entries. As a pair-record tensor it has operator Schmidt rank at most S^{e(P)} across P: expand the cyclic trace over state labels on all block interfaces, fix only labels on the e crossing interfaces, and sum internal labels separately on each side. Each crossing assignment gives a product of one function on each shore, and there are at most S^e such assignments. This is purely finite tensor factorization and retains every overlapping calendar if its chosen automaton has this realization. For open-ended automata with fixed boundary vectors the same proof uses only interior crossing interfaces, no more than e. Applying (12)–(13) yields the necessary cost for any such cyclic automaton realizing the full unmarked pair block (also at fixed small reshuffled relative error):
$$
      \|C\|_{\rm HS}\ge (1-o(1))N^2\Big(\frac{N}{\sqrt S}\Big)^{e(P)},       \tag{14}
$$
whenever S≤N². Consequently a norm-efficient operator reconstruction at HS cost O(N²) from finite-state pair calendars cannot use S=o(N²) even on a single contiguous temporal cut (e=2). At proportional Heisenberg time the alternating partition has e comparable to N/log N; any S≤N^{2−δ} forces exponentially greater HS cost than the unrestricted N², for fixed δ>0. This gives a concrete algebraic limitation of finite-state or low-rank chronological selector methods for the hidden unmarked operator. It applies to the actual paired physical history representation only, and not automatically to a graded orbit Fredholm determinant of a different realization. In particular recovering one scalar trace after a prescribed return is weaker than reconstructing K_W: no conclusion from this operator-level obstruction alone evaluates the original signed scalar J₂, and a scalar-specific method could bypass it.

## 6. Relation to the mathematical BGS target and credit scope

The Bell-cycle multiplication tensor is finite matrix-unit algebra (3), with its usual elementary pure-state Schmidt interpretation; the proof uses neither a conjectural tensor network theory nor novel symmetric-group identities. The rank-constrained exact lower construction, native inverse-frame realization, and uniform all-cut probability and entropy laws are quantitative consequences for the actual fixed map's complete lossless physical instrument. Classical environment-assisted correction and the general coherent selective CP order theorem are familiar finite-dimensional facts (see the preceding packet and Gregoratti–Werner references therein). The present proof provides its own finite algebra and does not import any unknown property of the native eigenphase law.

These laws exhibit exactly the temporal complexity of recovering the truly unmarked power U_N^r as a coherent operator from its own full measured words. They are simultaneous for every unitary target, even those with highly non-CUE spectra. Consequently the scalar measured contraction and near-isotropic frame data alone cannot evaluate the designated signed unmeasured complement: an actual phase-dependent estimate is still necessary. No new stochastic origin, no altered physical U_N, no claim of decoding an unknown orbit by reading its classical records, and no implication for a fixed-label signed orbit union are introduced. BGS-TRACE-005/BGS-BGS-001 and the J₂→−4/3 evaluation remain open.
