# Finite microscopic phase counts and a positive nonlinear band for the fixed map

**Claim:** BGS-TRACE-1013.

The exact anchors are [FM-001](fixed_model_symmetry_theorem.md), [TRACE-807](physical_native_41_cayley_spectral_barriers.md), [TRACE-997](native_multicut_fixed_angular_transport_through32.md), and [TRACE-1005](native_projective_phase_independence.md).

## Statement and scope

Let \(p=41\), \(N=p^n\) with \(n=30,31,32\), and let \(U_N\) be the original zero-character fixed-coupling propagator at \(\tau=10^{-80}\). Angles in this note are in radians except where the normalized circular transport metric is explicitly in turns. Put
\[
  w(t)=(4-16|t-3/2|)_+^2,\qquad
  V_N=\sum_{m\ge1}w(m/N)|\operatorname{tr}_N U_N^m|^2,\qquad
  \operatorname{tr}_N=N^{-1}\operatorname{Tr}.
\]
There are three separate finite assertions.

1. For actual ordered phase differences in the window \(0<|\theta|_{\mathbb T}\le 0.1/N\), their number \(E_{0.1}\) obeys \(6.1329N<E_{0.1}<7.598802N\) at each of these three dimensions.
2. In the exact primitive one-arm contact expansion of the original tent, take all words with at least two returns and at least one true nonzero spectral contact of circular angular magnitude \(<10^6/N\). Their signed sum, with no contact-length exclusion and with the original normalized crossed sensor trace, is strictly greater than \(1.20,1.20,0.62\) at \(n=30,31,32\), respectively.
3. At the different microscopic cutoff \(0<|\theta|<2000/N\), the same at-least-one-contact nonlinear selection is strictly greater than \(0.61,0.61,0.03\), respectively. See [the tighter-radius calculation](native_finite_microscopic_positive_A2000_appendix.md) for a separate two-sided mass and exact kernel transfer proof.

Assertions 2 and 3 concern different word selections; no monotonicity of the signed sum with radius is asserted. Neither concerns the much narrower count-only cutoff in 1. None of the assertions concerns \(n=33\), an asymptotic sequence, the full first-return sign, or the limiting value of \(V_N\).

## Exact finite transport inputs

Use the original projected map and actual angular comparison of TRACE-997, [finite multicut transport](native_multicut_fixed_angular_transport_through32.md). The true \(W_1\) cost in turns to the common-phase bare dilation grid is \(<c_n/T\), where \(T=5N/p\) and
\[
(c_{30},c_{31},c_{32})=(1345/10^{12},353/10^9,965/10^7).
\]
From TRACE-807, [finite dilation and spectral barriers, Section 2](physical_native_41_cayley_spectral_barriers.md), the multiplicity at the \(j\)-th of \(T\) nodes is
\[
 d_j=8s_j+\mathbf1_{j=0},\qquad s_j=\sum_{r=0}^{n-1}\mathbf1_{p^r\mid j}.
\]
Transport can be realized by a permutation of the atom labels of the two uniform measures, with multiplicity included. Indeed an optimum on the doubly stochastic polytope occurs at a permutation: any positive alternating cycle in a nonpermutation allows a perturbation with either sign, and an endpoint drops at least one edge. Write \(j_a/T\) for the bare node assigned to actual eigenlabel \(a\), after aligning the common scalar, and \(q_a=T d_{\mathbb T}^{\rm turns}(\theta_a/(2\pi),\bar\theta_a/(2\pi))\), so \(\sum_a q_a<c_nN\). Distinct actual phases and ordered nonzero gaps are simple as in TRACE-1005, [native phase independence](native_projective_phase_independence.md).

### Counting without replacing actual labels by the bare grid

