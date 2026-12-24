# Sharp Fourier-positive spectral mass obstruction between the critical and canonical scales

**Claim:** BGS-TRACE-1159.

This standalone extremal harmonic-analysis theorem and its native cross-scale application distinguish the exact universal comparison threshold from the unknown physical clustered mass. The quantum map is unchanged; the saturating measure is an abstract positive measure, not a physical spectrum.


**Scope.** Actual fixed literal \(U_N\), zero characteristic, \(N=41^n\), \(\tau=10^{-80}\). Use the same \(H=H_N\asymp\log N\), \(M=N^2/H\), sharp Fejér cap, and critical profile as in the independently audited critical-clock notes. This is a conditional **cross-scale** implication for the original canonical \(V_N\), not a proved positive native critical mass. All normalization is for the canonical weight \(w(t)=16(1-4|t-3/2|)_+^2\), whose integral is \(8/3\), and \(V_N=N^{-2}\sum_{m\ge1}w(m/N)|p_{m,N}|^2\).

## 1. Nested gap measures and convergence of the canonical statistic at its coarse upper scale

For unfolded eigenangles \(x_j\), let \(y_{jk}=[x_j-x_k]_N\in[-N/2,N/2)\) be the shortest centered lift, and
\[
 \zeta_N=\frac1M\sum_{j,k}\delta_{y_{jk}},\qquad
 \eta_N=\frac1M\sum_{j,k}\delta_{(N/H)y_{jk}}.
\]
The latter is exactly the critical-clock profile measure from the recent theorem. Both have total mass \(H\). By the actual sharp short-clock Fejér bound (TRACE-113), for every fixed unfolded radius \(D>0\) uniformly in the moving center \(c\), the number of eigenangles in the corresponding arc is at most \((1+o_D(1))N/(H+1)\). Center at each reference eigenangle to get \(\zeta_N\)-mass at most \(1+o_D(1)\) on each such fixed-radius gap arc. Thus \(\zeta_N\) is vaguely sequentially precompact and every limit \(\zeta\) is a finite even nonnegative subprobability: on each fixed compact interval the cap tends to at most one, and an increasing exhaustion gives \(\zeta(\mathbb R)\le1\). Same-label pairs contribute \(N/M=H/N\to0\), so any limiting atom is genuinely a concentration of distinct pairs. Centered-lift seam choices escape to infinity.

Along a subsequence where \(\eta_N\to\eta\) vaguely, pass further to \(\zeta_N\to\zeta\). The scaling relation implies
\[
                 \zeta(\{0\})\ge \eta(\mathbb R).             \tag{1}
\]
Indeed for any compactly supported continuous \(0\le f\le1\) on the critical rescaled line, with support in \([-R,R]\), \(\int f\,d\eta_N\le\zeta_N([-\delta,\delta])\) for all sufficiently large N at any fixed \(\delta>0\), since \(RH/N\to0\). Vague convergence and the compact closed-set upper bound give \(\int f\,d\eta\le\zeta([-\delta,\delta])\). Send \(\delta\downarrow0\) then exhaust R.

