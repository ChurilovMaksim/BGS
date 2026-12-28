# Actual chronological transpose folds with free seams: unique antipodal survivor and long-run union

**Registry:** BGS-TRACE-1930. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Native one-copy complement to the protected Wick/Poisson sector.** The previous transpose matching was evaluated for simultaneous closed static replicas. We now compute the actual selected signed subtotal of a SINGLE chronological static trace with arbitrarily interlaced complete-transpose matching of equal-length marked blocks and arbitrary free seams. The endpoint permutation is indispensable: it selects a unique antipodal matching rather than the replica Wick multiplicity. For that matching the leading value is an exact product of normalized seam-difference traces. Equal paired seams yield one and a full Poisson law for the marked collision calendars. Unequal seam factors are retained as complex, never assumed positive. Moreover an overlapping union of all macroscopic half-turn transpose runs in one chronological word can be counted once with leading value one, not a length multiplicity. These are genuine marked contributions to the unweighted native static trace before canonical normalization, not an evaluation of its unrestricted singleton-rich remainder.

## 1. Exact chronological folding and the boundary graph

Keep the literal static exterior \(S=S_0\) of TRACE1450/1452 on \(\mathcal R_N=\{(i,j):i\ne j\}\), \(L=N(N-1)\). Let \(\iota(i,j)=(j,i)\) and denote by \(\mathcal J\) its coordinate permutation. In every positive integer power the exact adjoint symmetry is
\[
        (S^h)_{\iota(p),\iota(q)}=\overline{(S^h)_{p,q}}.      \tag{1}
\]
Indeed the antilinear adjoint involution commutes with the full adjoint and preserves both the removed centered diagonal and exterior spaces, hence their static Schur formula and every power. Put \(P=|S|^{\circ2}\), the actual positive doubly stochastic transition, with columns input and rows output. TRACE1452 gives the uniform centered singular gap \(\rho<1\) and actual row/column absolute comparison used in the transpose Wick/Poisson companion. In particular \(P^t=P_{\rm const}+O_{\rm op}(\rho^t)\) and every \(|S^g|^{\circ2}\) for integer g>=1 is doubly stochastic (a different matrix than P^g in general), preserves the scalar line and contracts its centered space by at most one. TRACE1923 §6 supplies the general one-copy chronological calendar identity; here we explicitly write its boundary entries in the case of transposition pairing.

Fix r=2q>=2, q fixed. Choose r chronological blocks of d consecutive static steps in the single trace of \(S^m\), with deterministic free seams of lengths b_a>=0 immediately after block a, a=1,...,r, cyclic indices. Assume d in a fixed positive band \(a_0N\le d\le b_0N\), and total clock \(m=rd+\sum_a b_a\) in any fixed positive macroscopic band. Put \(\ell_a=b_a+1\). Choose a perfect matching π of the r chronological block indices. Impose that all d marked output labels of each matched block are transposes of those in its partner at their corresponding chronological columns h=0,...,d−1. Use the smaller numbered member of each pair as representative. At a given column a representative is a point in \(\Omega=\mathcal R_N^q\), and the original r block labels are related to the q components by either identity or iota. Let x,y∈Omega be the representatives at the first and last marked columns of all the blocks respectively. With \(Q=P^{\otimes q}\), the internal d−1 transitions are exactly Q, since each corresponding pair of steps multiplies two conjugate amplitudes by (1). The seam from last output of block a to first output of block a+1 has **b_a free applications plus the first marked step** of the next block and hence matrix element \((S^{\ell_a})_{p_{a+1,0}(x),p_{a,d-1}(y)}\). Therefore the exact selected one-copy subtotal is
\[
  Z_{\pi}=\sum_{x,y\in\Omega}(Q^{d-1})_{y,x} K_\pi(x,y),\qquad
  K_\pi(x,y)=\prod_{a=1}^{r}(S^{\ell_a})_{p_{a+1,0}(x),p_{a,d-1}(y)} . \tag{2}
\]
Derive this directly by summing the actual unmarked seam labels to matrix powers, then pairing d−1 internal transitions; alternatively expand the rank-one coordinate instrument for each block and use the exact tensor cyclic permutation identity of TRACE1911/1923. There is no arbitrary complex conjugation of one block's path and no substitution of generator-leg permutations for chronological labels. The seam factors in (2) may be complex; positivity is not assumed. If b_a>0, the seam labels were summed *coherently* before forming K, so any subsequent absolute estimates on K are not absolute estimates over individual free seam paths.