If the true gap of a pair is at most \(x/N\), the bare circular index distance \(D\) satisfies \(D\le q_a+q_b+\varepsilon_x\), where \(\varepsilon_x=5x/(82\pi)\). At \(x=0.1\), \(\varepsilon_x=5/(820\pi)<1/500\). Assign each unordered pair with \(D\ge1\) to its more displaced endpoint \(a\), with a deterministic tie convention. Such an endpoint has \(q_a\ge(1-\varepsilon_x)/2\); the number of labels at distinct eligible bare centers is bounded by \(2d_{\max}\lfloor2q_a+\varepsilon_x\rfloor\), also for a cyclic wrap, with \(d_{\max}=8n+1\le257\). Counting both orientations gives at most \(8d_{\max}c_n N/(1-\varepsilon_x)\) cross-center pairs. At the same center, exact multiplicity gives
\[
 \sum_j d_j(d_j-1)=\frac{37}{5}(N-1).
\]
To see this, \(\sum_j s_j^2=T\sum_{r=0}^{n-1}(2r+1)p^{-r}\); the full series is \(p(p+1)/(p-1)^2\) and, after multiplying its tail by \(64T\), the omitted piece is \(16n+42/5\). Add the central \(16n+1\) and subtract \(N\). For the lower count designate eight labels at every center. A failing unordered pair there must have \(q_a+q_b>\varepsilon_x\); each displacement is charged at most seven times, so at most \(14c_nN/\varepsilon_x\) of the initial \(56T\) ordered pairs can fail. The rational bounds \(\pi>31/10\), \(\pi<22/7\) give the announced strict upper and lower endpoints, checked in the companion.

We also need all radii at once. Let \(\nu_N\) be the actual normalized ordered gap measure, now **including** the diagonal. Set \(J=\lceil\varepsilon_x\rceil\). For \(D\le J\), each bare cyclic shift contributes at most \(\sum_j d_jd_{j+l}\le\sum_jd_j^2<8.401N\). There are at most \(2J+1\le2\varepsilon_x+3\) offsets, counting any duplicates harmlessly. For \(D>J\), assign the larger displacement as above: the eligible extra centers are at most \(2\max(0,\lfloor 2q_a+\varepsilon_x\rfloor-J)\le4q_a\), so the ordered count is below \(8d_{\max}c_nN<0.199N\). Since \(\pi>3\), this proves
\[
  \nu_N(|\theta|_{\mathbb T}\le x/N)\le(26+0.35x)/N.
\]
It extends beyond the maximum angle by the trivial mass bound if needed. Consequently, with \(A_0=10^6,\ \Delta=A_0/N\), dyadic shells give
\[
 I_\Delta=\int_{|\theta|\ge\Delta}|\theta|^{-2}\,d\nu_N
       \le \frac{35}{N\Delta^2}+\frac{1.4}{\Delta}
       =N(35/A_0^2+1.4/A_0).
\]
The two constants come from \(26\sum_{j\ge0}4^{-j}<35\) and \(0.35\cdot2\sum_{j\ge0}2^{-j}=1.4\).

## Exact nonlinear contact selection

On the two-arm Liouville space evolve \(V=\operatorname{Ad}_{U_N}\otimes I\), the second arm a spectator. Let \(D_\times\) project onto crossed coordinates \((x,y;y,x)\), let \(\Pi\) average the simultaneous translations by \((N/p)\mathbb Z_N\) on all four positions, and \(P=D_\times(I-\Pi)\), of rank \(d=(40/41)N^2\). The crossed support is translation-invariant. Put \(M(d\theta)=P E_V(d\theta)P\). The normalized trace of \(M\) is precisely \(\nu_N\): before the primitive projection the mark \((a,b)\) has crossed intensity \(|\psi_a(x)|^2|\psi_b(y)|^2\) and total trace one. All nonidentity simultaneous translations have zero trace in this computation because the spectator position labels do not change under \(V\). The common factor \(40/41\) then cancels on dividing by \(d\). In particular \(B=M(\{0\})\) has normalized trace \(1/N\).

On the disk put \(k_\theta(z)=ze^{i\theta}/(1-ze^{i\theta})\), \(C=I_P+\int k_\theta M(d\theta)\), and let \(C_f\) omit only \(0<|\theta|<\Delta\), retaining \(B\). For either contact function set \(H=I-C^{-1}\). It has no constant coefficient, and
\[
 C-2I+C^{-1}=\sum_{j\ge2}H^j
\]
coefficientwise. Therefore subtracting the far version gives exactly the class of nonlinear words that contain at least one nonzero near contact, not a linear marking or an incomplete return depth. Write \(\mathcal L_N f=\sum_m w(m/N)[z^m]f\) and normalize every compressed trace by \(d\). The signed raw full contact band is exactly \(V_N\). Simultaneous adjoint on the two arms makes full and symmetric selected time traces real; alternatively all bounds may be taken on the real parts.

### The original squared-tent test has norm at most sixteen

