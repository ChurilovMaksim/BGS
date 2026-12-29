# Moderate absorption and complete Plancherel escape of correlated physical W6 itineraries

Use the original torus dynamics \(F=C_\tau L,\ \tau=10^{-80}\), every odd \(N\), genuine full-period root coefficients \(\beta_{N,m}(x)\) with proper repeats, and the unchanged physical zero-twist statistic. All subdivision below is by an exact positive partition of each original summand. There is no physical random-phase ensemble. The conclusion concerns **the original** \(|\operatorname{Tr}U_N^m|^2\), unlike BGS-TRACE-1321's Weyl labels in a fourth-order expansion of the *square* of the canonical statistic. The change in expansion, geometry and order is important.

## 1. Uniform moderate absorption for moving complex letters

Let \(h=(2\pi N)^{-1}\). At each date choose a complex physical torus symbol \(f_t\), analytic for each \(N\), real-slice modulus at most one. Assume uniform polylogarithmic bounds on every fixed weighted Fourier moment
\[
  \sum_{j\in\mathbb Z^2}(1+|j|)^D e^{C_*\sqrt h |j|}|\widehat f_t(j)|
                 \ \le C_{D,C_*}(1+\log N)^{C_{D,C_*}} .
  \tag{1}
\]
Uniformly there is \(\kappa<1\) and a finite fixed set of buffered positive-radius balls, one for each possible hole type, so that \(|f_t|\le\kappa\) throughout one such ball at its date. The symbol may be nowhere zero. We allow all actual bounded-digit deck phases \(p_t\) of TRACE1521 §5 independently in addition to the stated \(f_t\); they are inserted once at their actual dates. There is no finite-alphabet hypothesis on the other symbol values as long as (1), the contraction and the fixed finite ball library hold uniformly.

There exist \(c,C,\xi>0\) independent of chronological choices, and for all large \(N\), every marked interval of length \(b\ge1\),
\[
 \left\|\prod_{t=b}^{1}M_{p_t f_t}E_N^{\rm corr}\right\|
             \le C N^\xi e^{-c b}.
 \tag{2}
\]
The product is the genuine corrected packet transfer in its fixed equivalent norm. This is a true polynomial prefactor times exponential decay in the *number of physical dates*, not decay divided by a logarithmic clock loss. If \(b=m\le BN\), the corresponding full-period literal W6 signed root sum is at most \(C_B N^{1+\xi'}e^{-c' m}\), uniformly in actual deck characters, decreasing \(c'>0\) and increasing \(\xi'\) if necessary. Neither a classical uniform finite-time hitting of the absorbing ball by every orbit nor a hard-zero aperture is assumed.

**Underlying deep-hole estimate.** The actual word-uniform open-hole proof in the companion *Logarithmic-arc positive recurrence of literal signed W6 shores* (source SHA256 ba7cfeb18d12a48e6c11a4a5fe90deb57626b8c21c7d5041b25bccdb431fc7f6, §1) is based on the exact native f794facb two-half packet FUP previously proved over dcc7c4d0, with f794facbcee48ec289876c7bca7c912302fab1017624b89b15c06a972ab2e708 and dcc7c4d0930b8d61db4a56fc0b301ae3b42f2bdf2662376ce039760fa43e10ed at checkpoint 14785b600c066890b0928b0b93b3b2e2f95fef57 stage25. It yields (2) for *deeply* damped letters whose sup norm is \(O(E_N)\), \(E_N=C e^{-c_0N(\log N)^2}\), on one of the finite buffered balls. We record explicitly the needed extension from positive real letters to **complex** ones. The fixed-time Weyl operator is within \(O(h\log^C N)\) of the standard periodized Gaussian anti-Wick quantization, by the Fourier multiplier error \(1-e^{-O(h|j|^2)}\) and the moments in (1) (the actual torus Gaussian and alias estimates of dcc7c4d0 §3 suffice). The positive unital coherent-state quantization is contractive also on complex functions: writing it as \(V^*M_gV\) with the normalized isometric coherent packet transform gives \(\|\mathcal A(g)\|\le\sup |g|\). Alternatively, the exact Weyl product estimate bounds \(\operatorname{Op}(g)^*\operatorname{Op}(g)-\operatorname{Op}(|g|^2)\) by \(O(h\log^C N)\); apply the real AW comparison only to \(|g|^2\in[0,1]\). This gives uniform (near-)contraction for each true guiding step and its adjoint. Every other local support estimate in the two-half proof uses only (1), the deep small *modulus* on a ball and uniform rescaled operator norms, so is valid for a complex scalar. In detail the local weighted Fourier smallness follows by cutting off in the buffered ball, using sup \(O(E_N)\) below frequency \(h^{-1}\) and integrating by parts above; adjoints conjugate the symbol and use the inverse sequence of balls. The stopped porous-set argument uses the middle third of a macroscopic leaf at the **specified later date**, at which it reaches a smaller subarc in whichever of the finitely many balls is tested then. It does not choose the date letter after seeing a trajectory. Common adjacent-chart reconstruction and the Dyatlov–Jin–Nonnenmacher porous Fourier restriction theorem (arXiv:1906.08923v2, Prop. 2.10 and Lem. 2.11, printed pp.31–32) are unchanged. Connected-return cancellation is linear in arbitrary guiding matrices and uses parity, not positivity of their entries. Thus all constants in the fully corrected deep-hole estimate can be taken uniform over the indicated complex families. There is no estimate on an entire union of porous sets in this step.

