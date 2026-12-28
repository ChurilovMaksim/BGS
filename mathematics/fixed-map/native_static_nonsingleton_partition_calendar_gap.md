# Native static-exterior switching gap for every fully collided generator partition and a large signed calendar union

**Registry:** BGS-TRACE-1923. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Scope.** This is an actual signed static-exterior transfer result, using the literal kick-generator basis and the unchanged static scattering matrix of TRACE1450/1452. It treats all equality partitions of the endpoint labels in a fixed number of static replicas **without singleton classes**, including perfect matchings of arbitrary signs, higher multiplicities, changes of partition and their exact distinct-class restrictions. It is not a bound for unrestricted path histories, the unmarked static trace, or BGS. The new uniform same-sign pair gap uses the independently reviewed native same-energy-label theorem in the companion static note (final SHA `2673bf0bba7d07a25fe318deae2c370c0cbe5c2a469152334591d8c2e523da13`). The switch estimate itself needs only exact unitarity, the actual pmax input, and the actual static row/column error. It does not derive unmarked cancellation from incoherent mixing.

## 1. Partitions, signs and exact exterior compressions

Write the same physical unitary in any exact generator eigenbasis as \(U=U_N=\exp(i\tau N A_N)M_N\), \(\tau=10^{-80}\), with \(P_{ij}=|U_{ij}|^2\), \(p_N=\max_{ij}P_{ij}\). TRACE1366 gives \(p_N\le C N^{-\alpha}\) for a fixed \(0<\alpha\le1\) (decrease the exponent if necessary), uniformly in the chosen generator eigenbasis. TRACE1363 gives the uniform centered stochastic singular gap needed by the companion same-sign theorem. Use \(S=S_0\) for the actual unitary static exterior on \(\mathcal R=\{(i,j):i\ne j\}\). The exterior block of \(\operatorname{Ad} U\) is the contraction \(D_{(i,j),(k,l)}=U_{ik}\overline{U_{jl}}\), exactly the indicated restriction of \(U\otimes\bar U\); the exact correction \(\Delta=S-D\) has maximum row and column Euclidean norms at most \(C\sqrt{p_N}\) by TRACE1452. Every row and column Euclidean norm of S and D is at most one by their operator norms.

Fix r≥2 independent of N, and think of \(\mathcal R^{\otimes r}\) as r positive and r negative generator-label legs, one plus and one minus in each exterior replica; the sign of a leg means its one-body factor U or \(\bar U\). Write \(L=\bigotimes_{a=1}^r(U\otimes\bar U)\) before the exterior restrictions, and \(V=S^{\otimes r}\) on the actual exterior. For a partition \(\pi\) of all 2r legs, retain the coordinate subspace in which every label is constant within each class. Throughout, every class has size at least 2, **no singleton**. If a class contains both legs of a single exterior replica, this subspace in \(\mathcal R^{\otimes r}\) is empty, with all assertions trivial. Thus each class variable occurs in different replica factors, with no self-edge. Use \(J_\pi\) for the isometric coordinate embedding of the unrestricted class-label assignments \([N]^{|\pi|}\) in the full 2r-leg space. Class variables are independent here, allowing equality between different classes. Exterior restrictions correspond to a diagonal orthogonal projection \(E_\pi\) on this assignment space. If the **exact equality partition** is intended, also require all distinct classes to carry distinct label values, adding another coordinate projection to E_π. These two uses are explicitly distinguished; any additional coordinate restriction only compresses the individual bounds below. Denote the resulting projection in the exterior by \(\Pi_\pi\).

