# Positive-frequency diffraction under a fixed weak Sine₂ law: domination, band saturation, and all possible excesses

**Scope.** Deterministic circular arrays observed from one common uniform origin, with no bound on local count squares. We identify the sharp one-sided consequence of the weak Sine\(_2\) law for the full canonical weight, although its inverse Fourier transform changes sign. We also characterize the entire cone of locally finite excess measures on the **open** positive-frequency half-line. The realization is nonnative and does not preserve the exact kicked map, native matrix dynamics, or literal native trace prefix. At zero frequency the construction incurs an extra concentration, which is deliberately not prescribed. No historical priority claim.

## 1. Statements

Put \(x_j=N\theta_j\) on the circle of length \(N\), let \(p_m=\sum_j e^{2\pi i m x_j/N}\), and define
\[
  \lambda_N=N^{-2}\sum_{m>0}|p_m|^2\delta_{m/N}\quad\text{on }(0,\infty).
\]
The weak local law means vague convergence in distribution of the unwrapped point configuration \(X_N=\sum_{j,k}\delta_{x_j-s+kN}\), \(s\) uniform on the \(N\)-circle. The same normalizations will temporarily allow \(M_N\) rather than \(N\) labels when making a comparison bulk; assume \(M_N/N\) bounded in that case.

1. If \(X_N\) converges to a mixture of scaled sine processes, with random density \(D\) and possible vacuum \(D=0\), then for every nonnegative \(g\in C_c((0,\infty))\),
\[
  \liminf_N\lambda_N(g)\ \ge\ \int_0^\infty g(t)\,\mathbb E[\min(D,t)]\,dt.   \tag{1}
\]
No second moment of \(D\) or prelimit local count is required. In particular any subsequential vague limit under weak **unit** Sine\(_2\) dominates \(\sigma(dt)=\min(t,1)\,dt\). For the literal map this is only an implication; its weak law is not assumed to be established.
2. With \(w(t)=16(1-4|t-3/2|)_+^2\), weak unit Sine implies \(\liminf V_N\ge8/3\), where \(V_N=\lambda_N(w)\). Hence one **upper** bound \(\limsup V_N\le8/3\) suffices for equality. In that case \(w\lambda_N\Rightarrow w(t)\,dt\), and every continuous compactly supported test in \((5/4,7/4)\) converges to its sine value. No conclusion outside the tested band follows from this saturation alone.
3. **Sharpness on the open half-line.** For every nonnegative Radon measure \(\kappa\) on \((0,\infty)\) there exist deterministic simple circular arrays of exactly \(N\) unweighted labels, for all sufficiently large integers \(N\) or for the prescribed tower, with
\[
 X_N\Rightarrow \mathsf{Sine}_{2,1},\qquad \lambda_N
                 \xrightarrow{\mathrm{vague\ on}\ (0,\infty)} \sigma+\kappa . \tag{2}
\]
Together with (1), this is an exact characterization of **locally finite** possible limits on that domain. \(\kappa\) may even be singular continuous. No finite escape-energy budget at zero, no off-band conclusion on the full real frequency axis, and no uniform autocorrelation bound are imposed.

## 2. A positive estimate for a sign-changing spatial kernel

Use \(\widehat f(t)=\int f(x)e^{-2\pi ixt}\,dx\). For \(h\in C_c^\infty((0,\infty))\) extended by zero to the line, let \(f=\mathcal F^{-1}h\). It may be complex. Set \(Z_N=\int f\,dX_N\). Periodization and Parseval in the uniform origin give the exact identity
\[
    \mathbb E|Z_N|^2=N^{-2}\sum_{m\in\mathbb Z}|\widehat f(m/N)|^2|p_m|^2
                      =\lambda_N(|h|^2).
\]
The Fourier coefficient in the shift is \(N^{-1}\widehat f(m/N)p_m\) with the corresponding negative Fourier sign. Only \(m>0\) occurs. Smooth compact truncations of \(f\) give convergence in distribution under weak local convergence. The discarded part has expected absolute contribution at most \((M_N/N)\int_{|x|>R}|f(x)|\,dx\), uniformly in \(N\); the limiting stationary law has first intensity at most \(\sup M_N/N\). Thus \(Z_N\Rightarrow Z=\int f\,dX\). Truncating the nonnegative square before passing to the limit gives \(\liminf\mathbb E|Z_N|^2\ge\mathbb E|Z|^2\).

