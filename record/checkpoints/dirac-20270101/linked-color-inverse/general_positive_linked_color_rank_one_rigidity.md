# Inverse endpoint theorem: four and six genuinely linked flights force the common rank-one color product

**Scope.** A positive finite scalar inter-chart transfer matrix, with unrestricted upper permutation and a fixed deranged relative permutation, as in the actual open-flight transform (reserved TRACE2735, source 1403c484). This gives an *inverse algebraic test* for its endpoint-product premise, not a proof of the global native signed cancellation, a theorem about arbitrary primitive pairs, or permission to replace a generic signed transfer by positive independent phases. The input positivity is indispensable. The transfer may have arbitrary finite number of colors. All constants below are independent of that number.

## 1. Normalized actual class multiplier

Let I be a nonempty finite color set, A=(A_{ij})_{i,j∈I} strictly positive and W_{ij}=A_{ij}/A_{jj}; thus W_{ii}=1. (Row normalization instead gives the identical homogeneous principal permanent, but the column convention is needed for variable durations in §3.) For a color list c=(c_1,...,c_k), define

    P_A(c)=(1/k!) Σ_{σ∈S_k} Π_{a=1}^k W_{c_(σ^-1(a)), c_a}.       (1)

This is the principal permanent average on the list, retaining repetitions, normalized by the product Π_a A_{c_a,c_a}. In the linked-flight construction, c is constant on cycles of the relative permutation π, so (1) is exactly the additional color-transition multiplier *if* product scalar A_{start,end} is the transfer before summing the unrestricted upper permutations, and the proper connector integration factors by relative cycles. Every test used below is allowed by a union of disjoint relative two-cycles, so none requires a forbidden fixed-point relative leg.

**Theorem.** A has rank one if and only if

    P_A(i,i,j,j)=1  for every pair i≠j,
    P_A(i,i,j,j,l,l)=1  for every distinct triple i,j,l.             (2)

Equivalent to all (1) being 1, but only four and six labels are required. Quantitatively, suppose the absolute discrepancies in (2) are at most ε≤1/100. There exist positive a_i,b_j such that

    |log(A_ij/(a_i b_j))| ≤ 28√ε   for every i,j,                  (3)

and a_i b_i=A_ii exactly. The exponent 1/2 cannot be improved uniformly.

## 2. Proof and adversarial boundary

If A=a bᵀ then W_{ij}=a_i/a_j, and the product in each term of (1) telescopes to 1 without summing; the converse is nontrivial precisely because the scalar transfer could depend jointly on both colors.

Fix i≠j. A uniformly chosen permutation of the four distinguished labels has h=0,1,2 cross transitions each way, with probabilities binom(2,h)^2/binom(4,2) (choose which two labels are routed to one target color). Its weight is R^h, R=W_ij W_ji. Therefore

    P_A(i,i,j,j)=(1+4R+R²)/6,
    P_A(i,i,j,j)−1=(R−1)(R+5)/6.                                 (4)

Positivity forces R=1 if the pair test is exact. Under ε tolerance, |R−1|≤6ε/5 and |log R|≤2ε. Define reciprocal normalization U_ii=1, U_ij=W_ij / √(W_ij W_ji) for i≠j. Then U_ij U_ji=1 and |log(W_ij/U_ij)|≤ε. On every six-label list, each product differs from the U-product by a multiplicative factor e^{±6ε}. In particular its normalized U-permanent average differs from one above by at most e^{6ε}(1+ε)−1≤8ε (0≤ε≤.01).

Now fix three distinct colors. For the reciprocal U, the products of σ and σ^-1 are positive reciprocals. Hence each inverse pair contributes at least its count, and every self-inverse permutation has weight 1. Among the 6! permutations choose one of the two labels of each color and cycle those three, fixing all other labels. There are exactly eight such choices and two orientations per choice, with products Q and Q^-1 where Q=U_ij U_jl U_li. They give a definite nonnegative sub-excess even if other permutations also wind around the same triangle:

    P_U(i,i,j,j,l,l)−1 ≥ (Q+Q^-1−2)/90
                     ≥ (log Q)^2/90.                              (5)

The last inequality follows from 2cosh t−2≥t². Thus |log Q|≤√(720ε). If the tests are exact, Q=1.

