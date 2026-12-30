# Actual signed deletion of every fixed critical Eulerian component by degree-one contraction and finite-rank completion polarization

**Native scope.** Keep the literal all-odd physical $U_N$ in its position basis, the eventually uniform flatness $\max |U_{ij}|\le L/\sqrt N$ of FM-021, and the actual TRACE027 unconjugated transpose-product bound $B_{ij}=U_{ij}U_{ji}$, $\|B\|_{op}=O_\tau(\sqrt{\log(2N)/N})$ (`mathematics/fixed-map/weighted_phase_coherence_covariance.md`, SHA `f416491de095ad15c8ef8918d706b81685edc967a06402b1c50f76012aeb60a0`). The complete directed edge graph fermionic determinant and compression-completed deletion theorem has source SHA `c88c21662a80dc811cb13eef25b85494f5e130b93953fae05ca8f5c8bf5132af`; the actual simple-two-cycle deletion and finite-rank completion approximation have source SHA `7ecdbb74d3a3c077b7b624c4f5083908ac695bc1329fe171b7788cf965f754b3`. We now extend the signed **whole physical ratio** deletion from simple two-cycles to every critical connected Eulerian complete graph component with a fixed number of vertices. Such components have total edge multiplicity $m_c=2k-2$ at support size $k\ge2$. The mechanism is a degree-one vertex contraction with completing principal determinants handled as bounded finite-feature kernels, without any phase average other than the genuine one common origin. No arbitrary eigenvector moment estimate or Haar Gram input is imposed. No BGS value is claimed.

Fix $b>a>0$, $A=e^{-(b+a)/N}$, $C=e^{-(b-a)/N}$, $T=C/A$, and $F_Q(z)=\det(I-CzQ)/\det(I-AzQ)$ for every compression Q (same original basis). Let $K\ge2$ be any fixed integer. Declare bad all connected Eulerian graph components with k occupied vertices, $2\le k\le K$, and exactly $2k-2$ directed edges counted with multiplicity. Self-loops, repeated edges, and directed multiple cycles are included. Let $F^{\rm crit,K}$ be the exact ratio with every such bad graph component removed coefficientwise and represented analytically by compression-completed inclusion-exclusion. Then
\[
 \boxed{\int_{|z|=1}|F_U(z)-F^{\rm crit,K}(z)|\,dz\to0.}
\tag{1}
\]
All trimmed ratios for fixed K are bounded uniformly in N,z by a K-dependent constant, so the normalized positive mean and any fixed joint product of the original translated positive ratio tests are unchanged up to o(1) by this deletion. Dense small-support exclusion of the preceding theorem may be combined with this one; it follows in particular that every complete connected component on any fixed support size k≥2 with $m_c\ge2k-2$, and every singleton, may be excluded simultaneously for $k\le K$. A sufficiently slowly diverging K_N can be chosen in the stated ordered sense below. The unremoved sparse and large-support graphs are not evaluated.

## 1. Uniform raw graph scale, exact multiplicities, and completion

For each abstract labeled support $[k]$ let $\mathcal M_k$ be the finite set of connected Eulerian nonnegative integer $k\times k$ matrices with all row sums positive and total $m_k=2k-2$. As before use $n_i=\sum_j m_{ij}=\sum_jm_{ji}$, $c(M)=\prod_i n_i!/\prod_{ij}m_{ij}!$, $P_M(i,j)=m_{ij}/n_i$. For distinct position labels $I=(i_1,\ldots,i_k)$ the actual activity of this one component is
\[
 a_{M,N}z^{m_k}\prod_{r,s=1}^k U_{i_r i_s}^{m_{rs}},\qquad
 a_{M,N}=A^{m_k}c(M)\det(I-T P_M).
\tag{2}
\]
The exact fermionic graph resummation proves (2). The row-stochastic P_M has eigenvalue 1 and every eigenvalue in the closed unit disk, including algebraic multiplicities, so $|\det(I-T P_M)|\le (T-1)(1+T)^{k-1}$. In particular $|a_{M,N}|\le C_{M,a,b}/N$. Using flatness and $m_k=2k-2$ gives the **critical raw tuple bound**
\[
 |a_{M,N}|\prod_{r,s}|U_{i_ri_s}|^{m_{rs}}\le C_{k,M,a,b,L}N^{-k}
\tag{3}
\]
for every assignment, even after temporarily allowing coincidences in the labels. Do not interpret a coinciding assignment as an actual graph on k vertices; it will be an auxiliary extension of the sum only.

