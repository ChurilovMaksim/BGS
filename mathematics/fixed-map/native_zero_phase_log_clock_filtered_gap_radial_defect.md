# Physically filtered native gap detector: global quadratic-log radial defect and full signed angular transfer

**Registry:** BGS-TRACE-1292.

**Theorem.** For the literal fixed map at \(\tau=10^{-80}\), \(N=41^n\), on normalized Hilbert--Schmidt matrices let \(Q_1=\operatorname{Ad} U_N\), \(w=W_{(1,-2)}\) as in the actual rank-one radial pole theorem, and \(J=\lfloor c_0\log N\rfloor\) for a sufficiently small fixed \(c_0>0\). Define exact physical zero-phase sine averaging
\[
 V_N=\sum_{j=0}^{J-1}b_j Q_1^jw,\qquad
 b_j=\sqrt{2/(J+1)}\,\sin(\pi(j+1)/(J+1)),\quad h_N=V_N/\|V_N\|.
\]
This construction is not a chosen spectral eigenvector and uses only signed finite physical iterates of one fixed Weyl operator. The cyclic space of \(h_N\) equals that of \(w\), including all \(N(N-1)\) distinct nonstationary directed gaps and \(b_N\in\{0,1\}\) stationary line. For the actual rank-one exterior compression \(F_N^{(h)}\) of \(Q_1\) on this same cyclic space, its eigenvalues \(\eta_j^{(h)}\) satisfy \(0<|\eta_j^{(h)}|<1\) and
\[
 \sum_j-\log|\eta_j^{(h)}|=O((\log N)^{-2}).
\]
Consequently the number of exterior poles at radial depth at least \(c/N\) is globally \(O_c(N/(\log N)^2)\). The full signed canonical statistic has the exterior angular representation
\[
 N^{-2}\sum_m w_0(m/N)|\operatorname{Tr}U_N^m|^2
  ={N-b_N\over N^2}K_N(1)
      +N^{-2}\sum_j K_N(\eta_j^{(h)}/|\eta_j^{(h)}|)
      +O((\log N)^{-2}+(\log N)/N)
\]
for each fixed compactly supported Lipschitz weight \(w_0\) on a positive \(m/N\) band, \(K_N(z)=\sum_m w_0(m/N)z^m\). No boundedness of the full statistic is assumed. The actual cyclic gap count and these projected pole angles also agree on every smooth microscopic test with additive \(O_\Psi(N/(\log N)^2+1)\), uniformly in the center. For hard intervals of bounded unfolded width the interval squeeze can use arbitrary unfolded slack \(2\delta_N\), \(0<\delta_N\le1\), with additive \(O(N/(\delta_N(\log N)^2)+1)\). This provides a more global and faster radial bound than the earlier fixed-detector theorem, but is deliberately for a different physically time-filtered detector. It does not evaluate the signed angular sum.

## 1. Uniform true finite Gram and zero-phase quasimode

