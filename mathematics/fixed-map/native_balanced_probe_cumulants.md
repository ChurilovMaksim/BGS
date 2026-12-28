# Native balanced phase-probe chaos: all connected local cumulants evaluated, uniform distributional tightness, and the precise disconnected obstruction

**Registry:** BGS-TRACE-1903. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Prospective new result on the actual literal map \(U_N\)** at fixed \(\tau=10^{-80}\), zero characteristic (in particular the \(41^n\) tower). It evaluates every fixed-order *origin average of conditional connected cumulants* of two centered physical probes to an explicit universal value, proves a uniform actual local signed-field tightness and identifies exactly which positive count moment UI is equivalent to which probe moment UI. It does NOT prove uniform integrability of the unweighted native counts or its second moment, and does NOT prove the full weak Sine₂ law or canonical energy. The distinction between conditional cumulants (state phases at a fixed common origin) and cumulants of the full random-origin experiment is fundamental.

Let \(L=\lfloor c\log N\rfloor\) be the actual native short clock in TRACE-433, coordinate-state bridge and plane-comb proof. We use its exact propagation estimate \(\max_{x,y,1\le |m|\le L}|(U_N^m)_{xy}|\le N^{-\eta}\), hence the uniform coordinate spectral arc cap \(C/L\) on unfolded widths \(N/L\), and the all-start positive Fejér bound (already reviewed in the annular probe result). Fix the physical position coordinates. Prepare two independent random phase vectors \(\xi,\widetilde\xi\) of iid uniform complex unit entries, with normalized states \(e=\xi/\sqrt N,\widetilde e=\widetilde\xi/\sqrt N\). For any actual eigenbasis \(u_j\) let \(Y_j=|\langle u_j,\xi\rangle|^2,\widetilde Y_j=|\langle u_j,\widetilde\xi\rangle|^2\). The common uniform origin \(T\in[0,N)\) is independently chosen once; there is no state-dependent choice of origin, and no spectral perturbation of \(U_N\).

For a real bounded compactly supported test \(h\) (bounded steps allowed with fixed endpoint convention), periodize it for large \(N\) and put \(H_T=h(X_N-T)(U_N)\) in the sense of ordinary finite functional calculus: its eigenvalues are \(h(x_j-T)\). Define the **balanced physical probe**
\[
 X_T(h)=\xi^* H_T\xi-\widetilde\xi^*H_T\widetilde\xi
       =\sum_j (Y_j-\widetilde Y_j)h(x_j-T).
\]
Here and below local point sums extend periodically; for repeated eigenvalues spectral projection masses give the same quadratic form irrespective of eigenbasis. The diagonal terms of \(H_T\) cancel *exactly* in this observable, because the two coordinate samples have identical entry moduli; neither centered raw trace nor unknown diagonal mean is hidden in it. The canonical signed contrast defines a real signed local random measure via its test values.

## 1. General finite connected cumulant theorem with repeated-vertex wire bounds

For an arbitrary finite Hermitian matrix \(H\), set \(Q_H=\xi^*H\xi\), \(\Lambda=\|H\|\), \(d_x=(H^2)_{xx}\), \(d_*=\max_x d_x\), and \(h_*=\max_x|H_{xx}|\). Write \(\kappa_k(\cdot)\) for ordinary classical cumulants in the randomness of \(\xi\), keeping H fixed. At \(k=1\) expectation is \(\operatorname{Tr}H\) and at \(k=2\),
\[
 \kappa_2(Q_H)=\operatorname{Tr}H^2-\sum_x H_{xx}^2.         \tag{1}
\]
For \(k\ge3\), uniformly in dimension, the Gaussian (complex iid standard) cumulant of this quadratic form is \((k-1)!\operatorname{Tr}H^k\). The Steinhaus cumulant error satisfies
\[
 \begin{split}
 \left|\kappa_3(Q_H)-2\operatorname{Tr}H^3\right|
     &\le C_3 h_*\operatorname{Tr}H^2,\\
 \left|\kappa_k(Q_H)-(k-1)!\operatorname{Tr}H^k\right|
     &\le C_k\big(\Lambda^{k-4} d_*+\Lambda^{k-3}h_*\big)
                         \operatorname{Tr}H^2,\qquad k\ge4 .        \tag{2}
 \end{split}
\]
If H is zero then all terms vanish; at \(k=4\) the exponent zero is interpreted in the usual constant sense. This is a signed graph estimate on genuinely connected quadratic-form contractions. Taking absolute values of every edge product, or treating distinct coordinate equalities as independent, would generally not prove (2).

