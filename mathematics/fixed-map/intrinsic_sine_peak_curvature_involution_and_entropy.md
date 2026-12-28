# The intrinsic weighted gap peaks are a reversible microscopic observable

**Scope.** Exact implication in both directions for deterministic simple circular spectra with one uniform origin. In particular it applies unchanged to the original simple fixed-physical native tower (FM-008), without random apertures, independent origins, a trace-prefix assumption, or a mesoscopic number-variance hypothesis. The pinned sine law itself is not established. The critical-point process of the sine entire function is a classical object, not a new random-matrix process: compare S. Sodin, *Quart. J. Math.* 69 (2018), 183–210, [DOI](https://doi.org/10.1093/qmath/hax033), and R. Chhaibi, J. Najnudel, A. Nikeghbali, *Invent. Math.* 207 (2017), 23–113, [DOI](https://doi.org/10.1007/s00222-016-0669-1). Neither external theorem is needed below. The new conclusions concern arbitrary deterministic circular input, recognition from the **single curvature-weighted** peak measure, no escaped curvature mass, entropy, and sharp failures beyond it.

## 1. Statement and normalization

Write the sorted unfolded eigenangles $x_j$ on the circle of length $N$, with eigenvalues $e^{2\pi i x_j/N}$. In each gap let $y_j$ be the unique local maximum of $L(\theta)=\log|\det(e^{i\theta}-U)|$ (its angle is $2\pi y_j/N$); set $K_j=-L''(2\pi y_j/N)$, **derivative in radians**. The all-dimensional ordinary flat-Clark theorem gives $q_j=N/(4K_j)>0$, $\sum q_j=1$. Put $W_j=Nq_j$. Use one common $X\sim\mathrm{Unif}[0,N)$, periodize both lists, and translate both by $-X$. Denote the resulting unit-mass zero measure by $\Xi_N$, and the weighted peak measure $\sum_j W_j\delta_{y_j-X}$ (with all translates) by $M_N$.

Let $\Xi$ be unit-intensity Sine$_2$. There is an intrinsic stationary meromorphic cotangent field $C_\Xi$ with simple poles at $\Xi$ of residue $1/\pi$, real and strictly decreasing between them; its normalization, including the real constant, is specified in §2. It has exactly one zero $y$ in each gap. Define
\[
 W(y)=-\frac{\pi}{C'_\Xi(y)}=\frac{\pi^2}{\sum_{x\in\Xi}|y-x|^{-2}},\qquad
       M_* =\sum_{C_\Xi(y)=0}W(y)\delta_y .                                      \tag{1}
\]
The law of this one positive measure is completely prescribed by the sine process, with no free principal-value drift or independent weighting.

**Theorem.** Under the common-origin laws, with vague convergence in distribution,
\[
              \Xi_N\Rightarrow\Xi\quad\Longleftrightarrow\quad M_N\Rightarrow M_* .      \tag{2}
\]
In the forward direction the zeros, unweighted peaks and individually marked peaks converge *jointly*; the last convergence records the positive real mark attached to each peak on bounded windows. In either direction, the empirical law $N^{-1}\sum_j\delta_{W_j}$ tends to the point-Palm peak mark law of (1). Its mean is exactly one, the finite empirical first moments are uniformly integrable along the sequence, and the curvature-mass-biased empirical laws tend to the size-biased version; the corresponding Palm environments also converge for bounded continuous local tests. In particular
\[
 H_\alpha(q)=\log N+\frac{\log \mathbb E^{\rm peak} W^\alpha}{1-\alpha}+o(1)
 \quad(0<\alpha<1),\qquad \frac{H(q)}{\log N}\longrightarrow1 .                        \tag{3}
\]
Here $H$ is Shannon entropy with natural logarithms. The displayed constant for $0<\alpha<1$ is strictly negative. No finite Shannon deficit or empirical higher-moment convergence follows in general, even with an exact logarithmic prefix of zero traces (§5).

In fact (1)–(2), first-moment uniform integrability, and (3) without strictness hold with any stationary ergodic simple point process of intensity one replacing sine. Ergodicity here is of the limiting law under spatial translations. These are assertions for simple deterministic circular inputs, not for unweighted perturbed spectra alone, general low-weight ports, or the complex zeros of $P'$. In particular (2) reads *only $M_N$* on the reverse side; no original zeros or even separate unweighted peak data are required there.

## 2. Why a distant cotangent drift cannot survive this mode of convergence

For a positive periodically repeated input $m_N$ of mass $N$ per period, with its uniform origin already included, put
\[
 F_{m_N}(z)=\frac iN\int_{\text{one period}}\cot\frac{\pi(z-x)}N\,dm_N(x),\quad \Im z>0.
\]
Its real part is positive; at $z=t+ih$ the real and imaginary parts are convolutions with
\[
 P_{N,h}(u)=\frac{\sinh(2\pi h/N)}{N[\cosh(2\pi h/N)-\cos(2\pi u/N)]},\qquad
 Q_{N,h}(u)=\frac{\sin(2\pi u/N)}{N[\cosh(2\pi h/N)-\cos(2\pi u/N)]}.
\]
Their line limits are $P_h(u)=h/[\pi(h^2+u^2)]$ and $Q_h(u)=u/[\pi(h^2+u^2)]$. Suppose $m_N\Rightarrow m$, the limit has intensity one, and $P_R*m(0)\to1$ in $L^1$ as $R\to\infty$. We give the specific tail argument because local convergence does not license testing against $1/u$.

For fixed $R$, the real fields converge jointly with the input: restrict to $|u|\le A$, then use the exact finite mean intensity one and the integrable bound $P_{N,R}\le C_R/(1+u^2)$ in shortest-distance coordinates. The real fields are nonnegative of mean one at finite $N$ and in the limit, so their absolute differences from one converge **in expectation** by $\mathbb E|Z-1|=2(1-\mathbb E\min(Z,1))$. The scalar circle weak Hilbert inequality in TRACE-2025 §1 gives
\[
 \Pr(|Q_{N,R}*m_N(t)|>b)\le(8/b)\mathbb E|P_{N,R}*m_N(t)-1|.                         \tag{4}
\]
For completeness its mechanism is to split the smoothed mean-zero density into its two positive parts. If $L$ is the analytic Herglotz integral of one such part of mean $d$, the real part of $L/(b+L)$ is nonnegative, at least $1/4$ whenever $|\Im L|>b$, and has circle mean $d/(b+d)$. Apply at level $b/2$ to each part and let the extra smoothing radius increase to one, obtaining (4). Accordingly the remote term tends to zero in probability as $R\to\infty$ **after** $N\to\infty$.

For fixed $R>h$, $Q_{N,h}-Q_{N,R}$ has a uniform $O_R((1+|u|)^{-3})$ tail on the shortest representative, by subtracting the two displayed fractions. Thus it converges as a test by the same truncation and first intensity argument. It follows jointly on any finite set of endpoints that
\[
 F_{m_N}(t+ih)\Rightarrow F_m(t+ih):=P_h*m(t)+i\lim_{R\to\infty}(Q_h-Q_R)*m(t) .      \tag{5}
\]
The last limit is in probability on the probability space of $m$: two subtractions are Cauchy there by finite input convergence for their integrable difference and (4) at the two large heights (use any smaller threshold in passing to the limit). This argument determines the joint law with $m$, not only a marginal. Also $F_m(t+iR)\to1$ in probability by (4) and the large-height real pin. For a stationary ergodic intensity-one $m$, the pin holds: by spatial ergodicity $m([-u,u])/(2u)\to1$ in probability and in $L^1$ (nonnegative, means matching one for every $u$). The quantity $P_R*m(0)$ is its average against the probability density $-2uP'_R(u)$ on $u>0$, which pushes out to infinity; this gives the claimed $L^1$ convergence. For sine one may alternatively bound the real variance by $\int P_R^2=1/(2\pi R)$ from the sine two-point density. Thus no prelimit mesoscopic rigidity or short-trace information is used.

These transformations may be calibrated with deterministic simple approximants to any stated ergodic simple limit: take a typical realization to the right of zero, cut between its $m$-th and $(m+1)$-st positive point at $b_m$, and rescale $[0,b_m)$ to the period $m$. The ergodic theorem on a countable convergence-determining set of bounded continuous local observables gives its common-origin limit, since $b_m/m\to1$, a bounded observation window meets the seam with probability $O(1/b_m)$, and dilation by a factor tending to one preserves vague limits. The last fact can equally be tested against compact continuous functions: their dilates converge uniformly on a fixed compact, whose averaged count is bounded. Sine is translation ergodic; this also follows from its kernel tending to zero at separation, factorization of local Laplace determinants for disjoint bounded windows by dominated expansion, and hence mixing of bounded local observables.

## 3. Forward, normalization of the outgoing mass, and reverse

For the unweighted input write $C_N=F_{\Xi_N}/i$. The subtracted field $C_N(z)-C_N(i)$ converges jointly, away from poles, to
\[
 \frac1\pi\sum_{x\in\Xi}\left[(z-x)^{-1}-(i-x)^{-1}\right].                            \tag{6}
\]
For compact complex $z$, contributions from shortest $|x|>A>2(1+|z|)$ are uniformly $O_K((1+x^2)^{-1})$ per pole, by the cotangent difference formula or its derivative and $|\sin(\pi(z-x)/N)|\gtrsim_K |x|/N$. Their expected supremum is $O_K(1/A)$. On a bounded window, simplicity and vague convergence match the individual poles and give locally uniform convergence off those poles, also after differentiating (or by the Cauchy estimate on smaller compacts). Together with (5) at $i$, (6) constructs $C_\Xi$, with the asserted real boundary values, derivative $-\pi^{-1}\sum_x(z-x)^{-2}$ and pole residues. For real nonsupport points the boundary is real by the same finite convergence; use a countable dense set and continuity. This proves local convergence in distribution of the meromorphic data jointly with the zeros. On each limiting gap this real field decreases strictly from $+\infty$ to $-\infty$ and has a unique simple zero; bracketing its zero by two interior points and local derivative convergence gives convergence of the peak and its mark. Locally there are only finitely many relevant gaps; their bounding zeros exist a.s. on both sides by ergodicity and positive intensity. Boundary points of deterministic observation intervals are a.s. avoided by stationarity. Thus neither microscopic holes nor far tails are silently discarded.

At finite $N$, reflection at the flat spectral vector (phase $\pi$) gives the analytic identity
\[
 F_{M_N}=1/F_{\Xi_N},\qquad W_j=-\pi/C'_N(y_j-X)=N^2/\sum_i\csc^2[\pi(y_j-x_i)/N].   \tag{7}
\]
Indeed $C_N'(t)=-\pi N^{-2}\sum_i\csc^2[\pi(t-x_i+X)/N]$. The reciprocal positive-real rational function has precisely those simple poles; their masses are fixed by their residues, and its disk value at zero is one. Equivalently (7) is the flat rank-one determinant identity. The forward convergence of the indexed marked lists gives $M_N\Rightarrow M_*$ locally, before any assertion about its mean.

**No lost first moment.** Stationarity and truncation imply that $M_*$ has intensity $\lambda\le1$. For any $h>0$, the nonnegative Poisson kernel, local convergence and the prelimit exact first intensity bound control its far tail in expectation. Hence jointly on rational endpoints and then by continuity
\[
             P_h*M_*(t)=\Re[1/F_\Xi(t+ih)] .                                             \tag{8}
\]
Here (8) may be read on the joint realization supplied by (5)–(7); the real part of $F_\Xi$ is strictly positive in the upper half-plane, since the nonzero input measure is positive. As $R\to\infty$, (5) makes the right side at $iR$ tend to one in probability. Its expectation at every $R$ is $\lambda$ by stationarity and $\int P_R=1$. Fatou along an a.s. convergent subsequence forces $\lambda\ge1$. Thus **$\lambda=1$**, and the outgoing positive real smoothed field also tends to one in $L^1$. In particular $M_*$ qualifies as an input of (5). This step is essential: a local positive measure need not retain its finite mean merely from vague convergence.

**Recognition from the peaks only.** Fix the just-constructed reference approximants to $\Xi$; their marked peak measures converge to $M_*$. For an arbitrary deterministic candidate with only $M_N\Rightarrow M_*$ known, (5) gives the same joint field laws at any finite list of upper-half-plane points as for the reference. By (7), inverting these fields gives the input positive Poisson fields, hence precisely the joint limiting Poisson fields of $\Xi$. To see this determines the measure, extract any vague input subsequential limit (tightness by the exact first intensity one). For each fixed rational $h,t$ the Poisson tail is integrable uniformly in expectation, so its Poisson field has the prescribed law. Continuity in $t$, and then integrating against compact tests and $P_h*f\to f$ in $L^1$ as $h\downarrow0$, identify all joint test laws: the expected approximation error is at most $\|P_h*f-f\|_1$ by the subsequential first-intensity upper bound. This proves the reverse implication; no marginal peak unweighting, boundary phase averaging or extra fit of an additive constant is used.

## 4. Palm laws and entropy

The unweighted limiting peak process has intensity one by interlacing: on any interval its count differs from the original count by at most one; divide expected counts by interval length and let the length tend to infinity. For compact nonnegative bump $a$ of integral one, a bounded continuous local pointed test $G$ is tested by $\sum_y a(y)G(\text{configuration shifted by }y,W(y))$. Local marking convergence gives convergence after truncating the counts; the dominating unweighted counts on any larger interval are uniformly integrable because their finite expected counts equal the interval length and their limiting expectation matches it. This proves the peak-Palm convergence, in particular the empirical point-Palm mark convergence. Its mean is the ratio of weighted to unweighted intensities, **one** by (8). Since the finite empirical means are also one, the positive marks are uniformly integrable under point-Palm sampling. Truncating $W$ now proves the size-biased convergence, also for the stated environments. In the deterministic case the empirical quantities are actual spectral histograms, not extra ensemble expectations.

For $0<\alpha<1$, this gives convergence of the empirical $W^\alpha$ means and the finite entropy identity gives (3). For Shannon, $0<W\le N$; on $W\le A$ the absolute value of $W\log W$ is bounded, while on $W>A>1$ it is at most $W\log N$. Divide the empirical mean by $\log N$, take the upper limit and then $A\to\infty$ using first-moment uniform integrability. This proves the normalized Shannon statement without an unjustified interchange of $W\log W$. In a gap of length $g$, its two endpoints in (1) imply $W\le\pi^2g^2/8$. Sine has neighboring gaps shorter than every $\epsilon>0$ with positive point-Palm frequency: its positive two-point density off the diagonal gives positive probability of two points in an interval shorter than $\epsilon$; by ordering, this forces an intervening adjacent gap and by stationarity its intensity is positive. Thus $W$ is not constant since $\mathbb E^{\rm peak}W=1$. Strict Jensen proves $\mathbb E^{\rm peak}W^\alpha<1$.

## 5. Sharpness: arbitrarily long circles with a vanishing-mass exceptional family

Even combined with perfect raw logarithmic trace balance, weak sine cannot by itself strengthen (3) to a bounded Shannon deficit, or ensure bounded empirical $W^\alpha$ at *any* fixed $\alpha>1$. We give one sequence working simultaneously for every such $\alpha$, on $N=41^k$, for every prescribed fixed prefix constant $C>0$. This comparator is **not** the native map. Choose a power $r$ of 41 with $C\log N<r\le41(C\log N+1)$, dividing $N$ for all sufficiently large $k$; let $n=N/r$ and $m=(n-1)/2$. Take simple unit-intensity sine-typical $m$-point circles of length $m$ as in §2. Fix $M=n/\sqrt{\log n}$ and $a=(n/2-M)/m\to1$. After a cyclic rotation take the lifted $m$ points $u_i\in(0,m)$; put the $2m$ points $\pm(M+au_i)$ in a circle of length $n$, plus the antipode $n/2$. This gives one symmetric simple $n$-point block. Its common-origin local law tends to sine: the two bulk pieces are the dilated input and its reflection (sine is reflection invariant); the omitted central portion has length $2M=o(n)$ and fixed neighborhoods of seams are negligible. Omission of the original cyclic cut costs only a bounded-window event. These observations are uniform in the chosen cyclic rotation of the input.

Zero is the unique central gap peak by symmetry (the antipode cotangent is zero). The exact derivative in (7) and $\sin(\pi x/n)\ge2x/n$ for $0\le x\le n/2$ give
\[
 W_0^{-1}\le n^{-2}+\tfrac12\sum_{i=1}^m(M+au_i)^{-2} .
\]
Averaging a uniform rotation of the $m$-circle, the sum is $\int_0^m(M+au)^{-2}du\le1/(aM)$, so there is a cut avoiding nodes with $W_0\ge cM$ for a fixed positive $c$ (use twice the mean if needed). Now lift the same block periodically through $r$ sectors of the length-$N$ circle. This leaves its common-origin local law unchanged and makes every raw trace of orders $1\le k<r$ exactly zero by the root-of-unity factor. The identity $\sum_{j=0}^{r-1}\csc^2(s+j\pi/r)=r^2\csc^2(rs)$, obtained by differentiating the finite cotangent sum, preserves each **unfolded** mark $W$ under the lift. The $r$ exceptional peaks therefore give
\[
 N^{-1}\sum W_j^\alpha\ge (cM)^\alpha/n\to\infty\quad(\alpha>1),\qquad
 \log N-H(q)=N^{-1}\sum W_j\log W_j\ge (cM/n)\log(cM)-1/e\to\infty.
\]
The exceptional fraction of total curvature mass can vanish while its entropy deficit diverges. There is no contradiction with first-moment UI or $H(q)/\log N\to1$. These defects are for intrinsic gap-maximum curvature marks, not the reciprocal root-derivative weights of sparse-surgery examples.

**Relation to existing project sources.** TRACE-2025 supplies the circle Hilbert bound, not an identification of flat sine with exponential/Gaussian marks. We do not apply its Gaussian/Haar output assertion here. TRACE-1563/1564 concern a compressed derivative and log energy; TRACE-1599 uses a first-return observable; TRACE-1869 uses regularized Clark *mean*; TRACE-1896 concerns an annular, prepared coordinate aperture; TRACE-2036 concerns a nonunitary resonance spectrum with a Gaussian-marked input. They are contrasts, not assumptions. TRACE-651 is not needed for (2)–(3); the last counterexample only matches its low-frequency feature, not the rest of the physical map. The two-boundary ordinary inverse supplies the exact identification of $q$ with peak curvature (also given in (7)).