We prove uniform bounds on the **signed** rectangular transfer for any pair of such partitions:
\[
 \begin{split}
 \|\Pi_\sigma V\Pi_\pi\|&\le C_r\sqrt{p_N}\quad(\pi\ne\sigma),\\
 \|\Pi_\pi V\Pi_\pi\|&\le C_r\sqrt{p_N}
                 \quad(\pi\text{ contains a class of size }\ge3),\\
 \|(\Pi_\pi V\Pi_\pi)^2\|&\le \rho_r<1
                 \quad(\pi\text{ consists of pairs and has a same-sign pair}).
 \end{split}                                                     \tag{1}
\]
All sufficiently large native dimensions are understood, with constants depending on fixed r and literal map but not partitions or exact-distinctness. The remaining constant partitions consist solely of opposite-sign pairs; call them **balanced pairings**. We do not assert a strict uniform gap on those protected sectors. The first equation is a change-of-partition contraction regardless of the signs or sizes (not just across two bipartite permutations). The second and third imply a uniform two-step gap for every nonbalanced partition with no singleton classes.

## 2. Column isometries and the bare switch loss

For an input class C of size s≥2 with leg signs \(\epsilon_1,\ldots,\epsilon_s\) put \(U^+=U,U^-=\bar U\) (neither sign denotes an adjoint), and form the isometry
\[
 W_C e_j=\bigotimes_{b=1}^s U^{\epsilon_b}e_j .
\]
It is an isometry because the scalar product between its j and k columns is the product of s Kronecker deltas. For any one of these s output legs b, let \(P_i^{(b)}\) retain coordinate i there, unrestricted on the other legs of C. Then exactly
\[
 W_C^* P_i^{(b)} W_C=\operatorname{diag}_{j}(P_{ij}).          \tag{2}
\]
Indeed one of the other legs exists since s≥2, and its summed inner product is \(\delta_{jk}\), leaving the selected leg's modulus squared. Formula (2) holds also for two same-sign legs and is stronger than just a maximum row entry bound.