For each genuine subset S of k distinct physical sites, sum (2) over all its bad connected graph types to form activity $b_S(z)$. Equivalently, sum over all ordered labelings of S and all M in $\mathcal M_k$, dividing by k!: each physical graph has exactly one abstract M for each ordered labeling, irrespective of its automorphism count. The activities are polynomials, and (3) bounds the aggregate $\sum_{2\le|S|\le K}\sup_{|z|\le1}|b_S(z)|\le C_K$, for a fixed finite constant. By exact component multiplicativity the compression-completed difference is
\[
 F_U-F^{\rm crit,K}=
 \sum_{\substack{\mathcal B\ne\varnothing\\\text{pairwise disjoint bad supports}}}
 (-1)^{|\mathcal B|+1}\left(\prod_{S\in\mathcal B} b_S\right)F_{U_{\widehat{\bigcup\mathcal B}}}.
\tag{4}
\]
Here “bad support” means a subset with the prescribed aggregate bad activity, not that every graph on this support is rejected. This is finite analytic inclusion-exclusion as in the dense component theorem: first coefficientwise formal, then all factors analytic on the physical disk. The exact uniform compression bound $|F_Q(z)|\le e^a$ for every principal compression gives an absolute tail beyond J components at most $e^a\sum_{j>J} C_K^j/j!$ independently of N,z. It also bounds the trimmed function by $e^a e^{C_K}$.

Fix j≤J. We may sum over all ordered lists of sizes $k_1,\ldots,k_j\in[2,K]$, with prefactor $1/j!$; for each support order labels and sum its M types with prefactor $1/k_\ell!$ as above. There are finitely many size/type lists for fixed J,K. Their summands are the signed constants (2), a scalar z-power, all U-edge factors, and the completing $F_{U_{\hat I}}$ on the union of the d=$\sum_\ell k_\ell$ distinct labels. The total raw weight per tuple is $C N^{-d}$ by (3), independently of the shape or size of the graph(s) in the completing compression. It is enough to prove o(1) in origin L¹ for each fixed size/type list.

## 2. Bounded completion polarization, without a diagonal far-tail assumption

We use the exact finite-rank completion argument of the preceding simple-two-cycle theorem, which applies to every fixed number d of distinct labels independently of their pairing or graph shape. For clarity its precise consequence is: for each d and accuracy ε>0, the bounded kernel $F_{U_{\hat I}}(z)$ on d ordered distinct labels has a finite approximation of the form
\[
 \sum_{\nu=1}^D g_\nu(z)\prod_{r=1}^d f_{\nu,r}(i_r,z),
\tag{5}
\]
where all functions are bounded independently of N (with constants depending on d,ε and fixed radii), and its mean absolute approximation error under the original uniform origin and uniform ordered distinct labels is at most ε+o(1). The functions may depend on the physical spectrum and N; no restriction on their individual-label oscillations is needed, only their boundedness. The proof uses no native phase mixing and is recalled briefly to state the exact hypotheses needed here.

