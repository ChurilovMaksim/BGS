# Arbitrarily moving narrow Weyl masks: uniform traceless escape under the actual pinned one-copy map

**Registry:** BGS-TRACE-1703.

**Scoped analytic result, 27 December 2026.** This is an operator theorem for the ordinary Weyl coefficients of the single literal closed map \(U_N=e^{iN\tau A_N}M_N\), \(\tau=10^{-80}\), \(N=41^n\to\infty\). It does not impose an orbit equation, approximate orbit condition, rationality, or smoothness on the chosen centers. It does not sum over alternative tubes. It depends on the genuine holonomy comparisons and all-phase traceless joint gap from the pinned stack; no scalar winding bound is being repackaged.

## 1. Statement

Let \(\mathcal Q=\operatorname{Ad} U_N\) on \(\operatorname{End}\mathbb C^N\) with normalized HS inner product, \(\Pi_{\rm sc}\) the orthogonal projection onto \(\mathbb C I\), \(\Pi_\perp=I-\Pi_{\rm sc}\). Write
\[
 T=\begin{pmatrix}3&2\\4&3\end{pmatrix},\quad J(d_1,d_2)=(-d_2,d_1),\quad
 L=JTJ^{-1}=\begin{pmatrix}3&-4\\-2&3\end{pmatrix},\quad \lambda=3+2\sqrt2.
\]
Use the ordinary Weyl label \(d\in(\mathbb Z/N)^2\); its physical displacement coordinate is \(Jd/N\in\mathbb T^2\). All distances below are torus sup distances. Set \(\rho=1/1000\). For any length \(m\) and dates \(0\le j\le m\), choose **arbitrary** centers \(a_j\in\mathbb T^2\), and any subsets \(E_j\) of labels satisfying
\[
 d\in E_j\quad\Longrightarrow\quad \operatorname{dist}_\infty(Jd/N,a_j)\le\rho .
\]
They may be empty, irregular, and chosen differently at each step. Let \(P_j\) be the actual orthogonal projection onto the ordinary Weyl basis vectors with labels in \(E_j\). Write \(V_m=P_m\mathcal Q P_{m-1}\cdots P_1\mathcal Q P_0\).

**Theorem.** There are native constants \(C,c>0\) independent of \(m,n,(a_j),(E_j)\) such that at sufficiently large \(N\),
\[
 \boxed{\quad V_m=\sigma_m\Pi_{\rm sc}+D_m^{\rm tr},\quad D_m^{\rm tr}=\Pi_\perp V_m\Pi_\perp,
 \quad \|D_m^{\rm tr}\|_{\rm HS\to HS}\le C e^{-c m/(\log N)^2},\qquad
 \sigma_m=\prod_{j=0}^m\mathbf1_{\{0\in E_j\}}.\quad} \tag{T}
\]
The subspace need not fill any ball. In fact one can take any orthogonal \(P_j\) commuting with \(\Pi_{\rm sc}\) whose range lies in that Weyl-ball span; then replace each indicator by the eigenvalue (zero or one) of \(P_j\) on \(I\). Arbitrary projections mixing the scalar with traceless matrices are not covered.

The native moving parallelogram of TRACE-1613 on an exact track is a proper special case of the aperture condition because its coordinate sup radius divided by \(N\) is at most \(2048\sqrt2\,\tau<\rho\). The theorem controls the norm on every initial traceless vector, not just a finite-energy, incoherent or trace-averaged history. The deterministic constants and onset may deteriorate arbitrarily at other physical kicks. No randomization is used. In particular a zero kick is NOT included.

## 2. Finite propagation versus shadowing: explicit uniform radii

Use the single-step **adjoint** Taylor polynomial \(\mathcal Q^{\rm c}\) cut at \(s_N=\lceil64\tau N\rceil\) from TRACE-522, “One finite aperture works simultaneously through the whole horizon,” or TRACE-1613 §5. For all sufficiently large \(N\), \(\|\mathcal Q-\mathcal Q^{\rm c}\|\le\varepsilon_N=2^{-s_N}\), \(s_N\le65\tau N\), and a nonzero matrix element between \(d,d'\) requires \(d'-Td=u\bmod N\) for an integral innovation with \(\|u\|_\infty\le9s_N\). Indeed the degree-\(s_N\) convolution of the literal generator with coordinate support at most 9 gives precisely this **coordinate**, not eigenframe, bound. No assumed probabilistic one-step support is involved.