**Near-contraction when no deep hole is imposed.** For later coefficient extraction allow an additional \(O(E_N)\) in the real-slice norm of a complex symbol in (1). For arbitrary words of such symbols,
\[
   \left\|\prod_{t=b}^{1}M_{g_t}E_N^{\rm corr}\right\|
              \le C \exp(C b h \log^C N).
   \tag{3}
\]
Indeed, writing \(P\) for the packet vacuum and \(Q_0=1-P\), the same symbol expansion across the fixed actual radius gain gives a bounded full one-step norm, \(\|Q_0A_t Q_0\|\le\rho<1\), \(\|PA_tP\|\le1+\epsilon_N\) and connected returns \(R_{v,i}\) bounded by \(\epsilon_N s^2\rho^{(s-4)_+}\) at length \(s=v-i+1\ge2\), for \(\epsilon_N=C h\log^C N\). The extra \(E_N\) is absorbed. The first coefficient in each vacuum block vanishes by parity; the two connected-return cancellations are precisely TRACE1521 §§1–3, extended by (1) as in f794facb §3. Given initial vector \(u\), put \(p_v=P A_v\cdots A_1 u\). Solving out the inner recursion before *one* outer step gives
\[
 \|p_v\|\le(1+\epsilon_N)\|p_{v-1}\|+C\rho^{v-1}\|Q_0u\|
     +\epsilon_N\sum_{s=2}^v s^2\rho^{(s-4)_+}\|p_{v-s}\|.
\]
Set \(r_N=1+D\epsilon_N\) with \(D>1+\sum_{s\ge2}s^2\rho^{(s-4)_+}\). After dividing by \(r_N^v\), the total coefficient of earlier discounted norms is at most one. The running maximum therefore increases by at most \(C\rho^{v-1}\|Q_0u\|\) at date \(v\). Summing this fixed geometric series bounds the discounted outer norms, and then the original inner recursion bounds the discounted inner norm. This proves (3). It is important not to multiply a polylogarithmic norm loss at each individual physical date.