Conditional on \(D=d\), the sine kernel is the Fourier projection on \([-d/2,d/2]\) and its intensity is \(d\). For a Schwartz \(f\) the determinant two-point formula and Plancherel give
\[
 \operatorname{Var}_{d}\!\left(\textstyle\int f\,dX\right)
  =\int_{\mathbb R}|\widehat f(t)|^2\{d-(d-|t|)_+\}\,dt
  =\int_{\mathbb R}|\widehat f(t)|^2\min(d,|t|)\,dt .
\]
For \(d=0\) both sides are zero. Here the conditional mean \(d\widehat f(0)=0\), so conditioning and Tonelli give the right side of (1) with \(g=|h|^2\), including if \(\mathbb E D^2=\infty\). For general nonnegative compactly supported \(g\), approximate \(\sqrt g\) uniformly from below by nonnegative smooth compactly supported \(h_j\le\sqrt g\). For example take a uniform smooth approximation and use a smooth truncated downward shift with support in the open positivity set. Dominated convergence on the limiting measure suffices; no uniform bound on the prelimit mass of a compact is needed. This proves (1).

The bilateral version, **if** \(m=0\) and both signs are included in the definition of the finite measure, has the extra limiting lower term \(\mathbb E[D^2]g(0)\), by the conditional mean-square, interpreted as zero when \(g(0)=0\). This is only a lower bound. It must not be used to assert the freely prescribed defect in (2) also vanishes at zero.

For the canonical band, \(\int w(t)\,dt=2\cdot16(1/4)/3=8/3\) and \(\min(t,1)=1\) on its support. If the upper bound in statement 2 holds, the positive measures \(w\lambda_N\) have bounded total mass and fixed compact support. Equation (1) applied to \(gw\) shows that each subsequential limit dominates \(w(t)\,dt\), while its mass equals that of the latter. There is no excess. For \(\psi\in C_c((5/4,7/4))\) divide by \(w\). The same convergence holds for continuous tests bounded by \(Cw\) on the closed band, by compact interior truncation and the absence of endpoint atoms of the weighted limit. One cannot freely divide by \(w\) at its zeros. There is also uniform integrability of the **one** observable \(|\int f_w\,dX_N|^2\), since its distribution and first moment converge to their finite limiting counterparts, with
\[
       f_w(x)=e^{3\pi ix}\left(\frac{\sin(\pi x/4)}{\pi x/4}\right)^2,
       \qquad \widehat f_w=\sqrt w .
\]
The displayed \(f_w\) is continuous and integrable with a summable unit-bin supremum; the same cutoff argument and Parseval apply by periodization. This is not a local count-square UI conclusion.

## 3. A deterministic bulk with diffuse positive-frequency measure

We need **simultaneous realized**, not merely ensemble-averaged, convergence of both the spatial law and \(\lambda_N\). For any deterministic integers \(M=M_N\) with \(M/N\to1\), start with the projection determinantal process on the \(N\)-circle whose kernel, with respect to unfolded Lebesgue measure, is
\[
       K_{M,N}(x,y)=N^{-1}\sum_{k=0}^{M-1}e^{2\pi i k(x-y)/N}.
\]
It has exactly \(M\) simple points: use the normalized squared Fourier Vandermonde as the joint density of \(M\) labelled points. Orthogonality of the Fourier modes, or expansion of the two determinants and integration of the remaining variables, yields the determinant correlation formula. This is the ordinary finite CUE eigenangle process in unfolded coordinates.

For each fixed nonnegative local Laplace test, its **uniform-origin average conditional on the draw** converges in probability to the unit-sine expectation. Indeed the diagonal kernel blocks converge locally, up to a harmless phase gauge, to the sine kernel when \(M/N\to1\). For two roots separated by circular distance tending to infinity, their off-diagonal blocks tend uniformly to zero on fixed compact windows, using \( |K_{M,N}(x,y)|\le 1/[N|\sin(\pi(x-y)/N)|]\). The block determinant hence factors in the limit. In the Fredholm expansion the absolute value of each Gram determinant is at most \((M/N)^k\) by Hadamard, giving a uniform summable series over the fixed supports of the Laplace tests. Averaging the two root locations proves convergence of the second moment to the square of the limiting mean: pairs at distance less than \(\sqrt N\) have probability \(O(N^{-1/2})\); on the complement factorization is uniform. This proves the claimed convergence in probability and, by a countable dense family, convergence in probability of the conditional spatial laws in the weak-law topology.

For \(m>0\), the same finite projection gives exactly \(\mathbb E|p_m|^2=M-(M-m)_+=\min(m,M)\): the diagonal contribution is \(M\), the constant part of the off-diagonal correlation integrates to zero, and the Fourier coefficient of the squared kernel counts pairs of indices in \(\{0,\dots,M-1\}\) separated by \(m\). Thus for \(g\ge0\) compactly supported in \((0,\infty)\), \(\mathbb E\lambda_N(g)\to a=\sigma(g)\) by Riemann sums.

