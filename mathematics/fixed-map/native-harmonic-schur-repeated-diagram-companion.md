# Repeated-index, absolute diagram and positive entry factorial moment companion

**Registry:** BGS-TRACE-1803. Scoped proof with independent mathematical review; finite controls and Lean kernels are separate; mandatory exact-head checks remain pending.

**Separate candidate attachment; primary Schur source unchanged.** Use `native-harmonic-schur-all-permutation-genus.md`, historical source SHA256 `2027f7205cfdfc3a770299022901d1ae406229e5054be1c4abd05ee69b54c35e`, and its exact actual compatible weak harmonic gauge corridor, with X/log N→∞ and r=o(N^{1/6}). The new finite label-completion argument extends the auxiliary Schur transfer to repeated-index balanced monomials, signed collections with **absolute** diagram normalization, and unmatched multiset defects. In particular every positive mixed coordinate modulus moment has a uniform factorial relative law, even with repeated entries/shared rows and columns. No relative result for arbitrary signed cancellations, no literal fixed physical τ or eigenphase point process result.

## 1. Statements

Keep N=41^n, r≥1 the total balanced degree, X=Nβ², actual conditional compatible deck h and time m≥aN as in the primary Schur source. Put \(q_N=N^{49}e^{-c_a X}\), \(x_N=C_W r^3/N^2\), and consider an arbitrary balanced monomial
\[
        F(U)=\prod_{i=1}^r U_{a_i b_i}\overline{U_{a_i' b_i'}} .          \tag{1}
\]
All four tuples can repeat labels. Write \(D_a=r-\sum_j\min(n_a(j),n_{a'}(j))\) for their row multiset defect and similarly \(D_b\) for the columns; put \(D=\max(D_a,D_b)\). Here n_a(j) is the multiplicity of coordinate label j in tuple a. Let \(\mathscr A\) be the set of row permutations α attaining the **minimal mismatch count** D_a among all choices; similarly \(\mathscr B\) for column permutations ζ with exactly D_b mismatches. These sets are nonempty. When D=0 they are the ordinary actual Haar-compatible sets. Define the positive comparison mass
\[
 \mathcal D_0(F)=\sum_{\alpha\in\mathscr A,\zeta\in\mathscr B}
       N^{-r-|\alpha^{-1}\zeta|}p_0(\alpha^{-1}\zeta).                    \tag{2}
\]
For D>0 this is a synthetic *minimal-mismatch* positive comparison mass, **not** a Haar diagram sum (the actual Haar integral is zero). Uniformly all F as in (1),
\[
 \boxed{|\mathbb E_{h,m}F(V)-\mathbb E_H F(U)|
           \le 2 C_a \mathcal D_0(F)\sum_{d=\max(1,D)}^r q_N^d .}           \tag{3}
\]
Also when D≥1 the stronger-in-some-ranges absolute estimate
\[
                 |\mathbb E_{h,m}F(V)|\le C_a e^{-c_a X D}                \tag{4}
\]
follows directly from the harmonic projection and exact vanishing of every degree less than D. Neither bound treats the unmatched moment as Haar-nonzero.

For matched repeated indices (D=0) and any G with positive absolute path mass, put
\[
 \begin{split}
 \mathcal S_g(F)&=\sum_{\alpha\in\mathscr A,\zeta\in\mathscr B}
             (-1)^{|\pi|}N^{-r-|\pi|} p_g(\pi),\\
 \mathcal D_g(F)&=\sum_{\alpha\in\mathscr A,\zeta\in\mathscr B}
                          N^{-r-|\pi|} p_g(\pi),\qquad \pi=\alpha^{-1}\zeta.
 \end{split}                                                               \tag{5}
\]
For a finite complex linear combination \(L=\sum_\nu c_\nu F_\nu\) of such matched monomials, of common degree r evaluated under the same compatible conditional law, write \(\mathcal S_g(L)=\sum c_\nu\mathcal S_g(F_\nu)\) and the **absolute** comparison \(\mathcal D_g^{\rm abs}(L)=\sum |c_\nu|\mathcal D_g(F_\nu)\). For \(\mathcal D_G^{\rm abs}(L)>0\) (for the stated representation of L),
\[
 \boxed{\frac{\left|\mathbb E L(V)-\sum_{g=0}^G N^{-2g}\mathcal S_g(L)\right|}
                  {N^{-2G}\mathcal D_G^{\rm abs}(L)}
       \le \frac{x_N}{1-x_N}+2C_a N^{2G}\frac{\mathcal D_0^{\rm abs}(L)}{\mathcal D_G^{\rm abs}(L)}\sum_{d=1}^r q_N^d .}         \tag{6}
\]
This is equivalent to subtract known lower genera and compare the genus-G residual against its signed coefficient with **absolute** genus-G mass normalizer. For r≥2, \(\mathcal D_G^{\rm abs}\ge\mathcal D_0^{\rm abs}\) by fixed positive Haar backtracks, so uniform normalized approximation when (G+1)log N=o(X). At r=1 use only nonzero G=0. No quotient by possibly vanishing or tiny signed \(\mathcal S_G(L)\) is asserted.

Finally for any nonnegative integer coordinate multiplicities m_{ab} with total balanced degree k=∑_{a,b}m_{ab} satisfying 1≤k≤r (any coordinates may share rows/columns),
\[
 \boxed{\mathbb E_{h,m}\prod_{a,b}(N|V_{ab}|^2)^{m_{ab}}
    =\left(\prod_{a,b}m_{ab}!\right)
       \left[1+O_a\left(k^2/N+N^{49}e^{-c_a X}\right)\right].}             \tag{7}
\]
Zeros m_{ab}=0 give omitted factors. Bounds uniform all choices, all compatible h,m, k≤r, with constants independent of the number of used entries. The gauge corridor (1) of the primary Schur theorem (TRACE1802) at maximum r implies corresponding hypotheses for all k≤r; equation (1) in this companion is the monomial definition. In particular if r→∞, any fixed number of distinct matrix-coordinate locations (possibly N-dependent, sharing rows or columns, and arbitrary compatible h,m≥aN) have joint squared-modulus variables \(N|V_{ab}|^2\) converging to independent Exp(1) laws. The complex phases are not controlled. This is a comparable high-order positive moment law for actual conditional **matrix entries**, not merely the trace radial law. It does not assert independent matrix entries exactly or any eigenvalue correlation.

There is also a joint moderate logarithmic-tail law, allowing the number of tested distinct cells l=l_N≥1 to grow. Choose positive thresholds \(t_j=t_{j,N}\), \(1\le j\le l\), and let \(T=\sum_j t_j\). Let \(\epsilon_N=C_a(r^2/N+q_N)\) be a uniform relative error bound in (7) for degrees ≤r (choose C_a large enough to bound the absolute relative errors). Suppose r→∞ and, for fixed 0<η<1,
\[
        T\le(1-\eta)r,\qquad \sum_{j=1}^l t_j^{-1}+l\epsilon_N\to0 .    \tag{8a}
\]
For any such distinct coordinate locations (including arbitrary shared rows and columns), uniformly actual h,m as above,
\[
 \boxed{\log\mathbb P_{h,m}\{N|V_{a_j b_j}|^2\ge t_j\ \text{for all }j\}
                =-(1+o(1))\,T .}                                      \tag{8b}
\]
This is a logarithmic joint upper-tail equivalence, not a relative probability ratio, density asymptotic or joint phase law. Even l may grow subject to (8a). The small parameter and proof are determined by the single uniform positive mixed moment error, with no independence assumption on the actual cells.

## 2. Deterministic completion of original matchings in every auxiliary Haar term

The primary Schur convolution identity gives the error in (1) as the sum of actual harmonic degrees d≥1, each \(\int F(U)b_d(U)dU\) with auxiliary operator \(\|B_d\|\le C_a N^{2d}e^{-c_a Xd}\), and b_d(U)=Tr(B_dρ_d(U)^*). This exact representation-theoretic formula holds for all matrix coefficients by linearity, not only distinct indices. Expand b_d into at most N^{4d} auxiliary conjugated balanced entry monomials. Each resulting Haar integral has R=r+d slots. In the following only the row matching is described, columns identical.

Fix any augmented compatible permutation σ∈S_R, with labels on the original first r positions from a,a' and arbitrary auxiliary last d labels. Every original-to-original edge of σ matches equal labels. Let P be the set of unmatched original positive slots after retaining all these original-original edges, and Q the remaining original negative slots. They have equal size j≤d: exactly the original positive slots mapping into auxiliary, and the original negative slots not hit from another original. Removing matched equal-label edges leaves the **same multiset discrepancy** \(n_a(i)-n_{a'}(i)\) for each coordinate i, hence the residual defect D_a remains unchanged, with D_a≤j≤d. In particular if d<D_a, no augmented compatible σ exists. Column side yields d≥D_b, so every term at d<D is identically zero by exact Haar matching, not estimated by cancellation.

Complete the retained edges to a permutation α of the original r slots by the following fixed rule. For coordinate labels in increasing order, pair as many of the remaining positive and negative positions with that label as possible, in increasing position order. Then pair all remaining positive and negative positions in increasing order irrespective of label. There cannot be a residual equal-label pair at this last stage, so the final permutation α has exactly D_a mismatched positions, attaining the minimal possible mismatch count D_a (at least this many by multiplicity counting, constructively attainable by the same rule with no retained edges). Thus α∈\(\mathscr A\). This is a deterministic assignment σ↦α, with no arbitrary multiplicity from choice of completion. If D_a=0, α is genuinely original compatible.

For all original i that map to an original negative slot, σ(i)=α(i). The only possible differences from padded \(\hat\alpha\in S_R\) fixing the auxiliary slots are the at most d original slots mapping into auxiliary plus the d auxiliary slots. Thus relative permutation support ≤2d, transposition distance ≤2d. For any *fixed* assigned α, each σ is obtained from \(\hat\alpha\) by a permutation supported on a choice of ≤d original slots and the d auxiliary slots. Counting choices and arbitrary permutations on that support gives the bound on each fiber
\[
         \#\{\sigma:\text{assigned }\alpha\}\le
           \sum_{j=0}^d\binom rj(j+d)!\le R^{4d}.                       \tag{8}
\]
Original repeated labels do not change this bound; unlike counting all row matchings, it is per deterministic completion. Column side similarly assigns θ↦ζ∈\(\mathscr B\) with fiber size ≤R^{4d}. Consequently for each fixed base pair (α,ζ), augmented relative π̃=σ^-1 θ differs from padded π=α^-1 ζ by at most 4d transpositions. The primary bounds (14)–(17) apply unchanged:
\[
  |\tilde\pi|\ge|\pi|-4d,\quad p_0(\tilde\pi)\le R^{32d}p_0(\pi),\quad
  |\mathrm{Wg}_{N,R}(\tilde\pi)|\le2N^{-r-|\pi|}p_0(\pi)N^{3d}R^{32d}.  \tag{9}
\]
These are purely permutation and Haar inequalities and do not require distinct labels, nor D=0. Summing over the ≤R^{8d} assigned preimages for each pair and then all base pairs gives for every auxiliary monomial f_d
\[
       \left|\int F(U)\overline{f_d(U)}dU\right|
                     \le 2\mathcal D_0(F)N^{43d},                       \tag{10}
\]
with exact zero for d<D. R≤2r≤N eventually. Multiplying by the N^{4d} auxiliary entries and their bound \(C_a N^{2d}e^{-c_aXd}\), then summing d≥max(1,D), proves (3). No estimate relative to an individual mismatched Haar diagram is claimed; (2) is explicitly a synthetic positive normalization when D>0.

For (4), use also the actual exact group filtration W_d and degree-sensitive contraction in the primary Schur theorem. An embedded harmonic degree d is spanned by partial matching Bell insertions of r−d disjoint pairs. The adjoint of each such insertion on a unit product entry vector is zero unless every inserted pair labels agree; maximum possible number of disjoint equal-label row pairs is \(r-D_a\) and column pairs \(r-D_b\), by multiplicity counting. Therefore either row or column entry vector has projection zero onto W_d if d<D. This holds for repeated labels without an assumption of orthogonality of individual insertion images. Haar degree zero contributes zero when D>0. Applying degree-d actual op norm and Cauchy–Schwarz across the *orthogonal* W_d components, sum of products of two projected unit-vector norms ≤1, gives (4) with maximal harmonic rate on d≥D. This separate estimate need not carry the synthetic diagram normalizer.

## 3. Absolute genus normalization for repeated and signed combinations

When D=0 actual Haar expectation is the full sum over original compatible pair matchings; each term has the known signed positive-coefficient genus expansion. The adjacent-genus ratio per pair bounds its omitted tail after genus G in absolute value by its positive genus-G weight times N^-2G x_N/(1−x_N). Summing those positive weights yields exactly \(N^{-2G}\mathcal D_G(F)x_N/(1-x_N)\). Applying (3) and triangle inequality over the finite linear combination gives (6) after dividing by its positive stated denominator; no hidden signs absorbed in denominator. For r≥2 each Haar path count p_G≥p0 by prepending G fixed two-step solid backtracks; thus absolute genus mass ≥absolute leading mass. Conditions and power ranges are precisely those in primary (3), including all-depth permutations and separate genus growth. The formula may be used for any coefficient array depending on N provided finite sum and positive denominator; despite that, no relative accuracy to a canceled signed mean or genus coefficient is inferred.

## 4. Positive repeated coordinate factorial moments

For F=∏|U_{ab}|^{2m_{ab}}, total degree k, list repeated coordinates (a_i,b_i), i=1,…,k. Take a'=a, b'=b; Haar-compatible row and column permutations are the subgroups A and B of S_k preserving respective coordinate labels. Their intersection H=A∩B preserves both, so
\[
                         |H|=\prod_{a,b} m_{ab}! .                     \tag{11}
\]
For any π for which α^-1 ζ=π is attainable with α∈A, ζ∈B, choose one pair α0,ζ0. Every other pair has αα0^-1=ζζ0^-1∈H, and conversely each element of H gives a pair by simultaneous left multiplication. Thus there are exactly |H| pairs for every attainable π, including π=e. In particular the positive comparison mass (2) at degree k obeys
\[
  |H|N^{-k}\le \mathcal D_0(F)\le |H|N^{-k}
              \left(1+\sum_{j\ge1}(4k^2/N)^j\right),                \tag{12}
\]
using p0(π)≤4^|π| (Catalan product bound) and at most k^{2j} permutations of transposition length j (represent each by some ordered j transpositions; overcount allowed). Since k≤r=o(N^{1/6}), eventually 4r²/N≤1/2. For the actual Haar sum, identity permutations contribute \(|H|\mathrm{Wg}_{N,k}(e)=|H|N^{-k}(1+O(C_Wk^3/N^2))\) by the positive path expansion and p0(e)=1. Absolute nonidentity contributions are at most twice the nonidentity geometric sum in (12), relative O(k²/N). The Haar leading approximation therefore is
\[
                \mathbb E_H F(U)=|H|N^{-k}(1+O(k^2/N)).               \tag{13}
\]
This is uniform in all coordinate multiplicities, even when some m_{ab}=k. No individual cancellation sign assumption is needed because nonidentity total small compared to the positive identity contribution. By (3),(12), the relative actual-minus-Haar error after multiplication by N^k/|H| is O_a(\sum q_N^d)=O_a(q_N) eventually. This proves (7). The constants are dimension-independent; there is no factor depending separately on number of distinct coordinates. At k=1 it recovers relative mean square; at general k it includes all repeated coordinates and shared rows/columns. Full joint complex moments with imbalanced powers/phase are not asserted.

For the stated fixed finite coordinate joint law, let l distinct coordinate locations (possibly moving with N) be fixed in number, Z_i=N|V_{a_i b_i}|². Formula (7) for arbitrary nonnegative fixed multi-index gives every mixed moment limit ∏m_i!, uniformly. Since r→∞, moments of every fixed total order are covered eventually. Tightness follows from first moments, and uniform integrability of each monomial from a higher even moment of the sum of coordinates. Every weak subsequential limit thus has the mixed moments of independent Exp(1) variables. These determine the law: if S=∑ Z_i, its limit moments are j! binom(j+l−1,l−1), so by nonnegative power-series summation the limit has finite E exp(tS) for every 0≤t<1. The joint moment generating function is consequently analytic near zero, with the mixed-moment series agreeing with ∏(1−t_i)^-1; uniqueness of the mgf (equivalently the multivariate Laplace transform) identifies the joint law. A contradiction-subsequence argument gives uniform weak convergence across the allowed locations, deck and clock parameters for any fixed l. No modulus-density assertion needed, and no claim of joint convergence of all N² entries simultaneously.

## 5. Joint logarithmic moderate tails by an actual positive multivariate tilt

Write \(Z_j=N|V_{a_jb_j}|^2\) for l distinct tested cells and \(M(\mathbf k)=\mathbb E\prod_j Z_j^{k_j}\). The uniform mixed-moment theorem (7) gives
\[
    M(\mathbf k)=(1+O(\epsilon_N))\prod_j k_j!,
                  \qquad \sum_j k_j\le r,\quad k_j\ge0,                 \tag{14}
\]
with the relative constant absorbed into the chosen ε_N so that the absolute relative error is bounded by ε_N, and exact M(0)=1. Number of cells and indices are unconstrained except by degree and stated thresholds. Condition (8a) implies \(t_{\min}\to\infty\), T→∞ and l=o(T), since \(l/T\le t_{\min}^{-1}\). For the upper tail take \(k_j=\lfloor t_j\rfloor\), eventually positive with sum ≤T≤r. Markov's inequality and (14) give
\[
 \mathbb P(Z_j\ge t_j\ \forall j)\le M(\mathbf k)\prod_j t_j^{-k_j}.
\]
The elementary factorial estimate \(\log k!=k\log k-k+O(\log(k+1))\) (also from bounding sums of log by integrals) gives log of this upper bound ≤\(-T+O(\sum_j\log(t_j+1)+l)+O(\epsilon_N)\). Because \(\log(t+1)/t\to0\) uniformly for t≥t_min→∞, the remainder is o(T). This establishes the upper exponential rate even for growing l.

For the lower bound choose \(\delta_N\downarrow0\) with
\[
    \delta_N^{-2}\left(\sum_j t_j^{-1}+l\epsilon_N\right)\to0.          \tag{15}
\]
Such a choice exists from (8a); also \(\delta_N^2 t_{\min}\to\infty\), so \(\delta_N t_{\min}\to\infty\). Write δ=δ_N and take \(k_j=\lceil(1+\delta)t_j\rceil\). Since \(\sum k_j\le(1+\delta)T+l\), l=o(T), and T≤(1−η)r, eventually \(\sum_j k_j+2\le r\). Thus all moment ratios below including any one coordinate increment by 2 are covered by (14); no need higher degree by the number of cells.

Define the genuine tilted positive probability on the actual compatible law by
\[
                   d\mathbb P_{\mathbf k}=M(\mathbf k)^{-1}\prod_j Z_j^{k_j}\,d\mathbb P .    \tag{16}
\]
It is well-defined for sufficiently small ε_N since M(k)>0, and all Z_j>0 almost surely under this tilt (all k_j≥1). Adjacent mixed moment ratios from (14), with the *same* uniform ε_N, give
\[
 \begin{split}
 \mathbb E_{\mathbf k} Z_j &= (k_j+1)(1+O(\epsilon_N)),\\
 \mathbb E_{\mathbf k} Z_j^2 &= (k_j+1)(k_j+2)(1+O(\epsilon_N)),\\
 \mathbb E_{\mathbf k}(Z_j-(k_j+1))^2
             &\le C\{(k_j+1)+\epsilon_N(k_j+1)^2\}.                    \tag{17}
 \end{split}
\]
The last bound follows by expanding the square around k_j+1 and using the first two ratios, not by treating distinct cells as independent under the tilt. Chebyshev and the union bound yield
\[
  \mathbb P_{\mathbf k}\{\exists j:\ |Z_j-(k_j+1)|>\delta t_j/2\}
  \le C\delta^{-2}\left(\sum_j t_j^{-1}+l\epsilon_N\right)=o(1),         \tag{18}
\]
since k_j+1 is uniformly comparable to t_j. On the complementary event E, rounding errors are negligible relative to δ t_min, hence for every j one has \(t_j\le Z_j\le (1+2\delta)t_j\) eventually. Undo the positive tilt on this event:
\[
 \mathbb P(Z_j\ge t_j\ \forall j)\ge\mathbb P(E)
  =M(\mathbf k)\mathbb E_{\mathbf k}\left[1_E\prod_j Z_j^{-k_j}\right]
  \ge M(\mathbf k)\mathbb P_{\mathbf k}(E)\prod_j[(1+2\delta)t_j]^{-k_j}.    \tag{19}
\]
The equality uses E contained in all Z_j>0, so no mass-at-zero issue. The lower factorial inequality \(\log k!\ge k\log k-k\) and (14) show log of (19) is at least
\[
   \sum_j k_j\log\frac{k_j}{(1+2\delta)t_j}-\sum_j k_j
      +\log(1-\epsilon_N)+\log\mathbb P_{\mathbf k}(E).
\]
The ratio k_j/[(1+2δ)t_j]≥(1+δ)/(1+2δ) gives each log ≥−Cδ. Sum k_j=(1+o(1))T and the final two whole-law logs are o(1) by (18), proving the lower bound −(1+o(1))T. Together with the upper argument this proves (8b). Strictly distinct cells ensure that the factorization of factorial mixed moments in (14) uses each coordinate once as a cell (multiplicity is recorded by k_j), but shared rows/columns allowed. Actual cells under original or tilted law never assumed independent. Relative probability convergence to e^-T is not asserted from these estimates.

## 6. Scope and verification targets

The new deterministic completion is the only extension of the primary all-permutation proof needed; (8) bounds preimages even when original row/column coordinates repeat or their multisets mismatch. The ordinary Haar zero for unmatched labels and vanishing of harmonic contributions in degrees d<D are exact. Positive repeated-coordinate mixed moments follow because there is a uniform positive identity diagram count, not because arbitrary signed sums are noncancelling. Independent finite controls should check residual multiset discrepancy preservation, deterministic completion minimal mismatch and support, preimage counts with repeated labels, exact subgroup/cartesian pair multiplicities and finite Haar factorial leading checks. Lean finite kernel may certify narrow numerical/counting identities, not the native harmonic analytic input. No repository source modified by this draft.
