# Canonical beta-two DLR classification by density; a weaker finite determinant-resampling criterion

**Registry:** BGS-TRACE-1576 (stationary density classification and weak DLR transfer), BGS-TRACE-1577 (canonical mixture formula and density/Abel separation). **Status.** Literature-based exact implication and finite-sequence transfer. It replaces the prior sufficient logarithmic Abel quota for **weak** Sine-2 convergence by a much weaker large-window relative count criterion. It also classifies all stationary finite-intensity canonical beta-two DLR laws as mixtures of scaled sine processes, using a published deterministic kernel-universality theorem. No priority claim: the beta-two uniqueness route from that theorem is explicitly acknowledged in Assiotis (2026). The broader mixture formulation and the precise finite circular tail transfer are deduced here. Neither the literal native DLR residual nor the required fixed-then-large-window density criterion is established by known native estimates. The earlier radial Bregman theorem still provides the stronger pair-UI/full canonical-statistic consequence under its one-width quota; no such UI follows from the present weaker hypothesis alone.

## 1. Statements

For each finite spectrum of \(N\) labels periodically unfolded with period \(N\), let \(P_N\) denote the common uniform-origin law on counting measures on the line. It is stationary of exact intensity one. Let \(F_\phi(\xi)=e^{-\langle\phi,\xi\rangle}\) for nonnegative compactly supported continuous \(\phi\). For bounded rational intervals \(I\) of positive length, write \(K_{I,L}\) and \(K^{\rm circ}_{I,N}\) for the line-cutoff and finite full-circle count-preserving beta-two Gibbs kernels of TRACE-1555. The inside density is the squared Vandermonde times the product of squared exterior distance/chord factors; the exterior and inside count remain fixed.

Consider the large-window **relative count condition**
\[
\boxed{\lim_{R\to\infty}\limsup_{N\to\infty}
\mathbb E_{P_N}\left|\frac{\xi([0,R])}{R}-1\right|=0.}\tag{D}
\]
The limits are in that order. This imposes neither a uniform variance bound nor a quantitative rate, nor a logarithmic energy cap. The two alternative bounded resampling residuals are
\[
\lim_{L\to\infty}\limsup_{N\to\infty}|P_N(F_\phi-K_{I,L}F_\phi)|=0,\tag{L}
\]
\[
\lim_{N\to\infty}|P_N(F_\phi-K^{\rm circ}_{I,N}F_\phi)|=0.\tag{C}
\]
In each case this is required for every such \(I,\phi\).

**Theorem A (stationary DLR classification).** Let \(P\) be any stationary locally finite point-process law on \(\mathbb R\) of finite intensity satisfying the canonical beta-two DLR specification of Assiotis, Definition 2.2. Then
\[
\boxed{P=\int_{[0,\infty)}\mathsf{Sine}_{2,m}\,\sigma(dm),}\tag{1}
\]
where \(\mathsf{Sine}_{2,0}=\delta_\varnothing\) and \(\mathsf{Sine}_{2,m}\) for \(m>0\) is the unit-intensity sine process compressed by \(x\mapsto x/m\). The mixing law \(\sigma\) is exactly the law of the common almost-sure one-sided limiting spatial density \(M\), and its mean equals the original intensity. Conversely each such mixture of finite mean intensity is stationary and canonical beta-two DLR. Thus a.s. density one, or stationarity and ergodicity with intensity one, implies \(P=\mathsf{Sine}_2\); no energy bound, number rigidity, or second moment needed. The vacuum-plus-density-two example of Assiotis Proposition 9.4 is included in (1), so stationarity and mean intensity one alone do not suffice.

**Theorem B (weak finite-sequence criterion).** Under (L) alone every weak subsequential limit of \(P_N\) has form (1), possibly with mean density below one because of lost first moments. Under (D) and either (L) or (C),
\[
\boxed{P_N\Rightarrow\mathsf{Sine}_2.}\tag{2}
\]
In particular neither logarithmic Abel quota, unsmeared discriminant cap nor uniform prelimit \(O(R)\) count variance is required. Under (C) without (D) we do not assert this mixture or uniqueness result; the prelimit far-field comparison below uses (D). Pair UI and all-order factorial-moment convergence also are not asserted in (2). If a separate uniform square-count UI is available, the canonical tent convergence \(V_N\to8/3\) follows as in the previous radial theorem.

## 2. Exact external inputs and novelty boundary