Jacobi gives $F_{U_{\hat I}}=F_U\det G_C[I,I]/\det G_A[I,I]$ for $G_s=(I-szU)^{-1}$ and $\Re G_A\succeq I/2$. This kernel and $F_U$ are bounded by $e^a$ exactly. The diagonal entries are retained as exact single-label features; they are tight uniformly in origin and label by the elementary fractional Herglotz estimate $\int|(G_s)_{ii}|^p\le\sec(p\pi/2)$ for $0<p<1$ (positive-real-part analytic branch with constant 1 at z=0). The offdiagonal entries are tight by $N^{-2}\int\|G_s\|_{HS}^2=1/[N(1-s^2)]=O_{a,b}(1)$. Choose an entry bound first, then error threshold, then large fixed unfolded radius R, to make the probability of bad actual d×d entries/error small. Approximate only the offdiagonal entries by local spectral modes $|x_\alpha|\le R$; the discarded normalized HS-square mean is $O(1/R)$ by exact intensity one and the resolvent denominator. Uniform distinct tuples average this offdiagonal error with denominator $N(N-1)$; no diagonal error is inferred from HS. On good tuples the finite determinant quotient is Lipschitz with constant depending on the **chosen entry bound and d**, not R; its inverse denominator is stable by $\sigma_{min}\ge1/4$. After R fixed, truncate local count by Markov and normalized eigenvector coordinates $\sqrt N\psi_\alpha(i)$ using their exact average squares at each origin. This makes a finite list of common spectral parameters and separate bounded label features on all but a small fraction of tuples/origins. The approximate kernel in these features is made globally continuous with bounded output by cutoff of the determinant inverse near zero and clipping to modulus $\le e^a$. Clip the feature arguments to their compact boxes. Uniform tensor polynomial approximation on these boxes gives (5) with bounded coefficient/common functions and bounded single-label functions. All discarded tuples cost only a bounded kernel error times their relative count; the order of truncations avoids growing-rank constants in the offdiagonal error estimate. This proves the claimed approximation with no microscopic count UI.

Because of (3), an ε mean error in completing ratio contributes at most $C\varepsilon+o(1)$ to each fixed graph list in origin L¹. For a separated term in (5), extend the physical distinct-label sum to all d-label tuples; there are $O_d(N^{d-1})$ repeated-label tuples, and their contribution is $O(N^{-1})$ by flatness (3) and bounded separated factors, before using any cancellation. Repeated-label tuples need no completion value; they are included only after (5), whose features are defined on every label. The extended sum factors completely across the abstract connected components. Each component's bounded label functions need not be equal, real, smooth, or independent of z.

## 3. The actual degree-one cancellation at the critical edge density

Fix one type M in $\mathcal M_k$ and one separated product of bounded single-label functions $f_1,\ldots,f_k$. Since $\sum_r n_r=2k-2$ and every $n_r\ge1$, some vertex v has $n_v=1$ (in fact at least two such vertices). Its sole incoming and outgoing edges have multiplicity one. Neither is a self-loop: a self-loop would consume both and isolate v, contradicting connectedness with k≥2. Write i for its predecessor vertex and j for its successor vertex; both differ from v. We distinguish equality of the **abstract graph vertices** i,j, even though unrestricted physical label assignments may coincide.

If i≠j, sum the physical label of v exactly, with every other label fixed. Its only edge and vertex factors give
\[
 \sum_{u=1}^N U_{i_{\rm phys},u} f_v(u,z) U_{u,j_{\rm phys}}
     =(U D_{f_v} U)_{i_{\rm phys},j_{\rm phys}}.
\]
Using unitarity and bounded f_v, this matrix has HS norm at most $C\sqrt N$ and hence mean absolute entry bounded by $C/\sqrt N$ over two independent uniform labels, by Cauchy. All other $m_k-2$ edge factors can be bounded by $(L/\sqrt N)^{m_k-2}$; the remaining k−1 labels are summed without constraint. Inserting the source coefficient $|a_{M,N}|\le C/N$ gives a total signed component bound in modulus at most
\[
 \frac C N \cdot N^{k-1} (L/\sqrt N)^{2k-4}\frac C{\sqrt N}
 \le C' N^{-1/2}.
\tag{6}
\]
This is valid even when other graph edges join the two endpoint vertices, when other vertices have loops or multiple edges, and when physical endpoint labels happen to coincide. Those factors were only bounded after the exact v sum. No arbitrary long weighted cyclic trace norm is invoked.