**Two contours in one auxiliary counting variable.** In each of the absorbing balls choose one smooth \([0,1]\)-valued bump, supported strictly inside that ball and equal one on a smaller ball. Make its real analytic plateau \(a_{t,N}\) by the actual dcc7c4d0 heat-majority construction. There are finitely many such cutoffs. The hit and miss factors \(a_{t,N},1-a_{t,N}\) each have (1), are in \([0,1]\), and have some deep open hole; the first is \(O(E_N)\) on the exterior of its absorbing ball, the second is \(O(E_N)\) on the smaller ball. All holes have buffers. At interval length \(b\) introduce the operator polynomial
\[
     P(z)=\prod_{t=b}^{1} M_{p_t f_t(1-a_{t,N}+z a_{t,N})} E_N^{\rm corr}.
\]
It is a finite polynomial in one scalar \(z\) with operator coefficients (products retain their physical order), and \(P(1)\) is the sought transfer. For \(j\le\eta b\), \([z^j]P\) is the sum of the chronological words with \(j\) hits. Each letter of each such word now has a **deep** hole because it contains the proper hit/miss factor, while \(p_t f_t\) is bounded in modulus by one and has the required moments. Uniform deep damping gives
\[
  \sum_{j\le\eta b}\|[z^j]P\|
      \le C N^\xi e^{-(c_1-H_2(\eta))b},
\]
where \(H_2(\eta)=-\eta\log\eta-(1-\eta)\log(1-\eta)\). Choose \(0<\eta<1/2\) after the library so \(H_2(\eta)<c_1/2\). For the complementary powers choose a fixed \(1<r<1/\kappa\). On \(|z|=r\) every letter has modulus at most \(r\kappa<1\) inside its designated absorbing ball; outside, \(a_{t,N}=O(E_N)\) with fixed margin from the bump support, so its modulus is at most \(1+C_r E_N\). The complex moments (1) hold uniformly on this circle. Applying (3), the operator-valued finite Cauchy formula and the geometric sum yields
\[
 \sum_{j>\eta b}\|[z^j]P\|
   \le \frac{C r^{-\eta b}}{1-1/r}\exp(Cb h\log^C N)
   \le C_r \exp[-(\eta\log r)b/2]
\]
for all sufficiently large \(N\), uniformly in the length. This proves (2). The bound remains true for conjugate phases. No individual trajectory frequency law is inserted into the high-power bound.