**Connected graph expansion.** Expand the cumulant of \(k\) copies of \(\sum_{a,b}H_{ab}\bar\xi_a\xi_b\). For clarity about the connected/product rule, start with the mixed moment of any subset \(J\) of the \(k\) copies. Expand its \(2|J|\) amplitude factors by the ordinary moment-cumulant partition formula. Each block cumulant vanishes unless all its coordinate indices coincide (independence and vanishing mixed cumulants), and then vanishes unless it has an equal number of ordinary and conjugated amplitudes (circular invariance and multilinearity). If that block has \(d\) factors of each sign, its coefficient is a scalar depending on \(d\) only, at most a fixed constant for fixed order \(k\). In particular the coefficient for \(d=1\) is one.

Associate to each surviving partition a directed graph: blocks are vertices, each factor \(H_{a_j b_j}\) gives a directed edge from its conjugate-amplitude vertex to its ordinary-amplitude vertex. Every vertex has equal indegree and outdegree \(d\ge1\). Loops and multiple edges are allowed. Group all the expanded moment terms by the graph's connected components on the underlying unoriented graph, equivalently by the induced partition of the factor-copy indices \(J\). Each component contributes its own connected sum, and the coefficient/product factorizes over components. Thus these connected sums satisfy the ordinary moment-cumulant relation at the level of the original quadratic-form copies. Uniqueness of scalar moment-cumulant inversion proves that the cumulant is **exactly** the sum of connected graphs just described. This is the product-variable cumulant rule proved here rather than an assumption about factor independence. Distinct graph vertices are independently summed over all coordinates; no inequality of their coordinate labels is required by a cumulant partition.

When all amplitude blocks have \(d=1\), every vertex has indegree and outdegree one and a connected graph is a single directed \(k\)-cycle. There are exactly \((k-1)!\) such pair partitions (the single-cycle permutations of the labelled factors), each contributing \(\operatorname{Tr}H^k\). This is precisely the Gaussian cumulant, and every remaining graph has a repeated vertex of degree \(d\ge2\). At \(k=2\) the only additional partition is the single balanced size-four block, coefficient \(E|\xi|^4-2=-1\), giving (1).

**Exact signed graph contraction.** A finite directed balanced weakly connected multigraph has a directed Euler tour of all its edges: follow unused edges until a closed walk is completed by balance; splice remaining closed walks at visited vertices until all edges are exhausted, using connectivity. Thus the product with vertex-coordinate equalities can be written, using this cyclic tour of \(k\) edges, as
\[
 S_\pi(H)=\sum_{(x_C)}
   \operatorname{Tr}(P_{x_{C_1}}H P_{x_{C_2}}H\cdots P_{x_{C_k}}H),
 \qquad P_y=|y\rangle\langle y|.
\]
This is an exact reordering of scalar edge factors, not of noncommuting matrices in an existing operator product: the newly written cyclic trace expands to precisely the same scalar graph products because each \(P_y\) has rank one.

Choose a repeated vertex C and cut the Euler tour at one occurrence, numbered 1, fixing \(x_C=x\). The cut trace is the matrix element with external vectors both \(He_x\) and an internal product
\[
 \left\langle He_x,
     (P_{x_{C_2}}H\cdots P_{x_{C_{k-1}}}H P_{x_{C_k}})He_x
 \right\rangle .
\]
Thus external squared norm is \(d_x\); the internal product has exactly \(k-2\) occurrences of H. For \(2\le j<k\) normalize the wire operator \(A_{j,y}=P_yH/\Lambda\), and \(A_{k,y}=P_y\) at the rightmost position. The chronological application order in this product is RIGHT TO LEFT, from \(k\) to \(2\). Both completeness sums for \(A_{j,y}\) are contractions: the first is \(H^2/\Lambda^2\), the second for \(j<k\) is \(\operatorname{diag}(H^2)/\Lambda^2\). The singleton sum is \(H/\Lambda\) (or identity). Apply the exact ordered Kraus-wire register argument: at a first appearance store the class coordinate in an orthogonal register, with operator norm bounded by the square root of the first completeness sum; keep the controlled operators for middle appearances; at the last appearance erase the register coherently, with norm bounded by the square root of the second completeness sum. This proves contraction for the sum over every class other than the fixed one, even when occurrences interlace. Singleton sums insert their contractions. At a fixed C position with \(j<k\), the deterministic \(P_x H/\Lambda\) has norm \(\sqrt{d_x}/\Lambda\); at \(j=k\) it has norm at most one. A remaining non-C class occurring at least twice has its **last chronological** appearance at an index \(j<k\) (rightmost \(j=k\) is applied first), so its erasure norm is at most \(\sqrt{d_*}/\Lambda\). These are actual two-completeness wire inequalities, not absolute bounds over coordinate assignments.

