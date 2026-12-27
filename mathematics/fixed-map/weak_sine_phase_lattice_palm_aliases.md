# Deterministic phase-lattice conditioning and nonlinear marked spectral aliases

**Registry:** BGS-TRACE-1550.

This extends the joint-origin disintegration of TRACE-396 and the phase-uniform truncated grid-energy argument of TRACE-1004. The new conclusions concern actual exact (Haar-null) lattice offsets, a finite quantitative test, a nonlinear alias identity and marked Palm traces. No literal asymptotic spectral law is assumed proved. Let \(X_N\) be the periodic extension of \(N\) eigenangle labels, unfolded on the circle of length \(N\), with multiplicities. Write \(\tau_s\) for translation by \(-s\), and let \(T\) be a positive integer and \(D=N/T\). Define probability laws on locally finite counting measures on \(\mathbb R\) with the vague topology:
\[
 \mu_N=N^{-1}\int_0^N\delta_{\tau_s X_N}\,ds,\qquad
 \nu_N^u=T^{-1}\sum_{j=0}^{T-1}\delta_{\tau_{u+jD}X_N}.
\]
Exactly \(\nu_N^{u+D}=\nu_N^u=(\tau_u)_*\nu_N^0\) and \(\mu_N=D^{-1}\int_0^D\nu_N^u du\).

## Uniform conditioning on all exact phases

If \(D=D_N\to D_*>0\) finite and \(\mu\) is stationary and ergodic under \(\tau_{D_*}\), then \(\mu_N\Rightarrow\mu\) is equivalent to \(\nu_N^0\Rightarrow\mu\), and also to
\[
 \sup_{0\le u\le D_N} d_{\mathrm{BL}}(\nu_N^u,\mu)\longrightarrow0. \tag{1}
\]
Here the bounded Lipschitz metric is taken using a compatible complete separable metric for the vague topology; the conclusion is weak convergence, not total variation. If \(D_N\to0\), stationarity suffices. Consequently for the Sine\(_2\) target (mixing under every nonzero translation) any bounded sequence of pitches works by subsequences. In particular every exact or moving phase in the actual Pell comb of pitch \(41/5\) must have that same limit. The result remains true after mixing the conditional laws against any sequence of probability distributions on offsets, including point masses and laws supported on sets of arbitrarily small phase measure.

Proof: if \(\mu_N\Rightarrow\mu\), let compact \(K\) contain at least \(1-\epsilon\) of all \(\mu_N\) and set \(K'=\{\tau_v\xi: |v|\le\sup_N D_N,\xi\in K\}\), compact by joint continuity. For every \(u,s\in[0,D_N]\), \(\nu_N^u(K')\ge\nu_N^s(K)\); average in \(s\) to get uniform tightness. A subsequential limit \(\nu_N^0\Rightarrow\nu\) is invariant under \(\tau_{D_*}\) by joint continuity and compact approximation. Its averaged translates over \([0,D_*]\) have barycenter \(\mu\). Each is invariant, so extremality of the ergodic law \(\mu\) forces equality almost everywhere, and continuity forces equality everywhere, including zero. For moving \(u_N\) take a converging subsequence and translate; a sequential contradiction proves (1). When \(D_N\to0\) the same compact coupling gives weak distance tending to zero directly, without ergodicity. The converse follows by averaging (or by translating the limit \(\nu_N^0\)). For Sine\(_2\) the discrete mixing assertion also follows directly by factorization of local Laplace determinants in the limit of separated windows, since cross sine-kernel entries tend to zero and the determinantal series is dominated by the Hadamard bound, as in TRACE-1004.

The bounded pitch condition cannot be dropped: when \(D_N\to\infty\), take a deterministic Sine-generic approximating array (TRACE-396) and move at most \(T=o(N)\) points to the exact teeth \(jD_N\). A uniform origin sees a changed point in any fixed compact interval with probability at most its length times \(2T/N\); the weak limit is unchanged. Every tooth origin now sees an atom at zero, an event closed for vague convergence and of zero Sine probability. Thus (1) fails. The nonergodic stationary uniform translate of the unit lattice versus its exact pinned lattice at pitch one is the analogous finite-pitch obstruction. Neither construction is native.

## Quantitative finite local test and resonant aliases

