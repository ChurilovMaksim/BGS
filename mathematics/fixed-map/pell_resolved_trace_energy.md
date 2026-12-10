# Resolving the return mesh: signed trace amplitudes and the full energy measure

Claim: **BGS-TRACE-384**.

**Scope.** This is a varying-coupling result for the [literal symbol](fixed_map_resolvent_frontier.md) on odd Pell dimensions, not a result at fixed positive \(\tau\). Write \(N=h_r\), \(r\to\infty\) odd, \(t=N\tau_N\), \(a_N=t\sqrt r\), \(\kappa_N=Nt/\sqrt r\), and let \(\sigma^2=1650797/4000000\). Set \(\phi(u)=\exp(-\sigma^2u^2/2)\), \(p_m=\operatorname{tr}_N U_N(\tau_N)^m\), and \(\eta=\operatorname{Tr}M_N\), the unit-modulus common phase making \(\eta^{-1}M_N\) the [normalized permutation clock in split coordinates](pell_physical_gap_plateau.md). Assume \(\sup_N |a_N|<\infty\), the bounded FM-002 return regime.

**General signed approximation.** For any mesh \(0<c_N\le C\) with \(|a_N|/c_N\le C\), put \(v_m=c_Nm/r\). Then, uniformly in \(s\) on compact subsets of \((0,\infty)\),
\[
 c_N\sum_{m\ge1}e^{-2sv_m}
 \left|\eta^{-m}p_m-\mathbf1_{r\mid m}\phi(a_Nm/r)\right|^2\longrightarrow0.       \tag{1}
\]
Thus with \(\nu_N=c_N\sum_{m\ge1}|p_m|^2\delta_{v_m}\) and
\(\Lambda_N=c_N\sum_{j\ge1}e^{-\sigma^2 a_N^2 j^2}\delta_{c_Nj}\),
\[
 \big\|e^{-2s v}(\nu_N-\Lambda_N)\big\|_{\rm TV}\longrightarrow0.                 \tag{2}
\]
This is total variation relative to the **moving clock mesh**, not to an absolutely continuous limit. Every omitted nonmultiple carries zero reference mass; (2) controls their total contribution, not merely a supremum of individually small traces.

* **Vanishing broadening, resolved envelope.** If \(0<|a_N|\to0\), choose \(c_N=|a_N|=|\kappa_N|r/N\). Then
\[
 |\kappa_N|\frac rN\sum_{m\ge1}|p_m|^2\delta_{|\kappa_N|m/N}
 \ \longrightarrow\ e^{-\sigma^2 v^2}\,dv
\]
vaguely on the **closed** half-line, with the same limit on restricting to \(r\mid m\). The Laplace transforms converge to \(\int_0^\infty e^{-2sv-\sigma^2v^2}\,dv\), uniformly for compact positive \(s\). This includes \(|\kappa_N|\to\infty\), where the resolved time is shorter than the Heisenberg scale, but that additional condition is not needed. A path with \(\kappa_N\to0\) instead uses times longer than Heisenberg; the proof uses the actual eigenphases, not propagation error accumulated separately over those times. The identically zero coupling is excluded only for this choice of vanishing mesh.
* **Finite return broadening.** If \(a_N\to a\in\mathbb R\), choose \(c_N=1\). Then
\[
 \sum_{m\ge1}|p_m|^2\delta_{m/r}
 \ \longrightarrow\ \sum_{j=1}^\infty e^{-\sigma^2 a^2j^2}\delta_j .
\]
Here convergence even holds in exponentially weighted total variation for every \(s>0\), since the comparison atoms stay at the same integers. There is no atom at zero. The Abel limit on this scale is \(L_N(\tau_N;sN/r)\to\sum_{j\ge1}e^{-2sj-\sigma^2 a^2j^2}\). It concerns all times, whereas the fixed-index [FM-002 return law](fixed_model_pell_crossover.md) controls individual \(j\). At \(a=0\) the Abel limit is \((e^{2s}-1)^{-1}\), not a Gaussian density at this coarser scale. No unweighted total-mass claim on the whole half-line, or assertion at \(s=0\), follows.

### Proof: control one discrete Fourier residue without multiplying its error by the number of powers