**Boundary contraction.** Write K with row index x (the first-column q representative pairs), column index y (the last-column q representatives), as in (2). For each x_j, the two matched starting blocks receive exactly two seam factors; for each y_k, the two matched ending blocks supply exactly two. Each one-factor matrix is a version of S^{ell_a} with optional row/column permutation iota, hence unitary. If y fixed, the absolute sum over all x factors as q sums of products of two unit-norm columns (possibly from different such matrices), each <=1 by Cauchy. Similarly fixing x and summing y uses two unit-norm rows. Thus
\[
          \max_y\sum_x |K_\pi(x,y)|\le1,\qquad
          \max_x\sum_y |K_\pi(x,y)|\le1.                       \tag{3}
\]
Both K and its entrywise absolute matrix |K| are contractions by Schur. No dimension cost from a potentially long or unequal seam. Let D=L^q and e be the uniform unit vector in Omega. Tensor stochastic mixing gives \(\|Q^{d-1}-ee^*\|\le\rho^{d-1}\). Consequently ordinary trace bound in (2) yields
\[
 Z_\pi=\beta_\pi+O(D\rho^{d-1}),\qquad
 \beta_\pi=\langle e,K_\pi e\rangle=D^{-1}\sum_{x,y}K_\pi(x,y), \quad |\beta_\pi|\le1. \tag{4}
\]
This is exponentially precise at d~N for fixed q and arbitrary seam lengths.

The representative boundary graph is bipartite between q ending variables y and q starting variables x. Each chronological seam a→a+1 gives one edge, so every node has degree two. Thus it is a disjoint union of even cycles (allow two parallel edges between one x and one y). For each edge its coefficient matrix, oriented x-row y-column, is a row/column permutation of a unitary power S^{ell_a}. Summing all variables on a connected cycle gives the trace of the product of those matrices, transposing alternating ones as needed when traversing the cycle. A transpose of a unitary is unitary; hence its absolute trace is at most L. Different components have disjoint variables and sums factor exactly. If c is number of cycles,
\[
                    |\beta_\pi|\le L^{c-q}.                    \tag{5}
\]
If c=q every component has exactly two parallel edges. Equivalently chronological successor a↦a+1 carries matched ending blocks to matched starting blocks, i.e. π, viewed as its fixed-point-free involution, commutes with the r-cycle. A permutation commuting with the r-cycle is a rotation (its value at any one index determines all by covariance), and the only fixed-point-free involutive rotation is a↦a+q mod r. Thus
\[
  \pi_{\mathrm{anti}}(a)=a+q\pmod {2q}\quad
  \text{is the unique complete-transpose matching with }c=q.  \tag{6}
\]
All other matchings have c<=q−1, hence |Z_pi|<=L^-1+O(D rho^{d-1})=O(N^-2), uniformly seam lengths. The replica Wick count (2q−1)!! is **not** the one-copy chronological boundary count. Crossing or nonlocal block matchings are handled by this exact seam graph; no random seam assumption is needed.

For the antipodal case take representatives a=1,...,q. The seam a+q→a+q+1 has both endpoints transposed relative to seam a→a+1. By (1), the product of the two seam factors is
\((S^{\ell_a})_{u,v}\overline{(S^{\ell_{a+q}})_{u,v}}\), where u is the corresponding first-column representative, or its transpose at the wrap a=q (a bijective coordinate change). Summing u,v gives the Hilbert--Schmidt inner product of the two unitary powers, exactly \(\operatorname{Tr}S^{\ell_a-\ell_{a+q}}\). Different seam-pair components have distinct x and y variables. Thus
\[
 \boxed{\quad Z_{\pi_{\rm anti}}=
      \prod_{a=1}^q \frac{\operatorname{Tr}S^{b_a-b_{a+q}}}{L}
                   +O(D\rho^{d-1}).\quad}                      \tag{7}
\]
Negative powers mean actual unitary inverses. This proves an original one-copy formula with arbitrary free seam lengths. If all paired seams have equal length the leading value is exactly 1; in that case each paired seam product *after seam summation* is squared modulus, K is a nonnegative doubly stochastic product transfer with a possible permutation of representative variables, and its coefficient sum under Q is positive. If lengths differ the product in (7) retains the actual complex signed short or long seam-difference traces; no positivity is inferred even if the two lengths are close.