Since \(\|L\|_{\infty\to\infty}=7\) and \(J\) preserves the sup norm, a nonzero projected cut step forces
\[
 \operatorname{dist}_\infty(a_{j+1},La_j)\le\eta_0:=8\rho+585\tau<0.00801. \tag{1}
\]
If (1) fails on any edge of a contemplated block then \(P_{j+1}\mathcal Q^{\rm c}P_j=0\) and \(\|P_{j+1}\mathcal Q P_j\|\le\varepsilon_N\). The other *true* projected factors are contractions, so the entire true block has norm at most \(\varepsilon_N\). This only uses a one-step Taylor remainder: no factor growing with \(m\), no accumulation over long histories and no additional hypothesis on a nonautonomous center. For the subspace variant, insert the coordinate Weyl balls on either side of the zero cut edge. Neighboring blocks may share projection endpoints because \(P_j^2=P_j\).

Consider a finite block all of whose centers instead satisfy (1). For its edges \(0\le j<b\), take the centered lift \(e_j\in\mathbb R^2\) of \(a_{j+1}-La_j\) with \(\|e_j\|_\infty\le\eta_0\) and extend \(e\) by zero to all integer times. Let \(\pi_s,\pi_u\) be the real stable/unstable projections of \(L\). The bounded solution of \(z_{j+1}=L z_j+e_j\) used here is the explicit finite Green sum
\[
 z_j=\sum_{\ell\ge0} L^\ell\pi_s e_{j-1-\ell}
       -\sum_{\ell\ge1} L^{-\ell}\pi_u e_{j+\ell-1}. \tag{2}
\]
Cancellation of the shifted sums verifies the recursion, including at the endpoints. There is no requirement that the block close cyclically. Both projectors have sup operator norm \((1+\sqrt2)/2\); the stable norm decays by \(\lambda^{-\ell}\) forwards, the unstable one backwards. Thus the sum of the two kernel norms is at most
\[
 \tfrac{1+\sqrt2}{2}\frac{1+\lambda^{-1}}{1-\lambda^{-1}}
 =\tfrac{2+\sqrt2}{2}<2.
\]
It follows that \(y_j=a_j-z_j\bmod1\) is an **exact** \(L\)-orbit on the block and \(\operatorname{dist}(a_j,y_j)\le 2\eta_0\). Every actually retained ordinary Weyl label now lies within sup distance
\[
 \rho+2\eta_0<0.01702<1/50 \tag{3}
\]
of \(y_j\). The exact orbit depends on the given finite block, which is harmless for uniform block contraction. This does **not** compare the norms of products of nested orthogonal projections; such monotonicity fails in general.

## 3. Fresh cutoff separation is valid for this enlarged real tube

Let \(u(x_1,x_2)=x_1-x_2,\ u_h=h(x_1)-h(x_2)\) in the consistent reflected coordinates of TRACE-1613. A numerical radius check matters because the tube in (3) is wider than that theorem's \(O(\tau)\) aperture. In the native structural convention the near-identity conjugacy \(H\) and its inverse satisfy \(\|H-\mathrm{id}\|_\infty,\|H^{-1}-\mathrm{id}\|_\infty\le100\tau\); see the explicit contraction and inverse argument of [BGS_Histories, lines 94 and 319](https://github.com/ChurilovMaksim/BGS/blob/55fa9da5d3592569ece1ffceb689dc223926c411/mathematics/fixed-map/archive_continuation/histories/BGS_Histories.tex#L319). Thus either convention for \(h\) gives \(\operatorname{dist}(u,u_h)\le200\tau\). For an independent check of the underlying scale, the native phase-space orbit is a pseudo-orbit of \(S^{-1}=L\) with sup forcing \(<100\tau\) by the explicit step speed in [sharp chain §1](https://github.com/ChurilovMaksim/BGS/blob/55fa9da5d3592569ece1ffceb689dc223926c411/mathematics/fixed-map/physical_native_sharp_chain_forbidden_itineraries_20261211.md), and (2) bounds the distance to the unique nearby true orbit.