Arno B. J. Kuijlaars and Erwin Miña-Díaz, *Universality for conditional measures of the sine point process*, J. Approx. Theory 243 (2019), 1–24, DOI [10.1016/j.jat.2019.03.002](https://doi.org/10.1016/j.jat.2019.03.002), [arXiv:1703.02349v2](https://arxiv.org/pdf/1703.02349v2) (21 March 2019). Assumption 1.2, printed p.3 / PDF page index 2, requires a deterministic strictly increasing doubly infinite sequence indexed \(p_{-1}<0\le p_0\), with
\[
\lim_{j\to\pm\infty}\frac{p_j}{j}=1,
\qquad
\lim_{S\to\infty}\sum_{0<|p_j|<S}\frac1{p_j}\quad\text{existing finitely}.\tag{3}
\]
For \(I_R=[-R,R]\), \(n(R)=\#\{|p_j|\le R\}\) and the symmetric product weight
\[
\rho_R(t)=\lim_{S\to\infty}\prod_{R<|p_j|<S}(1-t/p_j)^2,\quad t\in I_R,
\]
Theorem 1.3, printed p.4 / PDF index 3, gives the **unscaled physical** correlation-kernel limit
\[
K_{n(R)}(x,y;\rho_R)\longrightarrow\frac{\sin\pi(x-y)}{\pi(x-y)}
\quad\text{locally uniformly in }(x,y)\in\mathbb R^2.\tag{4}
\]
The theorem is deterministic, not restricted to realizations already drawn from the sine process, and requires no rate in (3). Theorem 1.4, printed p.5 / PDF index 4, is the rescaled version allowing arbitrary integers \(n/R\to2\) with weights \(w_R(t)=\rho_R(Rt)\). We use exactly Theorem 1.3, not an extrapolation from a generic varying-weight theorem.

Theodoros Assiotis, [*Uniqueness for DLR equations of Sine_beta*, arXiv:2609.06832v1](https://arxiv.org/pdf/2609.06832v1) (6 September 2026), §1.1 printed p.2 explicitly acknowledges that beta-two uniqueness follows from Kuijlaars–Miña-Díaz by determinantal/Riemann–Hilbert methods (his citation [24]). His own Theorem 1.1 establishes general-beta uniqueness under finite process energy; we do **not** invoke it here or claim its energy hypothesis removable for all beta. We use only Definitions 2.1–2.2, printed pp.12–13, imposing pointwise uniform exterior move convergence on the fixed-count fibre and the bounded canonical resampling identity. Stationarity, finite intensity and that definition are exactly the class of Theorem A. The mixture/finite transfer presentation is a corollary and separate elementary derivation, not a new proof of the external deterministic kernel theorem.

The additional classical input for finite line-cutoff passage is M. Cotlar, *A unified theory of Hilbert transforms and ergodic theorems*, Rev. Mat. Cuyana **1** (1955), 105–167: for an invertible measure-preserving transformation \(T\) on a probability space and every \(f\in L^1\), the two-sided symmetric series
\[
\lim_{K\to\infty}\sum_{n=1}^{K}\frac{f(T^n\omega)-f(T^{-n}\omega)}n\tag{5}
\]
exists finitely a.e. Exact L1 **almost-everywhere** formulation checked in the published primary research article D. Çömez, *The Ergodic Hilbert Transform for Admissible Processes*, Canad. Math. Bull. **49**(2) (2006), 203–212, p.203 Introduction, [publisher PDF](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/B3C8AC2FBDEDB879493303507769E0CC/S000843950000463Xa.pdf/the-ergodic-hilbert-transform-for-admissible-processes.pdf), DOI [10.4153/CMB-2006-021-2](https://doi.org/10.4153/CMB-2006-021-2). That paper states (5) with the excluded zero denominator explicitly, credits Cotlar and distinguishes it from the one-sided transform. No \(L^1\)-norm convergence of (5) is assumed. The original 1955 bibliographic citation is identified; the above publisher text is the checked exact formulation, not a claim of having independently located every page of the original 1955 article.

## 3. Balance is automatic for finite-intensity stationary laws

Let \(P\) stationary with finite intensity. Partition the line into \(B_n=[n-1/2,n+1/2)\), \(n\in\mathbb Z\). Let \(f(\xi)=\xi(B_0)\in L^1(P)\), and let \(T\xi=\tau_1\xi\) translate coordinates by \(-1\), so \(f(T^n\xi)=\xi(B_n)\). By (5), the two-sided bin harmonic sum converges a.s. The difference between \(\int_{B_n}u^{-1}\,d\xi(u)\) and \(\xi(B_n)/n\) for \(n\ne0\) has absolute value at most \(C\xi(B_n)/n^2\). The sum of these bounds has finite expectation by stationarity and intensity, hence is finite a.s. For a real spatial cutoff \(S\to\infty\), replacing its two partial outer bins by whole bins has vanishing error a.s.: by the integrability of (f), for each \(\varepsilon>0\),
\[
\sum_{n\ge1}P(\xi(B_{\pm n})>\varepsilon n)=\sum_{n\ge1}P(f>\varepsilon n)<\infty,
\]
so the boundary counts divided by (n) tend to zero by Borel–Cantelli. The finite central bin contributes only finitely many nonzero reciprocal terms because the counting measure is locally finite. Therefore every such law satisfies
\[
\lim_{S\to\infty}\sum_{0<|u|<S,\ u\in\xi}\frac1u\quad\text{exists finitely a.s.},\qquad
\sum_{|u|>1,\ u\in\xi}\frac1{u^2}<\infty\quad\text{a.s.}\tag{6}
\]
All sums count multiplicities. This is only balance, not a density or energy conclusion. It holds without a discrepancy rate, local second moment, or DLR property.

There is an alternative proof of balance **inside the canonical DLR class**, not requiring Cotlar. If a realization has finite positive asymptotic density on both sides, the inverse-square tail is summable. On the countable full DLR-admissibility sets for centered integer intervals, choose one containing \(n\ge1\) particles; vary their interior coordinates keeping the count, with total-position change \(\Delta\ne0\). For distant exterior labels (u) the move function's contribution is
\[
-\sum_{i=1}^n\log|y_i-u|+\sum_{i=1}^n\log|x_i-u|
=\frac{\sum_i(y_i-x_i)}u+O_I(n/u^2).
\]
The coefficient of \(1/u\) is the chosen nonzero \(\Delta\). Assiotis Definition 2.1 ensures the move sum converges for every trial inside label list (indeed uniformly); the quadratic tail converges absolutely. Hence the symmetric reciprocal sum converges along the integer half-width cutoffs. Density existence implies the boundary-shell count over a bounded-width interval is (o(S)), extending this to every real \(S\to\infty\). The stationary version (6) is useful because it supplies balance before any DLR property passes to the limit.

## 4. Proof of classification without number rigidity

By stationarity and the finite intensity, the two-sided Birkhoff theorem for unit translation, using \(f=\xi([0,1))\), gives a finite nonnegative random variable \(M=\mathbb E[f\mid\mathcal I]\), where \(\mathcal I\) is the unit-translation invariant sigma-field, such that both one-sided spatial densities tend to \(M\) a.s. Nonnegative count monotonicity interpolates integer lengths to real lengths. Its mean is the intensity. On the invariant event \(M=0\), \(\mathbb E[f;M=0]=0\); stationarity and invariance thereof imply count zero in each integer bin a.s. on this event. Thus it is exactly the vacuum, up to null sets. On \(M>0\) the configuration is bi-infinite. DLR absolute continuity of the fixed-fibre densities rules out repeated labels on each bounded rational interval, hence globally (also Assiotis Lemma 2.8).

Fix a simple realization in the simultaneous full sets of balance, one-sided density and centered integer-interval DLR admissibility. Order its labels so \(p_{-1}<0\le p_0\). For \(M>0\), inversion of the one-sided count asymptotic gives \(p_j/j\to1/M\) on both sides. The scaled sequence \(p'_j=M p_j\) satisfies KMD Assumption 1.2 by (6). In \(I_R=[-R,R]\), taking integer \(R\to\infty\), the actual inside count \(n(R)=\xi(I_R)\) and outside coordinates are the conditioning data of the canonical kernel. Its conditional labeled joint density at beta two is exactly the orthogonal polynomial ensemble with weight \(\rho_R(t)=\prod_{|p_j|>R}(1-t/p_j)^2\), by the explicit move-cost formulation: the reference inside product cancels as a constant, and the distant normalized exterior factors converge uniformly in log on the inside compact interval by (6). There are finitely many nearer exterior factors, all positive away from endpoints; the normalizer is finite and positive as in Assiotis Definition 2.1. In particular we condition on count and exterior, not on the exterior alone. No number-rigidity conclusion is needed to invoke this OPE.

Under spatial multiplication by \(M\), the conditioning radius becomes \(MR\), the count remains \(n(R)\), and the weight becomes \(\rho'_R(z)=\rho_R(z/M)\). The weighted Christoffel–Darboux kernel transformation is
\[
K_{n(R)}(x,y;\rho_R)=M K_{n(R)}(Mx,My;\rho'_R),
\]
since the normalized polynomials for the new weight are
\(M^{-1/2}\varphi_j(z/M;\rho_R)\). Apply KMD Theorem 1.3 to \(p'_j\) along radii \(MR\). This is a fixed deterministic realization; it yields
\[
K_{n(R)}(x,y;\rho_R)\longrightarrow M\frac{\sin(\pi M(x-y))}{\pi M(x-y)}
\tag{7}
\]
locally uniformly. The right-hand side is the correlation kernel of \(\mathsf{Sine}_{2,M}\).

For fixed nonnegative compact continuous \(\phi\) supported inside a fixed compact \(A\), the conditional Laplace expectation for large \(R\) is the usual determinantal Fredholm series with test \(1-e^{-\phi}\):
\[
\sum_{k=0}^{n(R)}\frac{(-1)^k}{k!}\int_{A^k}\prod_i(1-e^{-\phi(x_i)})\det[K_{n(R)}(x_i,x_j;\rho_R)]_{i,j=1}^k\,dx.
\]
The finite OPE determinantal formula is exactly (1.2)-(1.4)/(1.10) in KMD. By (7), the conditional diagonal on \(A\) is eventually bounded uniformly in \(R\) for this realization. Positive Gram matrices satisfy Hadamard's bound by the product of their diagonals. Thus the series is dominated by an exponential series \(\sum_k C^k|A|^k/k!\), and every fixed term converges by uniform kernel convergence. The limit is the scaled sine Laplace expectation. On the vacuum event the conditional expectation is one. The conditional expectation lies in [0,1] for every \(R\) and realization, so bounded convergence allows averaging with respect to the original \(P\) in its canonical DLR resampling identity. This proves
\[
P(F_\phi)=\mathbb E_P[\mathsf{Sine}_{2,M}(F_\phi)].\tag{8}
\]
Such Laplace observables determine the law of a locally finite counting measure, so (1) follows. The scaling map is Borel for \(M>0\), and as \(M\downarrow0\) the scaled-sine intensity tends to zero and the weak law tends to the vacuum by Markov, ensuring the mixture is well-defined. Each component has a.s. density its parameter, as inherited from the ordinary sine process (or via its standard count variance), confirming the mixing law is the density distribution.

Conversely the standard sine process satisfies the canonical beta-two DLR equations by Bufetov/Dereudre–Hardy–Leblé–Maïda, also Assiotis Lemma 2.9. Its dilation by any \(m>0\) preserves the specification: Vandermonde scaling factor is a constant on the count fibre, the exterior normalized products transform identically, and the reference inside uniform probability maps to the new one. The full continuous PV in (6) ensures arbitrary positive scales, not only integer scales (Assiotis Lemma 9.2 uses integer compression). This identifies a common deterministic Gibbs kernel on configurations for every component; its formula is measurable in the exterior and count, using limits of finite cutoff products wherever admissible. For each bounded Borel Λ the component-wise full sets of balance/exterior-tail admissibility can be taken from this explicit Borel criterion; hence they are also full for a mixture. The resampling equation integrates over the mixture. The vacuum is tautologically admissible at every count-zero fibre. This proves the converse, including finite mean intensity when required.

## 5. Line-cutoff passage with no second moment or energy

Tightness of \(P_N\) follows from exactly unit mean counts on compact sets by Markov and the vague compactness criterion for positive counting measures. Any weak subsequential limit \(P\) is stationary by continuity of translations. Its intensity is finite at most one by Fatou applied to nonnegative compact continuous linear statistics and stationarity. We do not assume equality or first-moment uniform integrability at this stage. In particular deterministic interval endpoints have zero mass almost surely under \(P\).

For fixed \(I,L,\phi\), \(F_\phi\) and \(K_{I,L}F_\phi\) are bounded and continuous at configurations with no labels on the finitely many interval endpoints: local atoms match with multiplicities, the fixed exterior polynomial weight and inside count stabilize, the finite positive Gram determinant ratio converges. This is the same finite continuity as TRACE-1555 §5 and its determinant expression (10); multiplicities do not obstruct it. Thus each fixed-cutoff expectation passes to \(P\). By (6), the symmetric far exterior log sum normalized by the exterior constants has a uniform limit on any bounded inside \(I\), since for \(|u|>2\sup_{y\in I}|y|+1\),
\[
\log|1-y/u|=-y/u+O_I(u^{-2}).
\]
This gives the canonical limiting kernel \(K_{I,\infty}\), including pointwise positivity and finite normalization as in Definition 2.1. Indeed the remaining finitely many near exterior factors are bounded above on the bounded region and positive almost everywhere on each positive-length count fibre; their possible vanishing on boundary points does not affect the positive integral. The limiting **move costs** converge uniformly on the full fixed-count fibre: near terms are identical for sufficiently large cutoffs, and the displayed distant remainder is uniform in inside coordinates including coincident trial labels. No estimate of higher moments enters this argument.

Under (L), weak convergence for fixed (L) then bounded convergence as \(L\to\infty\) gives \(P(F_\phi)=P(K_{I,\infty}F_\phi)\). Laplace tests determine the full law, hence \(P=P K_{I,\infty}\) for rational intervals. Since this kernel preserves exterior and inside count, applying the equality to the product of a bounded test and any event in their sigma-field gives precisely the canonical conditional law. For arbitrary bounded Borel Λ of positive length, embed it in a rational interval and condition further on the intermediate fixed points and the subregion count. The finite conditional Vandermonde factors split to give the correct Gibbs density and the same exterior log-cost convergence; if intermediate points approach the boundary, only finitely many factors are involved, and all are bounded above on Λ and positive at each interior coordinate distinct from those exterior points. Lebesgue-null sets have zero count by stationary finite intensity. This realizes Assiotis Definition 2.2 including its admissibility/full-fibre requirements and completed-measurable kernels, rather than only testing a conditional expectation at the observed configuration.

Theorem A now proves that (L) alone allows only the scaled-sine mixtures (1). Loss of intensity, including a vacuum limit, is not excluded by tightness and (L). Under (D), interval counts have no endpoint discontinuity in every such weak limit \(P\); applying bounded truncations of the nonnegative relative deviation yields, for each fixed \(R\),
\[
\mathbb E_P\left|\xi([0,R])/R-1\right|\le\liminf_N\mathbb E_{P_N}\left|\xi([0,R])/R-1\right|.
\]
Along integer \(R\to\infty\), Birkhoff gives the a.s. limit \(M\) and Fatou with (D) gives \(\mathbb E_P|M-1|=0\). Thus every limit has a.s. density one and the true intensity is recovered automatically. This proves weak sine convergence from (D),(L), without a prelimit first- or second-moment UI assumption on counts.

## 6. Circular cutoff transfer from relative L1 density alone

Here the main new finite-sequence estimate removes the prior uniform prelimit count-variance/force bound. Work on the circle of circumference \(N\), using shortest representatives \(-N/2\le u<N/2\) and unnormalized convolution in the unfolded coordinate. Let \(\mu_N\) be the actual N-label measure in one period. For \(0<L<N/2\), define the odd periodic kernel
\[
w_N(u)=\frac\pi N\cot\frac{\pi u}N,\qquad
J_{N,L}(u)=w_N(u)\mathbf1_{\{L<|u|\le N/2\}}.
\]
The random far force at the common uniform origin is, up to irrelevant sign, \(J_{N,L}*\mu_N(s)\). Since \(w_N(N/2)=0\), \(w_N'(u)<0\) on the positive half-circle, and \(w_N(L)\le1/L\), its total variation is at most \(4/L\) (including the two jumps at \(\pm L\)). Its normalized constant convolution is zero by oddness.

For fixed \(R<N/2\), let \(b_R=R^{-1}\mathbf1_{[-R/2,R/2]}\) be the unit-mass periodic box and write \(h_{N,R}(s)=\mu_N*b_R(s)-1\). Its averaged absolute value is exactly the relative count deviation in (D) for length \(R\), by stationarity. Translation of a BV kernel by (v) has L1 distance at most \(|v|\operatorname{TV}\). Averaging over the box and using that \(\mu_N\) has mass \(N\) yields
\[
\begin{aligned}
\frac1N\int_0^N |J_{N,L}*\mu_N-J_{N,L}*(\mu_N*b_R)|\,ds
&\le\|J_{N,L}-J_{N,L}*b_R\|_{L^1(\mathbb T_N)}\\
&\le C R/L.\tag{9}
\end{aligned}
\]
The second convolution equals \(J_{N,L}*h_{N,R}\). We need only the following uniform weak-(1,1) estimate, for a single truncated circular kernel:
\[
\frac1N\operatorname{Leb}\{s:|J_{N,L}*h(s)|>\varepsilon\}
\le\frac C\varepsilon\,\frac1N\int_0^N|h(s)|\,ds.\tag{10}
\]
For completeness this can be proved without invoking any additional maximal-transform theorem. Put \(r=e^{-L/N}\), \(t=2\pi u/N\), and take the smooth conjugate Poisson kernel
\[
Q_{N,L}(u)=\frac\pi N\frac{2r\sin t}{1-2r\cos t+r^2}.
\]
Since \(L<N/2\), \(r\ge e^{-1/2}\) and \(1-r\asymp L/N\). On \(|u|\le L\),
\(|Q_{N,L}(u)|\le C|u|/(L^2+u^2)\). On (|u|>L), the difference from \(w_N\) is exactly \(w_N(1-r)^2/(1-2r\cos t+r^2)\), hence at most (CL^2/|u|^3). Integrating shows
\[
\|J_{N,L}-Q_{N,L}\|_{L^1(\mathbb T_N)}\le C.\tag{11}
\]
The Fourier series of \(Q_{N,L}\) is the conjugate Poisson series \(2\sum_{k\ge1}r^k\sin(kt)\) times \(\pi/N\). Thus its convolution is the full periodic Hilbert transform with kernel \(w_N\), applied to the Poisson-smoothed (h) (normalization \(N^{-1}P_r\) for the positive Poisson density). The full transform has \(L^2\) operator norm \(\pi\) from its Fourier multiplier \(\pm i\pi\); constants are killed. Its weak-(1,1) bound is scale-independent: rescale the circumference to 1, or prove directly by the dyadic Calderón–Zygmund decomposition. For precision, decompose at height \(\varepsilon\) into a good bounded function (g) with \(\|g\|_2^2\le C\varepsilon\|h\|_1\), and mean-zero bad functions \(b_I\) on disjoint dyadic intervals with total length \(\le C\|h\|_1/\varepsilon\), \(\sum_I\|b_I\|_1\le2\|h\|_1\). If the height is below the full mean the desired bound is trivial. On the good part use the Fourier \(L^2\) bound and Chebyshev. On the bad part discard the triple-sized intervals (controlled length); outside each triple interval, cancellation at its center and the derivative bound
\(|w_N'(u)|\le C/\operatorname{dist}(u,N\mathbb Z)^2\) give an integrated bound \(\int_{(3I)^c}|H b_I|\le C\|b_I\|_1\) by the mean-value theorem (if (3I) covers the circle the bound is trivial). Summation and Markov prove the claimed weak estimate. The decomposition applies directly for \(L^1\cap L^2\) inputs here, as at each finite \(N\) the box-smoothed density is bounded. The positive Poisson convolution is a contraction on \(L^1\). Thus \(Q_{N,L}*h\) obeys (10), and the remainder (11) obeys it by Young and Markov. This proves (10) with absolute constants uniformly in (N,L) and normalized or unnormalized Lebesgue conventions.

Combining (9),(10), for every fixed \(R,L<N/2\) and \(\varepsilon>0\),
\[
\frac1N\operatorname{Leb}\left\{s: |J_{N,L}*\mu_N(s)|>\varepsilon\right\}
\le\frac C\varepsilon\left[\frac RL+\mathbb E_{P_N}\left|\xi([0,R])/R-1\right|\right].\tag{12}
\]
Consequently under (D), first choose a large **fixed \(R\)**, then send \(N\to\infty\), \(L\to\infty\) in the required iterated order \(N\) first at each \(L\), and finally enlarge \(R\). The far-force tail goes to zero in probability:
\[
\lim_{L\to\infty}\limsup_{N\to\infty}P_N\left(\left|\sum_{L<|u|\le N/2}\frac\pi N\cot(\pi u/N)\right|>\varepsilon\right)=0.\tag{13}
\]
No moment or rate of discrepancy beyond (D) was used. This requires strictly weaker hypotheses than the previous \(L^{-1/2}\) expected far-force bound derived from uniform variance; the conclusion here is in probability.

To transfer (C) to (L), choose \(L>2\sup_{y\in I}|y|+1\). For a distant exterior label in the representative half-circle the normalized exterior log chord ratio is uniformly
\[
\log\left|\frac{\sin(\pi(y-u)/N)}{\sin(\pi u/N)}\right|=-y w_N(u)+O_I(u^{-2}).
\]
The second derivative bound holds also near the antipodal endpoints for large \(N\): the shortest scaled sine distance from zero stays comparable to \(|u|/N\) on the path from (u) to (u-y). The expected absolute remainder sum is \(O_I(1/L)\) by exact unit intensity, and the leading force tends to zero in probability by (13). For fixed nearby cutoff, each chord factor divided by
\((2\pi/N)|y-u|\) is the removable sinc ratio whose logarithm is uniformly \(O_{I,L}(N^{-2})\), and similarly for the interior Vandermonde factors. The random inside and nearby exterior counts are tight uniformly (exact first moments); truncate these counts at large fixed thresholds before the estimates. Multiplying the finitely many Gibbs factors, the log-density difference, up to constants independent of the trial coordinates, tends to zero uniformly in probability on each fixed-count fibre, in the order \(N\) first and \(L\) second. On the event its absolute supremum is at most \(\delta\), normalization gives TV distance of the two interior resamplers at most \(\min(1,e^{2\delta}-1)\). Hence their TV error on the resampled interior tends to zero in expectation in the iterated limit. For a fixed local Laplace test, remote periodic copies of the inside replacement cannot intersect its support for sufficiently large \(N\). We obtain (L) from (C),(D), and §5 proves (2). This compares two Gibbs reference resamplers, not the actual deterministic prelimit conditional law (which can be singular).

## 7. Exact Fourier form of the weaker density criterion and literal native status

Put \(p_m=\operatorname{Tr}U_N^m\), \(q_m=p_m/N\), for the actual physical matrix. On its unfolded circle, Parseval for the normalized box density gives the exact identity
\[
\mathbb E_{P_N}\left|\frac{\xi([0,R])}{R}-1\right|^2
=2\sum_{m\ge1}|q_m|^2\left(\frac{\sin(\pi mR/N)}{\pi mR/N}\right)^2,\qquad 0<R<N.\tag{14}
\]
A sufficient quantitative substitute for (D) is thus the vanishing, iterated in \(N\) then \(R\), of this positive weighted moment sum. It is not the fixed-width logarithmic Abel condition: its weights concentrate on the low fraction of Heisenberg-band clocks as \(R\to\infty\), with a summable spatial smoothing tail; it does not pay the factor \(N/m\) of the log-Abel energy. It is enough even to prove the L1 criterion (D) directly without bounding (14).

For the actual \(41\)-adic fixed map, TRACE-651 gives \(q\asymp\log N\) consecutive short traces
\(|q_m|\le CN^{-b}\) up to \(q\), and TRACE-1558 gives sum of squared normalized traces \(O(1)\) on every consecutive block of \(q\) clocks. Write \(M_R=N/R\ge1\). On the short prefix the sum in (14) is at most \(CN^{-2b}\min(q,M_R)\) by comparison with \(\min(1,(M_R/m)^2)\). On subsequent blocks of length \(q\) the same comparison and the uniform Bessel bound give
\[
\mathbb E_{P_N}\left|\frac{\xi([0,R])}{R}-1\right|^2
\le C N^{-2b}\min(q,M_R)+C\sum_{j\ge1}\min(1,(M_R/(jq))^2).
\tag{15}
\]
In particular for \(R=R_N\gg N/q\) with \(R_N<N\) this tends to zero. This is a true native large-scale density estimate with the **wrong order** for (D). At fixed \(R\), the last sum can be as large in this bound as \(O(N/(Rq))\). Existing exact short-prefix conditioned dense-segment counterexample TRACE-1219 demonstrates why a macroscopic/large-window-with-N estimate does not enforce (D): its weak local law can assign positive mass to vacuum and higher density, with exact short traces. The missing native step is actual absence of nontrivial local density phases in weak limits, not another unsmeared discriminant estimate. Nothing here proves that the true native residual or (D) holds.

**Strictness of (D) relative to a fixed logarithmic Abel quota, even retaining exact native prefix.** The following comparison is nonnative; it is not DLR and not a counterexample to true spectral universality. Let \(q=\lfloor c\log N/3\rfloor\) be within the actual TRACE-651 prefix with \(2q\) included, and choose a power \(d_N=41^k>4q\) with \(d_N\le164q\). For sufficiently large \(N=41^n\), it divides \(N\) and \(N/d_N\to\infty\). Write \(\varepsilon_N=1/\log N\). Start with the increasing angular deformation of the N-clock
\[
\theta_j^0=\frac{2\pi j}N+\frac{\varepsilon_N}{d_N}\sin(2\pi d_N j/N),\quad 0\le j<N.
\]
The deformation derivative is \(1+\varepsilon_N\cos(d_N\theta)\) as a function of its original clock angle \(\theta\); every unfolded spacing is \(1+O(\varepsilon_N)\) uniformly. Moreover
\(\theta_{j+N/d_N}^0=\theta_j^0+2\pi/d_N\) in cyclic lifts, so all moments \(1\le |m|<d_N\) vanish exactly. Rotate the whole spectrum by \(|\gamma|\le\pi/N\) to match the actual determinant.

Use the actual prefix target \(p_m/N\), \(1\le m\le q\), which is \(O(N^{-b})\). Apply the exact fixed-inverse moment correction as in TRACE-632/1219 with
\[
b(\theta)=(1,(-\sin m\theta,\cos m\theta)_{m=1}^q),\qquad
\theta_j'=\theta_j^0+\gamma+\alpha\cdot b(\theta_j^0+\gamma).
\]
For the average map
\((N^{-1}\sum_j\theta_j,\, (\Re q_m/m,\Im q_m/m)_{m=1}^q)\), this correction has derivative at zero \(N^{-1}\sum b b^T=\operatorname{diag}(1,1/2,\ldots,1/2)\), by the exact vanishing through \(2q\). Its target deficit has norm \(O(N^{-b})\) since the first coordinate is zero and \(\sum_m m^{-2}<\infty\). Each second derivative in the relevant scalar coordinate is bounded by \(q\); using \(N^{-1}\sum(\alpha\cdot b)^2\le C\|\alpha\|^2\), the vector remainder has norm
\(O(q^{3/2}\|\alpha\|^2)\) with the corresponding local Lipschitz bound. Hence fixed-inverse contraction gives \(\|\alpha\|=O(N^{-b})\). It matches every complex actual short trace and determinant lift exactly. The smooth angular correction has derivative sup norm \(O(q^{3/2}N^{-b})=o(1)\), preserving simplicity and all unfolded spacings \(1+o(1)\) uniformly. Thus for fixed \(R\) every R-window count divided by \(R\) differs from 1 by \(O(R^{-1})+o_N(1)\), and this comparison satisfies (D) with local weak random translated clock.

But at the selected harmonic \(d_N\) before the correction, using the finite \(N/d_N\)-clock orthogonality,
\[
q_{d_N}=e^{id_N\gamma}\left(-\varepsilon_N/2+O(\varepsilon_N^2)\right).
\]
Indeed expand \(e^{i\varepsilon_N\sin t}\) to first order, with \(e^{it}i\sin t=(e^{2it}-1)/2\). The final correction changes this normalized trace by at most \(C d_N\sqrt q N^{-b}=o(\varepsilon_N)\). Thus for any fixed \(a>0\), the former log-Abel quota satisfies
\[
\frac1N\sum_{m\ge1}\frac{e^{-am/N}}m|p_m|^2\ge\frac N{d_N}e^{-ad_N/N}|q_{d_N}|^2\gtrsim\frac N{(\log N)^3}\longrightarrow\infty.
\tag{16}
\]
The comparison may use the literal native eigenbasis, but changes the operator and its exact kick-cat dynamics. This proves the **strict weakness** of the density criterion relative to the prior single logarithmic Abel quota under exact consecutive native scalar prefix constraints; no positivity assumption on DLR errors for this comparison is needed or made. In particular known early clocks do not substitute for the missing true microscopic density condition. The previous positive radial Bregman theorem still controls local square-count UI under the stronger Abel assumption and gives the full canonical and pair consequences if that route is used.

## 8. A separate exact canonical-statistic consequence for density mixtures

Suppose additionally that compact local count squares under \(P_N\) are uniformly integrable (for example via any fixed \(2+\varepsilon\) moment, or the earlier positive radial Bregman logarithmic moment). This provides first-moment UI, so every stationary weak limit has intensity one; in the mixture classification \(\mathbb E M=1\). It also gives convergence of the local pair measures along each weakly convergent subsequence: use a compact nonnegative anchor of integral one in the common origin law and a compact continuous displacement test, whose double sum is bounded by the square of a compact local count. By Cauchy–Schwarz, uniform second moments give uniformly bounded pair mass in every unit displacement bin. This is exactly the TRACE-1555/795 pair-UI upgrade, and allows passage to the full spatial Fourier kernel with its \(O((1+u^2)^{-1})\) tails.

For the stationary law \(P=\int\mathsf{Sine}_{2,m}\,\sigma(dm)\) with random density \(M\), its anchored inclusive pair measure is
\[
\nu_P(du)=\mathbb E[M]\delta_0(du)+\mathbb E\left[M^2\left(1-\operatorname{sinc}^2(\pi M u)\right)\right]du,
\]
where the term at \(M=0\) is zero. Indeed the scaled sine kernel has diagonal \(m\) and squared modulus \(m^2\operatorname{sinc}^2(\pi m u)\); the pair determinant formula gives this measure. The finite second moment of local counts under \(P\) entails \(\mathbb E M^2<\infty\) by Jensen under the mixture, since the intensity of the conditional scaled-sine law is \(M\). Fourier convention \(\widehat w(u)=\int w(t)e^{-2\pi iut}dt\) gives, for \(m>0\), the inverse transform of \(m^2\operatorname{sinc}^2(\pi m u)\) as \((m-|t|)_+\); the same is true with the zero convention. The canonical weight of TRACE-795 is supported on \([5/4,7/4]\), is strictly positive in its interior, has \(w(0)=0\), and total integral \(8/3\). Using the exact pair periodization and the integrable bin-tail control gives on this subsequence
\[
\begin{aligned}
\lim_N V_N&=\mathbb E[M]\int w(t)dt + w(0)\mathbb E[M^2]-\int w(t)\mathbb E[(M-|t|)_+]dt\\
&=\int w(t)\mathbb E[\min(M,t)]dt\le8/3.
\end{aligned}\tag{17}
\]
The final inequality uses \(\mathbb E M=1\) and the positive support. Equality occurs iff \(M\le5/4\) a.s.: this suffices since \(t>5/4\) everywhere inside the support; if \(P(M>5/4)>0\), choose a positive \(\delta\) with \(P(M\ge5/4+\delta)>0\), and integrate over a nonempty subinterval of positive weight below that threshold for a strict deficit. Thus under line residual and square-count UI, the canonical statistic's CUE limit requires only this weaker upper bound on the density phases; it does not force the density to be identically one. For example a mixture of two distinct positive densities near one, of mean one and both less than \(5/4\), satisfies (17) with equality yet is not Sine-2. Hypothesis (D) is a separate way to guarantee the pure unit-density weak law. Equation (17) does not by itself prove the actual canonical statistic or the absence of high-density phases.

## 9. Verification scope

An independent audit should check: (i) KMD version-specific Assumption 1.2 and Theorem 1.3 normalization, no omitted rate; (ii) Cotlar symmetric L1 a.e. statement and bin approximation, including real cutoffs; (iii) invariant density-zero vacuum event, count+exterior conditioning and per-configuration Fredholm dominated convergence without moment interchange; (iv) bounded local Laplace residual passage including possible intensity loss and arbitrary Borel-region extension; (v) exact (9)-(13) circle-tail estimate and weak-type normalization; (vi) actual order of limits (15), and exact-prefix correction/selected harmonic (16) with no false implication from an altered operator. Finite sum identities are amenable to algebraic formalization, but the external RH theorem, ergodic Hilbert transform and full probabilistic limit are explicitly external/analytic inputs and not asserted Lean-proved without actual formal verification.