Fix any base color o and define g_i=U_{i o} (with g_o=1). For i,j distinct and not base color, U_ij/(g_i/g_j)=U_ij U_jo U_oi is exactly an oriented triangle product; with a base endpoint or i=j the ratio is one. This remains true for one or two colors without a triple test. Applying (5) and the ε pair correction gives |log(W_ij/(g_i/g_j))|≤ε+√(720ε)≤28√ε. Take a_i=g_i and b_j=A_jj/g_j. This proves (3) and the exact theorem at ε=0.

For sharpness take three colors, A_ii=1, A_ij=e^t on one cyclic orientation of the off-diagonal triangle, A_ji=e^−t. The pair tests are exact. Every weight in a triple average is e^{m t}, |m|≤6, and the inverse permutation pairs e^{m t} and e^−{m t}. Therefore its excess is O(t²). But log(A_12 A_23 A_31/(A_11 A_22 A_33))=3t, whereas this log equals zero for every positive rank-one matrix. Any uniform logarithmic rank-one approximation has six errors summing to 3t, so its error is at least |t|/2. No o(√ε) worst-case bound is possible. Pair tests alone do not control this reciprocal triangle holonomy. If positive A is replaced by signed numbers, even (4) has an extra root R=−5: A=[[1,−5],[1,1]] passes the four-label test but is not rank one. No signed or complex extension of the positivity argument is inferred.

## 3. Length-dependent transfers: one reference length and four-label mixed tests fix a common endpoint gauge

Let A^(d) be an arbitrary family of positive finite matrices on the same color set, indexed by allowed flight durations d. Normalize columns separately by each diagonal. The general normalized multiplier at a fixed duration list is

    P(c,d)=(1/k!) Σσ Π_a W^(d_a)_(c_(σ^-1(a)),c_a).               (6)

Let d0 be one reference length. Assume only (2) for d0 and the following mixed tests: for each d, each ordered pair i≠j, use colors i,i,j,j with d on exactly one of the j labels, d0 on the other three. All their averages (6) must be 1. Then every W^(d)_ij equals the same g_i/g_j. In particular P(c,d)=1 for every list of durations and colors; conversely such a common gauge gives all these tests.

Indeed using the reference g from §2, replace W^(d)_ij by V^(d)_ij=W^(d)_ij g_j/g_i. This changes no product in (6). At exact reference factorization V^(d0)=1. The distinguished j label is reached from a source color i or j with probability 1/2 each; V^(d)_jj=1. Hence the mixed test is exactly (1+V^(d)_ij)/2. Equality forces V^(d)_ij=1. Notice the order of the pair matters; reverse it for the other direction.

Quantitative common gauge is also immediate. Suppose all reference and mixed discrepancies are ≤ε, and let δ=28√ε. Then the product of the three reference-length normalized factors is between e^−{3δ} and e^{3δ} pointwise. Since the fourth factor is positive and again has the two source colors with equal probabilities, the mixed average lies between e^−{3δ}(1+V^(d)_ij)/2 and e^{3δ}(1+V^(d)_ij)/2. Thus

    2(1−ε)e^−{3δ}−1 ≤ V^(d)_ij ≤ 2(1+ε)e^{3δ}−1.                (7)

For sufficiently small ε this bounds |log V^(d)_ij|=O(√ε) uniformly in all lengths and colors, with no bound needed on the raw matrix entries. Explicitly (7) itself can be used without choosing asymptotic constants.

This only identifies a common endpoint gauge after column-diagonal normalization. Diagonal weights A^(d)_jj may still depend on duration and destination. To conclude a single duration-independent endpoint product (up to a scalar depending on d), one must additionally check the normalized diagonal ratios A^(d)_jj/A^(d0)_jj are constant over j (or quantitatively close after one scalar per d). Equation (6) cannot detect that missing premise because those diagonal weights were divided out. In the actual TRACE2735 pressure-zero construction, such positive normalization is separately obtained from the common finite-cylinder endpoint law; the inverse theorem is a robust diagnostic or replacement condition, not an assumption of that law for unknown generic flight families.