Choose a fixed smooth real cutoff \(c_{\rm ord}=1\) on the sup ball of radius \(1/50\) and supported inside the ball \(1/40\). Choose smooth real \(0\le b\le1\) vanishing on the sup ball of radius \(1/30\) and equal to one outside the ball \(r_4=1/20\); smooth functions between nested compact sets exist even though sup balls have corners. The cutoff separation is strict:
\[
 1/40+200\tau<1/30,\qquad
 7r_4+r_4=2/5<1 .
\]
The latter ensures consecutive centered lifts in the \(r_4\)-ball have no integer jumps. The earlier coherent cutoff construction depends on smoothness, the explicit positive separation and the fixed no-wrap radius, not on \(1/40\) being \(O(\tau)\). Specifically, the ordinary multiplier at \(u-y_j\) equals identity on \(P_j\) by (3), whereas the product of its symbol with \(b(u_h-y_j)\) vanishes on a fixed neighborhood. The Fourier truncation, fixed Hölder mollification, anti-Wick/Weyl and product argument of [TRACE-1317, cutoff separation, equations (4)–(6)](https://github.com/ChurilovMaksim/BGS/blob/55fa9da5d3592569ece1ffceb689dc223926c411/mathematics/fixed-map/native_complete_one_copy_broad_green_mixing_and_canonical_second_trace_renewal.md) therefore give
\(\|B(y_j)P_j\|=O(N^{-\gamma})\). The uniform direct and transported-square symbol comparisons of TRACE-1613 §2 for \(J_0=C_J\log\log(3N)\) remain valid with these fixed cutoffs: Fourier absolute moments are finite, real translations add phases only, and the extra \(O(\lambda^{J_0})\) frequency factor is still polylogarithmic. A smaller positive \(\gamma\) if needed is harmless. No fractional Weyl conjugation is being manufactured.

## 4. Every viable block, including windows that shadow the origin

Let \(M=2\lceil A\log N\rceil\), \(A\) fixed large, and partition time into disjoint superwindows of \(3M\) edges plus a remainder. A gap edge in (1) makes its containing block negligible by §2. On any remaining block take the exact orbit \(y_j\) from (2) and normalized traceless initial \(F_0\) in its actual first mask. With \(F_{j+1}=P_{j+1}\mathcal QF_j,\ g_j=\mathcal QF_j-F_{j+1}\), all \(F_j\) are traceless and
\(\delta=\sum\|g_j\|_2^2=1-\|F_{3M}\|_2^2\). All norms called 2 here are the normalized HS norm. Applying the geometrically weighted first exit argument to the exact comparison \(y_j\), and measuring the loss \(g_j\) of the **original chosen masks**, gives for \(D_j=\sum_{\ell\in\{(7,0),(0,1),(1,0)\}}\|(R_\ell-e(\ell\cdot y_j))F_j\|_2^2,\ \eta=\lambda^{-2J_0}+N^{-\gamma}\),
\[
 D_t\le C(\eta+\delta),\qquad
 \sum_{J_0\le t\le3M-J_0}D_t\le C(3M\eta+\delta). \tag{4}
\]
Briefly, for \(v=u_h-y_t\) the first exit of \(L^s v\) from the \(r_4\)-ball at absolute lag \(k\) forces \(|e(\ell v)-1|^2\le C\lambda^{-2k}\) by the small block \(|s|\le k-1\); no exit gives \(C\lambda^{-2J_0}\). This yields a positive-symbol bound with weights \(\lambda^{-2|s|}b(L^sv)^2\). True holonomy \(R_\ell=\operatorname{Ad}W_\ell(0)\) is unitary, so its squared phased defect is the quantization of \(2-2\mathrm{Re}\,e(\ell\cdot v)\) up to the source norm error. The telescoping error at signed lag \(s\) costs at most \(|s|\sum_{\rm between}\|g_j\|^2\). Both \(\sum_s|s|\lambda^{-2|s|}\) and \(\sum_s s^2\lambda^{-2|s|}\) are finite. This proves (4) without changes to the given masks; see moving-aperture-excursion.md for full details.

If the middle \(M\) dates include an informative \(t\), \(\operatorname{dist}(y_t,0)\ge\epsilon_0\) with a fixed sufficiently small \(\epsilon_0\) (e.g. \(1/100\)), a complete \(M\)-edge window centered there fits inside the superwindow. The padded-date norm proof applies to the actual masks: (4), absolute-value removal of scalar phases, polar trace test at \(e_1,e_2\), and the all-phase joint gap yield squared-norm loss at least \(c/\log N\). No equality between the real shadow aperture and the original mask was used. In particular this still works for the enlarged aperture in §3: an informative date need not exclude the scalar from that individual mask, but the *padded-window* proof is what is invoked.

Otherwise the middle \(M\) dates all lie in the \(\epsilon_0\)-ball. Exact linear evolution there has no wrap, and on its inner half \(\operatorname{dist}(y_j,0)\le C\lambda^{-\lfloor M/4\rfloor+2}\) (stable/unstable bounds from the ends, with harmless integer rounding). On this inner half the genuine unphased defects at \((7,0),(0,1)\) are bounded in squared norm by \(2D_j+C\lambda^{-M/2+O(1)}\). Choose a smooth temporal cutoff supported strictly inside that inner half, one on an interval of at least \(M/10\) dates, with adjacent differences \(O(1/M)\). Apply the native phase-uniform joint gap of [TRACE-1551, §1](https://github.com/ChurilovMaksim/BGS/blob/55fa9da5d3592569ece1ffceb689dc223926c411/mathematics/fixed-map/native_sharp_one_copy_joint_holonomy_gap_and_bridge_coercivity.md) directly to the time Fourier transform of the tapered **traceless \(F_j\)**. Transport costs \(O(\delta)\) in squared sum, and the taper variation \(O(1/M)\). Parseval and (4) give
\[
 M^{-1}\sum_{j\in{\rm plateau}}\|F_j\|_2^2
  \le C(\log N)^2\big(\eta+\lambda^{-M/2+O(1)}+\delta/M+M^{-2}\big). \tag{5}
\]
If the terminal norm exceeds \(1/2\), the left side has a uniform positive lower bound. Choose \(J_0\) large enough for \((\log N)^2\eta=o(1)\), then \(A\) large to suppress \(M^{-2}(\log N)^2\), then \(c_0\) small. Equation (5) contradicts \(\delta<c_0/\log N\). If the terminal norm is \(\le1/2\), the loss is already at least \(3/4\). Thus every superwindow has traceless operator norm at most \(\sqrt{1-c_0/\log N}\), including the bad-edge case for all large \(N\). Multiplying over \(\lfloor m/(3M)\rfloor\) blocks and the remaining contractions proves the traceless part of (T), uniformly even if no complete block fits.

Finally scalar and traceless subspaces reduce \(\mathcal Q\) and the given projections, \(\mathcal Q I=I\), and \(P_j I=\mathbf1_{0\in E_j}I\). Hence the scalar coefficient is exactly the product in (T). Arbitrary centers can follow the scalar indefinitely; unlike an *exact* nonzero \(Nq\)-torsion orbit, there is no denominator-based extinction claim for arbitrary schedules. A kick-free map would preserve many single Weyls on exact moving tracks, so the native joint gap and nonzero holonomy traces are indispensable.

**Consequences and non-consequences.** Arbitrary holes inside the chosen subspaces and postselection of a single schedule are covered uniformly, even though smaller intermediate projections can increase survival in general; it is the direct loss argument that permits them. The elapsed time until a definite constant contraction is \(O((\log N)^2)\) for traceless inputs. No operator estimate for the *union* of many alternatives is asserted: coherent histories can interfere when their measurements are not performed. No bound on \(\operatorname{Tr}U_N^m\), closed Planck pair mass, circular DLR residual, or canonical \(8/3\) follows. This is not a two-copy/high-sector concentration statement. The enlargement to displacement radius \(1/1000\) refers to a sup ball, not a phase-space position ball.

**Suggested formal kernels:** interval Green recursion by finite telescoping of positive and negative geometric series; \(8/1000+585\cdot10^{-80}<801/100000\), \(1/1000+2(801/100000)<1/50\), \(1/40+200\cdot10^{-80}<1/30\), \(8/20<1\), and \((2+\sqrt2)/2<2\). These guards do not constitute full verification of the native joint gap or coherent quantization.

## Recorded trajectories: an adaptive finite outcome bound

For a normalized traceless Hilbert--Schmidt initial state, actually measure an orthogonal partition of ordinary Weyl labels into sets of sup diameter at most $1/1000$ at each date (allow the next partition to depend on previous recorded outcomes). Each recorded history is one prescribed sequence of the actual orthogonal masks above, so its probability is the squared norm of that unnormalized branch: at most $C^2e^{-2cm/(\log N)^2}$. Pythagoras sums conditional branch probabilities to one even with adaptive choices. Therefore the recorded outcome min-entropy is at least $2cm/(\log N)^2-2\log C$ and at least $C^{-2}e^{2cm/(\log N)^2}$ recorded histories are needed. This is about genuinely measured/orthogonal alternatives; it does not bound an unmeasured coherent sum, or establish randomness of the pinned spectrum.