Let \(N=4h+1\), \(c=3N/2\), and \(a_m=(16/N)(h+1/4-|m-c|)_+\). At half-integer distances the last tent is exactly the mixture with weights \(1/4,3/4\) of the tents of radii \(h-1/2,h+1/2\), respectively. These integer-sampled tents are translates of consecutive-block convolution counts for lengths \(h-1,h\) and \(h,h+1\). Their normalized circle Fourier \(L^1\) norms are bounded by \(\sqrt{(h-1)h}\) and \(\sqrt{h(h+1)}\) by Cauchy. By AM–GM the mixture times \(16/N\) costs at most 4. Squaring the samples corresponds to convolution of the two periodic Fourier kernels with normalized Haar measure; hence \(F_N(\alpha)=\sum_m w(m/N)e^{-im\alpha}\) satisfies \(\|F_N\|_1\le16\) with the original test. Radial coefficient pairing uses this unweighted kernel, inserts \(\rho^m\) at each of the finitely many tested dates, and then takes \(\rho\uparrow1\) at fixed N. Accretivity \(C+C^\ast\succeq I_P\) implies \(\|I-C^{-1}\|\le1\) through \(I-H^\ast H=C^{-\ast}(C+C^\ast-I_P)C^{-1}\). Thus the signed full nonlinear band is \(\ge V_N-16\).

### Finite trace-ideal stationary/far comparison

Put \(A=I_P-\tfrac12 M_f(\mathbb T)+\tfrac i2\int_f\cot(\theta/2)M(d\theta)\) and \(C_e=A+Bz/(1-z)\). Exact positivity gives \(A+A^\ast-B\succeq I_P\), and both \(H_f,H_e\) are Schur. On \(|\alpha|\le a=\Delta/4\), \(z=\rho e^{i\alpha}\), for \(\rho\) sufficiently close to one we have \(|1-z|<|1-e^{i\theta}|/2\) on the far region. The scalar resolvent difference is then at most \(5|1-z|/|\theta|^2\). Positivity and the normalized spectral trace measure show \(\|C_f-C_e\|_{1,\mathrm{norm}}\le5 I_\Delta |1-z|\); accretivity gives inverse loss at most four, with no operator-norm density assumption on an angular shell. Consequently the paired core cost is at most \(20 I_\Delta\int_{|\alpha|\le a}|F_N(\alpha)||\alpha|d\alpha/(2\pi)\) after the radial limit.

