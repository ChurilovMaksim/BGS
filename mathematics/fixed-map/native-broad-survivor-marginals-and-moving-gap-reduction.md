# Actual broad monitored tensor survivor marginals and reduction of all moving two-copy gaps to the zero-centered gap

**Registry:** BGS-TRACE-1806. Scoped proof with independent mathematical review; finite controls and Lean kernels are separate; mandatory exact-head checks remain pending.

**Fixed physical coupling and conditional boundary.** Fixed physical tau=10^-80, N=41^n, actual literal map and genuine physical Weyl total-label masks. Part A is unconditional for degree two and any fixed balanced degree with the analogous fixed small hard total aperture. Part B is conditional for degree two: a polylogarithmic zero-centered hard monitored half-gap on the full permutation complement suffices for every moving total mask in the full-cover transfer. The latter zero-centered gap is NOT proved here. No literal fixed characteristic trace or BGS law follows from conditional Haar mixing.

## 1. Exact setup and common weighted trajectory input

Use actual conventions of TRACE1317, TRACE1613 §§1–3, TRACE1700 §§1–3, and TRACE1603 §3. Physical U=U_N, Q_r=Ad(U^{\otimes r}) on matrices End(H^{\otimes r}), H=C^N, with normalized HS inner product N^{-r}Tr; equivalently the ordinary unit vector space H^{\otimes r}\otimes\bar H^{\otimes r} with vectorization divided by N^{r/2}. Let R_l=Ad(W_l(0)^{\otimes r}) be the genuine physical holonomy action, with the exact covariant winding relation. Put G={k: max(|k_1+k_2/\sqrt2|,|k_1-k_2/\sqrt2|)≤2048 tau N} for r=2. For any fixed other r take the fixed small broad aperture containing the ordinary-to-conjugacy buffer (e.g. radius 1024r tau N, under the small-radius margins of the layer-cake theorem). All statements below are for fixed r with this strict buffer; constants can depend on r and the literal map. In particular no hidden degree uniformity is asserted.

Let c_t=T^t c_0 modulo N for any real initial center and y_t=J c_t/N in the torus, with J and L=JTJ^{-1} as TRACE1700. P_{c_t} projects onto the entire physical total-label subspaces admitting a representative in c_t+G. No fractional Weyl shift is used. In Part A one may take any orthogonal subprojection P'_t≤P_{c_t} (not necessarily a reducing subprojection). The true trajectory is F_0∈ran P'_0, ||F_0||=1, F_{t+1}=P'_{t+1}Q_r F_t, e_t=Q_rF_t−F_{t+1}. Exact loss D=Σ_{t=0}^{m−1}||e_t||²=1−||F_m||²≤1. For negative lags use Q_r^{-1}F_{s+1}−F_s=−Q_r^{-1}e_s; hence for both signs with t,t+j∈[0,m]

\[
 \|Q_r^jF_t-F_{t+j}\|^2
 \le |j|\sum_{s=\min(t,t+j)}^{\max(t,t+j)-1}\|e_s\|^2 .\tag{1}
\]