For \(k\ge3\), the cut can always be chosen so that one additional occurrence of C is internal: with only two occurrences, at least one of the oriented separations is \(\le k-2\); with more occurrences this is automatic. This already gives the weaker bound \(\Lambda^{k-3}\sum_x d_x^{3/2}\).

For \(k\ge4\), improve it to the needed \(d_*\) factor as follows.

* If any other class occurs twice or more, the extra \(\sqrt{d_*}/\Lambda\) erasure factor just proved yields \(\Lambda^{k-4}\sqrt{d_*}\sum_x d_x^{3/2}\le\Lambda^{k-4}d_*\operatorname{Tr}H^2\).
* If C alone is repeated and has at least three occurrences, choose the cut with its preceding cyclic occurrence outside C whenever there is any other vertex. Such a transition exists along the connected cyclic tour. Then at least two of the remaining C positions are internal. If all vertices are C, there are \(k-2\ge2\) internal fixed positions anyway. In either case gain two \(\sqrt{d_x}/\Lambda\) factors and sum to at most \(\Lambda^{k-4}\sum_x d_x^2\le\Lambda^{k-4} d_*\operatorname{Tr}H^2\).
* If C alone is repeated and occurs exactly twice, all other vertices occur once. They sum to ordinary matrix products on the two excursions between its occurrences. The exact graph value is \(\sum_x (H^\ell)_{xx}(H^{k-\ell})_{xx}\), \(1\le\ell<k\). For any \(j\ge2\), \(|(H^j)_{xx}|\le\Lambda^{j-2}d_x\) by spectral calculus. If both excursions have length at least two the preceding \(d_*\)-bound follows; if one has length one the bound is \(\Lambda^{k-3}h_*\operatorname{Tr}H^2\).

At \(k=3\) the two possible repeated patterns have either excursions of lengths one and two, or a single vertex for all three loops. Both graph sums are at most \(h_*\operatorname{Tr}H^2\) in absolute value (in the latter case use \(\sum |H_{xx}|^3\le h_*\sum H_{xx}^2\)). This covers all exceptions. The graph count and their balanced block cumulant coefficients depend only on k, because the partition was of precisely \(2k\) amplitude occurrences, with no factor depending on N. Summing proves (2). In the actual application the order k is fixed; this is not a uniform high-order factorial-graph bound as k grows with N.

## 2. Actual native all connected local contrast cumulant means

For compact bounded fixed \(h\), the exact native coordinate arc estimate gives, uniformly in the common origin,
\[
 \|H_T\|\le\|h\|_\infty,\qquad
 h_*(T)\le C_h/L,\qquad d_*(T)\le C_h/L .
\]
Indeed \( |(H_T)_{xx}|\le\langle e_x,|H_T| e_x\rangle\) and \(d_x(T)\) is the same positive spectral average for \(h^2\); a fixed compact test support lies in a fixed number of native Fejér-controlled arcs. The exact origin mean of \(\operatorname{Tr}H_T^k\) is \(\int_\mathbb R h^k\), by Fubini, intensity one and no overlapping support periods for large \(N\). For \(\sum_x (H_T)_{xx}^2\), use \(h_*(T)\operatorname{Tr}|H_T|\). Thus (1)–(2) give an \(O_{h,k}(1/L)\) error after averaging T, at every fixed order. The independent contrast \(X_T\) has all odd conditional cumulants zero and all even conditional cumulants equal to twice those of \(Q_{H_T}\). Consequently
\[
 \boxed{
 \mathbb E_T\kappa_k(X_T(h)\mid T)=
 \begin{cases}
 0,& k\text{ odd},\\
 2(k-1)!\displaystyle\int_\mathbb R h(x)^k dx+O_{h,k}(1/L),
          &k\ge2\text{ even}.
 \end{cases}}                                                \tag{3}
\]
This is a genuine unconditional evaluation on the actual one-origin, two-prepared-state model, irrespective of native local clusters. It is not a distributional evaluation of the contrast: the cumulants here are conditional on T. Joint mixed conditional cumulant means of finitely many fixed real tests likewise converge to zero for odd total order, and \(2(k-1)!\int h_1\cdots h_k\) for even order, by scalar polarization of the symmetric cumulant forms (all finite positive/negative sums of the fixed tests have the same native arc bound). Exact Gaussian connected trace cycles reduce to that product because the spectral filters commute.