For \(\phi\in C_c^1(\mathbb R)\), \(\phi\ge0\), with support span at most \(L\), let \(F(\xi)=\exp(-\int\phi\,d\xi)\), \(c_N(u)=\nu_N^u F\) and \(p=\mathbb E_{\rm Sine_2}F\). The derivative of \(c_N\) is bounded by \(K=\|\phi'\|_\infty D(\lfloor L/D\rfloor+1)\le\|\phi'\|_\infty(L+D)\). Indeed each original label, including all its wrapped copies on the line, can enter the support at most \(\lfloor L/D\rfloor+1\) times in the full \(T\)-origin sum. This bound uses only total label count, not a local count moment. For integer \(s\ge1\) with \(sD>L\), define the bounded continuous observable
\[
 A_M(\xi)=\frac1M\sum_{j=0}^{M-1}F(\tau_{jsD}\xi),\qquad E_N=\mu_N[(A_M-p)^2].
\]
Cyclic invariance and Jensen give \(E_N\ge D^{-1}\int_0^D|c_N(u)-p|^2du\). If \(H=\|c_N-p\|_\infty\), the circle Lipschitz cone based at a maximizing offset gives the sharp profile bound
\[
 E_N\ge\frac{2}{D}\int_0^{D/2}(H-Kx)_+^2dx
 =\frac{2[H^3-(H-KD/2)_+^3]}{3KD}, \tag{2}
\]
with \(H^2\) at \(K=0\). For Sine\(_2\), \(\mathbb E[(A_M-p)^2]\le1/(4M)\): for two such distinct windows the Laplace mixed expectation is the determinant of \(I-\sqrt h\,\mathcal K\sqrt h\), where \(h=1-\exp(-\sum\phi_j)\) and \(\mathcal K\) is the Sine projection kernel. The support blocks are disjoint, and the positive block determinant is at most the product of its principal determinants by Hadamard--Fischer, first on finite-rank compressions, then in trace norm. Thus covariances are nonpositive and each variance is at most \(1/4\). Any persistent fixed-phase deviation \(H\ge\delta>0\) for fixed \(D>0\) yields a single bounded local weak-limit witness \((A_M-p)^2\): choose fixed \(M\) so its Sine expectation is below the positive lower bound (2). For \(D_N\to D_*>0\) choose \(sD_*>L\) with strict margin; joint continuity and tightness permit replacing the moving finite test by the fixed one in the limit. No prelimit count moment is needed here.

Put \(g_N(x)=F(\tau_xX_N)\) and \(a_m=N^{-1}\int_0^N g_N(x)e^{-2\pi imx/N}dx\). The Fourier coefficients of \(c_N\), with phase \(u/D\), are precisely \(a_{kT}\). Splitting at any integer \(J\ge1\), Plancherel and the uniform derivative bound give
\[
 \sum_{k\ne0}|a_{kT}|\le\sqrt{2J}\left(D^{-1}\int_0^D|c_N-p|^2du\right)^{1/2}
       +\sqrt{2/J}\, DK/(2\pi). \tag{3}
\]
The sum tends to zero under weak Sine\(_2\) convergence for bounded pitches, by (1), first fixing the cutoff then increasing it. All nonzero nonlinear aliases along the comb vanish jointly in absolute sum, unlike an individual unweighted trace. The entire statement includes times arbitrarily higher than the Heisenberg scale, with no second moment assumption on the finite spectra.

## Marked eigenvalue environments and the exact local Fourier bridge

Assume now \(D_N\to D_*>0\) and weak Sine\(_2\), and let \(G\) be any bounded continuous local function of a configuration rooted at a label. Then the actual empirical joint law of eigenphase modulo \(D_N\) and rooted configuration tends weakly to Haar on the phase circle times Sine Palm law. In particular for every fixed nonzero integer \(k\),
\[
 N^{-1}\sum_{x\in X_N\cap[0,N)}e^{2\pi ikx/D_N}G(\tau_xX_N)\longrightarrow0. \tag{4}
\]
To justify the needed linear count integrability, for a bounded interval \(I\) let \(I^+=I+[-C,C]\) with \(C\ge\sup D_N\). By translating between phases and averaging, uniformly in \(u\) one has \(\nu_N^u[n_I\mathbf1_{n_I>K_0}]\le\mu_N[n_{I^+}\mathbf1_{n_{I^+}>K_0}]\). The right side tends uniformly to zero as \(K_0\to\infty\) because the measures have unit mean intensity and their local counts converge to the Sine counts at null-boundary intervals. This extends (1) to continuous local Campbell cylinders with linear count growth: match the finitely many labels, including multiplicities, on a larger compact interval with no endpoint atoms, translate each, and apply rooted local continuity. The same count tightness and local test class determine the joint weak law. Choose a continuous compact partition of unity \(w\) with \(\sum_{j\in\mathbb Z}w(t-j)=1\), and take \(\phi_N(y)=D_N^{-1}w(y/D_N)h(y/D_N)\) for continuous one-periodic \(h\). The cylinder \(\sum_{y\in\xi}\phi_N(y)G(\tau_y\xi)\) averaged at \(\nu_N^0\) equals the marked empirical mean exactly by the partition of unity. The limit, by the Campbell identity, is \((\int_0^1 h)\mathbb E_{\rm Palm}G\). This proves (4) and the weak product law; the conclusion is absolute phase-bin discrepancy, not relative convergence for bins with vanishing Haar measure.