Use the [actual matched eigenphase measures](pell_matched_palm_crossover.md). In the normalization by \(\eta\), the angles modulo \(2\pi\) are \(2\pi l/r+(t/\sqrt r)y_{li}\). The ranks satisfy \(w_l=rn_l/N=1+o(1)\) uniformly. The probability measures \(\mu_l=n_l^{-1}\sum_i\delta_{y_{li}}\) have uniformly bounded fixed absolute moments. Their bounded-Lipschitz distances to \(\gamma=\mathcal N(0,\sigma^2)\) tend to zero in average over \(l\); no uniform per-level convergence need be assumed at a nonzero limiting \(a\). For \(a_N=0\) use the bare phases exactly and any available unperturbed velocity labels; the unequal bare ranks are still retained. This is a theorem for the actual matched phases. Merely knowing the fixed-return FM-002 limit, without the per-level control in average, would not justify summing nonmultiples.

Let \(b_N=a_N/c_N\), \(d_l(v)=w_l\int e^{ib_Nvy}\,d\mu_l(y)-\phi(b_Nv)\), and
\(\widehat d_q(v)=r^{-1}\sum_l e^{2\pi i ql/r}d_l(v)\). For every \(m\) the signed error in (1) is **exactly** \(\widehat d_{m\bmod r}(v_m)\). On each fixed compact interval \(I\),
\[
 \frac1r\sum_l\|d_l\|_{H^1(I)}^2\longrightarrow0.                                 \tag{3}
\]
Indeed, truncate \(y\) in the characteristic function and its derivative (the second moment gives uniformly vanishing first-moment tails). At bounded frequencies, the truncated exponential and \(y\) times that exponential are uniformly bounded Lipschitz tests, with constants depending on the truncation and the compact only. The averaged weak bound and then removal of the truncation give convergence for the functions and their derivatives. Their uniform bounds promote it to (3). Moreover the same left side on **any** interval of length one is \(O(1)\), independent of the location: the characteristic functions and their first derivatives are bounded globally by the zeroth and first moments and bounded \(|b_N|\).