With annular filters \(h=P_{N,a}\) or the signed conjugate Poisson \(Q_{N,a}\), \(0<a\le1\), one has \(\Lambda\le C/a\), \(h_*\le C/(aL)\), \(d_*\le C/(a^2 L)\), and \(\mathbb E_T\operatorname{Tr}H_T^2\le C/a\). These estimates are the positive smoothing bounds of the preceding actual annular-probe theorem; for the signed kernel's diagonal first moment cap, summing its \(1/(a+|d|)\) tail over arcs of width \(N/L\) costs at most \(C\log(2+L)/N\), dominated by \(C/(aL)\). The \(k=2\) signed correction after T averaging is \(O(1/(aL))\) directly by the positive \(J_m\) Fejér window estimate (rather than an unnecessary \(\log N\) from absolute mass). Thus for every fixed \(k\ge2\) even,
\[
 \mathbb E_T\kappa_k(X_T(h)\mid T)
 =2(k-1)!\int_0^N h^k+O_k(1/(a^{k-1}L)).
\]
In particular for the real Poisson kernel, along ANY heights \(0<a_N\le1\) (even \(a_N\to0\) arbitrarily fast),
\[
 \lim_{N\to\infty}a_N^{k-1}\mathbb E_T\kappa_k(X_T(P_{N,a_N})\mid T)
 =2(k-1)!\,2^{-(k-1)}\binom{2k-2}{k-1} .
\]
Indeed in \(x=a_N u\) coordinates, \(a_N P_{N,a_N}(a_N u)\to2/(1+4\pi^2u^2)\), dominated by \(C/(1+u^2)\) on the expanding period; the elementary beta integral gives the displayed \(k\)-power integral. Odd cumulants remain exactly zero. The height uniformity here is for *scaled conditional cumulant averages* only: it is not the previous boundary comparison with an error on bounded nonlinear Laplace tests at arbitrary tiny heights.

## 3. Actual unconditional local tightness of a signed field; exact criterion for missing native count moments

Let \(\eta_N\) denote the signed contrast measure with weights \(Y_j-\widetilde Y_j\). For every fixed compactly supported complex h the exact iid phase contraction gives
\[
 \mathbb E_{T,\xi,\widetilde\xi}|\eta_N^T(h)|^2
   =2\mathbb E_T\left[\operatorname{Tr}(H_T H_T^*)-\sum_x|(H_T)_{xx}|^2\right]
   \le 2\int |h|^2 ,
\]
where the complex filter is simply its finite normal spectral functional calculus. By the native diagonal cap its difference from \(2\int |h|^2\) is \(O_h(1/L)\). Similarly the real covariance for two fixed real tests tends to \(2\int h_1 h_2\). This is an actual unconditional **positive second-moment bound and evaluation** in the local window, not a row-weighted eigenvector hypothesis. There is no hidden centering with unknown count, because the diagonal terms cancel exactly in the observed contrast.

In particular for every fixed smooth compact cutoff \(\chi\) and every \(s>1/2\), the laws of \(\chi\eta_N^T\) are tight in \(H^{-s}\) on a fixed circle containing the cutoff's support. To see it choose \(1/2<s_0<s\) and the orthonormal Fourier basis on that circle; tests \(h_m=\chi\overline e_m\) all have uniformly bounded squared Lebesgue norm, independently of frequency. The preceding inequality gives a uniform expectation of \(\|\chi\eta_N^T\|_{H^{-s_0}}^2\) by the convergent sum of \((1+m^2)^{-s_0}\). Markov and the compact spectral embedding \(H^{-s_0}\hookrightarrow H^{-s}\) give tightness. This is a signed-field assertion; it does not imply tightness of unbounded second moments of the original unweighted counts, nor even that the contrast's prelimit second moment is retained under every limit (see the counterexample below).