Write \(u_h(Z)=\sum_{a=1}^r h(z_a)-\sum_{a=1}^r h(z'_a)\) in the native conjugacy coordinates of the physical product coherent frame. At r=2 TRACE1317 gives exactly the four-endpoint ordinary-to-nonlinear cutoff separation: smooth b=0 on an enlarged fixed small hard total aperture composed with h, b=1 outside r4 within the centered-lift uniqueness threshold; B(y) the symmetric genuine holonomy Fourier cutoff with phases e(−l·y). Its uniform translated versions follow as TRACE1613: the ordinary total multiplier c(u−y) equals one on the translated hard total set; uniform closeness h−id gives the same positive support margin for every y. All Fourier coefficient absolute weighted sums and Hölder mollifications unchanged under translation in the value. Thus for fixed small comparison lag J_0=ceil(C_J loglog(3N)) and all real center tracks, since y_{t+j}=L^j y_t exactly on the torus, the actual transported B_{t,j}=Q_r^{-j}B(y_{t+j})Q_r^j satisfies

\[
\begin{split}
\|B(y_t)P_{c_t}\|&\le CN^{-\gamma},\\
\|B_{t,j}^2-\mathcal A_N(b(L^j(u_h-y_t))^2)\|&\le CN^{-\gamma},
\qquad |j|\le J_0 .
\end{split}\tag{2}
\]

Here \(\mathcal A_N\) is the positive/unital product coherent anti-Wick quantization and γ>0 fixed after absorbing polylog frequency/derivative growth inside the established subcritical scalar comparison. The four-endpoint statement is the original source of the one-copy specialization; fixed higher r follows by a fixed tensor telescope/product symbol estimates, with the stated margin. For each fixed winding \(l\), \(R_l=\mathcal A_N(e(l\cdot u_h))+O_{\rm op}(N^{-\gamma})\) by the same fixed tensor telescope. We only use the fixed finite winding set \(\mathcal L=\{(7,0),(0,1),(1,0)\}\). Incoming conjugate factors and orientation use the common native sign; exact covariance gives the translated center phase as displayed, not a phase redefinition of Q_r.

The elementary geometrically weighted first exit (TRACE1700(1)) is pointwise on the actual torus: for each fixed l,

\[
 |e(l\cdot v)-1|^2\le C_l\left[\lambda^{-2J_0}
 +\sum_{|j|\le J_0}\lambda^{-2|j|}b(L^jv)^2\right].\tag{3}
\]

If first exit from the r4 ball in either sign is at absolute time k, all earlier centered lifts track linearly in both directions. The two endpoints bound |v|≤Cλ^{-(k−1)} when k≥2, and b=1 at the exit; k=0,1 bounded trivially. Without exit |v|≤Cλ^{-J_0}. Weighted positivity transfers (3): exact squared phased defect is 2I−\barα R_l−α R_l^*, α=e(l·y_t). Apply (2), and then (1) at each lag since B(y_{t+j})F_{t+j}=O(N^-γ). For η=λ^{-2J_0}+N^-γ (reduce γ when necessary), \(D_t=\sum_{l\in\mathcal L}\|(R_l-e(l\cdot y_t))F_t\|^2\), every interior t satisfies

\[
 D_t\le C(\eta+D),\qquad
 \sum_{J_0\le t\le m-J_0}D_t\le C(m\eta+D).\tag{4}
\]

Indeed each step error enters at most |j| intervals in summed time; Σ_j λ^{-2|j|}j²<∞. All cutoff errors are weighted before summing, so no J_0³ term. This holds on any subinterval with its local squared loss instead of D, using original normalization ≤1. For polylogarithmic target clocks η can be made smaller than any prescribed inverse power of log N by increasing fixed C_J; no polynomial growing winding assumption in (2).

We record a useful time-Fourier lemma. Suppose G_t lies in a fixed reducing subspace for a unitary Q' and fixed unitary R'_l, ||G_t||≤1, and all vectors in this common reducing subspace satisfy the phase-uniform joint inequality

\[
\|(Q'-\zeta I)Y\|+\sum_{l\in\{(7,0),(0,1)\}}\|(R'_l-I)Y\|
 \ge g_N\|Y\|,\qquad |\zeta|=1 .
\]

For m≥8J_0 and a smooth real taper f(t/m) supported in (1/4,3/4), equal one on [1/3,2/3], let Y_ζ=Σ_t f(t/m)ζ^{-t}G_t. Parseval under Haar probability on the unit circle, and exact reindexing of (Q'−ζ)Y_ζ, give

\[
\begin{split}
 \sum_{m/3\le t\le2m/3}\|G_t\|^2
 \le Cg_N^{-2}\Bigg[&
 \sum_t\|Q'G_t-G_{t+1}\|^2\\
 &+\sum_{J_0\le t\le m-J_0}\sum_l\|(R'_l-I)G_t\|^2
 +m^{-1}\Bigg].
\end{split}\tag{5}
\]

The m^-1 term is Σ|f((t−1)/m)−f(t/m)|²||G_t||², endpoint taper zero. This uses true signed unitary propagation, not inverse compression. Taper shifted or shrunk by a fixed fraction gives same constant-factor bounds.

## 2. Part A: unconditional one-leg flatness of actual surviving trajectories

Let ρ_{t,j} be any one-leg reduced density of the **unnormalized** pure vector corresponding to F_t, so p_t=Tr ρ_{t,j}=||F_t||²≤1. This includes each outgoing and conjugate incoming leg separately. Write F_t as an ordinary rectangular matrix A_t from the remaining legs to the chosen leg, in orthonormal tensor bases; ||A_t||_{HS}=||F_t|| exactly and ρ=A_t A_t^*. For any two rectangular matrices of the same size,

\[
 \|(AA^*)^{1/2}-(BB^*)^{1/2}\|_{\rm HS}
 \le\sqrt2\|A-B\|_{\rm HS}.\tag{6}
\]

For proof form selfadjoint dilations [[0,A],[A*,0]], whose absolute values are diag((AA*)^{1/2},(A*A)^{1/2}); the absolute map on selfadjoint matrices is HS 1-Lipschitz by summing | |a_i|−|b_j| |² ≤|a_i−b_j|² against squared overlaps of their orthonormal eigenbases. Dilation difference squared HS norm is exactly 2||A−B||². No factor from the remaining Hilbert dimension. Under a product unitary U_1⊗U_rest the reshaped A is U_1 A U_rest^T, so sqrt(ρ) transforms by Ad(U_1); any global scalar phase cancels. For an incoming conjugate leg use \bar U and \overline{W_l}, whose one-copy gap is the complex conjugate of the original.

Put G_t=√ρ_{t,j}−Tr(√ρ_{t,j})I/N in ordinary one-leg HS. Traceless projection commutes with the physical one-copy adjoint and all anchors. Consequently (6) gives

\[
\begin{split}
 \|Q_1G_t-G_{t+1}\|&\le\sqrt2\|e_t\|,\\
 \|(R_l^{(1)}-I)G_t\|&\le\sqrt2\|(R_l-e(l\cdot y_t))F_t\|.
\end{split}\tag{7}
\]

For m≥8J_0, apply (5) with TRACE1551 phase-uniform one-copy joint lower gap g_N=c/log N, and (4). Then Σ central ||G_t||²≤C log²N(D+mη+m^-1). For positive ρ of mass p, set s=Tr√ρ/√(Np)∈[0,1] if p>0; orthogonal scalar projection gives ||G||²=p(1−s²). Meanwhile ||√ρ−√(p/N)I||²=2p(1−s)≤2||G||²; by trace-norm ideal Hölder, ||ρ−pI/N||_1≤2√{2p}||G|| (the p=0 case is immediate). Hence, for each leg, uniformly all real tracks and allowed submasks,

\[
 \frac1m\sum_{m/3\le t\le2m/3}\|\rho_{t,j}-p_tI/N\|_1^2
 \le C\log^2N\left(D/m+m^{-2}+\eta\right).\tag{8}
\]

If endpoint survival ||F_m||≥a>0, normalized marginals at central dates obey the same bound up to a^-4. In particular for m/log²N→∞ and C_J large, they are asymptotically uniform at all but o(m) central dates in empirical probability. This is an actual singular-trajectory criterion; no approximation by transfer eigenvectors, large-winding frame or one-copy assumption on the initial reduced state. For arbitrary adaptive rank k_N one-leg projections E_{t,j}, their squared vector masses are bounded by p_t k_N/N plus trace deficiency, and thus their central average is ≤ k_N/N+C logN sqrt(D/m+m^-2+η). In particular if k_N=o(N), under the preceding long-clock condition and sufficiently large fixed C_J this average is negligible for prescribed low-rank exception sets (including actual spectral rows), not just fixed coherent centers. It does NOT force pairwise marginal product structure or individual matching of phases; the genuine nonpaired classical joining in TRACE1293 and actual dense near-charge flat-marginal vectors in the earlier dense near-zero charge theorem remain serious obstacles.

A useful local strengthening: given fixed 0<a≤1 and ε>0, a central date t with p_t≥a² and normalized one-leg trace deficiency ≥ε costs ≥c_{a,ε}/log N squared loss in its padded length M=2ceil(A_{a,ε}log N) window, whenever the window fits. Indeed ||G_t||≥a² ε/(2√2) by the preceding conversion. From (7), | ||G_i||−||G_t|| |≤√(2M D_window), for any i in the window by summed norm transport. If D_window≤c/logN, choose A large for the taper error and c small to make the variation less than half that lower bound and contradict (5),(4). Local normalization ≤1 suffices. Greedy disjoint windows then show at most O_{a,ε}(log²N) such anomalous dates on any surviving trajectory with D≤1, including O(log N) discarded near endpoints. This stronger count for fixed ε does not estimate quantum mass on exceptional multi-leg correlated centers.

## 3. Part B prerequisite: a physical zero-centered gap gives a phase-uniform collective joint gap

Now fix r=2, actual hard G as above. Write Π for the orthogonal Haar projection onto span{I,Swap} in End(H⊗H); it is exactly all group invariants. P_c commutes Π because both I and Swap have total Weyl label zero, so it retains or removes their entire range. Q_2,R_l fix Π pointwise and preserve its complement. Assume in addition to the already proved inputs that for a positive integer t_0≤(log N)^K (fixed K),

\[
 \left\|(P_0Q_2P_0)^{t_0}\big|_{\operatorname{ran}P_0\cap\Pi^\perp}\right\|
 \le\tfrac12.\tag{9}
\]

This is the outstanding zero-centered degree-2 monitored gap. To distinguish the time scale from the cat matrix T, put T_*=max(t_0,ceil(log N)). We derive a phase-uniform gap c/T_* for all Y∈Π^⊥ with fixed anchors (7,0),(0,1), by extending the already proved TRACE1296 one-copy argument. For unit Y and phase ζ put r0=||(Q_2−ζ)Y||, e_l=||(R_l−I)Y||. Exact indexed covariance gives e_{Bl}≤e_l+2r0 (or inverse if that native covariance convention used; take the same source convention B l_2=(2,3)). The windings l_1=(7,0), l_2=(0,1), B l_2=(2,3) generate Z², since (1,0)=(7,0)−3(2,3)+9(0,1). Fixed-winding subcritical multiplication and inverse operator estimates, lifted to the fixed collective tensor by unitary telescope, imply for every finite H

\[
 \max_{\|l\|_\infty\le H}e_l\le C_H(r_0+e_{l_1}+e_{l_2})
 +O_H(N^{-\kappa}),\qquad \kappa>0.\tag{10}
\]

Uniform fixed-winding coherent character comparison and real deficit identity show that the Husimi mass of Y outside any chosen fixed sufficiently small nonlinear total aperture |u_h|≤δ_0 is at most C_δ[(r0+e_{l1}+e_{l2})²+N^-κ'] with κ'>0: average nonnegative sum-one coefficients of the product Fejér polynomial height one at zero, whose deficit has fixed lower bound outside δ_0. Choose δ_0 small compared with the literal radius. The known near-identity structural conjugacy bound (e.g. <26 tau in adapted norm, with the source fixed coordinate rotation) ensures for four endpoints their physical signed total J/N times total ordinary label lies within a strictly smaller fixed subaperture than G (four errors ≤104 tau before fixed norm conversion, well inside 2048 tau eigen-coordinate bounds). No use of differentiability of h or its inverse at individual points.

Here is the exact positive convolution which turns this into a physical total-label bound, even for an entangled Y. Expand in orthonormal product Weyls Y=Σ_{v_1,v_2} a_{v_1,v_2} W_{v_1}⊗W_{v_2}, Σ|a|²=1. In product coherent frame take the two ordinary pair differences d_i=w_i−w_i' in the precise physical rotation convention of TRACE1296(its one-copy Husimi convolution). The event on the ordinary signed total D=d_1+d_2 is invariant under **independent simultaneous translations of both endpoints of each pair**, not just one common translation of all four. Exact finite Weyl covariance multiplies each pair coefficient by its own character of v_i and any common scalar disappears. Sum over the N² common translates for each pair independently, killing precisely all v_i≠v_i' cross terms by finite character orthogonality. The surviving probability of (d_1,d_2) is exactly

\[
 \sum_{v_1,v_2}|a_{v_1,v_2}|^2\pi_{d_1-v_1}\pi_{d_2-v_2},
 \qquad \pi_b=N^{-1}|\langle\psi_0,W_b\psi_0\rangle|^2,
 \qquad\sum_b\pi_b=1.\tag{11}
\]

This is just the independent summation of the exact one-copy coherent covariance identity for arbitrary tensor coefficients; it does not assume the state is product. Each centered ambiguity has squared moment O(N) from the discrete Gaussian Parseval estimate. Thus combined ambiguity sum has centered squared moment O(N) by cyclic triangle and Cauchy–Schwarz. If ordinary total v_1+v_2 lies outside G, a Husimi sample D in the strictly smaller physical subaperture must pay centered ambiguity distance c tau N. By Chebyshev its probability is O(tau^-2 N^-1), hence eventually ≤1/2. With the preceding positive Husimi estimate this gives

\[
 \|(I-P_0)Y\|^2\le C[(r_0+e_{l_1}+e_{l_2})^2+N^{-\kappa''}].\tag{12}
\]

All coordinates here are ordinary total residues and fixed real-lift chart of G; no fractional quantum Weyl translation. Wrap differences use the true cyclic triangle. This is exactly the total marginal convolution, not independent leg support control.

On Π^⊥, A_0=P_0 Q_2 P_0 contractive and (9) holds. Exact approximate eigenrelation (A_0−ζ)P_0Y=P_0(Q_2−ζ)Y−P_0Q_2(I−P_0)Y. Unit phase telescope gives (1/2)||P_0Y||≤t_0(r0+||(I−P_0)Y||). If ||P_0Y||<1/2, (12) already demands fixed positive defect; otherwise combine to get defect \(\ge c/t_0-CN^{-\kappa''/2}\ge c'/T_*\) eventually, because t_0 polylog. Thus conditional phase-uniform collective inequality

\[
 \|(Q_2-\zeta)Y\|+\sum_{l\in\{l_1,l_2\}}\|(R_l-I)Y\|
 \ge (c/T_*)\|Y\|,\qquad Y\in\Pi^\perp,\quad |\zeta|=1.\tag{13}
\]

No approximate Floquet eigenphase separation required; joint gap is conditional on actual zero-centered monitored loss, not inferred from exact holonomy group irreducibility. The use of (9) is noncircular and only zero center.

## 4. Remove moving phases at arbitrary offsets without requiring a unitary polar matching between Sym/Alt

For actual moving hard mask trajectory F_t with norm≥1/2 throughout a window, form Y_t=(I−Π)|F_t| and Z_t=(I−Π)|F_t^*| as matrices on H⊗H in normalized HS. The square/rectangular absolute-value estimate (6) and exact collective covariance show these inherit unphased fixed-anchor defects and true temporal one-step residual, bounded by √2 times phased F_t defects and e_t. Haar projection is contractive, preserves the real positive cone (Haar average), commutes with Q_2,R_l. By (13),(5),(4), in a padded window of M steps,

\[
 \frac1M\sum_{M/3\le i\le2M/3}(\|Y_i\|^2+\|Z_i\|^2)
 \le CT_*^2(\eta+D_{\rm window}/M+M^{-2}).\tag{14}
\]

Also | ||Y_i||−||Y_t|| | and same for Z ≤√(2M D_window) by (6) and norm transport.

We prove an exact informative-date test without assuming the two absolute-value block eigenvalues match. Put P_±=(I±Swap)/2, D_±=N(N±1)/2. ΠB is of the form a_+P_+ +a_-P_- for positive B, a_±=Tr(P_±B)/D_±≥0, because it is the Hilbert-space orthogonal projection (equivalently Haar conditional expectation). Let V_l=W_l⊗W_l and m_l(N)=tr_N W_l. The normalized traces of V_l on each actual Sym/Alt space are

\[
\begin{split}
 \operatorname{tr}_{D_\pm}(V_lP_\pm)
 &=\frac{(\operatorname{Tr}W_l)^2\pm\operatorname{Tr}(W_l^2)}{N(N\pm1)}\\
 &=m_l(N)^2+O(N^{-1}).
\end{split}\tag{15}
\]

This follows from Tr((A⊗A)Swap)=Tr A² and ||W_l||≤1; uniform error for all unitary W_l. In the exact source TRACE1613(2), both basis l=e_1,e_2 have |m_l(N)|≥b_*>0 for all sufficiently large N. Same scalar gauge in m_l² and (15); no branch choices. For positive B=|F_t|, normalized trace-norm product inequality gives

\[
 \|B^2-(\Pi B)^2\|_{1,n}
 \le(\|B\|_2+\|\Pi B\|_2)\|B-\Pi B\|_2\le2\|Y_t\|_2.
\]

Thus |tr_{N²}(V_l B²)−m_l(N)²||F_t||²|≤C||Y_t||+O(N^-1), with identical bound for B=|F_t^*| using Z. Indeed the block scalar square uses (15) and its mass differs from ||F_t||² only by ||Y_t||²; this can also be bounded by preceding trace-norm inequality. The actual phase defect E_l=V_l F_t V_l^*−αF_t, α=e(l·y_t), gives the exact trace identity and bound

\[
\begin{split}
 &\left|\operatorname{tr}_{N^2}(V_lF_tF_t^*)
 -\alpha\operatorname{tr}_{N^2}(V_lF_t^*F_t)\right|\\
 &=\left|\operatorname{tr}_{N^2}((V_lF_t-\alpha F_tV_l)F_t^*)\right|
 \le\|E_l\|_2\|F_t\|_2 .
\end{split}\tag{16}
\]

Therefore |1−α| |m_l(N)|²||F_t||²≤C(||Y_t||+||Z_t||+||E_l||+N^-1). Fix ε0>0 sufficiently small for consecutive centered lifts in its ball to have the no-wrap recurrence. At any informative y_t (distance≥ε0), some basis l has |1−α|≥c_ε0>0. With survival ||F_t||≥1/2, this forces

\[
 \|Y_t\|^2+\|Z_t\|^2+D_t\ge c_*>0.\tag{17}
\]

No full-rank polar extension between invariant blocks required; (16) works even if X maps one block into the other, or if the block singular values differ. In particular no inference just from phase of an inner product.

Choose M=2ceil(A T_*), J_0 as before large enough that T_*²η→0 under t_0 polylog, so J_0≪M. At an informative midpoint, if D_window≤c_0/T_* and the endpoint norm is at least1/2 for unit input, then (14), norm variation and local (4) make left (17) arbitrarily small: first choose A sufficiently large to bound T_*²/M², then c_0 small to bound T_*²D_window/M and M D_window; N large absorbs T_*²η and η. Contradiction. Endpoint norm<1/2 loses at least 3/4 already. Thus each padded informative window loses a fraction at least c/T_* of its initial squared norm, by homogeneity.

To treat all centers **on the complement of Π**, divide into superwindows of 3M edges. If central M has an informative date, insert the padded window, all other factors contractions. If no informative date, centered lifts track exactly in their small balls throughout central M; in its middle half centers have norm≤Cλ^{-M/4+O(1)} by the two-ended eigenframe estimate. If the moving masks are the whole total-subspace projections P_c (or reducing subprojections commuting with Π), then Π^⊥ is preserved. Use F_t itself, already complementary, in (13),(5); unphased anchor defect is bounded by 2D_t+C λ^{-M/2}. Smooth taper fully supported in that middle half and equal one on a fixed middle subinterval. Same choices of A and c_0 force mean ||F_i||²<c fixed, contradicting endpoint survival≥1/2 for sufficiently small total loss. Thus every length-3M superwindow loses a fraction c'/T_* of the initial squared norm on the entire complementary space. Multiplying contractions gives the conditional uniform all-center bound

\[
 \left\|P_{c_m}Q_2P_{c_{m-1}}\cdots Q_2P_{c_0}\big|_{\Pi^\perp}\right\|
 \le C\exp(-cm/T_*^2).\tag{18}
\]

with arbitrary real true cat-track initial center. Whole total masks have exact Π scalar-algebra lane: factor s_m=∏_{t=0}^m 1_{0 lies in c_t+G mod N} times Π. No mixing between this lane and complement. Nonzero N-torsion center cannot have s_m=1 beyond C log N by exact small-lift two-ended expansivity, since any nonzero N-grid point has torus distance≥1/N. The same holds for any nonzero returned real center if its entire period admitted zero, by repeating the small lifts indefinitely. For general arbitrary nonreducing submasks only Part A and the informative-window loss (not decomposition (18)) are asserted.

## 5. Conditional full-cover consequence at the actual fixed physical strength

The full-cover finite moving masks in the large-beta layer-cake theorem are exactly P_{G−T^t d}, each a whole physical total-label projection, with d∈(Z/N)^2. Their centers are true integer T-track starting −d. Under (9), take length C T_*² so (18)≤1/4, and increase it to exceed C log N as necessary. For each nonzero offset d the Π lane is exactly absent after this many steps by zero-label exclusion; for d=0 remove precisely Π as in the actual full-cover constant Haar projection. Therefore all translated moving-mask block norms on that true complementary full-cover space ≤1/4 uniformly. The exponential Taylor cutoff error of layer-cake is o(1) even after polylog steps, so its central block half-gap hypothesis holds. Its full weighted transfer and all-column partial trace give, for m≥aN, uniform individual **compatible conditional** degree-two Haar moment convergence in ordinary trace norm with arbitrary inverse-power precision. This is a new implication removing the separate uniform translated monitored hypothesis: the actual zero-centered high-sector broad degree-two gap at a polylog clock suffices. It does not show that gap exists, and the complete-channel norm no-gain barrier still blocks any naive deduction of pinned BGS.

Part A has no dependence on (9) or Part B; it provides unconditional necessary low-rank/marginal structure of actual surviving high-sector trajectories. Its control of single-leg marginals is compatible with nonpair quantum states and the classical nonpair joining, so no full-gap conclusion is made. Part B uses the true four-endpoint cutoff from TRACE1317, weighted first exit TRACE1700, fixed-winding Fejér covariance/lattice generation and one-copy convolution source TRACE1296, basis nonzero native holonomy traces TRACE1613(2), actual full-cover layer-cake theorem, and the explicit missing hypothesis (9). Finite tests should verify rectangular absolute value/sqrt density covariance, exact pure-state trace/normalized scalar conversions, exact Sym/Alt trace identity including mixed-block matrices, total coherent marginal convolution on a small cyclic Weyl grid, and the endpoint/time-window error arithmetic. No full analytic Lean proof claimed by those finite checks.