Let \(g\) be a compact \(C^\infty\) real function on \((0,\infty)\), or the given canonical \(w\) (continuous, compactly supported, with derivative of bounded variation). Define
\[
 W_{N,g}(y)=N^{-1}\sum_{m\ge1}g(m/N)e^{2\pi imy/N}.
\]
The finite spectral expansion gives exactly
\[
 \frac{1}{NM}\sum_{m\ge1} g(m/N)|p_{m,N}|^2
                 =\int W_{N,g}(y)d\zeta_N(y).
\]
The Riemann kernel converges uniformly on fixed compact \(y\)-intervals to \(\widehat g_+(y)=\int_0^\infty g(t)e^{2\pi ity}\,dt\). For \(1\le|y|\le N/2\), two summations by parts give \(|W_{N,g}(y)|\le C_g/y^2\). In detail, extend the sampled sequence \(a_m=g(m/N)\) by zero; then \(\sum_m|\Delta^2 a_m|\le C\operatorname{Var}(g')/N\) by writing \(\Delta a_m\) as the integral of \(g'\) over an interval of length \(1/N\), then taking and summing its adjacent differences. Thus \(N^{-1}\sum|\Delta^2 a_m|/|1-e^{2\pi iy/N}|^2\le C_g/y^2\). The shortest-lift unit-shell mass bound is uniform in every translated shell, so the tails are \(O_g(\sum_{j\ge R}j^{-2})\), including the terminal seam. The compact kernel argument applies to \(\zeta_N\to\zeta\), then Fubini for the finite limiting measure yields
\[
 \frac{1}{NM}\sum g(m/N)|p_{m,N}|^2\longrightarrow
 \int_0^\infty g(t)F(t)\,dt,\quad
 F(t)=\int_{\mathbb R}\cos(2\pi t y)\,d\zeta(y).
\]
As a Fourier transform of an even finite positive measure, \(F\) is continuous, even, positive definite. Nonnegative smooth clock tests have nonnegative physical trace energies, so \(F(t)\ge0\) on all real t by continuity. In particular
\[
 \boxed{\frac{H}{N}V_N\longrightarrow\int_{5/4}^{7/4}w(t)F(t)\,dt.} \tag{2}
\]
If this normalized limit vanishes, continuity and strict positivity of \(w\) on the open band force \(F(t)=0\) everywhere on the **closed** band \([5/4,7/4]\). A bounded canonical \(V_N\) is sufficient for this hypothesis.

## 2. Explicit 7-cycle positive-definite bound, including a quantitative clock integral

Write \(a=\zeta(\{0\})\), \(b=\zeta(\mathbb R)\le1\), \(c=\cos(\pi/7)\). For any \(\delta\in[5/12,7/16]\), choose seven time vertices of a closed polygon, divided by \(\delta\), as \(0,3,6,9,12,8,4\). The cyclic edges have four lengths \(3\delta\), three lengths \(4\delta\), all in the closed canonical band. The Gram matrix \(G_{ij}=F(t_i-t_j)\) satisfies \(G-a{\bf1}{\bf1}^{T}\succeq0\), by removing the atom at zero from its positive Fourier measure. If \(A_7\) is the adjacency matrix of the undirected cycle, its eigenvalues \(2\cos(2\pi k/7)\) give \(Q=I+A_7/(2c)\succeq0\). Hence \(\operatorname{Tr}(QG)\ge a\operatorname{Tr}(Q{\bf1}{\bf1}^T)\). Since the cyclic edges are counted in both orientations, this reads
\[
     4F(3\delta)+3F(4\delta)\ge 7[(1+c)a-cb].            \tag{3}
\]
For \(F=0\) on the band it gives \(a\le c b/(1+c)\). More strongly multiply (3) by
\[
 r(\delta)=\min\{3w(3\delta)/4,\ 4w(4\delta)/3\}\ge0
\]
and integrate from \(5/12\) to \(7/16\). The two resulting time intervals are disjoint, and after the changes \(t=3\delta\) and \(t=4\delta\) each coefficient of \(F(t)\) is \(\le w(t)\). By positivity of \(F\) their sum is \(\le\int wF\). Here the two candidate functions are \(12(12\delta-5)^2\) and \((64/3)(7-16\delta)^2\), equal at \(\delta=43/100\). Direct integration gives \(\int r(\delta)d\delta=4/1875\). Equations (1)–(3) therefore yield, on **any** subsequence with critical profile measure \(\eta\),
\[
 \boxed{\liminf\frac{H}{N}V_N\ge\frac{28}{1875}
              [(1+c)\eta(\mathbb R)-c]_+,}               \tag{4}
\]
where \([x]_+=\max(x,0)\). To justify the liminf, take a subsequence attaining it and extract a further coarse gap limit, to which the estimate just proved applies. This is a real quantitative multi-clock criterion, not a numerical claim of the existence of a high native critical mass.


## 3. Exact optimal Fourier-positive threshold and comparison law

This note strengthens the separate conditional canonical bridge. It is a sharp **comparison** theorem for the limiting finite positive even gap measures furnished by the native sharp Fejér cap, not an actual lower mass bound for the literal fixed map.

### Statement

Let \(\zeta\) be a finite even nonnegative Borel measure on the real line with \(\zeta(\mathbb R)\le1\), and let \(F(t)=\int\cos(2\pi ty)\,d\zeta(y)\). Suppose \(F(t)=0\) for every \(5/4\le t\le7/4\). Then
\[
 \zeta(\{0\})\le \beta_*\,\zeta(\mathbb R)\le\beta_*,
 \qquad
 \boxed{\beta_*=\frac{2+\sqrt3}{8}=0.4665063509\ldots .}
\]
This bound holds without requiring \(F\ge0\). Moreover it is **optimal even with** \(F\ge0\) everywhere and total mass one. Below is an explicit saturating positive measure with nonnegative continuous Fourier transform zero on the *whole* canonical interval. It is not claimed to be a spectrum or a limit of the literal physical map.

### Exact nonnegative polynomial certificate on \([-1,1]\)

Write \(r=\sqrt3\), and use ordinary Chebyshev polynomials \(T_j(\cos\theta)=\cos(j\theta)\). Put
\[
 P(x)=1+\frac{7(8-4r)}{12}T_5(x)+(7-4r)T_6(x)
              +\frac{5(8-4r)}{12}T_7(x).
\]
Direct polynomial multiplication using the usual Chebyshev recurrence gives the factorization
\[
 P(x)=\frac{320(2-r)}3(x+1)(x-r/2)^2 Q(x),
\]
where
\[
 Q(x)=x^4+A x^3+\left(\frac7{20}-\frac r{10}\right)x^2
                +\left(\frac1{10}-\frac r{40}\right)x+\frac r{40},
 \qquad A=-\frac25+\frac{7r}{10}.
\]
For a simple positive certificate, complete a square:
\[
 \begin{split}
 Q(x)&=(x^2+A x/2-1/20)^2+u x^2+v x+z,\\
 u&=17/400+r/25,\qquad v=2/25+r/100,\qquad z=-1/400+r/40,\\
 4uz-v^2&=39/8000+9r/4000>0 .
 \end{split}
\]
Since \(u>0\), the quadratic is strictly positive on the real line, so \(Q>0\). The prefactor and \(x+1\) are nonnegative on \([-1,1]\). This proves \(P\ge0\) there, with zero set precisely \(\{-1,r/2\}\). Also
\[
 P(1)=16-8r,\qquad 1/P(1)=(2+r)/8=\beta_*.
\]

Now use \(x=\cos(2\pi y/4)\). By the Chebyshev identity and the three zero Fourier coefficients \(F(5/4)=F(6/4)=F(7/4)=0\),
\[
 \zeta(\mathbb R)=\int P(\cos(2\pi y/4))\,d\zeta(y)
             \ge P(1)\zeta(\{0\}).
\]
This proves the bound. It also shows that equality when the measure has total mass one forces its support outside zero into the three sets \(y\equiv 2,\ 1/3,\ -1/3\pmod 4\).

### Explicit saturating positive comparison with zero throughout the canonical band

Set \(b_0=\beta_*\), \(b_6=(2-r)/8\). On the cyclic group of order 12 define the real, even data
\[
 d_j=b_0+\tfrac12\cos(\pi j/6)+b_6(-1)^j,\qquad j\bmod12.
\]
The values in order \(j=0,\ldots,6\) are \(1,r/2,3/4,r/4,1/4,0,0\); the rest follow by reflection. In particular every \(d_j\ge0\), \(d_0=1\), and \(d_5=d_6=d_7=0\). Their exact discrete Fourier coefficients in the convention \(d_j=\sum_{\ell=0}^{11}a_\ell e^{2\pi i\ell j/12}\) are
\[
 a_0=b_0,\quad a_1=a_{11}=1/4,\quad a_6=b_6,\quad a_\ell=0\ \text{otherwise}.
\]
All are nonnegative.

Define \(F_*\) on the real line by continuous, period-3, piecewise linear interpolation through the knots \(F_*(j/4)=d_j\). This function is nonnegative, real and even, has \(F_*(0)=1\), and vanishes identically on \([5/4,7/4]\) by the zero data at all three knots. To verify that it is the Fourier transform of a positive measure, use the periodic triangle hat of width \(1/4\) (height one, zero outside \([-1/4,1/4]\) modulo period three), translated to each knot. The coefficient with harmonic \(n\in\mathbb Z\), in the convention \(F_*(t)=\sum \widehat F_n e^{2\pi i n t/3}\), is
\[
 \widehat F_n
  =a_{n\bmod12}\left(\frac{\sin(\pi n/12)}{\pi n/12}\right)^2 ,
\]
with the continuous value at \(n=0\). Indeed the single-hat Fourier coefficient is \((1/12)\operatorname{sinc}^2(\pi n/12)\) (its integral is \(1/4\)), and the sum of the 12 translated values supplies \(12a_{n\bmod12}\). The coefficients are nonnegative, real and even, and absolutely summable by the quadratic sinc decay. Thus
\[
 \zeta_*=\sum_{n\in\mathbb Z}\widehat F_n\delta_{n/3}
\]
is finite positive even, with total mass \(\sum\widehat F_n=F_*(0)=1\); its characteristic function is exactly \(F_*\). Its mass at zero is \(\widehat F_0=a_0=\beta_*\). Nonzero multiples of twelve have zero sinc weight; every other nonzero supported residue lies in the equality set above. This proves exact saturation, not just a numerical LP bound.

### Scope for the native cross-scale bridge

For the literal spectral gap measures of the separate critical-profile theorem, write \(\zeta_N=(H_N/N)\nu_N\) on **fixed unfolded** gap coordinates and \(\eta_N=(y\mapsto (N/H_N)y)_*\zeta_N\) on critical narrow-gap coordinates. The same sharp local cap gives vague sublimits \(\zeta,\eta\) positive finite even, each of total mass \(\le1\). For every fixed radius R, the preimage of \([-R,R]\) under the dilation in \(\eta_N\) shrinks to zero in the \(\zeta_N\) coordinate; using continuous nested cutoffs and vague convergence yields \(\eta(\mathbb R)\le\zeta(\{0\})\). The companion cross-scale clock profile implies that if the canonical \(V_N\) is bounded on this subsequence, the continuous nonnegative transform of \(\zeta\) vanishes throughout the canonical clock interval. Therefore
\[
 \eta(\mathbb R)\le\beta_* .
\]
If the critical mass is strictly greater than \(\beta_*\) along a convergent subsequence, boundedness of \(V_N\) along it is impossible; the separate compactness bridge yields a strictly positive scaled lower bound. We have not shown this premise for the literal physical map. The saturating \(\zeta_*\) above shows that an improved universal threshold would require more than positivity and the canonical-band transform vanishing; it does not show that the threshold is sharp among subsequential native spectral gap profiles.

## 4. Uniform strictly positive normalized lower bound above the optimal threshold

There is in fact a qualitative constant depending only on the critical mass lower bound, not on the selected subsequence or on an unknown continuity modulus. Fix \(\beta_*<\alpha\le1\) and let \(\mathcal C_\alpha\) consist of all even nonnegative finite measures \(\zeta\) on the line with total mass \(\le1\), atom \(\zeta(\{0\})\ge\alpha\), and nonnegative Fourier transform \(F\). This class is nonempty (e.g. \(\alpha\delta_0\)) and vaguely sequentially compact. The mass and evenness are closed by continuous compact tests, and the atom condition is closed under the compact-singleton upper bound for vague convergence. To check the Fourier sign, put any nonnegative smooth compactly supported real test \(g\) on the time line. Then \(\int g(t)F(t)\,dt=\int\widehat g_+(y)\,d\zeta(y)\) (take the Fourier transform over the entire line here). The test on the right tends to zero at infinity; vague convergence extends to every continuous test vanishing at infinity because the total masses are bounded by one. Thus each positivity inequality is closed. The Fourier transform of the limiting finite measure is continuous, so the test inequalities imply its pointwise nonnegativity.

Again by the continuous Fourier transform \(\widehat w_+\) vanishing at infinity, the nonnegative objective \(I(\zeta)=\int wF=\int\widehat w_+\,d\zeta\) is continuous in this compact class and attains its infimum \(c(\alpha)\). No member has \(I=0\), by the optimal polynomial bound in Section 3. Therefore \(c(\alpha)>0\). For every actual subsequence with critical profile \(\eta(\mathbb R)\ge\alpha\), any further coarse profile belongs to \(\mathcal C_\alpha\) by (1); (2) then gives \(\liminf HV_N/N\ge c(\alpha)>0\). This is uniform over all such subsequences and all admissible gap measures; no numerical value of \(c(\alpha)\) or positive native critical mass is asserted. The threshold here is the exact optimal one for the abstract positive-measure class, not asserted to be attained by the original spectral measures.

## 5. Arithmetic shifted mass obstruction

Along a common critical/Pell subsequence of TRACE-1158, the shifted small-gap measures \(\eta_r\) and a further coarse gap limit \(\zeta\) satisfy \(\zeta(\{c_r\})\ge\eta_r(\mathbb R)\), \(c_r=41r/5\). For any fixed \(r\), this follows by the same collapse from shrinking compact gap neighborhoods to \(c_r\), continuous nested cutoffs, and vague convergence. The centers are distinct on the line. If the canonical normalized energy vanishes, put \(p(y)=P(\cos(2\pi y/4))\) for the exact nonnegative polynomial above. All its nonconstant frequencies lie in the closed canonical band. Thus \(\int p\,d\zeta=\zeta(\mathbb R)\le1\). Positivity at each of the finitely many centers, followed by exhaustion, gives
\[
  \sum_{r\in\mathbb Z} P(\cos(2\pi c_r/4))\,\eta_r(\mathbb R)\le1.
\]
In particular, for \(r\in20\mathbb Z\) the factor is \(P(1)=1/\beta_*\), so the sum of those shifted masses is at most \(\beta_*\). A strict violation on an actual common critical subsequence forces a positive coarse normalized canonical lower bound by the same compactness argument, now imposing the closed lower bounds for the atoms at fixed centers (or for a sufficiently large violating finite subcollection). This is another discriminating conditional bridge from the entire macroscopic Pell profile, not a singleton clock statement. No actual violation is established.

The independently maintained [exact quadratic-field replay](../../computations/verification/replay_optimal_canonical_mass_threshold.py) verifies the polynomial factor, square completion, positive nodal values, Fourier coefficients and reciprocal mass. Both ordinary and optimized modes pass. This finite replay establishes the algebraic identities, while the analytic argument proves the extremal statement.

## 6. General autocorrelation-mixture closure and stronger physical-profile obstruction

**Scope.** This theorem uses the exact finite spectra of the literal fixed map, their deterministic sharp local Fejér cap, and the canonical weighted trace statistic. It proves extra structure of every limiting fixed-unfolded normalized gap measure, not an assertion that the abstract optimal Fourier-positive measure is realized by native spectra. The improved mass bound is conditional on bounded canonical energy; the actual positive mass premise needed to force divergence is not established.

### F1. A general cluster-autocorrelation closure theorem

Let \(x_{1,N},\ldots,x_{N,N}\) be any multiset of unfolded points on the circle of circumference \(N\), and let \(P_N>0\) be a scale. Suppose that for every fixed \(D>0\)
\[
 \sup_{c}\#\{j:\operatorname{dist}(x_{j,N}-c,N\mathbb Z)\le D\}
       \le (1+o_D(1))P_N.
 \tag{1}
\]
The original native TRACE-113 short-trace argument proves this with \(P_N=N/H_N\). Define
\[
 \zeta_N=\frac1{NP_N}\sum_{j,k=1}^N\delta_{[x_{j,N}-x_{k,N}]_N}
\]
where centered shortest lifts are used. By (1) each fixed compact interval has mass at most \(1+o(1)\), so every subsequence admits a vaguely convergent further subsequence to a finite even nonnegative measure \(\zeta\) with total mass at most one.

**Claim.** Each such limit has a representation
\[
 \boxed{\zeta=\int_{\mathcal P(\mathbb R)}\sigma*\widetilde\sigma\,d\Pi(\sigma),\qquad
        \Pi\ge0,\quad\Pi(\mathcal P(\mathbb R))=\zeta(\mathbb R)\le1 .}
 \tag{2}
\]
Here \(\widetilde\sigma(B)=\sigma(-B)\), \(\mathcal P(\mathbb R)\) denotes weak-topology Borel probability measures, and all \(\sigma\) in the mixture can be chosen to have median zero, meaning \(\sigma((-\infty,0])\ge1/2,\ \sigma([0,\infty))\ge1/2\). Thus (2) is stronger than nonnegative measure and nonnegative Fourier transform. No fixed bound on cluster diameter is assumed.

#### F1.1. Exact translated finite-bin identity

Fix \(D>0\) and along the chosen vague-convergent sequence divide the circle into \(B_N=\lfloor N/D\rfloor\) bins of equal length \(\ell_N=N/B_N\to D\) (large N so \(B_N\ge3\)). Rotate the partition by a uniform \(s\in[0,\ell_N)\). For each bin b with \(q_b>0\) points, lift its points in increasing order from its left endpoint, subtract any deterministic median (e.g. the lower median by order index), and let \(\sigma_{b,N,s}\) be the equally weighted probability on those lifted, centered points. This is a measurable function of s; away from finitely many membership changes the bin translation does not change the median-centered points. Each such measure has median zero and support in \([-\ell_N,\ell_N]\).

Form the finite positive measure on probabilities
\[
 \Pi_{N,D}=\mathbf E_s\sum_{b:q_b>0}\frac{q_b^2}{NP_N}
                                \delta_{\sigma_{b,N,s}}.
 \tag{3}
\]
Its mass is at most \( (1+o_D(1)) \sum_b q_b/N=1+o_D(1)\), since (1) applies to every bin of length \(\ell_N\). For \(N\) large all these measures are supported in the compact family of probabilities with support in \([-2D,2D]\) and median zero. That family is weakly compact: tightness of support and closedness of the two median inequalities by portmanteau. Thus along a further subsequence, \(\Pi_{N,D}\) converges weakly as a finite measure on that compact family, to a finite positive \(\Pi_D\).

For every pair j,k having shortest gap y, the probability under a translated mesh that the two labels lie in one bin is exactly \((1-|y|/\ell_N)_+\). To verify, for \(|y|\le\ell_N\) the fraction of shifts with a bin boundary between the two points is \(|y|/\ell_N\); their complementary arc has length \(N-|y|\ge2\ell_N\) for large N, so joining across it cannot put the points in a common bin. When \(\ell_N<|y|\le N/2\), their minimum distance is greater than a bin length. At y=0, including repeated labels and exact same labels, the probability is one. Boundary ties have shift probability zero. Also any same-bin lifted difference agrees with the centered shortest gap, since its magnitude is less than \(\ell_N<N/2\). Median translation cancels from the difference. Therefore the full exact autocorrelation mixture is
\[
 \int\sigma*\widetilde\sigma\,d\Pi_{N,D}(\sigma)
           =(1-|y|/\ell_N)_+\,\zeta_N(dy).             \tag{4}
\]
Indeed \(\sigma_{b,N,s}*\widetilde{\sigma}_{b,N,s}\) has weight \(1/q_b^2\) on each ordered difference inside bin b, which is exactly canceled by the numerator of the weight in (3).

For any bounded continuous function \(f\) on the line, \(\sigma\mapsto\int f\,d(\sigma*\widetilde\sigma)\) is bounded and weakly continuous by weak convergence of product probability measures and continuity of subtraction. The right side of (4) converges against f to \(\int f(y)(1-|y|/D)_+\,d\zeta(y)\), since the triangular factors converge uniformly, have support in a single fixed compact region, and the local masses are uniformly bounded. Hence
\[
 \int\sigma*\widetilde\sigma\,d\Pi_D(\sigma)
           =(1-|y|/D)_+\,\zeta(dy)=:\zeta_D(dy).
 \tag{5}
\]
We may choose such a \(\Pi_D\) for each positive integer D separately, or take a diagonal subsequence of N; the right sides always use the same prescribed vague limit \(\zeta\).

#### F1.2. Increase D without assuming bounded diameters

The measures \(\zeta_D\) converge to \(\zeta\) in total variation, by finiteness of \(\zeta\) and dominated convergence of the nonnegative triangular factors. Hence the total masses of \(\Pi_D\) tend to \(\zeta(\mathbb R)\). We need tightness of these weighted cluster distributions as D increases.

For any median-zero probability \(\sigma\) and \(R>0\),
\[
 \sigma(|x|>R)\le 2(\sigma*\widetilde\sigma)(|y|>R).
 \tag{6}
\]
Indeed for \(x>R\), the choices \(x'\le0\) have probability at least \(1/2\) and yield \(x-x'>R\); for \(x<-R\), the choices \(x'\ge0\) yield \(x-x'<-R\). The two regions of \(x\) are disjoint. Integrating (6) and using (5) yields the uniform bound
\[
 \int \sigma(|x|>R)\,d\Pi_D(\sigma)
       \le 2\zeta_D(|y|>R)\le2\zeta(|y|>R).
 \tag{7}
\]
Given \(\epsilon>0\), choose radii \(R_j\uparrow\infty\) so that \(2\zeta(|y|>R_j)\le \epsilon\, 2^{-j}/j\). By Markov and the union bound, each \(\Pi_D\) places mass at most \(\epsilon\) outside
\[
 K=\{\sigma\in\mathcal P(\mathbb R):\ \sigma(|x|>R_j)\le1/j\ \text{for all}\ j\ge1\}.
\]
The set K is uniformly tight; it is closed by the lower semicontinuity of mass of the open tails under weak convergence. By Prokhorov's compactness theorem K is compact in \(\mathcal P(\mathbb R)\). This makes the finite measures \(\Pi_D\) tight on the Polish probability space (their masses are bounded by one). Extract a weakly convergent subsequence \(\Pi_D\to\Pi\), finite and positive; its mass is \(\zeta(\mathbb R)\), and it too is supported on median-zero probabilities. Passing (5) to the limit for each bounded continuous f using the convolution-continuity already checked and the TV convergence \(\zeta_D\to\zeta\) proves (2). This addresses escape of cluster centers and uncontrolled growth of the bin diameter separately; there is no total-mass tightness assumption on the original \(\zeta_N\).

### F2. Explicit improved canonical mass cap

Assume the nonnegative Fourier transform
\[
 F(t)=\int e^{2\pi i ty}\,d\zeta(y)
\]
vanishes on the whole canonical band \([5/4,7/4]\). For the original native subsequences this condition follows from bounded \(V_N\) by the companion cross-scale profile at time \(m\asymp N\). By (2) and Fubini,
\[
 F(t)=\int |\widehat\sigma(t)|^2 d\Pi(\sigma),\qquad
 \widehat\sigma(t)=\int e^{2\pi i t x}\,d\sigma(x).
\]
For each rational t in the canonical band, the integral of the nonnegative continuous function \(|\widehat\sigma(t)|^2\) is zero, so the integrand vanishes \(\Pi\)-almost everywhere. Intersecting these countably many full-measure sets and using continuity of each \(\widehat\sigma\) proves \(\widehat\sigma(t)=0\) on the entire band simultaneously for almost every cluster probability.

Write \(\beta_*=(2+\sqrt3)/8\), the exact optimal constant of the companion harmonic comparison theorem, with nonnegative polynomial P having constant Fourier coefficient 1 and frequencies \(5/4,6/4,7/4\). For every x, translate the cluster probability by \(-x\). Its complex Fourier coefficients at the three frequencies still vanish. The same P integration therefore bounds **every single atom**
\[
  \sigma(\{x\})\le 1/P(1)=\beta_*.
 \tag{8}
\]
This argument requires no symmetry of \(\sigma\), since the complex vanishings imply the real cosine integrals after arbitrary translation are zero.

The atom at zero of \(\sigma*\widetilde\sigma\) is the probability of equality of two independent samples of \(\sigma\), namely \(\sum_i p_i^2\) over its countably many atoms of masses \(p_i\). Here \(0\le p_i\le\beta_*\), \(\sum_i p_i\le1\). The elementary convex maximum is at two masses \(\beta_*\) and one remainder \(1-2\beta_*\), because \(1/3<\beta_*<1/2\). More formally let the nonincreasing list be padded with zeroes and compare its partial sums to those of \((\beta_*,\beta_*,1-2\beta_*,0,\ldots)\); the first two are bounded by \(\beta_*,2\beta_*\), and all later by one. Convexity gives the squared-sum maximum (or apply the finite mass-concentration move transferring from a smaller positive entry to a larger one below the cap, then limit over finite lists). Thus
\[
 (\sigma*\widetilde\sigma)(\{0\})\le
    2\beta_*^2+(1-2\beta_*)^2
    =\boxed{\gamma_*=\frac{21-4\sqrt3}{32}=0.4397436490\ldots}.
 \tag{9}
\]
With (2), equality of Borel measures (or monotone continuous cutoffs shrinking to zero) gives
\[
 \boxed{\zeta(\{0\})\le\gamma_*\zeta(\mathbb R)\le\gamma_*.} \tag{10}
\]
This is strictly stronger than the unrestricted Fourier-positive cap \(\beta_*\). It is not claimed to be optimal for autocorrelation mixtures.

For the native critical narrow-gap measures \(\eta_N\) in the other profile, joint vague subsequences satisfy \(\eta(\mathbb R)\le\zeta(\{0\})\), by shrinking the preimage of any fixed compact interval under the dilation \(N/H_N\) and using nested nonnegative continuous cutoffs. Consequently under bounded canonical \(V_N\) along the subsequence,
\[
 \eta(\mathbb R)\le\gamma_*<\beta_*.
\]
The sharply identified narrow-gap mass cannot exceed this explicit constant if the desired canonical statistic stays bounded. Conversely, if a native critical subsequence has limiting \(\eta(\mathbb R)>\gamma_*\), it cannot have bounded canonical \(V_N\); in fact its canonical scaled-energy subsequential limits are strictly positive by the joint profile and compactness, provided the relevant closure is carried out with the actual measures.

### F3. Why the abstract endpoint equality example is excluded

For the separate sharp unrestricted harmonic comparison theorem, equality \(\zeta(\{0\})=\beta_*,\ \zeta(\mathbb R)=1\) forces the support away from zero into the congruence classes \(2,\pm1/3\pmod4\). If an autocorrelation mixture has this support, then almost every component probability \(\sigma\) has every pairwise difference of its support in this allowed set together with zero (by positivity; open neighborhoods of two support points have positive product mass). Three distinct support points are impossible. Indeed for \(x<y<z\), the two positive differences \(y-x,z-y\) and their positive sum \(z-x\) must all be in the allowed classes, but no sum of two residues from \(\{2,\pm1/3\}\) modulo 4 belongs to that set. A nonzero multiple of 4 is also forbidden. Thus every component is supported on at most two points. Such a probability cannot have its Fourier transform zero throughout an open interval. This recovers strictness qualitatively; the atom-mass inequality (10) is a stronger quantitative statement and does not require equality or any triangle support assumption.

**Boundary.** This proves a new deterministic structural restriction for actual finite spectral configurations satisfying the sharp local cap, thereby improving the conditional native cross-scale obstruction from \(\beta_*\) to an explicit \(\gamma_*\). It does not prove that the literal map's narrow-gap mass exceeds \(\gamma_*\), prove weak Sine₂, or establish the canonical \(8/3\) value or its failure.


### F4. Stronger explicit cap from simultaneous two-atom cancellation

The one-atom inequality (8) is not the best consequence of a cluster's vanishing Fourier transform on the whole band. In fact *every pair* of its atoms obeys a sharper sum bound.

Let \(p,q>0\) be masses at distinct points separated by \(d>0\), and put \(s=p+q\le1\). Since \(\widehat\sigma(t)=0\) for every \(t\in[a,b]=[5/4,7/4]\), the remaining measure of mass \(1-s\) must cancel these two contributions. After a common phase rotation,
\[
 |p+q e^{2\pi i td}|^2=s^2-4pq\sin^2(\pi t d)\le(1-s)^2.
\]
Therefore \(2s-1\le4pq\min_{a\le t\le b}\sin^2(\pi td)\).

The exact elementary phase extremum is
\[
 \sup_{d>0}\min_{a\le t\le b}\sin^2(\pi td)=\cos^2(\pi/12)=\frac{2+\sqrt3}4.
 \tag{11}
\]
To verify, suppose the minimum exceeds \(\cos^2(\pi/12)\). The interval \([ad,bd]\subset(0,\infty)\) must then lie entirely in one open component of \(\{u:\sin^2(\pi u)>\cos^2(\pi/12)\}\), namely \((j+5/12,j+7/12)\) for an integer \(j\ge0\). This would require \(b(j+5/12)<a(j+7/12)\), impossible because \(b-a>0\) and \(5b/12=7a/12\). For \(d=1/3\), the interval is exactly \([5/12,7/12]\), attaining the value. This proves (11) including the supremum and equality example.

Using \(4pq\le s^2\), write \(c=\sin(\pi/12)=(\sqrt6-\sqrt2)/4\), so the above constraint implies
\[
 (1-c^2)s^2-2s+1\ge0.
\]
The two roots are \(1/(1+c)\) and \(1/(1-c)>1\); since \(0<s\le1\),
\[
 \boxed{p+q\le s_*=\frac1{1+\sin(\pi/12)}=0.7943953532\ldots.}
 \tag{12}
\]

Combine (12) with the per-atom bound \(p_i\le \beta_*=(2+\sqrt3)/8\). The exact maximum of the squared sum of a nonincreasing nonnegative list with total at most one, this one-atom cap, and the two-atom sum cap is
\[
 \boxed{\gamma_{**}=\beta_*^2+(s_*-\beta_*)^2+(1-s_*)^2
                   =0.3674126440\ldots.}
 \tag{13}
\]
Here is a complete elementary optimization (this is the maximum under these atomic inequalities; attainability by a Fourier-zero cluster probability is not asserted). If the largest atom \(x\le s_*/2\), each mass is at most \(s_*/2\). By convexity or partial-sum majorization, the squared sum is at most \(2(s_*/2)^2+(1-s_*)^2\), since \(s_*/2>1/3\) and \(1-s_*\le s_*/2\). If \(s_*/2\le x\le\beta_*\), all remaining atom masses are at most \(s_*-x\) by (12), with total at most \(1-x\). We have \(s_*-x\ge1-s_*\) throughout this interval: indeed \(s_*>3/4\), \(\beta_*<1/2\), and so \(\beta_*<2s_*-1\). Thus the remaining squared sum is at most \((s_*-x)^2+(1-s_*)^2\), filling one mass to its cap and putting the residual into one entry; convexity or the same partial-sum majorization justifies this even if some total atomic mass is missing into a diffuse part. The total bound \(x^2+(s_*-x)^2+(1-s_*)^2\) is increasing for \(x\ge s_*/2\), attaining its maximum at \(\beta_*\). It dominates the first-case bound since the latter is its value at \(s_*/2\). Finally \(s_*/2<\beta_*<1/2\) follows e.g. \(c>1/4,\ c<1/3\) from the exact radical expression, giving \(3/4<s_*<4/5\), and \(\beta_*>9/20\). This proves (13) for a finite or countably infinite atomic list, including empty lists and measures with continuous mass.

Applying (13) to each Fourier-zero probability in the actual mixture (2) strengthens (10) to
\[
 \boxed{\eta(\mathbb R)\le\zeta(\{0\})\le
        \gamma_{**}\zeta(\mathbb R)\le\gamma_{**}<0.368}
\]
on every native joint subsequence with bounded canonical \(V_N\); this is an intermediate explicit cluster-class obstruction. The result does not evaluate the actual \(\eta\) mass, does not prove optimality of \(\gamma_{**}\) for Fourier-zero probability clusters, and does not imply canonical divergence without a native mass premise.


The autocorrelation-mixture class of total weight at most one is vaguely closed: apply the same translated-bin taper to each probability component on the real line, with normalized restriction weights equal to the square of its bin mass; their sum is at most one. For each fixed D the mixture measures are supported on the median-centered compact class. Pass to the limit at fixed D, then increase D using the same integrated tightness inequality. Thus the compactness argument of Section 4 works on this stronger class, with alpha greater than gamma**. All restrictions are on the coarse spectral-profile class and no lower bound for the actual critical mass is implied.

### F5. Exact optimization of the undegraded two-atom inequality

One can improve (13) slightly by retaining the product \(pq\) rather than replacing it by \(s^2/4\). With \(r=\sqrt3\), \(A=2+r\), the same pair calculation and (11) give
\[
 (2-Ap)q\le1-2p
\]
for every pair of distinct atoms p,q. Since \(p\le\beta_*<1/2<2/A\), the denominator is positive. Write \(q(p)=(1-2p)/(2-Ap)\). If the largest mass \(p\) is at most \(p_0=s_*/2\), fill at most two masses \(p_0\) and the remainder as in F4, giving \(G_0=2p_0^2+(1-2p_0)^2\). Otherwise \(p\in[p_0,\beta_*]\), all remaining masses are at most \(q(p)\), and \(q(p)\le p\) because \(q\) is strictly decreasing and \(q(p_0)=p_0\).

Let \(p_*=2r-3=r/A\). Then \(p_0<p_*<\beta_*\), and the remaining mass \(1-p\) lies between \(q(p)\) and \(2q(p)\) on \([p_0,p_*]\), and between \(2q(p)\) and \(3q(p)\) on \([p_*,\beta_*]\). To check the first two thresholds, \(1-p\ge q(p)\) since \(q(p)\le p<1/2\), and
\[
 1-p-2q(p)=\frac{p(Ap-A+2)}{2-Ap}
\]
changes sign exactly at \(p_*\). For the last threshold use \(q(p)\ge q(\beta_*)=2(2-r)/(9-4r)>1/4\), the last inequality equivalent to \(7>4r\), while \(1-p<1-p_*<3/4\). Thus convex mass filling bounds the full squared sum, even with diffuse mass, by
\[
 \begin{cases}
 G_1(p)=p^2+q(p)^2+(1-p-q(p))^2,& p_0\le p\le p_*,\\
 G_2(p)=p^2+2q(p)^2+(1-p-2q(p))^2,&p_*\le p\le\beta_*.
 \end{cases}
\]

For exact verification of the first maximum, differentiation and expansion in \(\mathbb Q(r)[p]\) give
\[
 G_1'(p)=
 -\frac{(104+60r)
 (p^2+(-8+4r)p+2-r)
 (p^2+(-5/2+r)p+14-8r)}{(2-Ap)^3}.
\]
The first parenthesis is nonpositive on this interval, since its negative multiple \(-A\) equals \((2-Ap)(p-q(p))\). The second parenthesis is strictly increasing there: \(2p-5/2+r>0\) follows from \(p\ge p_0>0.39\), \(r>1.72\). The rough lower bound \(p_0>0.39\) follows from \(c=\sin(\pi/12)<0.28\), using the exact radical. Hence \(G_1'\) can change sign only from negative to positive on the interior, so its maximum is one endpoint. We have \(G_1(p_0)=G_0\) and \(G_1(p_*)=35-20r\). The latter is larger: \(r<1.7321\) by squaring, \(p_0<0.3973\) because \(c^2=(2-r)/4>2679/40000>(1027/3973)^2\). Therefore \(G_0<2(3973/10000)^2+(1-2(3973/10000))^2=17894187/50000000<179/500<35-20r\). Here the first monotonic bound uses \(p_0>1/3\). These rational comparisons also easily give \(p_0<p_*<\beta_*\) (the latter is equivalent to \(r<26/15\)).

On \([p_*,\beta_*]\) put \(R=1-p-2q(p)\ge0\). We have \(p_* >0.45\), \(q(p)>1/4\), \(R<0.05\), \(p<1/2\), and \(q'(p)=-(2-r)/(2-Ap)^2\le-A<-3\). Thus
\[
 G_2'(p)=2(p-R)+4q'(p)(q(p)-R)<1-12(1/4-1/20)<0.
\]
This gives the maximum at \(p_*\). Since \(q(p_*)=2-r\) and \(p_*+2q(p_*)=1\), the maximum of this stronger atomic-inequality optimization is precisely
\[
 \boxed{\gamma_{***}=p_*^2+2q(p_*)^2=35-20\sqrt3=0.3589838486\ldots.} \tag{14}
\]
The component Fourier-zero clusters need not attain this purely atomic feasible maximum (indeed a three-atom probability cannot have its Fourier transform zero on an interval). Therefore (14) is a certified upper bound, not a claimed optimal Fourier-zero-cluster constant.

The explicit native consequence under bounded canonical \(V_N\) improves to \(\eta(\mathbb R)\le\zeta(\{0\})\le\gamma_{***}\zeta(\mathbb R)\le\gamma_{***}<0.359\). This supersedes the weaker quantitative inequalities in F2 and F4, but all require the same joint limiting and bounded-canonical assumption; no unconditional lower bound on native critical gap mass has been obtained.


### F6. Vague closure of the mixture class and uniform canonical-energy separation

The cluster-autocorrelation structure is stable under vague limits even if total mass escapes. Let \(\mathcal C\) consist of measures \(\zeta=\int\sigma*\widetilde\sigma\,d\Pi(\sigma)\) with \(\Pi\) finite positive of mass at most one. Every such \(\zeta\) is finite even positive of mass at most one and has nonnegative continuous Fourier transform. Suppose \(\zeta_\ell\in\mathcal C\) converge vaguely to a positive measure \(\zeta\). For fixed D, apply the translated-bin construction not to discrete N points but to each component probability \(\sigma\) in a representing mixture for \(\zeta_\ell\): partition the real line into intervals \([s+jD,s+(j+1)D)\), \(j\in\mathbb Z\), with \(s\) uniform in \([0,D)\). In each bin of positive mass \(q_j\), form the conditional probability of \(\sigma\) in the bin, centered at a median, and assign weight \(q_j^2\). The weights sum to at most \(\sum q_j=1\). This construction is Borel: the bin mass and the conditional integrals of a countable convergence-determining family of continuous functions are measurable integrals of Borel functions in \((\sigma,s)\); a median can be selected as the leftmost point reaching half the conditional mass via its distribution function, with measurable quantile. Empty bins are omitted. Countable sums of the nonnegative weighted measures and the shift integral define a finite positive measure on probabilities.

Averaging over the shifts gives the identity (4) with taper \((1-|y|/D)_+\), now by integrating the same elementary probability of same-bin assignment against the product probability \(\sigma\otimes\sigma\). Integrate this construction over the representing \(\Pi_\ell\); the resulting finite measure on median-zero probabilities supported in \([-D,D]\) has mass at most one and mixture equal to \((1-|y|/D)_+\zeta_\ell\). For fixed D pass to a weak subsequence of these finite measures on the compact support-bounded probability family. The right sides pass by vague convergence with compact taper. This supplies \(\Pi_D\) representing the tapered \(\zeta\), as in (5). The median-tail estimate (6)–(7) then gives tightness in the D→∞ limit, and hence the identical proof yields a representing \(\Pi\) for \(\zeta\). Thus \(\mathcal C\) is vaguely closed, with no tightness assumption on the initial sequence \(\zeta_\ell\).

As a consequence, for any fixed \(\alpha>\gamma_{***}\), the normalized class
\[
 \mathcal C_\alpha=\{\zeta\in\mathcal C:\zeta(\{0\})\ge\alpha\}
\]
is vaguely compact (if nonempty): uniformly bounded total masses give vague precompactness; atom lower bounds at the fixed point zero pass to the limit by nonnegative compact continuous majorants of its indicator shrinking to zero; and the mixture class itself is closed. Let \(w\) be the actual nonnegative canonical squared-tent weight, strictly positive on the interior of \([5/4,7/4]\) and zero off the interval, and define
\[
 J(\zeta)=\int_0^\infty w(t)\widehat\zeta(t)\,dt
         =\int_\mathbb R\widehat w_+(y)\,d\zeta(y).
\]
This functional is nonnegative on \(\mathcal C\); it is vaguely continuous under the mass bound because the continuous function \(\widehat w_+\) tends to zero at infinity (Riemann--Lebesgue and compact support of w). If \(J(\zeta)=0\), continuity and nonnegativity of \(\widehat\zeta\), and positivity of w in the interior, force the entire closed canonical band to vanish. Then F5 implies \(\zeta(\{0\})\le\gamma_{***}\), contrary to \(\alpha>\gamma_{***}\). Therefore a nonempty \(\mathcal C_\alpha\) has
\[
 c(\alpha):=\min_{\zeta\in\mathcal C_\alpha}J(\zeta)>0 .
\]
This is a uniform strict gap, though not an explicit numerical evaluation of \(c(\alpha)\).

Apply the companion joint canonical and critical-clock profile to the literal \(U_N\) along any sequence with critical limit \(\eta\) of mass \(\ge\alpha>\gamma_{***}\). Every further sequence has a joint fixed-unfolded limit \(\zeta\in\mathcal C\), with \(\zeta(\{0\})\ge\eta(\mathbb R)\). The canonically weighted trace convergence states \(H_N V_N/N\longrightarrow J(\zeta)\) along that further subsequence. Thus \(\liminf H_N V_N/N\ge c(\alpha)>0\) along the original critical-limit sequence. This gives divergence at order \(N/H_N\) under the stated mass premise, not merely failure of boundedness. The premise has not been verified for the native fixed map.



### F7. Stronger arithmetic bounds from actual autocorrelation mixtures on quotient circles

Use the independently audited median-centered autocorrelation-mixture closure theorem in F1–F6. It proves \(\zeta=\int\sigma*\widetilde\sigma\,d\Pi(\sigma)\), where \(\Pi\) is positive finite of mass \(b=\zeta(\mathbb R)\le1\) and each \(\sigma\) is a real-line probability. If \(I(\zeta)=\int wF=0\), then \(\widehat\sigma(t)=0\) on the entire canonical band for almost every component by positivity of \(\int|\widehat\sigma(t)|^2d\Pi\) and a countable dense time set. That theorem uses exact atom and pair cancellation to establish the improved real-line atom cap \(\gamma_3=35-20\sqrt3\) for each component's autocorrelation. Hence the scalar native condition and uniform compactness consequence are now strengthened from \(\beta_*\) to \(\gamma_3\); \(\beta_*\) remains the sharp comparison constant in the larger unrestricted Fourier-positive class, and §2 retains its explicit quantitative coefficient.

For a quotient length \(d_0>0\), project \(\sigma\) to the probability \(\bar\sigma\) on \(\mathbb R/d_0\mathbb Z\). Its Fourier coefficient at integer \(k\) is \(\widehat\sigma(k/d_0)\). Also
\[
 (\sigma*\widetilde\sigma)(d_0\mathbb Z)=\sum_i \bar p_i^2
\]
where \(\bar p_i\) are its projected atom masses: the left side is the event that two independent samples project to the same circle point. Thus the real-line Fourier-zero atomic constraints can sometimes be carried over to projected atomic **coset** masses even with only finitely many Fourier constraints.

#### F7.1. The Pell classes \(j\equiv0\bmod20\)

Take \(d_0=4\). The three Fourier coefficients \(k=5,6,7\) vanish for every relevant \(\bar\sigma\). Translate any projected atom to zero and integrate the same nonnegative polynomial \(P(\cos(2\pi x/4))\) from §3, now on the quotient circle; the integrals are unchanged by the translate because all three complex coefficients are zero. This gives \(\bar p_i\le\beta_*\). For any two distinct projected atoms with separation \(v\) mod one (in units of the quotient circumference), the same triangle residual at these three Fourier clocks gives
\[
 2(\bar p+\bar q)-1\le4\bar p\bar q\min_{k=5,6,7}\sin^2(\pi k v).
\]
The exact discrete phase extremum is still
\[
 \sup_v\min_{k=5,6,7}\sin^2(\pi k v)=\cos^2(\pi/12).
\]
Indeed if all three exceed this value, the fractional parts \(kv\) lie in \((5/12,7/12)\). Consecutive differences force \(v\) modulo one into \((-1/6,1/6)\). By reflection symmetry replace v by \(1-v\) if needed and take \(0\le v<1/6\). Then \(5v<5/6\), so \(5v>5/12\) implies \(v>1/12\); now \(7v\in(7/12,7/6)\), which has no fractional part in the required central interval. Contradiction. The choice \(v=1/12\) attains the exact value.

Thus the one- and simultaneous two-atom **undegraded** inequalities are identical to those in F5; its exact optimization applies to projected masses:
\[
 (\sigma*\widetilde\sigma)(4\mathbb Z)\le\gamma_3.
\]
Integrate the mixture and combine with the shifted-point collapse (6), noting \(c_j=41j/5\) lies in \(4\mathbb Z\) precisely when \(j\in20\mathbb Z\). Under normalized zero canonical energy this gives the stronger arithmetic condition
\[
 \boxed{\sum_{j\in20\mathbb Z}\eta_j(\mathbb R)\le
 \zeta(4\mathbb Z)\le\gamma_3\,\zeta(\mathbb R)\le\gamma_3.} \tag{8}
\]
No inference about the exact singleton clock remainder \(m\equiv0\bmod T\) is asserted.

#### F7.2. An all-Pell-shift total mass obstruction

Even defect spread across many different \(j\bmod20\) is constrained. Project instead onto the circle of length \(d_0=41/5\), the exact spacing of all shifted centers. Its Fourier coefficients \(k=11,12,13,14\) vanish since \(5k/41\in[5/4,7/4]\). Any projected atom \(p\le1/2\) by triangle cancellation at any one of these nonzero Fourier modes. For two projected atoms the same pair inequality holds, now with
\[
 \sup_v \min_{k=11,12,13,14}\sin^2(\pi k v)
 =\cos^2(3\pi/50)=:K_P .
\]
Indeed all strict violations would require all four fractional parts in \((11/25,14/25)\); consecutive differences imply \(v\in(-3/25,3/25)\) mod one. By reflection take \(0\le v<3/25\). Then \(11v<33/25\), so a fractional part in the required central interval must arise from \(11v\in(11/25,14/25)\) itself. Thus \(1/25<v<14/275\), giving \(14v\in(14/25,196/275)\), impossible. Equality is realized by \(v=1/25\).

Write \(c_P=\sin(3\pi/50)\), \(A_P=4K_P=4(1-c_P^2)\), \(s_P=(1+c_P)^{-1}\), \(p_0=s_P/2\), \(p_*=1-2/A_P\). The resulting sharp elementary pair constraint is
\[
 2(p+q)-1\le A_P p q,\qquad
 q\le Q(p)=\frac{1-2p}{2-A_Pp}\quad(0\le p\le1/2).
\]
The denominator is positive throughout since \(A_P<4\). The sorted projected masses have total at most one. If their largest \(p\le p_0\), convex filling gives squared sum at most \(G_0=2p_0^2+(1-2p_0)^2\), since \(p_0>1/3\). If \(p\ge p_0\), the remaining cap is \(Q(p)\le p\), with \(Q'(p)=-(4-A_P)/(2-A_Pp)^2<0,\ Q(p_0)=p_0\). On \([p_0,p_*]\) one has \((1-p)/2\le Q(p)\le1-p\) (the equality for the first bound occurs at \(p_*\)); the convex maximum under the cap is at most \(p^2+Q(p)^2+(1-p-Q(p))^2\). Setting \(s=p+Q(p)\), the pair equality gives \(pQ=(2s-1)/A_P\), so that expression is the convex quadratic \(2s^2-2s+1-2(2s-1)/A_P\). Since \(Q'(p_0)=-1\) and \(Q'\) is decreasing, s decreases from \(s_P\) to \(p_*+(1-p_*)/2\), and the maximum occurs at an endpoint. At the first it is \(G_0\); at the other it is \(G_*=p_*^2+(1-p_*)^2/2\). For \(p\ge p_*\), the remaining squared sum is at most \(Q(p)(1-p)\); the derivative of \(p^2+Q(p)(1-p)\) is \(2p-Q+(1-p)Q'\le1-\tfrac12/(4c_P^2)<0\), since \(2-A_Pp_*=4c_P^2\). Thus this last bound is at most \(G_*\).

For explicit rigorous ordering estimates, \(.18<c_P<.19\) follows from \(3.14<\pi<22/7\) and \(x-x^3/6\le\sin x\le x\) at \(x=3\pi/50\). Consequently \(.84<s_P<.848,\ .42<p_0<.424,\ .48<p_*<.49\). In particular \(G_0>.84^2/2+.16^2=.3784\) because \(s^2/2+(1-s)^2\) is increasing for \(s>2/3\), whereas \(G_*<.49^2+.51^2/2=.37015\). This proves the exact maximum of this **atomic inequality upper bound** is
\[
 \gamma_P=\frac{s_P^2}{2}+(1-s_P)^2
          =0.379545697321\ldots .
\]
No attainability by a Fourier-zero quotient probability is claimed. It follows that every relevant component satisfies \((\sigma*\widetilde\sigma)((41/5)\mathbb Z)\le\gamma_P\). With the mixture and the shifted-point collapses (6), exhaust finite sets to obtain the new *total* joint-profile mass criterion:
\[
 \boxed{\sum_{j\in\mathbb Z}\eta_j(\mathbb R)
   \le\zeta((41/5)\mathbb Z)\le\gamma_P\,\zeta(\mathbb R)\le\gamma_P}
 \qquad\text{if }\int wF=0.                             \tag{9}
\]
Thus spread of critical mass across shifted Pell sectors can force canonical divergence even with \(\eta_0(\mathbb R)<\gamma_3\). On a fixed common joint-profile subsequence, violation of either (8) or (9) implies \(\liminf HV_N/N>0\) by the same extraction/contradiction argument. If a fixed finite subset of the corresponding shifted atom masses exceeds its bound by a fixed margin, the compact **mixture** class of the companion theorem yields a uniform strictly positive normalized lower bound depending on the finite set and margin (closedness of its sum of finitely many point-atom lower constraints). Infinite violating sums admit such a finite subset. We have not established any such native mass violation, nor optimized these quotient-clock constraints beyond the exact atomic inequalities used.