There is an exact bridge at every fixed bounded interval \(I\) to the moment-tail issue, rather than a presumption of it. Let \(K_T=C_I(X_N-T)\) and take \(H_T=E_{I,T}\), the orthogonal spectral projection for that translated interval; then \(H_T^2=H_T\), \(\Lambda\le1\), \(\operatorname{Tr}H_T=K_T\), and by the actual coordinate arc cap \(\max_x(H_T)_{xx}\le C_I/L\). Put \(X=X_T(1_I)\). The conditional variance \(v_T\) is exactly
\[
 v_T=2(K_T-\sum_x(H_T)_{xx}^2),\qquad (2-O_I(1/L))K_T\le v_T\le2K_T.
\]
At every fixed integer order \(r\ge2\), (1)–(2) uniformly bound each even conditional cumulant of \(X\) by \(C_r K_T\), odd orders zero. Thus from the conditional moment-cumulant formula, for any fixed \(p\ge1\) (first integer p, then Hölder for the other exponents),
\[
 \mathbb E_{\xi,\widetilde \xi}(|X|^{2p}\mid T)\le C_p K_T^p .
\]
Indeed for \(K_T\ge1\) a partition into nonsingleton blocks has at most p blocks at total order \(2p\); if \(K_T=0\) the variable is exactly zero. In the converse direction for all large N, \(v_T\ge K_T\), and the conditional fourth moment is at most \(C K_T^2\) on \(K_T\ge1\). Elementary Paley–Zygmund (or Cauchy–Schwarz on the event \(X^2\ge v_T/2\)) gives a fixed \(c_0>0\) such that
\[
 \Pr_{\xi,\widetilde \xi}(X^2\ge K_T/2\mid T)\ge c_0
 \quad\text{whenever }K_T\ge1 .
\]
It follows unconditionally for the actual native family that for every fixed \(p\ge1\),
\[
 \boxed{\quad K_T^p\ \text{uniformly integrable}
 \quad\Longleftrightarrow\quad |X_T(1_I)|^{2p}\ \text{uniformly integrable}. \quad}       \tag{4}
\]
For the right-to-left implication, on \(K_T>A\) the conditional event just displayed contributes at least \(c_0(K_T/2)^p\) to the \(|X|^{2p}\) tail above \((A/2)^p\). For the reverse implication first split according to \(K_T>A\), using the conditional \(2p\)-moment bound there; on \(K_T\le A\) the conditional \(4p\)-moment bound controls arbitrary high \(|X|^{2p}\) tails, then send \(A\to\infty\). The same inequalities imply equivalence of uniform boundedness of these moments. This criterion does not establish either side.

A concrete evaluated/disconnected decomposition at the next order is
\[
 \mathbb E X_T(1_I)^4
  =12\,\mathbb E_T K_T^2+12\,\mathbb E_T K_T
       +O_I(L^{-1}\mathbb E_T(K_T^2+K_T)).
\]
Indeed the **conditional** fourth cumulant is \(12K_T+O_I(K_T/L)\) by (2), and conditional fourth moment adds \(3 v_T^2\). We know \(\mathbb E_TK_T=|I|\) exactly; \(\mathbb E_TK_T^2\) is the important missing positive unweighted pair quantity. This exposes where disconnected conditioned moments matter, even if all the connected estimates are proved. The contrast variance tends exactly to \(2|I|\); if a weak subsequential contrast law is proved to attain that full second moment, then (4) guarantees native count first-moment UI on this window. A fourth contrast moment/output UI bound would be a direct test of the actual positive pair criterion. Neither is silently assumed.