This last mean alone would not ensure deterministic simultaneous convergence. Couple the draws across sizes in any manner (the product coupling suffices). Every subsequence has a further subsequence on which the uniform-origin spatial laws converge to Sine almost surely, by the convergence in probability just proved. For those deterministic realized sequences (1) gives \(\liminf\lambda_N(g)\ge a\). Thus \((a-\lambda_N(g))_+\to0\) in probability and in \(L^1\) since it is bounded by \(a\). As \(\mathbb E(\lambda_N(g)-a)\to0\), the identity
\(\mathbb E|\lambda_N(g)-a|=\mathbb E(\lambda_N(g)-a)+2\mathbb E(a-\lambda_N(g))_+\)
gives \(L^1\) convergence. Choose a deterministic realization at each size satisfying successively longer finite lists of the spatial and spectral tests with successively smaller errors; all these events eventually have positive probability. Include nonnegative spectral majorants on an exhaustion of compact frequency intervals and a countable dense spectral family to obtain full vague convergence. The same choices can exclude any prescribed finite set of points, whose probability of intersection is zero. This supplies the needed bulk for every such sequence \(M_N\).

## 4. A rare positive wave packet and the price at zero frequency

To add \(c\delta_u\) with \(c>0,u>0\), choose \(L=N^{1/4}\), \(K=2\sqrt{cN/L}\). On an unfolded interval \([a,a+L]\) take the nonnegative target density
\[
       \rho_N(x)=K[1+\cos(2\pi u(x-a))].
\]
Let \(r_N=\lfloor\int\rho_N\rfloor\). For \(j=1,\ldots,r_N\) place a unit-weight point at the cumulative mass \(j-\tfrac12\). The cumulative is strictly increasing on the packet despite isolated zeros of its derivative. The points are distinct, and the cumulative discrepancy from the continuous mass never exceeds one. In particular \(r_N=O(\sqrt{NL})=o(N)\). For \(t=m/N\) in any fixed compact frequency set, integration by parts with this cumulative discrepancy bounds the error between the discrete amplitude and \(\int e^{2\pi itx}\rho_N(x)\,dx\) by \(1+2\pi|t|L\). The normalized summed **power** of that error on the compact is \(O(L^2/N)=o(1)\). A finite sum of packets retains this estimate with a fixed factor.

Let \(D_L(s)=\int_0^L e^{2\pi isx}\,dx\). Up to the phase \(e^{2\pi ita}\), the continuous amplitude is
\[
       K[D_L(t)+\tfrac12D_L(t-u)+\tfrac12D_L(t+u)] .
\]
The discrete squared packets are exact approximate identities:
\[
       \nu_{N,v}=\frac1{NL}\sum_{m\in\mathbb Z}|D_L(m/N-v)|^2
                                      \delta_{m/N}\ \Longrightarrow\ \delta_v .
\]
The mass is exactly one, by circle Parseval applied to \(\mathbf1_{[0,L]}e^{-2\pi ivx}\) with \(L<N\). Outside \(|m/N-v|\le\varepsilon\), \( |D_L(s)|\le 1/(\pi|s|)\) bounds its summed mass by \(O(1/(L\varepsilon)+1/(NL\varepsilon^2))\). In particular there is no aliasing exception when \(uN\) is not an integer. The coefficient \(K^2L/(4N)=c\) gives the desired positive peak. The other peaks occur near \(-u\) and **zero**; the zero-centered term alone has mass \(4c\) on the full real axis, concentrated asymptotically at zero. This is carried mostly by nearby frequencies, not the single \(m=0\) coefficient of the rare subset, which is \(O(L/N)\) in power. With several packets their zero peaks can interfere; the proof makes no claim to prescribe that total mass. On compact subsets of \((0,\infty)\) the unwanted peaks have vanishing power.

For finitely many distinct positive frequencies \(u_j\) take such packets on disjoint spatial intervals, with the corresponding \(c_j\). They fit on the circle for large \(N\). Choose the deterministic bulk of §3 with \(M=N-\sum_j r_{j,N}\). This preserves the **exact** total label count; no independent smoothing of the actual finite measure is part of the result. The resulting points are simple by the avoidance clause in §3. The rare part is invisible in a fixed spatial window of length \(B\): its mean count under the common root is \(B\sum_j r_{j,N}/N=o(1)\). Thus the weak limit is unchanged.

We give the cross-term check explicitly. On a compact \(C\subset(0,\infty)\) the bulk powers form a bounded family and converge to the diffuse \(\sigma\). For an elementary peak at \(u\), split \(C\) into the part inside \([u-\varepsilon,u+\varepsilon]\) and its complement. On the first part Cauchy–Schwarz bounds the limsup absolute cross integral against a bounded test by its sup norm times
\(\sqrt{c\,\sigma([u-\varepsilon,u+\varepsilon])}\) (use a slightly larger compact frequency interval if necessary). On the second part the peak power tends to zero, whereas bulk power stays bounded. Now \(\varepsilon\downarrow0\). For distinct peak centers use the same split and concentration of the second peak away from the first. The DC and negative peaks have negligible power on \(C\); the quantile discretization errors also have negligible power. Thus all unintended cross terms vanish, even though no independence between bulk and packets was assumed. We have proved (2) for every finite positive atomic \(\kappa\).