If i=j, the two edges form an attached simple two-cycle between v and i; there may be additional graph edges at i but not v. The v sum is exactly $(B f_v)_{i_{\rm phys}}$, with the genuine **unconjugated** transpose product $B_{pq}=U_{pq}U_{qp}$. Its mean absolute value over one uniform physical label is at most $N^{-1/2}\|B\|\|f_v\|_2\le C\|B\|\to0$. The same flat bound on all other edges and the same count of remaining labels now give
\[
 \frac C N \cdot N^{k-1}(L/\sqrt N)^{2k-4} C\|B\|\le C'\|B\|=o(1).
\tag{7}
\]
This includes k=2, with no remaining edges. The precise scale in (6)–(7) is why the complete graph resummed critical density is $m_k=2k-2$, rather than the absolute dense threshold $2k-1$. There is no assumption of independence of the completion kernel from these labels; its effect is explicitly carried by the arbitrary bounded functions in (5).

For each fixed separated term the unrestricted signed sum factors across the finitely many bad components. Equations (6)–(7) give o(1) (and uniformly bounded size) for each factor. The common coefficient and all scalar z-powers have bounded modulus, so the product tends uniformly to zero. Returning to distinct label sums and completing ratios costs O(N^-1) and the arbitrarily small approximation error respectively. Take N→∞ with all approximations and j,K fixed, remove ε, and finally let J→∞ using the factorial tail in (4). This proves (1).

## 4. Combined dense exclusion and ordered growing cutoff

The preceding absolute small-support dense deletion estimates (5)–(8) of the complete edge graph theorem hold uniformly over **every** completing principal compression U_{\hat I}: flatness is inherited, the small-support cycle majorants use the original N and fixed sources, and the candidate subset sums only decrease on a smaller site set. Thus replacing any $F_{U_{\hat I}}$ in (4) by its dense-trimmed version costs the uniform dense error times at most $e^{C_K}$, tending to zero at fixed K. The critical and dense graph criteria are disjoint on each support ($m=2k-2$ versus the dense threshold $m\ge2k-1$ on the logarithmic cutoff); a component may overlap another in vertices only if they cannot both occur, as in the inclusion-exclusion argument. Hence (1) combines rigorously with dense deletion, deleting every singleton and all components with $m\ge2k-2$ on the fixed support range $2\le k\le K$ (for sufficiently large N to include it in the logarithmic cutoff).

For a prescribed fixed radius pair, or any finite prescribed list of pairs and shifts, choose a slow integer sequence $K_N\to\infty$ by a diagonal argument: for each increasing fixed K choose a tail threshold such that the **joint** dense-plus-critical difference is less than $1/K$ in each of the prescribed origin L¹ tests there. Increase these thresholds strictly, and, if desired, make them large enough that $K\le\kappa\log N/\log\log N$ throughout the tail. For the ratio products one may choose the thresholds directly for those products, whose convergence for fixed K follows from the uniform K-dependent bounds. For each fixed prescribed radius list take K_N equal to the latest K whose threshold is reached; the error tends to zero by construction. A countable prescribed list is handled by checking its first K fixed tests at the K-th threshold. No explicit growth rate, or simultaneous unrestricted growing-source family, is asserted. The joint argument avoids multiplying a fixed-K estimate by an uncontrolled growing $e^{C_K}$.

**Boundary.** This is an actual signed deletion of entire complete Eulerian graph components at the critical density, including all loops/multiplicities allowed by the stated graph class. No phase ensemble, no independent eigenvector distribution, no projection onto W6 primitive equality is used. It extends simple two-cycle deletion but does not estimate remaining sparse components with $m<2k-2$, or connected graphs on arbitrarily large supports beyond the diagonal cutoff. For those sparse components the raw per-tuple bound (3) loses a positive power of N; the qualitative finite-rank completion approximation cannot be substituted without a further quantitative mechanism. No limit of the physical ratio, no signed J₂ closure and no BGS theorem follows.