Finally, with the same two independent Gaussian state vectors in place of Steinhaus, conditional characteristic factors over independent spectral Gaussian components, giving \(\mathbb E_{g,\widetilde g}e^{iX_T(h)}=\det(I+H_T^2)^{-1}\). The annular signed quadratic comparison of the preceding native theorem (or its fourth-order Taylor proof) for the two independent preparations gives an \(o(1)\) origin-averaged error for every fixed compact h, since the actual \(\mathbb E_T\sum_x[(H_T)_{xx}^2+((H_T^2)_{xx})^2]\) is \(O_h(1/L)\). Therefore the contrast characteristic is another direct readout of the unweighted native local Laplace test \(f=\log(1+h^2)\). Any compact nonnegative continuous f has a compact real \(h=\sqrt{e^f-1}\). This readout has genuinely zero conditional mean at every origin and an actual uniform second-moment estimate; nevertheless weak distributional convergence of that signed chaos is still unknown.

## 4. Explicit nonnative control: every connected contrast mean is identical but full local laws differ

The following two simple-spectrum deterministic comparison sequences on \(N=41^n\) obey the same kind of **power-small short-time coordinate flatness assumed in the native input above** and normalized short trace suppression, but have different unweighted weak limits. Hence no inference from the complete evaluated connected contrast means alone can solve the native law, even with these dynamical bounds. They are NOT the fixed map.

Let \(p=41\) and \(M=p^k\mid N\). The polynomial \(\sigma_M(j)=j+p j^2\bmod M\) permutes \(\mathbb Z/M\): equality of two values forces \((j-j')(1+p(j+j'))=0\bmod M\), with second factor a unit. Define a unitary diagonal in the \(N\)-point Fourier coordinate basis with eigenvalues \(e_M(\sigma_M(j\bmod M))\), \(0\le j<N\). For \(M=N\) its spectrum is precisely the unit clock. For \(M=p^{\lfloor n/2\rfloor}\), each of the M regular teeth has exactly \(N/M\) copies. In the clustered case make the copies distinct by deterministic different angle shifts of absolute size at most \(N^{-10}\), leaving all teeth separated. The shifts in unfolded units are \(o(1)\).

Before splitting, the \(m\)-step entries vanish unless the coordinate difference is divisible by \(N/M\) (sum over the repeated Fourier residue). On those differences the entry is the normalized complete quadratic Gauss sum modulo M with leading coefficient \(p m\) and a linear coefficient depending on the difference. Squaring absolute value and expanding by differences shows its modulus is at most \(\sqrt{\gcd(2pm,M)/M}=\sqrt{\gcd(pm,M)/M}\): the inner linear geometric sum vanishes except when \(2pm\) times the difference is zero. For \(1\le|m|\le c\log N\), this is \(O(\sqrt{\log N/M})\), power-small in both constructions. The splitting perturbs every such entry by at most \(|m|N^{-10}\) by the telescoping spectral bound. Unsplit normalized traces vanish for these short nonzero m because all M roots have equal multiplicity, and splitting changes them by at most the same quantity.

Thus the complete connected probe evaluations (3), the exact contrast covariance and the signed local tightness hold for both comparison sequences. For \(M=N\) the unweighted process is the uniformly translated unit lattice forever. For \(M\ll N\) it is empty in every fixed compact window with probability \(1-o(1)\): the M clusters have spacing \(N/M\to\infty\), and the union of origins whose fixed window meets a cluster has measure \(O(M/N)\) under the uniform origin. This second sequence has weak empty limit and fails count first-moment UI because the local mean stays fixed by intensity; by (4) the contrast squares also lose UI. Its contrast field weak limit is zero despite its positive prelimit variance and all the connected conditional cumulant means being the same. In the regular clock case, contrast second moments remain uniformly integrable (local counts bounded), and very small nonnegative compact Laplace tests have nontrivial limits. This proves the claimed separation without any statistical assumption on the auxiliary coordinate basis.

**Scope and open target.** The new all-order calculation uses elementary connected partitions, finite balanced Euler tours and the coherent register inequalities for the genuinely ordered coordinate matrix products, with explicit improvement from repeated classes. It quantitatively evaluates connected probe noise for the literal matrix through actual positive logarithmic propagation and exact intensity. It says nothing about deleting arbitrary non-Gaussian *unweighted* periodic-root graph contributions; those are not the same partitions. Fourth-wave native marked-root network cancellations can be applied only to their corresponding exact marked trace sectors, not to the remaining unmarked products between conditioned noise cumulants. The full actual unweighted Laplace limit and the native positive microscopic pair bound remain open.