For the fixed Weyl \(w\), the actual correlation sequence \(c_{Nm}=\langle w,Q_1^m w\rangle\) converges to the classical \(c_m\). The independently audited explicit classical Fourier isolation gives \(|c_1|<.1\tau\), \(\sum_{m\ge2}\lambda^m|c_m|<10^{55}\tau^2\), \(c_0=1\) (here the correlation at index zero, not the clock choice), and \(c_{-m}=\overline{c_m}\). The actual finite \(H^3\) Egorov comparison for this very fixed Fourier mode through sufficiently small \(c_0\log N\) gives \(\sup_{0\le m\le J}|c_{Nm}-c_m|=O(N^{-d})\), some \(d>0\), as already proved for the fixed-detector radial theorem. For the exact family \((Q_1^jw)_{j=0}^J\), the Toeplitz Gram has entries \(c_{N,j'-j}\) under the conjugate-linear-first convention. Every off-diagonal row absolute sum is at most
\[
 2\sum_{m=1}^J|c_m|+C J N^{-d}<1/10
\]
for large \(N\) at the literal pin. This is not asserted to tend to zero in \(N\), since \(\tau\) is fixed; the uniform positive Gram margins \(0.9I\le G_N\le1.1I\) suffice. The raw sine coefficient vector has \(\sum b_j^2=1\); its exact finite physical synthesis hence has norm bounded above and below uniformly. Put \(b_{-1}=b_J=0\). The exact difference \((Q_1-I)V_N\) is the same synthesis through index \(J\) with coefficients \(b_{j-1}-b_j\), whose squared Euclidean norm equals \(2-2\cos(\pi/(J+1))=O(J^{-2})\). Thus \(\|(Q_1-I)h_N\|^2\le C/J^2\), and \(\Re\langle h_N,Q_1h_N\rangle=1-\|(Q_1-I)h_N\|^2/2\ge1-C/J^2\). The first true return scalar \(C_N^{(h)}\) is nonzero and \(1-|C_N^{(h)}|\le C/J^2\), with no asymptotic angle information assumed.

## 2. Exact full gap visibility without a spectral-choice detector

Let \(p_J(z)=\sum_{j=0}^{J-1}b_j z^j\). Its coefficients are algebraic (sines of rational multiples of \(\pi\), algebraic square root); its degree is \(J-1\), and \(p_J(1)>0\). By earlier actual two-transitive Floquet monodromy and signed charge distinction, \(w\) has nonzero components in every directed nonstationary gap eigenline. Suppose \(p_J(\lambda_i/\lambda_j)=0\) for some \(i\ne j\) at the literal actual pin. In the exact algebraic Floquet family over the secular phase torus with algebraically independent evaluation variables, this is a field identity: denominators \(\lambda_j\) nonzero and evaluation embeds the relevant algebraic splitting field. Since the polynomial coefficients are algebraic constants, continuation under the two-transitive monodromy sends the identity to \(p_J(\lambda_a/\lambda_b)=0\) for every \(a\ne b\). Evaluating back at the literal pin yields \(N(N-1)\) distinct roots of a fixed nonzero degree-\((J-1)\) polynomial at that N, impossible when \(J<N(N-1)\). No assertion that the ratio is transcendental beyond this degree obstruction is needed. The stationary eigenspace component (if nonzero) is multiplied by \(p_J(1)\ne0\). Therefore the cyclic space of \(p_J(Q_1)w\) equals that of \(w\) exactly. Normalization changes no visibility. In particular no random vector or spectral adaptation is used.

## 3. Global radial budget and signed transfer

Use the exact rank-one unitary block identity on this cyclic space, first block spanned by \(h_N\) and exterior \(F_N^{(h)}\). Stability on the cyclic complement holds by the standard equality-in-contraction argument. The scalar return inner function has \(R_N^{(h)}(z)/z\) a finite Blaschke product with zeros \(\overline{\eta_j^{(h)}}\), value at zero \(C_N^{(h)}\). Consequently all exterior eigenvalues are nonzero and
\[
 \sum_j-\log|\eta_j^{(h)}|=-\log|C_N^{(h)}|
       \le -\log(1-C/J^2)\le C'/J^2.
\]
Every pole of radius at most \(e^{-c/N}\) contributes at least \(c/N\) to this sum, giving the global incoming count. In contrast with the strict fixed detector's nontrivial limiting radial density, here the total deficit tends to zero because the detector is time-filtered.

The same determinant identity yields the exact power-difference coefficients of the analytic log \(-\log(1-R_N^{(h)}(z))\), whose imaginary part is universally bounded by \(\pi/2\) since return magnitude is at most \(|z|\). The kernel variation argument of the fixed-detector theorem (sampled \(m w_0(m/N)\) size \(O(N^2)\), variation \(O(N)\), Fourier \(L^1=O(N\log N)\)) gives the full signed trace comparison with exterior eigenvalues \(\eta_j^{(h)}\), additive \(O(\log N/N)\) after normalization. Add unchanged dark stationarity \(N-b_N\). Moreover \(\sup_{r,\theta}|\partial_r K_N(re^{i\theta})|\le\sum_m m|w_0(m/N)|=O(N^2)\); summing all radial differences with \(1-r\le-\log r\) gives normalized error \(O(J^{-2})\), globally without a local arc split. This proves the claimed canonical angular transfer.

## 4. Positive microscopic counts without local radial budget assumptions

For any compact \(C^2\) (or smooth) real test \(\Psi\) on unfolded angles, periodize \(\Psi(N(\theta-\theta_0+2\pi l))\) on the circle. Its Fourier coefficients are \(e^{-im\theta_0}\widehat\Psi(m/N)/(2\pi N)\) using the unnormalized real-line transform. A sufficiently smooth compact test has \(\sum_m |m|\,|\widehat\Psi(m/N)|/N=O_\Psi(N)\); for definiteness take \(C_c^3\) or smooth, or use the symmetric Poisson difference estimate for \(C_c^2\). The normalized unit-circle Poisson integral of this test at \(re^{i\arg a}\) then differs from evaluation on the boundary angle by at most \(C_\Psi N(1-r)\) (direct Fourier multiplier \(r^{|m|}\)). For \(C_c^2\) one can instead use symmetrized second differences: at angular offset \(s\) the second difference is bounded by \(C_\Psi\min(1,N^2s^2)\). The Poisson density is bounded by \(C(1-r)/((1-r)^2+s^2)\), for \(r\ge1/2\), hence its integral against this bound is \(O_\Psi(N(1-r))\); \(r<1/2\) is trivial. Summing yields \(O_\Psi(N/J^2)\) by the global budget. Exact cyclic eigenangle crossings \(R_N^{(h)}(e^{i\theta})=1\) have cumulative discrepancy at most two relative to the integrated boundary phase derivative \(1+\sum_j P_{\overline{\eta_j^{(h)}}}(\theta)\). Stieltjes integration and uniformly bounded test variation introduce error \(O_\Psi(1)\); the additional constant background has test integral \(O(N^{-1})\). Reflect angles to the actual gap convention. All bounds hold uniformly in \(\theta_0\).

For a hard interval of fixed bounded unfolded width, take upper/lower positive convolved interval indicators with erosion/enlargement \(\delta_N\) and smooth mollifier of support \(\delta_N/2\). Their variation is at most two, and they squeeze the original indicator between intervals with unfolded endpoint slack \(2\delta_N\). Their Fourier transforms are \(\widehat{\mathbf1_I}(s)\widehat\chi(\delta_N s/2)\). Uniformly for bounded intervals \(|s\widehat{\mathbf1_I}(s)|\le C\min(|s|,1)\); the mollifier gives Schwartz decay in \(\delta_N|s|\). The radial comparison constant is therefore \(O(N/\delta_N)\), not the weaker \(O(N/\delta_N^2)\) obtained from a generic derivative bound: \(\sum_m(|m|/N)|\widehat{\mathbf1_I}(m/N)\widehat\chi(\delta_N m/(2N))|\le C N/\delta_N\), including fixed constants for \(\delta_N\le1\). The total radial sum and bounded variation give the stated squeeze error. For example \(\delta_N=(\log N)^{-1}\) gives angular slack \(2/(N\log N)\) and additive \(O(N/\log N)\), with no endpoint uniform integrability assumption.

## Boundary and priority
This is a dimension-dependent detector with explicitly prescribed zero-phase physical time filter of logarithmic length, not an arbitrary spectral-vector existence result or the original fixed detector. The proof uses the verified actual fixed-Weyl Gram, exact monodromy nonvanishing, and a general finite unitary sine-window/determinant mechanism that applies wherever one has a global short-time Gram guard and polynomial-filter spectral visibility. The improved global radial control does not determine the unweighted angular distribution; indeed detector choice changes radial laws without changing the original gap spectrum. No canonical BGS limit, even one-sided sign, is inferred. A much stronger result would be actual fixed-phase Gram control through polynomially growing clocks or direct microscopic angular law. No recursive fragmentation into papers intended. Independent audit requested.

## 5. Near-zero phase-selected Heisenberg-length physical filter (separate detector)

The zero-phase selection in the preceding theorem uses only logarithmic clocks. A different, algebraically prescribed grid phase selection allows much longer physical sine filters and a genuinely sharper uniform radial-depth result. For the literal fixed \(w\) let \(L=\lfloor c_0\log N\rfloor\) (the rigorously controlled Gram clock) and take \(J=N\), with sine coefficients \(b_j\) as in §1 but length J. Let \(M=2J+3\) and \(\theta_q=2\pi q/M\), \(0\le q<M\). There exists a grid phase \(|\theta_q|_{\mathbb T}\le C/L\) for which the explicit physical filter \(V_q=\sum_{j<J}b_j e^{-ij\theta_q}Q_1^jw\), normalized to \(h_q\), satisfies
\[
  \|(Q_1-e^{i\theta_q})h_q\|^2\le C L/J^2,\qquad
  \sum_j-\log|\eta_j^{(q)}|\le C L/J^2=O(\log N/N^2).
\]
In particular every exterior pole of this cyclic deletion has radial depth \(O(\log N/N^2)=o(1/N)\). This is an existence result for a phase-selected physical filter, not an actual numerical run or a fixed zero-phase statement at length \(N\). The grid is algebraic and all true nonstationary gap eigenlines remain visible by §2 because its polynomial degree \(J-1=N-1<N(N-1)\) and coefficients algebraic. A minor stationary nuance: for a selected nonzero grid phase, \(p_J(e^{-i\theta_q})\) could vanish, so either include/exclude that one stationary line; this changes dark stationarity by at most one. To preserve it if desired, restrict the grid to phases where \(p_J(e^{-i\theta_q})\ne0\); rather than discard potentially many points, use a small algebraic rational perturbation of the coefficient \(b_0\) (at most \(J^{-3}\)) to avoid the finitely many forbidden values after selecting the good grid phase. This perturbation must be made relative to the norm of the raw filter. An easier deterministic choice is to perturb after selection by an algebraic rational magnitude \(<J^{-3}\min(1,\|V_q\|)\), whose existence follows by density of rationals. It preserves the ratio bound by the exact operator norm at most two and leaves the other constraints intact. Either method is sufficient for the asymptotic conclusion; below we use the first option of allowing the one-dimensional stationarity difference.

Here are all estimates. Let \(\mu_N\) denote the true spectral probability of the original fixed detector \(w\). For any translated center \(\theta\), its convolution with the normalized Fejér kernel \(F_L=L^{-1}|\sum_{j=0}^{L-1}e^{ijx}|^2\) obeys \(0.9\le\int F_L(\phi-\theta)d\mu_N(\phi)\le1.1\), by the same uniform Gram estimate as §1 or its Fourier coefficient sum. Since \(F_L(x)\ge cL\) on \(|x|\le1/L\), every arc of radius \(1/L\) has \(\mu_N\)-mass at most \(C/L\), uniformly. On the other hand \(F_L(x)\le C\min(L,1/(L|x|_{\mathbb T}^2))\). Cover the region \(|x|_{\mathbb T}\ge A/L\) by consecutive width-\(1/L\) arcs, on the \(k\)-th of which this bound is \(CL/k^2\). The previous mass cap gives tail at most \(C\sum_{k\ge A-1}k^{-2}\le C'/A\). Choose a fixed A sufficiently large. Positivity, the lower convolution bound at zero, and \(F_L\le L\) yield \(\mu_N(|\phi|_{\mathbb T}\le A/L)\ge c/L\).

For every \(\phi\), exact grid Parseval gives \(M^{-1}\sum_q|p_J(e^{i(\phi-\theta_q)})|^2=1\). The sine coefficients have total variation with zero endpoints at most \(C/\sqrt J\); one Abel summation gives \(|p_J(e^{it})|\le C/(\sqrt J |1-e^{it}|)\). When \(|\phi|_{\mathbb T}\le A/L\), the grid points \(|\theta_q|_{\mathbb T}>2A/L\) lie at circular distance at least \(A/L\) from \(\phi\). The uniform spacing \(2\pi/M\) and decreasing inverse-square envelope give
\[
 M^{-1}\sum_{|\theta_q|_{\mathbb T}>2A/L}|p_J(e^{i(\phi-\theta_q)})|^2
  \le {C\over J}\Big( {L^2\over M A^2}+{L\over A}\Big)
  =O(L/J).
\]
For \(J=N\gg L\), at least half the exact grid mass is consequently inside the near-zero phase set, for every \(\phi\) in the preceding detector arc. Integrate against \(\mu_N\). This proves \(M^{-1}\sum_{|\theta_q|\le2A/L}\|V_q\|^2\ge c/L\). On the entire grid the exact coefficient difference and discrete Parseval give \(M^{-1}\sum_q\|(Q_1-e^{i\theta_q})V_q\|^2=2-2\cos(\pi/(J+1))=O(J^{-2})\); this uses only orthogonal characters in the grid, not a long-time Gram assumption. The ratio averaging therefore supplies a nonzero near-zero-phase filter with normalized residual \(O(\sqrt L/J)\), as claimed. The resulting first return has \(|C|\ge\Re(e^{-i\theta_q}C)\ge 1-CL/J^2\). Apply the same exact scalar Blaschke formula to prove the total radial bound.

For this detector, the signed canonical angular comparison is \(O(\log N/N + L/J^2)\), the analytic-log contribution now dominates. The positive smooth microscopic count discrepancy is \(O(NL/J^2+1)=O(1)\), uniformly in the angle center, by the global radial derivative and exact phase crossing. Hard-count squeeze for intervals of bounded unfolded width has additive \(O(NL/(\delta_N J^2)+1)\) using §4: for example \(\delta_N=(\log N/N)^{1/2}\to0\) gives additive \(O(1)\), with upper/lower endpoint slack \(2\delta_N/N\) in ordinary angular units. This interval comparison still cannot discard endpoint counts without regularity. Neither the global phase-grid ratio argument in isolation (which applies to every unitary) nor this actual near-zero localized refinement computes the original angular law. The native input is the nonvanishing cyclic gap detector, quantitative log-clock Gram, and uniform small-angle spectral mass guard; the phase-selected filter only provides quantitative radial projection. Independent audit requested.


# Actual Heisenberg-length physical rank-one detector: labelled microscopic angular transport with no count loss

**Theorem.** For the literal 41-power map, let \(Q=\operatorname{Ad}U_N\) and \(w=W_{(1,-2)}\) be the actual cyclic gap detector used in the previously audited radial-pole proof. The true short-time Gram guard holds through \(L=\lfloor c_0\log N\rfloor\). There exists an explicitly prescribed algebraic grid phase at distance at least \(\pi/2\) from zero and an algebraic sine-window filter of this \(w\) of length \(J=N\) such that, on its cyclic space, the rank-one exterior compression has all its eigenvalues \(0<|\eta_j|<1\), total logarithmic radial deficit \(D_N=\sum_j-\log|\eta_j|=O(N^{-2})\), and the following sharpened angular coupling.

Write \(C=\langle h,Qh\rangle\), \(c=C/|C|\), \(\zeta_j=\eta_j/|\eta_j|\). There exists a bijection (counting multiplicity) between the actual cyclic spectral points and the reference list consisting of \(c\) and all \(\zeta_j\). Each pair with either endpoint in \(|\theta|\le\pi/6\) has angular displacement \(O(D_N)=O(N^{-2})\); their summed absolute angular displacement is \(O(D_N\log(N+1))=O(N^{-2}\log N)\). The distinguished reference \(c\) is well away from that arc, and cannot be paired with any point there. Thus hard microscopic intervals contained in \(|\theta|\le\pi/7\) satisfy the exact two-sided count squeeze with endpoint slack \(C N^{-2}\) in ordinary angular units and **no additive count loss**. Any cyclic stationary line is included in the matching; the remaining stationary multiplicity \(N-b_N\) is unchanged and may be added on both sides. If counting only nonstationary gaps, remove the single matched stationary pole if \(b_N=1\), and if \(b_N=0\) remove none. Every fixed smooth compact test at angle resolution \(1/N\), centered in \(|\theta_0|\le\pi/7\), has total unnormalized count difference \(O_\Psi(\log N/N)=o(1)\). In particular this controls the actual unweighted angular gap count versus the radial-projected exterior count at additive error smaller than one on smoothed microscopic tests.

For the full canonical squared-tent clock \(w_0(t)=16(1-4|t-3/2|)_+^2\), define \(K_N(e^{i\theta})=\sum_{m\ge1}w_0(m/N)e^{im\theta}\). Then
\[
 V_N=(N-b_N)N^{-2}K_N(1)+N^{-2}\sum_j K_N(\zeta_j)+O(\log N/N^2).
\]
This improves the previously established angular transfer \(O(\log N/N)\) without a bound on \(V_N\). It does NOT discover the limiting angular measure or prove its CUE comparison. The key new point is *labelled local angular transport*, not another radial-only estimate.

## 1. Actual filter selected on a separated arc at literal Heisenberg length

Use \(b_j=\sqrt{2/(J+1)}\sin(\pi(j+1)/(J+1)),\quad 0\le j<J\), and \(p_J(z)=\sum_{j=0}^{J-1}b_jz^j\). Let \(M=2J+3\), \(\theta_q=2\pi q/M\), \(u_q=p_J(e^{-i\theta_q}Q)w\). The spectral probability \(\mu_N\) of \(w\) satisfies the uniform logarithmic Fejér guard \(0.9\le\int F_L(\phi-\theta)d\mu_N(\phi)\le1.1\) for every \(\theta\), with \(F_L=L^{-1}|\sum_{j<L}e^{ijx}|^2\); this follows from the independently audited true short Gram at fixed \(\tau\), not a Gram assumption at length \(J\).

For a fixed arc \(A=\{|\phi-\pi|_\mathbb T\le\pi/8\}\), choose its inner arc \(A_0\) of radius \(\pi/16\). Integrate the lower Fejér guard over \(\theta\in A_0\), using normalized arc measure. For \(\phi\notin A\), \(\operatorname{dist}(\phi,A_0)\ge\pi/16\) and \(F_L(\phi-\theta)\le C/L\). For all \(\phi\), the \(\theta\)-integral is at most the integral of \(F_L\) on the whole circle, equal to 1. Thus \(\mu_N(A)\ge0.9|A_0|/(2\pi)-C/L\ge c_0'>0\). No microscopic mass lower bound is assumed.

Take grid subset \(G=\{q:|\theta_q-\pi|_\mathbb T\le\pi/4\}\), separated from the canonical near-zero arc. Exact discrete Parseval gives \(M^{-1}\sum_q|p_J(e^{i(\phi-\theta_q)})|^2=1\) for each \(\phi\). The elementary single Abel summation bound \(|p_J(e^{it})|\le C/(\sqrt J|1-e^{it}|)\) follows from the total variation \(O(J^{-1/2})\) of sine coefficients with zero endpoints. For \(\phi\in A,q\notin G\), \(|1-e^{i(\phi-\theta_q)}|\ge c>0\), so the omitted normalized grid sum is \(O(J^{-1})\). Integrating this positivity over \(\mu_N(A)\) gives
\[
 M^{-1}\sum_{q\in G}\|u_q\|^2\ge c_1>0.
\]
On the whole grid, difference-coefficient Parseval gives exactly
\[
 M^{-1}\sum_q\|(Q-e^{i\theta_q})u_q\|^2
   =\sum_{j=0}^{J}|b_{j-1}-b_j|^2
   =2-2\cos(\pi/(J+1))=O(J^{-2}),
\]
with \(b_{-1}=b_J=0\). In the first equality multiplication by the common unit-modulus grid phase does not affect the norm; collecting coefficients in the difference \(e^{-i\theta_q}Q-I\) gives the displayed differences. The grid size exceeds the degree \(J\). Select a nonzero \(u_q\) in \(G\) by the finite ratio averaging, so \(h=u_q/\|u_q\|\) obeys \(\|(Q-e^{i\theta_q})h\|=O(J^{-1})\). If stationarity was visible for \(w\) and the chosen filter annihilated it, change its constant coefficient by a rational of magnitude \(<J^{-3}\min(1,\|u_q\|)\) avoiding the single forbidden value; this preserves the estimate. The filter remains algebraic. Every nonstationary gap is visible for \(w\) by the native monodromy detector result; a nonzero polynomial with algebraic coefficients cannot annihilate such a gap by TRACE1005 (nonstationary ratios are transcendental), alternatively the earlier monodromy-degree guard \(J-1<N(N-1)\) suffices. The stationary line is preserved by the optional perturbation. The first return scalar obeys \(\Re(e^{-i\theta_q}C)\ge1-C_2J^{-2}\) and \(|C-e^{i\theta_q}|\le C_3/J\), so \(|\arg c-\pi|_\mathbb T\le\pi/3\) for all large \(N\). The exact cyclic rank-one determinant/Blaschke product identity and cyclic stability from the audited radial theorem give \(D_N=-\log|C|=O(J^{-2})=O(N^{-2})\) and strict exterior stability and nonzero poles.

## 2. Rank-one defect forces exterior Schur angular near-normality in both norms

This part is a finite-dimensional lemma for any such unitary compression, not specific to the map. On the cyclic space of dimension \(d+1\le N(N-1)+1\), choose a unitary basis beginning with \(h\), and Schur-triangularize its orthogonal exterior block. The true cyclic unitary is then
\[
 \mathcal Q=\begin{pmatrix}C&b\\a&T\end{pmatrix},
 \quad T\ \text{upper triangular},\quad T_{ii}=\eta_i.
\]
Unitarity gives \(\|b\|^2=\|a\|^2=1-|C|^2\), \(T^*T=I-b^*b\). Write \(x_i=1-|\eta_i|^2\ge0\), so \(\prod_i(1-x_i)=|C|^2\), either from determinant of this identity or the scalar Blaschke identity. The exterior strictly upper part \(S=T-\operatorname{diag}(\eta_i)\) satisfies exactly
\[
 \|S\|_{\rm HS}^2=\sum_i x_i-(1-\prod_i(1-x_i))\le\tfrac12(\sum_i x_i)^2\le 2D_N^2.
\]
Here the middle inequality is the ordinary second Bonferroni inequality for the union of independent events of probabilities \(x_i\), or elementary product expansion/induction. Also \(\sum_i(1-|\eta_i|)\le D_N\). Therefore, for \(Z=\operatorname{diag}(\zeta_i)\),
\(\|T-Z\|_{\rm HS}=O(D_N)\).

A trace-norm estimate better than \(\sqrt d\) follows from the explicit rank-one Cholesky formula. Put \(s_i=1-\sum_{k<i}|b_k|^2\ge |C|^2\). The Schur complement of the first \(i-1\) rows and columns in \(I-b^*b\) is \(I-b_{\ge i}^*b_{\ge i}/s_i\), by the rank-one inverse or direct multiplication. Since \(T\) is upper triangular and diagonals nonzero, its quadratic Gram \(T^*T\) gives the same Schur complement as the Gram of its trailing triangular part. Its first row implies, for \(j>i\),
\[
 |\eta_i|^2=s_{i+1}/s_i,\qquad
 \bar\eta_i T_{ij}=-\bar b_i b_j/s_i.
\]
Thus \(S\) is the strict-upper-triangular truncation of \(b^*b\) multiplied on the left by the diagonal \(-1/(s_i\bar\eta_i)\), of operator norm at most \(|C|^{-3}=O(1)\). For any \(d\)-by-\(d\) matrix \(B\), the upper mask equals
\[
 \mathcal T_+(B)=\int_0^{2\pi}\!\left(\sum_{k=1}^{d-1}e^{ikt}\right)D_t B D_t^*\,\frac{dt}{2\pi},
 \quad D_t=\operatorname{diag}(e^{ijt})_{j=1}^d .
\]
The one-sided Dirichlet kernel has normalized \(L^1\) norm \(O(\log(d+1))\), from the bound \(\min(d,2/|1-e^{it}|)\). Unitary invariance and the trace norm triangle inequality imply
\(\|\mathcal T_+(b^*b)\|_1\le C\log(d+1)\|b\|^2=O(D_N\log(d+1))\). Hence
\[
 \|T-Z\|_1=O(D_N\log(d+1)).
\]
The strict-upper Frobenius estimate is also independently checked in the root audit. The nuclear estimate uses only the single rank-one defect, not individual pole separation.

## 3. Exact continuous unitary matching and sharply improved transport away from the selected phase

Put \(B_0=\operatorname{diag}(c,Z)\), a unitary, and \(E=B_0^*\mathcal Q-I\). The corner blocks satisfy
\[
 |E_{11}|=O(D_N),\ 
 \|E_{12}\|+\|E_{21}\|=O(\sqrt{D_N}),\
 \|E_{22}\|_{\rm HS}=O(D_N),\
 \|E_{22}\|_1=O(D_N\log(d+1)).
\]
Thus \(\|E\|_{\rm HS}=O(\sqrt{D_N})\) and \(\|E\|_{\rm op}=o(1)\). The principal logarithm \(H=-i\log(I+E)\) is Hermitian because \(I+E\) unitary with spectrum in the principal small arc. Its series gives \(H=-iE+R\), \(\|R\|_1\le\sum_{k\ge2}\|E\|_{\rm HS}^2\|E\|_{\rm op}^{k-2}/k=O(D_N)\). Consequently
\[
 |H_{11}|=O(D_N),\
 \|H_{12}\|=O(\sqrt{D_N}),\
 \|H_{22}\|_{\rm op}=O(D_N),\
 \|H_{22}\|_1=O(D_N\log(d+1)),\
 \|H\|_1=O(\sqrt{D_N}+D_N\log(d+1)).
\]
Use the unitary geodesic \(\mathcal Q_t=B_0 e^{itH}\), \(0\le t\le1\). Continuous eigenphase paths can be selected absolutely continuously, with eigenphase derivative at differentiability points \(\theta'_i(t)=\langle v_i(t),H v_i(t)\rangle\) for an orthonormal eigenbasis (at crossings diagonalize the compression to the multiple eigenvalue space; equivalently use local real-analytic Hermitian Cayley transforms, since locally a spectral cut avoiding the finite spectrum can always be chosen). Hence each phase moves by at most \(\|H\|_{\rm op}=O(\sqrt{D_N})\) globally, and their total absolute path length is at most \(\|H\|_1\). This defines a bijection of the two endpoint lists without any distinct-pole hypothesis.

Let \(A_*\) be all branches with at least one endpoint angle in \(|\theta|\le\pi/6\). For all large \(N\) these branches stay in \(|\theta|\le\pi/5\) throughout, using the preceding global bound. There they remain separated from \(c\) by an absolute distance since \(|\arg c-\pi|_\mathbb T\le\pi/3\). Their eigenspace projector \(P_*(t)\) satisfies
\[
 \|P_*(t)e_0\|^2\le C\|(\mathcal Q_t-cI)e_0\|^2
 \le C\|\mathcal Q_t-B_0\|_{\rm op}^2=O(D_N).
\]
This is the exact spectral theorem inequality: on these eigenvectors \(|\lambda-c|\) is bounded below, and \(B_0e_0=ce_0\). At crossings take the span of the selected branch eigenvectors, which is a reducing subspace of the unitary. In particular each \(v_i=s_i'e_0+y_i\) on a selected branch has \(|s_i'|=O(\sqrt{D_N})\). Its derivative is at most \(|H_{11}||s_i'|^2+2|s_i'|\|H_{12}\|+\|H_{22}\|_{\rm op}=O(D_N)\), uniformly. For the sum over selected branches, orthonormality and the same projector estimate give
\[
 \begin{split}
 \sum_{i\in A_*}|\langle v_i,H v_i\rangle|
 &\le |H_{11}|\|P_*e_0\|^2+
 2\left(\sum_{i\in A_*}|s'_i|^2\right)^{1/2}
   \left(\sum_{i\in A_*}|\langle e_0,H P_{e_0^\perp}v_i\rangle|^2\right)^{1/2}
  +\|H_{22}\|_1\\
 &\le O(D_N^2)+O(D_N)+O(D_N\log(d+1)).
 \end{split}
\]
For the last term, embed the exterior Hermitian block with zero on \(e_0\) and use \(|\langle v,H_{22}v\rangle|\le\langle v,|H_{22}|v\rangle\), summing orthonormal vectors. Integration yields individual local displacement \(O(D_N)\), sum \(O(D_N\log(d+1))\). The reference branch started at \(c\) cannot enter the arc by the global \(O(\sqrt{D_N})\) movement. Each pole angle \(Z\) carries multiplicity and gets exactly one matched cyclic gap even if repeated.

For intervals \(I\subset\{|\theta|\le\pi/7\}\), if \(\varepsilon=C D_N\), the counts obey
\[
 \#\{\zeta_j\in I^{-\varepsilon}\}\le\#\{\lambda\in I\}
 \le\#\{\zeta_j\in I^{+\varepsilon}\},
\]
with appropriate closed/open erosion and enlargement; one may use strict erosion/slack \(2\varepsilon\) to avoid an endpoint convention. This follows bijectively without additive loss. For a smooth compact test \(\Psi(N(\theta-\theta_0))\), nonzero at either endpoint only for selected branches for all large \(N\), provided \(|\theta_0|\le\pi/7\). Its derivative is bounded by \(N\|\Psi'\|_\infty\), so total difference \(O_\Psi(N D_N\log(d+1))=O_\Psi(\log N/N)\). The dark stationarity can be added unchanged on either side. Exact nonstationary count is obtained by excluding the pole paired to the single stationary cyclic line when present; this labelling is from the matching (not chosen by minimum angular distance).

## 4. Complete canonical clock transfer, not just count smoothing

The sampled weight \(a_m=w_0(m/N)\) is nonnegative, compactly supported in \(m/N\in[5/4,7/4]\), piecewise quadratic with a derivative jump at its center. Its sampled second difference \(\sum_{m\in\mathbb Z}|\Delta^2 a_m|=O(1/N)\), since derivative has bounded variation and the sample mesh is \(1/N\). For \(b_m=m w_0(m/N)\), similarly \(\sum|\Delta^2 b_m|=O(1)\) because \(b_m=N f(m/N)\), \(f=t w_0(t)\) is Lipschitz compact with derivative of bounded variation. For example each discrete second difference is the integral against \(df'\) of a tent of height \(1/N\) centered at a sample point; the overlap of these tents is bounded, giving the quoted estimates. Twice Abel summation on the finite sequence therefore gives
\[
 |K_N(e^{i\theta})|\le C_a/(N|1-e^{i\theta}|^2),\quad
 |\partial_\theta K_N(e^{i\theta})|\le C_b/|1-e^{i\theta}|^2
 \qquad(\theta\ne0),
\]
and the global elementary derivative bound \(O(N^2)\). Along selected branches the derivative integrated against their summed absolute phase path length costs \(O(N^2 D_N\log(d+1))\). Every branch not selected has both endpoints outside \(|\theta|\le\pi/6\), hence stays outside \(|\theta|\le\pi/7\) by global movement and has derivative of \(K_N\) bounded by an absolute constant. Its summed cost is bounded by \(O(\sqrt{D_N}+D_N\log(d+1))\), using the global phase length bound. The separated point contributes \(K_N(c)=O(1/N)\), negligible after \(N^{-2}\) normalization. Adding exactly \(N-b_N\) dark stationary eigenvalues yields the asserted full formula with error \(O(D_N\log(d+1)+N^{-2}\sqrt{D_N}+N^{-3})=O(\log N/N^2)\).

## Scope and relation to prior work

The detector uses exactly N positive physical iterations and a selected away-from-zero algebraic phase, not eigenspectrum diagonalization, an arbitrary spectral eigenvector, or changed map. The positive fixed-arc mass input comes from the true short-time Gram; nonstationary visibility is actual monodromy/TRACE1005. The angular transport inequality itself is a general rank-one unitary-compression mechanism. It improves the previous \(O(1)\) smoothed count transfer and additive hard-count slack, but does not evaluate the full signed angular sum. No native BGS asymptotic sign is asserted. Independent audit requested for §1 (away-from-zero selected grid), §2 trace-norm argument, §3 local geodesic matching, and §4 canonical transfer. Root independently checked the weaker global Hilbert--Schmidt geometry and unitary geodesic matching.


## 5. Fixed same-clock trace moment hierarchy and arbitrary signed charge masks

Fix an integer \(k\ge2\), independent of \(N\). This extends the *same* mechanism to the actual charge spectrum, not only unit multiplicities of directed gaps. Let \(Q_k=Q^{\otimes k}=\operatorname{Ad}(U_N^{\otimes k})\) and \(w_k=w^{\otimes k}\), with normalized product Hilbert–Schmidt inner product. Its scalar time correlation is \(c_{Nm}^k\), where \(c_{Nm}=\langle w,Q^m w\rangle\). Since \(|c_{Nm}|\le1\), the row sum guard for the original Gram through \(L\) bounds the row sum of its \(k\)-th powers by the same constant. Thus the same fixed-away-from-zero phase selection at physical length \(J=N\) yields \(D_{N,k}=O(N^{-2})\) on the cyclic space of \(w_k\).

Write \(\mathcal C_{N,k}=\{u\in\mathbb Z^N:\sum_i u_i=0,\ \sum_i(u_i)_+\le k\}\) for all balanced net charges of this tensor, and \(\lambda(u)=\prod_i\lambda_i^{u_i}\). By TRACE1005, different charge vectors give different phases and every nonzero charge phase is transcendental: the difference of two balanced charges cannot be a nonzero constant vector. The tensor detector sees every such phase. Indeed, for \(u\ne0\), pair its \(s=\sum_i(u_i)_+\) oriented positive occurrences with its negative occurrences, to represent \(u\) as the sum of \(s\) nonzero directed edges. If \(s<k\), split any one edge \(e_a-e_b\) into \(e_a-e_c+e_c-e_b\), choosing an intermediate label \(c\) different from the endpoints. Iterate to reach exactly \(k\) nonzero edges; fresh labels are available for all sufficiently large \(N\) at fixed \(k\). The zero charge is represented by a directed \(k\)-cycle (including the two-edge reversal for \(k=2\)). Every edge eigenline is already visible for \(w\), so the corresponding product coefficient of \(w_k\) is nonzero, and orthogonality ensures its contribution to the charge eigenspace projection cannot cancel. Hence the cyclic space has exactly one line per charge vector even if the full tensor multiplicity is large. The algebraic filter of §1 preserves all nonzero phases by transcendence and the zero phase by the optional constant-coefficient perturbation.

Let \(m_k(u)\) denote the full tensor multiplicity, the number of ordered lists \((i_1,\ldots,i_k;j_1,\ldots,j_k)\) realizing \(u=\sum_a(e_{i_a}-e_{j_a})\). For \(u\ne0\), let \(s=\sum(u_i)_+\ge1\). The two occupation count lists are uniquely \(u_++v,u_-+v\) for a common nonnegative integer vector \(v\) of total mass \(k-s\). There are \(\binom{N+k-s-1}{k-s}\le C_k N^{k-s}\) choices for \(v\), and for each at most \((k!)^2\) ordered arrangements. Therefore \(m_k(u)\le C'_k N^{k-1}\) for every nonzero charge. The zero multiplicity is \(m_k(0)=\sum_{v\in\mathbb Z_{\ge0}^N,\sum v_i=k}(k!/\prod_i v_i!)^2\); we retain it **exactly** rather than weight its matched pole.

The cyclic exterior compression has \(d=|\mathcal C_{N,k}|-1\le N^{2k}\) poles; the estimates of §§2–3 apply unchanged with \(\log(d+1)=O_k(\log N)\). The actual cyclic points now carry charge labels; transfer each endpoint label along the unitary eigenphase paths of §3 to its matched reference point, which is either a pole angle or the distinguished scalar \(c\). In particular the zero charge matches a pole since its exact phase lies at angle zero; denote this matched pole \(\zeta_0\) and omit it below. The label matched to \(c\) is nonzero and can be omitted from the canonical normalized pole sum because its weight is \(O_k(N^{k-1})\), its angle is separated, and \(K_N(c)=O(1/N)\).

Consequently the complete normalized same-clock even trace moment satisfies
\[
 \frac1{N^{k+1}}\sum_{m\ge1} w_0(m/N)|\operatorname{Tr}U_N^m|^{2k}
 = \frac{m_k(0)}{N^{k+1}}K_N(1)
   +\frac1{N^{k+1}}\sum_{\text{pole labels }u\ne0}m_k(u)K_N(\zeta_u)
   + O_k(\log N/N^2).
\]
Indeed the trace expansion is exact in all charges. For any nonzero-charge branch of §3, multiply its transport cost by at most \(C_kN^{k-1}\) and repeat §4: near-zero cost at most \(C_kN^{k-1}N^2D_{N,k}\log(d+1)\), far cost at most \(C_kN^{k-1}(\sqrt{D_{N,k}}+D_{N,k}\log(d+1))\). Division by \(N^{k+1}\) gives the displayed error. Omission of distinguished \(c\) contributes \(O_k(N^{-3})\). This argument is uniform for every arbitrary nonzero-charge weight or signed mask of magnitude bounded by \(C_kN^{k-1}\) (zero charge always handled separately, with its own exact value). No assumption on the sizes of the signed totals or moments is used.

For each fixed smooth microscopic test around zero, the **unweighted distinct charge count** obeys the same additive \(O_k(\log N/N)\) error as in §3; exact hard count squeeze again has no additive loss, with \(O_k(N^{-2})\) endpoint slack. These distinct-charge statements count each net charge once, not the full multiplicities; for multiplicity-weighted smooth counts the same bound multiplied by \(C_kN^{k-1}\) gives the corresponding result on nonstationary charges. This extends the physical angular transfer to the complete actual fixed same-clock even-order hierarchy, but does not evaluate any of its limiting angular sums. Mixed independent times and the full factorial hierarchy are not inferred. In particular no CUE moment convergence is claimed.

**Audit status:** Fresh proof audit independently PASS §§1–4 (explicit Cholesky rank-one defect; local angular geodesic; exact count squeeze; second Abel summation). §5 extension submitted for fresh independent check.


## 6. Exact stationary visibility for the physical fixed-Weyl detector

In fact \(b_N=1\) for all sufficiently large \(N\) in the single-copy cyclic detector, not merely \(b_N\in\{0,1\}\). We recover this directly from the audited marked one-step finite-grid argument TRACE109, not from generic nonvanishing assumptions.

For each fixed integral Weyl label \((k,l)\), insert the ordinary-half Weyl monomial \(W_{k,l}\) in that finite-grid parametrix. The source \(\texttt{finite_grid_one_step_trace.md}\) §5 gives the insertion amplitude by the exact shift: with the same \(F\) and \(B_0\), it is \(e^{2\pi i(kQ+lF_Q)}B_0+O_{k,l}(h)\) in the fixed derivative norms used there. The Hilbert–Schmidt parametrix error remains \(O(N^{-3/2})\), hence its inserted trace error is \(O(N^{-1})\) since \(W_{k,l}\) is unitary. The discrete stationary phase table in §4 therefore multiplies each leading stationary term by its symbol \(e^{2\pi i(kq+lp)}\) at the corresponding protected torus point, with \(O_{k,l}(N^{-1})\) remainder. The raw modular Weyl differs by the harmless global sign \((-1)^{kl}\).

Write \(a_{ij}=(T_{ij}-2)^{-1/2}\), with indices \(ij\) enumerating \(q=i/2,p=j/2\), and the exact four traces \(T_{ij}\) of TRACE109. The action phase at \((0,1/2)\) differs by \(-1\) from that at \((0,0)\) since \(N\) is odd; the two \(q=1/2\) terms have the same action and common unit-modulus factor \(\eta_N=e^{-i\pi N/2}\). Thus the marked trace, up to a harmless unit-modulus global factor, is
\[
 \operatorname{Tr}(W_{k,l}U_N)
 =\zeta_N\big[(a_{00}-(-1)^l a_{01})e^{.9i\tau N}
 +(-1)^k(a_{10}+(-1)^l a_{11})\eta_Ne^{-1.1i\tau N}\big]
 +O_{k,l}(N^{-1}).
\]
All four \(a_{ij}=1/2+O(\tau)\) for the literal fixed tiny pin; the explicit \(T_{ij}\) in TRACE109 immediately ensure \(|a_{ij}-1/2|<10^{-70}\). If \(l\) is even, the first bracket coefficient is a difference of two such numbers (magnitude \(<2\cdot10^{-70}\)); the second coefficient is a sum (magnitude \(>1-2\cdot10^{-70}\)). If \(l\) is odd, the roles reverse. The triangle lower bound therefore gives \(|\operatorname{Tr}(W_{k,l}U_N)|\ge1-4\cdot10^{-70}-O_{k,l}(N^{-1})\ge1/2\) for every fixed label and sufficiently large \(N\). This argument is insensitive to sign reversal of a label, and applies to the chosen \(w=W_{(1,-2)}\) under either labelling convention.

Let \(P_1\) be the exact orthogonal stationary projection of \(Q=\operatorname{Ad}U_N\). With the normalized Hilbert–Schmidt norm, \(U_N\) is a unit vector in \(\operatorname{Ran}P_1\). Hence for the normalized \(w\) we have
\[
 \mu_w(\{1\})=\|P_1w\|^2\ge|\langle w,U_N\rangle|^2
 =N^{-2}|\operatorname{Tr}(w^*U_N)|^2\ge 1/(4N^2).
\]
Together with the previous directed-gap visibility and exact simple gap law this proves that the cyclic space of \(w\) has precisely \(N(N-1)+1\) lines for sufficiently large \(N\). Its true stationary line is retained by the filter selected in §1 using the optional algebraic constant perturbation if necessary; thus the dark stationary count in §4 is exactly \(N-1\). Although the detector stationarity is quantitatively visible, the lower bound is on one weighted stationary line and gives no near-nonstationary angular law. All estimates here use fixed Weyl labels only; no assertion for growing labels.

# Sparse actual Weyl panels for all bounded Heisenberg clock weights: independent proof, explicit rate

**Theorem.** On the literal fixed map, let \(D=N^2,\ Q=\mathrm{Ad}(U_N)\) on normalized Hilbert--Schmidt space, \(W_0=I\), \((W_u)\) the unitary Weyl orthonormal basis. For each fixed \(B>0\) there is a panel \(S_N\) of \(L_N=o(N^2)\) distinct nonzero Weyls such that
\[
t_h=D^{-1}\mathrm{Tr}\,Q^h,\quad
\widehat t_h=D^{-1}\left(1+\frac{D-1}{L_N}\sum_{u\in S_N}\langle W_u,Q^hW_u\rangle\right),
\qquad
\sum_{|h|\le BN}|\widehat t_h-t_h|=o(1).
\]
Consequently the same panel recovers the entire signed normalized statistic uniformly for all bounded clock weights (including N-dependent masks, isolated Pell windows, and the canonical tent). The same panel can simultaneously have relative accuracy on every rank-one gap eigenbasis label. An explicit choice is \(L_N=\lceil D/\sqrt{H_N}\rceil,\ H_N=\lfloor c\log\log\log N\rfloor\) with sufficiently small fixed c, error \(O_B(H_N^{-1/4})\). This compresses the **complete** statistic, but does not evaluate its limit or sign.

## 1. Actual arc-cap route

TRACE1189, checked at mathematics/fixed-map/native_affine_spectral_projector_and_eigenbasis_mixing.md §1, proves uniform compression of every shrinking Ad(U) spectral arc to every affine displacement coset after removing scalar. Each nonzero Weyl lies in one such traceless coset. For its probability spectral measure \(\mu_u\), set \(\delta_N=\sup_{u\ne0, |I|\le 1/N}\mu_u(I)=o(1)\), with \(\delta_N\ge c/N\) by covering the circle by O(N) arcs. Put \(c_u(h)=\langle W_u,Q^h W_u\rangle\); \(\nu_u=\mu_u*\widetilde\mu_u\) (reflection) has Fourier coefficients \(|c_u(h)|^2\ge0\) and same cap on every 1/N arc by conditioning on the second angle. The positive Fejér kernel
\[
F_M(\theta)=\frac1M|\sum_{j=0}^{M-1}e^{ij\theta}|^2
=\sum_{|h|<M}(1-|h|/M)e^{ih\theta}
\]
obeys \(F_M\le CM/(1+M^2d(\theta,2\pi\mathbb Z)^2)\). Taking \(M=\lceil2(B+1)N\rceil\) gives weights≥1/2 for |h|≤BN; partitioning into 1/M arcs at centered distance k/M and summing reciprocal-square shells proves
\[
\sum_{|h|\le BN}|c_u(h)|^2\le2\int F_Md\nu_u\le C_BN\delta_N.
\]

## 2. Finite-population sample

Let \(K=D-1,\ L=\lceil D\sqrt{\delta_N}\rceil\le K\) eventually. Uniformly sample a size-L subset of the K nonzero Weyls. For any complex population \(a_u\), exact sample-mean variance is
\[
\mathbb E|\overline a_S-\overline a|^2 =
\frac{K-L}{L(K-1)}\frac1K\sum_u|a_u-\overline a|^2
\le\frac1L\frac1K\sum_u|a_u|^2.
\]
Expand sample indicators with E I_u=L/K, E I_uI_v=L(L-1)/(K(K-1)) for u≠v. Thus exact treatment of scalar (with c_0(h)=1), §1 and Cauchy--Schwarz over O_B(N) clocks give
\[
\sum_{|h|\le BN}\mathbb E|\widehat t_h-t_h|^2\le C_BN\delta_N/L,\quad
\mathbb E\sum_{|h|\le BN}|\widehat t_h-t_h|\le C_BN\sqrt{\delta_N/L}\le C_B \delta_N^{1/4}.
\]
Markov gives probability≥3/4 of error at most four times the bound. Every weight bounded by 1 has error at most the same l1 bound, simultaneously and deterministically for a successful panel; \(\mathrm{Tr}Q^h=|\mathrm{Tr}U_N^h|^2\) exactly. No probabilistic assumption about map/eigenvalues.

## 3. Explicit alternative from growing short corridor

TRACE1203, checked at mathematics/fixed-map/native_growing_clock_displacement_l2_flatness.md §5, proves \(\sup_v|\mathrm{Tr}(W_v^*U_N^h)|\le \exp(C(|h|+1)^C)\) for \(1\le |h|\le H_N\). Set \(a_v=\mathrm{tr}_N(W_v^*U_N^h)\). Unitarity gives \(\sum_v|a_v|^2=1\); exact Weyl-conjugation character orthogonality yields \(c_u(h)=\sum_v|a_v|^2\chi_v(u)\), with harmless character sign convention, and
\[
p_h=D^{-1}\sum_u|c_u(h)|^2=\sum_v|a_v|^4.
\]
Hence \(p_0=1\), and \(p_h\le N^{-2}\exp(C'(H_N+1)^{C'})=N^{-2+o(1)}\) for nonzero corridor clocks. The probability measure \(\nu=D^{-1}\sum_u\nu_u\) has Fourier coefficients \(p_h\ge0\). Its integral against the shifted height-one Fejér \(F_{H_N}(\theta-\theta_0)/H_N\), bounded below by a constant on arc width 1/H_N at θ0, is at most \(1/H_N+2N^{-2+o(1)}=O(1/H_N)\), uniformly θ0, by absolute Fourier coefficient sum. As H_N≪N, ν has 1/N arc cap O(1/H_N). Apply §1 Fejér shells directly to ν to obtain \(\sum_{|h|\le BN}p_h\le C_BN/H_N\). Removing u=0 only decreases squares, dividing by K instead of D costs <2. §2 with \(L=\lceil D/\sqrt{H_N}\rceil\) yields expected error \(C_BH_N^{-1/4}\). This is independent of unknown rate in TRACE1189; no imported twisted pressure manuscript revision is required.

## 4. Simultaneous rank-one spectral-label accuracy

For any orthonormal eigenbasis \((\psi_i)\), HS-orthonormal \(E_{ij}=\sqrt N|\psi_i\rangle\langle\psi_j|\) diagonalize Q. Let \(p_{u,ij}=|\langle W_u,E_{ij}\rangle|^2\). Unitarity gives \(0\le p_{u,ij}\le1/N\), Parseval gives \(\sum_u p_{u,ij}=1\), \(p_{0,ij}=\mathbf1_{i=j}/N\). Define weighted panel coefficients \(\widehat p_{ij}=p_{0,ij}+K L^{-1}\sum_{u\in S_N}p_{u,ij}\). They have expectation 1. For fixed i,j, population \(X_u=Np_{u,ij}\in[0,1]\) has mean \(\overline X=N(1-p_{0,ij})/K\asymp1/N\). Sampling without replacement satisfies ordinary Chernoff mgf because \(\mathbb E e^{t\sum_S X_u}\le(K^{-1}\sum_u e^{t X_u})^L\) by the elementary symmetric-means (Maclaurin) inequality, and convexity gives \(e^{tx}\le1+x(e^t-1)\) on [0,1]. Markov optimization gives \(\Pr(|L^{-1}\sum_S X_u-\overline X|>\epsilon\overline X)\le2e^{-c\epsilon^2 L/N}\) for \(0<\epsilon<1\). Union over N² labels with \(\epsilon_N=(N\log N/L)^{1/4}\to0\) gives simultaneous success w.p.1-o(1) (both choices L≫Nlog N, route 1 since δ_N≥c/N). On success \(\max_{ij}|\widehat p_{ij}-1|\le\epsilon_N\). Intersect with clock-error Markov event of probability≥3/4. For any positive function of gap phases relative weighted-panel error ≤ε_N times whole unweighted sum; for signed functions only absolute bound by sum of moduli follows from this section. Do NOT infer additive o(1) for signed canonical windows from relative eigenweights alone; §§2–3 supply that separately.

**Audit and scope:** independent audit PASS of general_transfer_mechanism proposal, including checking actual TRACE1189 §1 and TRACE1203 §5 sources. The compression is near-quadratic in size, existential (or random sample), and does not evaluate the angular or clock sum. Include together with detector/trace-transfer substantive cluster, not as separate publication. No repository edits.


# Single-state recurrence theorem for the complete native canonical statistic

**Theorem.** On the literal fixed-strength tower \(N=41^n\), let
\[
 w_0(t)=16(1-4|t-3/2|)_+^2,\quad
 V_N=N^{-2}\sum_{m\ge1}w_0(m/N)|\operatorname{Tr}U_N^m|^2,\quad
 Y_N(v)=\sum_{m\ge1}w_0(m/N)|\langle v,U_N^m v\rangle|^2 .
\]
Choose either (i) a Haar unit vector in the full physical space, or (ii) a unit vector with every split-position amplitude of modulus \(1/\sqrt N\), with independent uniform ninth-root phases at its coordinates. For **any** coupling of these random vectors across the dimensions (only the individual law at each dimension is required), almost surely
\[
 \frac{Y_N(v_N)-V_N-8/3}{\sqrt{1+V_N}}\longrightarrow0
 \quad\text{along }N=41^n .
\]
Thus the original full canonical CUE value \(V_N\to8/3\) holds if and only if the long return probability energy of one typical such physical state tends to \(16/3\), and finite discrepancy, divergence and oscillating subsequences are retained. More precisely the extended-real limsup and liminf of \(Y_N\) equal those of \(V_N\) shifted by \(8/3\) almost surely. This theorem is not a calculation of either limit; it adds a universal typical-state background to the full statistic, and transfers the actual unmarked statistic without selection or proxy coupling. It offers a reduced-cost computational route (one propagated state rather than N trace basis vectors, even with only discrete phase randomness), and a general mechanism linking recurrence of typical states to eigenphase statistics.

For clarity the two technical inputs are weaker than any local law: a uniform coarse phase-arc cap at width \(1/L\), \(L\gg\log N\) in the sense \(L\ge c\log N\), and, only for the flat phase state, the uniform all-clock diagonal intensity bound of TRACE1189. The proof below uses precisely \(L=\lfloor c\log N\rfloor\). It applies to any deterministic sequence of unitary matrices obeying these inputs and \(\sum_N L^{-2}<\infty\) along that sequence.

## 1. Exact full canonical Gram and its small operator norm

Let \(\lambda_j=e^{i\theta_j}\) enumerate the actual eigenvalues and set
\[
 a_m=w_0(m/N),\quad K_N(t)=\sum_{m\ge1}a_m e^{imt},\quad
 B_{ij}=N^{-2}K_N(\theta_i-\theta_j),\quad q_m=N^{-1}\operatorname{Tr}U_N^m .
\]
The matrix \(B\) is Hermitian positive semidefinite by its rank-one Fourier synthesis with \(a_m\ge0\). Exactly,
\[
 \mathbf 1^*B\mathbf1=V_N,\qquad \operatorname{Tr}B=N^{-1}K_N(0)=8/3+O(N^{-1}).
\]
The last integral is the Riemann sum of the canonical squared tent; \(16\cdot 2\cdot(1/12)=8/3\). The uniform actual short trace estimate TRACE113 gives \(|\operatorname{Tr}U_N^m|\le C a^m\) with fixed \(a>1\). Choose \(L=\lfloor c\log N\rfloor\) with \(a^L\le N^{1/4}\). The spectral probability \(\nu_N=N^{-1}\sum_j\delta_{\theta_j}\) satisfies a uniformly bounded Fejér convolution
\[
 \int F_L(\phi-\theta)d\nu_N(\phi)
 \le 1+2\sum_{m=1}^{L-1}|q_m|\le2
\]
for all sufficiently large \(N\), all \(\theta\), with \(F_L=L^{-1}|\sum_{r<L}e^{irx}|^2\). Since \(F_L\ge c_1 L\) for circular distance \(\le1/L\), every arc of this radius has \(\nu_N\)-mass \(O(1/L)\). This is merely a coarse arc cap, not microscopic equidistribution.

The sequence \(a_m\) has total absolute second difference \(O(N^{-1})\), because \(w_0\) is compact Lipschitz with derivative of bounded variation. Twice summation by parts and the trivial total \(\sum a_m=O(N)\) give
\[
 |K_N(t)|\le \frac{CN}{1+N^2|t|_\mathbb T^2}.
\]
For each row of \(B\), partition the circle relative to its center into arcs of width \(1/N\) at increment \(j/N\) in either direction. Each arc contains at most \(CN/L\) eigenvalues by the preceding coarse cap. Thus its contribution to the absolute row sum is at most \(C/[L(1+j^2)]\), with bounded adjustments for the central and end arcs. Summing, and using the Hermitian symmetry for column sums, gives the exact useful uniform bounds
\[
 \|B\|_{\rm op}\le C/L,\quad
 V_N\le C N/L,\quad
 \|B\mathbf1\|^2\le(C/L)V_N,\quad
 \|B\|_{\rm HS}^2=\operatorname{Tr}B^2\le C/L .
\]
These bounds do not require \(V_N=O(1)\).

## 2. Actual split-position flat phase state: exact mean

Let \(z=(z_1,\dots,z_N)\) with iid uniform ninth-root phases and \(v=z/\sqrt N\) in the exact split-position basis of TRACE1189. Put \(A_m=U_N^m,\ D_m=\operatorname{diag}(A_m),\ R_m=A_m-D_m\), the exact off-diagonal projection. Since every \(|z_i|=1\),
\[
 \langle v,A_m v\rangle=q_m+r_m,\qquad
 r_m=N^{-1}\sum_{i\ne j}\bar z_i (R_m)_{ij}z_j .
\]
Distinct directed nonzero charge characters \(\bar z_i z_j\) are orthonormal for this finite product law. Hence \(\mathbb Er_m=0\) and \(\mathbb E|r_m|^2=N^{-2}\|R_m\|_{\rm HS}^2\) (unnormalized matrix Hilbert–Schmidt norm throughout this proof). The full positive energy has the exact mean
\[
 \mathbb E Y_N=V_N+\frac1{N^2}\sum_m a_m\left(N-\|D_m\|_{\rm HS}^2\right).
\]
The proven native TRACE1189 uniform all-clock split eigenbasis mixing gives, for every integer m,
\[
 N^{-1}\|D_m\|_{\rm HS}^2=|q_m|^2+e_m,\qquad 0\le e_m\le \delta_N,\quad \delta_N\to0.
\]
Indeed the exact decomposition of \(U^m=q_m I+(U^m-q_m I)\) into scalar plus traceless commuting matrix has orthogonal split-diagonal scalar and residual pieces, and the stationary-projection coset bound controls the residual by \(\delta_N(1-|q_m|^2)\). It is this exact position basis that is used for the flat states. Therefore
\[
 \mathbb E Y_N=V_N+\frac{K_N(0)}N-\frac{V_N}N-\frac1N\sum_m a_m e_m
 =V_N+8/3+O(N^{-1}+L^{-1}+\delta_N).
\]
No rate for \(\delta_N\) is needed.

## 3. Complete variance bound: phase collisions, including repeated row/column terms

Write \(Y_N=V_N+L_N^{\rm lin}+Z_N\) with
\[
 L_N^{\rm lin}=2\Re\sum_m a_m\bar q_m r_m,\quad Z_N=\sum_m a_m|r_m|^2 .
\]
Let \(C=N^{-1}\sum_m a_m\bar q_m U^m\). In the eigenbasis of \(U\) its diagonal vector is exactly \(B\mathbf1\), so \(\|C\|_{\rm HS}^2\le (C_2/L)V_N\). The coefficient matrix in \(\sum a_m\bar q_m r_m\) is the off-diagonal projection of \(C\) in the split basis. Orthonormality of the directed characters gives
\[
 \mathbb E|L_N^{\rm lin}|^2\le4\|C\|_{\rm HS}^2\le C_3 V_N/L.
\]

On the off-diagonal matrix coordinates \((i,j)\), define the positive Gram
\[
 G_{ij,kl}=N^{-2}\sum_m a_m(R_m)_{ij}\overline{(R_m)_{kl}} .
\]
The corresponding full matrix Gram, formed with \(U^m\) in place of \(R_m\), acts only on the diagonal-in-eigenbasis span, with matrix \(B\) there, since the vector of its coefficients in that Hilbert–Schmidt orthonormal span is \((e^{im\theta_i})_i\). Its compression by the split off-diagonal orthogonal projection is exactly \(G\). Thus \(\|G\|_{\rm op}\le C/L,\operatorname{Tr}G\le C\), and \(\|G\|_{\rm HS}^2\le C/L\).

Expand
\[
 Z_N=\sum_{i\ne j,\ k\ne l}G_{ij,kl}\bar z_i z_j z_k\bar z_l.
\]
The exponent vector of each monomial is \(e_j+e_k-e_i-e_l\). Coordinates have exponents between \(-2\) and \(2\), hence distinct integer exponent vectors are distinct characters modulo 9. Its positive net mass is 0, 1 or 2. The zero mass terms are precisely \(i=k,j=l\) and equal the constant \(\operatorname{Tr}G\). For a mass-two charge, the positive and negative multisets are disjoint, each of size two, so at most \(2!\,2!=4\) ordered tuples produce this charge. Cauchy–Schwarz within each charge and orthogonality between charges bound its total contribution to the centered \(L^2\) norm squared by \(4\sum_{ij,kl}|G_{ij,kl}|^2\le C/L\).

The mass-one charges are crucial: exactly one cancellation occurred, either \(j=l\) (common column) or \(k=i\) (common row), because \(j=i,k=l\) were excluded. Both cannot hold at mass one. For fixed distinct surviving labels, the summed common-column coefficients are the corresponding off-diagonal matrix entries of
\[
 T=N^{-2}\sum_m a_m R_m R_m^*;
\]
the common-row coefficients similarly are entries of \(S=N^{-2}\sum_m a_m R_m^*R_m\), with index order possibly reversed as read from \(\sum_i G_{ij,il}\). This does not affect the norm. Use exact unitarity
\[
 R_mR_m^*=I-U^m D_m^*-D_m U^{*m}+D_m D_m^* .
\]
The first and last terms are diagonal; the off-diagonal Frobenius norm is at most \(2\|D_m\|_{\rm HS}\le2\sqrt N\), and likewise for \(R_m^*R_m\). Hence
\[
 \|T_{\rm off}\|_{\rm HS}+\|S_{\rm off}\|_{\rm HS}\le
 C N^{-2}\sqrt N\sum_m a_m=O(N^{-1/2}).
\]
The potentially coherent row/column collisions therefore contribute at most \(2\|T_{\rm off}\|_{\rm HS}^2+2\|S_{\rm off}\|_{\rm HS}^2=O(N^{-1})\) to centered variance; this step uses full exact unitarity, not independent traversal phases. Combining the orthogonal charge decomposition with the linear bound and \(|x+y|^2\le2|x|^2+2|y|^2\) proves
\[
 \mathbb E|Y_N-\mathbb E Y_N|^2\le C(1+V_N)/L .
\]

## 4. Dimension-free fourth moment and almost sure recovery for flat phases

We include an elementary short proof to avoid invoking an unproved concentration assumption. On a single uniform nine-point set, for a real function \(f=a+g\) with \(a=\mathbb Ef\), \(\mathbb E g=0\) and \(s^2=\mathbb E g^2\), one has \(\|g\|_\infty\le3s\), \(|\mathbb Eg^3|\le3s^3\), and \(\mathbb E g^4\le9s^4\). Define noise operator \(T_\rho f=a+\rho g\) for a fixed small \(\rho>0\), e.g. \(\rho=1/12\). The fourth binomial and \(2|a|s^3\le a^2s^2+s^4\) imply
\[
 \mathbb E(a+\rho g)^4
 \le a^4+(6\rho^2+6\rho^3)a^2s^2+(6\rho^3+9\rho^4)s^4
 \le(a^2+s^2)^2 .
\]
Thus \(T_\rho:L^2\to L^4\) is a contraction for real functions. Tensor products preserve this contraction: for two independent variables use the one-variable contraction in the first variable, Minkowski \( \|h\|_{L^4_y L^2_x}\le \|h\|_{L^2_x L^4_y}\), and the contraction in the second; then induct. On product characters the tensor noise multiplier is \(\rho^{\#\text{nonzero coordinates}}\). If a real function has polynomial support in characters with at most d nonzero coordinates, invert this noise on that finite orthogonal span (preserving real functions); its inverse \(L^2\) operator norm is at most \(\rho^{-d}\). Hence \(\|f\|_4\le\rho^{-d}\|f\|_2\). This proof is dimension-independent, and works for all real functions of the indicated support-degree.

The real centered \(Y_N\) uses characters of support at most 4, as seen in §§2–3. Take \(d=4\). We have
\[
 \mathbb E|Y_N-\mathbb E Y_N|^4\le C (\mathbb E|Y_N-\mathbb E Y_N|^2)^2
 \le C(1+V_N)^2/L^2.
\]
For every fixed \(\epsilon>0\),
\(\Pr(|Y_N-\mathbb E Y_N|>\epsilon\sqrt{1+V_N})\le C\epsilon^{-4}L^{-2}\).
On \(N=41^n\), \(L\asymp n\) and this is summable. Borel–Cantelli needs no independence across N; apply to a sequence of rational \(\epsilon\downarrow0\). The deterministic bias in §2 tends to zero without normalization, proving the claimed almost sure statement for flat phase states.

## 5. Haar states: only coarse phase-arc cap, no basis mixing needed

In the eigenbasis a Haar unit vector has weights \(E_j/S_0\), \(E_j\) independent mean-one exponential variables, \(S_0=\sum_j E_j\), by normalized complex Gaussians. For real \(x\), \(x^\top Bx=x^\top B_{\mathbb R}x\), \(B_{\mathbb R}=\Re B\) real symmetric positive semidefinite, \(\|B_{\mathbb R}\|_{\rm op}\le\|B\|_{\rm op}\), and the traces/1-quadratic coincide. Put \(E=\mathbf1+\xi\) with centered iid \(\xi_j=E_j-1\) of variance 1. The exact unnormalized scalar is
\[
 Z=E^\top B_{\mathbb R}E=V_N+2\xi^\top B_{\mathbb R}\mathbf1+\xi^\top B_{\mathbb R}\xi.
\]
Its mean \(A=V_N+\operatorname{Tr}B\), and its variance is \(O((1+V_N)/L)\): the linear variance is \(4\|B_{\mathbb R}\mathbf1\|^2\); the centered quadratic variance follows by independence and fourth moment \(\mathbb E\xi_j^4=9\), bounded by \(C\|B_{\mathbb R}\|_{\rm HS}^2\) (offdiag distinct unordered pairs orthogonal; diagonal centered squares mutually orthogonal and have zero covariance with offdiagonal terms; linear/quadratic covariance handled by Cauchy). Apply the preceding elementary noise proof on the one-coordinate space of real polynomials in \(\xi\) of degree \(\le2\): every mean-zero member satisfies \(\|g\|_4\le C\|g\|_2\) by finite-dimensional norm equivalence, since the two independent centered polynomials have positive definite Gram and ordinary moments through order eight finite. Thus \(|\mathbb E g^3|\le C^3s^3,\mathbb E g^4\le C^4s^4\); the same binomial for sufficiently small fixed \(\rho\) contracts \(L^2\to L^4\) on this subspace. Tensorize on product polynomial subspaces by the same mixed-norm inequality (each coordinate remains in its own subspace when other operators apply). In an orthonormal single-site polynomial basis starting with the constant, the noise multiplier is 1 on the constant and \(\rho\) on its centered span. Every term of the real centered \(Z\) has support in at most two nonconstant factors. Inverting product noise on that span now yields \(\mathbb E|Z-A|^4\le C(1+V_N)^2/L^2\).

The normalized return energy is \(Y_N=(N/S_0)^2 Z\). On \(S_0\ge N/2\), the factor is bounded by 4 and \(|(N/S_0)^2-1|\le C|S_0/N-1|\) by the derivative of \(x^{-2}\) for \(x\ge1/2\). Independence of the centered \(\xi_i\) gives \(\mathbb E|S_0/N-1|^4=O(N^{-2})\). Thus, on this good event, dividing the fourth moment of the normalization error from \(A\) by \((1+V_N)^2\) costs at most
\(C A^4/[(1+V_N)^2 N^2]\le C (1+V_N)^2/N^2=O(L^{-2})\)
by §1. The bad event has probability at most \(e^{N/2}\mathbb E e^{-S_0}=\exp[-(\log 2-1/2)N]\) by exponential Markov. The same summable fourth-moment tail and Borel–Cantelli yield \((Y_N-A)/\sqrt{1+V_N}\to0\) almost surely, and \(A=V_N+8/3+O(N^{-1})\).

Finally if \(V_N\) remains bounded, the almost sure error is absolute \(o(1)\); on any subsequence \(V_N\to+\infty\), the error is \(o(\sqrt{V_N})\) and \(Y_N\to+\infty\). Every extended-real accumulation subsequence is treated by these two alternatives, proving the claimed liminf/limsup transport and CUE-target equivalence.

## Scope

All estimates are for the complete actual fixed map. Randomness is only in the trial physical state, not in the operator, its eigenphases, the boundary, coupling, or the original statistic. The exact background \(8/3\) comes from a squared-tent time sum, **not** a proved CUE phase law. The theorem does not give the value of the full statistic from a single short-time measurement; it reduces a long Heisenberg time recurrence computation to one state and establishes its self-averaging offset under coarse spectral control. In the generic family formulation, whichever probability law is chosen at each dimension, Borel–Cantelli uses only summable \(L^{-2}\) and no cross-dimension independence. Standard spectral Gram and finite-product noise ideas are used without claiming their novelty; the full physical recurrence transfer and exact row/column collision control are the substantive combined mechanism here. Independent audit requested, especially variance partial traces and finite-product fourth-moment argument.


## 6. Whole fixed-clock pair measure, not merely the canonical tent

The same proof applies to every fixed \(f\ge0\) in \(C_c^2(\mathbb R)\), with sampled weights \(a_m=f(m/N)\) and *two-sided* integer clocks \(m\in\mathbb Z\) including zero. The compact \(C^2\) weight has \(\sum|\Delta^2 a_m|=O_f(N^{-1})\) and Riemann sum \(N^{-1}\sum a_m\to\int_\mathbb R f(t)\,dt\); there is no artificial jump at time zero. All Gram, partial trace, finite noise, and normalization estimates are exactly those of §§1–5 with constants depending on \(f\). The actual all-clock stationary split bound applies also to negative and zero powers; at zero \(U^0=I\), the flat state offdiag return vanishes, and the expectation formula retains this exactly. For the Haar state the corresponding normalized \(m=0\) term is exactly \(f(0)\); the raw expectation incurs at most its \(O_f(N^{-1})\) normalization offset already accounted for in §5. Define the positive locally finite clock measures
\[
 \mu_N=N^{-2}\sum_{m\in\mathbb Z}|\operatorname{Tr}U_N^m|^2\delta_{m/N},\qquad
 \nu_N(v)=\sum_{m\in\mathbb Z}|\langle v,U_N^m v\rangle|^2\delta_{m/N}.
\]
For every fixed such \(f\) the proven summable fourth-moment estimates give, almost surely along \(N=41^n\),
\[
 \frac{\nu_N(v_N)(f)-\mu_N(f)-\int f}{\sqrt{1+\mu_N(f)}}\longrightarrow0 .
\]
Choose once a countable dense collection of nonnegative smooth compactly supported tests, including for each integer \(R\ge1\) a nonnegative smooth bump at least 1 on \([-R,R]\), and dense in uniform norm on each compact with supports in a fixed enlargement. Such a family exists by separability and smooth approximation; intersect their individual probability-one events. On the intersection the preceding relation holds simultaneously for that family.

Consider any subsequence on this same probability-one event. If either clock measure family is locally bounded on it, the other is as well: for each bump, if \(\mu_N(f)\) were unbounded along a further subsequence, take one tending to infinity and the \(o(\sqrt{1+\mu_N(f)})\) error forces \(\nu_N(f)\to+\infty\); if \(\mu_N(f)\) bounded, the error is absolute \(o(1)\), so \(\nu_N(f)\) bounded. Thus the two families' local boundedness is equivalent. On every such subsequence all the countable-family test differences \(\nu_N(f)-\mu_N(f)-\int f\) tend to zero absolutely. Uniform approximation and the local mass bounds extend this to every continuous compactly supported test, signed or nonnegative (use positive/negative parts and approximate by the nonnegative family). It follows that, simultaneously on the probability-one event, for ANY subsequence and locally finite positive measure \(\mu\),
\[
 \mu_N\ \xrightarrow{\rm vague}\ \mu
 \quad\Longleftrightarrow\quad
 \nu_N(v_N)\ \xrightarrow{\rm vague}\ \mu+dt .
\]
For the reverse implication stated here, if \(\nu_N\) converges to \(\mu+dt\), local mass boundedness first follows from convergence against smooth bumps, then the test difference proves precisely convergence of \(\mu_N\) to \(\mu\). More generally any vague subsequential limit of \(\nu_N\) is obtained by adding Lebesgue measure to the corresponding vague subsequential limit of \(\mu_N\), since boundedness gives compact-test limits for their difference and positivity of any resulting deterministic limit. The probability-one event is independent of the choice of subsequence, including ones chosen afterwards. No tail tightness beyond compact intervals is needed.

The full two-sided CUE fixed-clock measure is \(\delta_0+\min(|t|,1)\,dt\): the zero-clock atom comes from the exact \(N^{-2}|p_0|^2=1\), and all other CUE expected coefficients are \(\min(|m|,N)\) by the standard exact finite formula. Thus convergence to this full pair clock measure is equivalent to
\[
 \nu_N(v_N)\ \xrightarrow{\rm vague}\ \delta_0+[1+\min(|t|,1)]\,dt
\]
for one typical actual physical state along the tower. Neither side of that equivalence is proved to converge to the displayed reference in this note. This is an all-fixed-clock-band extension of the complete recurrence transfer, not a factorial higher-order assertion.