A useful native special case: for nonzero |h|<=c_0 log(2N), with sufficiently small fixed c_0, \(L^{-1}\operatorname{Tr}S^h=o(1)\) uniformly. To see it for positive h, in the centered full adjoint space write \(Q_{\rm cent}=\left(\begin{smallmatrix} A&B\\ C&D_0\end{smallmatrix}\right)\) for the removed centered kick-diagonal space of dimension N−1 and the exterior. Compare with contraction \(Q'=0\oplus S\). The upper row block difference has rank<=N−1; the lower row blocks have combined rank at most 2(N−1), since C has that column dimension and D_0−S=−C(I−A)^{-1}B factors through the diagonal. Thus ||Q_cent−Q'||_1<=6(N−1) (rank times op bound <=2), and telescoping h contraction powers gives \(|\operatorname{Tr}S^h-(|\operatorname{Tr}U^h|^2-1)|\le 6h(N-1)\). The actual all-positive-period W6 formula TRACE625 (W4),(W6) directly gives each rooted amplitude <=C lambda^{-h/2}(1+.0002)^h (the full transverse remainder bounded by .22^h), for all positive h and large odd N. There are D_h<=lambda^h roots, so \(|\operatorname{Tr}U^h|^2\le C e^{(H+.001)h}\). Divide by L~N² and choose c_0(H+.001)<2. Negative h follows by conjugation. Hence one unequal paired seam difference in this nonzero logarithmic corridor gives o(1) in (7), regardless of other seams. For long seam differences their normalized actual trace is not evaluated here. In particular for the simple two-block half-turn at even m with no seams the score is 1+o(1); at odd m a one-step free remainder in just one seam gives o(1), not one. We do not apply the even matching formula to nonintegral half length.

## 2. Open chronological collision calendars: signed count law

Use the same cross-pair collision types E_e of the q representative copies of Omega as in the actual static Wick/Poisson companion (fixed q), with C their union and J_q=2q(q−1) types. The stationary mass pi(C)=J_q/N+O(N^-2), pi(E_e)=1/N, joint distinct types O(N^-2), and actual conditional incoming/outgoing collision probabilities for Q bounded by delta_N=O_q(sqrt(p_N)) were proved there from TRACE1452 row/column comparison. Define marks |z_e|<=1, F_z diag prod_e z_e^{1_Ee}, T_z=F_z Q. The previous Schur eigenvalue result is uniform over this closed polydisc:
\[
 \lambda_z=1+N^{-1}\sum_e(z_e-1)+O_q(N^{-2}+N^{-1}\sqrt{\delta_N}),
\]
uniquely outside a fixed rho'>rho, simple. For this open word we also need the uniform operator power decomposition, not just trace. Nonnegativity of Q, (6) of the Wick/Poisson proof and row/column Schur give \(\|1_CQ\|\le\sqrt{\delta_N}\) (row sums <=1, column sums into C <=delta_N), so \(\|T_z-Q\|\le2\sqrt{\delta_N}\). On the circle |w|=rho' with rho'<1, the unperturbed resolvent of Q=J_0+(Q−J_0), J_0=ee^*, has norm <=max((1−rho')^-1,(rho'−rho)^-1), by its reducing scalar/centered split and centered contraction. For sufficiently large N the Neumann/resolvent identity gives uniform resolvent bound there for T_z and difference O(sqrt(delta_N)). Finite matrix contour integration on that circle consequently gives
\[
       T_z^t=\lambda_z^t \Pi_z+O_{{\rm op}}((\rho')^t),\qquad
       \|\Pi_z-J_0\|=O(\sqrt{\delta_N}),                     \tag{8}
\]
uniformly t>=0 and all marks. Here Π_z is the rank-one spectral projection of the simple outer eigenvalue. The identity follows by integrating w^t(wI−T_z)^-1 for the inside spectrum and subtracting the outer one; ordinary Jordan expansion of the finite resolvent verifies this formula even in defective cases. The contour constant is fixed, no hidden eigenvector condition number. The difference of projections has rank at most two, so its nuclear norm is at most twice its operator norm. We use this rank fact rather than a dimension factor on the leading-projector error.

Count each collision type at every one of the d marked columns, including the first and last, and weight the actual folded signed words by their joint mark monomial. The exact generating function is
\[
               Z_{\pi,z}=\operatorname{Tr}[K_\pi T_z^{d-1}F_z] . \tag{9}
\]
Indeed internal transitions in Q acquire a destination mark each, and F_z on the input side marks the initial column. From (3), F_z contraction, (8) and rank-two difference, \(\operatorname{Tr}(K_\pi\Pi_z F_z)=\operatorname{Tr}(K_\pi J_0F_z)+O(\sqrt{\delta_N})\). This leading rank-one trace is \(\langle e,F_z K_\pi e\rangle=\beta_\pi+O(\sqrt{\pi(C)})\) by |f_z−1|<=2 supported on C and K contraction. The far part contributes at most C D (rho')^{d-1}, exponentially small. Therefore uniformly on the full marked polydisc,
\[
    \boxed{\quad Z_{\pi,z}=\beta_\pi
                   \exp\left(\frac dN\sum_e(z_e-1)\right)+o(1).\quad} \tag{10}
\]
All constants independent of actual free seam lengths and orientations for fixed q, and uniform d in the fixed positive band. This gives the complex generating function with correct chronological boundary factor, even if seam products are signed. At z=0 it gives by direct coefficient extraction the exact-distinct constant marked column calendar score \(\beta_\pi e^{-J_q d/N}+o(1)\), where \(J_q=2q(q-1)\). For nonantipodal π, even this marked score tends to zero; for antipodal equal-paired seams, β=1.

We can strengthen uniform fixed count coefficient convergence to total variation of the finite **signed/complex count measure** on the nonnegative integer count vectors, without using positivity of K. After summing all free seams, its absolute measure is dominated by the nonnegative marked-column law with boundary |K_π| and internal Q transitions. Its total mass is at most \(\langle e,|K_\pi| e\rangle+O(D\rho^{d-1})\le1+o(1)\), by (3). For any fixed column h between 0 and d−1 the upper absolute weight of a collision there is
\[
  \operatorname{Tr}\bigl[|K_\pi| Q^{d-1-h} 1_C Q^h\bigr]
                    \le\pi(C)+O(D\rho^{(d-1)/2}).             \tag{11}
\]
At least one exponent h, d−1−h is >=(d−1)/2, so replace that power by J_0 using stochastic mixing. The rank-one main term is bounded by pi(C): |K| and its adjoint send e coordinatewise to <=e by absolute row/column sums, Q and Q^* fix e, and all operators in this comparison are nonnegative. This proves (11), including the cases h=0,d−1. Each type count is at most the union collision count, times fixed number J_q, so total expected type count for the upper absolute measure is O(d pi(C))+o(1)=O(1). Markov gives uniform tight tails on count vectors in total absolute mass. Uniform (10) on the unit polytorus yields every fixed coefficient's convergence by Fourier extraction. On a fixed finite set of vectors sum the errors; outside the set the absolute tail is small by the just proved bound, and the target complex measure β times independent Poissons has tight tail since |β|<=1 and d/N bounded. This proves total variation convergence to
\[
                 \beta_\pi\bigotimes_{e=1}^{J_q}\mathrm{Pois}(d/N).       \tag{12}
\]
For antipodal equal paired seams the original subtotal after free-seam summation is positive and normalized count probabilities obey (12) with β=1 and Z_π→1. For unequal seams (12) is a complex measure statement, not a probability claim. In particular every bounded function of these collision counts has o(1) contribution for nonantipodal matchings, because then β=O(1/L) and the uniform TV error remains o(1). This is stronger than cancellation only after summing counts. It does not cover masks depending on individual free-seam paths or extra label-dependent phases.

The relative frequency of isolated single collisions in the marked columns is also controlled in the same upper absolute measure. Replace 1_C in (11) by 1_{C_{>=2}} (stationary mass O_q(N^-2)) and union over d columns. For adjacent columns h,h+1, upper weight
\[
 \operatorname{Tr}[|K|Q^{d-2-h}1_C Q1_C Q^h]
              \le\pi(C)\delta_N+O(D\rho^{(d-2)/2})             \tag{13}
\]
by replacing a long power by J_0 and using actual conditional collision (6) of the previous proof. A union over d−1 internal neighboring pairs is o(1); collisions at first or last column have weight O(1/N)+o(1) by (11). Thus except in absolute mass o(1), each marked collision is a single isolated cross-pair equality at an interior column. As in the cyclic replica case, it produces exactly one nonbalanced column (a size-four class) and exactly two **internal** partition switches. The one-copy calendar is open; no cyclic column switch through the free seams is needed or counted. For each fixed j>=0, the union of the exact open equality calendars inside this particular weak chronological matching with j nonbalanced columns and 2j internal switches consequently has signed subtotal
\[
                 \beta_\pi e^{-J_q d/N}(J_q d/N)^j/j!+o(1).     \tag{14}
\]
For antipodal equal paired seams this is a genuine positive leading family of original one-copy marked signed histories (after coherently summing the prescribed free seams), not merely simultaneous replicas. All estimates retain arbitrary seam lengths through the actual boundary factor β; no result for arbitrary phase masks in the free seams. Formula (14) is an evaluation within ONE preselected weak pairing, not a sum over arbitrary overlapping different block families.

## 3. Counting the union of all long half-turn transpose runs in one static word

For an even full clock m=2h with h in a fixed positive macroscopic band, let p_t (t mod 2h) be the original static word labels, and define the binary indicator on the half-period circle
\[
                  I_t=1_{\{p_{t+h}=\iota(p_t)\}},\qquad t\pmod h.
\]
This is well-defined modulo h since iota²=I. For any nonempty subset B of the h positions, let Z(B) be the exact signed subtotal imposing I_t=1 for every t∈B, with *no restriction* on the other positions, including unmarked free seams on both halves. Choose the cyclic start at a member of B. List cyclic gaps g_1,...,g_k>=1 between successive marked positions, sum g_j=h. Summing every unmarked label gives matched powers S^{g_j} in first and second half. Each internal paired gap contributes exactly \(P_{g_j}=|S^{g_j}|^{\circ2}\); the one gap crossing between halves has paired transpose endpoint reversal, giving the coordinate permutation \(\mathcal J\) on its boundary. Hence the exact formula is, in chronological order,
\[
                 Z(B)=\operatorname{Tr}[\mathcal J P_{g_k}\cdots P_{g_1}]. \tag{15}
\]
Indeed at wrap, the destination in the next half is the transpose of the first representative, so the two seam factors are conjugate by (1), with destination permuted by iota. If B has a single mark the same formula uses P_h; if B is the full half circle, Z(B)=Tr(Jcal P^h). In all cases this selected signed sum is positive (trace of a nonnegative product); this is only after the actual paired unmarked segments have been summed. No assumption that arbitrary omitted single-half seams have positive microscopic terms is needed. The unmarked B=empty score is not included in (15).

Every P_g is doubly stochastic (S^g unitary), with singular norm <=1 on the constant complement, and P_1=P has its actual strict uniform gap rho. Jcal fixes the constant and preserves its orthogonal complement. If B contains a cyclic run of at least \(\ell\ge2\) consecutive marked positions in the half circle, then among its gaps at least ell−1 are unit gaps, so on the centered space the product in (15) has norm <=rho^{ell−1}. Hence
\[
                 Z(B)=1+O(L\rho^{\ell-1})                     \tag{16}
\]
uniformly over EVERY such marked subset, even if it has many other arbitrarily arranged imposed matches. This is stronger than evaluation of one contiguous two-block fold, and uses no extra Markov-gap claim for the long powers P_g.

Fix a positive fraction eta∈(0,1] and integer ell>=eta h, ell<=h. Consider the once-counted family of original static paths for which the binary half-period word has **some cyclic run of at least ell consecutive ones**, starting at any position and allowing arbitrary additional transposition matches. These families of starts overlap extensively, so a naive multiplication by h is invalid. The following finite run-start identity gives a polynomial union bound while respecting the signed path score. Define the qualifying-start indicators
\[
            A_t=(1-I_{t-1})\prod_{j=0}^{\ell-1} I_{t+j},\qquad
            K=\sum_{t\pmod h} A_t .                           \tag{17}
\]
On an all-ones word K=0. On any other binary cyclic word K counts its distinct maximal one-runs of length at least ell (one qualifying start for each), so K<=k_max=floor(h/(ell+1))<=1/eta. The event indicator for at least one run including all-ones is EXACTLY
\[
           \prod_{t\pmod h} I_t + \sum_{k=1}^{k_{\max}}
                                 (-1)^{k+1}\binom Kk .         \tag{18}
\]
For any fixed nonempty set of k distinct starts, expand the product of its A_t as a signed sum of at most 2^k imposed-position products by expanding (1−I_pre) factors. Every such imposed subset contains at least one run of ell positions, and its score is 1+O(L rho^{ell−1}) by (16). The signed coefficient sum of that expansion is (1−1)^k=0, even if some marked subsets coincide. Thus the raw signed subtotal with these qualifying starts is O(2^k L rho^{ell−1}), and summing over at most binom(h,k) choices of the starts gives O_eta(h^{k_max} L rho^{ell−1}). Since k_max fixed and ell>=eta h~N, this is exponentially small. Equation (18) therefore proves
\[
 \boxed{\quad Z(\text{some half-turn run }\ge\ell)
        =\operatorname{Tr}(\mathcal J P^h)+O(e^{-c_\eta N})
        =1+O(e^{-c'_\eta N}).\quad}                            \tag{19}
\]
The second error absorbs L rho^h. In particular all such words NOT having the transposition relation everywhere have exponentially small total signed score (this is an exact signed cancellation of the once-counted union, not the sum of absolute individual path amplitudes). The same finite binomial inversion can recover any fixed nonzero count K of qualifying maximal runs with exponential signed score, since all nonzero binomial count scores are exponentially small. The all-ones word is excluded from such K≥1 as specified.

This controls overlapping starts and lengths ≥ell without naive union multiplicity; a longer qualifying run automatically contains an ell-run. It is an actual one-copy static marked result for every even macroscopic clock. It does not assert analogous union evaluation for arbitrary lags other than h=m/2, odd full clocks, or arbitrary label masks. In particular at odd m there is no exact half-period opposite rotation; (7) treats deterministic unequal seams instead. There is no assumption of positivity of the original path products for the signed inclusion-exclusion terms. Each imposed relation's summed score was exactly (15), and the cancellations in (18) work algebraically for those exact signed scores.

## Scope and consequence for the pin

For any fixed block/seam specification and weak complete-transpose matching, the signed one-copy subtotal is O(1) at macroscopic d, and only the antipodal matching can survive with order-one single-pattern contribution. Equation (7) describes its exact leading seam factor; equal paired seams give 1 and (10)–(14) give its actual low-switch/exact-distinct marked refinements. Equation (19) shows that the overlapping union of all macroscopic half-turn transposition run starts still contributes only 1, not a time multiplicity. Thus this particular original static sector, even with its protected low-switch contributions, cannot by itself create a macroscopic canonical plateau: summing O(N) even macroscopic clocks with bounded weights and normalization N^-2 makes it O(1/N). This statement is about that specified static selected family, not the entire signed/nonstationary trace; arbitrary polynomially many other overlapping selectors cannot be added without separate union control. Nontranspose longer balanced cycles, singleton-rich histories, residual near-peripheral spectrum and all other native raw phases remain uncontrolled. Full static canonical equivalence TRACE1450/1451 is not a term-by-term identification of these selected paths with any physical orbit selector. We do not infer evaluation of V_N or the full BGS result.

Dependencies: exact same native static S, TRACE1450/1452 actual adjoint symmetry and transition estimates, TRACE1911/1923 chronological identity, previous actual protected transpose Poisson theorem for its marked eigenvalue/conditional collision bounds, and elementary finite tensor, Schur, cyclic run counting and matrix power algebra. No new external mathematical prerequisite or altered physical model.