For the literal one-body trace, extract one true trace-class end step \(O(N\log^C N)\) as in f794facb §3 and apply (2) to the remaining \(m-1\) dates, absorbing the polylogarithm in \(\xi'\). The exact marked graph identity is linear for trigonometric monomials and an absolutely convergent multilinear expansion for analytic complex scalar marks at each fixed \(N,m\); a real/imaginary split by scalar linearity also gives it from the real analytic case. Its vertical determinant removal costs \(O(.2^m)\) times the unmarked absolute half-density sum, because the \(|f_t|\) product on physical roots is at most one: the resulting error is exponentially small. The bounded ordinary bare Wiener ratio of BGS-TRACE-2130 proof §3 (aba15889016159733382371943b6e59c945ebe29f1fd2595ba6cdd3654fb6e5f) converts all genuinely marked corrected sums to literal W6 using the exact bounded-digit character words at fixed \(m\le BN\). Take the absolute sum over the ratio coefficients only after the estimate uniformly in the character. Any pre-existing deck character can be included simultaneously.

## 2. Complete itinerary amplitudes, exact Parseval and graph tests

Let \(q\ge2\) be fixed. For clarity write \(\mathcal Q=\{0,\ldots,q-1\}\). At each date use any positive analytic partition of unity \(a_{0,t,N},\ldots,a_{q-1,t,N}\) on the actual physical torus, with uniform (1), real values in \([0,1]\), sum exactly one. Assume for some \(\epsilon>0\) the first two weights are both \(\ge\epsilon\) on a buffered ball at each date, chosen from a fixed finite library; the other weights may vanish and the functions can depend on \(t,N\). The labels may be permuted date by date to put the overlapping pair first. For \(w\in\mathcal Q^m\) define the positive word weight and its exact literal signed amplitude by
\[
   P_w(x)=\prod_{t=0}^{m-1}a_{w_t,t,N}(F^t x),\qquad
   B_w^\psi=\sum_{F^m x=x}\beta_{N,m}(x)\psi(x)P_w(x).
\]
Thus \(\sum_w P_w(x)=1\) on every actual root and \(\sum_w B_w^1=p_m\) exactly. Then for fixed \(B\), uniformly \(1\le m\le BN\) and in each character,
\[
        \left(\sum_{w\in\mathcal Q^m}|B_w^\psi|^2\right)^{1/2}
                      \le C_B N^{1+\xi'}e^{-c m}.                 \tag{4}
\]
In particular a genuine *complete* two-shore nonfactorable relation is controlled without paying \(q^m\) or \(\sqrt{q^m}\) in (4).

Take \(H_{rj}=\exp(2\pi i rj/q)\,s_j\), \(r,j\in\mathcal Q\), with \(|s_j|=1,\ s_0=1,\ s_1=\exp(i\pi/q)\); other columns may be unshifted. \(H^*H=qI\). In **every** row, columns zero and one differ in phase by at least \(\pi/q\) on the circle. Since \(\sum_j a_j=1\) the complex row symbol \(f_{r,t}=\sum_jH_{rj}a_{j,t,N}\) obeys \(|f_{r,t}|\le1\) everywhere and
\[
   |f_{r,t}|^2=1-\sum_{i<j}a_{i,t,N}a_{j,t,N}|H_{ri}-H_{rj}|^2
       \le 1-4\epsilon^2\sin^2(\pi/(2q))
\]
throughout the designated ball. This includes the ordinarily constant row of the *unshifted* discrete Fourier matrix; without the column rephasing that row need not be damped. Each complete row-word transform of \(B^\psi\) factors exactly:
\[
 (H^{\otimes m}B^\psi)_{\boldsymbol r}
     =\sum_x\beta_{N,m}(x)\psi(x)\prod_t f_{r_t,t}(F^t x).
\]
These are algebraic recombinations of the original W6 coefficients, with no change in operator or physical boundary twist. By §1 they all obey \(C_B N^{1+\xi'} e^{-c m}\). Exact finite-dimensional Parseval, \(\|B^\psi\|_2^2=q^{-m}\sum_{\boldsymbol r}|(H^{\otimes m}B^\psi)_{\boldsymbol r}|^2\), proves (4).

For lengths \(m,n\) and independent alphabets and characters on the two shores, define
\[
  \Phi_\Gamma(x,y)=\sum_{w,v}\Gamma_{wv}\,P_w(x)\,P'_v(y).
\]
For every allowable complex matrix \(\Gamma\), the complete physical paired W6 contribution with this weight is bounded by
\[
   \left|\sum_{x,y}\beta_m(x)\psi(x)\overline{\beta_n(y)\psi'(y)}
                    \Phi_\Gamma(x,y)\right|
     \ \le C_B N^{2+2\xi'} e^{-c(m+n)}\|\Gamma\|_{2\to2}.       \tag{5}
\]
One may take the less favorable constants of the two libraries. This is the bilinear pairing \(\sum_{w,v}\Gamma_{wv} B_w^\psi\overline{B_v^{\psi'}}\); complex conjugation convention does not affect the operator norm. Stronger, for an arbitrary graph of allowed word pairs with maximum row degree \(D_1\) and maximum column degree \(D_2\),
\[
  \sum_{(w,v)\ {\rm allowed}}|B_w^\psi|\,|B_v^{\psi'}|
       \le C_B N^{2+2\xi'}e^{-c(m+n)}\sqrt{D_1D_2}.              \tag{6}
\]
Indeed Cauchy–Schwarz on the edge set bounds the unweighted sum by \(\sqrt{D_1D_2}\|B^\psi\|_2\|B^{\psi'}\|_2\). This allows **arbitrary bounded complex tests of the complete pair of words on the graph** after the true root amplitudes have been summed; it does not allow assigning arbitrary phases to each physical root inside a word.

At equal positive proportional clocks \(m=n\), one example is the full union of pairs whose circular Hamming distance, minimized over cyclic rotations of the second word, is \(\le\lfloor\theta m\rfloor\). For \(0<\theta<1/2\) sufficiently small this union has row and column degree \(\le m\exp[m(H_2(\theta)+\theta\log(q-1))]\), smaller in exponential rate than \(2c\). Formula (6) makes its complete canonical contribution exponentially small; independent reroots of words preserve this graph. Arbitrary permutations prescribed between words and unions of subexponentially many such graphs, including time reversal if desired, obey the same conclusion at compatible entropy. For nonnegative \(0\le\Gamma\le1\), \(\Phi_\Gamma\) is a positive resolution weight and subtracting the indicated graph is a genuine deletion from the full, unchanged pair expansion. No bound is inferred solely from low matrix rank of a dense relation; the all-ones matrix has norm \(q^m\) at equal clocks.

## 3. Geometric hard coverage and actual exponential unsigned mass

Here is a concrete binary choice (\(q=2\)). Choose three disjoint small closed balls \(D_0,D_1,B_*\), with disjoint positive margins. Using two smooth scalar cutoffs and the heat-majority construction make analytic marks \(h_{1,N},h_{2,N}\), each real in \([0,1]\). On \(D_0\) both are at most \(E_N\); on \(D_1\) both are at least \(1-E_N\); on \(B_*\) the first is at least \(1-E_N\) and the second at most \(E_N\). Choose the underlying smooth cutoffs exactly zero or one on neighborhoods of the indicated closed sets, so all these bounds have fixed margins. Take \(a_{1,N}=(h_{1,N}+h_{2,N})/2\), \(a_{0,N}=1-a_{1,N}\) at every date. Deep into \(D_j\) the two bits are almost deterministic (probability \(\ge1-E_N\) of label \(j\) throughout the stated closed ball), and they genuinely overlap on \(B_*\) with both probabilities \(>1/3\). Sections 1–2 apply. One can choose \(D_0,D_1\) around two disjoint physical fixed orbits, proving pointwise that the matching kernel need not be tiny even on full repeated roots; no primitive-only filter is used.

For the union of cyclic Hamming balls above put \(k=\lfloor\theta m\rfloor\). A physical date is *forced* if its point lies in \(D_0\cup D_1\), with the corresponding hard label. For a given pair of actual full trajectories use the following hard tests:
* set the graph-union weight exactly one when some cyclic alignment has at least \(m-k\) dates at which both positions have the **same forced** label;
* set it exactly zero when every alignment has at least \(k+1\) dates of **opposite forced** labels;
* elsewhere retain the actual positive weight \(\Phi_\Gamma\) for the union adjacency.

The tests are disjoint including equality at the integer thresholds. On the auxiliary finite word product on each particular pair, with weight \(P_w(x)P_v(y)\), all forced labels occur simultaneously except with probability at most \(2mE_N\), regardless of whether the two physical roots coincide or repeat. On this event the first hard test forces \((w,v)\) into the graph, and the second forces it outside. Thus pointwise clipping changes the kernel by at most \(2mE_N\) everywhere, and is symmetric and separately cyclically invariant for this time-independent partition. Full literal raw pair mass is \(O_B(e^{C_Bm})\); this error is negligible even before signed summation. The hard-clipped **whole buffered union** has exponentially small signed contribution. This is not a bound for the unweighted hard inner set alone; \(\Phi_\Gamma\) between the two threshold tests can be essential.

There is also a simple direct check that this is emphatically not an absolute-mass proof. Define \(A_w=\sum_x|\beta_m(x)|P_w(x)\) for any binary positive partition, so \(\sum_w A_w=\sum_x|\beta_m(x)|\). Since the graph contains the entire exact word diagonal,
\[
  \sum_{x,y}|\beta_m(x)\beta_m(y)|\Phi_\Gamma(x,y)
      \ge \sum_w A_w^2 \ge 2^{-m}\left(\sum_x|\beta_m(x)|\right)^2.
  \tag{7}
\]
The literal trace formula before summation (BGS-TRACE-625 and TRACE2130 proof §3) has per-root modulus \(\ge C_B^{-1}\exp[-(H/2+.001)m]\), \(H=\log(3+2\sqrt2)\): its factor is \(\lambda^{-m/2} e^{\operatorname{Re} A_{N,m}}\), \(\|A_{N,m}-S_m a_0\|_{\mathcal A}\le C(m/N+.22^m)\), \(\|a_0\|_{\mathcal A}<.001\). There are \(\lambda^m+\lambda^{-m}-2\) actual full roots by conjugacy. Thus (7) is at least \(c_B\exp[(H-.002-\log2)m]\) at proportional clocks, a strictly positive exponent. Clipping changes this by at most \(2mE_N e^{C_Bm}\). In the \(41^n\) canonical band same-geometric pairs contribute only \(m+o(m)\) to the **raw** mass (cyclic invariance makes it the positive diagonal), and distinct-geometric nonzero-radical pairs are superpolynomially small absolutely (the retained W6 radical theorem). Hence even actual distinct-geometric nonradical pairs in this physical buffered class have exponential unsigned mass. The small signed quantity bounded in (6) is the **complete** selected sum: the signed restricted interference on distinct orbits is its difference from its own selected diagonal, not an independently claimed evaluation of \(-4/3\).

**Boundary.** The empirical-overlap condition cannot simply be dropped from this theorem: a partition constantly concentrated on one name has only \(B_{\boldsymbol0}=p_m\), so Parseval yields no decay on the unmarked physical trace. The artificial Fourier row phases are an exact norm identity, not a random-phase assumption. An arbitrary scalar factor depending on both individual roots, inside a single word-graph cell, is not controlled by (5) or (6). The desired all-odd Sine2 law and the original residual limiting value remain open.