On a unit interval \(I\), the elementary inequality \(\sup_I|f|^2\le 2\int_I (|f|^2+|f'|^2)\) follows by choosing a point where \(|f|^2\) is below its mean and applying the fundamental theorem of calculus and Cauchy--Schwarz. (A point at most the mean suffices.) A given residue \(q\) has at most \(1+1/c_N\) sample points \(v_m\) in a half-open such interval. Therefore
\[
 c_N\sum_{m:v_m\in I}|\widehat d_{m\bmod r}(v_m)|^2
 \le 2(1+c_N)\sum_{q\bmod r}\|\widehat d_q\|_{H^1(I)}^2
 = \frac{2(1+c_N)}r\sum_l\|d_l\|_{H^1(I)}^2.                                       \tag{4}
\]
The equality is finite Fourier Parseval for both values and derivatives. Fixed intervals have vanishing error by (3); all unit intervals have bounded error. The exponential weights thus majorize the tails by a geometric series uniformly for \(s\ge s_0>0\). This proves (1), including the interval at zero. There is no hidden factor from sampling different frequencies at different time points.

For (2), apply \(\big||z|^2-|w|^2\big|\le |z-w|^2+2|w||z-w|\) and Cauchy--Schwarz to the exponentially weighted sum. The comparison's squared mass is bounded by \(c_N\sum_{j\ge1}e^{-2s c_Nj}\le1/(2s)\). Finally the moving reference converges by ordinary Riemann sums for \(c_N=|a_N|\to0\), and by dominated convergence at the fixed integer sites for \(c_N=1\). The estimates control all Abel tails and imply vague convergence for continuous compactly supported tests, including at the origin. In the discrete limit, interval indicators with an endpoint at a positive integer require the correct inclusion/exclusion of that atom; the weighted total variation statement at \(c_N=1\) handles either convention.

**Independent comparison at the continuous resolved scale.** For \(c_N=|a_N|\to0\), the earlier multiplicative adjoint-resolvent estimate gives the same transfer from the commuting model. Indeed \(q=e^{-2s|\kappa_N|/N}=e^{-2s c_N/r}\) and the [all-odd Pell operator-norm bound](pell_matched_palm_crossover.md) is \(\|W-V\|=O(t^2)\). Thus its dimensionless resolvent perturbation is \(2q\|W-V\|/(1-q)=O_K(rt^2/c_N)=O_K(|a_N|)=o(1)\), even if \(N t^2\) itself is not small. It transfers the full Laplace transform at this scale but is not by itself a bound for the signed errors in (1). When \(c_N\ll a_N^2\) it is not small; the long-scale proof below uses positivity and anti-concentration instead.

### Maximal version: no restriction on the positive time scale

In fact (1) and (2) hold **uniformly over all \(c>0\)** for bounded \(a_N\), not just meshes with \(c\) and \(|a_N|/c\) bounded. In particular, if
\[
 e_{Nm}=\eta^{-m}p_m-\mathbf1_{r\mid m}\phi(a_Nm/r),
\]
then the following unrestricted *initial-segment* comparison holds:
\[
 \sup_{T\in\mathbb N,\,T\ge1}\frac rT\sum_{m=1}^T|e_{Nm}|^2\longrightarrow0,
 \qquad
 \sup_{T\ge1}\frac rT\sum_{m=1}^T
 \left||p_m|^2-\mathbf1_{r\mid m}e^{-\sigma^2(a_Nm/r)^2}\right|\longrightarrow0.   \tag{5}
\]
It estimates normalized **time averages** for arbitrarily late horizons; it neither bounds every individual recurrence nor proves control on every short translated window.

**Very long scales.** It remains first to treat \(c_N\to0\) and \(|a_N|/c_N\to\infty\). Write \(D=r/c_N\) (a real time resolution, not the matrix dimension), \(q=e^{-2s/D}\). The normalized positive Poisson statistic \(c_N(1+2L_N(q))\), where \(L_N(q)=\sum_{m\ge1}q^m|p_m|^2\), is a sum by clock-level offset of the kernel \(P_q(\Delta)/D\), with weights \(rn_l n_{l+k}/N^2\) summed over \(l\). This is the [bounded-return Palm escape argument](pell_matched_palm_crossover.md) with the *resolution* \(D\) in the Poisson kernel. The underlying matrix, ranks and actual cloudy angles remain unchanged. We give the essential bounds since \(D\) can greatly exceed \(N\).

For each fixed offset \(k\), the angle is \([(2\pi k+a_N(y'-y))/r]\). After passing to a subsequence with \(a_N\to a\), the averaged product measure of \(y',y\) tends to two independent Gaussian draws, in the precise empirical sense in the Palm proof. The scaled Poisson kernel is uniformly bounded. For bounded \(y,y'\) its peak requires \(|2\pi k+a_N(y'-y)|=O(c_N)\). If \(a\ne0\), the corresponding limiting difference lies at a single point with zero Gaussian mass; if \(a=0,k\ne0\) the peak leaves any compact. If \(a=0,k=0\), use \(|a_N|/c_N\to\infty\) and remove a small neighborhood of zero. Uniform tightness restores the discarded tails. For \(k\ne0\), on \(|a_N(y'-y)|\le\pi |k|\) one has circular separation at least \(\pi|k|/r\), giving the bound \(O_K(c_N^2/k^2)\) on \(P_q/D\); the probability of the complementary event is \(O_p(|k|^{-p})\) uniformly for any fixed \(p\ge2\). Hence the sum over \(|k|>J\) has limsup \(O_p(J^{1-p})\). This proves \(c_NL_N(q)\to0\), uniformly for compact positive \(s\). The reference mass also vanishes: \(c_N\sum_{j\ge1}e^{-\sigma^2 a_N^2j^2}\le Cc_N/|a_N|\), by monotone integral comparison. Both positive masses vanish, so (1) and (2) follow by the triangle inequality. Here convergence is **absolute**, not relative to the small reference.

**Very short scales.** If \(c_N\to\infty\) and \(c_N\le r^2\), let \(\epsilon_N=\max_l|w_l-1|=O(r/N^{2/3})\). For \(v\in[j,j+1]\), use \(|e^{iz}-1|\le |z|\) and the uniform first moments to get
\[
 |d_l(v)|\le C(\epsilon_N+(j+1)/c_N),\qquad |d_l'(v)|\le C/c_N .
\]
The per-cell bound (4), summed with damping, is \(O_K((1+c_N)(\epsilon_N^2+c_N^{-2}))=o(1)\). If \(c_N\ge r^2\), bound both amplitudes by one: \(4c_N e^{-2s c_N/r}/(1-e^{-2s c_N/r})\) bounds (1) and tends to zero uniformly in this range. These alternatives, (3)–(4) for bounded ratios, and the long-scale result cover every sequence of meshes by extraction. A contrary supremum would select a contrary sequence; thus the conclusion is uniform over the positive mesh. Choosing \(c=r/T\) and observing \(e^{-2m/T}\ge e^{-2}\) on \([1,T]\) proves (5).

For any fixed nonzero integer multipliers \(k_1,\ldots,k_h\), the same uniform initial-segment squared-error comparison holds for the **product of signed normalized traces** at \(k_1m,\ldots,k_hm\), versus the product of their individual comparison amplitudes (interpret negative powers by conjugation). Each pullback error obeys \((r/T)\sum_{m\le T}|e_{N,k_jm}|^2\le |k_j|\sup_H(r/H)\sum_{n\le H}|e_{Nn}|^2\). Telescope the product, since all factors have modulus at most one. This describes fixed commensurate time rays, not unrestricted joint traces or a BGS universality hierarchy.

For windows starting at \(M\le C T\) the nonnegative errors are likewise bounded by the prefix at \(M+T\). No uniform assertion for *arbitrary* translated windows of length \(r\) is possible when \(a_N\ne0\): for each fixed finite matrix, arbitrarily late powers \(U^{jr}\) recur arbitrarily close to the identity on the compact eigenphase torus, while \(\phi(a_N j)\to0\). Such a window can contain a near-unit mismatch at one return. This countercheck is consistent with all prefix and Abel statements.

### Profile-independent formulation

The all-window argument is not inherently Gaussian. Take any spectra labeled, up to a common rotation, as \(2\pi l/r+(a_N/r)y_{li}\) with \(r\to\infty\), bounded real \(a_N\), \(w_l=rn_l/N\), and \(\sum_l(w_l-1)^2\to0\). Suppose the empirical colored laws have a uniformly bounded absolute moment of some order \(p>1\) and converge in average bounded-Lipschitz distance to one **atomless** law \(\gamma\). Then (1), (2) and (5) hold with \(\phi(u)=\int e^{iuy}\,d\gamma(y)\) and reference energy \(|\phi|^2\). The rank condition implies \(\max_l|w_l-1|\to0\). No factorization of a joint spectrum, Gaussian tails, or independent eigenvalues is part of these hypotheses.

For the bounded ratios the first-moment tails and Parseval proof are unchanged. In the case \(c\to0, |a_N|/c\to\infty\), the actual Poisson proof uses only absence of atoms in a difference of two independent draws and summability of \(k^{-p}\). For the reference, with \(Y,Y'\) independent with law \(\gamma\), the exact positive Poisson representation is
\[
 c\left(1+2\sum_{j\ge1}e^{-2scj}|\phi(a_Nj)|^2\right)
 =\mathbb E\,[cP_{e^{-2sc}}(a_N(Y-Y'))].
\]
After restricting to bounded \(Y,Y'\), only finitely many multiples of \(2\pi\) can be approached. For \(a_N\to a\ne0\) their preimages have zero difference mass; for \(a_N\to0\) only zero remains and \(|a_N|/c\to\infty\) excludes everything outside a shrinking neighborhood of it. Uniform boundedness of the scaled kernel and tightness finish the estimate. This reasoning does not assume pointwise decay of \(\phi\) at infinity.

For the short-scale estimate one need not even require \(r\max|w_l-1|^2\to0\): after averaging (4), use \(\bar\epsilon^2=r^{-1}\sum_l(w_l-1)^2\) in place of its squared maximum. All positive-time samples have \(v_m\ge c/r\); reserve the factor \(e^{-s c/r}\) and use the other half of the damping in the sum of cell bounds. The bound is then \(O_K((1+c)e^{-s c/r}(\bar\epsilon^2+c^{-2}))=o(1)\) for \(c\to\infty\), since \(\sup_c(1+c)e^{-s c/r}=O_K(r)\). In the actual Pell application all these abstract hypotheses were established by the arithmetic and phase-matching inputs; in particular this generalization does not extend the fixed physical coupling range.

Atomlessness in this last, unrestricted-scale assertion cannot simply be dropped. As a control, put two eigenangles at \(2\pi l/r\pm r^{-2}\) in each of \(r\) exact equal-rank levels, take \(a_N=1\), and let \(r\to\infty\). All colored velocity laws tend to \(\delta_0\) and all their moments are bounded. The trace is nevertheless \(p_m=\mathbf1_{r\mid m}\cos(m/r^2)\), whereas the putative all-time reference would be \(\mathbf1_{r\mid m}\). At \(T=r^2\) the normalized prefix error tends to \(\int_0^1(1-\cos v)^2\,dv>0\). This is an analytical counterexample to removing atomlessness, not an alternative to the original Pell family.