Conversely for every bounded continuous local cylinder \(F\) of radius \(R\), with \(F_0=F(\varnothing)\), let \(\beta\in C_c\) be nonnegative and equal to one on \([-R,R]\). For any \(\kappa=m/N\ne0\) define
\[
 M_{F,\kappa}(\xi)=\int\beta(-s)e^{-2\pi i\kappa s}\frac{F(\tau_s\xi)-F_0}{\max(1,\sum_{z\in\xi}\beta(z-s))}\,ds.
\]
This is bounded, continuous and local (uniformly bounded by \(2\|F\|_\infty\int\beta\)). The exact finite identity, including multiplicities and periodic wrapping, is
\[
 a_m=N^{-1}\sum_{x\in X_N\cap[0,N)}e^{-2\pi imx/N}M_{F,\kappa}(\tau_xX_N). \tag{5}
\]
Indeed on the support of \(F(\tau_sX_N)-F_0\) the local count weighted by \(\beta\) is at least one, so the sum of the weights divided by this count is exactly one. Insert this partition into the defining Fourier coefficient, and change the origin variable relative to each label, using periodicity. The constant term cancels at every nonzero integer frequency. This explains why convergence of ordinary traces is insufficient for the nonlinear phase problem; conversely disappearance of all fixed nonzero resonant marked traces removes each alias by (5), and the Lipschitz estimate/compactness gives uniform tooth--continuum agreement on smooth Laplace tests. For moving pitches tending to a positive limit, the marks in (5) converge uniformly when \(\kappa\) converges, by their bounded compact integral, so no moving-mark hypothesis is needed.

## One exact finite physical calibration

TRACE-832 proves the literal normalized demodulated return \(\operatorname{Re}(\bar\omega\operatorname{tr}_N U^T)>.96415\) at \(N=41^{33}\), \(T=5N/41\). At tooth centers \(c_j=N\arg\omega/(2\pi T)+jD\), choose the disjoint opposite half-tooth intervals \([c_j+D/4,c_j+3D/4]\), length 4.1. Every label in their union has demodulated cosine at most zero, hence costs at least one towards the deficit \(.03585N\). At least the fraction \(1-.03585(41/5)=.70603\) of these intervals is empty (strictly greater by the strict return bound). A compact smooth nonnegative Laplace test supported on this opposite interval, with value ten on its concentric subinterval of length four, has pinned conditional mean greater than .70603. In Sine or finite Haar CUE the same bounded mean is at most \(e^{-4}+e^{-10}<.0184\): use the determinantal void bound \(\det(I-\mathcal K_I)\le e^{-\operatorname{Tr}\mathcal K_I}\) and intensity one in unfolded coordinates (the stronger void comparison from TRACE-1131 also applies). This is a fixed-dimensional native phase-slice diagnostic, not an infinite-tower recurrence and not a proof of inequality (4) failing in the limit.

## An abstract comparator with no ordinary trace peaks

For \(N=41R,T=5R,D=41/5\), build exactly 41 labels in each length-41 block as follows, independently across blocks. Take \(t\) uniform in \([0,1]\), choose uniformly which of the five teeth has five single labels and which four have four. In every tooth put doublets at offsets \(2t,2+2t\) and singles at \(4+4.2(j+t)/s\), \(0\le j<s\), \(s=4\) or 5. There are exactly 20 doublet labels and 21 singles per block. Expected label density is identically one because doublet expectations cover length four and the expected \(4.2\) singles cover length 4.2 in each tooth. Every nonzero integer ordinary normalized Fourier trace has mean zero. Independence across blocks and a real/imaginary bounded-summand Hoeffding estimate with union bound gives deterministic choices with \(\sup_{1\le m\le\exp(R^{1/3})}|\operatorname{tr}_N U^m|=O(R^{-1/4})\) (probability bound \(\exp[-c\sqrt R+R^{1/3}]\)). Yet for \(G(\xi)=\min(1,(\int(1-10|y|)_+d\xi-1)_+)\), the mark is one at each doublet and zero at singles except possibly boundary ones. Within each tooth nonzero spacings are at least .84; across a tooth/block boundary at most the adjacent single can acquire a positive mark, so at most one single per block (the last) has this issue, since the *same* \(t\) is used for the entire block. The independent bounded block averages of doublet contributions to frequency \(T\) converge by the law of large numbers to \(\int_0^{20/41}e^{2\pi iu}du\), of magnitude \(\sin(20\pi/41)/\pi>.318\). Arbitrary boundary singleton contributions cost at most \(1/41\), leaving a positive marked amplitude exceeding .29. Independent perturbations of all unfolded labels by at most \(\exp(-2R^{1/3})\) guarantee simple spectra almost surely while preserving all these amplitude estimates, by uniform Lipschitz perturbation for the bounded local mark on this array and the ordinary time band. This is a nonnative obstruction: even absence of ordinary trace peaks on a superpolynomial time band does not establish (4). It does not characterize the literal map.