If an output class of σ contains legs from two different input classes C,C' of π, the output constraint imposes equality between at least one leg from each. In the tensor product of the class isometries \(LJ_\pi\), after a fixed reorder, this particular equality is the orthogonal projection \(\sum_i P_i^{(b)}\otimes P_i^{(b')}\) on their two legs, with identities elsewhere. Its compression by \(W_C\otimes W_{C'}\) is a diagonal positive matrix with diagonal entries \(\sum_i P_{ij}P_{ik}\le p_N\), by (2) and the unit column sums. Hence the norm of the **projected isometry** is at most \(\sqrt{p_N}\); the whole output class equality projector is a subprojection of this particular equality and cannot increase it. Additional input/output exterior and distinctness projections only compress. This proves
\[
  \|\Pi_\sigma D^{\otimes r}\Pi_\pi\|\le\sqrt{p_N}          \tag{3}
\]
in this case. If no output class meets two input classes, then σ refines π. When π≠σ the refinement is strict, so a π class meets two σ classes. Apply the same proof to the adjoint, reversing input and output: the one-body matrix is U* and the conjugate of U*, with stochastic matrix P^T and exactly the same pmax. Both partitions have no singleton, so the crucial extra leg in (2) still exists in the reverse direction. Thus (3) holds for **all** different partitions of the stipulated kind, including different numbers of classes. No artificial permutation equality, identity of class sizes, or projection onto only symmetric states was assumed.

For perfect matchings this can also be pictured as the alternating union of two matchings. A single nontrivial alternating cycle joins two input classes in an output pair, giving exactly the crossed projection in (2). For arbitrary non-singleton partitions the preceding proof avoids needing matching cycle classification.

## 3. Signed static transfer error by row/column contraction on incidence graphs

We justify transferring (3) to S even though \(\|S-D\|\) itself need not be small. For fixed input/output partitions π,σ consider one term in the tensor telescoping of \(S^{\otimes r}-D^{\otimes r}\), with a single correction Δ and all other factors S or D. Fix an output class assignment, so the absolute value of each factor is a nonnegative function \(f_a(x,y)\) of the two input class variables at the two legs of that replica. Extend the row as zero on forbidden same-label exterior coordinates. Each row-function has \(\ell^2([N]^2)\) norm ≤1, or ≤C√p_N for the correction. Every input class variable occurs at least twice among the endpoints of these r factor-functions, because there are no singleton classes. There are no loops (within one replica), since such a class would make the sector empty.

For this finite nonnegative incidence contraction, choose exactly two incident endpoints at each input class variable and retain those dependencies. Dropping an unretained dependency in a factor by taking a supremum over that variable only enlarges its values and does not increase its \(\ell^2\) norm: for one remaining variable, \(\sum_x \sup_y f_a(x,y)^2\le\sum_{x,y} f_a(x,y)^2\); for neither remaining, \(\sup f_a\le\|f_a\|_2\). A remaining two-variable factor has its original norm. After this operation every input variable has exactly two incidences, and each factor is a matrix on two different variables, a vector on one, or a scalar. The connected nontrivial incidence components are cycles of matrices (length at least two, including two parallel edges), or chains of matrices with endpoint vectors (including a single variable with two vectors). Along a cycle orient each matrix by transposing if necessary; summing the variables gives \(\operatorname{Tr}(M_1\cdots M_t)\), bounded by the product of their Frobenius norms by Hilbert--Schmidt Cauchy and intervening operator norm bounds. Along a chain the contraction is \(u^{\mathsf T} M_1\cdots M_t v\), bounded by the product of the vector and Frobenius norms. The scalar factors are bounded by their absolute norms. Different components have different variable sets so their sums factor exactly. Thus the original nonnegative row sum is bounded by the product of the original factor row \(\ell^2\) norms, at most C√p_N for the correction term. Input exterior exclusions and exact-distinctness inequalities only remove nonnegative terms when making this bound. This is an elementary finite counting-measure argument, not a probability-measure Hölder inequality with the wrong degree condition.

Apply the same argument to each column, using the **output** partition's no-singleton property and the column norm bounds. Rectangular Schur's inequality (or weighted Cauchy and the row/column absolute sums) now gives
\[
 \left\|\Pi_\sigma (S^{\otimes r}-D^{\otimes r})\Pi_\pi\right\|
                       \le C r\sqrt{p_N}.                   \tag{4}
\]
This works when the ranks of the partition spaces differ, any allowable coordinate subprojection of either partition, and all fixed multiplicities. It uses neither approximation of the full tensor unitary in operator norm nor cancellation between different correction terms. In particular (3)+(4) proves the first assertion in (1). The no-singleton condition on **both** input and output is essential to this proof of (4): for a variable occurring only once, an \(\ell^1\) sum may cost \(\sqrt N\), and the chosen-two-endpoints construction no longer exists.

## 4. Constant partitions: higher multiplicity and same-sign classes

On the unrestricted class assignments of constant π the bare compressed matrix \(J_\pi^*LJ_\pi\) is the tensor product, over classes C, of the matrices
\[
 (T_C)_{ij}= (U_{ij})^{s_+(C)}(\overline{U_{ij}})^{s_-(C)},
 \qquad s=s_++s_-=|C|\ge2.
\]
This exact identity follows by summing a single label variable per class, with signs kept legwise. Since \(|T_C|=P^{\circ(s/2)}\), \(\|T_C\|\le1\) by row/column Schur, and if s≥3, \(|T_C|\le p_N^{(s-2)/2}P\) gives norm ≤\(p_N^{(s-2)/2}\le\sqrt{p_N}\). Thus any class of size≥3 gives the second line of (1) upon applying the exterior/exact-distinctness compression and (4).

If all classes have size two, their constant matrices are P for opposite signs and the complex entrywise square \(T=U^{\circ2}\), or its conjugate, for equal signs. The companion same-energy-label theorem gives \(\|T^2\|\le\rho_0<1\) for the actual native U, using TRACE1095's literal maximum singleton, true uniform singular gap TRACE1363, and opposite classical Hamiltonian flow in the same Hilbert tensor (not the adjoint tensor). For a constant matching with at least one same-sign class, the full class-assignment tensor G is a contraction with \(\|G^2\|\le\rho_0\). For any orthogonal projection E, its compression H=EGE has a uniform strict two-step gap depending only on ρ_0. Indeed if a unit x in ran E had \(\|H^2x\|\ge1-\eta\), then \(\|(I-E)Gx\|\le\sqrt{2\eta}\), by orthogonal Pythagoras and contractivity. Hence
\[
              \|G^2x\|\ge\|H^2x\|-\|(I-E)Gx\|
                          \ge1-\eta-\sqrt{2\eta}.
\]
Choosing a fixed η>0 with the last quantity greater than ρ_0 excludes this. Apply to the same fixed exterior and exact-distinctness coordinate restriction Eπ on each date. The exact S compressed transfer is itself a contraction, so (4) and \(\|A^2-B^2\|\le2\|A-B\|\) for contractions yield the final uniform strict bound in (1), with a possibly enlarged constant below one. This argument does not assume the false general inequality \(\|(EGE)^2\|\le\|G^2\|\).

In contrast, for a balanced pairing (all classes have size two with opposite signs), the unrestricted bare constant matrix is \(G=P^{\otimes r}\), with the constant unit vector e fixed. Such a pairing is nonempty only if no exterior copy's own legs are paired. Under uniform independent assignments of its r class variables, exterior/exact-distinctness exclusions remove at most \(\binom r2/N\) of the total mass (any such failure is equality of two distinct class labels). Thus \(\|(I-E_\pi)e\|=O_r(N^{-1/2})\) for the full valid or exact-distinctness projection, and its normalized projected vector is o(1) from e. Hence the fixed constant bare transfer almost fixes this vector, with error O_r(N^-1/2). Equation (4) shows the same near-invariance with o(1) error for the actual constant balanced transfer, in particular its two-step norm tends to one. This is a genuine excluded sector: no uniform contraction on all constant pairings is possible from (1). In r=2 the transpose pairing on two complete exterior label pairs gives exactly \(|S|^{\circ2}\) on its full allowed subspace, a doubly stochastic matrix, using the exact adjoint symmetry of S. This last example is not needed for the near-invariance argument. Such coherent surviving balanced sectors remain compatible with nontrivial unmarked trace contributions.

## 5. Exact signed histories and suppression of a growing disjoint union

Use r fixed simultaneous static replicas, so the actual path factor between consecutive times is \(V=S^{\otimes r}\). A closed chronological calendar \((\pi_0,\ldots,\pi_{m-1})\) prescribes the **exact** equality partition of all 2r sign-endpoint labels at each date, with every class of size≥2 and no pair of own exterior legs. The exact signed score of this calendar is the trace of the chronological cyclic product with each coordinate projection \(\Pi_{\pi_t}\) inserted once between consecutive V factors, equivalently
\[
 Z_{\boldsymbol\pi}=\operatorname{Tr}_{\operatorname{ran}\Pi_{\pi_0}}
     \big(\Pi_{\pi_0}V\Pi_{\pi_{m-1}}V\cdots\Pi_{\pi_1}V\Pi_{\pi_0}\big).
\]
This expands as the original signed product of all r static word amplitudes with prescribed equalities AND distinctness at every date, not squared absolute path weight. The starting projector rank is at most \(N^{|\pi_0|}\le N^r\). For any one calendar, the same operator product can use weaker within-class equality-only projections; the distinctness restriction is used for disjointness of different calendar classes below. No separate Möbius expansion is required because the exact equality patterns are diagonal coordinate subprojections.

Let k be the number of cyclic switches \(\pi_t\ne\pi_{t+1}\), with indices mod m, and let J count dates whose partition is not a balanced pairing. Fix \(q_N=C_r\sqrt{p_N}\le1\) for large N and \(0<\rho_r<1\) enlarged if needed so that every constant nonbalanced two-step norm from (1) is ≤ρ_r. With at least one cyclic switch, cut the trace at a switching edge. There are exactly k runs of constant partitions. A nonbalanced run of length ℓ dates contributes ℓ−1 consecutive internal equal-partition transitions; group them in consecutive pairs to obtain \(\lfloor(\ell-1)/2\rfloor\) two-step gaps. Let B be the sum of these pair counts over the nonbalanced runs; then \(B\ge\max(0,(J-2k)/2)\) since each such run costs at most two dates. Each switching edge independently has norm ≤q_N; all uncounted edges have norm ≤1. Using the trace bound on the starting projected range proves
\[
             |Z_{\boldsymbol\pi}|\le N^r q_N^k\rho_r^B .       \tag{5}
\]
If k=0 and the partition is nonbalanced, the same estimate uses B=\(\lfloor m/2\rfloor\) from the whole constant product. If k=0 and balanced there is no claimed suppression. All statements are about signed inner sums within a specified calendar; (5) is not an absolute sum over individual paths.

Now consider all fully collided paths: at every date each distinct generator-label value in the r exterior copies appears at least twice among the 2r legs. Higher multiplicities are included. Each such path has **one unique** exact equality calendar, so any subset described solely by such calendars is a disjoint union, and its signed score is the sum of their exact Z's. The number M_r of possible partitions is bounded by the fixed Bell number of 2r (no dependence on N). Cyclic calendars of length m with k switches number at most \(M_r\binom{m}{k}(M_r-1)^k\), by choosing switching edges, initial partition and subsequent changed partitions; the closing constraint only decreases the count. For fixed \(a,b>0\), use clocks \(aN\le m\le bN\), and set
\[
 K_N(m)=\lceil m N^{-\alpha/4}\rceil=o(m),\quad
                  q_N\le C_r' N^{-\alpha/2} .
\]
Since \(\alpha\le1\), K_N tends to infinity at a polynomial scale. For k≥K_N, the binomial bound gives
\[
 \binom{m}{k}[(M_r-1)q_N]^k\le
              \left(\frac{e m (M_r-1)q_N}{k}\right)^k
              \le N^{-\alpha k/8}
\]
for large N uniformly at the clocks, since the base is O_r(N^-α/4). Consequently the sum of the **absolute signed calendar scores** over all fully collided histories with at least K_N switches is bounded by
\[
        N^r M_r\sum_{k\ge K_N}\binom{m}{k}[(M_r-1)q_N]^k
               \le \exp[-c_r K_N\log N] .                     \tag{6}
\]
The final inequality absorbs a geometric sum and the polynomial prefactor; it is not obtained by summing absolute values over individual microscopic histories.

For any fixed ε>0, the union of low-switch calendars \(k<K_N\) with at least εm nonbalanced dates has \(B\ge\epsilon m/4\) for all large N (using the k=0 rule if needed). The number of all low-switch calendars is at most \(\exp(O_r(K_N\log(e m/K_N)))=\exp(o(m))\), by the same binomial count, handling k=0 separately. Equation (5) therefore proves an exponential signed-calendar union bound
\[
 \sum_{\substack{\boldsymbol\pi:\,k<K_N,\,J\ge\epsilon m}}
              |Z_{\boldsymbol\pi}|\le e^{-c_{r,\epsilon}m}.     \tag{7}
\]
These disjoint union estimates also allow arbitrary uniformly bounded coefficients depending on the exact calendar (multiply their supremum), and any subset thereof. They do not allow arbitrary additional weights depending on class-label values or partial path phases. Equations (6)–(7) include exponentially many assignments and all high-multiplicity fully collided calendars, genuinely unequal partition switches, and same-sign pair repetitions; every surviving fully collided class has few switches (sublinear) and only o(m) nonbalanced dates at the level of these deletions. The exact signed sum of the surviving mostly-balanced histories has not been evaluated. In particular (6) does not show that every individual nonzero switch count is negligible after summing over all possible dates. It also says nothing about histories with singleton classes, i.e. genuinely unpaired labels, and does not identify any restricted static score term-by-term with a selected physical coordinate score. The full static canonical equivalence remains a statement about the **unmarked** weighted trace, not a license to transfer these masks to all paths.

## 6. Direct one-copy chronological static trace with simultaneous column marks

The same mechanism addresses the original static word, not only r simultaneous closed traces. Fix r disjoint chronological **blocks** of d consecutive static steps in a single trace of \(S^m\), with deterministic free seams of lengths \(b_1,\ldots,b_r\ge0\), total \(m=rd+\sum b_a\), and \(d\asymp N\) for fixed r. For each column h=0,...,d−1 across these r ordered blocks, impose a partition π_h of the 2r underlying generator legs, specifying exact equality of their labels (no singleton), with all distinct classes required to have distinct values. This again uses the exterior i≠j within each actual block. The trace expansion writes each block as a sum of the chronological rank-one coordinate instrument \(P_{p_{d-1}}S\cdots P_{p_0}S\). With the same cyclic tensor trace identity as TRACE1911, the exact selected one-copy signed subtotal is
\[
 \operatorname{Tr}_{\mathcal R^{\otimes r}}
       \left[R_r B\,\Pi_{\pi_{d-1}}V\cdots\Pi_{\pi_0}V\right],      \tag{8}
\]
where \(R_r\) is the cyclic permutation of the r tensor factors in the orientation satisfying \(\operatorname{Tr}[R_r(A_r\otimes\cdots\otimes A_1)]=\operatorname{Tr}(A_r\cdots A_1)\). The norm-one tensor product B consists of the free seam powers of S in their corresponding factors (absorb each seam immediately after its block; if necessary choose the cyclic start at a seam). Expanding the column projectors checks the exact same label assignments and chronological matrix factors at each step. No cyclic permutation of the **generator endpoints** is substituted for the actual exterior permutations; the operator \(R_r\) just closes the original one-copy matrix-index cycle. The trace dimension prefactor in (8) is at most \(|\mathcal R|^r\le N^{2r}\) since its terminal factors have norm one.

This calendar is **open** across the columns h: its first step lands in \(\Pi_{\pi_0}\), and there are d−1 internal transitions; nothing is asserted about a switch between last and first columns through R_r,B. With k internal switches and J nonbalanced dates the same grouping of the k+1 runs gives B_count≥max(0,(J−2(k+1))/2) two-step factors. Thus (8) has absolute value at most \(N^{2r}q_N^k\rho_r^{B_{\rm count}}\). If every column is nonbalanced and constant, this gives \(\lfloor(d-1)/2\rfloor\) two-step factors. The binomial count of open calendars with k switches is \(M_r\binom{d-1}{k}(M_r-1)^k\). Because each actual one-copy label history in the selected fully collided columns has one exact calendar, the same disjoint union reasoning proves (6)–(7), replacing each m by d, the threshold by \(\lceil dN^{-\alpha/4}\rceil\), and the trace polynomial by \(N^{2r}\). The last short seam or uneven distances between prescribed equal-length blocks are allowed as above. These estimates apply on a fixed macroscopic clock band to polynomially many predetermined block/seam choices if their selected scores are summed with bounded total polynomial multiplicity; arbitrary unidentified overlapping unions are not covered. They give a genuine deletion of the unmarked trace's **specified static signed one-copy histories**, prior to any weighted canonical summation, but leave the completely unrestricted static trace, all remaining singleton-containing histories and low-switch mostly-balanced calendars open.

**Dependencies.** Exact static exterior and full signed-trace pin equivalence TRACE1450/1451, actual row/column error and positivity TRACE1452, uniform native pmax and one-step stochastic singular gap TRACE1366/1363, and the reviewed companion same-sign static gap. The latter is necessary in §4 for same-sign classes of size two; all partition-switch and higher-multiplicity results of §§2–3 and their one-transition consequences need only the exact finite isometry and row/column correction. No new external theorem or probability ensemble enters this result.