For a general nonnegative Radon \(\kappa\) on \((0,\infty)\), approximate it vaguely by finite positive atomic \(\kappa_j\), for example after window truncation to \([1/j,j]\) and a sufficiently fine spatial-frequency partition. For each fixed \(j\) the construction works eventually at every \(N\). Choose successively larger thresholds for \(N\) so that row \(j\) approximates its limiting spatial and spectral tests within \(1/j\) for the first \(j\) tests from countable convergence-determining families (with spectral compact majorants), and its added label proportion is at most \(1/j\). Take a diagonal traversing the rows sufficiently slowly. This proves the full (2) even when no uniform bound exists near zero or infinity. Neither the construction nor the necessity argument asserts that every weakly Sine sequence has a locally finite diffraction subsequential limit when compact powers are unbounded.

## 5. Even equality on every positive band does not control count squares

For clarity, the \(\kappa=0\) possibility can be combined with **divergent** unit-window count squares. Take \(r=\lfloor N^{3/4}\rfloor\), \(H=\lfloor N^{1/3}\rfloor\), reserve \(r\) labels and put them with unfolded spacing \(1/H\) in a single block of length \(r/H\); take the diffuse deterministic comparison bulk with \(M=N-r\). The rare fraction vanishes. For \(a\le m/N\le b\) with fixed \(0<a<b\), the geometric sum of the rare labels has magnitude \(O_{a,b}(H)\), since the denominator is \(|\sin(\pi m/(NH))|\gtrsim a/H\). Its band power is \(O_{a,b}(H^2/N)=o(1)\); Cauchy–Schwarz controls the cross term. Thus all nonzero compact bands have the sine value. Yet the uniform-origin unit-window count square has expectation at least a constant times \((r/H-2)H^2/N\asymp N^{1/12}\), from origins lying a unit distance inside the rare block. This illustrates why saturation need not imply spatial pair convergence, and why full pair uniform integrability cannot be silently assumed. The construction adapts the dense-block trick in TRACE-1180; the arbitrary-measure conclusion of §4 is stronger.

## 6. Sources, novelty boundary, and proposed checks

- [TRACE-365, early weak-law comparison, immutable snapshot](https://github.com/ChurilovMaksim/BGS/blob/55fa9da5d3592569ece1ffceb689dc223926c411/mathematics/fixed-map/archive_continuation/pair_implications/README.md): its lower bound concerns nonnegative **spatial** displacement kernels; its everywhere-positive spatial test can control all pair tests with appropriate saturation. Here nonnegativity is in **frequency**, and one-band saturation in isolation controls only its interior. [Record of registered claims at snapshot](https://github.com/ChurilovMaksim/BGS/blob/55fa9da5d3592569ece1ffceb689dc223926c411/record/claims.json) also indexes [TRACE-1180](https://github.com/ChurilovMaksim/BGS/blob/55fa9da5d3592569ece1ffceb689dc223926c411/mathematics/fixed-map/weak_moment_high_band_nonimplication_comparators.md) (rare Poisson comparators), TRACE-1576/1577 (density mixture, pair-UI upgrade) and TRACE-1593 (Green/DLR realization, a different domain).
- M. Baake, H. Kösters, R. V. Moody, [Diffraction theory of point processes: systems with clumping and repulsion](https://arxiv.org/abs/1405.4255), *J. Stat. Phys.* **159** (2015), 915–936, [DOI](https://doi.org/10.1007/s10955-014-1178-5): stationary determinantal diffraction is standard. D. Lenz and R. V. Moody, [Stationary processes with pure point diffraction](https://arxiv.org/abs/1111.3617), study the inverse problem for spatial stationary processes. The present realization fixes an unweighted point-process **local weak law** and prescribes an excess of finite-array powers only away from zero; it is not an inverse theorem for the diffraction of the limiting stationary law. No historical novelty or reward-level impact is inferred.
- Suggested independent numerical guards (not reported runs): finite common-shift Parseval for a genuinely complex probe; off-grid \(u\) for the discrete approximate identity; isolate the equal \(+u,-u\) peaks and larger zero peak; test two incommensurate positive frequencies on disjoint spatial packets; verify cumulative quantile error at most one; retain the physical \(N^{-2}\) normalization and \(M=N-\sum r\).
- Suggested limited Lean targets: the weighted Cauchy–Schwarz cross-term split for finite sums; if the sum of nonnegative excesses is zero then each excess is zero; rational tent area \(8/3\); growth exponents for \(L=N^{1/4}\) and the dense-block control. Such lemmas do not formalize analytic tightness, deterministic selection of CUE samples, or the complete realization theorem.