**Remaining native frontier.** If the inter-chart transfer is genuinely a positive scalar kernel at the appropriate endpoint resolution, a four-/six-leg observed or proven color consistency test now detects its full gauge-product structure, without enumeration of all k charts or spurious fixed-point masks. If the true generic transfer retains entangled endpoint variables, varying signs, or unresolved duration-dependent diagonal factors, this theorem cannot close them. Nor does approximate gauge structure with ε→0 by itself justify an unrestricted expansion over a physical k=O(N^1/3): the aggregate error still requires k√ε→0 or an appropriately signed bound. The original J₂/Sine₂ target remains open.

## 4. Independently addressable endpoint variables: four-leg rectangular tests improve the rate

Let U,S be arbitrary sets (not necessarily finite), K:U×S→(0,∞). A color may now be a *pair of endpoint marks* (u,s), so inter-color scalar weight from (u,s) to (u',s') is K(u,s'). Suppose the (2,2) test (4) can be required for every pair of such colors, with the two coordinate marks arbitrary. Then all pairs (u,s),(u',s') satisfy

    |log[K(u,s')K(u',s)/(K(u,s)K(u',s'))]| ≤ 2ε.                  (8)

Indeed the positive ratio is R in (4). Fix u0,s0 and define a(u)=K(u,s0), b(s)=K(u0,s)/K(u0,s0). Equation (8) with (u',s')=(u0,s0) gives the direct pointwise bound |log (K/(a b))|≤2ε. Thus independently addressable start/end marks recover the entire positive scalar kernel at *linear* error from four labels alone; no triangle test is needed. This is stronger than chart-only tests because the row and column endpoints may be paired independently. It assumes ability to test those arbitrary marks: admissibility of repeating an exact endpoint atom in a physical proper-cell cycle is not automatic. One must justify separate admissible marks, or a continuous approximation by distinct proper cells, before applying this refinement to literal trajectory data. In particular it is not an implicit treatment of complex entangled connectors as positive scalar kernels.

## 5. Aggregate reciprocal test and a gauge in mean square

For a finite color set I with any probability μ on the colors, suppose the positive diagonal-normalized entries have already been reciprocal-normalized, U_ij U_ji=1. Define the triple excess E(i,j,l)=P_U(i,i,j,j,l,l)−1, which is nonnegative by pairing inverse permutations even if some colors coincide. For distinct triples (5) holds; for repeated colors Q=1 so its logarithm is zero. Let Ē denote the μ³-average of E. Then there exists a base o in the support of μ such that

    E_{i,j~μ} |log[U_ij/(g_i/g_j)]|² ≤ 90 Ē,   g_i=U_{i o}.      (9)

Average (5) over independent i,j,o and select o with conditional mean square at most the total. Exact mean-zero excess forces rank-one on the support. For a general positive W set U_ij=W_ij/√(W_ij W_ji). The corresponding L² logarithmic error in W is at most √(90 Ē)+(1/2)||log(W_ij W_ji)||_{L²(μ²)} by Minkowski. This aggregate statement requires an actual reciprocal correction or a symmetric-log control: a single averaged signed uncorrected permanent excess can cancel and does not imply it, nor does an L² bound on logs establish the large-k physical product bound without additional hypotheses. It is an inverse positive-transfer energy criterion, not a spectral universality theorem.

## 6. Literature boundary

The implication from consistent cycle products to diagonal similarity is classical, not a novelty claimed here. For example Gernot M. Engel and Hans Schneider, *Cyclic and Diagonal Products on a Matrix*, Linear Algebra and its Applications 7 (1973), 301–335, Theorem 5.8 and Remark 5.9, printed p.330, establish the corresponding (0,1)-matrix diagonal-similarity characterization. Author-hosted original PDF: https://people.math.wisc.edu/hans/cycdiag.pdf (35 pages, viewed January 1, 2027, SHA-256 3a7fb9bfb8e3ba9afcc456b70cf0ab3d1f32269ab26857b5257ffede97dc456a). It is not imported as a proof of the physical statement. The argument here is self-contained and supplies the restricted *permanent-average* test compatible with deranged relative flight cycles, its quantitative stability, mixed-duration detection, endpoint-mark and aggregate variants. We make no priority assertion from this limited literature check.