The second finite differences of the original squared tent have total absolute mass at most \(512/N\) (integrate the differences of \(w'\), of variation 512). Also \(|F_N|\le40N\) by support and height. On the core \(|\alpha|\le a<.01\), \(|1-e^{i\alpha}|\ge .99|\alpha|\). Integration from \(0\) to \(1/N\), then from \(1/N\) to \(a\), gives core angular moment \(\le[7+175\log(A_0/4)]/N\). The tail has normalized \(L^1\) at most \((256/(\pi N))\cot(a/2)\le512/(\pi N a)\) by exact \(\sin^{-2}\) integration; the two Schur factors therefore cost \(<1368/A_0\). The raw far contact contribution is at most \(1280 I_\Delta/N\), since the global chord bound yields \(|F_N(\theta)|\le1280/(N\theta^2)\).

The effective coefficient at date \(m\ge1\) is \(X S^{m-1}Y\), with \(X=A^{-1}B^{1/2}\), \(Y=B^{1/2}A^{-1}\), \(S=I_P-B^{1/2}A^{-1}B^{1/2}\), by the resolvent identity for \(C_e\). Exact positivity gives \(X^\ast X\preceq I-S^\ast S\) and \(YY^\ast\preceq I-SS^\ast\). Factor its trace at each of the \(m\) cuts, apply Hilbert–Schmidt Cauchy–Schwarz across all cuts and telescope both defect sums. This yields \(m|\operatorname{Tr}(X S^{m-1}Y)|\le d\), without diagonalizing \(A\). Thus the effective linear band is bounded above in modulus by \(\sum_mw(m/N)/m\le312/175+28/N\). Indeed the symmetric normalized squared-tent variance about \(3/2\) is \(1/160\); for \(x=(t-3/2)/(3/2)\) use \((1-x^2)^{-1}\le1+(36/35)x^2\) and \(\int w=8/3\), then use \(\operatorname{Var}(w/t)<28\). Stationary raw band is \(\le8/3+32/N\).

Combining the far upper bound with the full lower bound, the selected near multireturn subtotal is at least
\[
 V_N-16-\frac83-\frac{312}{175}
 -(20[7+175\log(A_0/4)]+1280)(35/A_0^2+1.4/A_0)
 -1368/A_0-60/N.
\]
For \(A_0=10^6\) the last three angular/Riemann corrections total \(<0.0671\); the directed guard replaces the logarithm by 13.

## Finite raw lower clocks and arithmetic closure

Use the disjoint bare layers \(m=kT/p^j\) for \(j=0,1\) on the original tent, excluding \(p\mid k\) when \(j=1\). Fourier summation of the exact multiplicity formula above gives bare normalized modulus \(p^{-j}\). From the true \(W_1\) transport in turns, the actual modulus is at least \(p^{-j}(1-(44/7)c_n k)\), positive at every retained clock. Writing \(P_j=p^{j+1}\), the corresponding exact squared tent weight is \((4P_j-8|10k-3P_j|)^2/P_j^2\). The companion sums 4 and 164 clocks at each size and obtains lower \(V_N\) floors \(2172712406,2172481347,2114292525\) in units \(10^{-8}\). The exact conservative lower floors for the nonlinear selected near sum are \(1210542608,1208232018,626343798\) in units \(10^{-9}\). These imply the three strict bounds in the statement. Neither the bare clock data nor the count was substituted for the actual nonlinear inverse; they supply only the finite raw lower bound and trace measure upper bound, respectively.

## Independent shorter-cutoff refinement

A [technical appendix](native_finite_microscopic_positive_A2000_appendix.md) proves a separate pointwise selected lower bound at 2000/N. This is not a monotone comparison with the two radii used above; the tiny-gap statement remains a count only.


## Sharpened finite estimates

At the same three literal levels, the tiny ordered distinct nonzero count divided by $N$ is strictly between $(6.82926,7.400000001)$, $(6.82926,7.400001)$ and $(6.6105,7.416)$ respectively. The complete raw statistic has strict lower bounds $21.74011,21.73752,21.45230$; the selected signed nonlinear band at radius $10^6/N$ has lower bounds $1.2235,1.2209,0.9356$. The separate $2000/N$ estimate is unchanged; neither the tiny signed band nor a limiting result follows. See the [complete refinement and its reproducible directed arithmetic](native_finite_transport_refinement_through32.md).

## Complete two-sided raw finite refinement

The [full finite comparison](native_finite_raw_two_sided_through32.md), using the same literal map, tent and three dimensions, proves strict two-sided enclosures for the **complete unmarked raw** statistic: $(21.740141044801,21.740141045242)$, $(21.740140428751,21.740175765459)$ and $(21.714780514765,24.844021283391)$ in order. Unlike the selected nonlinear statistic, this upper includes all tested clocks and every ordered spectral pair. The real paired kernel and exact primitive Weyl cancellation remove the leading static term on the divisible-by-five clocks; a second-order comparison on all nontrivial bare layers improves the lower estimate. Substituting the new raw lower bounds in the previously proved selected-band transfer gives strict selected lower bounds $1.223559593077,1.223558977027,1.198199063041$ at the unchanged radius $10^6/N$. No cutoff monotonicity or asymptotic assertion is made.

## Sharper complete raw upper

The [occupied-comb upper refinement](native_finite_raw_occupied_upper_through32.md) improves the complete unmarked raw upper endpoints at the same literal three levels to $21.740141044845,21.740143456586,21.950785225255$. Prior all-layer lower endpoints and their downstream selected and balanced assertions remain valid. This uses the one-sided sign at equal bare centers, the sharper discrete atom-smooth derivative estimate, the actual bare occupancy and the separated dynamic/static linear costs. No claim about the infinite tower is made.

## Audited mixed-moment refinement of the full finite upper

The [mixed-moment upper refinement](native_finite_raw_mixed_upper_through32.md) freshly replays the preceding upper and verifies its one-sided equal-bare-center remainder, including why it cannot give an absolute or lower bound. The complete unmarked raw upper is strengthened at the same literal three levels to $21.740141044832$, $21.740142454080$, and $21.864331842276$. This uses the extended middle occupied-row bound, exact mixed L1/L2 allocation and signed uniform-longest-clock cancellation in the dynamic linear part. All prior lower consequences remain valid; the result is finite only.
